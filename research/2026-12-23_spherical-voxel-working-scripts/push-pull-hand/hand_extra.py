"""Added after the tests of the push-pull step were worked (labelled so in the note): closed forms against the
turning inertia, how a weak grip changes the screw number, and the rest frequency a grip gives the loose motions.
Static linear algebra only.  Usage: hand_extra.py <path to d1.py> <path to hand_tests.py> <output json>"""
import sys, json
import numpy as np
from math import sqrt
d1path, tests, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.argv = [tests, d1path, OUT]
exec(open(tests).read().split("res = {}")[0])
ex = {}; srs = NETS['srs']
# X1 closed forms against the turning inertia (loose, r = 1, all 23 directions)
worst = 0.0; rows = []
for beta in (0.003, 0.01, 0.03, 0.1, 0.3, 1.0, 3.0, 10.0):
    par = (1.0, 1.0, 0.0, 0.0, beta); ss = []; vv = []; pp = []
    for lab, kh in DIRS:
        v2, y, nd, nt = long_pp(srs, kh, par); a = screw(srs, y, kh, beta); ss.append(a['s']); vv.append(v2)
        y0 = np.zeros((srs['N'], 6)); y0[:, :3] = kh; y0 = y0.reshape(-1) / np.linalg.norm(y0); pp.append(abs(np.vdot(y0, y)) ** 2)
    fs = -sqrt(2) / (1 + 36 * beta); fv = (1 / 6) * (1 + 1 / (2 + 72 * beta)); fp = (2 + 72 * beta) / (3 + 72 * beta)
    worst = max(worst, max(abs(s - fs) for s in ss), max(abs(v - fv) for v in vv), max(abs(p - fp) for p in pp))
    rows.append(dict(inertia=beta, s=float(np.mean(ss)), v2=float(np.mean(vv)), plain_push_share=float(np.mean(pp)), pitch_in_diameters=float(2 * np.pi / abs(np.mean(ss)))))
ex['X1'] = dict(rows=rows, worst=worst)
print("X1 worst", worst, rows, flush=True)
# X2 rest frequency a grip gives the loose motions (k = 0), r = 1, inertia 0.1
x2 = []
for kap in (1e-6, 1e-4, 1e-2, 0.025, 0.1, 1.0):
    par = (1.0, 1.0, kap, kap, 0.1); D = d1.Dk(srs['R'], srs['N'], np.zeros(3), par, d1.ALL(srs['N'])); w = np.sort(np.linalg.eigvalsh(D))
    low = [float(x) for x in w[3:7]]; x2.append(dict(grip=kap, w2_of_the_four=low, over_grip=[x / kap for x in low], next_above=float(w[7])))
ex['X2'] = x2
print("X2", [(x['grip'], [round(v, 4) for v in x['over_grip']], round(x['next_above'], 4)) for x in x2], flush=True)
# X3 the screw number against wave number for weak grips (r = 1, inertia 0.1), three directions
x3 = []
for kap in (1e-6, 1e-4, 1e-3, 1e-2, 0.025):
    par = (1.0, 1.0, kap, kap, 0.1); w0 = sqrt(min(x for x in [dd for dd in x2 if dd['grip'] == kap][0]['w2_of_the_four'])) if any(dd['grip'] == kap for dd in x2) else None
    for lab, kh in D3.items():
        out = []
        for q in (0.4, 0.2, 0.1, 0.05, 0.025, 0.0125):
            w2, y, w = finite_pp(srs, kh, q, par); a = screw(srs, y, kh, 0.1); out.append(dict(q=q, s=a['s'], omega=float(sqrt(w2)), along=a['along']))
        x3.append(dict(grip=kap, dir=lab, by_q=out))
ex['X3'] = x3
for x in x3: print("X3", x['grip'], x['dir'], [(z['q'], round(z['s'], 5), round(z['omega'], 4)) for z in x['by_q']], flush=True)
json.dump(ex, open(OUT, 'w'), indent=1, default=float); print("written", OUT)
