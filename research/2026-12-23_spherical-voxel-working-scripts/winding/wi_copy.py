"""Q2620 and Q2621. What does one voxel of the wrong form cost among right ones, and what does a wall between two patches wound opposite ways cost?
Argument: cubic, mirror or plain. Cells closed on themselves with the closing sign of the mirror rule. Writes out/copy_<net>.json."""
import sys
import numpy as np
from wi_net import ANGLES, HOP, INNER, STEP, TIES, Net, both, one, save

name = sys.argv[1]
unit = STEP[name] * HOP
block = Net(name, {'cubic': (4, 4, 4), 'mirror': (2, 2, 2), 'plain': (4, 4, 2)}[name])
slab = Net(name, {'cubic': (8, 2, 2), 'mirror': (4, 1, 1), 'plain': (8, 1, 1)}[name])
z, K = block.z, block.waves(1)
Q = slab.waves({'cubic': (1, 3, 3), 'mirror': (1, 2, 2), 'plain': (1, 5, 5)}[name])
deep = slab.r @ np.linalg.inv(slab.A)[:, 0]                           # how far along the slab, 0 to 1
left = (deep % 1) < .5 - 1e-9
cut = sum(left[i] != left[j] for i, j, d in slab.contacts)            # contacts through the two walls
COLD = 15e-3 * 1.602177e-19                                           # joules a miss must cost at 2.7 K, Q2611

rows = []
for deg in ANGLES:
    x = np.radians(deg)
    for g in TIES:
        for E0 in INNER:
            row = {'thread': deg, 'tie': g, 'level': E0}
            for sort in ('one', 'both'):
                if sort == 'one':
                    form = lambda p, h=1: one(p, h * p * x, g, E0, z)
                    others = lambda p: {'wound the other way': form(p, -1), 'of the other sign': one(-p, p * x, g, E0, z), 'both of these': form(-p)}
                else:
                    form = lambda p, h=1: both(h * x, -h * x, g, E0)
                    others = lambda p: {'wound the other way': form(p, -1), 'one way as a whole': both(x, x, g, E0), 'the other way as a whole': both(-x, -x, g, E0)}
                right = [form(p) for p in block.signs]
                e0 = block.flicker(right, K)
                cost = {}
                for k, v in others(block.signs[0]).items():
                    cost[k] = float((block.flicker([v] + right[1:], K) - e0) * len(right) * unit)
                even = slab.flicker([form(p) for p in slab.signs], Q)
                wall = slab.flicker([form(p, 1 if l else -1) for p, l in zip(slab.signs, left)], Q)
                row[sort] = {'one wrong voxel costs, joules': cost, 'a wall costs, joules a contact through it': float((wall - even) * len(slab.r) / cut * unit)}
            rows.append(row)


def sums(v):
    v = np.array(v)
    i = [int(np.argmin(v)), int(np.argmax(v))]
    return {'least, middle, most, joules': [float(v.min()), float(np.median(v)), float(v.max())], 'costs in': int((v > 0).sum()), 'of': len(v),
            'least and most at': [[rows[j][k] for k in ('thread', 'tie', 'level')] for j in i]}


out = {'net': name, 'voxels in the block and in the slab': [len(block.r), len(slab.r)], 'contacts through the two walls': int(cut)}
for sort in ('one', 'both'):
    out[sort] = {'one wrong voxel, ' + k: sums([r[sort]['one wrong voxel costs, joules'][k] for r in rows]) for k in rows[0][sort]['one wrong voxel costs, joules']}
    out[sort]['a wall, a contact'] = sums([r[sort]['a wall costs, joules a contact through it'] for r in rows])
    out[sort]['least cost of a voxel wound the other way, against 15 meV'] = out[sort]['one wrong voxel, wound the other way']['least, middle, most, joules'][0] / COLD
save('copy_' + name, {**out, 'rows': rows}, show=False)
import json
print(json.dumps(out))
