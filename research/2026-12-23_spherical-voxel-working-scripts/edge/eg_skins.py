"""The lines that are sums: what an edge costs, what may stand there, how long things take, what the inside allows.
Q1747 to Q1749, Q1757 to Q1762 (the parts that need no row), Q1767, Q1770 to Q1776. Each number by a second way as well,
where there is one. Writes out/skins.json and prints every number beside what its line said.
Usage: python eg_skins.py       (seconds; needs out/line.json and out/rest_alone.json)
"""
import mpmath as mp
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

from eg_common import G, LIMIT, LP, PC, SPACING, SUN, SUNS, YEAR, c, hbar, kB, load, math, radius, save

EV, ME, MP = 1.602176634e-19, 9.1093837e-31, 1.67262192e-27
S = SPACING
BEAT = hbar * c / S
TEN, OURS, M87 = SUNS["BH1"], SUNS["SgrA"], SUNS["M87"]
R10, RO = radius(TEN), radius(OURS)
W10 = TEN * SUN * c**2                                                # the hole's own energy
rows = []


def say(line, what, value, second=None, low=None, high=None):
    """One number, by a second way, and what the line allowed. No bounds: the line gave none, or it was added after."""
    value = float(value)
    ok = None if low is None else bool(low <= value <= high)
    rows.append(dict(line=line, what=what, value=value, second=None if second is None else float(second), low=low, high=high, holds=ok))
    print(f"{line}  {what:<80}{value: .5g}" + ("" if second is None else f"   second way{float(second): .5g}")
          + ("" if ok is None else ("   holds" if ok else "   MISSES")))


# ---------------------------------------------------------------- Q1747: what the edge costs
mp.mp.dps = 110
C4 = mp.mpf(c) ** 4


def standing_off(M, l):
    """Radius at which a stick held outward from the edge reads l."""
    R = 2 * mp.mpf(G) * M / mp.mpf(c) ** 2
    x = mp.mpf(l) / (2 * R)
    d = mp.findroot(lambda d: ((x * (1 + d)) * mp.sqrt(1 + (x * (1 + d)) ** 2) + mp.asinh(x * (1 + d))) / (2 * x) - 1, 0)
    return R * (1 + (x * (1 + d)) ** 2)


def skin(R, M):
    """A skin at rest at R round an empty inside that weighs M from afar: its energy and its push, a square meter, and its rate."""
    N = mp.sqrt(1 - 2 * mp.mpf(G) * M / (R * mp.mpf(c) ** 2))
    k = C4 / (4 * mp.pi * G * R)
    return k * (1 - N), k / 2 * ((1 + N**2) / (2 * N) - 1), N


for l in (S, 1.0):
    M = mp.mpf(TEN * SUN)
    d = M * mp.mpf(10) ** -30
    R0, R1 = standing_off(M, l), standing_off(M + d, l)
    (s0, p0, N0), (s1, p1, N1) = skin(R0, M), skin(R1, M + d)
    A0, A1 = 4 * mp.pi * R0**2, 4 * mp.pi * R1**2
    law = S**2 * C4 / (8 * mp.pi * G * l)
    brought = (s1 * A1 - s0 * A0) + (p0 + p1) / 2 * (A1 - A0)         # what the skin gains, less what its push does
    say("Q1747", f"brought for one more voxel of edge over s^2 c^4/(8 pi G l), l = {l:g} m", brought / (A1 - A0) * S**2 / law,
        d * mp.mpf(c) ** 2 / ((N0 + N1) / 2) / (A1 - A0) * S**2 / law, 1 - 1e-6, 1 + 1e-6)
say("Q1747", "all counted at once, one voxel out, joules a voxel", W10 * 2 * R10 / S / (4 * math.pi * R10**2 / S**2), S * c**4 / (4 * math.pi * G))
for what, k, lo, hi in (("all at once", 4, 3.535, 3.545), ("one by one", 8, 5.005, 5.015)):
    say("Q1747", f"spacing at one beat a voxel, {what}, Planck lengths", math.exp(brentq(lambda x: 2 * x + math.log(c**4 / (k * math.pi * G) / (hbar * c)), -90, -70)) / LP, math.sqrt(k * math.pi), lo, hi)
say("Q1747", "Planck areas that one beat adds when brought to one spacing out (added)", BEAT / (c**4 / (8 * math.pi * G * S)) / LP**2, 8 * math.pi)

