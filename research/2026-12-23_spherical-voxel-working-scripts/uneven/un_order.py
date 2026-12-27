"""Added after the lines. Which winding do the vacuum's filled levels want, if the threads lead through an inner state on each voxel (Q2603's net)?
Opposite on plus and minus voxels is the kind the weak force needs, alike is the other. Levels per voxel, both trimmed alike and filled to the half,
over 80 settings of thread, tie and inner level; and the speeds near long waves. Writes out/order.json."""
import numpy as np
from un_net import D, S, S0, SD, lattice, save, screw
from un_thread import net


def levels(K, g, E0, a, b):
    f, TA, TB = np.exp(1j * K @ D.T), g * screw(a), g * screw(-b)
    H = np.zeros((len(K), 8, 8), complex)
    H[:, 0:2, 2:4] = np.einsum('kj,jab->kab', f, 1j * SD)
    H[:, 4:6, 2:4] = np.einsum('kj,jab->kab', f, TA)
    H[:, 6:8, 0:2] = np.einsum('kj,jab->kab', f.conj(), TB)
    H = H + H.conj().transpose(0, 2, 1)
    C0, C1 = TA.sum(0), TB.sum(0)
    H[:, 4:6, 4:6] += E0 * S0
    H[:, 6:8, 6:8] -= E0 * S0
    H[:, 2:4, 2:4] += C0.conj().T @ C0 / E0
    H[:, 0:2, 0:2] -= C1.conj().T @ C1 / E0
    return np.linalg.eigvalsh(H)


p = np.array([[.3, .2, -.5]])
same = float(abs(levels(p, .6, 4., .7, -.4)[0] - np.linalg.eigvalsh(net(p[0], g=.6, E0=4., a=.7, b=-.4))).max())
K, rows = lattice(16), []
for E0 in (1., 2., 4., 8.):
    for deg in (15, 30, 45, 60, 75):
        for g in (.3, .6, 1., 2.):
            c, e = np.radians(deg), {}
            for o, b in (('alike', -1), ('opposite', 1)):
                s = np.sort(levels(K, g, E0, c, -b * c).ravel())
                e[o] = s[:len(s) // 2].sum() / len(K) / 2
            rows.append({'E0': E0, 'thread in degrees': deg, 'g': g, 'opposite less alike, steps a voxel': e['opposite'] - e['alike']})
speed = {}
n = np.array([.36, -.48, .8]) * 1e-5
for o, b in (('alike', -1), ('opposite', 1)):
    speed[o] = (np.sort(abs(levels(n[None], .6, 4., np.pi / 4, -b * np.pi / 4)[0]))[:4] / 1e-5).tolist()
v = [r['opposite less alike, steps a voxel'] for r in rows]
save('order', {'the same table as in un_thread, to': same, 'settings': len(rows), 'opposite lies lower in': sum(x < 0 for x in v), 'least and most': [min(v), max(v)],
               'speeds of the four levels at long waves, 45 degrees, g 0.6, E0 4': speed, 'rows': rows})
