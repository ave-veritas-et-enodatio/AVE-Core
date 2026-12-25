"""The pass between two neighboring vacua: the one place where the measured bias, with the weak force's own field, is wound round a point and
gives a trapped rate of nought with nothing set (Q1608).

Bias far out: exp(i mu sigma.r), which the weak field undoes. mu runs from 0 to pi, the top is at pi/2 (Manton's path, light's own part left out).
Lengths xi = g v r. Energies in units of 4 pi v / g.
"""
import math

import numpy as np
from scipy.integrate import solve_bvp

from le_lib import BIAS, G2, LAM, ME, MH, MT, MW, V, save
from le_sector import bisect, grid_levels, meet, outer_straight

UNIT = 4 * math.pi * V / G2 / 1000            # TeV
L = LAM / G2 ** 2

# ---- the resting shape at the top
FAR = 40.0


def equations(x, y):
    f, df, h, dh = y
    return np.stack((df, (2 * f * (1 - f) * (1 - 2 * f) - x ** 2 / 4 * h ** 2 * (1 - f)) / x ** 2,
                     dh, (2 * h * (1 - f) ** 2 + L * x ** 2 * h * (h ** 2 - 1)) / x ** 2 - 2 * dh / x))


def rims(a, b):
    return np.array([a[0] - EPS / 2 * a[1], a[2] - EPS * a[3], b[0] - 1, b[2] - 1])


EPS = 1e-3
x0 = np.geomspace(EPS, FAR, 600)
guess = np.stack((1 - 1 / np.cosh(0.55 * x0), 0.55 * np.sinh(0.55 * x0) / np.cosh(0.55 * x0) ** 2, np.tanh(0.5 * x0), 0.5 / np.cosh(0.5 * x0) ** 2))
sol = solve_bvp(equations, rims, x0, guess, tol=1e-8, max_nodes=60000)
assert sol.success
x = np.geomspace(EPS, FAR, 20001)
f, df, h, dh = sol.sol(x)


def cost(mu, x=x, f=f, df=df, h=h, dh=dh, parts=False):
    """The path's height at mu, in TeV: weak field, slope of the bias, bowl."""
    s2, c2 = math.sin(mu) ** 2, math.cos(mu) ** 2
    field = 4 * df ** 2 * s2 + 8 / x ** 2 * (f * (1 - f)) ** 2 * s2 ** 2
    slope = s2 * (0.5 * x ** 2 * dh ** 2 + (h - f * (c2 + h * s2)) ** 2 + f ** 2 * s2 * c2 * (1 - h) ** 2)
    bowl = L / 4 * x ** 2 * (h ** 2 - 1) ** 2 * s2 ** 2
    vals = [UNIT * float(np.trapezoid(v, x)) for v in (field, slope, bowl)]
    return vals if parts else sum(vals)


top = cost(math.pi / 2)
field, slope, bowl = cost(math.pi / 2, parts=True)
y = x / 2                                       # m_W r
print_f, print_h = 1 - 1 / np.cosh(1.15 * y), np.tanh(1.05 * y)
print_df, print_dh = 0.575 * np.sinh(1.15 * y) / np.cosh(1.15 * y) ** 2, 0.525 / np.cosh(1.05 * y) ** 2
printed = cost(math.pi / 2, x, print_f, print_df, print_h, print_dh)

# ---- the weak field's cost, checked against the field itself at points drawn at random
rng = np.random.default_rng(5)
PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def potential(pt, mu):
    """A_i = f (d_i U) U^-1 as three matrices at a point (coupling taken in)."""
    r = np.linalg.norm(pt)
    n = pt / r
    dn = (np.eye(3) - np.outer(n, n)) / r
    U = math.cos(mu) * np.eye(2) + 1j * math.sin(mu) * np.tensordot(n, PAULI, 1)
    back = U.conj().T
    return np.interp(r, x, f) * np.array([1j * math.sin(mu) * np.tensordot(dn[i], PAULI, 1) @ back for i in range(3)])


def density(pt, mu, d=1e-3):
    grad = np.array([(potential(pt + d * e, mu) - potential(pt - d * e, mu)) / (2 * d) for e in np.eye(3)])
    A = potential(pt, mu)
    total = 0
    for i in range(3):
        for j in range(3):
            F = grad[i][j] - grad[j][i] - (A[i] @ A[j] - A[j] @ A[i])
            total += -np.trace(F @ F).real / 2        # (1/2) sum over i,j of F_ij^a F_ij^a / 4 ... in units of 1/g^2, a = 1..3
    return total


ratio = []
for mu in (0.6, 1.1, math.pi / 2):
    for _ in range(4):
        n = rng.normal(size=3)
        r = rng.uniform(0.8, 6)
        s2 = math.sin(mu) ** 2
        fr, dfr = np.interp(r, x, f), np.interp(r, x, df)
        want = (4 * dfr ** 2 * s2 + 8 / r ** 2 * (fr * (1 - fr)) ** 2 * s2 ** 2) / r ** 2
        ratio.append(density(r * n / np.linalg.norm(n), mu) / want)

# ---- a wave's trapped rate along the path; lengths now the wave's own
table = np.log(x)


