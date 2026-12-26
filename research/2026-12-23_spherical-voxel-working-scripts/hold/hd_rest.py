"""Arithmetic for the table: what else pushes on a voxel (Q992), how far a force can be split over the places of a row (Q993), rows no longer than each weight asks (Q994),
how far a voxel strays under a hold of many waves (Q995), the push from outside that an even foam asks for (Q983)."""
from hd_inertia import *
hbar, c, eV, G = 1.054571817e-34, 299792458., 1.602176634e-19, 6.6743e-11
print('A beat, hbar c / s:'); [print('  s = %.3g m: %.4g J = %.3g GeV, %.3g s' % (s, hbar * c / s, hbar * c / s / eV / 1e9, s / c)) for s in (3.5e-29, 1e-31, 1.616e-35)]
s = 3.5e-29; b = hbar * c / s
print('\nQ992, other pushes on one voxel at s = 3.5e-29 m, in beats')
for n, v in (('a charge\'s own field on one voxel (from section 9PA)', 11.8 / b), ('two charges on neighbors, e^2/(4 pi eps0 1.09 s)', 1 / 137.036 / 1.09), ('whole voxels that exclude each other, as they swap (9WC), up to', 2.9),
             ('the vacuum\'s level, 5.3e-10 J/m3', 5.3e-10 * s ** 3 / b), ('the bias of 174 GeV, one quantum of it', 174e9 * eV / b), ('the bowl of the bias, 2.5e45 J in a cubic meter', 2.5e45 * s ** 3 / b),
             ('gravity between two neighbors that weigh 100 beats each', G * (100 * b / c ** 2) ** 2 / (1.09 * s) / b), ('light at the field where pairs form, 1.3e18 V/m', .5 * 8.854e-12 * 1.323e18 ** 2 * s ** 3 / b),
             ('matter as dense as a nucleus, 2.3e17 kg/m3', 2.3e17 * c ** 2 * s ** 3 / b)): print('  %-72s %.2g' % (n, v))
print('\nQ983, the push from outside that would hold an even foam with a sum C, at s = 3.5e-29 m: p = C hbar c / (3 s^4)'); [print('  C = %5.1f: %.2g Pa' % (C, C * b / (3 * s ** 3))) for C in (32.5, 68.8, 90.2)]
print('\nQ993, strengths carried up to a voxel\'s own scale (standard running, one loop, known kinds only)')
def run(mu): L = np.log(mu / 91.19) / (2 * np.pi); a = (59.0 - 4.1 * L, 29.6 + 19 / 6 * L, 8.47 + 7 * L); return a[0] * 5 / 3, a[1], a[2]
thr = {'light (hypercharge)': .097, 'weak': 4 / 2.2 / (4 * np.pi), 'color': 6 / 5.7 / (4 * np.pi)}; print('  dead at: ' + ', '.join('%s %.3f' % x for x in thr.items()) + ' (light from section 9WD on a foam; for time cut like space, 1/(4 pi 1.0111) = %.4f; weak beta 2.2, color beta 5.7)' % (1 / (4 * np.pi * 1.0111331)))
for s1 in (3.5e-29, 1e-31, 1.616e-35):
    a = run(hbar * c / s1 / eV / 1e9); N = [thr[k] * x for k, x in zip(thr, a)]
    print('  s = %.3g m: 1/strength %.1f, %.1f, %.1f; splits at most %.1f, %.1f, %.1f; the hold is then at most %.1f times the known one' % (s1, *a, *N, (N[0] + 3 * N[1] + 8 * N[2]) / 12))
print('  with 1/137 for light in place of the running value: %.1f places' % (.097 * 137.036))
F = Foam(X0, np.zeros(16), L0); print('  what a hold is worth as the strength nears that point: one light-like kind, even foam, whole lines, one voxel moved, spring in beats')
for al in (ALPHA, .0213, .04, .06, .08, .09, .097):
    h = 2e-3; g = []
    for sg in (1, -1): X = X0.copy(); X[0, 0] += sg * h; g.append(Foam(X, np.zeros(16), L0).lightw(KS, al=al, tol=1e-9, it=300, grad=True)[1][0][0, 0])
    print('    %.4f  level %.3f a voxel, spring %.2f' % (al, F.lightw(KS, al=al, tol=1e-9, it=300) / 16, (g[0] - g[1]) / (2 * h)))
print('\nQ994, places a kind needs if each step isolates by so many dB, 174 GeV in one step; three colors for quarks, one place for a neutrino')
m = dict(e=.000511, mu=.10566, tau=1.777, u=.0022, d=.0047, s=.0934, c=1.27, b=4.18, t=172.7)
for dB in (9.5, 11, 14): q = {k: 1 + int(np.ceil(20 * np.log10(174 / v) / dB - 1e-9)) for k, v in m.items()}; print('  %4.1f dB: %s; in all %d' % (dB, q, sum(q[k] * (3 if k in 'udscbt' and k not in ('mu', 'tau') else 1) for k in q) + 3))
print('\nQ995, one voxel under S times the known pushes on place (12 light-like, 4 plain, 24 by area at a tie of .5): spring, inertia, stray over the way to its neighbor')
d = np.zeros((16, 3)); d[0, 0] = 1.; a = inertia(X0, np.zeros(16), d, np.zeros(16), kinds=(('A', .5), ('A', .812)))
h = 1e-3; k = []
for f in (lambda F: F.light(KS, grad=True)[1][0], lambda F: F.plain(KS, grad=True)[1][0], lambda F: F.sea(KS, 'A', .5, grad=True)[1][0], lambda F: F.sea(KS, 'A', .812, grad=True)[1][0]):
    P, Q = X0.copy(), X0.copy(); P[0, 0] += h; Q[0, 0] -= h; k.append((f(Foam(P, np.zeros(16), L0))[0, 0] - f(Foam(Q, np.zeros(16), L0))[0, 0]) / (2 * h))
print('  springs %.2f %.2f %.2f %.2f, inertias %.3f %.3f %.3f %.3f' % (*k, a[0], a[1], *a[2]))
for S in (1, 5, 15, 30, 42): kk, mm = S * (12 * k[0] + 4 * k[1] + 24 * k[2]), S * (12 * a[0] + 4 * a[1] + 24 * a[2][0]); print('  %2d times: spring %.0f, inertia %.0f, stray %.3f (all three ways, over 1.09)' % (S, kk, mm, np.sqrt(3 / (2 * np.sqrt(kk * mm))) / 1.09))
print('  light-like waves that carry a row alone, 28 x 24 seas on it: spring needed 672 x %.1f; with n light-like kinds the inertia is at least n x %.2f; n = 12 x 30: stray %.3f' % (-k[3], a[0], np.sqrt(3 / (2 * np.sqrt((360 * k[0] + 672 * k[3]) * (360 * a[0] + 672 * a[2][1])))) / 1.09))
