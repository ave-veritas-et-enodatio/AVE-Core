"""How much a voxel may give (Q1789, Q1790, and the rivals of Q1798). Units m = GM/c^2 = 1, c = 1 where not said.

A vacuum whose voxels can be squeezed a little is a quiet liquid in which a wave of swelling runs at c_s. Its count of voxels
and the energy for each voxel are kept along a steady flow:
    n r^2 u = C n_far,      n = n_far (1 - 2/r + u^2)^(-1/(2 c_s^2)),      u the speed at which the spheres shrink.
c_s -> 0 is free fall (section 9ED's stream), c_s without end is the rule.
Usage: python hd_dial.py   (a second)
"""
import numpy as np
from scipy.optimize import fsolve

from hd_common import CLOCKS, EARTH, SPACING, WEIGHS, alpha, c, hbar, math, save

out = {}


def closed(cs):
    k = 1 / cs**2 if math.isfinite(cs) else 0.0
    rc = (3 + k) / 2
    uc = math.sqrt(1 / (2 * rc))
    N2 = 1 - 3 / (2 * rc)
    return rc, uc, rc**2 * uc * (N2 ** (-k / 2) if k else 1.0)


def by_numbers(cs, rc, uc):
    """The place where the flow can go over: ln(r^2 u) - ln(1 - 2/r + u^2)/(2 cs^2) is flat in r and in u."""
    k = 1 / (2 * cs**2)
    f = lambda y: [2 / y[0] - k * (2 / y[0] ** 2) / (1 - 2 / y[0] + y[1] ** 2), 1 / y[1] - k * 2 * y[1] / (1 - 2 / y[0] + y[1] ** 2)]
    r, u = fsolve(f, [rc * 1.03, uc * 0.98], xtol=1e-13)
    return r, u, r * r * u * (1 - 2 / r + u * u) ** (-k)


rows = []
for cs in (0.1, 0.2, 1 / math.sqrt(3), 1.0, 2.0, 10.0, 200.0, math.inf):
    rc, uc, C = closed(cs)
    nr = by_numbers(cs, rc, uc) if cs < 50 else (rc, uc, C)
    rows.append(dict(cs=cs, choke=rc, strength=C, second=nr[2], choke_second=nr[0], give=1 / (3 * cs**2) if math.isfinite(cs) else 0.0))
    print("waves of swelling at %7.4g c: choke at %8.4f m (%.3f of the edge), strength %10.4f  (second way %8.4f, %10.4f); a voxel gives by %.3g of the sag; drift beside a slow mass %.3f u v"
          % (cs, rc, rc / 2, C, nr[0], nr[2], rows[-1]["give"], 3.5 + 1.5 * rows[-1]["give"]))
out["dial"] = rows

# ------------------------------------------------ clocks (Q1790). Falling platinum and titanium are nearly 10,000 times the tighter: hd_check.py
# 1/alpha as seen from afar = its value at a voxel + (what pairs load on the line between a voxel and the electron). If a voxel's own
# number is fixed, d ln(alpha)/d ln(s) = alpha * b, b = -d(1/alpha)/d ln(scale)
worst = CLOCKS[0] + 2 * CLOCKS[1]
kinds = {
    "the electron alone": 2 / (3 * math.pi),
    "all known charged matter kinds": 2 / (3 * math.pi) * 8,         # charge squared: 3 leptons + 3 colors * 3 * (4/9 + 1/9)
    "all known charged kinds, the W with them": (5 / 3 * 41 / 10 - 19 / 6) / (2 * math.pi),   # standard, one loop
}
clk = {}
for k, b in kinds.items():
    p = alpha * b                                                     # share of 1/137 for each share of a voxel's width
    q = worst / p
    cs = math.sqrt(1 / (3 * q))
    clk[k] = dict(b=b, p=p, give=q, cs=cs, light_speed_miss=(p / 3) / worst)
    print("%-42s d ln(alpha)/d ln(width) = %.5f; a voxel may give by %.2e of the sag; waves of swelling over %.0f c; at light's speed clocks would be off by %.0e times the limit" % (k, p, q, cs, clk[k]["light_speed_miss"]))
out["clocks"] = clk

# ------------------------------------------------ what it takes to keep the count (*added after the lines were fixed*)
# c_s^2 = stiffness against squeeze / (energy + pressure), both a cubic meter, so no spacing enters the first number
need = clk["all known charged kinds, the W with them"]["cs"] ** 2 * WEIGHS
beat = hbar * c / SPACING
held = [math.sqrt(4 / 9 * n * beat / SPACING**3 / WEIGHS) for n in (2.0, 33.0)]     # noise n beats/width: stiffness 4/9 of it, sections 9PC and 9WC
print("a vacuum that weighs at most %.1e J/m^3 passes the clocks with a stiffness of %.2g J/m^3, which is %.0e of a beat a voxel" % (WEIGHS, need, need * SPACING**3 / beat))
print("  held at its size by a noise of 2 to 33 beats a voxel that does not weigh: waves of swelling at %.1e to %.1e c; if that noise weighed: 0.577 c, clocks off by %.0e times the limit"
      % (*held, clk["all known charged kinds, the W with them"]["p"] / worst))
out["what it takes"] = dict(stiffness=need, beats=need * SPACING**3 / beat, held=held, noise_weighs=clk["all known charged kinds, the W with them"]["p"] / worst)

# ------------------------------------------------ rivals (Q1798)
loss = 1.5 * math.sqrt(2 * EARTH["GM"] / EARTH["R"] ** 3)
print("free fall into the Earth: %.3e of the voxels at the ground lost each second" % loss)
out["free fall"] = loss
save("dial.json", out)
