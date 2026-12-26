"""Q1452 and Q1453: does the electron's row of waves need a voxel pattern that lasts?

The row is that of section 9DP as the framings thread cut it down: M places, the electron's two halves tied from place to place by a step A one way
and B the other, and a zero w that a swap of voxels may move,
    H = [[0, D], [D+, 0]],   D = w on the diagonal, A above it, B under it.
One wave of no energy sits at each end. All other levels are at least the row's gap away, and half of them are filled.

Part 1. The framings' film: someone from outside moves w in N beats. What is thrown out; and with the sea filled, what it costs the mover.
Part 2. The swap as part of the vacuum: two states, one with w - d/2 and one with w + d/2, and a hop between them that turns the swap over once in N
beats. All states of the filled row and the swap are kept, and the lowest are found. How much an electron has to take to leave the ends, how strongly
the two ends are joined (the leak), and what share of the electron is still the bare wave at the end.
Part 3. What the filled row itself does to the swap: how alike its lowest states for the two zeros are.

Levels in beats, hbar c/s.
ht_row.py        4, 6 and 8 places, writes out/row.json
ht_row.py 10     adds 10 places to it"""
import itertools
import json
import os
import time

os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np                                                                                            # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402
import scipy.sparse.linalg as spla                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
A, B = 0.633, 0.258
SWINGS = {"0.09": (0.0, 0.09), "0.8": (-0.4, 0.4)}
PACES = (1, 3, 10, 30, 100, 300, 1000)


def D(w, M):
    return w * np.eye(M) + A * np.eye(M, k=1) + B * np.eye(M, k=-1)


def table(w, M):
    Z = np.zeros((M, M))
    return np.block([[Z, D(w, M)], [D(w, M).T, Z]])


def ends(w, M):
    u, s, vt = np.linalg.svd(D(w, M))
    return np.concatenate([np.zeros(M), vt[-1]]), np.concatenate([u[:, -1], np.zeros(M)]), s


# ------------------------------------------------------------------ part 1
def film(N, w0, w1, M=14, per=20):
    """moved from outside: share of the electron that is on neither end; and with the sea filled what is made and what it costs"""
    steps = max(600, int(per * N))
    dt = N / steps
    e, U = np.linalg.eigh(table(w0, M))
    L0 = ends(w0, M)[0]
    sea = np.hstack([U[:, :M - 1], L0[:, None]]).astype(complex)
    for k in range(steps):
        x = (k + .5) / steps
        e, U = np.linalg.eigh(table(w0 + (w1 - w0) * (x - np.sin(2 * np.pi * x) / (2 * np.pi)), M))
        sea = U @ (np.exp(-1j * e * dt)[:, None] * (U.T @ sea))
    L, R, _ = ends(w1, M)
    lost = 1 - abs(L @ sea[:, -1]) ** 2 - abs(R @ sea[:, -1]) ** 2
    e, U = np.linalg.eigh(table(w1, M))
    n = (abs(U.T @ sea) ** 2).sum(1)
    up, down = slice(M + 1, None), slice(0, M - 1)
    made = n[up].sum() + (1 - n[down]).sum()
    paid = (e[up] * n[up]).sum() + (-e[down] * (1 - n[down])).sum()
    return dict(beats=N, thrown_out=float(lost), made=float(made), paid=float(paid), paid_each=float(paid / made), least=float(e[M + 1]))


# ------------------------------------------------------------------ part 2
class Filled:
    """all states of M places (2 M waves) with n of them filled, and the table's parts on them"""

    def __init__(self, M, n):
        self.M, self.n = M, n
        s = np.fromiter((sum(1 << i for i in c) for c in itertools.combinations(range(2 * M), n)), dtype=np.int64)
        self.s = np.sort(s)
        self.steps = self.hops([(i, M + i + 1, A) for i in range(M - 1)] + [(i, M + i - 1, B) for i in range(1, M)])
        self.zero = self.hops([(i, M + i, 1.0) for i in range(M)])
        # the mirror: wave i of the one half and wave M + 1 - i of the other change places
        to = [2 * M - 1 - i for i in range(2 * M)]
        new, odd = np.zeros_like(self.s), np.zeros(len(self.s), int)
        for i in range(2 * M):
            new |= ((self.s >> i) & 1) << to[i]
            for j in range(i + 1, 2 * M):
                if to[i] > to[j]:
                    odd += ((self.s >> i) & 1) * ((self.s >> j) & 1)
        self.mirror = sp.csr_matrix((1.0 - 2 * (odd % 2), (np.searchsorted(self.s, new), np.arange(len(self.s)))), shape=(len(self.s),) * 2)

    def hops(self, terms):
        s, rows, cols, vals = self.s, [], [], []
        for i, j, t in terms:
            for a, b in ((i, j), (j, i)):                                    # one electron from b to a
                on = np.nonzero(((s >> b) & 1 == 1) & ((s >> a) & 1 == 0))[0]
                new = s[on] ^ (1 << a) ^ (1 << b)
                lo, hi = min(a, b), max(a, b)
                between = (s[on] >> (lo + 1)) & ((1 << (hi - lo - 1)) - 1)
                sign = 1 - 2 * (np.bitwise_count(between.astype(np.uint64)).astype(int) % 2)
                rows.append(np.searchsorted(s, new))
                cols.append(on)
                vals.append(t * sign)
        return sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(len(s),) * 2)

    def with_swap(self, w0, w1, turn):
        """`turn` is the split of the swap's two levels in beats"""
        one = sp.identity(len(self.s), format="csr")
        return sp.bmat([[self.steps + w0 * self.zero, -0.5 * turn * one], [-0.5 * turn * one, self.steps + w1 * self.zero]], format="csr")


