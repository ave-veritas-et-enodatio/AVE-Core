import sys, json, math
import numpy as np
sys.path.insert(0, '/tmp/calc/eom')
from br_dress import build
src = open('/tmp/calc/ring/ring_tests.py').read().split('# ---------- controls ----------')[0]
exec(src)
x = json.load(open('/tmp/calc/ring/ring_extra.json'))
res = {}
for L in (4, 5):
    t = tables(L); K = t['K']; P, _, rank = spec(K)
    worst = 0.0; nr = set()
    for c in range(K.shape[1]):
        v = K[:, c]; worst = max(worst, abs(float(E0 * v @ (np.eye(K.shape[0]) - P) @ v))); nr.add(int(np.abs(v).sum()))
    res[str(t['N'])] = dict(greatest_cost_whole_turn_of_one_contact_kappa=worst, rings_in_it=sorted(nr))
x['control2'] = res
# patterns of A: are they the same kind at the three rings tested
o = json.load(open('/tmp/calc/ring/ring_tests.json'))
x['A_patterns'] = {r: v['pattern'] for r, v in o['A'].items()}
x['G1_patterns'] = {r: v['pattern_with_neighbours'] for r, v in o['G1'].items()}
json.dump(x, open('/tmp/calc/ring/ring_extra.json', 'w'), indent=1)
print(res); print(x['A_patterns']); print(x['G1_patterns'])
