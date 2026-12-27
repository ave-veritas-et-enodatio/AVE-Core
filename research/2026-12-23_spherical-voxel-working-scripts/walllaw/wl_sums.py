"""Q2523 to Q2525, Q2527, Q2534 to Q2536: closed formulas and sums."""
from wl_lib import *

out = []; N = N0 * BEAT; v = S ** 3; lev = LEVEL * v; u_of = lambda au: 1.32712440018e20 / (au * 1.495978707e11 * 299792458. ** 2)
say(out, 'light\'s noise N %.0f J a voxel; a voxel\'s share of the measured level %.3e J, %.2e of it, %.1f digits; noise per room %.2e J/m^3' % (N, lev, lev / N, -np.log10(lev / N), N / v))

# ---- Q2523: a fixed number of voxels, stretched
yr = 3.15576e7; H0 = 67.4e3 / 3.0856776e22 * yr
for Sg in (1., 3., 15., 27.):
    say(out, 'Q2523 stiffness S = %g: a stretch of %.1e changes the level by as much as all of it; 1e-48 by %.0f times' % (Sg, np.sqrt(2 * lev / (Sg * N)), .5 * Sg * N * 1e-96 / lev))
say(out, '      space stretches by %.2e a year, so in one year such a voxel would take up %.1e J (S = 15), %.0e times its share of the level' % (H0, .5 * 15 * N * H0 ** 2, .5 * 15 * N * H0 ** 2 / lev))
say(out, '      without any rest, light\'s noise alone changes by 4 times the stretch: in a year by %.0e times the level' % (4 * H0 * N / lev))
say(out, '      at one size new voxels have to come at 3 H0 = %.2e a year, one for each voxel in %.2f billion years' % (3 * H0, 1e-9 / (3 * H0)))

# ---- Q2524: one part beside the noise
lv = lambda q: -(1 + 3 * q) / (3 * (1 - q))
say(out, 'Q2524 level in units of N with one more part of power q of the room: skin (2/3) %.3f, seam (1/3) %.3f, price a voxel (0) %.3f; q = 2: %.3f, q = 5: %.3f, q = 50: %.3f' % tuple(lv(q) for q in (2 / 3, 1 / 3, 0, 2, 5, 50)))
qs = np.r_[np.linspace(-3, .999, 40000), np.linspace(1.001, 200, 40000)]; hold = qs > -1 / 3
near = qs[hold & (lv(qs) > -.1) & (lv(qs) < 1)]
say(out, '      powers with a rest that holds and a level between -N/10 and N: from %.4f to %.4f, that is within %.3f of -1/3' % (near.min(), near.max(), abs(near + 1 / 3).max()))
# numbers: cost per room of skin and noise by width
x = np.exp(np.linspace(-3, 6, 9001))
for a in (.5, 2., -2.):
    f = (a * x ** 2 + 1 / x) / x ** 3; i = np.nonzero((f[1:-1] < f[:-2]) & (f[1:-1] < f[2:]))[0]
    say(out, '      skin of %+.1f N: %s' % (a, 'rest at width %.3f, level %.3f of the noise there' % (x[i[0] + 1], f[i[0] + 1] * x[i[0] + 1] ** 4) if len(i) else 'no rest, cost per room falls all the way as voxels grow'))

# ---- Q2525: soap-film laws with a rest at level nought
r = np.random.default_rng(2520); B, a = r.uniform(-20, 20, (2, 1000000)); l = 1 - 3 * B - 2 * a; b = 2 - 2 * B - a
none = (a >= 0) & (l >= 0) & (b < 4 / 3 - 1e-12); left = (b <= 0) & (l >= 0) & (a > -4 + 1e-12)
say(out, 'Q2525 of 1e6 laws with a rest at level nought (room and skin between -20 N and 20 N): %d escape "paid at least 4N/3" with no push, %d escape "walls push by 4N" with no pay and no push of seams' % (none.sum(), left.sum()))
say(out, '      least pay without any push %.4f N (at room %.3f N, skin %.3f N)' % (b[(a >= 0) & (l >= 0)].min(), *[z[(a >= 0) & (l >= 0)][b[(a >= 0) & (l >= 0)].argmin()] for z in (B, a)]))
e = lambda x, B, a, l, b: B * x ** 3 + a * x * x + l * x - b + 1 / x
say(out, '      check of the two conditions on 5 of them: cost at rest', *['%.0e' % e(1, B[i], a[i], l[i], b[i]) for i in range(5)], '; slope', *['%.0e' % ((e(1 + 1e-6, B[i], a[i], l[i], b[i]) - e(1 - 1e-6, B[i], a[i], l[i], b[i])) / 2e-6) for i in range(5)])

