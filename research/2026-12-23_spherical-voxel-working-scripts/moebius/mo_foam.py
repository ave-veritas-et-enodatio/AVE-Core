"""A corner and a whole foam whose walls each ask for half a turn (Q2105 to Q2108).

python3 mo_foam.py corner | kelvin | part <0..3> | sum
'part' does a quarter of the foams without order each, so that four can run side by side; 'sum' puts them together.
Lowest levels are the lowest FOUND, from many starts with random kicks that are made smaller and smaller.
"""
import sys
import time
import numpy as np
from scipy.optimize import minimize
import mo_lib as m

FOAMS = [('thrown', s) for s in (1, 2, 3, 4, 5)] + [('evened', s) for s in (11, 12, 13, 14, 15)]
STARTS, SWEEPS = 60, 3000


def foam(kind, s, N=200):
    return m.thrown(s, N, even=3 if kind == 'evened' else 0)


def count(f, th):
    """Hands of a phase pattern: how many seams, of which way round, how many three-phase, and the corner rule."""
    h, d, size = m.hands(f, th)
    edge = np.any(abs(d) > np.pi - 1e-6, axis=1)                  # a step of exactly half a turn: neither way is shorter
    out = np.zeros(5, int)
    broken = 0
    for faces, cx in zip(f.corner_seams, f.corner_x):
        tot, n = 0, 0
        for key, T, other in faces:
            s = f.sno[key]
            if h[s] == 0:
                continue
            n += 1
            away = f.pos(other) + 0 * cx                          # the voxel across: the seam runs out away from it
            here = f.pos(key[0]) + np.array(T) @ f.cell
            tot += h[s] * np.sign(f.seam_a[s] @ (here - away))
        out[n] += 1
        broken += abs(tot) > 0.5
    three = np.all(abs(abs(d) - 2 * np.pi / 3) < np.pi / 12, axis=1) & (h != 0)
    real = (h != 0) & ~edge
    return dict(seams=len(h), hand=float(real.mean()), plus=float((real & (h > 0)).sum() / max(1, real.sum())), undecided=float(edge.mean()),
                three_phase=float(three.mean()), size2=float((size ** 2).mean()), corners=out.tolist(), broken=int(broken))


what = sys.argv[1]
t0 = time.time()

if what == 'corner':
    print('--- one corner: four voxels, six alike walls')
    rng = np.random.default_rng(3)
    I, J = np.triu_indices(4, 1)
    res = {}
    for dim, tag in ((1, 'a sign'), (2, 'a circle'), (3, 'a ball')):
        es, angles = [], []
        for _ in range(200):
            s = rng.normal(size=(4, dim))
            s /= np.linalg.norm(s, axis=1)[:, None]
            for _ in range(20000):
                old = s.copy()
                for i in rng.permutation(4):
                    v = -(s.sum(0) - s[i])
                    if np.linalg.norm(v) > 1e-12:
                        s[i] = v / np.linalg.norm(v)
                if abs(s - old).max() < 1e-14:
                    break
            es.append((s[I] * s[J]).sum())
            angles.append(np.sort(np.degrees(np.arccos(np.clip((s[I] * s[J]).sum(1), -1, 1)))))
        es = np.array(es)
        a = np.array(angles)[es < es.min() + 1e-9]
        res[tag] = dict(level=es.min(), of_wish=-es.min() / 6, rest_states_seen=len(a), smallest_angle=[a[:, 0].min(), a[:, 0].max()])
        print('  %-9s level %.6f J, that is %.4f of the wish; two of the six steps add up to 360 less the rest, smallest step %.1f to %.1f' % (
            tag, es.min(), -es.min() / 6, a[:, 0].min(), a[:, 0].max()))
    # on a circle: always two opposite pairs; how near can any of the four seams come to three alike steps?
    al = np.linspace(0, np.pi, 100001)
    th = np.array([0 * al, 0 * al + np.pi, al, al + np.pi])
    tri = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    off = min(max(abs(abs(np.degrees(m.wrap(th[p][k] - th[q][k]))) - 120) for p, q in ((a, b), (b, c), (a, c))) for a, b, c in tri for k in range(0, 100001, 500))
    print('  on a circle every lowest state is two opposite pairs; the best of its seams is still %.1f degrees off three alike steps' % off)
    res['circle_best_seam_off'] = float(off)
    print('--- phases at random: how often a seam has a hand, and is three-phase')
    x = rng.uniform(-np.pi, np.pi, (4000000, 2))
    c = m.wrap(-x.sum(1))
    h = np.rint((x.sum(1) + c) / 2 / np.pi)
    t = np.all(abs(abs(np.c_[x, c]) - 2 * np.pi / 3) < np.pi / 12, axis=1) & (h != 0)
    res['chance'] = dict(hand=float((h != 0).mean()), three_phase=float(t.mean()))
    print('  hand %.4f (by head 1/4), three-phase %.5f (by head %.5f)' % ((h != 0).mean(), t.mean(), 2 * 3 * 15 ** 2 / 360 ** 2))
    rows = []
    for f in (m.kelvin_box(4), m.weaire_phelan(2), foam('thrown', 1), foam('evened', 11)):
        for k in range(3):
            rows.append(dict(foam=f.name, **count(f, rng.uniform(0, 2 * np.pi, f.N))))
        print('  ', rows[-1])
    res['corner_rule'] = rows
    m.save('foam_corner', res)

