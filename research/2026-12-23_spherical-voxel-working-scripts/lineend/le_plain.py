"""A plain line end, held in place, with the bias stiff (Q1600, Q1601), and a ball with the bias switched off (Q1602).

First way: closed formulas. Second way: my own solver for the angle between the wave's two parts (le_lib).
Measured: hydrogen's ionization energy and its 1S to 2S interval, and the ionization energy of U91+ (arXiv 1909.06274).
"""
import math

from le_lib import ALPHA, BOWL, ME, MP_OVER_ME, free_outside, levels, mismatch, save
from scipy.optimize import brentq

EV = ME * 1e9                       # the electron's weight in eV
H_1S = 13.598434599702              # eV, measured
H_1S2S = 2466061413187035 * 4.135667696e-15   # eV, measured interval
U_1S, U_ERR = 131820.2, 4.2         # eV, measured
U_RMS = 5.857e-15                   # m, the uranium nucleus's mean square radius
OWN_M = 1.973269804e-16 / ME

ONE = lambda r: 1.0


def closed(lines, n, k=1):
    s = math.sqrt(k * k - (lines * ALPHA) ** 2)
    return 1 / math.sqrt(1 + (lines * ALPHA / (n - k + s)) ** 2)


def depth_closed(lines, n):
    """One minus the rate without loss of digits."""
    q = (lines * ALPHA / (n - 1 + math.sqrt(1 - (lines * ALPHA) ** 2))) ** 2
    return q / (math.sqrt(1 + q) * (1 + math.sqrt(1 + q)))


def point(lines):
    z = lines * ALPHA
    lean = (math.sqrt(1 - z * z) - 1) / z
    reach = 1 / abs(z)
    return dict(inner=lambda e: math.atan(lean), push=lambda r: -z / r, mass=ONE, r_in=1e-7 * reach, r_mid=reach, r_out=60 * reach)


def ball(lines, radius):
    z = lines * ALPHA
    push = lambda r: -z / r if r > radius else -z / (2 * radius) * (3 - (r / radius) ** 2)
    return dict(inner=lambda e: 0.0, push=push, mass=ONE, r_in=1e-6 * radius, r_mid=radius, r_out=60 / min(z, 1))


# ---- one end, both charges
first, second = depth_closed(1, 1), depth_closed(1, 2)
own = levels(1 - 5e-5, 1 - 5e-6, 2, **point(1))
own_1 = [x for x in own][-1]
own_2 = [x for x in own][0]
like_above = math.floor((mismatch(0.0, **point(-1)) - mismatch(1 - 1e-9, **point(-1))) / math.pi)
recoil = 1 / (1 + 1 / MP_OVER_ME)
h2 = H_1S - H_1S2S
out = {
    "one end, opposite charge": {
        "first and second rate below the free one, parts in a million, closed": [first * 1e6, second * 1e6],
        "the same, own solver": [(1 - own_1) * 1e6, (1 - own_2) * 1e6],
        "depths, first over second: closed, measured": [first / second, H_1S / h2],
        "first in eV: held end, with the proton's recoil, measured": [first * EV, first * EV * recoil, H_1S],
        "second in eV: held end, with the proton's recoil, measured": [second * EV, second * EV * recoil, h2],
        "worked over measured minus one, first and second": [first * EV * recoil / H_1S - 1, second * EV * recoil / h2 - 1],
    },
    "one end, like charge: trapped levels between nought and the free rate": like_above,
    "one end, reach of the first wave in own lengths": 1 / ALPHA,
}

# ---- 92 ends
r_u = math.sqrt(5 / 3) * U_RMS / OWN_M
u_point = levels(0.5, 0.9, 5, **point(92))[-1]
u_ball = levels(0.5, 0.9, 5, **ball(92, r_u))[-1]
out["92 ends"] = {
    "rate: closed, own solver, own solver with the nucleus's size, measured": [closed(92, 1), u_point, u_ball, 1 - U_1S / EV],
    "depth in eV: closed, with the nucleus's size, measured, its uncertainty": [EV * (1 - closed(92, 1)), EV * (1 - u_ball), U_1S, U_ERR],
    "depth worked over measured minus one: point, with size": [EV * (1 - closed(92, 1)) / U_1S - 1, EV * (1 - u_ball) / U_1S - 1],
}

# ---- how many ends give nought
size = lambda lines: 1.2e-15 * (2.5 * lines) ** (1 / 3) / OWN_M


def lowest(lines, radius):
    """The first level of the pull, followed down through nought by the count of half turns."""
    kw = ball(lines, radius)
    return brentq(lambda e: mismatch(e, **kw) - 0.0, -0.99999, 0.99999, xtol=1e-12)


ladder = {str(n): lowest(n, size(n)) for n in (100, 120, 137, 150, 160, 168)}
nought = brentq(lambda n: lowest(n, size(n)), 120, 165, xtol=1e-6)
dive = brentq(lambda n: mismatch(-0.99999, **ball(n, size(n))), 150, 190, xtol=1e-6)
out["ends for a rate of nought"] = {
    "on one spot": 1 / ALPHA,
    "rate with the nearest whole number, 137, on one spot": closed(137, 1),
    "spread over a nucleus's ball, radius in fm at that number": [nought, 1.2 * (2.5 * nought) ** (1 / 3)],
    "the same down to minus one": dive,
    "rates by number of ends, nucleus's ball": ladder,
    "slope of the rate at nought, per end": (lowest(nought + 0.5, size(nought + 0.5)) - lowest(nought - 0.5, size(nought - 0.5))),
}

# ---- a ball with no rest rate inside
threshold = brentq(lambda x: x / math.tan(x) - 0.5, 0.5, 1.5)
hole = lambda radius: dict(inner=lambda e: 0.0, push=lambda r: 0.0, mass=lambda r: 0.0 if r <= radius else 1.0, r_in=1e-6, r_mid=radius, r_out=radius * (1 + 1e-12), outer=free_outside)
own_threshold = brentq(lambda x: mismatch(1 - 1e-12, **hole(x)), 0.8, 1.5, xtol=1e-10)
volume = 4 / 3 * math.pi * (threshold / ME) ** 3
out["a ball with the bias switched off"] = {
    "smallest radius that traps, own lengths: closed, own solver": [threshold, own_threshold],
    "the bias's bowl over that ball: GeV, electron weights": [BOWL * volume, BOWL * volume / ME],
    "rate by radius": {str(x): brentq(lambda e: mismatch(e, **hole(x)), 1e-9, 1 - 1e-13) for x in (1.2, 1.5, 2.0, 3.0, 5.0, 10.0)},
}
save("plain", out)
