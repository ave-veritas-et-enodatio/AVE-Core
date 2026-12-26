"""What an independent check found (2026-12-26, 02:20Z), worked again by me. Units m = GM/c^2 = 1, c = 1 where not said.

 1. A hole with nobody inside: no matter, no momentum anywhere. Does the drain come to the same strength?
 2. The momentum of a shell where its skin stops: one number, or does it follow the choke?
 3. Three clocks that I had called beat.
 4. How much a voxel may give: falling platinum and titanium against clocks.
 5. What the vacuum may weigh, and why only a ratio is left.
 6. The whirl behind the edge, where the first test had no place.
 7. Creep, floor, seconds in rock, sliding as seen from far away, where voxels end behind a star's skin.
 8. What the fastest particles say to voxels that last and stand still (by letters, to size).
Usage: python hd_check.py   (about a minute; needs sympy)
"""
import random

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

from hd_common import CLOCKS, EARTH, FOLD, FULL, HUBBLE, PRICE, SPACING, SUN, SUNS, UNREST, WEIGHS, YEAR, alpha, c, G, hbar, length, math, save
from hd_shell import SHELLS, end, kap

out = {}
beat = hbar * c / SPACING

# ------------------------------------------------ 1. a hole with nobody inside, clocks at both far ends running forward alike
# along a now dt/dr = C/((1 - 2/r) sqrt(r^4 - 2 r^3 + C^2)); at the narrowest place t = 0 by the mirror. The pole at the edge is taken as a principal value


def narrow(C):
    return brentq(lambda r: r**4 - 2 * r**3 + C * C, 1.5, 2.0, xtol=1e-15) if C < FULL else 1.5


def far_time(C):
    r0 = narrow(C)
    q = np.polydiv([1, -2, 0, 0, C * C], [1, -r0])[0]                 # r^4 - 2 r^3 + C^2 = (r - r0) q(r)
    y0 = math.sqrt(2 - r0)
    g = lambda y: 2 * C * (r0 + y * y) / math.sqrt(np.polyval(q, r0 + y * y)) / (y + y0)      # r = r0 + y^2
    near = quad(g, 0, 2 * y0, weight="cauchy", wvar=y0, epsabs=1e-12, limit=800)[0]
    far = quad(lambda y: g(y) / (y - y0), 2 * y0, np.inf, limit=800)[0]
    return near + far


def rate(C):
    """dC/dT from the pace instead: solve the pace's own equation outward from the narrowest place, where it is even, and read its pull far out.
    Outside N = a W (1 - b int_r^inf dr/(r^2 W^3)) with b = dC/dT up to its sign, so far out the pull r^2 N'/N is 1 + b."""
    r0 = narrow(C)
    f = lambda l, y: [y[1], 1 / y[0] ** 2 - 2 * C * C / y[0] ** 5, y[3], 6 * C * C / y[0] ** 6 * y[2] - 2 * y[1] / y[0] * y[3]]
    s = solve_ivp(f, (0, 4000), [r0, 0, 1, 0], rtol=1e-11, atol=1e-13, method="DOP853")
    r, w, N, dN = s.y[:, -1]
    I = quad(lambda z: 1 / (1 - 2 * z + C * C * z**4) ** 1.5, 0, 1 / r)[0]
    # N = a W + d W I, r^2 dN/dl = a (r^2 dW/dl) + d (I r^2 dW/dl - W ... ) solved for a and d
    dW = (1 / r**2 - 2 * C * C / r**5)                                # dW/dl = W dW/dr = half of dW^2/dr
    A = np.array([[w, w * I], [dW, dW * I - 1 / r**2 / w]])          # dI/dl = -W/(r^2 W^3)
    a, d = np.linalg.solve(A, [N, dN])
    return abs(d / a)


rows = []
print("a hole with nobody inside, no matter and no momentum anywhere, clocks at both far ends running forward alike:")
for C in (0.3, 0.7, 1.0, 1.199, 1.29, 1.298, 1.299037):
    T = abs(far_time(C))
    h = 1e-4 * min(C, FULL - C)
    slope = 2 * h / (abs(far_time(C + h)) - abs(far_time(C - h)))
    rows.append([C, T, narrow(C), slope, rate(C)])
    print("  strength %.6f at far time %7.3f, narrowest place %.4f; grows by %.6f a unit of time, by the pace %.6f" % tuple(rows[-1]))
