"""read-outs of the repeats and of the unchanged re-runs printed every ten turns; growth of the tip angle by a least-squares line through ln(tip) against turn number"""
import json
import numpy as np
from math import pi, log
J = lambda f: json.loads(open('/tmp/calc/runs/' + f + '.json').read())
print('V1 (every other sphere held, full spring, energy 2.0, 20 turns): largest tip angle', J('../v1')['tilt_max'])
for new, old in (('b4_7', 'b1_9'), ('b4_8', 'b1_10'), ('b4_9', 'b1_5'), ('b4_10', 'b1_8'), ('b4_12', 'b1_4'), ('b4_13', 'b1_3')):
    a, b = J(new), J(old); ra = {r['turn']: r for r in a['records']}
    same = all(all(ra[r['turn']][k] == r[k] for k in r) for r in b['records']) and all(a[k] == b[k] for k in ('turns', 't_end', 'absorbed', 'tilt_max', 'stopped', 'steps'))
    print(new, 'reproduces', old, 'of the first batch exactly:', same)
for f in ('b4_13', 'b4_12', 'b4_9', 'b4_3', 'b4_4', 'b4_10', 'b4_7', 'b4_11', 'b4_14', 'b4_8', 'b4_1', 'b4_2'):
    o = J(f); print(f"{f}: {'full spring' if o['full'] else 'slide-only'} start {o['param']} block {o['L']}^3 ({o['spheres']} spheres) step {o['dt']}: turns {o['turns']}, stopped {o['stopped']}, largest tip {o['tilt_max']:.4f}, absorbed {o['absorbed']:.5f}, energy error {o['etot_dev_rel']:.1e}")
    rec = {r['turn']: r for r in o['records']}
    if 100 in rec and 300 in rec: print(f"     E(turn 300)/E(turn 100) = {rec[300]['E_obj']/rec[100]['E_obj']:.5f}; E(turn 300) = {rec[300]['E_obj']:.5f}; absorbed at turns 100, 200, 300: {rec[100]['absorbed']:.5f}, {rec[200]['absorbed']:.5f}, {rec[300]['absorbed']:.5f}; rate over turn 300: {rec[300]['rate_last']:.5f}")
    print('     tip now by turn: ' + ' '.join(f"{r['turn']}:{r['tilt_now']:.1e}" for r in o['records'] if r['turn'] % 10 == 0))
print()
for f, lo, hi in (('b4_13', 10, 50), ('b4_12', 20, 110), ('b4_9', 30, 250), ('b4_3', 30, 250), ('b4_4', 30, 250), ('b4_10', 20, 100), ('b4_7', 50, 300), ('b4_11', 50, 300), ('b4_14', 50, 300), ('b4_8', 110, 300), ('b4_1', 150, 300), ('b4_2', 200, 300)):
    o = J(f); rec = [r for r in o['records'] if r['turn'] % 10 == 0 and lo <= r['turn'] <= hi]
    n = np.array([r['turn'] for r in rec]); y = np.log([r['tilt_now'] for r in rec]); t = np.array([r['t'] for r in rec])
    g, c = np.polyfit(n, y, 1); gt = np.polyfit(t, y, 1)[0]; W = 2*pi*(n[-1] - n[0])/(t[-1] - t[0]); last = rec[-1]
    more = (log(0.1) - (g*last['turn'] + c))/g
    print(f"{f}: {'full spring' if o['full'] else 'slide-only '} start {o['param']:4}  block {o['L']}^3  step {o['dt']}: turns {lo} to {hi}: mean rate {W:.4f}; tip grows by e every {1/g:6.1f} turns ({gt:.4f} per unit time; times rate {gt*W:.3f}; times rate squared {gt*W*W:.3f}); tip at turn {last['turn']} = {last['tilt_now']:.1e}; line reaches 0.1 rad at turn {last['turn'] + more:6.0f}")
