"""Every arrangement of equal balls that repeats by shifts alone (a lattice in 3D) is a circuit: four nodes, six resistors.
   conductances p_ij = -v_i.v_j >= 0 of an obtuse superbase v0+v1+v2+v3 = 0 (Selling, Delaunay)
   a step with whole-number node voltages x: length^2 = sum p_ij (x_i-x_j)^2 = the power burnt
   shortest step^2 = the weakest cut (node voltages 0 or 1);  room per ball^2 = Kirchhoff's sum over spanning trees
   share = (pi/6) cut^(3/2)/sqrt(trees)
Checked here on random lattices against brute force. The question 'densest' is answered exactly in gauss_proof.py."""
import numpy as np, itertools
from math import pi, sqrt
rng = np.random.default_rng(1); PAIRS = list(itertools.combinations(range(4), 2))
CUTS = [(0,), (1,), (2,), (3,), (0, 1), (0, 2), (0, 3)]
def cut(p): return min(sum(p[k] for k, (i, j) in enumerate(PAIRS) if (i in S) != (j in S)) for S in CUTS)
def cuts(p): return [sum(p[k] for k, (i, j) in enumerate(PAIRS) if (i in S) != (j in S)) for S in CUTS]
def trees(p):
    t = 0
    for c in itertools.combinations(range(6), 3):
        par = list(range(4))
        def f(a):
            while par[a] != a: a = par[a]
            return a
        ok = True
        for k in c:
            a, b = f(PAIRS[k][0]), f(PAIRS[k][1])
            if a == b: ok = False; break
            par[a] = b
        if ok: t += np.prod([p[k] for k in c])
    return t
def share(p): return pi/6*cut(p)**1.5/sqrt(trees(p))
def selling(B):
    """obtuse superbase of the lattice with rows B"""
    v = [B[0], B[1], B[2], -(B[0]+B[1]+B[2])]
    for _ in range(10000):
        bad = [(np.dot(v[i], v[j]), i, j) for i, j in PAIRS if np.dot(v[i], v[j]) > 1e-12]
        if not bad: return v
        _, i, j = max(bad); k, l = [m for m in range(4) if m not in (i, j)]
        a, b, c, d = v[i], v[j], v[k], v[l]
        v = [None]*4; v[i], v[j], v[k], v[l] = -a, b, a+c, a+d
    raise RuntimeError
def cond(B):
    v = selling(B); return [max(0.0, -float(np.dot(v[i], v[j]))) for i, j in PAIRS]
def brute(B):
    g = np.array(list(itertools.product(range(-4, 5), repeat=3))); g = g[np.any(g != 0, 1)]
    B = np.array(selling(B)[:3]); return np.min(((g@B)**2).sum(1)), np.linalg.det(B)**2
worst = 0
for _ in range(3000):
    B = rng.normal(size=(3, 3)); p = cond(B); m, d = brute(B); worst = max(worst, abs(cut(p)/m-1), abs(trees(p)/d-1))
print('3,000 random lattices: weakest cut against shortest step, tree sum against room squared, worst mismatch %.1e' % worst)
names = {'cubes': np.eye(3), 'stacked oranges (fcc)': np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1.]]), 'centered cubes (bcc)': np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1.]])}
for n, B in names.items():
    p = cond(B); print(f'  {n:24s} six conductances {np.round(p, 6)}  weakest cut {cut(p):.3f}  trees {trees(p):.3f}  share {share(p):.10f}  all seven cuts {np.round(cuts(p),3)}')
# the bound from the other side: trees >= cut^3/2 for ANY six conductances
r = rng.random((400000, 6))**rng.integers(1, 9, size=(400000, 1)); keep = rng.random((400000, 6)) > rng.random((400000, 1))*0.6; r = r*keep
def many(P):
    c = np.min([sum(P[:, k] for k, (i, j) in enumerate(PAIRS) if (i in S) != (j in S)) for S in CUTS], 0)
    t = np.zeros(len(P))
    for cc in itertools.combinations(range(6), 3):
        nodes = {}
        par = list(range(4))
        def f(a):
            while par[a] != a: a = par[a]
            return a
        ok = True
        for k in cc:
            a, bb = f(PAIRS[k][0]), f(PAIRS[k][1])
            if a == bb: ok = False; break
            par[a] = bb
        if ok: t += P[:, cc[0]]*P[:, cc[1]]*P[:, cc[2]]
    return c, t
c, t = many(r); g = (t > 0) & (c > 0); print('  400,000 random circuits: smallest tree sum / cut^3 = %.6f (the theorem says never under 1/2)' % np.min(t[g]/c[g]**3))
# two directions: a triangle of three conductances
print('PLANE: three conductances in a triangle. All equal: cut 2, trees 3, share (pi/4)*2/sqrt3 = %.10f' % (pi/4*2/sqrt(3)))
# turning settings: how the share moves away from the densest, to first order (a corner, not a smooth top)
p0 = np.array(cond(names['stacked oranges (fcc)'])); s0 = share(p0); ring = p0 > 1e-9
print('  turn one of the four equal ones of fcc by 1 percent: share falls by', [round((share(p0*(1+0.01*(np.arange(6) == k)))/s0-1)*100, 3) for k in range(6) if ring[k]], 'percent; close an open one by 1 percent of the rest:', [round((share(p0+0.01*p0.max()*(np.arange(6) == k))/s0-1)*100, 3) for k in range(6) if not ring[k]])
