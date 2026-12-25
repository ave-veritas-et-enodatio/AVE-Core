"""Beside the lines: is it the threes or the lack of a pattern? The same search on foams in good order, and on a foam without order
whose walls are all crossed alike, whatever their area.

Usage: bl_order.py kelvin|weaire cells starts,  or  bl_order.py alike voxels starts
"""
import sys

import bl_common as bl
import numpy as np
from bl_read import middle, spread


def ordered(name, m):
    if name == "alike":
        net = bl.foam(m, 3)
        net.hop = np.ones(len(net.hop))
        net.width = np.sqrt(2 * (net.hop**2).sum() / net.n)
        return net
    if name == "kelvin":
        pts, side = bl.te.kelvin(m)
    else:
        pts, side = bl.te.weaire_phelan(m)
    f = bl.te.Foam(pts, side)
    a, b = bl.te.seam_ends(f).T
    along = f.middle[b] - f.middle[a]
    along -= f.side * np.round(along / f.side)
    return bl.Net(len(pts), f.side, f.ends, f.way, f.d1, f.crossing(True), f.d2, along)


if __name__ == "__main__":
    name, m, starts = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(m)
    net = ordered(name, m)
    got = []
    for _ in range(starts):
        x, _ = bl.settle_phases(net, rng.random(len(net.hop)) * 2 * np.pi)
        got.append((bl.energy(net, np.exp(1j * x)), x))
    got.sort(key=lambda g: g[0])
    x = got[0][1]
    u = np.exp(1j * x)
    near, gap = middle(net, u, rng, 600)
    f = np.abs(net.turns(x))
    print("%s, %d voxels, width %.2f: evenness none %.4f, best of %d starts %.4f, next %.4f, middle %.4f; in 100 seams near a quarter %.0f, near none or a half %.0f; corners with a pole %.0f in 100, rim %.3f; levels near the middle %.5f, next level %.3f hops off" %
          (name, net.n, net.width, bl.evenness(net, bl.energy(net, np.ones(len(x), complex))), starts, bl.evenness(net, got[0][0]), bl.evenness(net, got[1][0]), bl.evenness(net, got[len(got) // 2][0]), *spread(net, x)[[0, 1, 3, 5]], near, gap))
    h = np.histogram(f, bins=np.linspace(0, .5, 11))[0]
    print("   turns round the seams, from none to a half in ten steps, in 100: " + " ".join("%.0f" % (100 * v / len(f)) for v in h), flush=True)
