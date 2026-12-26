"""Added after the tests: which filling limited room picks on a foam without order, where it is strong enough.

There is no mirror on such a foam, so the mirror sign can not be read off. But one can ask whether a film run backwards keeps the filling. If
it does not, nothing holds spin up and spin down alike (lp_updown.py).
Usage: lp_room_uneven.py <seed of a foam without order with 16 voxels> <price>"""
import sys

import numpy as np

import lp_common as lp
import lp_room as room
import lp_updown as ud

if __name__ == "__main__":
    seed, price = sys.argv[1], float(sys.argv[2])
    net = lp.Net(seed)
    w, ties = room.search(net, price, many=2, tol=1e-6)
    two = np.r_[np.arange(net.n), np.arange(net.n)]
    cos = np.where(net.voxel[:, None] == net.voxel[None, :], net.x @ net.x.T, 1.)[np.ix_(two, two)]
    rows = []
    for a, Y in zip(w, ties):
        size = np.linalg.norm(Y) ** 2
        film = net.film(Y[None])[0]
        rows.append({"answer": a, "kept by the film": np.linalg.norm(Y + film) ** 2 / 4 / size, "turned into its opposite": np.linalg.norm(Y - film) ** 2 / 4 / size,
                     "share more than a quarter turn apart": (np.abs(Y) ** 2)[cos < -1e-9].sum() / size})
    ud.PRICE = price
    lo, gap = ud.pairs(net, ties[0] / np.sqrt(np.linalg.norm(ties[0]) ** 2 / (2 * net.n)))
    out = {"the two strongest": rows, "up and down apart in the first, lowest pair and largest, steps for a filling of one step": [gap[0], gap.max()]}
    print(seed, price, out)
    lp.save("room_uneven_%s_%s.json" % tuple(sys.argv[1:]), out)
