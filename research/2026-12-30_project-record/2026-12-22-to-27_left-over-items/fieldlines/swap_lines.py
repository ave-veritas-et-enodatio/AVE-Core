"""Lines alone (no charge) on the five voxels of a foam swap: the gap above the lowest level while the new wall grows, and what a sudden opening costs."""
import itertools, sys, importlib.util, io, contextlib
import numpy as np
C = list(itertools.combinations(range(5), 2)); new = C.index((3, 4)); rng = np.random.default_rng(5)
order = {v: rng.permutation([i for i, c in enumerate(C) if v in c]).tolist() for v in range(5)}
every = (np.arange(1 << 10)[None, :] >> np.arange(10)[:, None]) & 1
ok = np.all([every[[i for i, c in enumerate(C) if v in c]].sum(0) % 2 == 0 for v in range(5)], 0)
S = np.flatnonzero(ok); at = {int(w): k for k, w in enumerate(S)}
def sign(i, w): return (-1) ** (sum((w >> j) & 1 for v in C[i] for j in order[v][:order[v].index(i)]) & 1)
def ring(vs):
    W = np.zeros((len(S),) * 2, complex); f = 1
    for a, b in zip(vs, vs[1:] + vs[:1]): f *= -1j if a < b else 1j
    for w, k in at.items():
        s, u = f, w
        for p in zip(vs, vs[1:] + vs[:1]):
            i = C.index(tuple(sorted(p))); s *= sign(i, u); u ^= 1 << i
        W[at[u], k] = s
    return W
rings = [list(r) for r in itertools.combinations(range(5), 3)]
W = {tuple(r): ring(r) for r in rings}
assert max(abs(w - w.conj().T).max() for w in W.values()) < 1e-12
fresh = [r for r in W if 3 in r and 4 in r]
n = np.array([[(w >> i) & 1 for w in S] for i in range(10)], float)
print("states", len(S), "| all ten rings can be right at once, lowest of -sum:", np.linalg.eigvalsh(-sum(W.values()))[0], "| all wrong at once:", np.linalg.eigvalsh(sum(W.values()))[0])
for K, u in ((9.4, .04), (1., .04), (.1, .04), (.1, .5)):
    row, first = [], None
    for x in np.geomspace(.02, 1, 60):
        a = x * x
        H = np.diag(u * (n.sum(0) - n[new]) + u / a * n[new]).astype(complex) - K * sum((a if r in fresh else 1) * w for r, w in W.items())
        e, v = np.linalg.eigh(H); first = v[:, 0] if first is None else first
        row.append((e[1] - e[0], x))
    g, x = min(row)
    print(f"ring {K}, line {u}: smallest gap {g:.3f} hop at a wall side of {x:.2f} (two-way switch by hand {np.sqrt(12*u*K):.3f} at {(u/6/K)**.25:.2f}); a sudden opening costs {np.real(first.conj()@H@first)-e[0]:.2f} hop, three rings are {3*K:.2f}")
