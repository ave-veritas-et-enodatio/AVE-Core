"""Which foams does the proof of 2003 for light on a standing net cover (Chung, Du and Zou)? It asks for angles below 90 degrees between the faces
of each pyramid of four neighboring middles ("uniformly acute"). What the proof of 1998 asks for wasn't to be seen.
Kelvin's cells: worked out exactly. Cells at random places: counted. Plain geometry, nothing steps in time. Run: python3 foam_angles.py"""
import numpy as np
from itertools import combinations
from scipy.spatial import Delaunay
def angles(X):
    out = []
    for i, j in combinations(range(4), 2):
        k, l = [q for q in range(4) if q not in (i, j)]; e = (X[j] - X[i]) / np.linalg.norm(X[j] - X[i])
        a = X[k] - X[i]; b = X[l] - X[i]; a = a - a @ e * e; b = b - b @ e * e
        out.append(np.degrees(np.arccos(np.clip(a @ b / np.linalg.norm(a) / np.linalg.norm(b), -1, 1))))
    return np.array(out)
def middle_inside(X):
    A = 2 * (X[1:] - X[0]); b = (X[1:]**2).sum(1) - (X[0]**2).sum(); c = np.linalg.solve(A, b)
    w = np.linalg.solve(np.vstack([X.T, np.ones(4)]), np.append(c, 1)); return bool((w > 1e-12).all())
def face_angles(X):
    m = 0
    for f in combinations(range(4), 3):
        for q in range(3):
            p, r, s = X[f[q]], X[f[(q+1) % 3]], X[f[(q+2) % 3]]; u, v = r - p, s - p
            m = max(m, np.degrees(np.arccos(u @ v / np.linalg.norm(u) / np.linalg.norm(v))))
    return m
K = np.array([[0, 0, 0], [1, 0, 0], [.5, .5, .5], [.5, -.5, .5]], float)      # two corners and two middles of cubes: Kelvin's pyramid, all alike
print("Kelvin's cells: angles between faces", np.round(angles(K), 2), '| largest angle in a face %.1f' % face_angles(K), '| middle inside:', middle_inside(K))
A15 = np.array([(0,0,0),(.5,.5,.5),(.25,.5,0),(.75,.5,0),(0,.25,.5),(0,.75,.5),(.5,0,.25),(.5,0,.75)])    # middles of Weaire and Phelan's foam (added for the second reading)
Q = np.concatenate([A15 + np.array(s) for s in np.ndindex(5, 5, 5)]); T = Delaunay(Q).simplices; m = Q[T].mean(1); T = T[((m >= 2) & (m < 3)).all(1)]
V = np.array([abs(np.linalg.det(Q[t][1:] - Q[t][0]))/6 for t in T]); T = T[V > 1e-9]; A = np.array([angles(Q[t]) for t in T])
print("A15 foam: %d pyramids in a box, volume %.4f, angles between faces %.2f to %.2f, middle inside in %.0f percent" % (len(T), V[V > 1e-9].sum(), A.min(), A.max(), 100*np.mean([middle_inside(Q[t]) for t in T])))
rng = np.random.default_rng(1)
for name, push in (('dropped at random', 0), ('pushed apart first', 200)):
    P = rng.random((400, 3))
    sh = np.array([[i, j, k] for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)])
    for _ in range(push):                                                     # soft push between near neighbors, only to even the distances out
        d = P[:, None] - P[None]; d -= np.round(d); r = np.linalg.norm(d, axis=2) + np.eye(len(P)); a = 400**(-1/3)
        P = (P + 0.05 * (d / r[..., None] * np.clip(1.1 * a - r, 0, None)[..., None]).sum(1)) % 1
    Q = np.concatenate([P + s for s in sh]); T = Delaunay(Q).simplices; T = T[(T // 400 == 13).any(1)]
    A = np.array([angles(Q[t]).max() for t in T]); ins = np.mean([middle_inside(Q[t]) for t in T])
    print('cells %s: %d pyramids, all angles below 90 in %.0f percent, middle inside in %.0f percent, largest angle %.0f' % (name, len(T), 100 * np.mean(A < 90), 100 * ins, A.max()))
