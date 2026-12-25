"""Q2041. Voxels of any shape that last. One rule for walls and beats: a wall grips by its area over its
gap, the own last beat by the voxel's size over the beat's length. Then a plain wave, light's two waves
and an electron run at one pace, whatever the shapes and whatever the length of a beat.

Usage: be_foam.py seed
"""
import itertools
import sys

import numpy as np
from scipy.linalg import eigh
from scipy.spatial import Delaunay

seed, N = int(sys.argv[1]), 100
rng = np.random.default_rng(seed)
L = N ** (1 / 3)                                                         # one voxel for each unit of room
pts = rng.random((N, 3)) * L
M = 2.6
P, T, S = [], [], []
for s in itertools.product((-1, 0, 1), repeat=3):
    p = pts + L * np.array(s)
    ok = np.all((p > -M) & (p < L + M), axis=1)
    P.append(p[ok])
    T.append(np.nonzero(ok)[0])
    S.append(np.tile(s, (ok.sum(), 1)))
P, T, S = np.vstack(P), np.concatenate(T), np.vstack(S)
tet = Delaunay(P).simplices
X = P[tet]
b = X[:, 1:] - X[:, :1]
full = np.abs(np.linalg.det(b)) > 1e-12                                  # drop flat blocks far outside
tet, X, b = tet[full], X[full], b[full]
cc = X[:, 0] + np.linalg.solve(b, 0.5 * (b * b).sum(-1)[..., None])[..., 0]
keep = np.all((cc >= 0) & (cc < L), axis=1)
tet, X, cc = tet[keep], X[keep], cc[keep]
assert np.linalg.norm(cc - X[:, 0], axis=1).max() < M


def unit(v):
    return v / np.linalg.norm(v, axis=1)[:, None]


# signed pieces: each face of each block of four voxels, each side of it
links, area = [], []                                                     # contacts between two voxels, area of their wall
faces = []                                                               # three voxels round a seam
for o in range(4):
    f = [i for i in range(4) if i != o]
    A, B, C = X[:, f[0]], X[:, f[1]], X[:, f[2]]
    u, v = B - A, C - A
    nn = np.cross(u, v)
    size = 0.5 * np.linalg.norm(nn, axis=1)
    c3 = A + ((v * v).sum(1)[:, None] * np.cross(nn, u) * 1.0 + (u * u).sum(1)[:, None] * np.cross(v, nn)) / (2 * (nn * nn).sum(1))[:, None]
    away = unit(nn)
    away *= np.sign(((X[:, o] - A) * away).sum(1))[:, None]
    h2 = ((cc - c3) * away).sum(1)                                       # this block's piece of the seam
    faces.append((tet[:, f], h2 / size))
    for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        p, q, r = X[:, f[i]], X[:, f[j]], X[:, f[k]]
        e = unit(q - p)
        w = r - p - ((r - p) * e).sum(1)[:, None] * e
        h1 = ((c3 - 0.5 * (p + q)) * unit(w)).sum(1)
        links.append(np.stack([tet[:, f[i]], tet[:, f[j]]], 1))
        area.append(0.5 * h1 * h2)
links, area = np.vstack(links), np.concatenate(area)
step = P[links[:, 1]] - P[links[:, 0]]
gap = np.linalg.norm(step, axis=1)
box = lambda p: S[p]
size = np.bincount(np.concatenate([T[links[:, 0]], T[links[:, 1]]]), np.tile(area * gap / 6, 2), N)
rule = np.einsum("n,na,nb->ab", area / gap, step, step) / L**3
shut = np.zeros((N, 3))
np.add.at(shut, T[links[:, 0]], (area / gap)[:, None] * step)
np.add.at(shut, T[links[:, 1]], -(area / gap)[:, None] * step)
print(f"foam {seed}: {N} voxels, sizes add up to {size.sum() / L**3:.12f} of the box; walls' areas times facings for each voxel {np.abs(shut).max():.0e};"
      f" walls times steps over the box's size: one in every direction to {np.abs(rule - np.eye(3)).max():.0e}")

sx, sy, sz, one = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]), np.eye(2)
g0 = np.kron(sx, one)
gs = [np.kron(sy, s) for s in (sx, sy, sz)]

# one column for each contact
i, j = links.T
dS = S[j] - S[i]
flip = (T[i] > T[j]) | ((T[i] == T[j]) & np.array([tuple(d) < (0, 0, 0) for d in dS]))
a, c = np.where(flip, j, i), np.where(flip, i, j)
name = np.column_stack([T[a], T[c], S[c] - S[a]])
kinds, col = np.unique(name, axis=0, return_inverse=True)
col = col.ravel()
n = len(kinds)
store = np.bincount(col, area / gap, n)                                  # a contact's store: area over gap
key = {tuple(k): m for m, k in enumerate(kinds)}


