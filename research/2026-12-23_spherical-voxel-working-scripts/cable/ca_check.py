"""Second check by other ways. Usage: ca_check.py mixing | tensors | net | block <repeats a side> <seed> | running
mixing: the counts and the averages from mixings of three drawn at random. tensors: the same counts as states that a few moves leave as they are. net: the cost of a load on one voxel, summed over waves. block: the pull of the marks from a block of the medium worked exactly, marks turned at random on every voxel. running: the strengths with the next order."""
import json, math, sys, time
import numpy as np

what = sys.argv[1]; start = time.time()


def mixings(n, rng):
    """Mixings of three, none preferred, the whole phase taken out."""
    q, u = np.linalg.qr(rng.normal(size=(n, 3, 3)) + 1j * rng.normal(size=(n, 3, 3))); d = np.einsum("nii->ni", u); q = q * (d / abs(d))[:, None, :]; return q / np.linalg.det(q)[:, None, None] ** (1 / 3)


if what == "mixing":
    rng = np.random.default_rng(718); V = mixings(400000, rng); c = np.einsum("nii->n", V); say = lambda x: [float(x.real.mean()), float(x.real.std() / len(x) ** .5)]; D = np.diag([1., 0, -1]); h = np.diag([.3, .5, -.8]) + 0j; h[0, 1] = .2 + .1j; h[1, 0] = h[0, 1].conj(); T = np.einsum("nba,bc,ncd,da->n", V.conj(), D, V, h).real
    ways = [3 * np.outer(e, e) - np.eye(3) for e in np.eye(3)]; H = [h, h @ h - np.trace(h @ h) / 3 * np.eye(3)]; H.append(-H[0] - H[1]); T3 = sum(np.einsum("nba,bc,ncd,da->n", V.conj(), w, V, x).real for w, x in zip(ways, H)); r = {"one quark": say(c), "two quarks": say(c ** 2), "pions": say(abs(c) ** 2), "protons": say(c ** 3), "four quarks and one antiquark": say(c ** 4 * c.conj()), "six quarks": say(c ** 6)}
    r["mean square of a turned mark in a pull, over the formula"] = [float((T ** 2).mean() / (2 * np.trace(h @ h).real / 8)), float((T3 ** 2).mean() / (9 / 8 * sum(np.trace(x @ x).real for x in H)))]; f = np.einsum("nba,ab->n", V.conj(), h).real; r["the same for a joint of like to like"] = float((f ** 2).mean() / (np.trace(h @ h).real / 6))
if what == "tensors":
    rng = np.random.default_rng(719); w = np.exp(2j * np.pi / 3); turn = np.eye(3)[[1, 2, 0]] + 0j; third = w * np.eye(3); half = np.diag([1., -1, -1]) + 0j; phase = lambda: np.diag(np.exp(1j * (lambda a: a - a.mean())(rng.uniform(0, 6, 3))))
    def spin(): q = np.linalg.qr(rng.normal(size=(3, 3)))[0]; return (q * np.linalg.det(q)) + 0j
    swap2 = -np.eye(3)[[1, 0, 2]] + 0j; moves = [[turn], [turn], [turn, half], [spin(), spin()], [third], [third, turn], [third, turn, np.diag([1, w, w ** 2])], [phase(), phase()], [phase(), phase(), turn, swap2], list(mixings(2, rng))]; stored = json.load(open("count.json"))["threes"]; same, r = 0, {"ways counted again": 0}
    for m, row in zip(moves, stored):
        for key, count in row["free"].items():
            q, a = map(int, key.split(",")); kept = []
            if q + a > 5: continue
            for g in m:
                big = np.ones((1, 1), complex)
                for f in [g] * q + [g.conj()] * a: big = np.kron(big, f)
                kept.append(big - np.eye(len(big)))
            K = sum(k.conj().T @ k for k in kept); found = int((np.linalg.eigvalsh(K) < 1e-9).sum()); assert found == count, (row["three"], key, found, count); r["ways counted again"] += 1
    r["all the same"] = True
if what == "net":
    from store_net import E4, G
    def visits(N):
        P = np.array(np.meshgrid(*[(np.arange(N) + .5) / N] * 3, indexing="ij")).reshape(3, -1).T @ G; s = abs(np.exp(1j * P @ (E4 - E4[0]).T).sum(1)) ** 2; return (4 / (16 - s)).mean()
    a, b, c = visits(32), visits(64), visits(128); r = {"at 32, 64 and 128 waves a side": [a, b, c], "run out to none left": 2 * c - b, "used": 1.7929 / 4, "ways to add up to a charge": {"on one voxel, times g squared C, hbar c / d": (2 * c - b) / (2 * 4 / math.sqrt(3))}}
