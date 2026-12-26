"""The cut in the row, where the weak label changes. Line Q2272. Two pieces of a row; nothing is given across the cut, since the label forbids a tie there.
  1 from what pull on do the two partners at the cut tie to each other by themselves, set beside the pull that fits the trial's steps;
  2 all steps free, the cut's too, at that pull: does the cut close?
  3 what such a joint weighs for the W: the pieces are given a slightly different phase per spacing, and the energy per square of it is the W's coat.
Writes out/cut.json."""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
from multiprocessing import Pool                                                                              # noqa: E402

import numpy as np                                                                                            # noqa: E402

import sb_open as so                                                                                          # noqa: E402
import sb_row as sb                                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BEAT = 1.973269804e-16 / 3.5e-29                                              # GeV, at the widest voxel
WEAK = 0.652                                                                  # the W's coupling
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]


def answer(a, b, L, m=0.0):
    """How the traffic of the cut's two steps answers when each is moved off nought: two by two numbers. a, b: the steps inside one piece, and in the other"""
    S, T, w = sb.waves(L)
    n, h, M = len(a) + 1, 1e-4, np.zeros((2, 2))
    for which in (0, 1):
        A, B = np.concatenate([a, [0.0], a]), np.concatenate([b, [0.0], b])
        (A if which == 0 else B)[n - 1] = h
        r = sb.levels(S, T, w, A, B, m)
        M[:, which] = r[1][n - 1] / h, r[2][n - 1] / h
    return M


def settle(n, f, m=0.0, L=16):
    """One piece at rest by itself at f times the pull that fits: strong steps, weak steps"""
    U0, a0, _, _ = so.fit(m)
    start = np.concatenate([np.full(n - 1, sb.A), np.full(n - 1, sb.B)])
    E, x, g = sb.downhill(n, f * U0, a0, sb.waves(L), start, m=m)
    return x.reshape(2, -1), E


def sets_in(job):
    """The pull, over the one that fits, times the answer of the cut's two steps taken together: over one, the partners tie to each other"""
    n, f, L, m = job
    U0, _, _, _ = so.fit(m)
    (a, b), _ = settle(n, f, m)
    M = answer(a, b, L, m)
    v, V = np.linalg.eigh((M + M.T) / 2)
    return dict(n=n, pull=f, grid=L, own=m, gain=float(f * U0 * v[-1]), mix=[float(x) for x in V[:, -1]], strong_alone=float(f * U0 * M[0, 0]), weak_alone=float(f * U0 * M[1, 1]))


def closes(job):
    """All steps free from a random start, the cut's with nothing given"""
    n, f, seed = job
    U0, a0, _, _ = so.fit()
    given = np.full(2 * n - 1, a0)
    given[n - 1] = 0.0
    grid = sb.waves(16)
    rng = np.random.default_rng(seed)
    E, x, g = sb.downhill(2 * n, f * U0, given, grid, rng.uniform(-1, 1, 2 * (2 * n - 1)))
    z = x.reshape(2, -1)
    held = x.copy().reshape(2, -1)
    piece = settle(n, f)[1]                                                   # the same row with the cut held open
    return dict(n=n, pull=f, seed=seed, energy=E, open_cut=2 * piece, cut=[float(z[0, n - 1]), float(z[1, n - 1])], slope=g, steps=[float(v) for v in held.ravel()],
                **so.look(x, 2 * n))


