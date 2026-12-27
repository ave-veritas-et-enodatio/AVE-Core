"""Q2624. The 174 GeV bias ties a wave with the weak label to one without, voxel by voxel. Would its flicker rather have the two wound the same way or opposite
ways? Second order in the tie, over 80 settings on three nets, for voxels with one inner level and with both. The tie must join a left wave to a right one, so
it changes sign from plus voxels to minus ones, or with both levels in every voxel, from one voxel to the next. Argument: cubic, mirror or plain. Writes out/bias_<net>.json."""
import sys
import numpy as np
from wi_net import ANGLES, HOP, INNER, STEP, TIES, Net, both, one, save

J_EV = 1.602177e-19
GEV = 5.638e12                                                         # one hop in GeV
TOP = 174.                                                             # the bias itself, a tie of full strength (the top quark's), in GeV


def solve(net, v, K):
    on, d, M = net.table(v)
    H = np.tensordot(np.exp(1j * K @ d.T), M, 1)
    return np.linalg.eigh(on + H + H.conj().transpose(0, 2, 1))


def gain(net, one_net, other, whole):
    """Second-order gain a voxel for a tie of one step, squared, over a step."""
    (e, U), (f, W) = one_net, other
    n = e.shape[1] // len(net.r)
    s = np.repeat(net.signs.astype(float), n)
    if not whole:
        s = s * np.tile(np.arange(n) < 2, len(net.r))
    T = np.abs((U.conj() * s[:, None]).transpose(0, 2, 1) @ W) ** 2
    x, y = e[:, :, None], f[:, None, :]
    cross = (x * y < 0)
    return float((T * cross / np.where(cross, np.abs(x) + np.abs(y), 1)).sum() / len(e) / len(net.r))


name = sys.argv[1]
net = Net(name)
# the mirror net has more weightless waves, so its grids stay clear of the points of high likeness
grids = [net.waves(m, s) for m, s in {'cubic': ((8, .5), (12, .5)), 'mirror': ((2, .3), (3, .2)), 'plain': ((8, .5), (12, .5))}[name]]
unit = (TOP / (GEV * STEP[name])) ** 2 * STEP[name] * HOP / J_EV        # electronvolts a voxel for a gain of one
LABELS = ((False, 'tied by the plain waves'), (True, 'tied by all levels'))
out = {'net': name, 'waves in the zone': [len(K) for K in grids], 'one hop in GeV, tie in GeV': [GEV, TOP]}
for sort in ('one', 'both'):
    rows = []
    for deg in ANGLES:
        for g in TIES:
            for E0 in INNER:
                x = np.radians(deg)
                form = (lambda h: [one(p, h * p * x, g, E0, net.z) for p in net.signs]) if sort == 'one' else (lambda h: [both(h * x, -h * x, g, E0) for p in net.signs])
                r = {'thread': deg, 'tie': g, 'level': E0}
                v = {l: [] for _, l in LABELS}
                for K in grids:
                    a, b = solve(net, form(1), K), solve(net, form(-1), K)
                    for whole, l in LABELS:
                        v[l].append([gain(net, a, b, whole), gain(net, a, a, whole)])
                for l, w in v.items():
                    r[l] = {'opposite less same way, eV a voxel gained': (w[1][0] - w[1][1]) * unit, 'coarser': (w[0][0] - w[0][1]) * unit, 'gained at all, eV': w[1][0] * unit}
                rows.append(r)
    out[sort] = {}
    for _, l in LABELS:
        d, c = (np.array([r[l][k] for r in rows]) for k in ('opposite less same way, eV a voxel gained', 'coarser'))
        i = [int(np.argmin(d)), int(np.argmax(d))]
        out[sort][l] = {'opposite gains more in': int((d > 0).sum()), 'of': len(d), 'eV a voxel: least, middle, most': [float(d.min()), float(np.median(d)), float(d.max())],
                        'over 15 meV in': int((d > .015).sum()), 'least and most at (thread, tie, level)': [[rows[j][k] for k in ('thread', 'tie', 'level')] for j in i],
                        'change from the coarser grid, share: middle, largest': [float(np.median(np.abs(c / d - 1))), float(np.max(np.abs(c / d - 1)))],
                        'gained at all, eV a voxel: least, most': [float(min(r[l]['gained at all, eV'] for r in rows)), float(max(r[l]['gained at all, eV'] for r in rows))]}
save('bias_' + name, out)
