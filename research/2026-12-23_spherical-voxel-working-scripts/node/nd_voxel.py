"""One node by itself: a pointer of n numbers that ties 2 k two-part waves in pairs. The levels used in lines Q944 to Q948, and a check of them.

  H = -V/2 sum over a of Q_a^2 + W/2 C.   Q_a = (i/8) x^T M_a x, with 8 k real waves x and n real matrices M_a that anticommute, M_a^2 = -1. C is the sum
of the squares of the n (n - 1) / 2 turns of the pointer, (i/8) x^T M_a M_b x. The Q_a and the turns together are all turns of n + 1 directions, so
every level is a difference of two sums of squares. `levels` gives, above the lowest state:
  first   the pointer's first turn                 one      one wave added or taken away
  tie     2 one - first, what holds a pair together and, in the mean over neighbors, the strength U of the pull into step
  share   of a wave added to a turned pointer, the part that leaves the node in its lowest state with one wave more
  other   the level of the rest of that part, above the lowest state
`levels_split` does the same for ten numbers with charging energies of their own for six of them (W6) and for four (W4).

nd_voxel.py        checks `levels` on nodes small enough to be written out, up to 16 places that can be full or empty. Writes out/voxel.json."""
import itertools, json, os, sys, time

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh

HERE = os.path.dirname(os.path.abspath(__file__))


def levels(n, k, V=1., W=0.):
    first = (n - 1) / 2 * (V + W)
    one = V / 2 * (k + (3 * n - 4) / 4) + W * n * (n - 1) / 16
    return {"first": first, "one": one, "tie": 2 * one - first, "share": (k + n - 1) / (n * k), "other": one + n * (V + W) / 2, "lowest": -V / 2 * k * (k + n - 1)}


def levels_split(k, V=1., W=0., W6=0., W4=0.):
    """Ten numbers, six of them and four with a charging energy of their own. For each of the two sorts of turn: its level, the tie, the share, and
    the rest of the wave's level as a list of (part, level)."""
    n, f = 10, (k + 9) / (10 * k)
    one = V / 2 * (k + 6.5) + W * 45 / 8 + W6 * 15 / 8 + W4 * 3 / 4
    weigh = {16: n * f, 144: (160 - 16 * n * f) / 144}       # how much a wave added to a turned pointer gives to each of the two sets of levels
    out = {}
    for name, m, turn, far in (("six", 6, 5 / 2 * W6, 3 * W6), ("four", 4, 3 / 2 * W4, 2 * W4)):
        first = 9 / 2 * (V + W) + turn
        near = (1 - m / n) * weigh[144] / m                   # the same strands and labels as the lowest, but the pointer still turned
        up = one + 5 * (V + W)
        out[name] = {"first": first, "tie": 2 * one - first, "share": f, "rest": [(near, up), (1 - f - near, up + far)]}
    return one, out