# ---------------------------------------------------------------- Q1748: a skin with a price
M = mp.mpf(TEN * SUN)
R0 = standing_off(M, S)
s0, p0, N0 = skin(R0, M)
h = N0**2 * R0 * mp.mpf(10) ** -12
held = lambda r: skin(r, M)[0] * 4 * mp.pi * r**2
work = -(held(R0 + h) - held(R0 - h)) / (4 * mp.pi * ((R0 + h) ** 2 - (R0 - h) ** 2))    # let the skin out a little at the same weight
law = C4 / (8 * mp.pi * G * S)
say("Q1748", "push that has to stand there over c^4/(8 pi G l)", p0 / law, work / law, 0.999, 1.001)
say("Q1748", "push over the skin's energy", p0 / s0, R10 / (2 * S), 3.5e32, 4.5e32)
say("Q1748", "most a skin round nothing may hold, beats a voxel", s0 * S**2 / BEAT, S**3 / LP**2 / (4 * math.pi * R10), 0, 5e-22)
say("Q1748", "the same with voxels 5 Planck lengths apart", (5 * LP) ** 3 / LP**2 / (4 * math.pi * R10), c**4 / (4 * math.pi * G * R10) * (5 * LP) ** 3 / (hbar * c), 5.5e-39, 6.5e-39)

# ---------------------------------------------------------------- Q1749: a cost through the volume
for suns, lo, hi in ((TEN, 8.3e-55, 8.7e-55), (M87, 1.8e-72, 2.0e-72)):
    say("Q1749", f"most an even cost may be, beats a voxel, {suns:g} suns", suns * SUN * c**2 / (4 / 3 * math.pi * radius(suns) ** 3) * S**3 / BEAT, 3 / (8 * math.pi) * S**4 / (LP * radius(suns)) ** 2, lo, hi)
spoils = 2 * BEAT / S**2 / R10 / (3 * c**4 / (8 * math.pi * G * R10**2))
say("Q1749", "squeeze of a skin of one beat a voxel over what the inside may hold", spoils, 16 * math.pi / 3 * LP**2 * R10 / S**3, 1e20, 1e22)

# ---------------------------------------------------------------- Q1757, Q1758: our galaxy's hole
H_PLANCK, nu = 2 * math.pi * hbar, c / 2.1e-6
disc = math.pi * (math.sqrt(27) / 2 * RO / (8.28e3 * PC)) ** 2        # at 8.28 kpc
glow = lambda T: disc * 2 * H_PLANCK * nu**3 / c**2 / math.expm1(H_PLANCK * nu / (kB * T))
T = brentq(lambda T: glow(T) - 1.66e-29, 100, 20000)
say("Q1757", "brightest an even glow may be, kelvin", T, H_PLANCK * nu / kB / math.log1p(disc * 2 * H_PLANCK * nu**3 / c**2 / 1.66e-29), 1350, 1450)
say("Q1757", "voxels a loss of bonds has to be spread over, for each unit of rate", hbar * c / (2 * math.pi * kB * T * S), None, 7e21, 1e22)
far = 2 * math.pi * kB * T * S / (hbar * c)
say("Q1757", "most rate at which bonds may go within one voxel (added)", far)
say("Q1757", "that place lies from where the rate stops, meters (added)", far * 2 * RO)

# walls and seams cut at once: the drift m (share of light's speed there) from which on voxels pass faster, 2 pi m a unit,
# than any wave the row can send out against the drift, max over k of 2 sin(k/2) - m k
fastest = lambda m: -minimize_scalar(lambda k: m * k - 2 * math.sin(k / 2), bounds=(0, math.pi), method="bounded", options=dict(xatol=1e-12)).fun
say("Q1755", "cut at once, walls and seams alike: drift from which on nothing can go back, far out (added)",
    brentq(lambda m: 2 * math.sqrt(1 - m * m) / m - 2 * math.acos(m) - 2 * math.pi, 0.05, 0.9), brentq(lambda m: fastest(m) - 2 * math.pi * m, 0.05, 0.9))
f = 230e9                                                            # the pictures' light, hertz
ye = f * 2 * RO / c
say("Q1758", "voxels from the edge to where the rate stops, one voxel a swing", ye, None, 1.85e13, 2.0e13)
say("Q1758", "the same in meters", ye * S, None, 6e-16, 7.5e-16)
through = 4 * math.pi * RO**2 / S**2 * f                              # voxels let go a second, by far clocks
say("Q1758", "beats a voxel that use the hole up in ten billion years", OURS * SUN * c**2 / (1e10 * YEAR) / (through * BEAT * ye * S / (2 * RO)),
    None, 1e-32, 1e-30)

