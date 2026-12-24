"""Simple cubic, a two-state unit turned by half a turn about the contact it crosses
(the branch's line H8a): eight two-part meetings at the zone corners, four of each hand.
Doubled cell: 8 spheres x 2 states = 16 levels, all meeting at k = 0.
Questions: how many four-part copies after a link, how they group (1+3?), and whether
run-backwards-even patterns can give the groups different rest rates.  Fixed 16x16 matrices."""
import itertools
import numpy as np
np.set_printoptions(precision=5, suppress=True, linewidth=170)
sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
I2 = np.eye(2, dtype=complex)
sites = [np.array(s) for s in itertools.product((0, 1), repeat=3)]
idx = {tuple(s): i for i, s in enumerate(sites)}
E3 = np.eye(3, dtype=int)
def add(h, a, dvec, mat, k):
    """hop from sphere a (cell coords) to a+dvec with 2x2 matrix mat (and its reverse)"""
    b = tuple(np.mod(np.array(a) + dvec, 2)); i = idx[tuple(a)]; j = idx[b]
    blk = mat * np.exp(1j * k @ dvec)
    h[2 * i:2 * i + 2, 2 * j:2 * j + 2] += blk
    h[2 * j:2 * j + 2, 2 * i:2 * i + 2] += blk.conj().T
def H0(k):
    h = np.zeros((16, 16), complex)
    for a in sites:
        for i in range(3):
            add(h, a, E3[i], -1j * sig[i], k)
    return h
k0 = np.zeros(3)
e = np.linalg.eigvalsh(H0(k0)); print("levels at k=0 of the doubled cell:", np.round(np.unique(np.round(e, 9)), 9), "(16 of them)")
G = [(H0(k0 + 1e-6 * E3[i]) - H0(k0 - 1e-6 * E3[i])) / 2e-6 for i in range(3)]
worst = max(np.abs(G[i] @ G[j] + G[j] @ G[i] - 8 * (i == j) * np.eye(16)).max() for i in range(3) for j in range(3))
print("slopes: one speed 2, relation holds to", f"{worst:.1e}")
Gn = [g / 2 for g in G]
def split(V):
    R = V.copy(); L = V.copy()
    for i in range(3):
        R = (R - Gn[i] @ R @ Gn[i]) / 2; L = (L + Gn[i] @ L @ Gn[i]) / 2
    return R, L, V - R - L
flat = lambda M: np.concatenate([M.real.ravel(), M.imag.ravel()])
def rates(R):
    ev = np.sort(np.abs(np.linalg.eigvalsh((R + R.conj().T) / 2)))
    return ev[::4]
# run backwards for a spin-like two-state unit: T = i sigma_y K
sy = np.kron(np.eye(8), 1j * sig[1])
Trev = lambda V: sy @ V.conj() @ sy.conj().T
print("plain matrix is even under run-backwards at k=0:", np.abs(Trev(H0(k0)) - H0(k0)).max() < 1e-12)
fam = {}
fam["level on a sphere (8)"] = []
for a in sites:
    h = np.zeros((16, 16), complex); i = idx[tuple(a)]; h[2 * i:2 * i + 2, 2 * i:2 * i + 2] = I2; fam["level on a sphere (8)"].append(h)
fam["contact strength, turn kept (24)"] = []
for a in sites:
    for i in range(3):
        h = np.zeros((16, 16), complex); add(h, a, E3[i], -1j * sig[i], k0); fam["contact strength, turn kept (24)"].append(h)
fam["second-neighbour plain hop (48)"] = []
for a in sites:
    for (i, j) in ((0, 1), (1, 2), (0, 2)):
        for sj in (1, -1):
            h = np.zeros((16, 16), complex); add(h, a, E3[i] + sj * E3[j], I2, k0); fam["second-neighbour plain hop (48)"].append(h)
fam["a field on the unit at a sphere (24, run-backwards-odd)"] = []
for a in sites:
    for x in range(3):
        h = np.zeros((16, 16), complex); i = idx[tuple(a)]; h[2 * i:2 * i + 2, 2 * i:2 * i + 2] = sig[x]; fam["a field on the unit at a sphere (24, run-backwards-odd)"].append(h)
def clean(mats):
    N = np.array([flat(V - split(V)[0] - np.trace(V) / 16 * np.eye(16)) for V in mats])
    u, sv, vt = np.linalg.svd(N.T, full_matrices=True)
    co = vt[int(np.sum(sv > 1e-7)):]
    cl = [split(sum(c * V for c, V in zip(cc, mats)))[0] for cc in co]
    cl = [x for x in cl if np.abs(x).max() > 1e-7]
    if not cl: return []
    C = np.array([flat(x) for x in cl]); u, sv, vt = np.linalg.svd(C, full_matrices=False)
    return [sum(a * b for a, b in zip(u[:, i] / sv[i], cl)) for i in range(int(np.sum(sv > 1e-7)))]
def spread(cl, trials=3000):
    rg = np.random.default_rng(2); best = (0, None)
    for t in range(trials):
        w = rg.normal(size=len(cl)); r = rates(sum(x * y for x, y in zip(w, cl)))
        c = (r[-1] - r[0]) / (r[-1] + r[0])
        if c > best[0]: best = (c, r)
    return best
for name, mats in fam.items():
    par_e = max(np.abs(Trev(V) - V).max() for V in mats); par_o = max(np.abs(Trev(V) + V).max() for V in mats)
    nr = int(np.sum(np.linalg.svd(np.array([flat(split(V)[0]) for V in mats]), compute_uv=False) > 1e-7))
    cl = clean(mats)
    b = spread(cl) if cl else (0, None)
    print(f"{name:52s} {'even' if par_e < 1e-9 else ('odd' if par_o < 1e-9 else 'mixed')}: rest-rate parts {nr}, clean links {len(cl)}, largest contrast among the four copies {b[0]:.3f}", "" if b[1] is None else f"rates {np.round(b[1], 3)}")
even_all = fam["level on a sphere (8)"] + fam["contact strength, turn kept (24)"] + fam["second-neighbour plain hop (48)"]
cl = clean(even_all); b = spread(cl)
print(f"all run-backwards-even families together: clean links {len(cl)}, largest contrast {b[0]:.3f}, rates there {np.round(b[1], 3)}")
# single objects
eps = np.array([(-1.0) ** s.sum() for s in sites])
def rep(name, V):
    R, L, rem = split(V); n = lambda M: np.sqrt(np.real(np.trace(M @ M.conj().T)))
    print(f"  {name:66s} rest {n(R):6.3f} level {n(L - np.trace(L) / 16 * np.eye(16)):6.3f} rem {n(rem):6.3f} | four copies' rates {np.round(rates(R), 4)}")
print("single objects:")
rep("two-colour level", sum(eps[i] * fam["level on a sphere (8)"][i] for i in range(8)))
h = np.zeros((16, 16), complex)
for a in sites:
    for (i, j) in ((0, 1), (1, 2), (0, 2)):
        for sj in (1, -1):
            add(h, a, E3[i] + sj * E3[j], (-1.0) ** a.sum() * I2 / 2, k0)   # each pair counted from both ends -> /2
rep("two-colour sign on the twelve second-neighbour hops", h)
h2 = sum(eps[i] * fam["level on a sphere (8)"][i] for i in range(8)) - h / 12
rep("two-colour level on (a sphere minus the mean of its 12 second neighbours)", h2)
h3 = sum(eps[i] * fam["level on a sphere (8)"][i] for i in range(8)) + h / 4
rep("two-colour level on (a sphere plus a quarter of the sum of its 12 second neighbours... i.e. +3 x mean)", h3)
