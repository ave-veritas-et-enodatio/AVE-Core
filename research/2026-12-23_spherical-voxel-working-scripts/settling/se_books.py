"""Q2630 to Q2636, Q2642 to Q2644 and Q2653, as far as they are closed formulas: what a voxel holds, its pull, the price of one more, who pays for a new one, and what is left over."""
from scipy.optimize import brentq, minimize_scalar

from se_lib import *

say = Say("se_books.txt")
v3 = S ** 3
lev = LEVEL * v3
say("a voxel of %.0e m: beat %.4e J, one beat takes %.4e s; light's noise N = %.4f beats = %.4e J; noise for each room %.4e J/m^3" % (S, BEAT, TICK, NW, N, N / v3))
say("a voxel's share of the measured level %.3e J, 1 part in %.2e of N, %.2f digits" % (lev, N / lev, np.log10(N / lev)))
say("edge %.4e m, voxel over edge %.3e, %.2f powers of ten" % (EDGE, S / EDGE, np.log10(EDGE / S)))
own = 3 * C ** 2 * H0 ** 2 / (8 * np.pi * G)
say("growth's own account today 3 c^2 H^2/(8 pi G) = %.3e J/m^3; the level is %.3f of it" % (own, LEVEL / own))

L = laws()
# ------------------------------------------------------------------------------------------------ Q2630
say("\nQ2630 e + p v = mu. mu is worked by itself, as the slope of N e(V/N) by N at a given room V")
worst = 0
for law in L:
    for v in (0.3, 0.7, 1.0, 1.4, 5.0):
        for b in (0.0, None):
            e = lambda x: law.e(x, b)
            p = -d(e, v, 1e-3 * v)
            n = 1e3
            mu = d(lambda q: q * e(n * v / q), n, 1e-3 * n)
            worst = max(worst, abs(e(v) + p * v - mu) / (1 + abs(e(v))))
say("  %d laws at five sizes, with and without a price: largest misfit %.1e of what a voxel holds" % (len(L), worst))

# ------------------------------------------------------------------------------------------------ Q2631 to Q2633
say("\nQ2631 at a held size the pull on one more voxel's room is e/v times v, one voxel's worth: noise alone %.3e J; with a film of 1 N and a trapped wave %.3e J (3 N); share of the level %.3e J" % (N, 3 * N, lev))
for tag, f in (("light's noise alone", 1.0), ("film of 1 N, trapped wave and noise", 3.0)):
    rho = f * N / v3
    H = np.sqrt(8 * np.pi * G * rho / (3 * C ** 2))
    say("Q2632 read whole, %-36s: %.3e J/m^3, space grows at %.3e a second and doubles its width every %.3e s" % (tag, rho, H, np.log(2) / H))
say("Q2632 not read: the stretch pays %.3e J of %.3e J, 1 part in %.2e; in one cubic meter of new room %.3e J have to come from elsewhere, and growth's own account holds %.1e J there" % (lev, N, N / lev, N / v3, own))
say("Q2633 light's noise when the same voxels are stretched: p = %+.6f of its level, a push of %.3e N/m^2" % (-d(lambda v: v ** (-1 / 3), 1.0), N / v3 / 3))

# ------------------------------------------------------------------------------------------------ Q2634
say("\nQ2634 a given number of voxels, nothing outside: where is p = 0, does it hold, does a price move it; K = room squared times the second slope, in N")
for law in L:
    vs = np.geomspace(1e-4, 1e4, 200001)
    e = law.e(vs, 0.0)
    s = np.diff(e)
    turn = np.nonzero(np.sign(s[1:]) != np.sign(s[:-1]))[0]
    rest = []
    for b in (-10.0, 0.0, 10.0):
        f = lambda x: law.e(x, b)
        rest.append(brentq(lambda x: d(f, x, 1e-4 * x), 0.8, 1.3, xtol=1e-14))
    law.K = dd(lambda x: law.e(x, 0.0), 1.0)
    law.hold = float(law.e(1.0, 0.0))
    say("  %-46s rests %d, at v = %.9f; moved by a price of -10 and +10 N by %.0e; K = %8.3f N; holds %7.3f N in all%s" % (law.name, len(turn), rest[1], max(abs(rest[0] - rest[1]), abs(rest[2] - rest[1])), law.K, law.hold, "" if law.open else " (the vapor's own heat left out)"))

