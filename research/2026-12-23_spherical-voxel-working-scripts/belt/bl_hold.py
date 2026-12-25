"""Q2061: what holds the turn of a loop? Each voxel gets a level of its own, up to half a hop, and the filled levels choose anew."""
import bl_common as bl
import numpy as np

rng = np.random.default_rng(61)


def ring(n, turn, level):
    """Energy of n charges on a lone ring of n voxels with two states each: the lower half of the levels is filled."""
    H = np.zeros((len(turn), n, n), complex)
    for i in range(n):
        H[:, (i + 1) % n, i] -= np.exp(2j * np.pi * turn / n)
    H = H + H.conj().transpose(0, 2, 1)
    H[:, range(n), range(n)] += level
    e = np.sort(np.repeat(np.linalg.eigvalsh(H), 2, axis=1), axis=1)
    return e[:, :n].sum(1)


if __name__ == "__main__":
    fine = np.linspace(0, 1, 20001)
    print("lone rings, two states a voxel, half filled: best turn when all voxels are alike | and with levels of their own up to half a hop, five draws")
    for n in (3, 4, 5, 6, 8):
        own = []
        for k in range(6):
            level = rng.uniform(-.5, .5, n) if k else np.zeros(n)
            half = fine <= .5 + 1e-12                            # the other half gives the same, the other way round
            own.append(fine[half][np.argmin(ring(n, fine[half], level))])
        print("   ring of %d: %.4f | %s" % (n, own[0], " ".join("%.4f" % x for x in own[1:])))
    cub = bl.cubic(4)
    for what in ("levels up to half a hop", "hops of 0.7 to 1.3", "both"):
        worst, best = [], []
        for _ in range(4):
            cub.level = rng.uniform(-.5, .5, cub.n) if what != "hops of 0.7 to 1.3" else None
            cub.hop = rng.uniform(.7, 1.3, len(cub.ends)) if what != "levels up to half a hop" else np.ones(len(cub.ends))
            got = []
            for _ in range(3):
                x, _ = bl.settle_phases(cub, rng.random(len(cub.hop)) * 2 * np.pi, waves=cub.waves)
                got.append((bl.energy(cub, np.exp(1j * x)), np.abs(np.abs(cub.turns(x)) - .5).max()))
            worst.append(min(got)[1])
        print("cubic net, %s: the turn round a square differs from a half by at most %.1e, over four draws" % (what, max(worst)), flush=True)
    for seed, n in ((1, 48), (2, 56), (3, 64)):
        net = bl.foam(n, seed)
        x = np.load(bl.HERE / "out" / ("random_%d.npz" % seed))["x"]
        x, _ = bl.settle_phases(net, x)
        still, _ = bl.settle_phases(net, x + 1e-3 * rng.normal(size=len(x)))
        gone = lambda a, b: np.abs((net.turns(a) - net.turns(b) + .5) % 1 - .5)
        base = gone(still, x)
        net.level = rng.uniform(-.5, .5, n)
        new, _ = bl.settle_phases(net, x)
        print("foam %d: the turns round the seams move by %.4f on average, by %.3f at most (left alone and jogged: %.1e)" % (seed, gone(new, x).mean(), gone(new, x).max(), base.mean()), flush=True)
