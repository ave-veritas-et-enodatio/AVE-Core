"""The balance with nothing turning at all. (Added after the fixed lines)

Usage: ts_still.py
The independent check of section 9PM sampled both vacua with a fixed cost for each lit wall and found them level at r = 1 with walls alike: all
of the lead came from halves on one voxel that turn against each other, which has been counted on single voxels only. Here the same is asked
at the cap: every lit wall costs 1.5 hops, whatever its halves do, and no half turns against another, in both vacua. Twice: with the electron's
price set anew for that, and at the price of the full table. The last two lines are the second reader's samplings of 16 voxels: steps at the cap,
walls alike with 3.38 a lit wall and a price of 11.95, and walls by area with 3.19 and 11.90.
"""
import json

import numpy as np

from ts_common import FINE, KINDS, OUT, Answers, Sea, dark, foam, save


def one_wall(E, e, N, t, most=8):
    """One wall in the dark: up to `most` pairs at a time, a footprint whenever their number is odd."""
    H = np.diag([2 * m * E + e * (m % 2) for m in range(most + 1)])
    for m in range(most):
        H[m, m + 1] = H[m + 1, m] = t * np.sqrt((m + 1) * (4 * N - m))
    return float(np.linalg.eigvalsh(H)[0])


def still(by_area, r, inertia, price=None, N=KINDS):
    sea = Sea(foam("kelvin", 3), by_area, r)
    A = sea.hop / inertia
    e, E = 1.5 * A, price or .95 * sea.open_price
    for _ in range(20):
        ans = Answers(sea, E)
        over = {c: 1 / np.trapezoid(np.exp(N * ans.over[c](FINE)), FINE) for c in ans.walls}
        new = r * sum(n * sea.t[w] * over[c] / np.hypot(over[c], e) for c, (w, n) in ans.walls.items())
        if price or abs(new - E) < 1e-6:
            break
        E = new
    rings = N * ans.level + sum(n / 2 * (e / 2 + over[c] / 2 - np.hypot(over[c], e) / 2) for c, (_, n) in ans.walls.items())
    d = dark(sea, E, N, A)
    low = sum(one_wall(E, e, N, x) for x in sea.t) / sea.n + d["more_walls"] + d["rings"]
    return dict(by_area=by_area, ratio=r, inertia=inertia, price=E, rings=rings, dark=low, margin=low - rings, margin_J=(low - rings) * sea.joule)


if __name__ == "__main__":
    read = lambda *a: json.loads((OUT / ("balance_%s_%s_%s.json" % a)).read_text())["rows"][-1]
    out = []

    def row(which, r, inertia, price=None):
        x = still(which == "area", r, inertia, price)
        x["set_anew"] = price is None
        out.append(x)
        print("walls %-5s steps %.3f of a pair, inertia %.3f, nothing turning: price %.3f (%s), rings %.2f, dark %.2f: rings lower by %.2f = %.0f J" % (
            which, r, inertia, x["price"], "of the full table" if price else "set anew", x["rings"], x["dark"], x["margin"], x["margin_J"]), flush=True)

    for which in ("alike", "area"):
        cap = json.loads((OUT / "cap.json").read_text())[which]["cap"]
        rows = [(1., read(which, "1", "kinds")), (cap, read(which, "cap", "kinds")), (cap, read(which, "cap", "floor"))]
        for r, x in rows:
            assert x["kinds"] == KINDS
            row(which, r, x["inertia"])
            row(which, r, x["inertia"], x["price"])
    caps = json.loads((OUT / "cap.json").read_text())
    row("alike", caps["alike"]["cap"], 1.035, 11.95)
    row("area", caps["area"]["cap"], 1.065, 11.90)
    save("still.json", out)
