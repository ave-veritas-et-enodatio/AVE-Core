"""Q2615 and Q2618. How the flicker of the bulk changes with the thread, and what turned the vote in section 9VA. Argument: cubic, mirror or plain.
Writes out/curves_<net>.json."""
import sys
import numpy as np
from wi_net import HOP, INNER, STEP, TIES, Net, one, order, save

name = sys.argv[1]
net = Net(name)
unit = STEP[name] * HOP
K = net.waves({'cubic': 8, 'mirror': 2, 'plain': 8}[name])
fine = net.waves({'cubic': 12, 'mirror': 3, 'plain': 12}[name])
degs = np.arange(0, 90.1, 5)


def lowest(e):
    """The angle of least energy, by a parabola through the three lowest neighbors."""
    i = int(np.argmin(e))
    if i in (0, len(e) - 1):
        return float(degs[i])
    a, b, c = e[i - 1:i + 2]
    return float(degs[i] + 5 * (a - c) / (2 * (a - 2 * b + c)))


rows = []
for g in TIES:
    for E0 in INNER:
        row = {'tie': g, 'level': E0}
        for label, kind in (('one level, neighbors opposite', 'one opposite'), ('both levels, plus against minus', 'both, plus and minus against each other')):
            e = np.array([net.flicker(order(net, kind, np.radians(d), g, E0), K) for d in degs]) * unit
            row[label] = {'least energy at, degrees': lowest(e), 'falls from the first 5 degrees on': bool(e[1] < e[0]), 'falls all the way to 90': bool((np.diff(e) < 0).all()),
                          'gives, joules a voxel, from 0 to the lowest': float(e[0] - e.min()), 'and from 0 to 45 degrees': float(e[0] - e[9])}
        bare = lambda d: [one(p, p * np.radians(d), g, E0, net.z, trim=False) for p in net.signs]
        e = np.array([net.flicker(bare(d), K) for d in degs]) * unit
        row['one level, neighbors opposite, no trim'] = {'least energy at, degrees': lowest(e), 'falls all the way to 90': bool((np.diff(e) < 0).all())}
        s = (1 + 2 * g * g) / (4 * g * g)
        row['both: the formula for a level near nought, degrees'] = float(np.degrees(np.arcsin(np.sqrt(s)))) if s < 1 else 90.
        rows.append(row)

near = {}
for g in (1., 2.):                                                    # does the formula hold where it was made, at a level near nought?
    e = np.array([net.flicker(order(net, 'both, plus and minus against each other', np.radians(d), g, .05), K) for d in degs])
    near[f'tie {g:g}, level 0.05'] = lowest(e)

part = np.linspace(0, 1, 21)
gap = []
for f in part:
    e = [net.flicker(order(net, k, np.radians(45), .6, 4.), fine, inner=f) for k in ('one opposite', 'one alike')]
    gap.append(float((e[1] - e[0]) * unit))
gap = np.array(gap)
turn = [float(part[i] - gap[i] * (part[i + 1] - part[i]) / (gap[i + 1] - gap[i])) for i in range(len(part) - 1) if gap[i] * gap[i + 1] < 0]
turns = {}
for deg in (15, 30, 45, 60, 75):
    for g in TIES:
        for E0 in INNER:
            v = []
            for f in part[::4]:
                e = [net.flicker(order(net, k, np.radians(deg), g, E0), K, inner=f) for k in ('one opposite', 'one alike')]
                v.append(e[1] - e[0])
            i = [j for j in range(len(v) - 1) if v[j] * v[j + 1] < 0]
            turns[f'{deg} {g:g} {E0:g}'] = [float(part[::4][j] - v[j] * .2 / (v[j + 1] - v[j])) for j in i]
all_turns = [t[0] for t in turns.values() if len(t) == 1]
short = lambda r: [r['tie'], r['level'], r['one level, neighbors opposite']['least energy at, degrees'], r['one level, neighbors opposite, no trim']['least energy at, degrees'],
                   r['both levels, plus against minus']['least energy at, degrees'], r['both: the formula for a level near nought, degrees'],
                   r['one level, neighbors opposite']['gives, joules a voxel, from 0 to the lowest'], r['both levels, plus against minus']['gives, joules a voxel, from 0 to the lowest']]
save('curves_' + name, {
    'net': name, 'pairs of tie and level': len(rows),
    'falls from 0 on: one level, both': [sum(r[k]['falls from the first 5 degrees on'] for r in rows) for k in ('one level, neighbors opposite', 'both levels, plus against minus')],
    'one level falls all the way to 90 (trimmed, not trimmed)': [sum(r[k]['falls all the way to 90'] for r in rows) for k in ('one level, neighbors opposite', 'one level, neighbors opposite, no trim')],
    'tie, level; lowest angle for one level, the same without trim, for both; formula; joules given by one, by both': [short(r) for r in rows],
    'both, at a level near nought': near,
    "section 9VA's example, 45 degrees, tie 0.6, level 4: share of the inner contact, alike less opposite in joules a voxel": [[float(a), float(b)] for a, b in zip(part, gap)],
    'the vote turns at': turn, 'over all 80 settings: turn once, never, more than once': [len(all_turns), sum(not t for t in turns.values()), sum(len(t) > 1 for t in turns.values())],
    'the share at the turn, least, middle, most': [float(np.min(all_turns)), float(np.median(all_turns)), float(np.max(all_turns))] if all_turns else None}, show=False)
import json
t = json.load(open(f'out/curves_{name}.json'))
print(json.dumps(t))
