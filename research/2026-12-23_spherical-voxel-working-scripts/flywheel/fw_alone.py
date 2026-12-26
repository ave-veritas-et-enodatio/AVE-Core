"""How hard to turn must a voxel be for the electron to keep its own footprints going, with no other kind? (Q2144)

Usage: fw_alone.py <alike|area> <kinds> <inertias in hbar d / c>
topspeed/ts_balance.py once more, by the slow law (a voxel as hard to turn as this has a rim at under a tenth of light's speed), with the time
integrals carried on to 45 in place of 6, since one kind alone lets a turned wall live longer. Printed: what may be missing beyond.
"""
import sys

import numpy as np

from fw_common import CAP, save
import fp_full
import ts_common

REACH = 45.
fp_full.TAUS = ts_common.TAUS = np.r_[0., np.geomspace(2e-3, REACH, 48)]
ts_common.FINE = np.r_[0., np.geomspace(1e-4, REACH, 900)]


def time(self, log, N, extra=0.):
    t = ts_common.FINE
    return float(np.trapezoid(np.exp(N * log(t) - extra * t), t))


fp_full.Answers.time = time

from ts_balance import Foam, crossing, show                         # noqa: E402


def missing(ans, N):
    """The largest share of a time integral that lies beyond the reach, if the answers go on to fall as at the end."""
    out = 0.
    for log in [*ans.over.values(), *ans.both.values()]:
        slope = -N * float(log(REACH, 1))
        out = max(out, float(np.exp(N * log(REACH))) / max(slope, 1e-9) / ans.time(log, N))
    return out


if __name__ == "__main__":
    which, N, xs = sys.argv[1], float(sys.argv[2]), [float(x) for x in sys.argv[3].split(",")]
    f = Foam(which, CAP[which])
    rows = []
    for x in xs:
        r = f.row(N, x)
        if np.isfinite(r["price"]):
            r["missing"] = missing(f.answers(r["price"]), N)
        rows.append(r)
        print("%-5s" % which, show(r), "| missing %.1e" % r.get("missing", np.nan), flush=True)
    good = [r for r in rows if np.isfinite(r["price"])]
    level = crossing([1 / r["inertia"] for r in good], [r["margin"] for r in good])
    print("  level at %.1f hbar d / c" % (1 / level))
    save("alone_%s_%g.json" % (which, N), dict(walls=which, kinds=N, level=1 / level, rows=rows))
