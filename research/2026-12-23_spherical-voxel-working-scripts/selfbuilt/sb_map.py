"""How much has to be given? Not among the lines fixed in advance. An endless row, plain-number steps, own tie at nought: for a given plain step and a pull so many
times over its own threshold, does the arrow lie lowest, or pairs, or neither? Then, with steps that may carry a phase, the values of a place's own tie at which the
arrow still wins. Patterns that repeat after 1 or 2 places (sb_rivals.py found nothing lower with 3 or 4).
Writes out/map.json."""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
from multiprocessing import Pool                                                                              # noqa: E402

import numpy as np                                                                                            # noqa: E402
from scipy.optimize import brentq, minimize                                                                   # noqa: E402

import sb_rivals as rv                                                                                        # noqa: E402
import sb_row as sb                                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
Q = 2 * np.pi * (np.arange(rv.PLACES) + 0.5) / rv.PLACES


def plain_row(given, U, S, T, w):
    """The even row without arrow or phase: its plain sum"""
    def miss(s):
        re = T[:, None] - s * np.cos(Q)
        return s - 2 * given - U * 2 * float(w @ (-re * np.cos(Q) / np.sqrt(S[:, None] + re**2)).mean(axis=1))
    return brentq(miss, 0, 20)


def threshold(given, S, T, w, m=0.0):
    """The pull at which the arrow's loop gain comes to one, the plain row settled at that same pull"""
    def gain(U):
        s = plain_row(given, U, S, T + m, w)
        re = T[:, None] + m - s * np.cos(Q)
        return 2 * U * float(w @ (np.sin(Q)**2 / np.sqrt(S[:, None] + re**2)).mean(axis=1)) - 1
    return brentq(gain, 0.2, 4)


def sort(x):
    """What a row that repeats after two places is: strong and weak in turn, or an arrow, or plain"""
    a, b = np.abs(np.array(x).reshape(2, 2))
    if abs(a.sum() - 2 * a[0]) + abs(b.sum() - 2 * b[0]) > 1e-3:
        return "pairs"
    return "arrow" if abs(a[0] - b[0]) > 1e-3 else "plain"


def lowest(job):
    given, over, seeds, L = job
    S, T, w = sb.waves(L)
    U = over * threshold(given, S, T, w)
    best = None
    for s in range(seeds):
        rng = np.random.default_rng(s)
        x = rng.uniform(-1, 1, 4) * max(1, over**2)
        r = minimize(rv.energy, x, args=(2, False, U, given, S, T, w), jac=True, method="L-BFGS-B", options=dict(maxiter=800, ftol=1e-15, gtol=1e-9))
        if best is None or r.fun < best[0] - 1e-9:
            best = (float(r.fun), [float(v) for v in r.x])
    kind = sort(best[1])
    return dict(given=given, over=over, pull=U, kind=kind, steps=best[1], energy=best[0])


def joined(job):
    """The trial's pull and given step, the walls' grip (both what they carry and what they tie) weakened to a share"""
    share, seeds, L = job
    S, T, w = sb.waves(L)
    U, a0, *_ = rv.fitted(0.0)
    f = lambda x: rv.energy(x, 2, False, U, a0, S * share**2 + 1e-14, T * share, w)                           # noqa: E731
    best = {}
    starts = [np.random.default_rng(s).uniform(-1.5, 2.5, 4) for s in range(seeds)] + [np.array([2.4, 0.4, 2.4, 0.4]), np.array([sb.A, sb.A, sb.B, sb.B])]
    for x in starts:
        r = minimize(f, x, jac=True, method="L-BFGS-B", options=dict(maxiter=800, ftol=1e-15, gtol=1e-9))
        k = sort(r.x)
        if k not in best or r.fun < best[k][0]:
            best[k] = (float(r.fun), [float(v) for v in r.x])
    first = min(best, key=lambda k: best[k][0])
    return dict(share=share, kind=first, steps=best[first][1], others={k: v[0] - best[first][0] for k, v in best.items()})


def window(job):
    m, seeds = job
    U, a0, arrow, phase, _ = rv.fitted(m)
    r = [rv.one((1, True, s, U, a0, 16, m)) for s in range(1, seeds + 1)]
    x = np.array(min(r, key=lambda y: y["energy"])["steps"])
    return m, arrow, phase, bool(abs(abs(x[0]) - abs(x[1])) > 1e-3)


def main():
    out = {}
    jobs = [(g, o, 10, 16) for g in (0.02, 0.05, 0.1, 0.15, 0.2, 0.2654, 0.35) for o in (1.01, 1.03, 1.1, 1.2, 1.4, 1.7, 2.0)]
    with Pool(4) as p:
        r = p.map(lowest, jobs, chunksize=1)
        out["given"] = r
        for g in sorted({x["given"] for x in r}):
            row = [x for x in r if x["given"] == g]
            print(f"given {g:.3f} (arrow from {row[0]['pull'] / row[0]['over']:.3f}): " + "; ".join(f"x{x['over']}: {x['kind']}" for x in row))
        r = p.map(joined, [(round(float(v), 3), 8, 16) for v in np.arange(0, 1.501, 0.05)], chunksize=1)
        out["joined"] = r
        print("\nwalls' grip against the net's own, the trial's pull and given step:")
        for x in r:
            print(f"  {x['share']:.2f}: {x['kind']}, steps " + " ".join(f"{v:.2f}" for v in x["steps"]) + ("; " + ", ".join(f"{k} {v:.4f} beat a place higher" for k, v in x["others"].items() if v) if len(x["others"]) > 1 else ""))
        S, T, w = sb.waves(24)
        U, a0, *_ = rv.fitted(0.0)

        def over(share):                                                      # the arrow's loop gain on the settled plain row, less one
            s = plain_row(a0, U, S * share**2, T * share, w)
            re = T[:, None] * share - s * np.cos(Q)
            return 2 * U * float(w @ (np.sin(Q)**2 / np.sqrt(S[:, None] * share**2 + re**2)).mean(axis=1)) - 1
        out["arrow gone over a grip of"] = brentq(over, 0.9, 1.2)
        print(f"  the arrow is gone over a grip of {out['arrow gone over a grip of']:.4f}")
        ms = [round(float(v), 3) for v in np.arange(-0.88, 0.881, 0.04)]
        r = p.map(window, [(m, 4) for m in ms])
        out["own tie, steps with a phase"] = r
        print("\nsteps with a phase: the arrow lies lowest for a place's own tie at", [m for m, _, _, yes in r if yes], "\n  not at", [m for m, _, _, yes in r if not yes])
        fine = p.map(window, [(round(float(v), 3), 4) for v in np.arange(-0.60, -0.50, 0.01)])
        out["own tie, finer"] = fine
        print("  finer:", [(m, yes) for m, _, _, yes in fine])
    json.dump(out, open(os.path.join(HERE, "out", "map.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
