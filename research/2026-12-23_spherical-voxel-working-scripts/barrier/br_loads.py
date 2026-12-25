"""A row whose steps all stay inside the voxel: how many waves give 1/137, the electron's weight and equal top speeds at once? Line Q937.

The row is the one of ../ohms/oh_load.py with `ports` nought. What a part of each step did there by going through a port, the setting `plain` does inside.
A step for the one hand is 0.9 S hop and for the other 0.9 S / R. The rest is as in ../openlanes/ol_rows.py: `tied` is set so that light runs as fast as
the electron, the number of waves N follows from light's line at the voxel's level, 113.40, and R from the electron's loss, 12.739 nepers.
MORE names the larger part of a step. With `wound` the other hand's step has the sign turned against the favored one's, with `plain` (or `ports`, the
sort of ../ohms/oh_load.py with most of a step through the ports) both have the same sign.

br_loads.py S GUESS [MORE]     GUESS is a first guess for N.      Writes out/loads_S_MORE.json."""
import json, math, os, sys, time

import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
from oh_load import endless, load, long, scaled, whole       # noqa: E402

LINE, LOSS = 113.40, 12.739


def inside(s, r, tied=1., more="wound"):
    if more in ("ports", "trial"):                           # `trial` is the sort of sections 9DL to 9DO, most of a step wound and the rest through the ports
        return scaled(s, r, "ports" if more == "ports" else "wound", tied)
    big, small = .45 * s * (1 + 1 / r), .45 * s * (1 - 1 / r)
    return {"ports": 0., "wound": big if more == "wound" else small, "plain": small if more == "wound" else big, "tied": tied, "j": s}


def settle(s, r, more):
    def ahead(x):
        kw, q = inside(s, r, x, more), .1 * min(s, 1)
        a = long(load(endless(2 * math.pi * (np.arange(24) + .5) / 24, **{k: y for k, y in kw.items() if k != "j"}), (2 * q, q), 4 * x / 3), (2 * q, q))
        return a["magnetic"] - a["electric"]
    x = brentq(ahead, 1., 2., xtol=3e-3)
    w = whole(inside(s, r, x, more))
    n = {k: (LINE / 8 + 5 / (9 * math.pi) - w["ends"][k]) / (2 * w["one"][k]) for k in w["one"]}
    return w | {"tied": x, "waves a side": n, "nepers over the row": n["magnetic"] * math.log(r)}


if __name__ == "__main__":
    s, x, more, start, tried = float(sys.argv[1]), LOSS / float(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else "wound", time.time(), []
    for _ in range(8):
        w = settle(s, math.exp(x), more)
        tried.append({"R": math.exp(x)} | w)
        print({k: v for k, v in tried[-1].items() if k in ("R", "tied", "waves a side", "nepers over the row")}, round(time.time() - start), flush=True)
        if abs(w["nepers over the row"] / LOSS - 1) < 3e-3:
            break
        x *= LOSS / w["nepers over the row"]
    json.dump({"found": tried[-1], "tried": tried, "seconds": round(time.time() - start, 1)}, open(os.path.join(HERE, "out", f"loads_{sys.argv[1]}_{more}.json"), "w"), indent=1)
