"""The smaller findings of the independent check of sections 9HB and 9HC, tested again. Writes out/small.json. Run as: python3 ck_small.py (under a minute)"""
import importlib.util, itertools, json, math, os, types
import numpy as np
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}

# 1. How soft the hand of 9HC is: on a wave it reads cos k1 cos k2 cos k3, and the push takes hold with the square of (1 - hand)/2
k = 2 * np.pi * (np.arange(8) + .5) / 8                        # the net of 8 voxels a side closes with a minus
g = np.array([math.cos(a) * math.cos(b) * math.cos(c) for a, b, c in itertools.product(k, k, k)])
wide = np.random.default_rng(0).uniform(-np.pi, np.pi, (2000000, 3))
G = np.cos(wide).prod(1)
pull = lambda x: dict(share_with_a_hand_under_one_half=float((abs(x) < .5).mean()), pull_on_right_over_left=float((((1 - abs(x)) / 2)).mean() / ((1 + abs(x)) / 2).mean()),
                      pull_on_right_over_left_by_squares=float((((1 - abs(x)) / 2) ** 2).mean() / (((1 + abs(x)) / 2) ** 2).mean()))
OUT['soft hand'] = {'8 voxels a side': pull(g), 'endless net': pull(G)}

# 2. The heaviest twins the supply can give, against where the sum over waves is cut
f = 246.22
heavy = lambda strands, times: float(brentq(lambda m: strands / (4 * math.pi ** 2) * m * m * math.log(times ** 2) - f * f, 1, 5e3))
OUT['twins in step, GeV'] = {f'one family, cut at {t} times their weight': heavy(4, t) for t in (2, 3, 5, 10)}

# 3. The rings of 9HB closed the other way, so that each strand has a wave at a quarter turn, as the test note says in words
src = open(os.path.join(HERE, '..', 'grip', 'gr_ring.py')).read()
as_is, turned = 'close = L, -1 if L % 4 == 0 else 1', 'close = L, 1 if L % 4 == 0 else -1'
assert src.count(as_is) == 1


def ring(text):
    m = types.ModuleType('ring')
    m.__file__ = os.path.join(HERE, '..', 'grip', 'gr_ring.py')
    exec(compile(text, 'gr_ring.py', 'exec'), m.__dict__)
    return m


rows = {}
for name, m in (('as saved', ring(src)), ('as described', ring(src.replace(as_is, turned)))):
    for L in (4, 6):
        for node in (2., 4.):
            e = {d: m.work(L, node, d) for d in ((0, 0, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0), (1, 1, 1, 0))}
            z = e[0, 0, 0, 0]
            cost = {''.join(map(str, d)): r['lowest'] - z['lowest'] for d, r in e.items() if any(d)}
            cost['next of the same kind'] = z['second'] - z['lowest']
            rows[f'{name}, {L} voxels, node {node:g}'] = dict(least_cost=min(cost.values()), cost=cost, **{n: z[n] for n in ('ripple_filling', 'ripple_filling_odd', 'ripple_hops')})
OUT['rings'] = rows

# 4. Which partners balance an electron's strand (share -1/2)? Three partners in twelfths up to 5/2, none of which could take the electron away by itself (that is a share of +1/2)
trio = [(a, b, c) for a in range(-30, 31) for b in range(a, 31) for c in [6 - a - b] if b <= c <= 30 and 6 not in (a, b, c)]
cubes = lambda shares: sum(s ** 3 for s in shares)
label = lambda shares: sum(shares)
OUT['partners'] = {'sets of three in twelfths': len(trio), 'of these all alike': [t for t in trio if t[0] == t[2]],
                   'one partner of share +1/2: shares add to': label((-.5, .5)), 'and light\'s cubes on the labelled waves': sum((s + t) ** 3 for s in (-.5, .5) for t in (-.5, .5)),
                   'three of -1/2 and one of 3/2: shares add to': label((-.5, -.5, -.5, 1.5)), 'their cubes': sum((s + t) ** 3 for s in (-.5, -.5, -.5, 1.5) for t in (-.5, .5)),
                   'family without a label, wave numbers by charge squared': 1 * 1 + 3 * (1 / 9) - 3 * (4 / 9)}

# 5. The spacing below which a node may stand among the light waves: one formula, three figures for the strong push's part
HC, YEAR, mp, mpi, tau = .1973269804e-15, 365.25 * 86400, .938272, .134977, 2.4e34


def widest(W0, growth, d=5e-28):
    rate = mp / (32 * math.pi) * (1 - mpi ** 2 / mp ** 2) ** 2 * (growth * W0 / (HC / d) ** 2) ** 2
    return d * (6.582119569e-25 / rate / YEAR / tau) ** .25


OUT['widest spacing, m'] = {'section 9HB, 0.13 GeV^2': widest(.13, 1), 'section 9DD, 0.11 GeV^2': widest(.11, 1), '0.13 GeV^2 with the growth on the way out': widest(.13, 2.5)}

# 6. A leak from a left half to its own twin weighs on the neutrino as well, which carries the same label
sheets = lambda weight_eV: math.log(HC * 1e9 / 5e-28 / weight_eV) / math.log(1 / .46)
OUT['sheets of the coat'] = {'electron, 0.511 MeV': sheets(.51099895e6), 'neutrino, 0.45 eV': sheets(.45), 'more for the neutrino': sheets(.45) - sheets(.51099895e6)}

# 7. The Z: label less 0.23122 times charge, and the same from the measured asymmetry 0.1515 +- 0.0019 (Particle Data Group)
s = .23122
ratio = lambda A: math.sqrt((1 - A) / (1 + A))
OUT['Z'] = dict(left=-.5 + s, right=s, ratio=s / (.5 - s), share_of_the_right_half=s * s / (s * s + (.5 - s) ** 2), ratio_from_the_asymmetry=ratio(.1515), low=ratio(.1534), high=ratio(.1496))

if __name__ == '__main__':
    json.dump(OUT, open(os.path.join(HERE, 'out', 'small.json'), 'w'), indent=1)
    print(json.dumps(OUT, indent=1))
