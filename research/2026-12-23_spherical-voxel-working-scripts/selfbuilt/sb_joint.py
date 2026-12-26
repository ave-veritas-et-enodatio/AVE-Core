"""What an electron weighs on rows that have settled by themselves. Added after an independent check of section 9UC on 2026-12-26: a row's isolation counts from one beat,
an electron's 110.6 dB count from the coat's 174 GeV. So the row is cut in two pieces, the coat joins them, and each light half reaches the joint only with its share at the
last place of its own piece. Taken as gone: the two partner waves at the joint, for which there is no way yet.
  1 the pieces settle by themselves, as in sb_cut.py; weight = joint times the share of the light wave at the last place. The trial's even steps beside them;
  2 the same from the levels of the whole joined row, for a joint strong enough to be seen by ordinary numbers, to test the formula and to see where the partners end up;
  3 how often the weight goes to nought as every place's own tie is moved;
  4 the least number of places a side: under it the electron asks for more pull than the cut stands before its two partners tie to each other.
Writes out/joint.json."""
import json
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
from multiprocessing import Pool                                                                              # noqa: E402

import numpy as np                                                                                            # noqa: E402

import sb_cut as cut                                                                                          # noqa: E402
import sb_row as sb                                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
COAT, ELECTRON = 174.1e3, 0.51099895                                          # MeV
SIDES = (9, 11, 13, 15, 17)


def light(a, b, own=0.0):
    """The left wave of level nought of one piece at rest, from its first place on, summed place by place: strong step a, weak step b. Without an own tie it needs an odd number of places"""
    p = [1.0]
    for n in range(len(a)):
        p.append((own * p[n] - (b[n - 1] * p[n - 1] if n else 0.0)) / a[n])
    p = np.array(p)
    return p / np.sqrt((p**2).sum())


def one(job):
    n, f = job
    (a, b), E = cut.settle(n, f, L=24) if f else ((np.full(n - 1, sb.A), np.full(n - 1, sb.B)), None)
    p = light(a, b)
    return dict(places=n, pull=f, weight=float(COAT * p[-1]**2), partner=float(p[0]**2), arrow=float(a[n // 2] - b[n // 2]), steps=[[float(x) for x in a], [float(x) for x in b]])


def joined(a, b, joint):
    """Levels at rest of two pieces, the second the first one's mirror image, with the coat's step from the last place of the one to the first of the other"""
    n = len(a) + 1
    W = np.zeros((2 * n, 2 * n))
    i = np.arange(n - 1)
    W[i, i + 1] = -np.asarray(a)
    W[i + 1, i] = -np.asarray(b)
    W[n + i, n + i + 1] = -np.asarray(a)[::-1]
    W[n + i + 1, n + i] = -np.asarray(b)[::-1]
    W[n - 1, n] = W[n, n - 1] = joint                                         # the coat ties left to right both ways
    return np.sort(np.linalg.svd(W, compute_uv=False))


def main():
    out = {}
    with Pool(4) as p:
        r = p.map(one, [(n, f) for n in SIDES for f in (0, 0.985, 0.99, 0.995, 1.0, 1.005, 1.01, 1.015, 1.018, 1.025, 1.035)], chunksize=1)
        fs = sorted({round(float(f), 5) for f in np.concatenate([np.arange(0.97, 1.041, 0.002), np.arange(0.980, 0.9901, 0.0005)])})
        curve = p.map(one, [(15, f) for f in fs], chunksize=1)
        g = p.map(cut.sets_in, [(n, f, 16, 0.0) for n in SIDES for f in (1.016, 1.021)], chunksize=1)
    out["rows"], out["curve"] = r, [[x["pull"], sb.dB(COAT / x["weight"]), x["arrow"]] for x in curve]
    print("weight of an electron in MeV, coat of 174.1 GeV at the joint between two pieces, and dB under the coat; the electron has 0.511 and 110.6")
    for n in SIDES:
        for x in [y for y in r if y["places"] == n]:
            name = "the trial's even steps" if not x["pull"] else f"settled, pull x{x['pull']:.3f}  "
            print(f"  {n} places a side, {name}: {x['weight']:10.4g} MeV, {sb.dB(COAT / x['weight']):6.1f} dB; a partner has {x['partner']:.3f} of itself at the joint")
    out["pull that fits an electron"] = {}
    for n in SIDES:
        s = [(x["pull"], sb.dB(COAT / x["weight"])) for x in r if x["places"] == n and x["pull"]]
        f = float(np.interp(sb.dB(COAT / ELECTRON), [y[1] for y in s], [y[0] for y in s]))
        two = [x["gain"] for x in g if x["n"] == n]
        shut = float(1.016 + 0.005 * (1 - two[0]) / (two[1] - two[0]))
        out["pull that fits an electron"][n] = dict(electron=f, cut_closes=shut)
        print(f"  with {n} places a side the electron's weight asks for {f:.4f} of the pull that fits the trial's steps; the cut closes at {shut:.4f}")
    print("the formula against the whole joined row, joint 1e-3 beats")
    out["whole"] = []
    for n in (5, 7, 9):
        (a, b), _ = cut.settle(n, 1.0, L=24)
        p, s = light(a, b), joined(a, b, 1e-3)
        out["whole"].append(dict(places=n, formula=float(1e-3 * p[-1]**2), levels=[float(v) for v in s[:3]]))
        print(f"  {n} places a side: {1e-3 * p[-1]**2:.6e} by the formula, least levels {s[0]:.6e}, {s[1]:.6e} (a partner's share by the formula {1e-3 * p[0]**2:.6e}), {s[2]:.3f}")
    (a, b), _ = cut.settle(15, 1.0, L=24)
    own = np.linspace(-1, 1, 200001)
    p0, p1 = np.ones_like(own), own / a[0]
    for n in range(1, 14):
        p0, p1 = p1, (own * p1 - b[n - 1] * p0) / a[n]
    out["noughts"] = int((np.sign(p1[1:]) != np.sign(p1[:-1])).sum())
    z = own[:-1][np.sign(p1[1:]) != np.sign(p1[:-1])]
    print(f"every place's own tie moved from -1 to 1 beat, 15 places a side: the light wave's share at the joint goes through nought {out['noughts']} times, between {z.min():.3f} and {z.max():.3f}")
    json.dump(out, open(os.path.join(HERE, "out", "joint.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
