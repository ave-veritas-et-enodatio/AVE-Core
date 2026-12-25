"""Q1405 to Q1407: voids and directions.

Q1405: a void's own growth rate from the age of the universe (a sum and one root), and what a clamp's uneven tension does to the gathering of matter.
Q1406: emptiness itself makes voxels form, at a rate that goes as 1 - a delta. The two linear laws, for the surplus and for the flow that gravity
drives, are written as one linear system on Chebyshev points in ln(scale) and solved at once. Nothing is stepped in time.
Q1407: directions.

gr_voids.py   writes out/voids.txt"""
import math, os

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

from gr_const import *                                   # noqa: F401,F403

HERE = os.path.dirname(os.path.abspath(__file__))
out = []
Om, Ol = 0.315, 0.685                                    # light left out here
N_LO, N_HI, CLAMP = 135.0, 373.8, "steepness"

out.append("Q1405 a void led by gravity")
age = 2 / (3 * math.sqrt(Ol)) * math.asinh(math.sqrt(Ol / Om))   # times H0
say(out, "age of the universe times H0", age)
empty = math.sqrt(Ol) / math.tanh(math.sqrt(Ol) * age)
say(out, "growth in a wholly empty void over the mean, today", empty)


def clock(a1, k):
    """time from the start to size a1 for a region with the same matter but a curvature k"""
    f = lambda a: math.sqrt(a) / math.sqrt(Om + k * a + Ol * a ** 3)
    return quad(f, 0, a1, limit=200)[0]


for delta in (-0.1, -0.3, -0.5, -0.8, -0.9, -0.99):
    a1 = (1 + delta) ** (-1 / 3)
    k = brentq(lambda k: clock(a1, k) - age, -0.3, 60)
    rate = math.sqrt(Om / a1 ** 3 + k / a1 ** 2 + Ol)
    say(out, f"growth where matter is {1 + delta:.2f} of the mean", rate, "", f"clamp's tension higher by {100 * math.log(rate) / N_LO:.3f} (n=135) and {100 * math.log(rate) / N_HI:.3f} per cent (n=374)")
say(out, "tension in an empty void above the mean, n=135", 100 * math.log(empty) / N_LO, "per cent")
say(out, "tension in an empty void above the mean, n=374", 100 * math.log(empty) / N_HI, "per cent")

# ---- linear laws on Chebyshev points
M = 80
j = np.arange(M + 1)
xx = np.cos(math.pi * j / M)
cc = np.ones(M + 1); cc[0] = cc[-1] = 2
cc = cc * (-1.0) ** j
XX = np.tile(xx, (M + 1, 1)).T
DD = np.outer(cc, 1 / cc) / (XX - XX.T + np.eye(M + 1))
DD -= np.diag(DD.sum(1))
N0 = -math.log(1090.8)
NN = N0 * (1 - xx) / 2                                   # NN[0] = 0 today, NN[M] = the early sky
D1 = DD * (-2 / N0)


def om_of(N):
    return Om * np.exp(-3 * N) / (Om * np.exp(-3 * N) + Ol)


def solve(a, on, extra=None):
    """surplus delta and flow v on the points: delta' = v + 3 a on delta; v' + (2 + E'/E) v = 1.5 Om(N) (1 + extra) delta.
    Starts from the growing law of plain gravity at the early sky (light left out, so matter era)."""
    om = om_of(NN)
    drag = 2 - 1.5 * om
    n = M + 1
    A = np.zeros((2 * n, 2 * n)); b = np.zeros(2 * n)
    A[:n, :n] = D1 - np.diag(3 * a * on); A[:n, n:] = -np.eye(n)
    A[n:, n:] = D1 + np.diag(drag); A[n:, :n] = -np.diag(1.5 * om * (1 + (extra if extra is not None else 0)))
    A[M] = 0; A[M, M] = 1; b[M] = 1                      # delta = 1 at the start
    A[n + M] = 0; A[n + M, n + M] = 1; b[n + M] = 1      # v = 1: growing part of plain gravity
    s = np.linalg.solve(A, b)
    return s[:n], s[n:]


