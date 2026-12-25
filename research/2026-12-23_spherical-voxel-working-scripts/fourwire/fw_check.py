"""Second check by other ways. Usage: fw_check.py exact | settle | phases | block <repeats a side> <seed>
exact: which supplies pass, in whole numbers, without matrices of carriers. settle: the energy of a supply of pairs from what one pair feels, and another way down. phases: the turn that is the yes or no, laid on every end. block: the pull of the marks from a block of the medium worked exactly, turned at random on every voxel."""
import glob, itertools, json, math, sys, time
from fractions import Fraction as F
import numpy as np
sys.path.insert(0, "../cable")

what = sys.argv[1]; start = time.time(); r = {}
if what == "exact":
    def rank(rows):
        """Rank of whole-number rows, worked modulo a large prime."""
        P = 2147483629; rows = [[x % P for x in row] for row in rows]; k = 0
        for c in range(len(rows[0]) if rows else 0):
            i = next((i for i in range(k, len(rows)) if rows[i][c]), None)
            if i is None: continue
            rows[k], rows[i] = rows[i], rows[k]; inv = pow(rows[k][c], P - 2, P); rows[k] = [x * inv % P for x in rows[k]]
            for j in range(len(rows)):
                if j != k and rows[j][c]: f = rows[j][c]; rows[j] = [(x - f * y) % P for x, y in zip(rows[j], rows[k])]
            k += 1
        return k
    # a supply is a list of (whole number, (end, end or None), mirrored?); a carrier step takes strand a to b, or a label to the other one of its hand; ends are numbered 4 * strand + label
    steps = [("s", a, b) for a, b in itertools.combinations(range(4), 2)] + [("l", 0, 1), ("l", 2, 3)]
    def move(step, i, up):
        kind, a, b = step; a, b = (a, b) if up else (b, a); return (4 * b + i % 4 if i // 4 == a else None) if kind == "s" else (4 * (i // 4) + b if i % 4 == a else None)
    def changed(step, up, supply):
        out = {}
        for n, (i, j), m in supply:
            k = move(step, i, up)
            if k is not None: out[(k, j)] = out.get((k, j), 0) + n
            if j is None: continue
            k = move(step, j, up if not m else not up)                                            # a mirrored end steps the other way, with a minus
            if k is not None: out[(i, k)] = out.get((i, k), 0) + (n if not m else -n)
        return out
    counts = lambda i: [int(i // 4 == a) for a in range(4)] + [int(i % 4 == l) - int(i % 4 == l + 1) for l in (0, 2)]
    def left(supplies):
        """How many of the 21 leave all supplies as they are: 5 steady turns and 8 pairs of steps, plus and minus kept apart since the supplies' numbers are real."""
        rows = [];
        for s in supplies:
            for n, (i, j), m in s: rows.append([x + (0 if j is None else (y if not m else -y)) for x, y in zip(counts(i), counts(j) if j is not None else [0] * 6)])
        turning = 6 - rank(rows + [[1, 1, 1, 1, 0, 0]]); keep = 0
        for sign in (1, -1):
            places = {}; cols = []
            for st in steps:
                col = {}
                for t, s in enumerate(supplies):
                    for up, f in ((True, 1), (False, sign)):
                        for k, v in changed(st, up, s).items(): col[(t, k)] = col.get((t, k), 0) + f * v
                cols.append(col); [places.setdefault(k, len(places)) for k in col]
            keep += len(steps) - rank([[c.get(k, 0) for k in places] for c in cols]) if places else len(steps)
        return turning, keep, rows
    link = [(n, (4 * a + l, 4 * a + l + 2), True) for a in range(4) for l, n in ((0, 5), (1, 2))]; found = {}
    simple = [("one end", [(1, (i, None), False)]) for i in range(16)] + [("two alike ends" if i == j else "two unlike ends", [(1, (i, j), False), (1, (j, i), False)]) for i, j in itertools.combinations_with_replacement(range(16), 2) if (i % 4) // 2 == (j % 4) // 2] + [("an end and a mirrored end", [(1, (i, j), True)]) for i, j in itertools.product(range(16), repeat=2)]
    for name, s in simple:
        t, k, rows = left([s, link]); good = False
        if t + k == 9:                                                                             # the one light: the steady turn that three strands share alike; its charges in whole numbers
            for odd in range(4):
                for flip in (1, -1):
                    turn = [(-3 if a == odd else 1) for a in range(4)] + [3 * flip, 3 * flip]; good |= all(sum(x * y for x, y in zip(turn, row)) == 0 for row in rows)      # sixths: 1, 1, 1, -3 on the strands and 3 for a label
        key = "%s: %d left%s" % (name, t + k, ", as measured" if good else ""); found[key] = found.get(key, 0) + 1
    r = {"found": found}
if what == "settle":
    from fw_settle import BASIS, lowest, projectors
    one = lambda i, j: np.outer(np.eye(4)[i], np.eye(4)[j]).astype(complex); TWO = list(itertools.combinations(range(4), 2)); gens = [(one(i, j) + one(j, i)) / 2 for i, j in TWO] + [(one(i, j) - one(j, i)) / 2j for i, j in TWO] + [np.diag([1.] * m + [-m] + [0] * (3 - m)).astype(complex) / math.sqrt(2 * m * (m + 1)) for m in (1, 2, 3)]; eps = np.zeros((3, 3, 3)); eps[0, 1, 2] = eps[1, 2, 0] = eps[2, 0, 1] = 1; eps -= eps.transpose(0, 2, 1)
    T = np.array([np.einsum("mabi,ac,ncbi->mn", BASIS, g, BASIS) + np.einsum("mabi,bc,naci->mn", BASIS, g, BASIS) for g in gens]); S = np.array([np.einsum("mabi,ij,nabj->mn", BASIS, -1j * e, BASIS) for e in eps]); TT, TS = np.einsum("aij,bjk->abik", T, T), np.einsum("aij,bjk->abik", T, S); rng = np.random.default_rng(9)
    # shares of the five ways from what one pair feels: both strands' marks alike, crosswise and spread have T.T = 3/2, -1/2, -3/2; labels alike, crosswise, opposed have S.S = 1, -1, -2
    ways = [(1.5, 1), (1.5, -2), (-1.5, 1), (-1.5, -2), (-.5, -1)]; table = np.array([[1, t, s, t * t, t * s] for t, s in ways]).T; undo = np.linalg.inv(table)
    def feel(c):
        x = lambda O: np.einsum("m,...mn,n->...", c.conj(), O, c); return np.array([1, (x(T) ** 2).sum().real, (x(S) ** 2).sum().real, (x(TT) ** 2).sum().real, (x(TS) ** 2).sum().real])
    def down(lam, tries):
        k = lam @ undo; best = 9e9
        for _ in range(tries):
            c = rng.normal(size=30) + 1j * rng.normal(size=30); c /= np.linalg.norm(c); step, e = .05, k @ feel(c)
            for _ in range(600):
                x = lambda O: np.einsum("m,...mn,n->...", c.conj(), O, c); g = 2 * (k[1] * np.einsum("a,amn,n->m", x(T).real, T, c) + k[2] * np.einsum("a,amn,n->m", x(S).real, S, c) + k[3] * np.einsum("ab,abmn,n->m", x(TT), TT, c) + k[4] * np.einsum("ab,abmn,n->m", x(TS), TS, c)); g -= c * (c.conj() @ g); new = c - step * g; new /= np.linalg.norm(new); en = k @ feel(new)
                if en < e: gain = e - en; c, e, step = new, en, step * 1.3
                else: step /= 2; gain = 1
                if gain < 1e-12 or step < 1e-9: break
            best = min(best, e)
        return best
    P = projectors(); c = rng.normal(size=30) + 1j * rng.normal(size=30); c /= np.linalg.norm(c); iu = np.triu_indices(30); psi = c[iu[0]] * c[iu[1]] * np.where(iu[0] == iu[1], 1, 2 ** .5); r["shares of the five ways, one supply, both reckonings differ by"] = float(np.abs(undo @ feel(c) - [(psi.conj() @ p @ psi).real for p in P]).max())
    seed = int(sys.argv[2]); rows = json.load(open("settle_%d.json" % seed))["rows"]; r["settled just when the least energy is that of one strand with one label"] = all((x["one strand, one label"] > .999) == (x["energy on one strand with one label"] - x["least energy"] < 1e-7) for x in rows); some = rows[:12]; r["media worked again"] = len(some); r["least energies differ by at most"] = float(max(abs(down(np.array(x["the five numbers"]), 6) - x["least energy"]) for x in some))
if what == "phases":
    w = np.exp(2j * np.pi / 3); ends = [(a, l) for a in range(4) for l in range(4)]; strand, label = np.array([np.exp(1j * np.pi / 3)] * 3 + [-1]), np.ones(4); turn = np.array([strand[a] * label[l] for a, l in ends]); pairs = turn[14] ** 2; link = [turn[4 * a + l] * turn[4 * a + l + 2].conj() for a in range(4) for l in (0, 1)]; colors = turn * np.array([-(w ** 2) if a < 3 else -1 for a, _ in ends]).conj()
    r = {"the four strands' phases multiply to one": bool(abs(np.prod(strand) - 1) < 1e-12), "leaves the pairs alone": bool(abs(pairs - 1) < 1e-12), "leaves the second supply alone": bool(np.abs(np.array(link) - 1).max() < 1e-12), "is minus one on every end, but for a third of a turn that the strong carriers make as well": bool(np.abs(colors - 1).max() < 1e-12), "on a single end of the supply's kind": complex(turn[14]).real}
if what == "block":
    from store_net import E4, G, hops
    L, seed = int(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(seed); Ro, Co, St, Am = hops(1.5); port = np.array([int(np.argmax(E4 @ (e if i < 4 else -e))) for i, e in zip(Ro, St)]); cells = np.array(np.meshgrid(*[np.arange(L)] * 3, indexing="ij")).reshape(3, -1).T; where = lambda c: (c % L) @ np.array([L * L, L, 1]); n = len(cells); lean = np.array([.31, .17, .23]) * 2 * np.pi / L
    step = np.rint((E4 - E4[0]) @ np.linalg.inv(np.array([E4[0] - E4[i] for i in (1, 2, 3)]))).astype(int); inside = np.zeros((4, 4, 4), complex)
    for ro, co, p, am in zip(Ro, Co, port, Am):
        if ro < 4: inside[p, ro, co - 4] += am                                                     # from kind B to kind A through port p
    q, u = np.linalg.qr(rng.normal(size=(2 * n, 4, 4)) + 1j * rng.normal(size=(2 * n, 4, 4))); d = np.einsum("nii->ni", u); V = q * (d / abs(d))[:, None, :]; same = np.tile(np.eye(4, dtype=complex), (2 * n, 1, 1))
    def energy(marks, frames):
        """The filled sea's energy with a mark on both ends of every contact, turned as each voxel is."""
        H = np.zeros((2 * n, 16, 2 * n, 16), complex)
        for p in range(4):
            root = np.einsum("nba,b,nbc->nac", frames.conj(), np.sqrt(1 + marks[p]), frames); j = where(cells + step[p]); ph = np.exp(1j * step[p] @ lean)
            for c in range(n): m = np.kron(inside[p] * ph, root[c] @ root[n + j[c]]); H[c, :, n + j[c], :] += m; H[n + j[c], :, c, :] += m.conj().T
        H = H.reshape(32 * n, -1) + np.kron(np.eye(2 * n), np.kron(np.diag([4., 4, -4, -4]), np.eye(4))); e = np.linalg.eigvalsh(H); assert (e < 0).sum() == len(e) // 2; return e[:len(e) // 2].sum()
    odd = np.array([[1., 1, 1, -3]] * 4); own = 4 * np.eye(4) - 1; r = {"repeats a side": L, "seed": seed, "energy lost for each voxel by turning at random, over the square of the mark": {name: {str(x): float((energy(x * D, V) - energy(x * D, same)) / x ** 2 / (2 * n)) for x in sizes} for name, D, sizes in (("one strand built odd", odd, (.02, .0825)), ("each port's own strand", own, (.03, .1436)))}}
r["seconds"] = round(time.time() - start, 1); name = "check_" + "_".join(sys.argv[1:]) + ".json"; json.dump(r, open(name, "w"), indent=1); print(json.dumps(r, indent=1))
