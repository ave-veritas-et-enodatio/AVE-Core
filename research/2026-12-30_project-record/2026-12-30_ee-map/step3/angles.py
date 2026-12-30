"""Step 3, candidates 3 and 4 and what else they say. Readings as in frozen-list.md. No try, no energy moved."""
import numpy as np, math
from math import sqrt, asin, acos, degrees, radians, sin, cos, hypot, pi
z = 1.645
print('=== Candidate 3: two coils, one with no spring of its own')
def tan_sin(md, dmd, ms, dms):
    t = sqrt(md/ms); dt = t/2*hypot(dmd/md, dms/ms); s = t/sqrt(1+t*t); return t, dt, s, dt/(1+t*t)**1.5
V, dV = 0.22431, 0.00085
for lab, a in (('this year, 90 % ranges as such (VERDICT)', (4.70, .07/z, 92.9, .7/z)), ('this year, the ranges taken as one uncertainty', (4.70, .07, 92.9, .7)), ('last year\'s strange, as on the plan page', (4.70, .07, 93.5, .8))):
    t, dt, s, ds = tan_sin(*a); print('  %-48s tangent %.4f, sine %.4f +- %.4f; read %.4f +- %.4f: %.1f %% and %.1f uncertainties low' % (lab, t, s, ds, V, dV, 100*(1-s/V), (V-s)/hypot(ds, dV)))
r, dr = 27.33*(1+0.462)/2, hypot(0.16/z*(1.462)/2, 27.33/2*0.020/z); t = sqrt(1/r); dt = t/2*dr/r; s = t/sqrt(1+t*t); ds = dt/(1+t*t)**1.5
print('  the other road, over the two ratios: strange/down %.2f +- %.2f, sine %.4f +- %.4f: %.1f uncertainties low' % (r, dr, s, ds, (V-s)/hypot(ds, dV)))
for nm, x, dx in (('kaon to muon', 0.2250, 0.0004), ('kaon to pion', 0.2233, 0.0005)): t, dt, s, ds = tan_sin(4.70, .07/z, 92.9, .7/z); print('  against the reading from %s alone, %.4f(%d): %.1f uncertainties' % (nm, x, dx*1e4, (x-s)/hypot(ds, dx)))
q = dict(u=1.38, d=2.82, s=57., c=638., b=2860., t=172100.)   # at the Z's rate, arXiv 1112.3112
print('  the same rule for the next pair: root(strange/bottom) %.3f, sine %.3f; read 0.0407 +- 0.0013. Missed by a factor %.1f' % (sqrt(q['s']/q['b']), sin(math.atan(sqrt(q['s']/q['b']))), sqrt(q['s']/q['b'])/0.0407))
a, b = sqrt(4.70/92.9), sqrt(q['u']/q['c']); a_, b_ = a/sqrt(1+a*a), b/sqrt(1+b*b); ca, cb = sqrt(1-a_*a_), sqrt(1-b_*b_)
co = ((V**2)-(a_*cb)**2-(b_*ca)**2)/(-2*a_*b_*ca*cb); print('  repair: the same missing spring among up and charm (root %.4f) with a turn of %.0f degrees between the two pairs. Costs one setting, saves one' % (b, degrees(acos(co))))
vubcb, dv = 0.00389/0.0407, 0.00389/0.0407*hypot(0.16/3.89, 1.3/40.7)
print('  what the repair says besides: |Vub/Vcb| = %.4f, read %.4f +- %.4f (%.0f uncertainties); |Vtd/Vts| = %.4f, read 0.207 +- 0.003 (%.1f uncertainties)' % (b, vubcb, dv, (vubcb-b)/hypot(dv, b*0.12), a, (a-0.207)/hypot(0.003, 0.0011)))
print('  light\'s and color\'s load: down and strange are loaded alike, so the ratio stays. Nothing to add')

print('\n=== Candidate 4: one neutrino mode is Clarke\'s alpha mode, shares 2/3, 1/6, 1/6')
s13, ds13, th12, d12 = 0.02248, 0.00057, 0.3036, 0.0064
x = 1-2/(3*(1-s13)); dx = 2/3*ds13/(1-s13)**2
print('  first angle: %.4f +- %.4f; JUNO %.4f +- %.4f: %.2f uncertainties (VERDICT). With all roads together, 0.3088 +- 0.0067 (NuFIT 6.1, first JUNO data): %.1f' % (x, dx, th12, d12, (x-th12)/hypot(dx, d12), (x-0.3088)/0.0067))
def turn(s23, s13=s13):
    c2 = -(1-5*s13)*(1-2*s23)/(4*sqrt(s13*s23)*sqrt(2*(1-3*s13)*(1-s23))); return degrees(acos(max(-1, min(1, c2)))), c2
def U(s12, s23, s13, d):
    a, b, c = (asin(sqrt(v)) for v in (s12, s23, s13)); c1, s1, c2, s2, c3, s3 = cos(a), sin(a), cos(b), sin(b), cos(c), sin(c); e = np.exp(-1j*d)
    return np.array([[c1*c3, s1*c3, s3*e], [-s1*c2-c1*s2*s3/e, c1*c2-s1*s2*s3/e, s2*c3], [s1*s2-c1*c2*s3/e, -c1*s2-s1*c2*s3/e, c2*c3]])
for lab, s23 in (('first low point 0.470', 0.470), ('0.456', 0.456), ('0.487', 0.487), ('second low point 0.561', 0.561)):
    d, c = turn(s23); u = abs(U(x, s23, s13, radians(360-d)))**2; print('  second statement, second angle at %-24s one-way turn %.1f or %.1f degrees (check: first mode %.4f %.4f %.4f)' % (lab, d, 360-d, *u[:, 0]))
d = 360-turn(0.470)[0]; lo, hi = 360-turn(0.456)[0], 360-turn(0.487)[0]; e = max(abs(lo-d), abs(hi-d))
print('  read 212 +26 -36: %.1f uncertainties from %.1f (its own +- %.1f)' % ((d-212)/hypot(26, e), d, e))
u = abs(U(th12, 0.470, s13, radians(212)))**2; print('  today\'s fit gives the first mode shares %.3f %.3f %.3f' % tuple(u[:, 0]))
print('\n  who pins the alpha mode? S = (2/3)J - 1 is what a plain junction of three alike lines does to a wave, X swaps the muon and tau lines')
J = np.ones((3, 3)); S = 2/3*J-np.eye(3); X = np.array([[1., 0, 0], [0, 0, 1], [0, 1, 0]]); al = np.array([2., -1, -1])/sqrt(6)
print('  S X = 1 - 2 |alpha><alpha| : largest difference %.1e. So alike after the junction AND the swap pins it, either one alone doesn\'t' % abs(S@X-(np.eye(3)-2*np.outer(al, al))).max() if abs(S@X-(np.eye(3)-2*np.outer(al, al))).max() < 1e-9 else '  S X = %s\n  1-2aa = %s' % (S@X, np.eye(3)-2*np.outer(al, al)))
