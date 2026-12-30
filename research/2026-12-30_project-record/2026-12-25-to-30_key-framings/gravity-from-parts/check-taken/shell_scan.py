"""Random starts for shell_with_weight.py: does any shell get to a point on slices that still reach far away?
Run from this folder: python3 shell_scan.py
"""
import random, collections, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell_with_weight import follow
random.seed(20261228)
for c in (-1.0, -0.3, 0.0, 0.012, 0.3, 2.0, 10.0):
    n = collections.Counter(); worst = None; pts = []
    for _ in range(260):
        t0 = 10**random.uniform(-0.5, 3); R0 = 10**random.uniform(-0.3, 1.5); x0 = random.uniform(-2.5, 0.5)
        s = follow(1.0, c, t0, R0, x0)
        key = s.split(':')[0].split('(')[0].strip()
        n[key] += 1
        if key == 'loses the far away':
            km = float(s.split('K M = ')[1].split(',')[0]); f = float(s.split('furthest in ')[1].split(' ')[0])
            if worst is None or km > worst[0]: worst = (km, f)
        if key.startswith('GETS'):
            pts.append((round(t0,3), round(R0,3), round(x0,3), s))
    print('c_theta = %5g: %s; largest K M among those that lose the far away: %s' % (c, dict(n), worst))
    for p in pts[:6]: print('      ', p)