if what == 'kelvin':
    print('--- Kelvin\'s foam')
    res = {}
    f1 = m.kelvin()
    p = f1.area / f1.h
    hexa = f1.area > 0.4
    wish = p.sum()

    def lam(k, w):
        return (w * np.cos(f1.r @ k)).sum()

    def bottom(w):
        """Lowest wave of the couplings: no pattern of any pointer can lie lower (one voxel to the box)."""
        best = (9e9, None)
        g = np.linspace(-1, 1, 9) * 2 * np.pi / 2 ** (1 / 3)
        for k0 in np.array(np.meshgrid(g, g, g)).reshape(3, -1).T[::7]:
            r = minimize(lam, k0, args=(w,), method='BFGS', options=dict(gtol=1e-10))
            if r.fun < best[0] - 1e-12:
                best = (r.fun, r.x)
        return best
    e, k = bottom(p)
    steps = np.degrees(abs(m.wrap(f1.r @ k)))
    print('  hexagons to squares %.3f by area over gap, %.3f by area' % (p[hexa].mean() / p[~hexa].mean(), f1.area[hexa].mean() / f1.area[~hexa].mean()))
    print('  lowest wave: level %.6f of a wish of %.6f, that is %.4f; steps over hexagons %s, over squares %s' % (e, wish, -e / wish, steps[hexa].round(3), steps[~hexa].round(3)))
    res['lowest_wave'] = dict(share=-e / wish, hexagon_steps=steps[hexa], square_steps=steps[~hexa], ratio_gap=p[hexa].mean() / p[~hexa].mean(),
                              ratio_area=f1.area[hexa].mean() / f1.area[~hexa].mean())
    scan = []
    for q in (1.0, 1.3, 1.45, 1.49, 1.51, 1.55, 2.0, 3.0):
        w = np.where(hexa, q, 1.0)
        e, k = bottom(w)
        scan.append((q, -e / w.sum(), np.degrees(abs(m.wrap(f1.r @ k)))[hexa].min(), np.degrees(abs(m.wrap(f1.r @ k)))[~hexa].max()))
        print('  hexagons %.2f times as strong: %.4f of the wish, smallest step over a hexagon %.1f, largest over a square %.1f' % scan[-1])
    res['scan'] = scan
    f = m.kelvin_box(4)
    J = f.coupling('gap')
    for dim, tag in ((1, 'a sign'), (2, 'a circle'), (3, 'a ball')):
        e, s, es = m.lowest(f, J, dim, 20, 2000)
        row = dict(level=e, of_wish=-e / J.sum(), found=int((es < e + 1e-6).sum()))
        if dim == 2:
            row.update(count(f, np.arctan2(s[:, 1], s[:, 0])))
        res[tag] = row
        print('  box of %d, %s: %.6f of the wish, reached %d times in 20' % (f.N, tag, -e / J.sum(), row['found']), {k: row[k] for k in ('hand', 'undecided', 'three_phase') if k in row})
    print('--- Weaire and Phelan\'s foam')
    for mm in (1, 2):
        f = m.weaire_phelan(mm)
        for rule in ('gap', 'area', 'alike'):
            J = f.coupling(rule)
            lv = {}
            for dim, tag in ((1, 'a sign'), (2, 'a circle'), (3, 'a ball')):
                e, s, es = m.lowest(f, J, dim, 60, 2000)
                lv[tag] = -e / J.sum()
                if dim == 2:
                    c = count(f, np.arctan2(s[:, 1], s[:, 0]))
                    hit = int((es < e + 1e-6).sum())
            res[f'weaire_phelan_{mm}_{rule}'] = dict(shares=lv, found=hit, **c)
            print('  box %d, %-5s' % (mm, rule), {k: round(v, 5) for k, v in lv.items()}, 'reached %d in 60;' % hit, 'hand %.3f, undecided %.3f, three-phase %.3f' % (c['hand'], c['undecided'], c['three_phase']), c['corners'])
    m.save('foam_kelvin', res)