# ---- Q2527: a grip's spring against an even squeeze, Kelvin's foam
F = KEL['F']; worst = 0
for m, n in ((4.5, 3.5), (6, 4), (8, 6), (12, 6), (14, 9)):
    g = Grip(m, n); E = lambda x: (F.A * g.sig(F.l * x)).sum() / 2 * x * x + N0 / x; h = 1e-3
    d2 = (-E(1 + 2 * h) + 16 * E(1 + h) - 30 * E(1) + 16 * E(1 - h) - E(1 - 2 * h)) / (12 * h * h) / N0; worst = max(worst, abs(d2 / g.S - 1))
    say(out, 'Q2527 grip (%g, %g): S = %.2f, by numbers %.6f; cost at rest %.0e, slope %.0e; p %.3f, q %.3f beats' % (m, n, g.S, d2, E(1), (E(1 + h) - E(1 - h)) / (2 * h) / N0, g.p, g.q))
say(out, '      worst miss %.1e' % worst)
for m, n in ((8, 2.5), (6, 2.9), (3.5, 2)):
    g = Grip(m, n); xx = np.array([.7, 1, 1.5, 3, 10]); E = [(F.A * g.sig(F.l * x)).sum() / 2 * x * x + N0 / x for x in xx]
    say(out, '      n under 3, grip (%g, %g): S = %.2f, cost a voxel at widths %s: %s beats' % (m, n, g.S, xx, np.round(E, 2)))

# ---- Q2534: the grip slowed less than light
rho = {'Saturn': (9.5826, 1.1e-20), 'Mars': (1.5237, 1.4e-20), 'Earth': (1., 1.4e-19)}
for k, (au, d) in rho.items():
    u = u_of(au); lim = d * 1e3 * 299792458. ** 2
    say(out, 'Q2534 %s: sag %.2e, allowed unseen weight %.2f J/m^3; the grip may miss light\'s share by %.1e at most' % (k, u, lim, lim / (u * N / v)))

# ---- Q2535, Q2536
say(out, 'Q2535 cost plus pull is nought at rest with a free number; if the level itself were what is left, a mass would pack voxels closer by sag times %.1e over S' % (lev / N))
say(out, 'Q2536 a new voxel: in %.2e J; stored %.0f J of noise, %.0f J in the grip; out 0' % (lev, N, -N))
# ---- added after, on Grant's two answers of 05:48Z (gravity reads only changes from the resting level; new voxels can form): what a flow in at the horizon could pay
H = 67.4e3 / 3.0856776e22; c = 299792458.; top = c ** 5 / 6.6743e-11; room = 4 * np.pi * c ** 3 / H ** 2; NL = KEL['F'].lightw(hd.grid(10, KEL['F'].L), tol=1e-10) / 2 * BEAT
say(out, 'added after: new room, out to where space runs off at light\'s pace, %.2e m^3/s; at the measured level %.2e W, %.2f times c^5/G (%.2e W); with light\'s noise of %.0f J in each new voxel and nothing given back %.1e W, %.1e times c^5/G' % (room, room * LEVEL, room * LEVEL / top, top, NL, room * NL / v, room * NL / v / top))
F = KEL['F']; r = np.random.default_rng(301); X = r.uniform(0, 1, (3, 4)); w = []
for e in (0., 1., -3.):                                                          # so much for each room, whatever the law: the level moves, the difference between two foams in the same room does not
    E = lambda V: N0 * (-1 + (V - 1) / 3 + 5 * (V - 1) ** 2 + e * V).sum(); w.append((E(np.ones(4)) / 4, E(4 * X[0] / X[0].sum()) - E(np.ones(4))))
say(out, '      favorite size 10 N with e N more for each room, e = 0, 1, -3: law at rest %s beats a voxel; four uneven voxels in the same room cost %s beats more' % (' '.join('%+.2f' % a for a, _ in w), ' '.join('%.6f' % b for _, b in w)))
keep(out, 'wl_sums.txt')