def lowest(H, k=1, P=None, sign=1):
    """the lowest k levels, of all states or of those that the mirror P keeps (+) or turns over (-)"""
    n = H.shape[0]
    v0 = np.random.default_rng(5).standard_normal(n)
    if P is None:
        op = H
    else:
        far = 4.0 * abs(H).sum(1).max()

        def act(v):
            v = v.ravel()
            x = 0.5 * (v + sign * (P @ v))
            y = H @ x
            return 0.5 * (y + sign * (P @ y)) + far * (v - x)
        op = spla.LinearOperator((n, n), matvec=act, dtype=float)
        v0 = 0.5 * (v0 + sign * (P @ v0))
    e, v = spla.eigsh(op, k=k, which="SA", tol=1e-11, ncv=min(n - 1, max(60, 6 * k)), v0=v0, maxiter=20000)
    o = np.argsort(e)
    return e[o], v[:, o]


def add_electron(full, less, wave):
    """the wave filled once more: from the states with n - 1 electrons to those with n"""
    rows, cols, vals = [], [], []
    for i, c in enumerate(wave):
        if abs(c) < 1e-14:
            continue
        on = np.nonzero((less.s >> i) & 1 == 0)[0]
        before = less.s[on] & ((1 << i) - 1)
        rows.append(np.searchsorted(full.s, less.s[on] | (1 << i)))
        cols.append(on)
        vals.append(c * (1 - 2 * (np.bitwise_count(before.astype(np.uint64)).astype(int) % 2)))
    return sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(len(full.s), len(less.s)))


def quiet(M, name, paces=PACES):
    w0, w1 = SWINGS[name]
    parts = {n: Filled(M, n) for n in (M - 1, M, M + 1, M + 2)}
    two = sp.identity(2, format="csr")
    still = max(np.linalg.svd(D(w, M), compute_uv=False)[-1] for w in np.linspace(w0, w1, 201))
    gap = min(np.linalg.svd(D(w, M), compute_uv=False)[-2] for w in np.linspace(w0, w1, 201))
    end = ends((w0 + w1) / 2, M)[0]
    rows = []
    for N in paces:
        turn = 2 * np.pi / N
        H = {n: p.with_swap(w0, w1, turn) for n, p in parts.items()}
        P = sp.kron(two, parts[M].mirror, format="csr")
        assert abs(P @ H[M] - H[M] @ P).max() < 1e-12
        ep, vp = lowest(H[M], 1, P, +1)
        em, vm = lowest(H[M], 1, P, -1)
        e1, v1 = lowest(H[M - 1], 2)
        both, _ = lowest(H[M + 1], 1)
        more, _ = lowest(H[M + 2], 1)
        put = sp.kron(two, add_electron(parts[M], parts[M - 1], end), format="csr") @ v1[:, 0]
        bare = float((vp[:, 0] @ put) ** 2 + (vm[:, 0] @ put) ** 2)
        rows.append(dict(beats=N, leak=float(abs(ep[0] - em[0]) / 2), leave=float(more[0] - both[0]), bare=bare, split=float(e1[1] - e1[0]),
                         split_bare=turn, ends_alike=float(abs(both[0] - e1[0]))))
    return dict(places=M, swing=name, still_leak=float(still), still_gap=float(gap), rows=rows)


# ------------------------------------------------------------------ part 3
def alike(M, w0, w1):
    """how alike the filled rows for the two zeros are: the overlap of their lowest states, both ends left empty"""
    a, b = (np.linalg.eigh(table(w, M))[1][:, :M - 1] for w in (w0, w1))
    return float(abs(np.linalg.det(a.T @ b)))


def longer(M):
    """one more length of row, added to what is stored"""
    f = os.path.join(HERE, "out", "row.json")
    out, t0 = json.load(open(f)), time.time()
    out["quiet"] = [q for q in out["quiet"] if q["places"] != M]
    for name in SWINGS:
        q = quiet(M, name)
        out["quiet"].append(q)
        show(q, t0)
    json.dump(out, open(f, "w"), indent=1)


def show(q, t0):
    print(f"{q['places']} places, swing {q['swing']}: still row leaks at most {q['still_leak']:.3e}, its gap {q['still_gap']:.3f}; {time.time()-t0:.0f} s")
    for r in q["rows"]:
        print("   {beats:5d} beats a turn: leak {leak:.3e}, to leave {leave:.3f}, bare end wave {bare:.3f}, the swap's split {split:.2e} of {split_bare:.2e}".format(**r), flush=True)


def main():
    t0 = time.time()
    out = dict(film={}, quiet=[], alike={})
    for name, (w0, w1) in SWINGS.items():
        out["film"][name] = [film(N, w0, w1) for N in (1, 10, 30, 60, 100, 200)]
        print(f"film, zero moved by {name} beat:")
        for r in out["film"][name]:
            print("   {beats:4d} beats: thrown out {thrown_out:.2e}; with the sea filled {made:.2e} made, paid {paid:.2e} beat, {paid_each:.3f} each, least {least:.3f}".format(**r))
    for M in (4, 6, 8):
        for name in SWINGS:
            q = quiet(M, name)
            out["quiet"].append(q)
            show(q, t0)
    for M in (14, 28):
        for name, (w0, w1) in SWINGS.items():
            out["alike"][f"{M} places, {name}"] = alike(M, w0, w1)
    print("overlap of the filled rows for the two zeros:", out["alike"])
    out["seconds"] = time.time() - t0
    json.dump(out, open(os.path.join(HERE, "out", "row.json"), "w"), indent=1)


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        longer(int(sys.argv[1]))
    else:
        main()