if what == 'part':
    part = int(sys.argv[2])
    rows = []
    jobs = [(k, s, 200, r) for r in ('gap', 'area', 'alike') for k, s in FOAMS] + [(k, s, n, 'gap') for n in (100, 400) for k, s in (('thrown', 1), ('evened', 11))]
    for n, (kind, s, N, rule) in enumerate(jobs):
        if n % 4 != part:
            continue
        f = foam(kind, s, N)
        J = f.coupling(rule)
        row = dict(foam=f.name, kind=kind, N=N, rule=rule)
        for dim, tag in ((2, 'circle'), (1, 'sign'), (3, 'ball')):
            if dim != 2 and (rule != 'gap' or N != 200):
                continue
            e, sp, es = m.lowest(f, J, dim, STARTS, SWEEPS, seed=n + 1)
            row[tag] = -e / J.sum()
            row[tag + '_spread'] = float((np.median(es) - e) / J.sum())
            row[tag + '_found'] = int((es < e + 1e-6 * abs(e)).sum())
            if dim == 2:
                th = np.arctan2(sp[:, 1], sp[:, 0])
                row.update(count(f, th))
                row['phases'] = th.round(6).tolist() if rule == 'gap' else None
        rows.append(row)
        print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items() if k != 'phases'}, round(time.time() - t0), flush=True)
    m.save(f'foam_part{part}', rows)

if what == 'sum':
    rows = sum((m.load(f'foam_part{p}') for p in range(4)), [])
    res = {}
    for rule in ('gap', 'area', 'alike'):
        for kind in ('thrown', 'evened'):
            r = [x for x in rows if x['rule'] == rule and x['kind'] == kind and x['N'] == 200]
            a = {k: (float(np.mean([x[k] for x in r])), float(min(x[k] for x in r)), float(max(x[k] for x in r))) for k in ('circle', 'hand', 'plus', 'undecided', 'three_phase', 'size2')}
            if rule == 'gap':
                a.update({k: (float(np.mean([x[k] / x['circle'] for x in r])), float(min(x[k] / x['circle'] for x in r)), float(max(x[k] / x['circle'] for x in r))) for k in ('sign', 'ball')})
            a['broken'] = sum(x['broken'] for x in r)
            a['corners'] = np.sum([x['corners'] for x in r], 0).tolist()
            res[f'{rule} {kind}'] = a
            print(rule, kind, {k: tuple(round(y, 4) for y in v) if isinstance(v, tuple) else v for k, v in a.items()})
    for x in rows:
        if x['N'] != 200:
            print('  other size', x['foam'], x['N'], {k: round(x[k], 4) for k in ('circle', 'hand', 'three_phase', 'size2')})
    res['other_sizes'] = [{k: x[k] for k in ('foam', 'N', 'circle', 'hand', 'three_phase', 'size2')} for x in rows if x['N'] != 200]
    m.save('foam_sum', res)
print('%.0f s' % (time.time() - t0))