def anticommuting(n, D):
    """n real antisymmetric D x D matrices that anticommute, as products of small ones; copies side by side where D holds more than one set."""
    I, E, X, Z = np.eye(2), np.array([[0., 1], [-1, 0]]), np.array([[0., 1], [1, 0]]), np.diag([1., -1])
    size = 2
    while True:
        m = int(np.log2(size))
        words = [w for w in itertools.product(range(4), repeat=m) if w.count(1) % 2]      # an odd number of E: antisymmetric
        clash = lambda a, b: sum(x and y and x != y for x, y in zip(a, b)) % 2
        def go(have, rest):
            if len(have) == n:
                return have
            for i, w in enumerate(rest):
                got = go(have + [w], [v for v in rest[i + 1:] if clash(w, v)])
                if got:
                    return got
        found = go([], words)
        if found:
            break
        size *= 2
    assert D % size == 0
    out = []
    for w in found:
        M = np.eye(1)
        for c in w:
            M = np.kron(M, (I, E, X, Z)[c])
        out.append(np.kron(M, np.diag(np.resize([1., -1.] if n == 3 else [1.], D // size))))      # with three numbers a set and its mirror image differ, so take both
    return out


def real_waves(places):
    Z, X, Y, I = sp.diags([1., -1.]), sp.csr_matrix([[0, 1.], [1, 0]]), sp.csr_matrix([[0, -1j], [1j, 0]]), sp.identity(2)
    out = []
    for p in range(places):
        for last in (X, Y):
            M = sp.identity(1)
            for q in range(places):
                M = sp.kron(M, Z if q < p else last if q == p else I, format="csr")
            out.append(M)
    return out


def check(n, k, V, W):
    D = int(8 * k)
    x, M = real_waves(D // 2), anticommuting(n, D)
    assert all(np.allclose(a @ b + b @ a, -2 * (i == j) * np.eye(D)) for i, a in enumerate(M) for j, b in enumerate(M))
    def pair(A):
        i, j = np.nonzero(np.triu(A))
        return 1j / 4 * sum(A[a, b] * (x[a] @ x[b]) for a, b in zip(i, j))
    Q = [pair(m).tocsr() for m in M]
    turns = [pair(M[a] @ M[b]).tocsr() for a in range(n) for b in range(a)]
    if D <= 16:
        c = Q[1] @ Q[0] - Q[0] @ Q[1]
        assert min(abs(c - 1j * turns[0]).max(), abs(c + 1j * turns[0]).max()) < 1e-12
    def times(v):
        out = -V / 2 * sum(q @ (q @ v) for q in Q)
        return out + (W / 2 * sum(t @ (t @ v) for t in turns) if W else 0)
    size, want = 2 ** (D // 2), levels(n, k, V, W)
    H = LinearOperator((size, size), matvec=times, dtype=complex)
    if size <= 256:
        e, U = np.linalg.eigh(np.column_stack([times(v) for v in np.eye(size, dtype=complex)]))
        low, zero, gap = e[0], U[:, 0], e[1] - e[0]
    else:
        e, U = eigsh(H, k=2, which="SA", tol=1e-11, v0=np.random.default_rng(1).normal(size=size) + 0j)
        order = np.argsort(e)
        low, zero, gap = e[order[0]], U[:, order[0]], e[order[1]] - e[order[0]]
    off = []
    norm = lambda v: float(np.linalg.norm(v))
    one = x[0] @ zero
    off.append(norm(times(one) - (low + want["one"]) * one))
    turned = Q[0] @ zero
    turned /= norm(turned)
    off.append(norm(times(turned) - (low + want["first"]) * turned))
    # a wave added to the turned pointer: the part that lies on the states with one wave more
    more = x[1] @ turned
    part = sum((np.vdot(y @ zero, more)) * (y @ zero) for y in x)
    off.append(abs(norm(part) ** 2 - want["share"]))
    rest = more - part
    if norm(rest) > 1e-9:
        off.append(norm(times(rest) - (low + want["other"]) * rest))
    # a node in step: its pointer stands in direction 0
    v = np.random.default_rng(2).normal(size=size) + 0j
    e0, U0 = eigsh(Q[0], k=1, which="LA", tol=1e-12, v0=v)
    off.append(abs(e0[0] - k))
    mean = float(np.vdot(U0[:, 0], times(U0[:, 0])).real)
    loose = float(sum(np.vdot(w, times(w)).real for w in np.eye(size)) / size) if size <= 256 else None
    if loose is not None:                                     # what pointing one way gains over waves that are not tied: k U / 2
        off.append(abs(loose - mean - k * want["tie"] / 2))
    off.append(abs(low - want["lowest"]) if not W else 0.)
    return {"numbers in the pointer": n, "k": k, "V": V, "W": W, "lowest": float(low), "next level": float(gap), "largest departure from the formulas": float(max(off))}


if __name__ == "__main__":
    start, out = time.time(), []
    cases = [(2, 1, 1, 0), (3, 1, 1, .4), (4, 1, 1, 0), (5, 1, 1, .7), (6, 1, 1, 0), (6, 1, .3, 1), (7, 1, 1, .2), (3, 2, 1, 0), (4, 2, 1, .5), (6, 2, 1, .3), (7, 2, 1, 0), (8, 2, 1, .6), (6, 3, 1, .3), (7, 3, 1, 0), (9, 4, 1, 0), (9, 4, 1, .2)]
    for c in cases:
        out.append(check(*c))
        print(out[-1], round(time.time() - start, 1), flush=True)
    # the split formulas fall back to the plain ones, and their parts add up
    one, two = levels_split(8, 1., .3)
    plain = levels(10, 8, 1., .3)
    fall = max(abs(one - plain["one"]), *(abs(two[s][q] - plain[q]) for s in two for q in ("first", "tie", "share")))
    fall = max(fall, *(abs(sum(p for p, _ in two[s]["rest"]) + two[s]["share"] - 1) for s in two), *(abs(e - plain["other"]) for s in two for _, e in two[s]["rest"]))
    json.dump({"checks": out, "largest departure": max(o["largest departure from the formulas"] for o in out), "split formulas against plain ones": fall,
               "one family on one node": levels(10, 8), "three families on one node": levels(10, 24)}, open(os.path.join(HERE, "out", "voxel.json"), "w"), indent=1)
    print("largest", max(o["largest departure from the formulas"] for o in out), "split", fall)
