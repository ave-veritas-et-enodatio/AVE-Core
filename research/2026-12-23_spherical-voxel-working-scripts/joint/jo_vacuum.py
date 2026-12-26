"""Q2068: with which sign do minus ends change wires? The energy of the vacuum for like and for opposite signs.

The vacuum's energy is the sum of all levels under nought. The prices add the same to both, so only the difference counts.
Usage: jo_vacuum.py kelvin | wp | uneven <seed> <voxels>"""
import sys

import numpy as np

import jo_common as jo

te = jo.te
PRICES = (8., 10., 20., 30.)


def sum_under(H):
    e = np.linalg.eigvalsh(H)
    return e[e < 0].sum()


def sum_by_halves(t, k, minus):
    """The same sum, four times as fast: levels come in pairs of plus and minus, the sizes of the table's two halves."""
    q = jo.Sides(t.n // 4, minus).q(t.at(k, dense=False)).toarray()
    return -np.linalg.svd(q, compute_uv=False).sum()


def main():
    a = sys.argv[1]
    out = {}
    if a == "kelvin":
        foam = te.Foam(*te.kelvin(3))
        pl = jo.Places(foam)
        _, name = jo.one_voxel(foam, pl)
        side = foam.side / 3
        b = 2 * np.pi * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float) / side
        def waves(m):
            g = (np.arange(m) + .5) / m - .5
            ks = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ b
            return ks[: len(ks) // 2]                       # the other half gives the same

        def both(price, ks, **kw):
            T = [jo.fold(pl.table(price, minus=s, **kw), name, 24, foam.n) for s in (-1, 1)]
            return [np.mean([sum_under(t.at(k)) for k in ks]) for t in T]

        for price in PRICES + (6.4745746,):
            for m in ((6, 10) if price == 8. else (6,)):
                e = both(price, waves(m))
                out["price %.2f, %d^3 waves" % (price, m)] = {"opposite minus like, hops a voxel": e[0] - e[1], "each, less the price": [x + 48 * price for x in e]}
        # added after: which steps speak for which sign
        for price in (8., 30.):
            out["price %.0f, change of wires along seams r times as strong as across walls" % price] = \
                {"%.2f" % r: (lambda e: e[0] - e[1])(both(price, waves(4), tie=(1., r))) for r in (0., .5, 1., 1.1, 1.2, 1.5, 2.)}
    else:
        foam = te.Foam(*(te.weaire_phelan(2) if a == "wp" else te.evened(int(sys.argv[3]), int(sys.argv[2]))))
        pl = jo.Places(foam)
        k = np.array([.25, .25, .25]) * te.TURN / foam.side     # one wave that stands for all of them
        for price in PRICES:
            e = [sum_by_halves(pl.table(price, minus=s), k, s) / foam.n for s in (-1, 1)]
            out["price %.2f" % price] = {"opposite minus like, hops a voxel": e[0] - e[1], "each, less the price": [x + 2 * pl.n * price / foam.n for x in e]}
    jo.save("vacuum_%s.json" % "_".join(sys.argv[1:]), out)
    for q, v in out.items():
        print(q, v)


if __name__ == "__main__":
    main()
