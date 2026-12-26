"""What does it cost to turn a ring that is kept at its radius, by what it is made of? (section 3 of the result note; by hand, here by numbers)

Usage: fw_rim.py
A ring of weight m (its rest energy, in beats hbar c / d) half of d from the middle, with l = 2 sqrt(J (J + 1)) for J units. Turning at the speed v
it is stretched along itself by g = 1 / sqrt(1 - v^2). For matter in which waves along the ring run at cs (light's speed = 1), so that its energy
for each bead at the density x (1 at rest) has the slope x^(cs^2):
  l = m v g^(1 - cs^2),     cost = m (e(1 / g) + g v^2 (1 / g)^(cs^2) - 1),     e(x) = 1 + (x^(1 + cs^2) - 1) / (1 + cs^2)
cs = 0 is sqrt(m^2 + l^2) - m, cs = 1 is l^2 / 2 m up to l = m, and just under 1 it goes on along l - m / 2. No cost exceeds l.
Second: a ring of the stiffest matter held by its own pull alone and free to widen. It follows sqrt(m^2 + l^2) - m and bursts at l = m.
"""
import numpy as np
from scipy.optimize import brentq

from fw_common import law, save


def cost(m, l, cs2):
    ln_cosh = lambda y: y + np.log1p(np.exp(-2 * y)) - np.log(2)
    y = brentq(lambda y: np.log(m * np.tanh(y) / l) + (1 - cs2) * ln_cosh(y), 1e-9, 1e5, xtol=1e-12)
    v, ln_x = np.tanh(y), -ln_cosh(y)
    return m * ((np.exp((1 + cs2) * ln_x) - 1) / (1 + cs2) + v * v * np.exp(-ln_x * (1 - cs2)))


def alone(m, x, r=.5):
    """Radius, energy and units (as l) of the ring held by itself, x its density over that at rest."""
    v = np.sqrt((1 - x * x) / (1 + x * x))
    g = 1 / np.sqrt(1 - v * v)
    R = r / (x * g)
    rho = m / (2 * np.pi * r) * np.array([(x * x + 1) / 2, (x * x - 1) / 2])            # energy and pressure along the ring, a length
    assert abs(g * g * (rho[1] + rho[0] * v * v)) < 1e-12                               # its pull holds it
    return R, 2 * np.pi * R * g * g * (rho[0] + rho[1] * v * v), 2 * np.pi * R * R * g * g * (rho[0] + rho[1]) * v / r


if __name__ == "__main__":
    speeds, rows = (0., .3, .6, .9, .99), []
    print("cost in beats; matter in which waves along the ring run at sqrt of", *speeds, "| stiffest | cap")
    for m in (.5, 2., 4.18, 8., 12.4):
        for J in (1, 2, 3, 4):
            l = 2 * np.sqrt(J * (J + 1))
            all_makes = [cost(m, l, c) for c in speeds]
            low, high = float(law("ring", m)(J)), float(law("stiff", m)(J))
            assert abs(all_makes[0] - low) < 1e-9 and all(a <= b + 1e-12 for a, b in zip(all_makes, all_makes[1:])) and all_makes[-1] <= high <= l
            rows.append(dict(weight=m, units=J, by_speed=all_makes, easiest=low, stiffest=high, cap=l))
            print("weight %5.2f, %d units: " % (m, J) + " ".join("%.3f" % a for a in all_makes) + " | %.3f | %.3f" % (high, l))
    for x in (.9, .5, .1, .01):
        R, E, l = alone(1., x)
        assert abs(E - np.hypot(1., l)) < 1e-12
        print("held by itself, density %.2f of that at rest: radius %.3f of that at rest, l = %.4f m, energy %.6f m = sqrt(m^2 + l^2)" % (x, R / .5, l, E))
    save("rim.json", dict(speeds_squared=speeds, rows=rows))
