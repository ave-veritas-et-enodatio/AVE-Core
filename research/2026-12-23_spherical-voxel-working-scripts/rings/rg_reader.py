"""Two sums of the second reader, worked once more (added after the reading of 08:42Z)

Usage: rg_reader.py
1. Bare lines against lines with tied pairs, with one and the same ring current: what the halves cost a voxel, in hops, on Kelvin's foam. A wall
   that costs L when lit is lit a little less than half of the time: 1/2 - L / (4 K n), with K the hold and n its number of seams.
2. The ring current's sign turned over: every step then counts minus on a foam, whose seams all join three voxels. How many light electrons come
   out, and at which price? Sum of the steps of a wave on Kelvin's foam, 8 six-sided and 6 square walls a voxel, all alike.
"""
import numpy as np

from rg_common import save

HOP = 452.0                     # J, half of hbar c / d at 3.5e-29 m
HALF = 3 / 8 * 903 / HOP        # hops, half a unit on a voxel


def main():
    out = {}
    for name, K, hexagon, square in (("at 3.5e-29 m, the lower hold", 16.9, 1.64, 4.91), ("at 3.5e-29 m, the upper hold", 18.25, 1.64, 4.91)):
        # walls a voxel: 4 six-sided (6 seams each), 3 square (4 seams each); seams a voxel: 12
        lit = [(4, 6, hexagon + 2 * HALF), (3, 4, square + 2 * HALF)]
        halves = sum(n * (0.5 - L / (4 * K * m)) * 2 * HALF for n, m, L in lit)
        out[name] = dict(hold=K, halves_hops=halves, joules=halves * HOP, hold_that_makes_up_for_it=halves / 12)
        print("%s: the halves cost %.2f hops a voxel, %.0f J; a hold %.3f hop higher makes up for it" % (name, halves, halves * HOP, halves / 12))
    k = np.linspace(-2 * np.pi, 2 * np.pi, 97)          # in steps of pi/24, the distance to the next voxel but one is 1
    x, y, z = np.meshgrid(k, k, k, indexing="ij")
    steps = 8 * np.cos(x / 2) * np.cos(y / 2) * np.cos(z / 2) + 2 * (np.cos(x) + np.cos(y) + np.cos(z))
    for sign, name in ((1, "as it is"), (-1, "turned over")):
        s = sign * steps
        top = s.max()
        at = np.argwhere(s > top - 1e-9)
        q = k[at]
        # one representative of each wave: two are the same if they differ by a net vector 2 pi (h, k, l) with h + k + l even
        kept = []
        for v in q:
            if not any(np.allclose((v - w) / (2 * np.pi), np.round((v - w) / (2 * np.pi))) and round(((v - w) / (2 * np.pi)).sum()) % 2 == 0 for w in kept):
                kept.append(v)
        out["sign " + name] = dict(price=float(top), light=len(kept), waves=[[float(a / np.pi) for a in v] for v in kept])
        print("ring current's sign %s: %d light electron%s, at a price of %.4f steps, wave (in pi)" % (name, len(kept), "s" * (len(kept) > 1), top), [[round(float(a / np.pi), 3) for a in v] for v in kept])
    save("reader.json", out)


if __name__ == "__main__":
    main()
