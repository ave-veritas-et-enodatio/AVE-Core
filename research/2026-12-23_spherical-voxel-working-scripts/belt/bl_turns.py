"""Q2060: do filled levels choose the facings' turn by themselves when each wall may give two states any rotation?

Reads the best rotations that bl_foam.py found (part "turns"), and searches the cubic net itself.
"""
import bl_common as bl
import numpy as np
from bl_facing import facings, round_loops

rng = np.random.default_rng(60)

if __name__ == "__main__":
    cub = bl.cubic(4)
    own = bl.energy(cub, facings(cub))
    got = []
    for _ in range(5):
        q, _ = bl.settle_rotations(cub, rng.normal(size=(len(cub.hop), 4)))
        u = bl.rotation(q)
        got.append((bl.energy(cub, u), np.abs(round_loops(cub, u) + np.eye(2)).max()))
    got.sort()
    print("cubic net: best rotations of 5 starts %.6f hops a voxel and state, the facings' turn %.6f; round every square a minus sign within %.1e" % (got[0][0], own, got[0][1]))
    print("foam voxels | evenness: facings' turn, best rotations, best phases, none | the facings lie higher by, in 100 of the best, and in hops a voxel | cosine of the turn round a seam, best rotations: mean, spread | the facings pulled down from where they are")
    for path in sorted((bl.HERE / "out").glob("turns_*.npz")):
        seed, z = int(path.stem.split("_")[1]), np.load(path)
        net = bl.foam(int(z["n"]), seed)
        e = [bl.energy(net, u) for u in (facings(net), bl.rotation(z["x"]), np.exp(1j * np.load(bl.HERE / "out" / ("random_%d.npz" % seed))["x"]), np.ones(len(net.hop), complex))]
        c = np.einsum("kaa->k", round_loops(net, bl.rotation(z["x"]))).real / 2
        G = bl.filled(net, facings(net))[1]
        pull = 2 * np.abs(np.einsum("axy,wyz,wzx->wa", 1j * bl.PAULI, facings(net), G).real).mean()
        print("%4d %5d   | %.4f %.4f %.4f %.4f | %.1f  %.3f | %.3f %.3f | %.4f" % (seed, net.n, *[bl.evenness(net, x) for x in e], 100 * (1 - e[0] / e[1]), 2 * (e[0] - e[1]), c.mean(), c.std(), pull * net.n * 2), flush=True)
