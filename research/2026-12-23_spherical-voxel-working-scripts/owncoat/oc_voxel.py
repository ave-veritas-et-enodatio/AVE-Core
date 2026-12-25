"""Loads that turn a voxel (t), loads that do not (p) and turns without a load (s) on small closed blocks, exactly (Q763, Q765, Q769, Q770).

Usage: oc_voxel.py <command> [arguments] <folder for the output>
  levels               all levels of the block of 4 with two kinds of load: from the turning voxels themselves, and from loads next to bare twists (Q763)
  own                  a turn of its own for each kind on the block of 4 (Q769)
  rings                which pattern of half turns through the rings suits the blocks of 8 and 16 best
  sixteen best|rest    one kind, block of 16, half filled: lowest level and the loads' common wave from p = 0 up to t = 0 (Q765), in the ring pattern that suits
                       the block best, or with rings at rest
  eight <N> <rule>     N kinds on the block of 8, half filled each (Q770); rule: simple or mixed
  row <V> <N>          N kinds, the mixed rule, on blocks of 10 and 12: does the trend with the number of kinds hold when the block grows? (added after the lines were fixed)
  plain                nothing turns (t = 0): one to four kinds on the block of 8, exactly and by averages (added after the lines were fixed)

`block` and `patterns` are those of ../notch/nt_voxel.py (section 9CG, another lane). The voxel here has a latch of its own, in or out, next to the seat with half a unit of turning, so
that it can turn without a load. When it turns, it turns by a third about the contact, right if the latch goes in and left if it goes out.
Several loads on one voxel: under the simple rule they count minus if they change places there; under the mixed rule the same, but plus between one that turns the voxel and one
that does not; with turns of their own there is no rule, and a second half unit turns by half a turn about an axis that belongs to the kind of load."""
import itertools, json, math, os, sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "notch"))
from nt_voxel import PORTS, block, patterns, turned                                                # noqa: E402


def sixteen():
    """The contacts of two by two by two cells of the four-port net."""
    cells = list(itertools.product(range(2), repeat=3))
    return [(i, 8 + cells.index(tuple((c + (k == q + 1)) % 2 for q, c in enumerate(r))), k) for i, r in enumerate(cells) for k in range(4)]


