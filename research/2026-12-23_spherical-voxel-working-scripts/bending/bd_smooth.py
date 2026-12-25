"""Q1442, the closed count behind Q1443, and the figures of the energy ledger.

Smooth light in a closed, evenly bent space of radius 1/b: rates n b, 2 (n^2 - 1) waves each, n = 2, 3, ... (standard). The sum of half the rates
up to a shortest wave, against the same for a given number of waves; and the cost of sliding from the sum over wave numbers in flat space.
Points strewn by plain chance on such a space: the mean number of blocks is one integral (each block is a facet of the hull of the points).
Writes out/smooth.json."""
import json

import bd_lib as bd
import numpy as np
from scipy.integrate import quad
from scipy.special import comb

out = {}

# ---------------------------------------------------------------- smooth light
# with a soft edge exp(-(k/K)^4) in place of a sharp one, sums over n have no steps
edge = lambda q: np.exp(-q ** 4)


def closed(b, K=1.0):
    n = np.arange(1, int(6 * K / b))
    g = 2 * (n ** 2 - 1.0) * edge(n * b / K)
    V = 2 * np.pi ** 2 / b ** 3
    return g.sum() / V, 0.5 * (g * n * b).sum() / V                          # waves and noise for each unit of room


def slope(f, h=0.01):
    """d f / d R at nought, R = 6 b^2"""
    a = [(f(q * h) - f(1e-3)) / (6 * ((q * h) ** 2 - 1e-6)) for q in (1, 2)]
    return (4 * a[0] - a[1]) / 3


given_edge = slope(lambda b: closed(b)[1])
n0 = closed(1e-3)[0]


def at_number(b):
    lo, hi = 0.9, 1.1
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if closed(b, mid)[0] < n0 else (lo, mid)
    return closed(b, lo)[1]


given_number = slope(at_number)
# sliding in flat space: each wave costs (traceless part of the stretch across it, squared)/(8 w); over all directions 4/5 for h = diag(1, -1, 0)
sliding = quad(lambda k: k ** 2 / (2 * np.pi ** 2) * 0.8 / (8 * k) * edge(k) ** 1.0, 0, 6)[0]
sharp = dict(given_edge=-1 / (24 * np.pi ** 2), given_number=1 / (24 * np.pi ** 2), sliding=1 / (40 * np.pi ** 2))
out["smooth light"] = dict(sharp=sharp, ratio_given_edge=-sharp["given_edge"] / sharp["sliding"], ratio_given_number=-sharp["given_number"] / sharp["sliding"],
                           soft_edge=dict(given_edge=given_edge, given_number=given_number, sliding=sliding, ratio_given_edge=-given_edge / sliding, ratio_given_number=-given_number / sliding))
print(json.dumps(out["smooth light"], indent=1))

# ---------------------------------------------------------------- the other kinds of waves, for one and the same shortest wave
# in the closed bent space: a plain wave has n^2 waves of rate b sqrt(n^2 - 1); a weightless half of an electron n (n + 1) of rate (n + 1/2) b on
# each side of nought, the lower side filled (standard). Sliding by the same formula as light's, over all directions: for each wave number k, light
# 1/(10 k), a half 1/(40 k), a plain wave 1/(120 k).


def kind(name, b, K=1.0):
    V = 2 * np.pi ** 2 / b ** 3
    n = np.arange(1, int(6 * K / b))
    if name == "plain":
        w, g = b * np.sqrt(n ** 2 - 1.0), 0.5 * n ** 2
    elif name == "half":
        w, g = b * (n + 0.5), -1.0 * n * (n + 1)
    else:
        w, g = b * n, n ** 2 - 1.0
    return (g * w * edge(w / K)).sum() / V


kinds = {}
for name, share, many in (("light", 1 / 10, 12), ("half", 1 / 40, 45), ("plain", 1 / 120, 4)):
    slid = quad(lambda k: k ** 2 / (2 * np.pi ** 2) * share / k * edge(k), 0, 6)[0]
    kinds[name] = dict(bending=-slope(lambda b: kind(name, b)), sliding=slid, known=many)
    kinds[name]["ratio"] = kinds[name]["bending"] / slid
total = [sum(q[k] * q["known"] for q in kinds.values()) for k in ("bending", "sliding")]
out["kinds"] = dict(kinds, all_known_in_light=dict(sliding=total[1] / kinds["light"]["sliding"], bending=total[0] / kinds["light"]["sliding"]))
print(json.dumps(out["kinds"], indent=1))

# ---------------------------------------------------------------- blocks of points strewn by plain chance
c = 1 / quad(lambda t: (1 - t * t) ** 3.5, -1, 1)[0]
F = lambda t: 0.5 + (t * np.sqrt(1 - t * t) + np.arcsin(t)) / np.pi


def blocks(N):
    f = lambda t: c * (1 - t * t) ** 3.5 * (np.exp((N - 4) * np.log(F(t)) + np.log(comb(N, 4)))
                                            + (np.exp((N - 4) * np.log1p(-F(t)) + np.log(comb(N, 4))) if F(t) < 1 else 0))
    return quad(f, -1, 1, limit=400, points=[0.2, 0.5, 0.8, 0.95])[0]


flat = 24 * np.pi ** 2 / 35
rows = [[N, bd.bend_of(N), blocks(N) / N] for N in (60, 100, 200, 400, 800, 3000, 10000)]
out["plain chance"] = dict(five_points=blocks(5), flat=flat, rows=rows, slope=(rows[-1][2] - flat) / rows[-1][1])
print("plain chance: five points", round(blocks(5), 6), "blocks (all there are); flat", round(flat, 4), "a voxel; slope", round(out["plain chance"]["slope"], 4))
json.dump(out, open(f"{bd.OUT}/smooth.json", "w"), indent=1)
