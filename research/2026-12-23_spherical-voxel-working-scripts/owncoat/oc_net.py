"""Loads that turn a voxel (t), loads that do not (p) and turns without a load (s) on the endless four-port net, by averages (Q764, Q766, Q767, Q768, Q771).

Usage: oc_net.py <folder for the output>

A load that turns has two halves, a bare twist has one. In the lowest state by averages every half either runs over the net or sits in a pair on its voxel. A pair of a half
of the ground kind and the bare twist is the coat. With |g| the size of the sum over the four ports of a wave's phases, and x the strength of the pairing against the running,
    D(x) = <g^2/sqrt(g^2+x^2)>/4   how well either partner still runs, per contact, and   P(x) = <x/sqrt(g^2+x^2)>   how firmly they are paired; F = D(0).
The strength of the coat is P^2: 1 is the most a load that sits on half the voxels can have in one common wave.
Energies are per contact, strengths in units of t."""
import json, math, os, sys
import numpy as np
from scipy.optimize import brentq, minimize_scalar, minimize


def spread(points=240):
    """|g| for four steps of length one in a plane, each in a direction by chance: two pairs of steps, 2cos(a) and 2cos(b) long, at an angle between them. Middle points of a grid."""
    q = (np.arange(points) + 0.5) / points
    a, b = 2 * np.cos(math.pi / 2 * q)[:, None, None], 2 * np.cos(math.pi / 2 * q)[None, :, None]
    c = np.cos(math.pi * q)[None, None, :]
    g2 = (a * a + b * b + 2 * a * b * c).ravel()
    h, e = np.histogram(np.sqrt(np.maximum(g2, 0)), bins=4000, range=(0, 4), weights=None)
    m = np.histogram(np.sqrt(np.maximum(g2, 0)), bins=4000, range=(0, 4), weights=np.sqrt(np.maximum(g2, 0)))[0]
    keep = h > 0
    return m[keep] / h[keep], h[keep] / h.sum()


G, W = spread()


def mean_inverse(terms=200000):
    """<1/|g|>, from the series pi/4 sum (4n+1) (C(2n,n)/4^n)^6, and the tail by its integral."""
    total, c = 0.0, 1.0
    for n in range(terms):
        total += (4 * n + 1) * c ** 6
        c *= (2 * n + 1) / (2 * n + 2)
    return math.pi / 4 * (total + 4 / math.pi ** 3 / (terms - 0.25))


def D(x):
    return float((W * G * G / np.sqrt(G * G + x * x)).sum() / 4)


def P(x):
    return float((W * x / np.sqrt(G * G + x * x)).sum())


F = D(0.0)
C1 = mean_inverse()


def one(x, p, s=0.0, N=1):
    """N kinds that share one turn, the mixed rule; s only for one kind."""
    d, q = D(x), P(x)
    return -((N - 1) * F + (d + F) / 2) - p * ((N - 1) * F * d + (d + F) * d / 2 + q * q / 2) - s * F * (d * d + q * q)


def simple(x, p, N):
    """The simple rule, one kind in the coat at most."""
    d, q = D(x), P(x)
    return -((N - 1) * F + (d + F) / 2) - p * F ** (2 * N - 2) * ((N - 0.5) * (d * d + q * q) + F * d / 2)


def simple_two(x, y, p):
    """The simple rule, two kinds: x pairs half of the first kind with the bare twist, y pairs the first kind's other half with half of the second kind."""
    d, q, e, r = D(x), P(x), D(y), P(y)
    A, B = d * d + q * q, e * e + r * r
    return -(d + 2 * e + F) / 2 - p / 2 * (A * B + 2 * A * e * F + B * F * d)


GRID = np.concatenate([[0], np.geomspace(1e-3, 300, 400)])


def lowest(f):
    """The lowest point of f(x) over all x from 0 up, and whether there is a second, separate low point."""
    v = np.array([f(x) for x in GRID])
    i = int(v.argmin())
    dips = [k for k in range(1, len(v) - 1) if v[k] < v[k - 1] and v[k] < v[k + 1]] + ([0] if v[0] < v[1] else [])
    if i == 0:
        return 0.0, float(v[0]), len(dips)
    lo, hi = GRID[i - 1], GRID[min(i + 1, len(GRID) - 1)]
    r = minimize_scalar(f, bounds=(lo, hi), method="bounded", options={"xatol": 1e-10})
    return float(r.x), float(r.fun), len(dips)


def onset(f, start=0.01, stop=1e3):
    """The smallest strength at which the lowest state has a coat, by halving; None if there is none up to `stop`."""
    has = lambda p: lowest(lambda x: f(x, p))[0] > 2e-3
    if not has(stop):
        return None
    lo, hi = start, stop
    while hi / lo > 1.0002:
        mid = math.sqrt(lo * hi)
        lo, hi = (lo, mid) if has(mid) else (mid, hi)
    return math.sqrt(lo * hi)


