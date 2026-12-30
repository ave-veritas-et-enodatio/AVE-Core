"""Does LIGHT (two crosswise waves) hide its directions on Kelvin's foam, as the plain voltage wave does on the foam's corner net?
Parts = voxels on centered cubes (step 1 = the cube's edge). Links: 4 through six-sided walls (capacitor C6), 3 through squares (C4). Loops: 12 seams, all alike (coil 1).
Beats squared = (1/C) K+ (1/L) K. Next-order term of each polarization, c4 in w^2/k^2 = c2 - c4 k^2, by a fit in k^2. By symmetry between a net and its dual,
the same numbers hold for light with its voltages on the seams (corner net) and its loops round the walls, coil of a wall = C of that link."""
import numpy as np, itertools
hexv = [np.array(v)/2 for v in ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1))]; sqv = [np.eye(3)[i] for i in range(3)]; V = hexv+sqv
def link(d):                                        # link number, sign, shift of its tail
    for i, v in enumerate(V):
        if np.allclose(v, d): return i, 1, np.zeros(3)
        if np.allclose(-v, d): return i, -1, d
loops = []
for ax in range(3):
    e = sqv[ax]
    for s in itertools.product((-.5, .5), repeat=2):
        v = np.insert(np.array(s), ax, .5); lp = []
        for start, d, sg in ((np.zeros(3), v, 1), (v, e-v, 1), (np.zeros(3), e, -1)):
            i, q, sh = link(d); lp.append((i, sg*q, start+sh))
        loops.append(lp)
def w2(k, C):
    K = np.zeros((12, 7), complex)
    for r, lp in enumerate(loops):
        for i, sg, p in lp: K[r, i] += sg*np.exp(1j*(p@k))
    g = np.array([np.exp(1j*(v@k))-1 for v in V]); assert np.abs(K@g).max() < 1e-12      # a pure gradient makes no loop voltage
    w = 1/np.sqrt(C); return np.linalg.eigvalsh(w[:, None]*(K.conj().T@K)*w)[1:3]
def c24(u, C, h=.15):
    x = np.array([1, 2, 4, 8, 16])*h*h/4; f = np.array([w2(np.sqrt(q)*u, C)/q for q in x]); return [np.polyfit(x, f[:, j], 4)[::-1][:2]*np.array([1, -1]) for j in (0, 1)]
dirs = {'100': (1, 0, 0), '110': (1, 1, 0), '111': (1, 1, 1), '123': (1, 2, 3)}
print('C6/C4   pace^2, all alike?     next-order term / pace^2, both polarizations, along')
print('                               '+'            '.join(dirs))
def row(r):
    C = np.array([r]*4+[1.]*3); out = {}
    for n, d in dirs.items(): out[n] = c24(np.array(d)/np.linalg.norm(d), C)
    return out
for r in (.5, 1, 1.5, 2, 2.5, 3, 4, 6, 10):
    o = row(r); a = [q[0] for v in o.values() for q in v]
    print(f'{r:5.2f}  {a[0]:.6f} {max(a)-min(a):.0e}   '+'   '.join(f'{v[0][1]/v[0][0]:.5f} {v[1][1]/v[1][0]:.5f}' for v in o.values()))
