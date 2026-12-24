"""Face-centred net with half a turn through the faces of every second tetrahedron
(doubled cell of 8 spheres, 48 contacts).  Not worked by the parallel lane.
Question (outcome not known beforehand): do REAL (run-backwards-even) patterns of sphere
levels and contact strengths hold the two copies' rest rates equal, as on simple cubic and diamond?
The net is not two-coloured, so the two-colour identity does not apply."""
import itertools
import numpy as np
np.set_printoptions(precision=5, suppress=True, linewidth=170)
a = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) / 2.0          # primitive vectors (cube side 1)
dirs = [np.array(v) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, -1, 0), (0, 1, -1), (-1, 0, 1))]   # in primitive coords
cells = [np.array(c) for c in itertools.product((0, 1), repeat=3)]
cid = {tuple(c): i for i, c in enumerate(cells)}
bonds = [(tuple(c), di) for c in cells for di in range(6)]       # bond from site c along dirs[di]
bid = {b: i for i, b in enumerate(bonds)}
def bond_of(p, q):
    """bond index and orientation for neighbouring integer points p -> q"""
    dv = np.array(q) - np.array(p)
    for di, dd in enumerate(dirs):
        if np.array_equal(dv, dd):
            return bid[(tuple(np.mod(p, 2)), di)]
        if np.array_equal(dv, -dd):
            return bid[(tuple(np.mod(q, 2)), di)]
    raise ValueError
# triangles: faces of up tetrahedra {p, p+a1, p+a2, p+a3} (half a turn) and down tetrahedra {p, p-a1, p-a2, p-a3} (none)
eqs, rhs = [], []
E3 = np.eye(3, dtype=int)
for c in cells:
    for sgn, flux in ((1, 1), (-1, 0)):
        verts = [c] + [c + sgn * E3[i] for i in range(3)]
        for tri in itertools.combinations(range(4), 3):
            row = np.zeros(len(bonds), dtype=int)
            for (i, j) in itertools.combinations(tri, 2):
                row[bond_of(verts[i], verts[j])] ^= 1
            eqs.append(row); rhs.append(flux)
A = np.array(eqs) % 2; b = np.array(rhs) % 2
# Gaussian elimination over GF(2)
M = np.concatenate([A, b[:, None]], axis=1).astype(int)
r = 0; piv = []
for col in range(len(bonds)):
    rows = [i for i in range(r, M.shape[0]) if M[i, col]]
    if not rows:
        continue
    M[[r, rows[0]]] = M[[rows[0], r]]
    for i in range(M.shape[0]):
        if i != r and M[i, col]:
            M[i] ^= M[r]
    piv.append(col); r += 1
consistent = not any(M[i, :-1].sum() == 0 and M[i, -1] for i in range(M.shape[0]))
print("sign pattern exists on the doubled cell:", consistent, " rank", r)
s = np.zeros(len(bonds), dtype=int)
for i, col in enumerate(piv):
    s[col] = M[i, -1]
sign = 1 - 2 * s

def H(k, dstrength=None, level=None):
    h = np.zeros((8, 8), complex)
    for bi, (c, di) in enumerate(bonds):
        q = np.array(c) + dirs[di]
        j = cid[tuple(np.mod(q, 2))]; i = cid[c]
        rvec = dirs[di] @ a
        amp = sign[bi] * (1 + (dstrength[bi] if dstrength is not None else 0)) * np.exp(1j * k @ rvec)
        h[i, j] += amp; h[j, i] += np.conj(amp)
    if level is not None:
        h += np.diag(level)
    return h

# find the meeting at half filling: least gap between the 4th and 5th levels
def gap(k):
    e = np.linalg.eigvalsh(H(k)); return e[4] - e[3]
