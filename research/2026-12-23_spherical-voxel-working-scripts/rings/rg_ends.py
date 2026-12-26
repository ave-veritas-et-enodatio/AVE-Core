"""Do the ends' own pairs drive the rings? What one wall of the wrong sign costs in the vacuum of Q2095. (Q2118)

Usage: rg_ends.py [cubes on a side]
Kelvin's foam, exclusion, steps plain and pairs half-turned (row-end/re_rule.py, class Ends), at the price where the electron is light: the
strengths of a voxel's walls added up, 14 with walls alike. One wall in the box gets the other sign, which puts the rings round all its seams
in the wrong step. A ring in the wrong step costs twice the hold. Energies in steps, 194 J each at 3.5e-29 m, for one kind of particle: an
electron with its positron. A kind that is its own opposite counts half.
Corrected 2026-12-26, 09:27Z: re_rule.Ends.exclusion already holds the electron and the positron (counted over all states of two and of three
voxels), and until then this script took it twice. All costs and holds are half of what stood here at first.
"""
import sys

import numpy as np

from rg_common import save, te
import re_rule

STEP = 194.


def main(m):
    f = te.Foam(*te.kelvin(m))
    seams = np.diff(f.d1.tocsc().indptr)                # how many seams a wall has
    out = []
    for by_area in (False, True):
        ends = re_rule.Ends(f, by_area)
        price = float(2 * ends.t.sum() / f.n)
        for E in (price, 1.3 * price):
            level = ends.exclusion(E, np.ones(f.nw))
            for k in sorted(set(seams)):
                w = int(np.flatnonzero(seams == k)[0])
                u = np.ones(f.nw)
                u[w] = -1
                cost = ends.exclusion(E, u) - level
                out.append(dict(voxels=f.n, by_area=by_area, price=E, corners_of_the_wall=int(k), strength=float(ends.t[w]), cost_steps=float(cost), hold_steps=float(cost / 2 / k), hold_J=float(cost / 2 / k * STEP)))
                print("%d voxels, walls %s, price %.2f, wall with %d corners: wrong sign costs %.4f steps, hold %.4f steps = %.2f J" % (
                    f.n, "by area" if by_area else "alike  ", E, k, cost, cost / 2 / k, cost / 2 / k * STEP), flush=True)
    save("ends_%d.json" % m, out)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
