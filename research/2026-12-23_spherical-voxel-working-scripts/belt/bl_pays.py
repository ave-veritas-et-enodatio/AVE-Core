"""Q2063 and the energy ledger: what the filled levels give off when a pattern of turns sets in, and what the loops cost.

A beat is hbar c over the mean distance of two neighbors. A hop is set so that a unit with two states runs at light's speed.
Light's own rings: flux squared times length over area, over 8 pi alpha; for a turn that is only known up to whole turns,
one minus the cosine instead of half the square.
"""
import bl_common as bl
import numpy as np
from bl_facing import facings

E2 = 4 * np.pi / 137.035999
HC = 197.3269804e6 * 1e-15                                       # eV m


def cubic_limit(half, mesh=96):
    x = (np.arange(mesh) + .5) * 2 * np.pi / mesh
    c = np.cos(x)
    a, b, d = np.meshgrid(c, c, c, indexing="ij")
    e = 2 * np.sqrt(a**2 + b**2 + d**2) if half else 2 * np.abs(a + b + d)
    return -.5 * e.mean()


if __name__ == "__main__":
    none, half = cubic_limit(False), cubic_limit(True)
    gain = (none - half) / 2
    print("cubic net without end: filled levels %.4f hops a voxel with no turn, %.4f with half turns; a hop is half a beat; they give off %.4f beats a voxel, %.4f for each square" % (none, half, gain, gain / 3))
    cos, sq = 2 / E2, np.pi**2 / (2 * E2)
    print("   light's own rings at 1/137: half a turn costs %.1f beats a square by the cosine, %.1f by the square; %.0f and %.0f times what the levels give" % (cos, sq, 3 * cos / gain, 3 * sq / gain))
    print("foam voxels | hop in beats | given off by the filled levels, beats a voxel and state: free turns | light's own rings for them, cosine, square | times too dear | gap: weight of a carrier with one plain state, beats | facings against the best, beats a voxel, two states")
    rows = []
    for seed, n in ((1, 48), (2, 56), (3, 64), (4, 72), (5, 80), (6, 96)):
        net = bl.foam(n, seed)
        f = bl.te.Foam(*bl.te.evened(n, seed))
        hop = f.area.mean() / (2 * f.side**3 / n)
        out = bl.HERE / "out"
        x = min((np.load(out / ("%s_%d.npz" % (k, seed))) for k in ("random", "field")), key=lambda z: float(z["value"]))["x"]
        flux = 2 * np.pi * net.turns(x)
        cos, sq = (f.coil * (1 - np.cos(flux))).sum() / E2 / n, (f.coil * flux**2).sum() / 2 / E2 / n
        give = hop * (bl.energy(net, np.ones(len(x), complex)) - bl.energy(net, np.exp(1j * x)))
        e = np.sort(np.linalg.eigvalsh(bl.table(net, np.exp(1j * x), np.random.default_rng(0).random((400, 3)) * 2 * np.pi / net.side)), axis=None)
        gap = hop * (e[len(e) // 2] - e[len(e) // 2 - 1]) / 2
        rot = bl.rotation(np.load(out / ("turns_%d.npz" % seed))["x"])
        dear = 2 * hop * (bl.energy(net, facings(net)) - bl.energy(net, rot))
        rows.append((hop, give, cos, sq, cos / give, gap, dear))
        print("%4d %5d   | %.3f | %.4f | %.0f %.0f | %.0f | %.3f | %.4f" % (seed, n, *rows[-1]), flush=True)
    m = np.mean(rows, axis=0)
    for d in (3.5e-29, 1e-31):
        b = HC / d
        print("at %.1e m a beat is %.2e eV: squares give off %.1e eV a voxel, foam %.1e; a carrier with one plain state on foam weighs %.1e eV; the facings on foam ask for %.1e eV a voxel" % (d, b, gain * b, m[1] * b, m[5] * b, m[6] * b))