def coat(job):
    """Energy of the row when one piece is given a phase step th per voxel against the other, over th^2/2; square root of it, in beats"""
    tie, L, n = job
    k = 2 * np.pi * (np.arange(L) + 0.5) / L
    pts = [(x, y, z, 1.0 if y == z else 2.0) for x in k for i, y in enumerate(k[:L // 2]) for z in k[:i + 1]]

    def table(x, y, z, th, t):
        H = np.zeros((4 * 2 * n, 4 * 2 * n), complex)
        for p in range(2 * n):
            q = (x + th if p < n else x, y, z)
            K = sum(np.sin(v) * m for v, m in zip(q, SIG))
            T = sb.TIE * sum(1 - np.cos(v) for v in q)
            i = 4 * p
            H[i:i + 2, i:i + 2], H[i + 2:i + 4, i + 2:i + 4] = K, -K
            H[i:i + 2, i + 2:i + 4] = H[i + 2:i + 4, i:i + 2] = T * np.eye(2)
            if p + 1 < 2 * n:
                a, b = (t, 0.0) if p == n - 1 else (sb.A, sb.B)
                j = i + 4
                H[i:i + 2, j + 2:j + 4] = H[j + 2:j + 4, i:i + 2] = -a * np.eye(2)
                H[i + 2:i + 4, j:j + 2] = H[j:j + 2, i + 2:i + 4] = -b * np.eye(2)
        return H
    th, E = 0.05, {}
    norm = sum(p[3] for p in pts)
    for s, t in ((0.0, tie), (th, tie), (0.0, 0.0), (th, 0.0)):
        H = np.array([table(x, y, z, s, t) for x, y, z, _ in pts])
        e = np.linalg.eigvalsh(H)
        E[s, t] = float((np.where(e < 0, e, 0).sum(axis=1) * np.array([p[3] for p in pts])).sum() / norm)
    stiff = 2 * ((E[th, tie] - E[0.0, tie]) - (E[th, 0.0] - E[0.0, 0.0])) / th**2
    return tie, L, n, float(np.sqrt(max(stiff, 0)))


def main():
    out = {}
    with Pool(4) as p:
        for m, last in ((0.0, 1.04), (-0.7, 1.08)):
            fs = np.linspace(0.99, last, 8)
            r = p.map(sets_in, [(14, float(f), 16, m) for f in fs] + [(14, 1.01, 24, m), (14, 1.01, 32, m), (20, 1.01, 16, m)], chunksize=1)
            g = np.array([x["gain"] for x in r[:8]])
            at = float(np.interp(1, g, fs)) if g.max() > 1 else None
            out[f"sets in, own tie {m}"] = dict(rows=r, closes_at=at)
            print(f"own tie {m:+.1f}: the arrow comes at x{so.fit(m)[3] / so.fit(m)[0]:.4f} of the pull that fits, the cut closes at x{at if at is None else round(at, 4)}")
            for x in r:
                print(f"   pull x{x['pull']:.3f}, {x['n']} places a side, grid {x['grid']}: loop gain of the cut's two steps together {x['gain']:.4f} (mix {x['mix'][0]:+.2f}, {x['mix'][1]:+.2f}); "
                      f"alone {x['strong_alone']:.3f}, {x['weak_alone']:.3f}")
        r = p.map(closes, [(14, f, s) for f in (1.0, 1.01, 1.02, 1.04) for s in range(20)], chunksize=1)
        out["free"] = r
        for f in (1.0, 1.01, 1.02, 1.04):
            sel = sorted([x for x in r if x["pull"] == f], key=lambda x: x["energy"])
            for x in sel[:1] + [y for y in sel[1:] if y["energy"] - sel[0]["energy"] > 2e-7][:2]:
                c = sum(abs(y["energy"] - x["energy"]) < 2e-7 for y in sel)
                way = "".join("+" if v > 1e-3 else "-" if v < -1e-3 else "0" for v in x["arrow"])
                print(f"pull x{f}: {c} of {len(sel)} starts, {x['energy'] - sel[0]['energy']:.6f} up: arrow {way}, step at the cut {x['cut'][0]:+.4f} {x['cut'][1]:+.4f}; "
                      f"closing it gains {x['open_cut'] - x['energy']:.6f} beats; least levels at rest {x['least']:.2e}, {x['second']:.2e}")
        r = p.map(coat, [(t, 12, n) for n in (3, 5) for t in (0.05, 0.1, 0.2, 0.4, sb.A)] + [(sb.A, 16, 3)], chunksize=1)
        out["coat"] = r
        for t, L, n, f in r:
            print(f"tie at the cut {t:.3f} beats, {n} places a side, grid {L}: coat {f:.4f} beats, so the W weighs {WEAK / 2 * f * BEAT:.2e} GeV")
    json.dump(out, open(os.path.join(HERE, "out", "cut.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
