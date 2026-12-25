"""Q2031 and Q2032. The same with one direction of room and time, where everything about a cell can be
written down exactly.

Usage: fl_two.py plain seed          (4,096 points strewn anyhow: Q2031)
       fl_two.py weighed seed        (64 points, foams weighed by the phase's own noise, and beside them
                                      foams strewn anyhow: Q2032)

FAULT in "weighed", found by an independent check on 25 December: a small step puts a point beside ANOTHER
point drawn anew, with no factor to make up for it. Use fl_two_fair.py. Kept as it ran.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.spatial import Delaunay

HERE = Path(__file__).resolve().parent


def foam(pts, L, M=3.5):
    """Ties (area over gap) between the flashes, and the corners of each triangle."""
    N = len(pts)
    P, T = [pts], [np.arange(N)]
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            if a or b:
                p = pts + L * np.array([a, b])
                ok = np.all((p > -M) & (p < L + M), axis=1)
                P.append(p[ok])
                T.append(np.nonzero(ok)[0])
    P, T = np.vstack(P), np.concatenate(T)
    s = Delaunay(P).simplices
    X = P[s]
    b, c = X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]
    D = 2 * (b[:, 0] * c[:, 1] - b[:, 1] * c[:, 0])
    turn = D < 0
    s[turn], X[turn] = s[turn][:, [0, 2, 1]], X[turn][:, [0, 2, 1]]
    b, c = X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]
    D = 2 * (b[:, 0] * c[:, 1] - b[:, 1] * c[:, 0])
    b2, c2 = (b * b).sum(1), (c * c).sum(1)
    cc = X[:, 0] + np.stack([(c[:, 1] * b2 - b[:, 1] * c2) / D, (b[:, 0] * c2 - c[:, 0] * b2) / D], 1)
    keep = np.all((cc >= 0) & (cc < L), axis=1)
    s, X, cc, D = s[keep], X[keep], cc[keep], D[keep]
    assert np.linalg.norm(cc - X[:, 0], axis=1).max() < M
    ij, w = [], []
    for k in range(3):
        i, j = (k + 1) % 3, (k + 2) % 3
        u, v = X[:, i] - X[:, k], X[:, j] - X[:, k]
        ij.append(np.stack([T[s[:, i]], T[s[:, j]]], 1))
        w.append(0.5 * (u * v).sum(1) / (0.5 * D))                      # half the cotangent of the far corner
    return np.vstack(ij), np.concatenate(w), s, X, cc, T, D


def table(ij, w, N):
    i, j = ij.T
    return coo_matrix((np.concatenate([-w, -w, w, w]), (np.concatenate([i, j, i, j]), np.concatenate([j, i, i, j]))), (N, N)).tocsc()


def cells(X, cc, s, T, waves, N):
    """The waves' means over each cell, exactly: each triangle gives each of its corners a kite, cut in two
    three-cornered pieces with signs, and the sum over a kite's rim is written down."""
    out = np.empty((N, len(waves)), complex)
    rims = []
    for a in range(3):
        b, c = (a + 1) % 3, (a + 2) % 3
        x, mb, mc = X[:, a], 0.5 * (X[:, a] + X[:, b]), 0.5 * (X[:, a] + X[:, c])
        # rim of the whole cell only: from the middle of a side to the ball's center to the middle of the next
        for p, r in ((mb, cc), (cc, mc)):
            rims.append((T[s[:, a]], r - p, 0.5 * (p + r)))
    who, e, m = (np.concatenate(x) for x in zip(*rims))
    # cells that lie across the box's rim need no care, since the waves fit the box
    for c, v in enumerate(waves):
        y = (v[0] * e[:, 1] - v[1] * e[:, 0]) / (v @ v) * np.sinc((e @ v) / 2 / np.pi)
        arg = m @ v
        out[:, c] = np.bincount(who, y * np.sin(arg), N) + 1j * np.bincount(who, y * np.cos(arg), N)
    return out


def noise(pts, L, waves):
    N = len(pts)
    ij, w, s, X, cc, T, _ = foam(pts, L)
    lap = table(ij, w, N)
    F = cells(X, cc, s, T, waves, N)
    tiny = np.abs(F.sum(0)).max()
    solve = splu((lap[1:, 1:]).tocsc())
    G = np.zeros_like(F)
    G[1:] = solve.solve(F[1:].real) + 1j * solve.solve(F[1:].imag)
    G -= G.mean(0)
    return np.einsum("ic,ic->c", F.conj(), G).real / L**2, tiny


