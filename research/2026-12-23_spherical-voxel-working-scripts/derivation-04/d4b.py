"""Derivation 4, follow-up to step (a): the flat branches. Counts them, finds the highest frequency more closely, and tests whether the flat
branches are vibrations confined to single ten-sphere rings of the net (its shortest closed loops), each sphere turning about the contact that
points out of the ring. Real-space linear algebra on a block of 4x4x4 cubic cells (512 spheres) with periodic walls. Units d = k_t = I = 1."""
import numpy as np, itertools
from math import sqrt, pi
from d1 import net, bonds
np.set_printoptions(precision=6, suppress=True, linewidth=220)
def skew(v): return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0.0]])
A8, B8 = net('srs8'); bl = bonds(A8, B8); N = len(B8); acell = A8[0, 0]
con = [(a, b, v) for (a, b, v) in bl if a < b]
def Cmat(k):
    C = np.zeros((36, 24), complex)
    for c, (i, j, n) in enumerate(con):
        X = -0.5*skew(n)
        C[3*c:3*c + 3, 3*i:3*i + 3] += X*np.exp(-0.5j*(k @ n)); C[3*c:3*c + 3, 3*j:3*j + 3] += X*np.exp(0.5j*(k @ n))
    return C
def w2(k): C = Cmat(np.array(k, float)); return np.linalg.eigvalsh(C.conj().T @ C)
rng = np.random.default_rng(5)
c25 = []; c50 = []
for t in range(2000):
    w = w2(2*pi/acell*rng.uniform(0, 1, 3)); c25.append(int((abs(w - 0.25) < 1e-9).sum())); c50.append(int((abs(w - 0.5) < 1e-9).sum()))
print(f"2000 random wave vectors: number of frequencies with omega^2 = 1/4: min {min(c25)}, max {max(c25)}; with omega^2 = 1/2: min {min(c50)}, max {max(c50)}")
best = (0, None)
for lab, kk in (("X (pi/a)(1,0,0)", [1, 0, 0]), ("M (pi/a)(1,1,0)", [1, 1, 0]), ("R (pi/a)(1,1,1)", [1, 1, 1]), ("(pi/2a)(1,1,1)", [.5, .5, .5]), ("(pi/2a)(1,0,0)", [.5, 0, 0]), ("(pi/2a)(1,1,0)", [.5, .5, 0])):
    w = w2(pi/acell*np.array(kk, float)); print(f"   at {lab}: top omega^2 = {w[-1]:.9f}; lowest above zero {w[w > 1e-9][0]:.6f}")
k = None; top = 0
for t in range(4000):
    kt = 2*pi/acell*rng.uniform(0, 1, 3); v = w2(kt)[-1]
    if v > top: top, k = v, kt
step = 0.2
for it in range(4000):
    kt = k + step*rng.normal(size=3); v = w2(kt)[-1]
    if v > top: top, k = v, kt
    elif it % 200 == 199: step *= 0.6
print(f"highest omega^2 after a random search and refinement: {top:.12f} at k a/pi = {np.round((k*acell/pi) % 2, 6)}   (8/7 = {8/7:.12f})")

# real-space block
L = 4; cells = list(itertools.product(range(L), repeat=3)); idx = {(s, c): n for n, (s, c) in enumerate((s, c) for c in cells for s in range(N))}
nbr = {}                                                     # (sphere, cell) -> list of (neighbour index, unit vector, true lattice offset of the cell)
Ainv = np.linalg.inv(A8)
for (s, c) in idx:
    lst = []
    for (a, b, v) in bl:
        if a != s: continue
        off = np.rint((v - (B8[b] - B8[a])) @ Ainv).astype(int)
        lst.append((idx[(b, tuple((np.array(c) + off) % L))], v, off))
    assert len(lst) == 3; nbr[idx[(s, c)]] = lst
NS = len(idx); D = np.zeros((3*NS, 3*NS))
for i in range(NS):
    for (j, n, off) in nbr[i]:
        P = 0.25*(np.eye(3) - np.outer(n, n)); D[3*i:3*i + 3, 3*i:3*i + 3] += P; D[3*i:3*i + 3, 3*j:3*j + 3] += P
assert np.allclose(D, D.T)
ev = np.linalg.eigvalsh(D); n25 = int((abs(ev - 0.25) < 1e-9).sum()); n50 = int((abs(ev - 0.5) < 1e-9).sum())
print(f"block of {L}^3 cells, {NS} spheres: frequencies with omega^2 = 1/4: {n25} (4 per cell would be {4*L**3}); with omega^2 = 1/2: {n50}; highest omega^2 in the block {ev[-1]:.9f}")
# ten-rings through sphere 0: closed walks of length 10 with no repeated sphere and zero net displacement
rings = set()
def walk(path, disp):
    i = path[-1]
    for (j, n, off) in nbr[i]:
        if len(path) == 10:
            if j == path[0] and np.linalg.norm(disp + n) < 1e-9:
                r = tuple(path); m_ = min(range(10), key=lambda t: r[t]); r1 = r[m_:] + r[:m_]; r2 = (r1[0],) + tuple(reversed(r1[1:])); rings.add(min(r1, r2))
            continue
        if j in path: continue
        walk(path + [j], disp + n)