fold = (abs(far_time(FULL * (1 - 1e-8))) - abs(far_time(FULL * (1 - 1e-6)))) / math.log(100)
print("  what is left of the difference falls by e in %.4f (section 9ED's 0.92; twice that with a star inside, %.4f)" % (fold, FOLD))
print("  with the far side's clocks running backward the still now, strength nought, keeps its count for ever: N = W changes its sign at the neck")
out["nobody inside"] = dict(rows=rows, fold=fold)

# ------------------------------------------------ 2. the momentum where the skin stops
rows = [[s.name, s.stop(), s.C(s.stop()) / s.stop(), s.C(2.0) / 2.0] for s in SHELLS]
print("where the skin stops, times the momentum there, is always the choke's %.6f:" % FULL)
for n, R, P, P2 in rows:
    print("  %-22s stops at %.4f with %.4f Mc (%.4f at the edge); product %.6f" % (n, R, P, P2, R * P))
out["momentum follows"] = rows

# ------------------------------------------------ 3. three clocks
g0 = EARTH["GM"] / EARTH["R"] ** 2
mu = WEIGHS * SPACING**3
own = dict(per_second=c / SPACING, neighbors_part_days=c / g0 / 86400, partner_per_second=mu / hbar, partner_in_beats=mu / beat, asked_J_m3=beat / SPACING**3)
print("a voxel's own beat %.2e a second by its own clock; at the ground a voxel gains one on the voxel below it every %.0f days, whatever the spacing" % (own["per_second"], own["neighbors_part_days"]))
print("the partner of the count: %.1e a second at %.1e J/m^3, %.1e of a beat. Were the partner the voxel's own beat, the vacuum would hold %.1e J/m^3, %.1e times that" %
      (own["partner_per_second"], WEIGHS, own["partner_in_beats"], own["asked_J_m3"], own["asked_J_m3"] / WEIGHS))
out["clocks"] = own

# ------------------------------------------------ 4. give
# 1/137 far away against 1/137 at a voxel, all known charged kinds, the W with them (hd_dial.py). A mass's electric share Q, its weight goes as alpha^Q:
# https://arxiv.org/pdf/1712.00483 table I; falling alike https://arxiv.org/abs/2209.15487v1
b = (5 / 3 * 41 / 10 - 19 / 6) / (2 * math.pi)
S = alpha * b                                                         # share of 1/137 for each share of a voxel's width
Q = {"platinum": 0.0038, "titanium": 0.0019}
fall = 1.5e-15 + 2 * math.hypot(2.3e-15, 1.5e-15)                     # two sigma
byhead = lambda Z, A: -1.4e-4 + 7.7e-4 * Z * (Z - 1) / A ** (4 / 3)
clock = CLOCKS[0] + 2 * CLOCKS[1]
k = fall / (Q["platinum"] - Q["titanium"])
give = dict(clocks=clock / S, falling=k / S)
print("electric share of the weight, platinum less titanium: %.2e as printed for the alloys, %.2e by the formula for the pure metals" % (Q["platinum"] - Q["titanium"], byhead(78, 195.08) - byhead(22, 47.87)))
for n, q in give.items():
    print("  %-8s a voxel gives by under %.2e of the sag, swelling over %.0f c, stiffness over weight at least %.1e" % (n, q, math.sqrt(1 / (3 * q)), 1 / (3 * q)))
print("  falling bodies are %.0f times the tighter; at %.1e the two metals would fall apart by %.1e, %.0f times what is allowed" % (give["clocks"] / give["falling"], give["clocks"], give["clocks"] * S * 0.0019, give["clocks"] / give["falling"]))
print("  all this with the weights of particles staying put. If they all go as one over the voxel's width, 1/137 does not move and nothing here limits the give")
out["give"] = dict(slope=S, fall=fall, give=give, cs={n: math.sqrt(1 / (3 * q)) for n, q in give.items()}, ratio={n: 1 / (3 * q) for n, q in give.items()})

