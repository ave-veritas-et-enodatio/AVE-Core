"""What a miss of the balance does to the loss of a still row, by the sort of row. For Q936 and Q938, and to put section 9DO right.

A light half at rest obeys  a x(n+1) + b x(n-1) = d x(n)  with a the favored hand's step, b the other's and d the miss, in hops. Its fall for each depth is
that of the slower of the two roots of  a z^2 - d z + b = 0.  With b of the same sign as a (most of a step plain or through the ports) both roots have the
size (b/a)^(1/2) as long as d < 2 (a b)^(1/2). With b of the other sign (most of a step wound) one root grows with the first bit of a miss, and
there is no light half left at the end from d = a - |b| on.
Checked on the rows themselves: the loss over one side of N places from the waves at rest, and the top speed.    Writes out/window.json."""
import json, math, os

import numpy as np

from br_loads import inside
from br_net import order, slopes
from oh_load import parts

HERE = os.path.dirname(os.path.abspath(__file__))


def fall(a, b, d):
    return -math.log(max(abs(np.roots([a, -d, b]))))


out = {}
for more in ("wound", "plain", "ports"):
    for r in (2.05, 1.5):
        a, b = .9, .9 / r * (-1 if more == "wound" else 1)
        row = {}
        for d in (0., .1, .22, .4, .57, .8, 1., 1.2):
            f = fall(a, b, d)
            row[d] = {"fall for each depth": f, "over the still one": f / (math.log(r) / 2)}
            if f > .05:                                      # a light half sits at the end: its top speed on a long row, over the row's own when balanced
                kw = {k: x for k, x in inside(1., r, 1.23, more).items() if k != "j"}
                N = 60
                s, e, _ = slopes(order(parts(N, gap=False, store=4 + d, **kw), N), N, 2)
                row[d] |= {"top speed over the balanced one's": float(abs(s).mean() * 3 / 4 / 1.23), "store over four": 1 + d / 4}
        out[f"{more}, steepness {r}"] = {"window for the full loss": 2 * math.sqrt(a * abs(b)) if b > 0 else 0., "light half up to": a + b, "by miss": row}
        print(more, r, {k: (round(v["over the still one"], 3), round(v.get("top speed over the balanced one's", 0), 6)) for k, v in row.items()})
json.dump(out, open(os.path.join(HERE, "out", "window.json"), "w"), indent=1)