def at(vals, z):
    """value at redshift z by the barycentric formula"""
    x = 1 + 2 * math.log(1 + z) / N0
    w = (-1.0) ** j; w[0] /= 2; w[-1] /= 2
    d = x - xx
    if abs(d).min() < 1e-14:
        return float(vals[abs(d).argmin()])
    return float((w * vals / d).sum() / (w / d).sum())


zero = np.zeros(M + 1)
d0, v0 = solve(0.0, zero)
grow = lambda z: at(d0, z)
say(out, "check: growth since the early sky, sum over closed form", grow(0) / 1090.8 / (2.5 * Om * quad(lambda a: a ** 1.5 / (Om + Ol * a ** 3) ** 1.5, 0, 1)[0]), "", "1 if the linear system is right")
f0 = lambda z: at(v0, z) / at(d0, z)
S8 = 0.811
fs8 = lambda z: f0(z) * S8 * grow(z) / grow(0)
say(out, "pace f of gathering at z=0.52, plain", f0(0.52))
say(out, "f sigma8 at z=0.52, plain (Planck's 0.811)", fs8(0.52), "", "measured 0.464 +- 0.017")

for n in (N_LO, N_HI):
    om = om_of(NN)
    f = v0 / d0
    d, v = solve(0.0, zero, extra=(1 - om) / om * f / n)
    say(out, f"clamp n={n:.0f}: change of the pace today", 100 * ((v[0] / d[0]) / (v0[0] / d0[0]) - 1), "per cent",
        f"of the pull {100 * (1 - om[0]) / om[0] * f[0] / n:.3f}; of the surplus today {100 * (d[0] / d0[0] - 1):.3f} per cent")

out.append("")
out.append("Q1406 emptiness leads: rate of new voxels as 1 - a delta")
turn = (2 * Ol / Om) ** (1 / 3) - 1
say(out, "redshift at which growth began to speed up", turn)
# a switch that is smooth on the points: from nought to one across half an e-fold about that redshift
late = 0.5 * (1 + np.tanh((NN + math.log(1 + turn)) / 0.12))
share = 1 - om_of(NN)
always = np.ones(M + 1)


def seen(a, on, z=0.52):
    d, v = solve(a, on)
    slope = v + 3 * a * on * d
    return at(slope, z) / at(d, z), at(slope, z) * S8 / grow(0) if on is not always else at(slope, z) * S8 / grow(0)


top = 0.464 + 2 * 0.017
for name, on in (("since the growth began to speed up", late), ("in step with the level's share of the whole", share), ("since the early sky", always)):
    lim = brentq(lambda a: seen(a, on)[1] - top, 0, 0.5)
    say(out, f"a at two sigma, {name}", lim, "", f"pace alone (amplitude as measured) {brentq(lambda a: seen(a, on)[0] / f0(0.52) * 0.475 - top, 0, 0.9):.4f}")
    d, v = solve(1.0, on)
    for z in (0.0, 0.52):
        slope = v + 3 * on * d
        say(out, f"a=1, {name}: pace over plain at z={z}", at(slope, z) / at(d, z) / f0(z))
p = (2.5 + math.sqrt(2.5 ** 2 + 12)) / 2
say(out, "a=1 in the days of matter: power of the scale", p, "", "plain gravity has 1")
say(out, "power for small a, less 1, over a", ((3 * 1e-6 - .5 + math.sqrt((.5 - 3e-6) ** 2 + 4 * (1.5 + 1.5e-6))) / 2 - 1) / 1e-6)

out.append("")
out.append("Q1407 directions")
ports = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)
T = sum(np.outer(q, q) for q in ports)
say(out, "four ports pulled alike: largest departure from evenness", abs(T - np.eye(3) * T.trace() / 3).max())
e2 = (8.32e-3) ** 2
say(out, "largest pattern of the early sky as uneven growth", 1 - math.sqrt(1 - e2), "", "difference of the summed growth between two directions")
say(out, "the same as a share of the growth since then", (1 - math.sqrt(1 - e2)) / math.log(1090.8))
say(out, "today's shear over the growth rate, published", 4.7e-11)
keep(out, os.path.join(HERE, "out", "voids.txt"))