def paces(k):
    ph = lambda p: np.exp(1j * L * (S[p] @ k))
    # a plain wave
    K = np.zeros((N, N), complex)
    w = area / gap
    np.add.at(K, (T[i], T[i]), w)
    np.add.at(K, (T[j], T[j]), w)
    np.add.at(K, (T[i], T[j]), -w * ph(j) / ph(i))
    np.add.at(K, (T[j], T[i]), -w * ph(i) / ph(j))
    plain = eigh(K, np.diag(size), eigvals_only=True)[:1]
    # light: one phase for each contact, the turn round each seam, gripped by the seam's length over its opening
    Q = np.zeros((n, n), complex)
    for f, w in faces:
        cs, vs = [], []
        for u, v, sg in ((0, 1, 1), (1, 2, 1), (0, 2, -1)):
            p, r = f[:, u], f[:, v]
            d = S[r] - S[p]
            fl = (T[p] > T[r]) | ((T[p] == T[r]) & np.array([tuple(x) < (0, 0, 0) for x in d]))
            s0, s1 = np.where(fl, r, p), np.where(fl, p, r)
            cs.append(np.array([key[tuple(x)] for x in np.column_stack([T[s0], T[s1], S[s1] - S[s0]])]))
            vs.append(sg * np.where(fl, -1, 1) * ph(s0))
        for p in range(3):
            for r in range(3):
                np.add.at(Q, (cs[p], cs[r]), w * vs[p].conj() * vs[r])
    lam = eigh(Q, np.diag(store), eigvals_only=True)
    light = lam[np.abs(lam) > 1e-9][:2]
    # an electron: wall's area times facing, and the usual term that keeps doubles away
    H = np.zeros((N, 4, N, 4), complex)
    W = np.zeros((N, 4, N, 4), complex)
    unitstep = step / gap[:, None]
    G = sum(unitstep[:, m, None, None] * gs[m] for m in range(3))
    np.add.at(H, (T[i], slice(None), T[j]), 0.5 * (area * ph(j) / ph(i))[:, None, None] * (G - np.eye(4)))
    np.add.at(H, (T[j], slice(None), T[i]), 0.5 * (area * ph(i) / ph(j))[:, None, None] * (-G - np.eye(4)))
    np.add.at(H, (T[i], slice(None), T[i]), 0.5 * area[:, None, None] * np.eye(4))
    np.add.at(H, (T[j], slice(None), T[j]), 0.5 * area[:, None, None] * np.eye(4))
    H = np.einsum("ab,nbmc->namc", g0, H).reshape(4 * N, 4 * N)
    B = np.kron(np.diag(size), np.eye(4))
    coat = np.kron(np.diag(size), g0)
    out = {}
    for t in (0.3, 1.0, 3.0):
        e = np.linalg.norm(k)
        for _ in range(6):
            lv = eigh(H + coat * (1 - np.cosh(e * t)) / t, B, eigvals_only=True)
            e = np.arcsinh(lv[lv > 0][0] * t) / t
        two = lambda x: 2 * np.arcsinh(0.5 * t * np.sqrt(x)) / t
        out[t] = np.concatenate([two(plain), two(light), [e]]) / np.linalg.norm(k)
    return out, np.abs(H - H.conj().T).max(), (np.abs(lam) < 1e-9).sum()


for _ in range(2):
    k = rng.normal(size=3)
    k *= 0.01 / np.linalg.norm(k)
    out, odd, free = paces(k)
    for t, v in out.items():
        print(f"   beats {t} spacings long: plain wave {v[0]:.6f}, light {v[1]:.6f} {v[2]:.6f}, electron {v[3]:.6f}")
# ADDED AFTER: how much light's kind of noise loosens a tie to the own last beat, and how much a wall
def loosened(t, many=6):
    beat = wall = 0.0
    w = area / gap
    for _ in range(many):
        k = rng.random(3) * 2 * np.pi / L
        ph = lambda p: np.exp(1j * L * (S[p] @ k))
        K = np.zeros((N, N), complex)
        np.add.at(K, (T[i], T[i]), w)
        np.add.at(K, (T[j], T[j]), w)
        np.add.at(K, (T[i], T[j]), -w * ph(j) / ph(i))
        np.add.at(K, (T[j], T[i]), -w * ph(i) / ph(j))
        lam, u = eigh(K, np.diag(size))
        x = np.maximum(lam, 0) * t * t
        beat += ((np.abs(u) ** 2 * size[:, None]).sum(0) * t * (1 - np.sqrt(x / (x + 4)))).sum() / size.sum()
        slip = np.abs(ph(j)[:, None] * u[T[j]] - ph(i)[:, None] * u[T[i]]) ** 2
        wall += (area * gap) @ slip @ (t / np.sqrt(x * (x + 4))) / (area * gap).sum()
    return beat / many, wall / many


print("   ADDED AFTER. Mean square slip by noise, for light's strength one (a net with six neighbors and equal grips has 0.25 for both):")
for t in (0.5, 0.8, 1.0, 1.25, 2.0):
    p, r = loosened(t)
    print(f"      beats {t} spacings long: on the own last beat {p:.4f}, on a wall {r:.4f}; slow waves change their pace by {0.25 * (p - r):+.4f}")
print(f"   ({n} contacts, {free} of light's levels at nought, as many as voxels; electron's table even to {odd:.0e})")