# ------------------------------------------------------------------------------------------------ Q2635
say("\nQ2635 voxels free, no price paid: the least level e/v, in N for each resting room")
for law in L:
    if not law.open:
        continue
    bare = getattr(law, "bare", lambda v: law.e(v, 0.0))                      # a springy wall is taken without the part that sticks: its cheapest length costs nothing
    g = lambda lv: bare(np.exp(lv)) / np.exp(lv)
    x = np.linspace(-6, 16, 200001)
    y = g(x)
    i = int(np.argmin(y))
    if i in (0, len(x) - 1):
        say("  %-46s no rest: %.4f N at v = 1, %.1e at v = %.0e, and falling: fewer and wider voxels without end" % (law.name, g(0.0), y[-1], np.exp(x[-1])))
    else:
        r = minimize_scalar(g, bounds=(x[i - 1], x[i + 1]), method="bounded", options=dict(xatol=1e-12))
        law.level = r.fun
        say("  %-46s rests at v = %.4f, level %.4f N for each resting room, %.3e J/m^3, %.2f digits over the measured one" % (law.name, np.exp(r.x), r.fun, r.fun * N / v3, np.log10(r.fun * N / lev)))
say("  the price that brings the level to the measured one has to be right to 1 part in %.1e to %.1e: %.1f to %.1f digits" % (N / lev, 21 * N / lev, np.log10(N / lev), np.log10(21 * N / lev)))

# ------------------------------------------------------------------------------------------------ Q2636
say("\nQ2636 a given number in gravity's own books, reading e(v) less its value at rest, and the pull. In a flat space 3 c^2 H^2/(8 pi G) = (e - e_rest)/v and dv/dt = 3 H v.")
say("  near rest: d(ln v)/dt = +- g |ln v| while space grows, g = sqrt(12 pi G K/(c^2 v)): a squeezed foam comes to rest, a stretched one runs off")
for law in L:
    law.g = np.sqrt(12 * np.pi * G * law.K * N / v3 / C ** 2)
    st = np.sqrt(2 * lev / (law.K * N))
    say("  %-46s factor e in %.2e s; from today's rate of growth to a tenth more room in %.1e s; level changed by all of the measured one at a stretch of %.1e by energy, %.1e by pull" % (law.name, 1 / law.g, np.log(0.1 * law.g / (3 * H0) * 2) / law.g, st, lev / (law.K * N)))
say("  space grows by %.3e of its room in a second" % (3 * H0))

# ------------------------------------------------------------------------------------------------ Q2643, Q2644
say("\nQ2643 a new voxel waits for a pull, one beat of waiting: stretch 3 H tau, pull K 3 H tau/v")
for law in L:
    say("  %-46s pull %.2e J/m^3, %.2e times the measured level; heat %.1e W/m^3, which would use up growth's own account in %.0e s" % (
        law.name, law.K * N / v3 * 3 * H0 * TICK, law.K * N / v3 * 3 * H0 * TICK / LEVEL, law.K * N / v3 * (3 * H0) ** 2 * TICK, own / (law.K * N / v3 * (3 * H0) ** 2 * TICK)))
say("Q2644 second power of size over radius: hbar H^2/(c s^2) = %.2e J/m^3, %.2e of the measured level; times N in beats %.2e of it" % (HBAR * H0 ** 2 / (C * S ** 2), HBAR * H0 ** 2 / (C * S ** 2) / LEVEL, NW * HBAR * H0 ** 2 / (C * S ** 2) / LEVEL))
say("  the size at which N beats of the second power make the measured level: %.2e m, %.1f Planck lengths" % (S * np.sqrt(NW * HBAR * H0 ** 2 / (C * S ** 2) / LEVEL), S * np.sqrt(NW * HBAR * H0 ** 2 / (C * S ** 2) / LEVEL) / 1.616255e-35))
say("  power of size over radius that would give the measured level from N: %.4f" % (np.log(N / lev) / np.log(EDGE / S)))
say("  the push of the light that fills space, u/3 = %.3e J/m^3, %.2e of the measured level" % (CMB / 3, CMB / 3 / LEVEL))
say("  noise of a horizon, hbar c/R^4 = %.1e J/m^3, %.1e of it" % (HC / EDGE ** 4, HC / EDGE ** 4 / LEVEL))
say.keep()
