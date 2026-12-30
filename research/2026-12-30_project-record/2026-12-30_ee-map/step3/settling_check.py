"""Step 3, my own rework of the new numbers in the audit's settling note (independent-audit/step3-fewer-settings-2026-12-30/readers/settle/SETTLED.md).
Made AFTER the freeze, all numbers known. Published rules against published readings: no try, no energy moved. Runs in a few seconds."""
import numpy as np
from math import *
rng = np.random.default_rng(20261233)
P = lambda z: erf(z/sqrt(2))                                   # chance to land within z uncertainties
print('=== 1. a TRUE ring with a sharper tau, once readings scatter. Frozen window = the larger of the miss and the uncertainty; line = under 1 in 100, and within 2 uncertainties')
for nm, need in (('all three weights thrown', 8.0), ('the tau alone thrown', 9.6)):       # from out_power_of_the_dice.txt, without the fraction 1, all signs
    for f in (8, 10, 12, 15, 20, 30):
        z = min(f/need, 2.) if f >= need else 0.; print('   %-26s tau read %2d times better: a true ring clears the line %3.0f %% of the time' % (nm, f, 100*P(z)))
print('   with the fraction 1 left in, as frozen: 10,000 times better still gives 7 %, so it never clears')
print('=== 2. rules off the list that fit as well')
r, dr = 4.70/92.9, None; s = sqrt(r); ds = s*.5*hypot(.07/1.645/4.70, .7/1.645/92.9)
print('   sine (not tangent) = root of down over strange: %.4f +- %.4f against 0.2243 +- 0.0009: %.1f uncertainties' % (s, ds, abs(s-.2243)/hypot(ds, .0009)))
print('   Alikhanov, neutrino spacings: 1.4141 +- 0.0034 against the root of 2: %.2f uncertainties' % (abs(1.4141-sqrt(2))/.0034))
print('=== 3. the quark rule (tangent) when weights AND angle are read elsewhere')
W = {'tables': (19.77, .20), 'tables, two ratios': (19.98, .18), 'grids, four kinds': (19.94, .33), 'grids, three kinds': (20.36, .28), 'eta decays': (19.74, .34)}
A = {'all doors, tables': (.2243, .0009), 'kaons to a muon': (.2253, .0005), 'kaons to a pion': (.2233, .0005)}
out = []
for w, (x, dx) in W.items():
    g = sin(atan(1/sqrt(x))); dg = abs(sin(atan(1/sqrt(x+dx)))-sin(atan(1/sqrt(x-dx))))/2
    row = []
    for a, (v, dv) in A.items(): z = (v-g)/hypot(dg, dv); out.append((z, w, a)); row.append('%s %.1f' % (a, z))
    print('   %-20s sine %.4f +- %.4f: ' % (w, g, dg) + ', '.join(row))
print('   smallest %.1f (%s, %s), largest %.1f (%s, %s)' % (min(out)+max(out)))
print('=== 4. the neutrino rule, both statements together')
x, th, d12 = 1-2/(3*(1-.02248)), .3036, .0064; a1 = (x-th)/d12; sg = hypot(26, 4.3); T = np.array([75., 98., 263., 285.]); a2 = min(abs(T-212))/sg
print('   first angle %.2f off, nearest turn %.2f off. One turn named beforehand: 1 time in %.0f' % (a1, a2, 1/exp(-(a1*a1+a2*a2)/2)))
n = 4_000_000
for how in ('true turn any of the four', 'true turn 263 or 98 (the middle pair)'):
    t = rng.choice(T if 'any' in how else T[[1, 2]], n); y = t+rng.normal(0, sg, n); near = np.min(np.abs((y[:, None]-T[None]+180) % 360-180), 1)/sg; z1 = rng.normal(0, 1, n)
    p = np.mean(z1**2+near**2 > a1*a1+a2*a2); print('   %-40s 1 time in %.0f' % (how, 1/p))
print('=== 5. the on/off inverter: a root that is on for half of the cycle')
t = np.linspace(0, 360, 360000, endpoint=False); on = np.array([((t-k*120) % 360) < 180 for k in range(3)]).astype(float)
print('   over a whole cycle each phase has mean square %.3f and mean %.3f: ratio (1/3) x mean square / mean^2 = %.4f' % ((on[0]**2).mean(), on[0].mean(), (on[0]**2).mean()/on[0].mean()**2/3))
inst = (on**2).sum(0)/on.sum(0)**2; print('   read at one instant: ratio is one of', sorted({float(v) for v in np.round(inst, 4)}))
for D in (.4, .5, .6): print('   duty %.1f: %.4f' % (D, 1/D/3))