# ------------------------------------------------ 5. weight
T10 = 1e10 * YEAR
doubles = {n: suns * SUN * c**2 / T10 / (4 * math.pi * FULL * length(suns) ** 2 * c) for n, suns in SUNS.items()}
crit = 3 * HUBBLE**2 * c**2 / (8 * math.pi * G)
turn = HUBBLE / (4 * math.pi * G * WEIGHS / c**2)
print("energy and pressure together that would double a hole in 1e10 years:", ", ".join("%s %.2g" % kv for kv in doubles.items()), "J/m^3")
print("  the growth of space: %.2e J/m^3 is all there is; at %.1e, unless something pays against it, growth would turn round in %.1f hours" % (crit, WEIGHS, turn / 3600))
print("  the planets: under 1.1e-20 g/cm^3 of even mass at Saturn (as the check quotes it), %.1f J/m^3" % (1.1e-17 * c**2))
stiff = {w: {n: w / (3 * q) for n, q in give.items()} for w in (WEIGHS, doubles["the heaviest known"], 1.0, 0.315 * crit)}
for w, s in stiff.items():
    print("  a vacuum that weighs %.2g J/m^3 would need %.2g Pa by clocks, %.2g Pa by falling bodies, %.0e of a beat a voxel" % (w, s["clocks"], s["falling"], s["falling"] * SPACING**3 / beat))
out["weight"] = dict(doubles=doubles, critical=crit, hours=turn / 3600, stiffness={"%.3g" % w: s for w, s in stiff.items()})

# ------------------------------------------------ 6. the whirl behind the edge
import mpmath as mp                                                   # noqa: E402
import sympy as s                                                     # noqa: E402
r, th, C_, j = s.symbols("r theta C j", positive=True)
T_, ph = s.symbols("T phi")
W2 = 1 - 2 / r + C_**2 / r**4
W = s.sqrt(W2)
# by letters: the slowly turning hole in the still slicing, t = T + f(r), phi = p + h(r) with h' = 2 j f'/r^3
fp = C_ / ((1 - 2 / r) * r**2 * W)
hp = 2 * j * fp / r**3
cross_Tp = -4 * j / r * s.sin(th) ** 2 / 2                            # half the coefficient of dt dphi
rp = s.simplify(cross_Tp * fp + r**2 * s.sin(th) ** 2 * hp)           # what is left of dr dp
print("the whirl by letters: after the change to the drain's nows dr dphi has", rp, "left over, and dT dphi keeps -2j sin^2/r: 2GJ/c^2r^3 at every r, the edge included")
X = (T_, r, th, ph)
om, beta = 2 * j / r**3, W * C_ / r**2
g = s.zeros(4)
g[0, 0] = -W2 + beta**2 / W2 + r**2 * s.sin(th) ** 2 * om**2
g[0, 1] = g[1, 0] = beta / W2
g[1, 1], g[2, 2], g[3, 3] = 1 / W2, r**2, r**2 * s.sin(th) ** 2
g[0, 3] = g[3, 0] = -(r**2) * s.sin(th) ** 2 * om
gi = s.simplify(g.inv())
Gam = [[[sum(gi[l, q] * (s.diff(g[q, m1], X[n1]) + s.diff(g[q, n1], X[m1]) - s.diff(g[m1, n1], X[q])) for q in range(4)) / 2 for n1 in range(4)] for m1 in range(4)] for l in range(4)]


def ricci(m1, n1):
    e = 0
    for l in range(4):
        e += s.diff(Gam[l][m1][n1], X[l]) - s.diff(Gam[l][m1][l], X[n1])
        for q in range(4):
            e += Gam[l][l][q] * Gam[q][m1][n1] - Gam[l][n1][q] * Gam[q][m1][l]
    return e


comp = [(p, q) for p in range(4) for q in range(p, 4)]
Rf = {pq: s.lambdify((r, th, C_, j), ricci(*pq), "mpmath") for pq in comp}
mp.mp.dps = 40
random.seed(5)
rows = []
while len(rows) < 6:
    rv, tv = mp.mpf(random.uniform(1.5, 2.0)), mp.mpf(random.uniform(0.3, 2.8))
    cv = mp.mpf(random.uniform(1.0, FULL))
    if 1 - 2 / rv + cv**2 / rv**4 < 0.01:
        continue
    worst = [max(abs(Rf[pq](rv, tv, cv, mp.mpf(jj))) for pq in comp) for jj in ("0", "1e-3", "1e-4")]
    rows.append([float(rv), float(tv), float(cv)] + [float(w) for w in worst])
    print("  behind the edge, r %.3f  angle %.2f  C %.3f: left over at turns 0, 1e-3, 1e-4: %.1e  %.3e  %.3e  (ratio %.1f)" % (*rows[-1], worst[1] / worst[2]))
out["whirl behind the edge"] = dict(by_letters=str(rp), rows=rows)

