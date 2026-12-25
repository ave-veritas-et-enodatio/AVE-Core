"""Q1408 to Q1413: one voxel against the noise, voxels that pop by chance, what sudden pops do to light, and growth inside a pattern that is kept.
Closed formulas, two of them checked by random draws. Nothing is stepped in time.

A pop: room V that comes in at a distance shoves the medium by u = V/(4 pi r^2) outward. A ray that is at height z above the pop and at a distance b
to the side at that moment has its way changed by u_z and its direction by the slope of u_z across the ray. Pops come at random, 3H/V for each volume and
time, so the ray meets N(more than theta) = (g/theta) turns of more than theta, with g the growth in e-folds on the way, whatever V is.

gr_pops.py   writes out/pops.txt"""
import math, os

import numpy as np

from gr_const import *                                   # noqa: F401,F403

HERE = os.path.dirname(os.path.abspath(__file__))
out = []
eV = QE

out.append("Q1408 one voxel")
for name, d in (("3.5e-29 m", D4), ("the Planck length", PLANCK)):
    worth = LEVEL * room(d)
    say(out, f"level's worth of one voxel's room, d={name}", worth / eV, "eV")
    say(out, f"one voxel's own beat, d={name}", beat(d) / eV, "eV", f"powers of ten between them {math.log10(beat(d) / worth):.1f}")
    hard = HBAR * C / d ** 4
    say(out, f"hardness that the spacing suggests, d={name}", hard, "Pa")
    side = (hard * room(d) / LEVEL) ** (1 / 3)
    say(out, f"patch in which one voxel is the whole level, d={name}", side, "m", f"{(hard * d ** 3 / LEVEL) ** (1 / 3):.4g} if the room is d^3")
patch = (HBAR * C / LEVEL) ** 0.25
say(out, "patch whose own quantum equals the level's work on it", patch, "m")
for hard in (1.4e45, 5e45):
    say(out, f"patch in which one voxel is the whole level, {hard:.1e} Pa", (hard * room(D4) / LEVEL) ** (1 / 3), "m")
# light's own noise on the four-port net for one plain wave: half the mean beat of all waves, in units of hbar c/d
rng = np.random.default_rng(1)
P = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)
prim = np.array([P[0] - P[1], P[0] - P[2], P[0] - P[3]])
n = 48
f1 = (np.arange(n) + 0.5) / n
F = np.stack(np.meshgrid(f1, f1, f1, indexing="ij"), -1).reshape(-1, 3)
K = 2 * math.pi * F @ np.linalg.inv(prim).T
g = abs(np.exp(1j * K @ P.T).sum(1))
w = np.sqrt(np.concatenate([4 - g, 4 + g]))
speed = math.sqrt(2 / 3)                                 # d times the beat of one contact and one voxel
say(out, "light's own noise on one voxel, one plain wave", w.mean() / 2 / speed, "hbar c/d", f"trim 1 part in {beat(D4) * w.mean() / 2 / speed / (LEVEL * room(D4)):.2g}")

out.append("")
out.append("Q1409 voxels that pop by chance")
rate = 3 * H0
say(out, "one voxel at a time: pace needed over pace allowed", rate / (LEVEL * room(D4) / H))
V = rate * H / LEVEL
ball = (3 * V / (4 * math.pi)) ** (1 / 3)
say(out, "least room of one event", V, "m3", f"a ball {2 * ball:.3g} m across, {V / room(D4):.3g} voxels at 3.5e-29 m, {V / room(PLANCK):.3g} at the Planck length")

out.append("")
out.append("Q1410 a bubble as in a liquid")
eps = LEVEL / (HBAR * C)
for name, B in (("a whole bubble tries", None), ("one voxel tries", math.log(C / D4 / rate))):
    R = 2.5e-4
    for _ in range(60):
        b = math.log(C / R / rate) if B is None else B
        s = (2 * b * eps ** 3 / (27 * math.pi ** 2)) ** 0.25
        R = 3 * s / eps
    say(out, f"critical bubble, {name}", 2 * R, "m across", f"skin {s * HBAR * C:.3g} J/m2")
