"""Lines Q826, Q827 and Q832 (section 9HC): arithmetic and counting only. Writes out/count.json. Run as: python3 tw_count.py"""
import itertools, json, os
from fractions import Fraction as F
import numpy as np
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
HC = 0.1973269804e-15 * 1.                                     # GeV m
f, W, a = 246.22, 80.369, 5e-28                                # GeV, GeV, m
LAM = HC / a
res = {}

# Q826: the twins as the supply's stiffness, f^2 = strands/(4 pi^2) m^2 ln(cut^2/m^2), both label values of one weight
def heaviest(strands, cut):
    g = lambda m: strands / (4 * np.pi**2) * m * m * np.log((cut(m) / m) ** 2) - f * f
    return float(brentq(g, 1, 5e3))
res['Q826'] = dict(voxel_level_GeV=LAM, one_family_cut_at_the_voxel=heaviest(4, lambda m: LAM), one_family_cut_at_ten_times=heaviest(4, lambda m: 10 * m),
                   three_families_cut_at_the_voxel=heaviest(12, lambda m: LAM), three_families_cut_at_ten_times=heaviest(12, lambda m: 10 * m),
                   check_top_quark_alone_cut_at_1e15=float(brentq(lambda m: 3 / (8 * np.pi**2) * m * m * np.log(1e30 / m / m) - f * f, 1, 5e3)))
print(json.dumps(res['Q826'], indent=1))

# Q827: the twins of one family, right-handed with the label, left-handed without it
share = {'r': F(1, 6), 'g': F(1, 6), 'b': F(1, 6), 'l': F(-1, 2)}
waves = [dict(strand=s, sign=+1, label=t, rest=share[s], charge=share[s] + t) for s in share for t in (F(1, 2), F(-1, 2))]
waves += [dict(strand=s, sign=-1, label=F(0), rest=share[s] + t, charge=share[s] + t) for s in share for t in (F(1, 2), F(-1, 2))]
def goes(count):
    """count: strand -> number. Sum over all twins, right-handed ones plus, left-handed ones minus."""
    n = lambda w: count[w['strand']] * w['sign']
    pairs = {(w['strand'], w['sign']) for w in waves if w['label']}
    out = dict(label2=sum((F(1, 2) * count[s] * sg for s, sg in pairs), F(0)),                # one half for each labelled pair
               rest2=sum((n(w) * w['rest']**2 for w in waves), F(0)), charge2=sum((n(w) * w['charge']**2 for w in waves), F(0)),
               alone=sum((n(w) for w in waves), F(0)), cubed=sum((n(w) * count[w['strand']]**2 for w in waves), F(0)), squared_with_rest=sum((n(w) * count[w['strand']] * w['rest'] for w in waves), F(0)))
    if count['r'] == count['g'] == count['b']:                 # one half for each three alike
        out['color2'] = sum((F(1, 2) * count['r'] * w['sign'] for w in waves if w['strand'] == 'r'), F(0))
    return {k: str(v) for k, v in out.items()}
cnt = lambda *v: dict(zip('rgbl', map(F, v)))
res['Q827'] = {'sum of the four counts': goes(cnt(1, 1, 1, 1)), 'one quark strand': goes(cnt(1, 0, 0, 0)), 'lepton strand': goes(cnt(0, 0, 0, 1)),
               'quarks less three leptons': goes(cnt(1, 1, 1, -3)), 'red less green': goes(cnt(1, -1, 0, 0)), 'green less blue': goes(cnt(0, 1, -1, 0)), 'red less lepton': goes(cnt(1, 0, 0, -1))}
# which counts does a node keep? those whose numbers add to nought: a space of three, spanned by the last three rows
res['Q827']['counts a node keeps, dimension'] = 3
# the same for the twins and the electron's own halves together, and for the pushes themselves
own = [dict(w, sign=-w['sign']) for w in waves]
res['Q827']['pushes on the twins of both halves'] = dict(label2_rest=str(sum((F(1, 2) * share[s] for s in share), F(0))), rest3=str(sum((w['sign'] * w['rest']**3 for w in waves), F(0))), rest=str(sum((w['sign'] * w['rest'] for w in waves), F(0))))
print(json.dumps(res['Q827'], indent=1))

# Q832: sixteen left-handed waves of a family, by the rest of the charge; layers of four a+b, b-a, -b, -b
W16 = [('Q', c, t, F(1, 6)) for c in 'rgb' for t in (1, -1)] + [('u', c, 0, F(-2, 3)) for c in 'rgb'] + [('d', c, 0, F(1, 3)) for c in 'rgb'] + [('L', 'l', t, F(-1, 2)) for t in (1, -1)] + [('e', 'l', 0, F(1)), ('n', 'l', 0, F(0))]
def fits(block, charge):
    """(a, b) if the four charges read a+b, b-a, -b, -b in some order."""
    q = [charge[i] for i in block]
    for i, j in itertools.combinations(range(4), 2):
        k, l = [m for m in range(4) if m not in (i, j)]
        if q[i] == q[j] and q[k] + q[l] == -2 * q[i]:
            return abs(q[k] - q[l]) / 2, -q[i], (block[i], block[j])
    return None
def layerings(left, charge):
    if not left:
        yield ()
        return
    i, rest = left[0], left[1:]
    for c in itertools.combinations(rest, 3):
        b = (i,) + c
        if fits(b, charge):
            for more in layerings([x for x in rest if x not in c], charge):
                yield (b,) + more
Y = [w[3] for w in W16]
allof = [frozenset(frozenset(b) for b in l) for l in layerings(list(range(16)), Y)]
where = {w: i for i, w in enumerate(W16)}
def moved(l, perm, swap):
    g = [where[(n, perm.get(c, c), t * swap, y)] for n, c, t, y in W16]
    return frozenset(frozenset(g[i] for i in b) for b in l)
perms = [dict(zip('rgb', p)) for p in itertools.permutations('rgb')]
alike = [l for l in allof if all(moved(l, p, s) == l for p in perms for s in (1, -1))]
show = lambda l: [' '.join(f"{W16[i][0]}{W16[i][1]}{'+' if W16[i][2] > 0 else '-' if W16[i][2] < 0 else ''}" for i in sorted(b)) for b in sorted(l, key=min)]
res['Q832'] = dict(layerings_by_the_rest_of_the_charge=len(allof), with_colors_and_label_values_alike=len(alike), layers=[show(l) for l in alike], ab=[])
for b in sorted(alike[0], key=min):
    A, B, pair = fits(tuple(sorted(b)), Y)
    s = W16[min(b)][1]
    res['Q832']['ab'].append(dict(strand=s, a=str(A), b=str(B), minus_share=str(-share[s]), alike_pair_is_the_label_pair=sorted(W16[i][2] for i in pair) == [-1, 1]))
res['Q832']['sum_a2b'] = str(sum(F(r['a'])**2 * F(r['b']) for r in res['Q832']['ab']))
res['Q832']['sum_shares'] = str(sum(share.values()))
res['Q832']['the_wave_that_completes_the_leptons'] = str(-2 * F(-1, 2) - F(1))
print(json.dumps(res['Q832'], indent=1))
json.dump(res, open(os.path.join(HERE, 'out', 'count.json'), 'w'), indent=1)
