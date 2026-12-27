"""A second way for the count on the four-port net: a closed block of voxels by its own levels, no sums over imaginary beats, no cluster in an endless net.

The voltages of the first way are laid on the block (the net's own Coulomb law beyond the cluster). Then: how much charge does each voxel give off, counted from the filled
levels, and where does the first level lie? The push has to come out on the pushed voxel, nothing on the others, and the level at nought.
usage: kn_second.py TIED N VOXELS      N: cells along each side, 2 N^3 voxels. VOXELS: 1 or 5, pushed alike     Writes out/second_<..>.json"""
import json
import sys
import time
from multiprocessing import Pool

from kn_curve import SHARES, ready
from kn_lib import *


def block(net, N, t, twist):
    """levels' matrix of a closed block, the levels turned by `twist` (three angles) each time round"""
    c = np.array(list(itertools.product(range(N), repeat=3))); at = lambda x: (x[:, 0] % N * N + x[:, 1] % N) * N + x[:, 2] % N; n = len(c); H = np.zeros((2 * n, 4, 2 * n, 4), complex)
    big = 1 + 2 * net.ports * np.cos(t); own = net.store * np.kron(Z, ONE) + 2 * net.wound * np.sin(t) * np.kron(Y, ONE)
    for v in range(2 * n): H[v, :, v, :] = own
    for b in range(4):
        to = c.copy()
        if b: to[:, b - 1] -= 1
        j = n + at(to); ph = np.exp(1j * (np.floor_divide(to, N) @ twist)); M = big * ph[:, None, None] * net.step[b]; H[np.arange(n), :, j, :] += M; H[j, :, np.arange(n), :] += M.conj().swapaxes(1, 2)
    return H.reshape(8 * n, 8 * n)


def _levels(job):
    net, N, t, twist, v = job; e, U = np.linalg.eigh(block(net, N, t, twist) + np.diag(np.repeat(v, 4))); h = len(e) // 2; return 2 - (abs(U[:, :h].reshape(-1, 4, h)) ** 2).sum((1, 2)), e[h - 1], e[h]


if __name__ == "__main__":
    tied, N, many = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); out, t0 = [], time.time()
    with Pool(4) as pool:
        net, D = ready(tied, pool); cl = Cluster(net, D, 87, pool=pool); ed = Edge(cl, 99, [net.first]); inside = np.cumsum(cl.count) <= many; p = inside / many
        Q, full, near, V, bent = first_pair(cl, ed, p, .5 * tied if many == 1 else .7 * tied, tol=1e-5); c = np.array(list(itertools.product(range(N), repeat=3))); s = np.array(list(itertools.product((-1, 0, 1), repeat=3))) * N
        C = np.concatenate([c, c]); K = np.repeat([0, 1], len(c)); r = net.place(C[:, None] + s[None], K[:, None]); pick = np.linalg.norm(r, axis=2).argmin(1); r = r[np.arange(len(C)), pick]
        volts = cl.table(r, K) @ (Q * p - bent); say(out, "tied part %g, %d pushed alike with %.3f charges in all; block of %d voxels, voltages from %.3f down to %.3f hops; %.0f s" % (tied, many, Q * SHARES, len(C), volts.max(), volts.min(), time.time() - t0))
        ways = np.array([[1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1]]) * np.pi / 2; m = 8; jobs, tags = [], []
        for t, w in net.row(m):
            for a, b in MIX:
                for x in ways: jobs.append((net, N, t, x, b * volts)); tags.append(w * a * b / len(ways))
        q = sum(g * z[0] for g, z in zip(tags, pool.map(_levels, jobs, chunksize=1))); d = np.round(np.linalg.norm(r, axis=1), 4); shells = np.unique(d)[:6]
        say(out, "  charge given off, from the filled levels: %.3f on the pushed ones (the push is %.3f there); shell by shell on each voxel, electron charges: %s; %.0f s" % (q[d <= (0 if many == 1 else 1.001)].sum() * SHARES, Q * SHARES, ["%.3f" % (q[d == x].mean() * SHARES) for x in shells], time.time() - t0))
        top = pool.map(_levels, [(net, N, np.pi, x, volts) for x in ways]); say(out, "  the wave t = pi of charge one: uppermost filled level %+.4f, lowest empty %+.4f hops; %.0f s" % (max(z[1] for z in top), min(z[2] for z in top), time.time() - t0))
    keep(out, "second_%g_%d_%d.txt" % (tied, N, many))
    json.dump(dict(charges=Q * SHARES, got=[float(q[d == x].mean() * SHARES) for x in shells], shells=shells.tolist(), level=[max(z[1] for z in top), min(z[2] for z in top)]), open(os.path.join(OUT, "second_%g_%d_%d.json" % (tied, N, many)), "w"), indent=1)