# ---------------------------------------------------------------- Q1759, Q1760
N = S / (2 * R10)
say("Q1759", "rate one voxel from the edge, 9.62 suns", N, N0)
over = c**4 * R10 / G * N                                             # layer outside a hole: its own energy when the edge just reaches it
say("Q1759", "most a skin there may hold, by its own meter, share of the hole's energy", over / W10, 2 * N, 1.2e-33, 1.3e-33)
say("Q1759", "one beat a voxel over what may stand there, layer outside a hole", BEAT / S**2 * 4 * math.pi * R10**2 / over, None, 1.8e21, 2.4e21)
say("Q1759", "the same for a skin with nothing inside", BEAT / S**2 / float(s0), None, 1.8e21, 2.4e21)
r = math.sqrt(LIMIT)
say("Q1760", "least ohms", 376.730 * (1 - r) / (1 + r), None, 334, 336)
say("Q1760", "most ohms", 376.730 * (1 + r) / (1 - r), None, 423, 425)
say("Q1760", "an inside 250 times slower answers after, milliseconds (68.1 suns by far clocks)", 250 * 2 * radius(68.1) / c * 1e3, None, 300, 1e9)

# ---------------------------------------------------------------- Q1761, Q1762: the inside and our growth
say("Q1761", "most time of its own, microseconds a sun", math.pi * G * SUN / c**3 * 1e6, quad(lambda u: 2 * radius(1) / c * math.sin(u) ** 2, 0, math.pi / 2)[0] * 1e6, 15.4, 15.6)
most = minimize_scalar(lambda x: -x * x * math.sqrt(1 / x - 1), bounds=(0.01, 0.99), method="bounded", options=dict(xatol=1e-10)).x
rates = lambda x: 2 * math.sqrt(1 / x - 1) - 1 / (2 * x * math.sqrt(1 / x - 1))    # across twice, and along: they cancel where room is largest
say("Q1761", "radius at which free parcels have most room, over the edge's", most, brentq(rates, 0.5, 0.95), 0.749, 0.751)
say("Q1761", "the same parcels let fall from far away: their room there over that at the edge (added)", 0.75**1.5, math.exp(quad(lambda x: 1.5 / x, 1, 0.75)[0]))
say("Q1761", "seed that grows against a skin of one beat a voxel, over the hole", spoils, None, 1e21, 1e23)
H0, OM = 67.4e3 / (1e6 * PC), 0.685
dark = OM * 3 * H0**2 * c**2 / (8 * math.pi * G)
room = 4 * math.pi * (c / H0) ** 2 * c * dark
say("Q1762", "watts for one room of radius c/H", room, 1.5 * OM * c**5 / G, 3.6e52, 3.8e52)
say("Q1762", "most a steadily growing hole takes in, watts", c**5 / (2 * G), None, 1.75e52, 1.85e52)
pace = lambda z: math.sqrt(0.315 * (1 + z) ** 3 + 9.2e-5 * (1 + z) ** 4 + OM)
see = quad(lambda t: math.exp(t) / pace(math.expm1(t)), 0, math.log(1e9), limit=400)[0]
say("Q1762", "such rooms in what we can see", see**3, None, 30, 36)
say("Q1762", "11.8 beats of light's noise a voxel over what growth adds, powers of ten", math.log10(11.8 * BEAT / S**3 / dark), None, 98, 99)
say("Q1762", "the same at 5 Planck lengths (added)", math.log10(11.8 * hbar * c / (5 * LP) ** 4 / dark))
say("Q1762", "short for growth alone, one room, times (added)", room / (c**5 / (2 * G)), 3 * OM)
say("Q1762", "short for growth alone, all we can see, times (added)", see**3 * room / (c**5 / (2 * G)))

