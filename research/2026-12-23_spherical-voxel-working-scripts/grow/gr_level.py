"""Q1400 to Q1402: the leads from chat, what is steady by itself, and how sharp a clamp has to be. Closed formulas only; nothing is stepped in time.

gr_level.py   writes out/level.txt"""
import math, os

import numpy as np

from gr_const import *                                   # noqa: F401,F403

out = []
HERE = os.path.dirname(os.path.abspath(__file__))

out.append("Q1400 leads")
say(out, "level", LEVEL, "J/m3")
field = math.sqrt(2 * LEVEL / EPS0)
schwinger = ME ** 2 * C ** 3 / (QE * HBAR)
say(out, "level read as an electric field", field, "V/m")
say(out, "field at which the vacuum sheds electrons", schwinger, "V/m")
say(out, "margin", 20 * math.log10(schwinger / field), "dB")
say(out, "margin in energy, 10 log", 10 * math.log10(schwinger ** 2 / field ** 2), "dB")
for h in (67.4, 73.04):
    rate = 3 * h * 1e3 / MPC
    say(out, f"new voxels for each voxel, H0={h}", rate, "1/s")
    say(out, f"mean wait for a new neighbor, H0={h}", 1 / rate / GYR, "Gyr")
    say(out, f"time in which the number doubles, H0={h}", math.log(2) / rate / GYR, "Gyr")
steady = H0 * math.sqrt(OL)
say(out, "the same once only the level is left", math.log(2) / (3 * steady) / GYR, "Gyr", "doubling")
w, dw = -0.995, 0.019
for s in (-2, 2):
    say(out, f"change of the level since z=1 at w={w + s * dw:.3f}", 100 * (2 ** (3 * (1 + w + s * dw)) - 1), "per cent")
fits = {"Pantheon+": (-0.838, -0.62), "Union3": (-0.667, -1.09), "DESY5": (-0.752, -0.86), "DES-Dovekie": (-0.803, -0.72)}


def cpl(z, w0, wa):
    return (1 + z) ** (3 * (1 + w0 + wa)) * math.exp(-3 * wa * z / (1 + z))


for name, (w0, wa) in fits.items():
    zs = np.linspace(0, 3, 3001)
    v = np.array([cpl(z, w0, wa) for z in zs])
    say(out, f"level at z=0.45 over today, {name}", 100 * (cpl(0.45, w0, wa) - 1), "per cent",
        f"top at z={zs[v.argmax()]:.2f}: {100 * (v.max() - 1):.1f}; z=1: {100 * (cpl(1, w0, wa) - 1):+.1f}; z=2: {100 * (cpl(2, w0, wa) - 1):+.1f}")

out.append("")
out.append("Q1401 steady: d u/d ln V = tau - u; a clamp's heat r: d r/d N = 3 (tau - u0) - 3 (1 + wh) r, N = ln a")
# closed solution: r = r1 + (r0 - r1) exp(-3 (1 + wh) N), r1 = (tau - u0)/(1 + wh)
for wh in (0.0, 1 / 3):
    for u0, r0 in ((0.0, 0.0), (0.5, 0.0), (0.9, 5.0), (0.2, 0.01)):
        tau = 1.0
        r1 = (tau - u0) / (1 + wh)
        N = math.log(100) / (3 * (1 + wh))
        r = r1 + (r0 - r1) * math.exp(-3 * (1 + wh) * N)
        miss0 = (tau - wh * r0) - (u0 + r0)              # tension of the sum less its energy per volume
        miss = (tau - wh * r) - (u0 + r)
        say(out, f"heat's pressure {wh:.2f} of its energy, u0={u0}, r0={r0}", miss / miss0, "", f"of the first miss {miss0:+.3f} is left after {N:.2f} e-folds; sum ends at {u0 + r1:.3f}")

out.append("")
out.append("Q1402 how sharp: B = ln(tries/rate), n = k B")
rate = 3 * H0
theta = {}
for name, tries, k, sigma_of in (("one voxel tries, d=3.5e-29", C / D4, None, None), ("one voxel tries, d=Planck", C / PLANCK, None, None)):
    B = math.log(tries / rate)
    say(out, f"B, {name}", B)
    theta[name] = B
# a whole bubble tries once in the time light takes across its critical radius. Tunneling at light's speed: B = 27 pi^2 s^4/(2 eps^3) in units of
# hbar and c, critical radius 3 s/eps. B is fed back into the radius until it stands still.
eps = LEVEL / (HBAR * C)                                 # 1/m^4
R = 2.5e-4
for _ in range(60):
    B = math.log(C / R / rate)
    s = (2 * B * eps ** 3 / (27 * math.pi ** 2)) ** 0.25   # 1/m^3
    R = 3 * s / eps
say(out, "B, a whole bubble tries", B)
theta["bubble"] = B
lo, hi = 2 * theta["bubble"], 3 * theta["one voxel tries, d=3.5e-29"]
say(out, "steepness n, least (k=2, whole bubble)", lo)
say(out, "steepness n, most (k=3, one voxel)", hi)
say(out, "steepness n at the Planck length (k=3)", 3 * theta["one voxel tries, d=Planck"])
for n in (lo, hi):
    for z in (0.5, 1, 2, 1089.8):
        say(out, f"n={n:.0f}: level at z={z} over today", 100 * (growth(z) ** (1 / n) - 1), "per cent")
    slope = -(3 * OM + 4 * OR) / 2                       # d ln H/d ln a today
    say(out, f"n={n:.0f}: 1+w today", -slope / (3 * n))
say(out, "H at last scattering over today", growth(1089.8))
# added after: the steepness itself changes with the tension, rate as exp(-(tau_s/tau)^k). Over so long a way that shows
for name, k, B in (("k=2, a whole bubble tries", 2, theta["bubble"]), ("k=3, one voxel tries", 3, theta["one voxel tries, d=3.5e-29"])):
    for z in (2, 1089.8):
        then = (1 - math.log(growth(z)) / B) ** (-1 / k)
        say(out, f"by the barrier law itself, {name}: fall since z={z}", 100 * (1 - 1 / then), "per cent")
# what the four published fits with two numbers ask for today, against what a clamp gives
for name, (w0, wa) in fits.items():
    ask = 3 * (1 + w0)
    say(out, f"fall of the level per e-fold today, {name}", ask, "", f"steepness that would give it: {(3 * OM + 4 * OR) / 2 / ask:.2f}")
keep(out, os.path.join(HERE, "out", "level.txt"))
