"""Second counter-case: several voxels in each repeat, one kind of link, all links equally strong, all voxels equally heavy, plain voltage wave.
Slowest branch of the net's Laplacian at small k: pace^2(k,u) = c2(u) - c4(u) k^2 + ... ; hidden to the next order only if c4 is alike in all directions.
Spread = (most - least)/|mean| of c4. For cubic nets c4 = A + B (x^4+y^4+z^4), so B = 0 is the one condition."""
import numpy as np, itertools
def net(cell, pts, d=None, deg=None):
    cell = np.array(cell, float); P = (np.array(pts, float) % 1)@cell; E = []
    sh = np.array(list(itertools.product(range(-2, 3), repeat=3)))@cell
    D = P[None, :, None, :]+sh[None, None]-P[:, None, None, :]; R = np.linalg.norm(D, axis=-1); R[R < 1e-9] = 99
    m = R.min() if d is None else d
    for i, j, s in zip(*np.nonzero(abs(R-m) < 1e-6)): E.append((i, j, D[i, j, s]/m))
    n = np.bincount([e[0] for e in E], minlength=len(P)); assert n.min() == n.max() and (deg is None or n[0] == deg), n
    return len(P), E, n[0]
def lam(N, E, k):
    L = np.zeros((N, N), complex)
    for i, j, v in E: L[i, i] += 1; L[i, j] -= np.exp(1j*(v@k))
    return np.linalg.eigvalsh(L)[0]
def c24(N, E, u, h=0.12):
    f = [lam(N, E, h*q*u)/(h*q)**2 for q in (1, 2**.5, 2, 2*2**.5)]; x = np.array([h*h*q for q in (1, 2, 4, 8)]); p = np.polyfit(x, f, 3); return p[3], -p[2]
S = lambda *gens: [tuple(np.array(g)+np.array(t)) for g in gens for t in ((0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0))]
I = lambda *gens: [tuple(np.array(g)+np.array(t)) for g in gens for t in ((0, 0, 0), (.5, .5, .5))]
c = np.eye(3)
srs = I((1/8, 1/8, 1/8), (3/8, 7/8, 5/8), (7/8, 5/8, 3/8), (5/8, 3/8, 7/8))
nets = {'cubes (6 ports, 1 voxel)': net(c, [(0, 0, 0)], deg=6), 'centered cubes (8, 1)': net(c, I((0, 0, 0)), deg=8), 'stacked oranges (12, 1)': net(c, S((0, 0, 0)), deg=12),
 'four-port net, diamond (4, 2)': net(c, S((0, 0, 0), (.25, .25, .25)), deg=4), 'our three-port net, srs (3, 4)': net(c, srs, deg=3),
 'edges of Kelvin\'s foam, sodalite (4, 6)': net(c, I((.25, .5, 0), (0, .25, .5), (.5, 0, .25), (.75, .5, 0), (0, .75, .5), (.5, 0, .75)), deg=4),
 'corner-sharing tetrahedra, pyrochlore (6, 4)': net(c, S((0, 0, 0), (.25, .25, 0), (.25, 0, .25), (0, .25, .25)), deg=6),
 'square ports, nbo (4, 3)': net(c, I((0, .5, .5), (.5, 0, .5), (.5, .5, 0)), deg=4),
 'other orange stack, hcp (12, 2)': net([[1, 0, 0], [.5, 3**.5/2, 0], [0, 0, (8/3)**.5]], [(0, 0, 0), (1/3, 1/3, .5)], deg=12)}
rng = np.random.default_rng(3); U = rng.normal(size=(400, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; U = np.vstack([U, np.eye(3), np.ones((1, 3))/3**.5, [[2**-.5, 2**-.5, 0]]])
print(f'{"net (ports, voxels in a repeat)":46s} first order, spread   next step, spread   B/A')
for name, (N, E, deg) in nets.items():
    v = np.array([c24(N, E, u) for u in U]); q = (U**4).sum(1); M = np.stack([np.ones(len(U)), q], 1); s = np.linalg.lstsq(M, v[:, 1], rcond=None); r = s[0]
    res = np.abs(M@r-v[:, 1]).max()/abs(v[:, 1].mean())
    print(f'{name:46s} {(v[:, 0].max()-v[:, 0].min())/v[:, 0].mean():12.1e} {(v[:, 1].max()-v[:, 1].min())/abs(v[:, 1].mean()):18.3f}   {r[1]/r[0]:9.3f}   (cubic form fits to {res:.0e})')
