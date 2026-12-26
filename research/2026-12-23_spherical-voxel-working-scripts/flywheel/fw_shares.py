"""A slip in the count of the dark vacuum, tried on the four voxels round a corner. Found by a second lane, 2026-12-26, 14:38Z.

Usage: fw_shares.py [folder]     after fw_corner.py; prints one row for each price, law and hop at which the piece has gone dark
A pair is made half turned, so its two ends make one whole unit together, and the footprint's two halves make none. Then a pair on a dark wall
leaves a unit on one side only half of the time and on both sides the other half. fp_dark.py and fw_common.one_wall have none on either side a
quarter of the time and both three quarters. The mean is the same, the lowest level is not.
"""
import json
import sys
from pathlib import Path

import numpy as np

from fw_common import ring, slow

HAD, RIGHT = ((.25, 0), (.75, 2)), ((.5, 1), (.5, 2))   # share of the time, units on the two voxels together


def wall(P, one, shares):
    """Lowest level of one wall with at most one pair, for the piece of fw_corner.py: P the bare price of an end, one the cost of a unit."""
    H = np.zeros((3, 3))
    for i, (share, units) in enumerate(shares, 1):
        H[i, i] = 2 * P + units * one
        H[0, i] = H[i, 0] = np.sqrt(2 * share)
    return float(np.linalg.eigvalsh(H)[0])


if __name__ == "__main__":
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "out")
    nearer = rows = 0
    for what in ("slow", "2", "0"):
        F = slow(1.) if what == "slow" else ring(float(what))
        for r in json.loads((folder / ("corner_%s.json" % what)).read_text()):
            if r["share"] < .2:                         # full of footprints, or a blend
                continue
            hop = (r["price"] - r["bare"]) / r["one_more"]
            one = 2 * hop * float(F(np.arange(2))[1])
            had, right = (6 * wall(r["bare"], one, x) for x in (HAD, RIGHT))
            off, now = (100 * (x / r["exact"] - 1) for x in (r["dark"], r["dark"] + right - had))
            rows, nearer = rows + 1, nearer + (abs(now) < abs(off))
            print("weight %4s, price %.1f, hop %.2f of a shut wall: exact %.4f | dark count too low by %+.2f in 100 as it was, %+.2f with the right shares" % (
                what, r["price"], r["share"], r["exact"], off, now))
    print("nearer in %d rows of %d" % (nearer, rows))
