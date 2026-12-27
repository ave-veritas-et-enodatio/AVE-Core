"""Arithmetic of Q2620 and Q2621 and the energy ledger, and the tallies over all runs of wi_free.py, wi_ports.py and wi_sense.py. Reads the other outputs.
Writes out/numbers.json."""
import json, os
import numpy as np
from wi_net import HERE, HOP, STEP, save

KB, EV, HBARC = 1.380649e-23, 1.602177e-19, 3.161527e-26
read = lambda n: json.load(open(os.path.join(HERE, 'out', n + '.json')))
seen, patches = 8.8e26, (240., 24e3)                                   # metres: all we see, across; patches chosen by lot (section 9VA, Q2611)
miss = 15e-3 * EV
out = {'one hop': {'joules': HBARC / 3.5e-29, 'GeV': HBARC / 3.5e-29 / EV / 1e9}, 'one step, joules': {k: v * HOP for k, v in STEP.items()},
       'warmth at 2.7 K in meV': KB * 2.7 / EV * 1e3, '15 meV in joules': miss,
       'growth since the choice, if one patch is to fill all we see': {'in length': [seen / patches[1], seen / patches[0]], 'factors of e': [float(np.log(seen / p)) for p in patches[::-1]],
                                                                       'doublings': [float(np.log2(seen / p)) for p in patches[::-1]]},
       'warmth at which a miss of one joule is likely, kelvin': 1 / KB}
least = {n: {s: read('copy_' + n)[s]['one wrong voxel, wound the other way']['least, middle, most, joules'] for s in ('one', 'both')} for n in STEP}
out['one voxel wound the wrong way costs, joules: least, middle, most'] = least
out['least of all against 15 meV'] = min(v[0] for n in least.values() for v in n.values()) / miss
tally = {}
for s in ('both', 'one'):
    for kind, names in (('foam without order, even', ['foam_0', 'foam_1', 'foam_2', 'foam_3']), ('foam without order, rough', ['foam_4', 'foam_5']), ("Kelvin's foam", ['kelvin_0']),
                        ('evenly stacked nets', ['cubic_0', 'mirror_0', 'plain_0'])):
        d = [read(f'free_{s}_{n}') for n in names if os.path.exists(os.path.join(HERE, 'out', f'free_{s}_{n}.json'))]
        rows = [r for q in d for r in q['rows']]
        w = [r['levels wound one way, the other way, hardly (under 0.05)'] for r in rows]
        new = [k for r in rows for k in r['a new voxel among them takes their winding, and what it lacks to its old place in joules']]
        wall = [k for r in rows for k in r['one wall of the other sense costs, joules, three tries']]
        gain = [r['below the best tried without a hand, joules a voxel'] for r in rows]
        tally[f'{s}: {kind}'] = {
            'runs': len(rows), 'every level wound, minus opposite to plus, all voxels one way': sum(max(a, b) == a + b + c for a, b, c in w),
            'nearly: none against the rest, some hardly wound': sum(min(a, b) == 0 and c > 0 and max(a, b) > 0 for a, b, c in w), 'some wound against the rest': sum(min(a, b) > 0 for a, b, c in w),
            'levels against the rest, of all levels, in all runs': [sum(min(a, b) for a, b, c in w), sum(a + b + c for a, b, c in w)], 'no hand anywhere': sum(a == b == 0 for a, b, c in w),
            'the way': sorted({'one' if a > b else 'the other' for a, b, c in w if a != b}), 'joules a voxel below the best tried without a hand: least, middle, most': [min(gain), float(np.median(gain)), max(gain)],
            'new voxels that take the winding, of': [sum(k[0] for k in new), len(new)], 'walls of the other sense that cost less than nought, of': [sum(k < 0 for k in wall), len(wall)],
            'cost of a wall of the other sense, joules: least, middle, most': [min(wall), float(np.median(wall)), max(wall)] if wall else None,
            'pull on a level without a hand, joules a radian, size: least, most': [f(abs(r['pull on levels without a hand, joules a radian: mean, least, most'][0]) for r in rows) for f in (min, max)]}
out['tally of the runs where every voxel chooses for itself'] = tally
flip = []
for n in range(6):
    d = read(f'foam_{n}')
    step = read(f'free_both_foam_{n}')['one step in joules']
    flip += [r['both levels: one voxel wound the other way in the better of the two, steps in all'] * step for r in d['rows']]
out['foam: one voxel wound the other way costs, joules: least, middle, most'] = [min(flip), float(np.median(flip)), max(flip)]
gain = [v for k, q in tally.items() if 'foam' in k for v in (q['joules a voxel below the best tried without a hand: least, middle, most'][0], q['joules a voxel below the best tried without a hand: least, middle, most'][2])]
room = 4 / 3 * np.pi * (14.5e9 * 9.4607e15) ** 3                       # cubic metres, out to where the room now grows at the speed of light
born = 3 * 2.184e-18 * room / 3.5e-29 ** 3                             # voxels a second, if the room grows by new voxels only (67.4 km/s a megaparsec)
out['if every new voxel came unwound and wound up afterwards'] = {'new voxels a second out to 14.5 billion light-years': born, 'watts given off: least, most': [born * min(gain), born * max(gain)]}
ports = {}
for n in ('foam_0', 'foam_1', 'kelvin_0', 'cubic_0', *(f'foam_0_3000_{k}' for k in (1, 2, 3, 4))):
    for r in read('ports_' + n)['rows']:
        best = max(r['each port for itself'], key=lambda q: q['below all ports alike, joules a voxel'])
        ports.setdefault(n if '3000' not in n else 'foam_0, up to 3000 rounds', []).append(
            {'tie, level': [r['tie'], r['level']], 'hand with ports alike': round(r['hand with all ports alike'], 2), 'lowest found: joules below ports alike, mean hand, voxels wound the way of the most, of, rounds':
             [round(best['below all ports alike, joules a voxel']), round(best['hand of a port, by its strength: mean, mean size'][0], 2), best['voxels whose two levels are both wound the way of the most'],
              read('ports_' + n)['voxels'], best['rounds']]})
out['every port for itself'] = ports
half = {}
for kind, runs in (('foams without order, bare or a tie up to 0.6', [('foam_0', k) for k in (0, 1, 2)] + [('foam_4', k) for k in (0, 1, 2)]),
                   ('foams without order, ties of 1 and 2', [('foam_0', k) for k in (3, 4, 5)] + [('foam_4', k) for k in (3, 4, 5)]),
                   ("Kelvin's foam, bare", [('kelvin_0', 0)]), ("Kelvin's foam, wound", [('kelvin_0', k) for k in (1, 2, 3, 4, 5)])):
    d = [read(f'sense_{n}_{k}') for n, k in runs]
    lots = [q['the same over four closings'] for r in d for q in r['every wall and voxel by lot, two starts']]
    half[kind] = {'walls that gain by being turned over, of': [sum(r['walls that gain by it, of, and the largest of them in mean areas'][k] for r in d) for k in (0, 1)],
                  'by lot and settled, joules a voxel above the common half turn: least, most': [min(lots), max(lots)]}
    for way in ('all walls at once', 'walls opening one after another'):
        n = [r['a new voxel, ' + way]['takes the common sense at all its walls in, the winding in, of'] for r in d]
        wound = [q for q in n if q[1] is not None]
        half[kind]['a new voxel, ' + way + ': takes the winding, of; the common half turn at all its walls, of (wound settings only)'] = [sum(q[1] for q in wound), sum(q[2] for q in wound), sum(q[0] for q in wound), sum(q[2] for q in wound)]
out['every wall may choose the way round of its half turn'] = half
save('numbers', out)
