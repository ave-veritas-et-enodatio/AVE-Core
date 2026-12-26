"""An extra check, not fixed beforehand: does the filling that comes first keep spin up and spin down alike on a foam without order?

A film run backwards twice counts minus for one end, and that alone keeps up and down alike on any foam. The first filling turns into its
opposite under the film. The film can be mended by half a turn of wire 2's own phase, but then it counts plus when run twice, and nothing
holds the two alike any more. Here the levels are worked out with the first filling, and with the best one that the film keeps, both with
the same strength, 1 step a place on the whole (root of the mean square).
Usage: lp_updown.py <seed of a foam without order with 16 voxels> [voxel | corner]"""
import sys
import time

import numpy as np

import lp_common as lp

PRICE = 6.5


def pairs(net, Y):
    """The levels above nought, two by two from below: how far apart the two of a pair are."""
    one = net.free[0] + PRICE * np.diag(net.sign)
    e = np.linalg.eigvalsh(np.block([[one, Y], [Y.conj().T, -one]]))
    up = e[len(e) // 2:]
    return up[::2], up[1::2] - up[::2]


if __name__ == "__main__":
    seed, part = sys.argv[1], (sys.argv[2:] or ["voxel"])[0]
    net = lp.Net(seed)
    K = net.shared(part)
    t0 = time.time()
    rng = np.random.default_rng(3)
    any_tie = rng.normal(size=(2 * net.n,) * 2) + 1j * rng.normal(size=(2 * net.n,) * 2)
    ties = {"first filling": net.first(PRICE, K, tol=1e-4)[1][0], "best that the film keeps": net.first(PRICE, K, keep=1, tol=1e-4)[1][0]}
    ties["any tie that the film keeps, by chance"] = (any_tie[None] + net.film(any_tie[None]))[0]
    out = {"places": net.n}
    for name, Y in {"no tie": np.zeros_like(any_tie), **ties}.items():
        size = np.sqrt((np.abs(Y) ** 2).sum() / (2 * net.n))
        lo, gap = pairs(net, Y / size if size else Y)
        out[name] = {"lowest level, steps": lo[0], "up and down apart, lowest pair, steps": gap[0], "largest": gap.max(), "middle": float(np.median(gap)), "of the ten lowest, largest": gap[:10].max()}
        print(seed, part, name, {q: float("%.3g" % v) for q, v in out[name].items()}, "%.0f s" % (time.time() - t0), flush=True)
    lp.save("updown_%s.json" % "_".join(sys.argv[1:]), out)