best = (9, None)
rng = np.random.default_rng(0)
grid = np.linspace(0, 2 * np.pi, 16, endpoint=False)
for kx, ky, kz in itertools.product(grid, repeat=3):
    g = gap(np.array([kx, ky, kz]))
    if g < best[0]: best = (g, np.array([kx, ky, kz]))
k = best[1]; step = 0.2
for it in range(600):
    cur = gap(k); mv = None
    for sft in itertools.product((-1, 0, 1), repeat=3):
        kk = k + step * np.array(sft); g = gap(kk)
        if g < cur - 1e-15: cur, mv = g, kk
    if mv is None: step /= 2
    else: k = mv
    if step < 1e-11: break
e, v = np.linalg.eigh(H(k))
print("meeting place k/pi =", np.round(k / np.pi, 6), " levels there:", np.round(e, 8))
E0 = np.mean(e[np.abs(e - e[3]) < 1e-6])
Zs = v[:, np.abs(e - E0) < 1e-6]
print("number of levels meeting:", Zs.shape[1], " at level", round(E0, 8))
G = []
for i in range(3):
    q = np.zeros(3); q[i] = 1e-6
    G.append(Zs.conj().T @ ((H(k + q) - H(k - q)) / 2e-6) @ Zs)
n = Zs.shape[1]
v2 = np.real(np.trace(G[0] @ G[0])) / n
worst = max(np.abs(G[i] @ G[j] + G[j] @ G[i] - 2 * v2 * (i == j) * np.eye(n)).max() for i in range(3) for j in range(3))
print("one speed:", round(np.sqrt(v2), 6), " slopes' relation holds to", f"{worst:.1e}")
Gn = [g / np.sqrt(v2) for g in G]
def split(V):
    R = V.copy(); L = V.copy()
    for i in range(3):
        R = (R - Gn[i] @ R @ Gn[i]) / 2; L = (L + Gn[i] @ L @ Gn[i]) / 2
    return R, L, V - R - L
flat = lambda Mx: np.concatenate([Mx.real.ravel(), Mx.imag.ravel()])
def fam(mats, name):
    Rs = [split(V)[0] for V in mats]
    nr = int(np.sum(np.linalg.svd(np.array([flat(x) for x in Rs]), compute_uv=False) > 1e-7))
    N = np.array([flat(V - split(V)[0] - np.trace(split(V)[1]) / n * np.eye(n)) for V in mats])   # non-rest part, a uniform shift of level allowed
    u, sv, vt = np.linalg.svd(N.T, full_matrices=True)
    co = vt[int(np.sum(sv > 1e-7)):]
    cl = [sum(c * V for c, V in zip(cc, mats)) for cc in co]
    cl = [split(x)[0] for x in cl if np.abs(split(x)[0]).max() > 1e-7]
    nc = int(np.sum(np.linalg.svd(np.array([flat(x) for x in cl]), compute_uv=False) > 1e-7)) if cl else 0
    # contrast of the copies over mixtures of clean links
    best = 0.0
    rg = np.random.default_rng(4)
    for t in range(3000 if cl else 0):
        w = rg.normal(size=len(cl))
        Mx = sum(x * y for x, y in zip(w, cl))
        ev = np.sort(np.abs(np.linalg.eigvalsh((Mx + Mx.conj().T) / 2)))
        best = max(best, (ev[-1] - ev[0]) / (ev[-1] + ev[0]))
    print(f"{name:40s}: rest-rate parts {nr}, clean links {nc}, largest contrast of the copies over mixtures {best:.2e}")
    return cl
lev = [Zs.conj().T @ np.diag(np.eye(8)[i]).astype(complex) @ Zs for i in range(8)]
con = []
for bi in range(len(bonds)):
    d = np.zeros(len(bonds)); d[bi] = 1e-6
    con.append(Zs.conj().T @ ((H(k, d) - H(k, -d)) / 2e-6) @ Zs)
fam(lev, "levels on the 8 spheres")
fam(con, "real strengths of the 48 contacts")
fam(lev + con, "both together")
