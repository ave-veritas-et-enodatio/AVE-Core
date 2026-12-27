"""Q2614, Q2616 and Q2619. The flicker of the bulk, a voxel, over 80 settings on one net: which way of winding lies lowest?
Argument: cubic, mirror or plain. Writes out/bulk_<net>.json."""
import sys
import numpy as np
from wi_net import ANGLES, HOP, INNER, STEP, TIES, Net, order, save

name = sys.argv[1]
net = Net(name)
unit = STEP[name] * HOP
sizes = {'cubic': (12, 18), 'mirror': (6, 8), 'plain': (12, 18)}[name]
KINDS = ('one opposite', 'one alike', 'both, plus and minus against each other', 'both, one way as a whole, neighbors opposite',
         'both, one way as a whole, neighbors alike', 'no hand, even and odd in turn')
grids = [net.waves(n)[:n ** 3 // 2] for n in sizes]                    # half the zone: a wave and the same one run backward in time have the same levels
rows = []
for deg in ANGLES:
    for g in TIES:
        for E0 in INNER:
            e = {k: [net.flicker(order(net, k, np.radians(deg), g, E0), K) for K in grids] for k in KINDS}
            rows.append({'thread': deg, 'tie': g, 'level': E0, 'steps a voxel': {k: v[-1] for k, v in e.items()},
                         'coarser grid': {k: v[0] for k, v in e.items()}})


def compare(a, b, some=lambda r: True):
    """How often a lies below b, and by how much, in joules a voxel; and how far the two grids differ in it."""
    r = [q for q in rows if some(q)]
    d = np.array([q['steps a voxel'][b] - q['steps a voxel'][a] for q in r]) * unit
    c = np.array([q['coarser grid'][b] - q['coarser grid'][a] for q in r]) * unit
    i = [int(np.argmin(d)), int(np.argmax(d))]
    where = lambda j: [r[j][k] for k in ('thread', 'tie', 'level')]
    return {'settings': len(r), 'lower in': int((d > 0).sum()), 'by, joules a voxel: least, middle, most': [float(d.min()), float(np.median(d)), float(d.max())],
            'least and most at (thread, tie, level)': [where(j) for j in i], 'largest change from the coarser grid, of the gap itself': float(np.max(np.abs(c - d) / np.abs(d))),
            'not lower at': [where(j) + [float(d[j])] for j in np.flatnonzero(d <= 0)][:40]}


X, Yo, Ya, N = KINDS[2:]
off = lambda q: q['thread'] != 45
out = {'net': name, 'one step in joules': unit, 'waves in the zone': [2 * len(K) for K in grids],
       'one level: opposite below alike (Q2614)': compare(*KINDS[:2]),
       'both levels: plus against minus, all alike, below one way with neighbors opposite (Q2616)': compare(X, Yo),
       'both levels: plus against minus, all alike, below one way with neighbors alike (Q2616)': compare(X, Ya),
       'both levels: one way with neighbors opposite below one way with neighbors alike': compare(Yo, Ya),
       'no hand below plus against minus, away from 45 degrees (Q2619)': compare(N, X, off),
       'no hand below one way with neighbors opposite, away from 45 degrees (Q2619)': compare(N, Yo, off),
       'at 45 degrees, no hand less plus against minus, joules': [(q['steps a voxel'][N] - q['steps a voxel'][X]) * unit for q in rows if not off(q)]}
save('bulk_' + name, {**out, 'rows': rows}, show=False)
import json
print(json.dumps(out, indent=1))