def row(V):
    """The contacts of five or six cells in a row that closes on itself, one step along the net's three directions counting for 1, 2 and 4 cells: closed blocks of 10 and 12."""
    return [(i, V // 2 + (i + step) % (V // 2), k) for i in range(V // 2) for k, step in enumerate((0, 1, 2, 4))]


# ---------------------------------------------------------------- from the turning voxels themselves

def click(axis):
    """One turn of a voxel about a contact: the latch goes in with a turn to the right, or out with a turn to the left."""
    into, out = np.array([[0, 0], [1, 0]]), np.array([[0, 1], [0, 0]])
    return np.kron(into, turned(0.5, axis, 120)) + np.kron(out, turned(0.5, axis, -120))


def at(ops, d, V):
    m = sp.identity(1, format="csr", dtype=complex)
    for v in range(V):
        m = sp.kron(m, sp.csr_matrix(ops[v]) if v in ops else sp.identity(d, format="csr"), format="csr")
    return m


def fillings(V, n):
    """All ways to place loads, n[m] of the kind m, at most one of a kind on a voxel."""
    return list(itertools.product(*[list(itertools.combinations(range(V), k)) for k in n]))


def hops(contacts, V, n, rule):
    """For every contact and kind the hop of a load from b to a: with a turn and without one, each as a matrix with its signs."""
    states = fillings(V, n)
    number = {s: i for i, s in enumerate(states)}
    for a, b, k in contacts:
        for m in range(len(n)):
            rows = []
            for i, s in enumerate(states):
                if b in s[m] and a not in s[m]:
                    new = s[:m] + (tuple(sorted(set(s[m]) - {b} | {a})),) + s[m + 1:]
                    before = sum((v in s[q]) for q in range(m) for v in (a, b))
                    others = sum((v in s[q]) for q in range(len(n)) if q != m for v in (a, b))
                    turn = 1 if rule == "own" else (-1) ** before
                    rows.append((number[new], i, turn, 1 if rule == "own" else turn * (1 if rule == "simple" else (-1) ** others)))
            r = np.array(rows, float).reshape(-1, 4)
            shape = (len(states),) * 2
            yield a, b, k, m, sp.csr_matrix((r[:, 2], (r[:, 0], r[:, 1])), shape), sp.csr_matrix((r[:, 3], (r[:, 0], r[:, 1])), shape)


def from_voxels(contacts, V, n, rule, t, p, s):
    size = len(fillings(V, n))
    both = {(a, b, k): at({a: click(PORTS[k]), b: click(-PORTS[k])}, 4, V) for a, b, k in contacts}
    axes = [np.array([[1, 0], [0, -1]]), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]])]
    seats = 4 ** V * (2 ** V if rule == "own" else 1)
    H = sp.csr_matrix((size * seats,) * 2, dtype=complex)
    for a, b, k, m, turning, plain in hops(contacts, V, n, rule):
        T, one = both[a, b, k], sp.identity(seats, format="csr")
        if rule == "own":
            T = sp.kron(T, at({a: axes[m], b: axes[m]}, 2, V), format="csr")
        part = t * sp.kron(turning, T, format="csr") + p * sp.kron(plain, one, format="csr")
        H = H - part - part.conj().T
    for (a, b, k), T in both.items():
        if s:
            H = H - s * sp.kron(sp.identity(size), sp.kron(T, sp.identity(seats // 4 ** V)), format="csr")
    return H


# ---------------------------------------------------------------- loads next to bare twists

def twists(V):
    """i x_a x_b for every a of the first and b of the second kind of voxel, x the bare twists' halves; as a permutation and its signs."""
    M = V // 2
    X, Z, I = np.array([[0, 1.0], [1, 0]]), np.diag([1.0, -1]), np.eye(2)
    W = np.array([[0, 1.0], [-1, 0]])                                                             # i times the second Pauli matrix
    def chain(j, op):
        m = np.eye(1)
        for q in range(M):
            m = np.kron(m, Z if q < j else op if q == j else I)
        return m
    first, second = [chain(j, X) for j in range(M)], [chain(j, W) for j in range(M)]
    out = {}
    for a in range(M):
        for b in range(M):
            m = first[a] @ second[b]                                                              # real; new[row] = sum m[row, col] old[col]
            col = abs(m).argmax(1)
            out[a, M + b] = (col, m[np.arange(len(m)), col])
    return out


class Loads:
    """Half-filled block (or n[m] loads of the kind m) with a fixed ring pattern u. The state is an array: one axis for each kind of load, the last one for the bare twists.
    even: True or False keeps only the states with an even or odd number of bare twists, which nothing changes; None keeps all; "without" leaves them out, for t = s = 0."""

    def __init__(self, contacts, V, n, rule, u, even=None, kind=float):
        self.contacts, self.V, self.n, self.rule, self.u, self.kind = contacts, V, n, rule, u, kind
        self.places = [np.array([[v in c for v in range(V)] for c in itertools.combinations(range(V), k)]) for k in n]
        count = np.array([bin(i).count("1") for i in range(2 ** (V // 2))])
        keep = np.arange(len(count)) if even is None else np.arange(1) if even == "without" else np.flatnonzero(count % 2 == (0 if even else 1))
        back = np.full(len(count), -1)
        back[keep] = np.arange(len(keep))
        self.twist = {c: (back[col[keep]], ph[keep].astype(kind)) for c, (col, ph) in twists(V).items()}                       # not used if t = s = 0
        self.shape = tuple(len(x) for x in self.places) + (len(keep),)
        self.size = math.prod(self.shape)
        self.moves = {}
        for m, k in enumerate(n):
            number = {tuple(x): i for i, x in enumerate(map(tuple, self.places[m]))}
            for v, w in itertools.permutations(range(V), 2):                                       # a load goes from w to v
                fr = np.flatnonzero(self.places[m][:, w] & ~self.places[m][:, v])
                new = self.places[m][fr].copy()
                new[:, w], new[:, v] = False, True
                self.moves[m, v, w] = fr, np.array([number[tuple(x)] for x in new], int)

    def signs(self, m, v, w, plain):
        """What the loads of the other kinds on the two voxels do to the hop's sign, as an array over the other axes."""
        out = np.ones((1,) * len(self.n), self.kind)
        for q in range(len(self.n)):
            use = q != m and ((q < m) != (plain and self.rule == "mixed"))
            x = ((-1.0) ** (self.places[q][:, v].astype(int) + self.places[q][:, w])).astype(self.kind) if use else np.ones(1, self.kind)
            out = out * x.reshape([-1 if i == q else 1 for i in range(len(self.n))])
        return np.moveaxis(out, m, 0)[0][..., None] if len(self.n) > 1 else np.ones(1, self.kind)

    def act(self, X, t, p, s=0.0):
        X = X.reshape(self.shape)
        Y = np.zeros(self.shape, self.kind)
        for m in range(len(self.n)):
            A, B = np.moveaxis(X, m, 0), np.moveaxis(Y, m, 0)
            for (a, b, _), sign in zip(self.contacts, map(float, self.u)):
                col, ph = self.twist[a, b]
                f, g = (self.signs(m, a, b, x) for x in (False, True))
                for v, w in ((a, b), (b, a)):
                    fr, to = self.moves[m, v, w]
                    Z = A[fr]
                    B[to] -= (t * sign * f) * (Z[..., col] * ph) + (p * g) * Z if t and p else (t * sign * f) * (Z[..., col] * ph) if t else (p * g) * Z
        if s:
            for (a, b, _), sign in zip(self.contacts, self.u):
                col, ph = self.twist[a, b]
                Y -= s * sign * X[..., col] * ph
        return Y.ravel()

    def lowest(self, t, p, s=0.0, k=1, tol=1e-9):
        H = LinearOperator((self.size,) * 2, matvec=lambda x: self.act(x, t, p, s), dtype=float)
        e, x = eigsh(H, k=k, which="SA", v0=np.random.default_rng(1).normal(size=self.size), tol=tol, ncv=max(20, 4 * k))
        o = np.argsort(e)
        return e[o], x[:, o]

    def matrix(self, t, p, s=0.0):
        return np.array([self.act(x, t, p, s) for x in np.eye(self.size)]).T

    def common(self, x):
        """The loads' common wave: all plain hops between any two voxels added up, and the loads themselves, for each voxel. All kinds together. Added after the lines were fixed:
        the part of it between voxels that do not touch, which nothing but a coat or jitter toward one can make; and its mean square over its square mean, which is 1 if the wave has a
        settled size, and 1 + 1/N if N kinds jitter about nought by chance."""
        X, near, far = x.reshape(self.shape), np.zeros(self.shape, self.kind), np.zeros(self.shape, self.kind)
        touch = {(a, b) for a, b, _ in self.contacts} | {(b, a) for a, b, _ in self.contacts}
        for m in range(len(self.n)):
            A = np.moveaxis(X, m, 0)
            for v, w in itertools.permutations(range(self.V), 2):
                fr, to = self.moves[m, v, w]
                np.moveaxis(near if (v, w) in touch else far, m, 0)[to] += self.signs(m, v, w, True) * A[fr]
        apart = float((X * far).sum(dtype=float))
        whole = near + far + sum(self.n) * X
        total = float((X * whole).sum(dtype=float))
        return total / self.V, apart / self.V, float((whole.astype(float) ** 2).sum()) / total ** 2

    def traffic(self, x):
        """How much crosses the contacts with a turn and without one, each per contact."""
        return [-float(x @ self.act(x, *w)) / len(self.contacts) for w in ((1.0, 0.0), (0.0, 1.0))]


# ---------------------------------------------------------------- the lines

def save(folder, name, data):
    os.makedirs(folder, exist_ok=True)
    json.dump(data, open(os.path.join(folder, name + ".json"), "w"), indent=1)
    print(name, json.dumps(data)[:1500])


def run_levels(folder):
    contacts, V, out = block(4), 4, {}
    for rule, n, (t, p, s) in itertools.product(("simple", "mixed"), ((1, 1), (2, 1)), ((1, 0.37, 0.21), (1, 0.9, -0.4), (0.3, 1, 0.6))):
        e = np.linalg.eigvalsh(from_voxels(contacts, V, n, rule, t, p, s).toarray())
        other = np.sort(np.repeat(np.concatenate([np.linalg.eigvalsh(Loads(contacts, V, n, rule, u).matrix(t, p, s)) for u in patterns(contacts, V)]), 2))
        out["%s rule, %d and %d loads, t %g, p %g, s %g" % (rule, *n, t, p, s)] = {"levels": len(e), "lowest": e[0], "largest difference": float(abs(e - other).max()) if len(e) == len(other) else None}
        print(len(e), len(other), out[list(out)[-1]], flush=True)
    save(folder, "levels", out)


def run_own(folder):
    contacts, V, out = block(4), 4, {}
    for t, p in ((1, 0.1), (1, 0.4), (1, 0.9), (0.5, 1)):
        H = from_voxels(contacts, V, (2, 2), "own", t, p, 0.0)
        e = np.sort(eigsh(H, k=1, which="SA", v0=np.random.default_rng(2).normal(size=H.shape[0]), tol=1e-12, ncv=60, return_eigenvectors=False))
        single = [np.linalg.eigvalsh(Loads(contacts, V, (2,), "simple", u).matrix(t, p))[0] for u in patterns(contacts, V)]
        out["t %g, p %g" % (t, p)] = {"states": H.shape[0], "lowest, two kinds": float(e[0]), "lowest, one kind, twice": 2 * float(min(single)), "difference": float(e[0] - 2 * min(single))}
    save(folder, "own", out)


def sums(contacts, V, us):
    """Sum of all speeds of one turning load on the block (singular values of the contacts' signs), for many patterns at once."""
    M = np.zeros((len(us), V // 2, V // 2))
    for i, (a, b, _) in enumerate(contacts):
        M[:, a, b - V // 2] += us[:, i]
    return np.linalg.svd(M, compute_uv=False)


def run_rings(folder):
    out = {}
    eight = np.array(list(patterns(block(8), 8)))
    g = sums(block(8), 8, eight)
    best = eight[g.sum(1).argmax()]
    out["block of 8"] = {"patterns": len(eight), "best sum of speeds": float(g.sum(1).max()), "speeds there": g[g.sum(1).argmax()].tolist(), "signs": best.tolist()}
    for t, p in ((1, 0.1), (1, 0.5), (1, 1.5), (0.2, 1)):
        kinds = {}                                                                                  # patterns with the same speeds are tried once
        for u, x in zip(eight, np.round(g, 9)):
            kinds.setdefault(tuple(x), u)
        e = {k: Loads(block(8), 8, (4,), "simple", u).lowest(t, p)[0][0] for k, u in kinds.items()}
        first = min(e, key=e.get)
        out["block of 8"]["t %g, p %g" % (t, p)] = {"kinds of pattern": len(e), "speeds of the lowest": list(first), "level": float(e[first]), "next": float(sorted(e.values())[1]) if len(e) > 1 else None}
    c = sixteen()
    many = np.array(list(patterns(c, 16)))
    g = sums(c, 16, many)
    best = many[g.sum(1).argmax()]
    rest = {}
    for flip in itertools.product((1, -1), repeat=3):                                               # rings at rest; a sign where a contact leaves the block through a face
        u = np.array([math.prod(flip[q] for q in range(3) if k == q + 1 and divmod(divmod(a, 2 ** (2 - q))[0], 2)[1] == 1) for a, b, k in c], float)
        rest[flip] = (float(sums(c, 16, u[None])[0].sum()), u)
    f = max(rest, key=lambda q: rest[q][0])
    out["block of 16"] = {"patterns": len(many), "best sum of speeds": float(g.sum(1).max()), "speeds there": g[g.sum(1).argmax()].tolist(), "signs": best.tolist(),
                          "rings at rest, best sum": rest[f][0], "turned faces": f, "speeds there, at rest": sums(c, 16, rest[f][1][None])[0].tolist(), "signs, at rest": rest[f][1].tolist()}
    save(folder, "rings", out)


def nothing_plain(contacts, V, u, N, rule):
    """The loads' common wave for t = 1 and p next to nothing, by products of means: loads that turn fill their waves, and the bare twists run on what is left (exact in this limit)."""
    M = np.zeros((V, V))
    for (a, b, _), x in zip(contacts, u):
        M[a, b] += x
        M[b, a] += x
    w, v = np.linalg.eigh(M)
    mean = (v * np.sign(w)) @ v.T
    assert abs(w).min() > 1e-9
    return N / 2 + N / V * float((mean[:V // 2, V // 2:] ** (2 * N if rule == "simple" else 2)).sum())


def scan(contacts, V, N, rule, u, steps, folder, name, tol):
    """The lowest state for p alone (t = 0) and then for t = 1 and falling p; each search starts from the state before. Even and odd numbers of bare twists apart: the lower is kept."""
    blocks = [Loads(contacts, V, (V // 2,) * N, rule, u, even, np.float32 if N == 3 or V == 16 else float) for even in (True, False)]
    x = [np.random.default_rng(1).normal(size=B.size).astype(B.kind) for B in blocks]
    rows, lead = [], None
    for i, p in enumerate([math.inf] + sorted(steps, reverse=True)):
        t, q = (0.0, 1.0) if math.isinf(p) else (1.0, p)
        found = {}
        for j, B in enumerate(blocks):
            if lead is not None and j != lead and i % 6:                                          # the other one is looked at every sixth time
                continue
            H = LinearOperator((B.size,) * 2, matvec=lambda y, B=B: B.act(y, t, q), dtype=B.kind)
            e, v = eigsh(H, k=1, which="SA", v0=x[j], tol=tol, ncv=16)
            x[j], found[j] = v[:, 0], float(e[0])
        if not math.isinf(p):
            lead = min(found, key=found.get)
        j = min(found, key=found.get)
        B = blocks[j]
        turning, plain = B.traffic(x[j])
        wave, apart, unsettled = B.common(x[j])
        rows.append({"p": "alone" if math.isinf(p) else p, "level": found[j], "the other number of twists": [found[k] for k in found if k != j], "common wave": wave,
                     "of it, between voxels that do not touch": apart, "its mean square over its square mean": unsettled, "crossing with a turn": turning if t else None, "crossing without": plain})
        print(name, rows[-1], flush=True)
        os.makedirs(folder, exist_ok=True)
        json.dump({"p next to nothing: common wave": nothing_plain(contacts, V, u, N, rule), "rows": rows}, open(os.path.join(folder, name + ".json"), "w"), indent=1)
        x = [(y + 1e-3 * np.random.default_rng(2).normal(size=y.size) / math.sqrt(y.size)).astype(y.dtype) for y in x]    # a little of everything, so that no kind of state is shut out


def run_sixteen(which, folder):
    rings = json.load(open(os.path.join(folder, "rings.json")))["block of 16"]
    scan(sixteen(), 16, 1, "simple", np.array(rings["signs" if which == "best" else "signs, at rest"]), [round(0.05 * i, 2) for i in range(1, 21)] + [1.25, 1.5, 2, 3, 5, 10], folder, "sixteen_" + which, 1e-6)


def run_eight(N, rule, folder):
    u = np.array(json.load(open(os.path.join(folder, "rings.json")))["block of 8"]["signs"])
    steps = [round(0.05 * i, 2) for i in range(1, 41)] + [2.5, 3, 4, 6, 10, 20] if N < 3 else [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1, 1.25, 1.5, 2, 3, 6]
    scan(block(8), 8, N, rule, u, steps, folder, "eight_%d_%s" % (N, rule), 1e-9 if N < 3 else 1e-6)


def run_row(V, N, folder):
    c = row(V)
    many = np.array(list(patterns(c, V)))
    g = sums(c, V, many)
    best = int(g.sum(1).argmax())
    print("block of %d: patterns" % V, len(many), "speeds", g[best].round(4).tolist(), flush=True)
    scan(c, V, N, "mixed", many[best], [round(0.1 * i, 2) for i in range(1, 11)] + [1.5, 2, 3], folder, "row_%d_%d" % (V, N), 1e-8)


def run_plain(folder):
    """Nothing turns: H is the plain hops alone, and the bare twists stand by. By averages all speeds of the block are 2 in its best rings, so D = cos/2, F = 1/2 and P = sin of one angle."""
    contacts, u, rows = block(8), np.array(json.load(open(os.path.join(folder, "rings.json")))["block of 8"]["signs"]), []
    for N in (1, 2, 3, 4):
        B = Loads(contacts, 8, (4,) * N, "mixed", u, "without", np.float32 if N == 4 else float)
        H = LinearOperator((B.size,) * 2, matvec=lambda y, B=B: B.act(y, 0.0, 1.0), dtype=B.kind)
        e, x = eigsh(H, k=1, which="SA", v0=np.random.default_rng(1).normal(size=B.size).astype(B.kind), tol=1e-4 if N == 4 else 1e-8, ncv=12)
        wave, apart, unsettled = B.common(x[:, 0])
        turn = np.linspace(0, math.pi / 2, 200001)
        d, q = np.cos(turn) / 2, np.sin(turn)
        level = -((N - 1) * d / 2 + (d + 0.5) * d / 2 + q * q / 2)
        rows.append({"kinds": N, "states": B.size, "level per contact": float(e[0]) / len(contacts), "common wave": wave, "of it, between voxels that do not touch": apart,
                     "its mean square over its square mean": unsettled, "by averages: level": float(level.min()), "by averages: strength of the coat": float(q[level.argmin()] ** 2)})
        print("plain", rows[-1], flush=True)
        json.dump(rows, open(os.path.join(folder, "plain.json"), "w"), indent=1)


if __name__ == "__main__":
    command, *rest = sys.argv[1:]
    if command == "sixteen":
        run_sixteen(rest[0], rest[-1])
    elif command == "row":
        run_row(int(rest[0]), int(rest[1]), rest[-1])
    elif command == "eight":
        run_eight(int(rest[0]), rest[1], rest[-1])
    else:
        globals()["run_" + command](rest[-1])