allrings = set()
for start in range(NS):
    rings = set(); walk([start], np.zeros(3)); allrings |= rings
    if start == 0:
        print(f"ten-sphere rings through one sphere: {len(rings)}")
        short = [l for l in range(3, 10) if any(True for _ in [0])]
allrings = sorted(allrings); print(f"distinct ten-sphere rings in the block: {len(allrings)} = {len(allrings)/L**3:.1f} per cubic cell of 8 spheres")
# shortest closed loop is ten: no closed walk without repeats shorter than 10
def shorter(start, maxlen):
    found = []
    def w(path, disp):
        i = path[-1]
        for (j, n, off) in nbr[i]:
            if j == path[0] and len(path) >= 3 and np.linalg.norm(disp + n) < 1e-9: found.append(len(path))
            if j in path or len(path) >= maxlen: continue
            w(path + [j], disp + n)
    w([start], np.zeros(3)); return sorted(set(found))
print("lengths of closed loops through one sphere, up to 10:", shorter(0, 10))

def ring_modes(r):
    """restrict the equations to turns about the outward contact of each ring sphere; return eigenvalues, eigenvectors (amplitudes), outward axes"""
    out = []
    for t, i in enumerate(r):
        o = [(j, n) for (j, n, off) in nbr[i] if j not in (r[t - 1], r[(t + 1) % 10])]; assert len(o) == 1; out.append(o[0][1])
    M = np.zeros((10, 10))
    for a, i in enumerate(r):
        for b, j in enumerate(r): M[a, b] = out[a] @ D[3*i:3*i + 3, 3*j:3*j + 3] @ out[b]
    w, V = np.linalg.eigh(M); return w, V, out
r = allrings[0]; w, V, out = ring_modes(r)
print("one ring: restricted frequencies omega^2:", np.round(w, 6))
pos = {}                                                     # unwrapped positions along the ring
p = np.zeros(3); pts = [p.copy()]
for t in range(9):
    n = [n for (j, n, off) in nbr[r[t]] if j == r[t + 1]][0]; p = p + n; pts.append(p.copy())
pts = np.array(pts); ctr = pts.mean(axis=0)
print(f"   size of the ring: largest distance between two of its spheres {max(np.linalg.norm(a - b) for a in pts for b in pts):.4f} d; mean distance from its centre {np.mean(np.linalg.norm(pts - ctr, axis=1)):.4f} d; outward contacts point away from the centre: {[bool((pts[t] - ctr) @ out[t] > 0) for t in range(10)]}")
for target in (0.25, 0.5):
    sel = [q for q in range(10) if abs(w[q] - target) < 1e-9]
    print(f"   omega^2 = {target}: {len(sel)} of the ten restricted modes")
    for q in sel:
        th = np.zeros(3*NS)
        for t, i in enumerate(r): th[3*i:3*i + 3] = V[t, q]*out[t]
        res = D @ th - target*th; on = np.array(sorted(set(range(NS)) - set(r)))
        print(f"      amplitudes round the ring {np.round(V[:, q]/np.abs(V[:, q]).max(), 4)}; residual of the full equations over all {NS} spheres {np.abs(res).max():.1e}; largest push on a sphere outside the ring {max(np.abs((D @ th)[3*i:3*i+3]).max() for i in on):.1e}; sum of amplitude times axis (total angular momentum per unit rate) {np.round(sum(V[t, q]*out[t] for t in range(10)), 6)}")
# do the ring vibrations account for all the flat-branch modes?
for target, nflat in ((0.25, n25), (0.5, n50)):
    vecs = []
    for r in allrings:
        w, V, out = ring_modes(r)
        for q in range(10):
            if abs(w[q] - target) < 1e-9:
                th = np.zeros(3*NS)
                for t, i in enumerate(r): th[3*i:3*i + 3] = V[t, q]*out[t]
                assert np.abs(D @ th - target*th).max() < 1e-9; vecs.append(th)
    rk = np.linalg.matrix_rank(np.array(vecs), tol=1e-8)
    print(f"omega^2 = {target}: ring vibrations found on {len(vecs)} of {len(allrings)} rings; they span a space of dimension {rk}; flat-branch modes in the block {nflat}")