if what == "running":
    MZ, HC = 91.1876, 1.973269804e-16; B = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]]); b = np.array([41 / 10, -19 / 6, -7]); start_at = np.array([.6 * 127.951 * (1 - .23122), 127.951 * .23122, 1 / .118])
    def go(t, order=2, steps=4000):
        x = start_at.copy(); dt = t / steps; f = lambda x: -b / (2 * math.pi) - (B @ (1 / x) / (8 * math.pi ** 2) if order == 2 else 0)
        for _ in range(steps): k1 = f(x); k2 = f(x + dt * k1 / 2); x = x + dt * k2
        return x
    light = lambda x: 5 / 3 * x[0] + x[1]; t = math.log(HC / 5e-28 / MZ); r = {}
    for order in (1, 2):
        x = go(t, order); ratio = x[2] / light(x); lo, hi = [], []
        for f, out in ((lambda y: light(y) - 8 / 3 * y[2], lo), (lambda y: light(y) - 2 * y[1] - 2 / 3 * y[2], hi)):
            a, c = 0., 45.
            for _ in range(40): m = (a + c) / 2; (a, c) = (m, c) if f(go(m, order, 400)) * f(go(a, order, 400)) > 0 else (a, m)
            out.append(HC / MZ / math.exp(a))
        r["order %d" % order] = {"strong push, light, weak push, one over": [x[2], light(x), x[1]], "light over the strong push": ratio, "mutual coupling": (ratio / 1.5 - 1) / (ratio / 1.5 + 2), "whole families, m": lo[0], "fourth strand, m": hi[0]}
if what == "block":
    from store_net import E4, G, hops
    L, seed = int(sys.argv[2]), int(sys.argv[3]); rng = np.random.default_rng(seed); Ro, Co, St, Am = hops(1.5); port = np.array([int(np.argmax(E4 @ (e if i < 4 else -e))) for i, e in zip(Ro, St)]); cells = np.array(np.meshgrid(*[np.arange(L)] * 3, indexing="ij")).reshape(3, -1).T; where = lambda c: (c % L) @ np.array([L * L, L, 1]); n = len(cells); lean = np.array([.31, .17, .23]) * 2 * np.pi / L
    INT = np.linalg.inv(np.array([E4[0] - E4[i] for i in (1, 2, 3)])); step = np.rint((E4 - E4[0]) @ INT).astype(int); s4 = np.eye(4); base = np.zeros((2 * n, 4, 2 * n, 4), complex); TAU = np.diag([1., 1, -1, -1])
    for ro, co, p, am in zip(Ro, Co, port, Am):
        a = ro // 4; d = step[p] * (1 if a == 0 else -1); base[a * n + np.arange(n), ro % 4, (1 - a) * n + where(cells + d), co % 4] += am * np.exp(1j * (d @ lean))
    def energy(roots, extra=None):
        """The filled sea's energy with a three by three mark on every voxel."""
        H = np.einsum("iab,isjt,jbd->iasjdt", roots, base, roots, optimize=True).reshape(2 * n * 12, -1)
        if extra is not None: H = H + extra
        H = H + np.kron(np.eye(2 * n * 3), 4 * TAU); e = np.linalg.eigvalsh(H); assert (e < 0).sum() == len(e) // 2; return e[:len(e) // 2].sum()
    one = np.tile(np.eye(3, dtype=complex), (2 * n, 1, 1)); V = mixings(2 * n, rng); D = np.diag([1., 0, -1]); r = {"repeats a side": L, "seed": seed}
    def turned(d, frames): return np.einsum("nba,b,nbc->nac", frames.conj(), np.sqrt(1 + d * np.diag(D)), frames)
    def through(w, frames):
        """The extra plain hop through every voxel, each strand along its own way, less the average."""
        X = np.zeros((2 * n, 3, 4, 2 * n, 3, 4), complex)
        for a in (0, 1):
            sg = 1 if a == 0 else -1
            for x, pairs in enumerate((((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))):
                m = np.zeros((3, 3)); m[x, x] = 3; m = m - np.eye(3); mm = np.einsum("nba,bc,ncd->nad", frames[a * n:(a + 1) * n].conj(), m, frames[a * n:(a + 1) * n])
                for p, q in pairs + tuple((q, p) for p, q in pairs):
                    i, j = where(cells + sg * step[p]), where(cells + sg * step[q]); f = -w * np.exp(1j * (sg * (step[q] - step[p]) @ lean))
                    for c in range(n): X[(1 - a) * n + i[c], :, :, (1 - a) * n + j[c], :, :] += f * np.einsum("ab,st->asbt", mm[c], TAU)
        return X.reshape(2 * n * 12, -1)
    same = np.tile(np.eye(3, dtype=complex), (2 * n, 1, 1)); r["energy lost for each voxel by turning at random, over the square of the mark"] = {"unlike strands": {str(d): float((energy(turned(d, V)) - energy(turned(d, same))) / d ** 2 / (2 * n)) for d in (.03, .1378)}, "own way": {str(w): float((energy(one, through(w, V)) - energy(one, through(w, same))) / w ** 2 / (2 * n)) for w in (.05, .2316)}}
r["seconds"] = round(time.time() - start, 1); name = "check_" + "_".join(sys.argv[1:]) + ".json"; json.dump(r, open(name, "w"), indent=1); print(json.dumps(r, indent=1))