def bands(N, p, x, points=48):
    """All levels of the halves over the net in the state x (mixed rule): 2N halves of loads and the bare twist, two kinds of voxel. Returns the smallest and largest level of each half, and the levels at a place where |g| = 0."""
    d, q = D(x), P(x)
    T = np.full(2 * N + 1, 0.5 + p * d / 2)                                                      # how strongly each half runs; the bare twist's comes with the other sign
    T[-1] = -p * ((N - 1) * F + (d + F) / 2)
    pair = 2 * p * q                                                                              # four neighbors, p/2 each
    def levels(g):
        H = np.zeros((2 * (2 * N + 1),) * 2, complex)
        for i, w in enumerate(T):
            H[2 * i, 2 * i + 1] = -2j * w * g
            H[2 * i + 1, 2 * i] = 2j * w * np.conj(g)
        for v in range(2):
            H[v, 4 * N + v] += -2j * pair
            H[4 * N + v, v] += 2j * pair
        return np.linalg.eigvalsh(H)[2 * N + 1:]                                                  # the upper half; the lower one is its mirror image
    k = (np.arange(points) + 0.5) * 2 * math.pi / points
    a, b, c = np.meshgrid(k, k, k, indexing="ij")
    size = np.unique(np.round(abs(1 + np.exp(1j * a) + np.exp(1j * b) + np.exp(1j * c)).ravel(), 6))
    every = np.array([levels(g) for g in size[:: max(1, len(size) // 1500)]])
    nought = 1 + np.exp(1j * math.pi) + np.exp(0.7j) + np.exp(1j * (0.7 + math.pi))
    return {"running": T.tolist(), "pair": pair, "smallest over the net": every.min(0).tolist(), "largest over the net": every.max(0).tolist(), "where |g| = 0": levels(nought).tolist()}


def main(folder):
    out = {"F": F, "<1/|g|>": C1, "<1/|g|> on the grid": float((W / G).sum())}
    # one kind
    formula = 1 / (8 * C1 - 3 * F)
    rows = []
    for p in np.round(np.arange(0.0, 1.0001, 0.01), 2):
        x, e, dips = lowest(lambda x: one(x, p))
        rows.append([float(p), P(x) ** 2, e, dips])
    out["one kind"] = {"sets in, formula": formula, "sets in, found": onset(lambda x, p: one(x, p)), "p, strength of the coat, level, low points": rows,
                       "largest step of the strength": max(b[1] - a[1] for a, b in zip(rows, rows[1:])), "more than one low point anywhere": max(r[3] for r in rows) > 1}
    out["one kind, turns without a load"] = {"formula": 1 / (16 * F * C1 - 4 * F * F), "found": onset(lambda x, s: one(x, 0.0, s))}
    out["both"] = {"%g of p_c" % r: {"p": r * formula, "s that sets it in": brentq(lambda s: 1 + 3 * F * r * formula + 4 * F * F * s - 8 * C1 * r * formula - 16 * F * C1 * s, 0, 1)} for r in (0.25, 0.5, 0.75)}
    # several kinds
    out["mixed rule"] = {N: {"formula": (1 / (8 * C1 - (2 * N + 1) * F)) if 8 * C1 > (2 * N + 1) * F else None, "found": onset(lambda x, p: one(x, p, 0.0, N)),
                             "strength of the coat at p = 1": P(lowest(lambda x: one(x, 1.0, 0.0, N))[0]) ** 2} for N in range(1, 9)}
    out["mixed rule, eight kinds"] = {"8<1/|g|>": 8 * C1, "17F": 17 * F}
    out["simple rule"] = {N: {"formula": 1 / (F ** (2 * N - 2) * (16 * (N - 0.5) * C1 - (4 * N - 1) * F)), "found": onset(lambda x, p: simple(x, p, N))} for N in range(1, 9)}
    two = []
    for p in np.round(np.arange(0.2, 1.2001, 0.02), 2):
        best = min((minimize(lambda v: simple_two(math.exp(v[0]), math.exp(v[1]), p), start, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-13, "maxiter": 4000}) for start in ((-6, -6), (0, -6), (1, 0), (3, 3), (-6, 1))), key=lambda r: r.fun)
        x, y = (math.exp(v) for v in best.x)
        two.append([float(p), P(x) ** 2, P(y) ** 2, float(best.fun)])
    out["simple rule, two kinds"] = {"p, first pair, second pair, level": two, "first sets in": next(r[0] for r in two if r[1] > 1e-3), "second sets in": next((r[0] for r in two if r[2] > 1e-3), None)}
    # what is left
    x, e, _ = lowest(lambda x: one(x, 0.35, 0.0, 2))
    out["two kinds, mixed rule, p = 0.35"] = {"strength of the coat": P(x) ** 2, **bands(2, 0.35, x)}
    os.makedirs(folder, exist_ok=True)
    json.dump(out, open(os.path.join(folder, "net.json"), "w"), indent=1)
    return out


if __name__ == "__main__":
    o = main(sys.argv[1])
    for k, v in o.items():
        if isinstance(v, dict) and "p, strength of the coat, level, low points" in v:
            print(k, {a: b for a, b in v.items() if a[0] != "p"}, [r[:2] for r in v["p, strength of the coat, level, low points"][::10]])
        elif k == "simple rule, two kinds":
            print(k, v["first sets in"], v["second sets in"], v["p, first pair, second pair, level"][::5])
        else:
            print(k, v)
