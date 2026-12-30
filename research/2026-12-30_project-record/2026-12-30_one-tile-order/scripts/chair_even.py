"""Does the one-shape order make a lopsided part look even? Larger blocks (up to 64 cubes wide), steady fields only.
Steady electric field: the capacitors as a network give the bulk capacitance for each meter in every direction (3x3).
Steady magnetic field: flux runs from cube corner to cube corner through the coils, the same sum with the coils as conductors.
From both: light's pace for every direction and both waves. Unevenness = (fastest - slowest) / mean."""
import sys, json, time, numpy as np; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from chair_light import SIDES, EDGES, edge_vec, EDGEV, labels, dirs
from chair import ROT, CELLS
T0, P0 = np.zeros((24, 7, 2, 2, 2), int), np.zeros((24, 7, 2, 2, 2), int)
for g in range(24):
    for j in range(7): a, p, _ = labels(1, seed_cell=j, seed_turn=g); T0[g, j], P0[g, j] = a, p
def grow_block(m, cell, turn):
    a, p = np.array([[[turn]]]), np.array([[[cell]]])
    for _ in range(m):
        n = a.shape[0]; A, Q = T0[a, p], P0[a, p]                          # n n n 2 2 2
        a, p = (X.transpose(0, 3, 1, 4, 2, 5).reshape(2 * n, 2 * n, 2 * n) for X in (A, Q))
    return a, p
SI = np.array([[int(np.nonzero((SIDES == G.T @ s).all(1))[0][0]) for s in SIDES] for G in ROT]); EI = np.array([[EDGEV[tuple(G.T @ edge_vec(*x))] for x in EDGES] for G in ROT])
def networks(a, p, cap, coil):
    C = []
    for d in range(3):
        x = cap[p, SI[a, 2 * d]]; y = np.roll(cap[p, SI[a, 2 * d + 1]], -1, d); C.append(2 * x * y / (x + y))
    L = []
    for d in range(3):
        i, j = (d + 1) % 3, (d + 2) % 3; tot = 0
        for s, r in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
            w = coil[p, EI[a, EDGEV[tuple(edge_vec(d, s, r))]]] / 4
            if s < 0: w = np.roll(w, -1, i)
            if r < 0: w = np.roll(w, -1, j)
            tot = tot + w
        L.append(np.roll(tot, -1, d))                                      # the edge at cube c runs from corner c - e_d to corner c
    return C, L
def bulk(G):
    """bulk conductance of a repeating network of cubes with conductors G[d] along d (conjugate gradients, evened by a plain grid's own waves)"""
    n = G[0].shape[0]; k = 2 * np.pi * np.fft.fftfreq(n); lam = sum(np.meshgrid(*[2 - 2 * np.cos(k)] * 3, indexing='ij')); lam[0, 0, 0] = 1
    def pre(r): f = np.fft.fftn(r) / lam; f[0, 0, 0] = 0; return np.fft.ifftn(f).real
    def A(v):
        o = 0
        for d in range(3): f = G[d] * (np.roll(v, -1, d) - v); o = o - f + np.roll(f, 1, d)
        return o
    R = np.zeros((3, 3)); sol = []
    for e in range(3):
        b = G[e] - np.roll(G[e], 1, e); x = np.zeros_like(b); r = b.copy(); z = pre(r); q = z.copy(); rz = (r * z).sum(); r0 = np.sqrt((b**2).sum())
        for it in range(400):
            Aq = A(q); al = rz / (q * Aq).sum(); x += al * q; r -= al * Aq
            if np.sqrt((r**2).sum()) < 1e-10 * r0: break
            z = pre(r); rn = (r * z).sum(); q = z + rn / rz * q; rz = rn
        sol.append(x)
    for e in range(3):
        for d in range(3): R[d, e] = (G[d] * ((d == e) + np.roll(sol[e], -1, d) - sol[e])).mean()
    return (R + R.T) / 2
def pace(eps, mu, U):
    im = np.linalg.inv(mu); ie = np.linalg.cholesky(np.linalg.inv(eps)); r = []
    for u in U:
        X = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]]); M = ie.T @ (X.T @ im @ X) @ ie; r.append(np.sqrt(np.sort(np.linalg.eigvalsh(M))[1:]))
    return np.array(r)
if __name__ == '__main__':
    U = dirs(200, 3); out = []
    for seed in map(int, sys.argv[2:]):
        r = np.random.default_rng(seed); cap = 2.0**r.uniform(-1, 1, (7, 6)); coil = 2.0**r.uniform(-1, 1, (7, 12)); cell, turn = int(r.integers(7)), int(r.integers(24)); row = []
        a = np.zeros((2, 2, 2), int); p = a.copy()
        for j, c in enumerate(CELLS): p[tuple(c)] = j
        q = pace(*[bulk(x) for x in networks(a, p, cap, coil)], U); rows = float((q.max() - q.min()) / q.mean())
        for m in range(1, int(sys.argv[1]) + 1):
            C, L = networks(*grow_block(m, cell, turn), cap, coil); q = pace(bulk(C), bulk(L), U); row.append(float((q.max() - q.min()) / q.mean()))
        print(f'seed {seed}: neat rows of the same part {rows:.4f} | one-shape order, blocks 2, 4, 8, ... cubes wide:', [round(x, 5) for x in row], flush=True); out.append(dict(seed=seed, rows=rows, order=row))
    json.dump(out, open(f'/tmp/work/out/even_{sys.argv[2]}.json', 'w'))
