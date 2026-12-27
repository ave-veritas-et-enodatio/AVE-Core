"""Added after the lines. A foam without order, where three voxels share every seam, so that no way of plus and minus in turn exists and the mirror rule no longer
follows from the theorem. Voxels are the cells round evenly strewn points in a closed box, a contact through every wall, along the line between the two middles,
its strength as the wall's area. Does the flicker still want minus wound opposite to plus? And voxels with both levels: all alike? Argument: seed of the foam.
Writes out/foam_<seed>.json."""
import itertools, sys
import numpy as np
from scipy.spatial import Voronoi
from wi_net import Net, both, one, save, spin

seed = int(sys.argv[1])                                                # wi_free.py takes the cells from here, too
rng = np.random.default_rng(100 + seed)
N = 48


def cells(p):
    """Walls between the cells round points p in a closed box of side 1: pairs, direction, area, and how often the box is crossed."""
    im = np.array(list(itertools.product((-1, 0, 1), repeat=3)))
    all_p = (p[None] + im[:, None]).reshape(-1, 3)
    v = Voronoi(all_p)
    home = len(p) * int(np.where((im == 0).all(1))[0][0])
    walls = []
    for (a, b), r in zip(v.ridge_points, v.ridge_vertices):
        for i, j in ((a, b), (b, a)):
            if home <= i < home + len(p):
                d = all_p[j] - all_p[i]
                q = v.vertices[r] - v.vertices[r].mean(0)
                area = np.linalg.norm(sum(np.cross(q[m], q[(m + 1) % len(q)]) for m in range(len(q)))) / 2
                walls.append((i - home, j % len(p), d / np.linalg.norm(d), area, im[j // len(p)]))
    return walls, v, home


p = rng.random((N, 3))
for _ in range(60 if seed < 4 else 2):                                 # points move to the middles of their cells: an even foam without order; from seed 4 on a rough one
    walls, v, home = cells(p)
    new = []
    for i in range(N):
        c = v.vertices[v.regions[v.point_region[home + i]]]
        new.append(c.mean(0))
    p = np.array(new) % 1
walls, _, _ = cells(p)
mean = np.mean([w[3] for w in walls])
walls = [w for w in walls if w[3] > .02 * mean]
long = [np.linalg.norm(p[w[1]] + w[4] - p[w[0]]) for w in walls]            # lengths of the contacts, in sides of the box
count = np.bincount([w[0] for w in walls], minlength=N)
total = np.array([sum(w[3] for w in walls if w[0] == i) for i in range(N)]) / mean


def energy(voxels):
    """Energy of the filled levels a voxel, over four closings of the box."""
    size = [2 * (1 + len(v[0])) for v in voxels]
    at = np.concatenate([[0], np.cumsum(size)])
    base = np.zeros((at[-1],) * 2, complex)
    for i, (lev, trim) in enumerate(voxels):
        base[range(at[i], at[i + 1]), range(at[i], at[i + 1])] = np.repeat([trim] + [l[0] for l in lev], 2)
    e = 0
    for turn in TURNS:
        H = base.copy()
        for i, j, d, area, cross in walls:                              # every wall is met from both sides, so half of it each time
            m = Net.port(voxels[i], d).conj().T @ (1j * spin(d)) @ Net.port(voxels[j], -d) * area / mean * np.exp(1j * cross @ turn) / 2
            H[at[i]:at[i + 1], at[j]:at[j + 1]] += m
            H[at[j]:at[j + 1], at[i]:at[i + 1]] += m.conj().T
        e -= np.abs(np.linalg.eigvalsh(H)).sum() / 2
    return e / len(TURNS) / N


TURNS = np.pi * np.array([[.5, .5, .5], [.5, 1.5, .8]])
sign = rng.permutation(np.repeat([1, -1], N // 2))                     # plus and minus strewn at random
for _ in range(400):                                                   # then as many walls as can be had between plus and minus, by single swaps
    i, j = rng.integers(N, size=2)
    if sign[i] != sign[j]:
        old = sum(w[3] for w in walls if sign[w[0]] != sign[w[1]])
        sign[[i, j]] = sign[[j, i]]
        if sum(w[3] for w in walls if sign[w[0]] != sign[w[1]]) < old:
            sign[[i, j]] = sign[[j, i]]
strewn = rng.permutation(sign)
if __name__ == '__main__':
    some = [(deg, g, E0) for deg in (15, 45, 75) for g in (.3, 1., 2.) for E0 in (1., 4.)]
    # On a net with odd rings a whole turn more or less at a contact is no longer a matter of naming, so left and right all through are two different vacua here.
    rows = []


    def descend(make, h):
        """Turn single voxels over as long as that lowers the energy, two rounds at the most. Returns the hands and the energy."""
        h, e = h.copy(), energy([make(i, c) for i, c in enumerate(h)])
        for _ in range(2):
            moved = False
            for i in rng.permutation(N):
                h[i] *= -1
                f = energy([make(j, c) for j, c in enumerate(h)])
                if f < e - 1e-12:
                    e, moved = f, True
                else:
                    h[i] *= -1
            if not moved:
                break
        return h, e


    for deg, g, E0 in some:
        x = np.radians(deg)
        r = {'thread': deg, 'tie': g, 'level': E0}
        for label, s in (('in turn as far as it goes', sign), ('strewn', strewn)):
            make = lambda i, c: one(s[i], c * x, g, E0, 0)
            e = {'opposite': [energy([make(i, h * s[i]) for i in range(N)]) for h in (1, -1)], 'alike': [energy([make(i, h) for i in range(N)]) for h in (1, -1)],
                 'at random': [energy([make(i, m) for i, m in enumerate(rng.choice([1, -1], N))]) for _ in range(3)]}
            r['one level, ' + label] = {**e, 'lowest': min(e, key=lambda k: min(e[k]))}
        make = lambda i, c: both(c * x, -c * x, g, E0)
        whole = lambda i, c: both(c * x, c * x, g, E0)
        e = {'plus against minus, all alike': [energy([make(i, h) for i in range(N)]) for h in (1, -1)],
             'plus against minus, hands at random': [energy([make(i, m) for i, m in enumerate(rng.choice([1, -1], N))]) for _ in range(3)],
             'one way as a whole, all alike': [energy([whole(i, h) for i in range(N)]) for h in (1, -1)],
             'one way as a whole, hands at random': [energy([whole(i, m) for i, m in enumerate(rng.choice([1, -1], N))]) for _ in range(3)]}
        r['both levels'] = {**e, 'lowest': min(e, key=lambda k: min(e[k]))}
        better = 1 if e['plus against minus, all alike'][0] < e['plus against minus, all alike'][1] else -1
        flipped = [make(i, better) for i in range(N)]
        flipped[0] = make(0, -better)
        r['both levels: one voxel wound the other way in the better of the two, steps in all'] = (energy(flipped) - min(e['plus against minus, all alike'])) * N
        rows.append(r)
    deep = []
    for deg, g, E0 in ((45, 1., 4.), (75, .3, 1.), (30, 2., 1.))[:2]:
        x = np.radians(deg)
        make = lambda i, c: both(c * x, -c * x, g, E0)
        even = [energy([make(i, h) for i in range(N)]) for h in (1, -1)]
        h, e = descend(make, rng.choice([1, -1], N))
        deep.append({'thread, tie, level': [deg, g, E0], 'all left, all right, and from random hands by single turns, steps a voxel': [*even, e], 'voxels of one hand at the end': int((h > 0).sum())})
    keys = ('one level, in turn as far as it goes', 'one level, strewn', 'both levels')
    tally = {k: {w: sum(r[k]['lowest'] == w for r in rows) for w in rows[0][k] if w != 'lowest'} for k in keys}
    flip = [r['both levels: one voxel wound the other way in the better of the two, steps in all'] for r in rows]
    save(f'foam_{seed}', {
        'voxels': N, 'walls a voxel: least, mean, most': [int(count.min()), float(count.mean()), int(count.max())],
        'share of wall between plus and minus: in turn, strewn': [sum(w[3] for w in walls if s[w[0]] != s[w[1]]) / sum(w[3] for w in walls) for s in (sign, strewn)],
        'which way lies lowest, in how many of %d settings' % len(rows): tally,
        'one voxel wound the other way in the better vacuum costs, steps: over nought in, least, middle, most': [sum(f > 0 for f in flip), min(flip), float(np.median(flip)), max(flip)],
        'left all through less right all through, steps a voxel, both levels: least and most': [float(f([r['both levels']['plus against minus, all alike'][0] - r['both levels']['plus against minus, all alike'][1] for r in rows])) for f in (min, max)],
        'from random hands by single turns': deep, 'rows': rows}, show=False)
    import json
    d = json.load(open(f'out/foam_{seed}.json'))
    d.pop('rows')
    print(json.dumps(d, indent=1))