# ------------------------------------------------ 7. small ones
big = length(SUNS["the heaviest known"])
creep = lambda ctheta: ctheta / 6 * FULL * 3 * 1.5 * 0.315 * HUBBLE**2 * big / c
unrest = UNREST * beat / SPACING**3
rock = {d: math.sqrt(0.02 / (4 * math.pi * G * d)) for d in (EARTH["density"], 3300.0, 2700.0)}
Wn = lambda x: (x - 1.5) * math.sqrt(kap(x)) / x**2
local = quad(lambda z: 6 * FULL**2 / 4 * z * z / Wn(1 / z), 0, 0.5, epsabs=1e-13)[0]
afar = quad(lambda z: 6 * FULL**2 / 4 * z * z, 0, 0.5)[0]              # with the pace N = W taken in
small = dict(creep_first=creep(PRICE), creep=creep(3 * PRICE), creep_tenth=creep(0.3), floor=unrest / WEIGHS, floor_heaviest=unrest / doubles["the heaviest known"], rock=rock, sliding_local=local, sliding_afar=afar)
print("creep of the heaviest hole: %.1e a second as first printed (the price on swelling put in where three times it belongs), %.1e now, %.1e for a tenth" % (small["creep_first"], small["creep"], small["creep_tenth"]))
print("a floor for 10 beats a voxel has to be right to 1 part in %.0e at %.1e J/m^3, in %.0e for the heaviest hole" % (small["floor"], WEIGHS, small["floor_heaviest"]))
print("a ball of voxels at one pace loses 1 per cent of its room in", ", ".join("%.0f s at %.0f kg/m^3" % (t, d) for d, t in rock.items()))
print("sliding outside the edge: %.4f of M c^2 by rulers and clocks on the spot, %.4f as seen from far away" % (local, afar))
star = next(x for x in SHELLS if x.name == "from rest far away")
ends = {r0: end(star, r0) for r0 in (1.45, 1.6, 1.8, 2.0, 2.5, 3.0, 5.0)}
print("star from far away: a voxel that stood at r0 ends, less 3/2, at:", ", ".join("%g: %+.1e" % kv for kv in ends.items()))
small["ends"] = {str(k_): v for k_, v in ends.items()}
out["small"] = small

# ------------------------------------------------ 8. the fastest particles
# light on a cubic pile of voxels at rest: w = k - k^3 s^2/24. A body of mass M_ and energy E whose own law is untouched sheds a photon of share x if
# s^2/24 E^2 x^2 (1 - x) > M_^2/(2 E^2): best at x = 2/3, so s < 9 hbar c M_/E^2
GeV = 1.602176634e-10
hc = hbar * c / GeV                                                   # GeV m
E = 3.2e11                                                            # GeV, the hardest cosmic ray, section 9PD
most = {"a proton": 9 * hc * 0.93827 / E**2, "iron, one of its 56 alone": 9 * hc * 0.93827 / (E / 56) ** 2, "iron, as one body": 9 * hc * 52.09 / E**2}
for n, v in most.items():
    print("the hardest cosmic ray, %-26s voxels at rest under %.1e m; %.1e m is %.0e times too wide, %.0e in light's lag" % (n + ":", v, SPACING, SPACING / v, (SPACING / v) ** 2))
print("  section 9PD, worked with the parts a proton is made of: 1.2e-38 to 1.8e-38 for a proton, 2e-36 to 1.4e-35 for iron on six ports, foams 1.5 to 4 times more; the Crab's electrons 1.4e-32")
print("  %.1e m against foam's 4.8e-35: %.0e in light's lag; against the Crab's 1.35e-32: %.0f times too wide" % (SPACING, (SPACING / 4.8e-35) ** 2, SPACING / 1.35e-32))
out["fastest"] = {n: dict(most=v, times=SPACING / v, lag=(SPACING / v) ** 2) for n, v in most.items()}

# ------------------------------------------------ 9. the fixed lines after it
print("Q1796, first clause, \"nothing measured sees that state of rest but the growth of space\": NOT at %.1e m, the fastest particles do. So of the 23 lines 20 hold and 3 miss in a part" % SPACING)
print("Q1777, 60 to 70 s \"in the Earth's rock\": for the mean Earth, not for the rock under us")
print("Q1793, creep under 1e-30 of itself a second: still so, %s" % (small["creep_tenth"] < 1e-30))
save("check.json", out)