bubble = 2 * R

out.append("")
out.append("Q1411 light against sudden pops")
z7, E7 = 0.151, 7e12
lam = 2 * math.pi * HBAR * C / (E7 * eV)
k = 2 * math.pi / lam
g7 = math.log(1 + z7)
say(out, "wavelength of light of 7 TeV", lam, "m")
say(out, "growth on its way, e-folds", g7)
# check of the closed forms by random draws, in units in which the pop's room is 1
def draws(g, reach, b0, trials, seed):
    r = np.random.default_rng(seed)
    turn, way = [], []
    for _ in range(trials):
        m = r.poisson(3 * g * (2 * reach) * math.pi * reach ** 2)     # pops with |z| and b under reach
        z0 = r.uniform(-reach, reach, m); b = reach * np.sqrt(r.uniform(0, 1, m)); a = r.uniform(0, 2 * math.pi, m)
        ok = b > b0
        z0, b, a = z0[ok], b[ok], a[ok]
        q = b ** 2 + z0 ** 2
        way.append((z0 / (4 * math.pi * q ** 1.5)).sum())
        t = 3 * z0 * b / (4 * math.pi * q ** 2.5)
        turn.append((abs(t).max() if m and ok.any() else 0, (t * np.cos(a)).sum(), (t * np.sin(a)).sum()))
    return np.array(way), np.array(turn)
way, turn = draws(g7, 8.0, 1.0, 4000, 3)
bb = np.linspace(1, 8, 4001); zz = np.linspace(-8, 8, 4001)
near = 3 * g7 / (16 * math.pi ** 2) * np.trapezoid(2 * math.pi * bb * np.array([np.trapezoid(zz ** 2 / (x * x + zz ** 2) ** 3, zz) for x in bb]), bb)
say(out, "closed form cut off at a reach of 8, over the whole", math.sqrt(near / (3 * g7 / 64)), "", "way of light, pops nearer than 1 left out")
say(out, "random draws over the same, way of light", way.std() / math.sqrt(near))
rms = math.sqrt((turn[:, 1] ** 2 + turn[:, 2] ** 2).mean())
say(out, "random draws over closed form, turn of the ray, b0=1", rms / math.sqrt(270 / 6144 * g7), "")
way, turn = draws(g7, 6.0, 0.0, 4000, 4)
for th in (0.02, 0.05, 0.1):
    say(out, f"largest turn on the way over {th}: share of rays", (turn[:, 0] > th).mean(), "", f"closed form {1 - math.exp(-g7 / th):.3f}")
say(out, "turn that half of all rays from redshift 0.151 exceed", math.degrees(g7 / math.log(2)), "degrees", "for pops of any size above the wavelength")
for name, b0 in (("cut at 1/k", 1 / k), ("cut at the wavelength", lam)):
    most = 64 * b0 / (3 * g7 * k ** 2)
    say(out, f"largest compact pop that 7 TeV light allows, {name}", 2 * (3 * most / (4 * math.pi)) ** (1 / 3), "m across", f"Q1409's is {2 * ball / (2 * (3 * most / (4 * math.pi)) ** (1 / 3)):.2g} times that, Q1410's {bubble / (2 * (3 * most / (4 * math.pi)) ** (1 / 3)):.2g}")
zf, late = 0.903, 0.86
from scipy.integrate import quad                         # noqa: E402
L = C / H0 * quad(lambda z: 1 / growth(z), 0, zf)[0]
theta2 = 12 * C * late / L
gf = math.log(1 + zf)
Rthin = (270 / 6144 * gf * V / theta2) ** (1 / 3)
say(out, "way of the light of 31 GeV", L, "m", f"turn allowed by a lateness of {late} s: {math.sqrt(theta2):.3g} rad")
say(out, "thin pops of Q1409: least half-width of the patch", Rthin, "m", f"share of new room in it {V / (4 / 3 * math.pi * Rthin ** 3):.2g}")
lam31 = 2 * math.pi * HBAR * C / (31e9 * eV)
say(out, "wavelength of light of 31 GeV", lam31, "m")

