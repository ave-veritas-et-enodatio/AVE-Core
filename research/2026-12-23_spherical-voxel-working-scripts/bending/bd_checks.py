"""Added after an independent check: two checks that had been run by hand and not saved.

solid   the solid with 120 corners in the bent space: every wall, gap, seam and face of it has a closed formula, by its symmetry
ticks   the formula for ticks in bd_ticks.py against a chain of ticks worked by itself: two waves, tied by a slow change that goes to and fro. The cost of
        the change comes from the whole chain's own matrix, with no sum over rates
Writes out/checks.json."""
import itertools
import json
import os

import bd_lib as bd
import numpy as np
from bd_ticks import cost, smooth


def solid():
    g = (1 + np.sqrt(5)) / 2
    pts = [s * e for e in np.eye(4) for s in (1, -1)] + [np.array(s) / 2 for s in itertools.product((1, -1), repeat=4)]
    even = [p for p in itertools.permutations(range(4)) if round(np.linalg.det(np.eye(4)[list(p)])) == 1]
    for s in itertools.product((1, -1), repeat=3):
        v = np.array([s[0] * g, s[1], s[2] / g, 0]) / 2
        pts += [v[list(p)] for p in even]
    f = bd.Bent(np.array(pts))
    u = 1 / bd.side_of(120)
    edge = 2 * np.arcsin(1 / (np.sqrt(2) * g ** 2) / 2)                      # the dual's edge: its corners lie sqrt(2)/g^2 apart on a ball of radius 2
    corner = 2 * np.arcsin(np.cos(np.pi / 5) / np.cos(edge / 2))             # a wall is a pentagon of straightest lines
    turn = np.arccos(np.cos(np.pi / 5) / (1 + np.cos(np.pi / 5)))            # a face is a triangle with three sides of 36 degrees
    want = dict(gap=np.pi / 5 * u, area=(5 * corner - 3 * np.pi) * u * u, seam=edge * u, face=(3 * turn - np.pi) * u * u)
    off = {k: float(np.abs(getattr(f, k) / v - 1).max()) for k, v in want.items()}
    print(f"solid with 120 corners: {f.ne} contacts, {f.nf} seams, {f.nt} blocks (720, 1200, 600); largest miss against closed formulas", {k: f"{v:.1e}" for k, v in off.items()})
    return dict(counts=[f.ne, f.nf, f.nt], largest_miss=off)


def chain(w, A, B, T, N, k):
    """the change goes as cos(o t); half of ln det of the chain's matrix, to second order in it, for a tick; returned as the sum over rates counts it"""
    m, o = len(w), 2 * np.pi * k / (N * T)
    step = np.eye(N, k=1) - np.eye(N)
    step[-1, 0] = 1                                                          # the chain is closed
    D = np.kron(step, np.eye(m)) / T                                         # from ticks to the half ticks between them
    Q0 = T * (D.T @ D + np.kron(np.eye(N), np.diag(w ** 2)))
    h_half, h = np.cos(o * T * (np.arange(N) + 0.5)), np.cos(o * T * np.arange(N))
    Q1 = T * (-D.T @ np.kron(np.diag(h_half), A) @ D + np.kron(np.diag(h), w[:, None] * B * w))
    X = np.linalg.solve(Q0, Q1)
    return (2 if k else 1) * -0.25 * np.trace(X @ X) / (N * T)               # twice, since a cosine is half a wave there and half a wave back


def ticks():
    rng, rows = np.random.default_rng(5), []
    for T in (0.25, 0.5, 1.0, 2.0):
        w = np.array([0.8, 1.7])
        A, B = (0.5 * (a + a.T) for a in rng.standard_normal((2, 2, 2)))
        N = int(120 / T)
        o = np.array([2 * np.pi * k / (N * T) for k in range(4)])
        f = np.array([chain(w, A, B, T, N, k) for k in range(4)])
        by_chain = 2 * np.polyfit(o ** 2, f, 3)[-2]                          # twice the part that goes with the square of the rate
        by_formula = cost(w, A, B, T, points=4 * N)
        rows.append(dict(tick=T, chain=float(by_chain), formula=float(by_formula), smooth_time=float(smooth(w, A, B))))
        print(f"tick {T}: by the chain {by_chain:.6f}, by the formula {by_formula:.6f}, in smooth time {rows[-1]['smooth_time']:.6f}")
    return rows


if __name__ == "__main__":
    json.dump(dict(solid=solid(), ticks=ticks()), open(os.path.join(bd.OUT, "checks.json"), "w"), indent=1)