if __name__ == "__main__":
    kind, seed = sys.argv[1], int(sys.argv[2])
    rng = np.random.default_rng(seed)
    t0 = time.time()
    d = np.pi / 4                                                       # spacing at a moment: 4 / pi cells for each unit of room
    if kind == "plain":
        L = 64
        q = 2 * np.pi / L
        top = 500
        out = {"d": d, "R": [], "C": {}}
        pts = rng.random((L * L, 2)) * L
        # R along many directions
        ns = []
        for size in np.geomspace(2, 160, 26):
            for th in rng.uniform(0, 2 * np.pi, 6):
                n = np.round(size * np.array([np.cos(th), np.sin(th)]))
                if n.any():
                    ns.append(n)
        ns = np.array(ns)
        S, tiny = noise(pts, L, q * ns)
        k = q * np.linalg.norm(ns, axis=1)
        out["R"] = np.stack([k * d, k * k * S], 1).tolist()
        # from one moment to a later one
        for nk in (4, 8, 26):
            for time_first in (0, 1):
                m = np.arange(-top, top + 1)
                n = np.stack([m, np.full_like(m, nk)], 1)[:, ::1 if time_first else -1]
                S, _ = noise(pts, L, q * n)
                k = q * nk
                t = np.arange(0, 6.01, 0.25) * d
                D = np.array([(S * np.cos(q * m * x)).sum() / L for x in t])
                C0 = np.array([(np.exp(-k * x) + np.exp(-k * (L - x))) / (1 - np.exp(-k * L)) / 2 / k for x in t])
                out["C"].setdefault(str(nk), []).append((D / C0).tolist())
        print(f"{len(pts)} points, sum of the cells' means {tiny:.0e}, {time.time() - t0:.0f} s")
        (HERE / f"fl_two_plain_{seed}.json").write_text(json.dumps(out) + "\n")
        for nk, v in out["C"].items():
            print(f"   a wave of {q * int(nk) * d:.2f} per spacing: noise over the smooth vacuum's at 0, 0.5, 1, 1.5, 2, 3, 4 beat times",
                  np.round(np.array(v)[:, [0, 2, 4, 6, 8, 12, 16]], 4).tolist())
    else:
        L, N = 8, 64
        q = 2 * np.pi / L
        ns = np.array([(a, b) for a in range(0, 15) for b in range(0, 15) if 0 < a * a + b * b <= 200])
        k = q * np.linalg.norm(ns, axis=1)

        def weight(p):
            ij, w, *_ = foam(p, L)
            return -0.5 * np.linalg.slogdet(table(ij, w, N).toarray()[1:, 1:])[1]

        pts = rng.random((N, 2)) * L
        now = weight(pts)
        level, plain, heavy, took, tried = [], [], [], 0, 0
        turn = 0
        while time.time() - t0 < 80:
            for _ in range(N):
                p = pts.copy()
                p[rng.integers(N)] = rng.random(2) * L if rng.random() < 0.5 else (p[rng.integers(N)] + rng.normal(size=2) * 0.3) % L
                try:
                    new = weight(p)
                except AssertionError:                                  # an empty ball wider than the rim: hardly ever
                    new = -np.inf
                tried += 1
                if np.log(rng.random()) < new - now:
                    pts, now, took = p, new, took + 1
            turn += 1
            level.append(now)
            if turn > 15:
                heavy.append(k * k * noise(pts, L, q * ns)[0])
                plain.append(k * k * noise(rng.random((N, 2)) * L, L, q * ns)[0])
        print(f"{turn} rounds, {took / tried:.2f} taken; level at the start {level[0]:.1f}, later {np.mean(level[15:]):.1f} +- {np.std(level[15:]):.1f}; {time.time() - t0:.0f} s")
        (HERE / f"fl_two_weighed_{seed}.json").write_text(json.dumps(dict(k=k.tolist(), heavy=np.mean(heavy, 0).tolist(), plain=np.mean(plain, 0).tolist(), rounds=len(heavy))) + "\n")
