"""Q2053: the search against the printed result, on the cubic net and on the four-port net.
Q2059: what a unit with two states brings home from a loop if every wall turns it by half a turn about the line across.
"""
import bl_common as bl
import numpy as np

rng = np.random.default_rng(53)


def facings(net):
    """Half a turn about the line across, for each wall."""
    line = net.way / np.linalg.norm(net.way, axis=1)[:, None]
    return 1j * np.einsum("wa,axy->wxy", line, bl.PAULI)


def round_loops(net, u):
    """What each loop multiplies the two states by, starting at its first voxel."""
    out = []
    for r in range(net.loops.shape[0]):
        w, sg = net.loops.indices[net.loops.indptr[r]:net.loops.indptr[r + 1]], net.loops.data[net.loops.indptr[r]:net.loops.indptr[r + 1]]
        ends = np.where(sg[:, None] > 0, net.ends[w], net.ends[w][:, ::-1])
        left, at, M = list(range(len(w))), ends[0, 0], np.eye(2)
        while left:
            k = next(k for k in left if ends[k, 0] == at)
            M = (u[w[k]] if sg[k] > 0 else u[w[k]].conj().T) @ M
            at = ends[k, 1]
            left.remove(k)
        out.append(M)
    return np.array(out)


if __name__ == "__main__":
    for name, net, want in (("cubic net, loops of four", bl.cubic(4), .5), ("four-port net, loops of six", bl.four_port(2), 0.)):
        got = []
        for _ in range(12):
            x, _ = bl.settle_phases(net, rng.random(len(net.hop)) * 2 * np.pi)
            got.append((bl.energy(net, np.exp(1j * x)), np.abs(np.abs(net.turns(x)) - want).max()))
        got.sort()
        none = bl.energy(net, np.ones(len(net.hop), complex))
        print("%s: best of 12 starts %.4f hops a voxel (evenness %.4f), none %.4f (%.4f); the turn differs from %g by at most %.1e; %d of 12 starts end there" %
              (name, got[0][0], bl.evenness(net, got[0][0]), none, bl.evenness(net, none), want, got[0][1], sum(g[0] < got[0][0] + 1e-6 for g in got)))
    cub = bl.cubic(4)
    u = facings(cub)
    print("cubic net, facings: round every square both states come back times -1, within %.1e" % np.abs(round_loops(cub, u) + np.eye(2)).max())
    # turn each voxel's own two states by half turns about x, y, z, as often as it lies steps along x, y, z
    power = np.linalg.matrix_power
    own = np.array([power(1j * bl.PAULI[0], x) @ power(1j * bl.PAULI[1], y) @ power(1j * bl.PAULI[2], z) for x, y, z in np.rint(cub.places).astype(int)])
    seen = own[cub.ends[:, 1]].conj().transpose(0, 2, 1) @ u @ own[cub.ends[:, 0]]
    sign = seen[:, 0, 0].real
    print("   seen that way each wall only gives a plain sign, the same to both states, within %.1e; round every square the signs make half a turn: %s" %
          (np.abs(seen - sign[:, None, None] * np.eye(2)).max(), bool(np.abs(np.abs(cub.turns(np.angle(sign.astype(complex)))) - .5).max() < 1e-12)))
    k = rng.random((5, 3))
    two, one = np.linalg.eigvalsh(bl.table(cub, u, k)), np.linalg.eigvalsh(bl.table(cub, sign.astype(complex), k))
    print("   and the levels at five waves thrown at random are those of the belt's sign, each twice, within %.1e" % np.abs(two - np.repeat(one, 2, axis=1)).max())
    worst = [0, 0]
    seams = 0
    for seed, n in ((1, 48), (2, 56), (3, 64), (4, 72), (5, 80), (6, 96)):
        net = bl.foam(n, seed)
        M = round_loops(net, facings(net))
        seams += len(M)
        e = np.angle(np.linalg.eigvals(M)) / (2 * np.pi)
        axis = np.einsum("kab,xba->kx", M, bl.PAULI).imag / 2
        first = net.loops.indices[net.loops.indptr[:-1]]
        second = net.loops.indices[net.loops.indptr[:-1] + 1]
        up = np.cross(net.way[first], net.way[second])
        worst[0] = max(worst[0], np.abs(np.sort(e, axis=1) - [-.25, .25]).max())
        worst[1] = max(worst[1], np.abs((axis * up).sum(1) / np.linalg.norm(up, axis=1)).max())
    print("six foams, %d seams of three: one state comes back a quarter turn to the left, the other a quarter turn to the right, within %.1e turns; the line of the turn lies in the plane of the three voxels, within %.1e" % (seams, *worst))