out.append("")
out.append("Q1412 new voxels that heal, and flaws")
for name, d in (("3.5e-29 m", D4), ("the Planck length", PLANCK)):
    say(out, f"healed voxels: scatter of light's way, 7 TeV, d={name}", math.sqrt(3 * g7 * room(d) * k / 64), "m")
L7 = C / H0 * quad(lambda z: 1 / growth(z), 0, z7)[0]
say(out, "way of the light of 7 TeV", L7, "m")
for name, d in (("3.5e-29 m", D4), ("the Planck length", PLANCK)):
    say(out, f"each row by itself: ways of two rays differ by, d={name}", math.sqrt(L7 * d * g7), "m")
for d, one_in in ((8.6e-28, 3e28), (3.5e-29, 2e24), (PLANCK, 2e5)):
    say(out, f"a new voxel must be in the pattern within, d={d:.3g} m", 1 / one_in / rate, "s", f"{1 / one_in / rate / 3.15576e7:.3g} years; light goes {C / one_in / rate:.3g} m")

out.append("")
out.append("Q1413 growth by sheets in a pattern that is kept")


def edges(d, v=1.0):
    """length of edge for each volume, for edges at v times light's speed"""
    return rate / (d * C * v)


def ceiling(d, still=False):
    """most hardness (Pa) if the edges weigh no more than the level; an edge at speed v weighs more by 1/sqrt(1-v^2), least cost at v = 1/sqrt 2"""
    v = 1.0 if still else 1 / math.sqrt(2)
    rho = edges(d, v)
    ln = math.log(rho ** -0.5 / d) / (4 * math.pi * (1 - 0.25))
    return LEVEL / rho / (d * d * ln) * (1 if still else 1 / math.sqrt(2))


for d in (1e-28, 3.5e-29, 5.5e-31, PLANCK):
    natural = HBAR * C / d ** 4
    say(out, f"edges at light's speed, d={d:.3g} m", edges(d), "m in 1 m3", f"may weigh {LEVEL / edges(d):.3g} J/m; hbar c/d^2 is {HBAR * C / d ** 2:.3g}")
    say(out, f"   hardest pattern that may grow", ceiling(d), "Pa", f"{ceiling(d, True):.3g} without the edges' own speed; the spacing suggests {natural:.3g}, {math.log10(natural / ceiling(d)):.1f} powers of ten more")
for floor in (1.4e45, 5e45):
    a, b = PLANCK, 1e-27
    for _ in range(200):
        m = math.sqrt(a * b)
        a, b = (m, b) if ceiling(m) > floor else (a, m)
    say(out, f"largest spacing at which {floor:.1e} Pa may grow", a, "m")
say(out, "9EF's least hardness over the ceiling at 3.5e-29 m", 1.4e45 / ceiling(D4), "", f"{1.4e45 / ceiling(D4, True):.3g} without the edges' own speed")
# added after: section 9EF asks for that hardness for 2e-25 s only. An edge moves near light's speed, so the part of its field that is nearer than light
# goes in that time meets the full hardness, whatever the pattern does later. Only that part is counted here
near = 2e-25 * C
part = math.log(near / D4) / math.log(edges(D4, 1 / math.sqrt(2)) ** -0.5 / D4)
part_still = math.log(near / D4) / math.log(edges(D4) ** -0.5 / D4)
say(out, "the same if only the edge's near field is that hard", 1.4e45 / ceiling(D4) * part, "", f"{1.4e45 / ceiling(D4, True) * part_still:.3g} without the edges' own speed; near is {near:.2g} m")
# added after: a wall between patches of different direction, 0.05 K d for each area, a rule of thumb for metals; patches of 5,000 km as in section 9EF
say(out, "walls between patches of 5,000 km over the level", 0.05 * 1.4e45 * D4 * 3 / 5e6 / LEVEL)
say(out, "hydrogen's least hardness 0.7e31 Pa over that ceiling", 0.7e31 / ceiling(D4))
keep(out, os.path.join(HERE, "out", "pops.txt"))
