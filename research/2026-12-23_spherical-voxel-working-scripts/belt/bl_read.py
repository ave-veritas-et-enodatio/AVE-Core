"""Q2054 to Q2057: reads what bl_foam.py found, the lowest of the quick and the slow searches. How the turns round the seams are spread, poles, net field, how well the turns round
a wall's rim cancel, and the levels near the middle.

Usage: bl_read.py seed voxels
"""
import sys

import bl_common as bl
import numpy as np

# The same share on the cubic net with half turns, two light electrons: there the levels are 2 sqrt(cos^2 + cos^2 + cos^2), one for each wave,
# with eight places where they go to nothing like twice the distance to it.
LIGHT = 8 * 4 / 3 * np.pi * (.05 * np.sqrt(6) / 2)**3 / (2 * np.pi)**3
KINDS = ("none", "signs", "quarters", "field", "random")
NAMES = {"none": "none", "signs": "signs", "quarters": "quarters", "field": "free, from an even field", "random": "free, from chance"}


def rim(net, phase):
    """Round each wall lie some five seams. Sum of the crossings that lead round it, against the same with nothing turned."""
    f = 2 * np.pi * net.turns(phase)
    L = net.loops
    z, all_ = np.zeros(len(net.hop), complex), np.zeros(len(net.hop))
    for r in range(L.shape[0]):
        w, sg = L.indices[L.indptr[r]:L.indptr[r + 1]], L.data[L.indptr[r]:L.indptr[r + 1]]
        for a in range(3):
            t = net.hop[w].prod() / max(net.hop[w[a]], 1e-300)
            z[w[a]] += t * np.exp(1j * sg[a] * f[r])
            all_[w[a]] += t
    return np.sqrt((np.abs(z)**2).sum() / (all_**2).sum())


def spread(net, phase):
    f = np.abs(net.turns(phase))
    poles = net.poles(phase)
    field = net.turns(phase) @ net.along
    return np.array([100 * (np.abs(f - .25) < .05).mean(), 100 * ((f < .05) | (f > .45)).mean(), f.mean(), 100 * (poles != 0).mean(), np.linalg.norm(field) / net.n, rim(net, phase)])


def middle(net, u, rng, tries):
    """Share of the levels within 0.05 widths of the middle, and the gap there, over waves thrown at random."""
    k = rng.random((tries, 3)) * 2 * np.pi / net.side
    e = np.sort(np.concatenate([np.linalg.eigvalsh(bl.table(net, u, k[a:a + 50])) for a in range(0, tries, 50)]), axis=None)
    h = len(e) // 2
    mu = (e[h - 1] + e[h]) / 2
    return (np.abs(e - mu) < .05 * net.width).mean(), (e[h] - e[h - 1]) / 2


if __name__ == "__main__":
    seed, n = int(sys.argv[1]), int(sys.argv[2])
    rng = np.random.default_rng(57 + seed)
    net = bl.foam(n, seed)
    draws = np.array([spread(net, rng.random(len(net.hop)) * 2 * np.pi) for _ in range(40)])
    print("foam %d, %d voxels, width %.2f hops" % (seed, n, net.width))
    print("   %-26s           in 100 seams near a quarter, near none or a half | mean turn | in 100 corners with a pole | net field a voxel | rim" % "")
    print("   %-26s |        |  %5.1f %5.1f | %.3f | %4.1f | %.3f | %.3f" % ("turns thrown at random", *draws.mean(0)))
    for kind in KINDS:
        found = [np.load(f) for f in (bl.HERE / "out" / ("%s%s_%d.npz" % (long, kind, seed)) for long in ("", "long")) if f.exists()]
        if kind != "none" and not found:
            continue
        x = np.zeros(len(net.hop)) if kind == "none" else min(found, key=lambda z: float(z["value"]))["x"]
        u = np.exp(1j * x)
        near, gap = middle(net, u, rng, 1500)
        print("   %-26s | %.4f |  %5.1f %5.1f | %.3f | %4.1f | %.3f | %.3f | levels near the middle %.5f, %.0f times what light electrons have on squares; next level %.3f hops off" %
              (NAMES[kind], bl.evenness(net, bl.energy(net, u)), *spread(net, x), near, near / LIGHT, gap), flush=True)
