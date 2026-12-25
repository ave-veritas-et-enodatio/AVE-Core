"""Q1753 to Q1757 and the last clause of Q1752: waves on a row that runs in and loses its bonds. Writes out/run_NAME.json.
Usage: python eg_run.py [NAME ...]     (cut cut_need blob blob_need fade far slow step energy heat; all of it takes some two minutes on four cores)
"""
import os
import sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.optimize import brentq

from eg_common import LIMIT, RING, math, save, smooth
from eg_row import Loss, cut_formula, ledger, returned

DRIFTS = (0.1, 0.3, 0.5, 0.7, 0.8, 0.889, 0.95, 1.0, 1.05, 1.1, 1.2, 1.3)


def cut(job):
    yb, mu, m, per = job
    r = returned(mu, m * yb, Loss("cut", yb), per)
    return dict(yb=yb, mu=mu, m=m, per=per, back=r["power"], formula=cut_formula(yb, m * yb), same_rate=r["same_rate"],
                count=r["count_back"] + r["count_in"], miss=r["miss"])


def blob(job):
    yb, m, per = job
    r = returned(RING, m * yb, Loss("blob", yb), per)
    return dict(yb=yb, m=m, per=per, back=r["power"], count_back=r["count_back"], count=r["count_back"] + r["count_in"])


def blob_need(yb):
    """How many voxels outside the blob the edge has to lie for the return to be under the limit."""
    f = lambda d: math.log(max(returned(RING, yb + d, Loss("blob", yb), 48)["power"], 1e-30) / LIMIT)
    return dict(yb=yb, voxels=brentq(f, 0.05, 6.0, xtol=1e-3))


def cut_need(job):
    """The least drift, over the wave's speed at the break, at which a cut returns under the limit."""
    yb, mu = job
    f = lambda m: math.log(returned(mu, m * yb, Loss("cut", yb), 48)["power"] / LIMIT)
    return dict(yb=yb, mu=mu, m=brentq(f, 0.7, 1.0, xtol=1e-4))


def fade(job):
    kind, yb, w, m, per = job
    r = returned(RING, m * yb, Loss(kind, yb, w), per)
    return dict(kind=kind, yb=yb, w=w, m=m, per=per, back=r["power"], same_rate=r["same_rate"], count=r["count_back"] + r["count_in"])


def far(job):
    """Fades much further out than the row can be drawn whole: the absorber then starts closer behind them."""
    yb, w, m, per = job
    r = returned(RING, m * yb, Loss("alike", yb, w), per, turns=1, near=1.6 * yb)
    return dict(yb=yb, w=w, m=m, per=per, back=r["power"], count=r["count_back"] + r["count_in"])


def slow(job):
    """Walls and seams that go together, at drifts of a few voxels and less in one unit of the edge's time."""
    yb, w, ye = job
    r = returned(RING, ye, Loss("alike", yb, w), 48)
    return dict(yb=yb, w=w, ye=ye, per_swing=2 * math.pi * ye / RING, back=r["power"], same_rate=r["same_rate"])


def step(job):
    yb, e, m = job
    r = returned(RING, m * yb * math.sqrt(e), Loss("step", yb, e), 48)
    return dict(yb=yb, keep=e, m=m, back=r["power"], formula=((1 - math.sqrt(e)) / (1 + math.sqrt(e))) ** 2)


def energy(job):
    yb, mu, m, per = job
    how = Loss("cut", yb)
    r = returned(mu, m * yb, how, per)
    return dict(yb=yb, mu=mu, m=m, per=per, back=r["power"], **ledger(r, how, yb + 10))


def heat(job):
    """Quanta given off at rate nu when nothing comes in: the sum over the rates 2 pi n ye - nu of what turns up at -nu."""
    yb, w, m, nu, per = job
    ye, how = m * yb, Loss("alike", yb, w)
    total, n = 0.0, 1
    while True:
        mu = 2 * math.pi * n * ye - nu
        r = returned(mu, ye, how, per, turns=n + 1)
        rate, p = r["by_rate"][-n]
        assert abs(rate + nu) < 1e-9
        part = p * mu / nu
        total += part
        if n > 1 or part < 1e-9:
            break
        n += 1
    speed = lambda y: y * smooth((y - yb) / w + 0.5)
    at = brentq(lambda y: speed(y) - ye, yb - w / 2, yb + w / 2)
    kappa = (speed(at + 1e-5) - speed(at - 1e-5)) / 2e-5
    return dict(yb=yb, w=w, m=m, nu=nu, per=per, given=total, last=part, slope=kappa, at=at, slope_over_rate=kappa / ye,
                hot_body=1 / (math.exp(2 * math.pi * nu / kappa) - 1))


SETS = dict(
    cut=(cut, [(yb, RING, m, 48) for yb in (10, 20, 40) for m in DRIFTS]
         + [(yb, mu, m, 48) for yb, mu in ((10, 0.5), (20, 1.0), (40, 0.3), (40, 2.0)) for m in DRIFTS] + [(20, RING, m, 96) for m in (0.5, 0.889, 0.95, 1.05)]),
    cut_need=(cut_need, [(yb, RING) for yb in (10, 20, 40, 80)]),
    blob=(blob, [(yb, m, 48) for yb in (10, 20, 40) for m in (0.1, 0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 1.0, 1.05, 1.1, 1.2, 1.3)] + [(20, m, 96) for m in (0.8, 1.05)]),
    blob_need=(blob_need, (10, 20, 40, 80)),
    fade=(fade, [(k, yb, w, m, 48) for k in ("alike", "alone") for yb in (10, 20, 40, 80) for w in (0, 1, 2, 4, 10) for m in (0.5, 0.8)]),
    far=(far, [(yb, w, 0.5, per) for per in (24, 48) for yb in (100, 300, 1000) for w in (1, 4, 10)]),
    slow=(slow, [(yb, w, ye) for yb in (10, 40) for w in (0, 4) for ye in (0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.6, 1.0, 2.0)]
          + [(yb, 0, m * yb) for yb in (10, 20, 40, 80) for m in (0.15, 0.2, 0.225, 0.25, 0.275, 0.3, 0.35)]),
    step=(step, [(yb, e, 0.95) for yb in (20, 40, 80, 160) for e in (0.79, 0.9)] + [(80, 0.79, m) for m in (0.7, 0.85)]),
    energy=(energy, [(yb, mu, m, 128) for yb in (10, 20) for mu in (0.3, RING, 1.0) for m in (0.1, 0.5, 0.7, 0.9)] + [(10, RING, m, 128) for m in (1.2, 1.5, 2.0, 3.0, 5.0)]),
    heat=(heat, [(yb, w, 0.5, x, 48) for yb, w in ((10, 5), (20, 10), (20, 20), (40, 20), (40, 40)) for x in (0.2, 0.632, 1.5)]))


if __name__ == "__main__":
    for name in sys.argv[1:] or SETS:
        do, jobs = SETS[name]
        with ProcessPoolExecutor(4) as pool:
            rows = list(pool.map(do, jobs))
        save(f"run_{name}.json", rows)
        print("==", name)
        for r in rows:
            print("  ", {a: (float("%.4g" % b) if isinstance(b, float) else b) for a, b in r.items()}, flush=True)
