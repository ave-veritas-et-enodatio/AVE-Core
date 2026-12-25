"""The barrier's data sheet from measured numbers, and where along the barrier an electron's rest energy sits. Added after the lines were fixed.

Data sheet: isolation in dB is 20 log of 174.1 GeV over a weight; the rest is read off the weight's own behavior.
Energy: two rows whose outer ends carry the left and the right half, joined at the inner ends by the coat with strength c. The two unseen waves at the
inner ends are taken out by hand (one place less for the hand that would sit there). The lightest wave of the whole has the electron's weight m. What
each kind of part holds of m in that wave is its own expectation value, and must agree with (part) dm/d(part), since m is the level itself.
Filled levels: how far under nought all of them lie for a voxel and its gap, 24 kinds, as in ../openlanes/ol_ledger.py.
Writes out/sheet.json."""
import json, math, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
from br_loads import inside                                  # noqa: E402
from br_mix import NAMES, nature                             # noqa: E402
from oh_load import B, at, endless                           # noqa: E402

HBARC, SPACING, COAT, HBAR, YEAR = 1.973269804e-16, 3.5e-29, 174.104, 6.582119569e-25, 3.15576e7      # GeV m, m, GeV, GeV s, s
WEIGHT = {"electron": 5.1099895e-4, "muon": .1056583755, "tau": 1.77693}
db = lambda x: 20 * math.log10(x)


def sheet():
    v, _ = nature()
    level = HBARC / SPACING
    hop = level / (4 * 1.232 / 3)
    m, w = WEIGHT["electron"], WEIGHT["electron"] / HBAR
    return {"isolation at the voxel's level, dB": {k: -db(v[k]) for k in NAMES[:9]}, "their mean": -sum(db(v[k]) for k in NAMES[:9]) / 9,
            "isolation at rest, dB": {k: db(COAT / x) for k, x in WEIGHT.items()}, "voxel's level, GeV": level, "one hop, GeV": hop,
            "electron's weight under one hop, dB": db(hop / m), "of it the coat's own smallness": db(hop / COAT), "of it the barrier": db(COAT / m),
            "a stray capacitance's leak would grow from the muon at rest to 125.2 GeV by": 125.2 / WEIGHT["muon"], "swings between the halves a second": 2 * w / (2 * math.pi),
            "loss tangent, at most, from a life of 6.6e28 years": 1 / (w * 6.6e28 * YEAR), "share of each half at its inner end, if both have the same": math.exp(-12.739)}


def rows(N, a, b, c, d):
    """The matrix from the right-handed waves to the left-handed ones, in parts that sum to it. `a` favored steps, `b` the others, `d` a miss."""
    Q, E = np.arange(N), N + np.arange(N - 1)                # left-handed places: N of the left half's row, N - 1 of the right half's
    q, e = np.arange(N - 1), N - 1 + np.arange(N)            # right-handed ones
    P = {k: np.zeros((2 * N - 1,) * 2) for k in ("strong steps", "weak steps", "miss of the balance", "the coat's joint")}
    # a left half x on Q has x* M = 0:  a x[n+1] + b x[n-1] = d x[n] at each right-handed place n; a right half likewise on e from the other side
    for n in range(N - 1):
        P["strong steps"][Q[n + 1], q[n]], P["miss of the balance"][Q[n], q[n]] = a, -d
        P["strong steps"][E[n], e[n + 1]], P["miss of the balance"][E[n], e[n]] = a, -d
        if n:
            P["weak steps"][Q[n - 1], q[n]], P["weak steps"][E[n], e[n - 1]] = b, b
    P["the coat's joint"][Q[-1], e[-1]] = c
    return P


def ledger(N, a, b, c, d):
    light = lambda *x: 1 / np.linalg.norm(np.linalg.inv(sum(rows(N, *x).values())), 2)
    P, m = rows(N, a, b, c, d), light(a, b, c, d)
    u, s, vh = np.linalg.svd(sum(P.values()))
    x, y = u[:, -1], vh[-1]
    if x @ sum(P.values()) @ y < 0:
        y = -y
    h, turn = 1e-6, {}
    for i, k in enumerate(("strong steps", "weak steps", "the coat's joint", "miss of the balance")):
        up, down = ([z * (1 + t * h) if j == i else z for j, z in enumerate((a, b, c, d))] for t in (1, -1))
        turn[k] = float((light(*up) - light(*down)) / (2 * h) / m)
    return {"weight in hops": float(m), "loss from the coat, nepers": -math.log(m / c), "held by each kind of part, in weights": {k: float(x @ p @ y / m) for k, p in P.items()},
            "the same from the change of the weight": turn, "share of the left half at its inner end": float(x[N - 1] ** 2 / (x[:N] @ x[:N])), "next level, hops": float(s[-2])}


def filled(more, r, tied, N):
    T, g, low = endless(2 * math.pi * (np.arange(12) + .5) / 12, **{k: x for k, x in inside(1., r, tied, more).items() if k != "j"}), (np.arange(8) + .5) / 8, []
    for k in np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ B:
        low.append(np.minimum(np.linalg.eigvalsh(at(T, k)), 0).sum(-1).mean())
    return {"24 kinds, both sides, hops": -float(np.mean(low)) * 24 * N, "GeV": -float(np.mean(low)) * 24 * N * HBARC / SPACING / (4 * tied / 3)}


if __name__ == "__main__":
    out = {"data sheet": sheet(), "filled levels under nought, for a voxel and its gap": {k: filled(*v) for k, v in {"trial": ("trial", 2.099, 1.293, 17.25), "wound": ("wound", 2.05, 1.232, 17.85), "plain": ("plain", 2.447, 1.236, 14.3), "ports": ("ports", 2.556, 1.52, 13.56)}.items()}}
    # double precision allows some 9 waves a row for all digits; the coat's joint is a thousandth of a hop here, in nature 3e-11
    for name, args in {"wound, balanced": (9, .9, -.9 / 2.05, 1e-3, 0.), "plain, balanced": (9, .9, .9 / 2.45, 1e-3, 0.), "plain, off by 0.22": (9, .9, .9 / 2.45, 1e-3, .22), "plain, off by 0.58": (9, .9, .9 / 2.45, 1e-3, .58)}.items():
        out[name] = ledger(*args)
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "out", "sheet.json"), "w"), indent=1)