def along(mu, ratio_w):
    """Shape for the wave with free weight = ratio_w times W's. xi = 2 r / ratio_w."""
    s, k = np.sin(mu), np.cos(mu)

    def shape(r):
        lx = np.log(2 * r / ratio_w)
        ff = np.where(lx < table[0], f[0] * np.exp(2 * (lx - table[0])), np.where(lx > table[-1], 1.0, np.interp(lx, table, f)))
        hh = np.where(lx < table[0], h[0] * np.exp(lx - table[0]), np.where(lx > table[-1], 1.0, np.interp(lx, table, h)))
        return k * np.ones_like(ff), s * hh, ff * s * s, ff * s * k
    return shape


def closed_up(w, off, ratio_w, steps=1600):
    """off: how far from the top, in radians."""
    mu = math.pi / 2 + off
    far = 30.0 / np.sqrt(np.maximum(1 - w * w, 1e-4))
    return meet(w, along(mu, ratio_w), outer_straight(w, far, mu), 1e-3 * ratio_w, np.minimum(3.0 * ratio_w, 1.0), far, steps)


waves = {"top quark": MT / MW, "as heavy as W": 1.0, "a tenth of W": 0.1, "a hundredth of W": 0.01, "electron": ME / MW}
rw = np.array(list(waves.values()))
one = np.ones(len(rw))
tiny = 1e-6
at_top = np.sign(closed_up(-tiny * one, 0 * one, rw)) != np.sign(closed_up(tiny * one, 0 * one, rw))
asks = np.array([-0.99, -0.5, 0.5, 0.99])[:, None] * one
grid_off = rw * np.linspace(-8, 8, 33)[:, None, None]
grid_off = np.clip(grid_off, -math.pi / 2 + 1e-3, math.pi / 2 - 1e-3)
sig = np.sign(closed_up(np.broadcast_to(asks, (33,) + asks.shape), grid_off * np.ones_like(asks), np.broadcast_to(rw, (33,) + asks.shape), 900))
flips = np.diff(sig, axis=0) != 0
first = np.argmax(flips, axis=0)
lo, hi = (np.take_along_axis(grid_off * np.ones_like(asks), (first + k)[None], axis=0)[0] for k in (0, 1))
offs = bisect(lambda o: closed_up(asks, o, np.broadcast_to(rw, asks.shape), 1000), lo, hi, 22)
bend = -(cost(math.pi / 2 + 0.05) + cost(math.pi / 2 - 0.05) - 2 * top) / 0.05 ** 2 / 2       # TeV per radian squared, downward
# second way: levels on a grid, for a wave as heavy as W, at the angles where the first way has its rates. Far out the weak field undoes the twist
second = []
for want, off in zip((-0.5, 0.0, 0.5), (offs[1, 1], 0.0, offs[2, 1])):
    lev, mid, left = grid_levels(along(math.pi / 2 + off, 1.0), 30.0, 5000, count=4, near=want)
    k = int(np.argmin(np.abs(lev - want) + 10 * (mid < 0.9)))
    second.append([want, float(lev[k]), float(left[k])])
lev, mid, left = grid_levels(along(math.pi / 2, 0.1), 14.0, 9000, count=4)
k = int(np.argmin(np.abs(lev) + 10 * (mid < 0.9)))
second.append([0.0, float(lev[k]), float(left[k])])
out = {
    "height of the pass, TeV": top, "the same in units of the bias's level": top * 1000 / BIAS, "the same in electron weights": top * 1000 / ME,
    "of it: weak field, slope of the bias, bowl, TeV": [field, slope, bowl],
    "stretching rule, slope + 3 bowl over field": (slope + 3 * bowl) / field,
    "the same height with a published pair of shapes (arXiv 2505.05607), TeV": printed,
    "the weak field's cost: field itself over the formula at 12 points, least and largest": [min(ratio), max(ratio)],
    "height by angle, TeV": {"%.2f" % m: cost(m) for m in (0.2, 0.4, 0.8, 1.2, 1.4, math.pi / 2)},
    "second derivative at the top: TeV per radian squared, half of it": -bend,
    "second way, levels on a grid: rate of the first way, of the grid, share of the left half (as heavy as W three times, then a tenth)": second,
    "waves: free weight over W's": waves,
    "rate at the top within 1e-6 of nought": {k: bool(v) for k, v in zip(waves, at_top)},
    "number of crossings found for rates of -0.99, -0.5, 0.5, 0.99": {k: [int(n) for n in flips.sum(axis=0)[:, i]] for i, k in enumerate(waves)},
    "off the top, radians, at which the rate is -0.99, -0.5, 0.5, 0.99": {k: [float(v) for v in offs[:, i]] for i, k in enumerate(waves)},
    "the same over the wave's free weight in W's": {k: [float(v) for v in offs[:, i] / rw[i]] for i, k in enumerate(waves)},
}
width = max(abs(v) for v in out["off the top, radians, at which the rate is -0.99, -0.5, 0.5, 0.99"]["electron"])
out["an electron's wave: angle off the top at which it is let go (rate 0.99), and by how much the height has fallen there, eV"] = [width, bend * width ** 2 * 1e12]
save("pass", out)
