"""The rule "flywheel" of Q2149 on Kelvin's foam for any number of kinds, with the electron's price from its own level.

Usage: ev_flywheel.py <alike|area> <kinds> <inertias in hbar d / c>
ev_cost.py sets the price by how open the walls are, and leaves out that the electron's own half turns against the halves on its voxel. That is
little for one kind and far too much for twenty-four. So the sums of flywheel/fw_alone.py are used here, time integrals carried on to 45: one
voxel that holds its halves as one turning, J (J + 1) / 2 inertia. Two halves that know nothing of each other cost 3/4 of a beat over it.
The inertias have to lie on both sides of the one at which the two vacua are level.
"""
import sys

import numpy as np

from ev_common import BEAT, CAP, save                               # first: it knows where the other folders are
from fw_alone import Foam, crossing, missing, show                  # noqa: E402

if __name__ == "__main__":
    which, N, xs = sys.argv[1], float(sys.argv[2]), [float(x) for x in sys.argv[3].split(",")]
    f, rows = Foam(which, CAP[which]), []
    for x in xs:
        r = f.row(N, x)
        if np.isfinite(r["price"]):
            r["missing"] = missing(f.answers(r["price"]), N)
        rows.append(r)
        print("%-5s" % which, show(r), "| missing %.1e" % r.get("missing", np.nan), flush=True)
    good = [r for r in rows if np.isfinite(r["price"])]
    level = crossing([1 / r["inertia"] for r in good], [r["margin"] for r in good])
    out = dict(foam="kelvin", walls=which, kinds=N, rule="flywheel", inertia=1 / level, cost=.75 * level, joule=.75 * level * BEAT, lead=0., price=float(np.interp(level, *zip(*sorted((1 / r["inertia"], r["price"]) for r in good)))), rows=rows)
    print("foam kelvin %-5s %2g kinds, flywheel: level at an inertia of %.2f, two more cost %.4f beats = 1/%.1f = %.0f J, price %.3f" % (which, N, 1 / level, out["cost"], 1 / out["cost"], out["joule"], out["price"]), flush=True)
    save("flywheel_%s_%g.json" % (which, N), [out])
