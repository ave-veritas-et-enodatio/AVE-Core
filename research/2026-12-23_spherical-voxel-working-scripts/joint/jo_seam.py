"""Added after the lines were fixed: if ends change wires more strongly along seams than across walls, does the vacuum take the right sign by itself,
and is there still one light electron? Usage: jo_seam.py kelvin <ratio> | uneven <seed> <voxels>"""
import sys

import numpy as np

import jo_common as jo
from jo_light import balances
from jo_vacuum import sum_by_halves, sum_under

te = jo.te


def kelvin(r):
    foam = te.Foam(*te.kelvin(3))
    pl = jo.Places(foam)
    _, name = jo.one_voxel(foam, pl)
    b = 2 * np.pi * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float) / (foam.side / 3)

    def waves(m):
        g = (np.arange(m) + .5) / m - .5
        return np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ b

    small = lambda price, s: jo.fold(pl.table(price, minus=s, tie=(1., r)), name, 24, foam.n)
    bal = balances(small(0., -1))
    top = bal[0][0]
    out = {"ratio": r, "balances from the top, opposite signs": bal[:3]}
    sd = jo.Sides(24, -1)
    out["index 0.4 hops under and over the first"] = [round(jo.index(t, sd, waves(12), np.linalg.det(b)), 3) for t in (small(top - .4, -1), small(top + .4, -1))]
    ks = waves(6)[:108]
    for price in (top, top + 2, 20., 30.):
        one, two = small(price, -1), small(price, 1)
        out["price %.2f: opposite minus like, hops a voxel" % price] = np.mean([sum_under(one.at(k)) - sum_under(two.at(k)) for k in ks])
    return out


def uneven(seed, n):
    foam = te.Foam(*te.evened(n, seed))
    pl = jo.Places(foam)
    k = np.array([.25, .25, .25]) * te.TURN / foam.side
    out = {}
    for r in (1.5, 2., 3., 4.):
        for price in (10., 30.):
            e = [sum_by_halves(pl.table(price, minus=s, tie=(1., r)), k, s) / foam.n for s in (-1, 1)]
            out["ratio %.1f, price %.0f: opposite minus like, hops a voxel" % (r, price)] = e[0] - e[1]
    return out


if __name__ == "__main__":
    out = kelvin(float(sys.argv[2])) if sys.argv[1] == "kelvin" else uneven(int(sys.argv[2]), int(sys.argv[3]))
    jo.save("seam_%s.json" % "_".join(sys.argv[1:]), out)
    for q, v in out.items():
        print(q, "|", v)
