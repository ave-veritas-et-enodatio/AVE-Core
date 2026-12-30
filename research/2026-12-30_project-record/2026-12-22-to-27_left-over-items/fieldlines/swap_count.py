"""The odd-or-even count of lines when a foam swaps neighbors. Five voxels: three round a seam that shrinks to a point (A, B, C), one at each end of it (top, bottom). Nine contacts become ten.
Two charges, room for one on a voxel; the rule for lines (a crossing counts minus if the lines at the ports before it are odd in number); a random order of the ports on every voxel.
The new contact opens with a wall whose side grows from 0.02 to 1. Only a check by hand, exact on this piece."""
import itertools, sys
import numpy as np
V, C = 5, list(itertools.combinations(range(5), 2))
new = C.index((3, 4))                                   # 0 1 2 = round the seam, 3 = top, 4 = bottom
rng = np.random.default_rng(5)
def order(where):
    o = {}
    for v in range(V):
        old = [i for i, c in enumerate(C) if v in c and i != new]
        old = rng.permutation(old).tolist()
        if v in C[new]: old.insert(where, new)
        o[v] = old
    return o
every = (np.arange(1 << 10)[None, :] >> np.arange(10)[:, None]) & 1
pairs = list(itertools.combinations(range(V), 2))
at = np.array([every[[i for i, c in enumerate(C) if v in c]].sum(0) & 1 for v in range(V)])
states = [(c, w) for c in pairs for w in range(1 << 10) if all(at[v][w] == (v in c) for v in range(V))]
where = {s: i for i, s in enumerate(states)}
def sign(o, i, w):
    n = 0
    for v in C[i]:
        for j in o[v][:o[v].index(i)]: n += (w >> j) & 1
    return 1 - 2 * (n & 1)
def crossing(o, i):
    T = np.zeros((len(states),) * 2)
    a, b = C[i]
    for (c, w), k in where.items():
        if b in c and a not in c:
            T[where[tuple(sorted(set(c) - {b} | {a})), w ^ (1 << i)], k] = sign(o, i, w)
    return T
def ring(o, vs):
    """A charge led round the ring, lines only."""
    W = np.zeros((len(states),) * 2)
    steps = [C.index(tuple(sorted(p))) for p in zip(vs, vs[1:] + vs[:1])]
    for (c, w), k in where.items():
        s, u = 1, w
        for i in steps:
            s *= sign(o, i, u); u ^= 1 << i
        W[where[c, u], k] = s
    return W
def direct(vs):                                         # quarter turns: +i from the higher to the lower number, -i back
    f = 1
    for a, b in zip(vs, vs[1:] + vs[:1]): f *= 1j if a < b else -1j
    return f
rings = [list(r) for r in itertools.combinations(range(V), 3)]
fresh = [r for r in rings if 3 in r and 4 in r]
print("states", len(states), "rings of three", len(rings), "with the new contact", len(fresh))
for place in (0, 1, 3):
    o = order(place)
    T = [crossing(o, i) for i in range(10)]
    X = [1j * t - 1j * t.T for t in T]                  # each crossing counts a quarter of a turn
    W = {}
    for r in rings:
        w = ring(o, r) * 1
        w = w * direct(r)
        if abs(w - w.conj().T).max() > 1e-12: w = w * 1j
        W[tuple(r)] = w
    herm = max(abs(w - w.conj().T).max() for w in W.values()); sq = max(abs(w @ w - np.eye(len(states))).max() for w in W.values())
    comm = max(abs(w @ x - x @ w).max() for w in W.values() for x in X)
    comm2 = max(abs(w @ x - x @ w).max() for w in W.values() for x in W.values())
    print("new contact counted at place", place, "| ring moves come back twice to one:", sq < 1e-12, "| they do not mind crossings:", comm < 1e-12, "| nor each other:", comm2 < 1e-12)
    odd = np.array([(w >> new) & 1 for c, w in states], float)
    # 1. a contact that is even can be left out without touching a sign: same matrix elements with the new contact anywhere in the order
    even = np.flatnonzero(odd == 0)
    H9 = -sum(X[i] for i in range(10) if i != new)
    print("   crossings of the nine old contacts never change the new one's count:", abs(H9[np.ix_(np.flatnonzero(odd == 1), even)]).max() == 0)
    if place == 0: ref = np.linalg.eigvalsh(H9[np.ix_(even, even)])
    else: print("   levels with the new contact shut do not depend on where it is counted:", abs(np.linalg.eigvalsh(H9[np.ix_(even, even)]) - ref).max())
    # 2. open it slowly
    for K, u in ((3.0, .05), (.5, .5), (.1, .05), (.1, .5)):
        row = []
        for x in (.02, .05, .1, .15, .2, .3, .4, .5, .7, 1):
            a = x * x
            H = H9 - a * X[new] + u / a * np.diag(odd) + u * np.diag(np.array([bin(w & ~(1 << new)).count("1") for c, w in states], float))
            H = H - K * sum((a if r in fresh else 1) * W[tuple(r)] for r in rings)
            e = np.linalg.eigvalsh(H)
            row.append((x, e[0], e[1] - e[0]))
        print("   ring", K, "line", u, "| gap above the lowest level as the wall grows:", " ".join(f"{x:g}:{g:.3f}" for x, _, g in row))