# ---------------------------------------------------------------- Q1767, Q1770
say("Q1767", "a hole's own heat one voxel out, beats", hbar * c / (2 * math.pi * S) / BEAT, 1 / (2 * math.pi), 0.155, 0.165)
say("Q1767", "swaps a voxel and beat there, hump of 4 beats", math.exp(-8 * math.pi), None, 0, 1e-10)
line = load("line.json")
p = next(r for r in load("rest_alone.json") if r.get("at_the_limit"))["p"]
for g in (8, 21, line["energies_meet"]["with_jitter"]["strength"] * 137.036, line["carrying"]["strength"] * 137.036):
    say("Q1770", f"e-folds of distance to raise the strength {g:.3g} times under the limit", math.log(g) / p, None, 13.5, 20.5)

# ---------------------------------------------------------------- Q1771 to Q1774: the edge as a boundary
say("Q1771", "pull on an electron one voxel out, newtons", ME * c**2 / S, None, 2.2e15, 2.4e15)
for k in ("0.674", "0.699"):
    say("Q1771", f"a dead line's pull over that, at K/U = {k}", line["at"][k]["line_beats"] * BEAT / (ME * c**2), None, 5e14, 3e15)
x0 = math.log(S / R10)
path = quad(lambda x: 2 - 1.5 * math.exp(x) if x < -25 else math.exp(x) / (1 / math.sqrt(-math.expm1(x)) - 1), x0, 0, limit=400, points=[-25, -1])[0]
say("Q1772", "a freezing front one voxel behind the edge is at the center after, ms", (2 * math.log(2 * R10 / S) - 3) * R10 / c * 1e3, path * R10 / c * 1e3, 13, 15)
say("Q1773", "pace the inside would need one voxel out", N, None, 6e-34, 6.3e-34)
say("Q1773", "seconds for light to cross such an inside", 2 * R10 / c / N, None, 1e29, 1e31)
say("Q1773", "slip of an inside at our own pace, radians a second", c / S, None, 8.5e36, 8.7e36)
river = lambda x: math.sqrt(R10 / x)
say("Q1773", "difference between neighbors at the edge of a vacuum that runs in, beats", S / (2 * R10), (river(R10 * 0.9999) - river(R10 * 1.0001)) / (2e-4 * R10) * S, 6e-34, 6.3e-34)
for suns, lo, hi in ((TEN, 4.0, 4.2), (OURS, 8.8e-6, 9.3e-6)):
    n = S / (2 * radius(suns))
    say("Q1774", f"most a layer one voxel out may add, eV by far meters, {suns:g} suns", n * n * suns * SUN * c**2 / EV, S**2 * c**6 / (16 * G**2 * suns * SUN) / EV, lo, hi)
for rate, lo, hi in ((1e-9, 0.55, 0.7), (1e-8, 1.8, 2.2)):
    say("Q1774", f"layer overrun within one unit at {rate:g} suns a year, meters from the edge", 2 * RO * math.sqrt(rate * 2 * RO / c / YEAR / OURS), None, lo, hi)
say("Q1774", "a layer that holds a hundredth of the hole's energy lies, share of 2R (added)", math.sqrt(0.01))

# ---------------------------------------------------------------- Q1775, Q1776: only the melt flows
y = MP * c**2 / BEAT * 2 * R10 / S
say("Q1775", "voxels out for falling protons to cross at under a beat", y, None, 2.6e20, 2.8e20)
say("Q1775", "what holding costs there, beats", 1 / y, None, 3.5e-21, 4.1e-21)
say("Q1776", "one beat a voxel over the stiffness gravity's waves leave", BEAT / S**3 / 2e10, None, 0.9e78, 1.2e78)
say("Q1776", "a hump of 4 beats lost at a swap a voxel, full drain, over c^5/2G", 4 * math.pi * R10**2 * c / S**3 * 4 * BEAT / (c**5 / (2 * G)), 32 * math.pi * (R10 * LP / S**2) ** 2, 1e54, 1e56)
say("Q1776", "stretch of a voxel at the edge in free fall, share a beat", S / (2 * R10), None, 6e-34, 6.3e-34)
say("Q1776", "meters from the center where walls let go in free fall", (S * S * R10 / 4) ** (1 / 3), math.exp(brentq(lambda x: math.log(S / 2 * math.sqrt(R10)) - 1.5 * x, -60, -30)), 2.0e-18, 2.2e-18)
say("Q1776", "meters from the center where a voxel must swap once a beat in the drain (added)", (2 * S * R10**2) ** (1 / 3))

save("skins.json", rows)
print(sum(1 for r in rows if r["holds"]), "inside their bounds; outside:", [(r["line"], r["what"]) for r in rows if r["holds"] is False])
