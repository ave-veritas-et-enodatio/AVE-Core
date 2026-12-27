"""Q2613 and the last sentence of Q2616. Eight voxels on a cube closed on itself, with the closing sign the mirror rule asks for (half a turn round each way).
Every one of the 65,536 ways to give each voxel one of four forms is worked. one: plus or minus, wound left or right. both: plus wound by +-x, minus by +-x.
Which ways lie lowest? Arguments: one or both, thread in degrees, tie, inner level. Writes out/cube_<sort>_<setting>.json."""
import sys
import numpy as np
from wi_net import Net, both, one, save, spin

sort, deg, g, E0 = sys.argv[1], *map(float, sys.argv[2:5])
x = np.radians(deg)
if sort == 'one':
    forms = [one(p, h * x, g, E0, 6) for p in (1, -1) for h in (1, -1)]
    names = ['+L', '+R', '-L', '-R']
    mirror = [3, 2, 1, 0]
else:
    forms = [both(p * x, m * x, g, E0) for p in (1, -1) for m in (1, -1)]
    names = ['+L -L', '+L -R', '+R -L', '+R -R']                     # how the plus level and the minus level are wound
    mirror = [3, 1, 2, 0]
net = Net('cubic', (2, 2, 2))
k = np.full(3, np.pi / 2)
n = 2 * (1 + len(forms[0][0]))
on = np.array([np.diag(np.repeat([t] + [l[0] for l in lev], 2)) for lev, t in forms]).astype(complex)
tie = {}
for i, j, d in net.contacts:
    for a, b, o in ((i, j, d), (j, i, -d)):
        if a < b:
            B = tie.setdefault((a, b), np.zeros((4, 4, n, n), complex))
            B += np.array([[np.exp(1j * k @ o) * net.port(p, o).conj().T @ (1j * spin(o)) @ net.port(q, -o)
                            for q in forms] for p in forms])
T = np.stack(np.unravel_index(np.arange(4 ** 8), (4,) * 8), 1)
E = np.zeros(len(T))
for part in np.array_split(np.arange(len(T)), 128):
    t = T[part]
    H = np.zeros((len(t), 8 * n, 8 * n), complex)
    for v in range(8):
        H[:, v * n:v * n + n, v * n:v * n + n] = on[t[:, v]]
    for (a, b), B in tie.items():
        H[:, b * n:b * n + n, a * n:a * n + n] = B[t[:, a], t[:, b]].conj().transpose(0, 2, 1)
    E[part] = -np.abs(np.linalg.eigvalsh(H)).sum(1) / 2 / 8            # the lower half of H is what is read
rank = np.argsort(E, kind='stable')
side = (net.signs < 0).astype(int)
clean = [i for i in range(len(T)) if all(T[i, v] == (T[i, 0] if side[v] == side[0] else mirror[T[i, 0]]) for v in range(8))]
levels, low = np.unique(np.round(E, 9)), E[rank[0]]
show = lambda i: ' '.join(names[c] for c in T[i])
first = [int(i) for i in np.flatnonzero(E < low + 1e-9)]
save(f'cube_{sort}_{deg:g}_{g:g}_{E0:g}', {
    'thread in degrees, tie, level': [deg, g, E0], 'ways': len(T), 'voxels of the cube, plus or minus by place': net.signs.tolist(),
    'ways at the lowest level': len(first), 'they are': [show(i) for i in first][:8],
    'all of them kaleidoscopes, every voxel the mirror image of its neighbors': set(first) <= set(clean),
    'energies of the four kaleidoscopes, steps a voxel': [[show(i), float(E[i])] for i in clean],
    'the next level above the lowest, steps a voxel': float(levels[levels > low + 1e-7][0] - low), 'the highest, steps a voxel': float(levels[-1] - low)})
