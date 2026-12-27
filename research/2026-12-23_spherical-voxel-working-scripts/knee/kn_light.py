"""When does the light wave, which stands for the electron, give way? Line Q2539, on the four-port net.

The voltages of a pushed patch come from kn_curve's way (loads of the known mix, every other voxel neutral). The light wave feels them as far as they reach, so its first
level is looked for on a whole block of n x n x n cells with the voltage everywhere, by repeated use of the wave's own answer at rest (Lanczos and Fourier sums).
"near" is the largest value of voltage times answer at rest: at 1 the first level is at nought. It goes in step with the voltage.
near TIED     for 1, 5, 17 and 35 voxels: near at a row of pushes and on growing blocks
kelvin        the same on Kelvin's foam for 1 and 15 voxels, and the heavy loads for a patch of 15 (added after)
Writes out/light_<tied>.txt and .json"""
import json
import sys
import time
from multiprocessing import Pool

from kn_curve import SHARES, ready
from kn_lib import *
from scipy.sparse.linalg import LinearOperator, eigsh                                                          # after kn_lib, which sets one thread for each process


class Block:
    """a block of n^3 cells; voltages by the nearest picture of each voxel; waves change sign around the block, so that none stands still"""

    def __init__(s, net, n, t=None):
        s.net, s.n = net, n; z = len(net.tau); k = net.wave_numbers(n); f = np.exp(1j * k @ (net.tau[:, None] - net.tau[None]).reshape(-1, 3).T).reshape(-1, z, z)
        G = -np.linalg.inv(net.H(k, t)).reshape(-1, z, 4, z, 4) * f[:, :, None, :, None]; s.G = G.reshape(n, n, n, 4 * z, 4 * z); x = np.arange(n); s.turn = np.exp(1j * np.pi * np.add.outer(np.add.outer(x, x), x) / n)[..., None]
        c = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3); s.r = np.empty((len(c), z, 3)); far = np.array(list(itertools.product((-2, -1, 0, 1), repeat=3))) * n
        for a in range(z):
            p = c @ net.cell + net.tau[a]; best = np.full(len(p), np.inf)
            for g in far @ net.cell: d = np.linalg.norm(p + g, axis=1); o = d < best - 1e-9; best[o] = d[o]; s.r[o, a] = (p + g)[o]

    def volts(s, cl, edge, full, Q, bent, cut=None):
        """voltage on every voxel: as worked on the edge's set, and by the far law outside"""
        give = (Q - bent) / cl.squares; r = s.r.reshape(-1, 3); V = np.zeros(len(r)); L = 1 / (4 * np.pi * cl.D.bulk); at = {tuple(np.round(p, 3) + 0.): full[j] for p, j in zip(edge.sort.r, edge.sort.label)}
        for j, o in enumerate(cl.sort.orbits):
            if abs(give[j]) > 1e-12:
                for i in o: V += give[j] * L / np.maximum(np.linalg.norm(r - cl.r[i], axis=1), .3)
        for i, p in enumerate(np.round(r, 3) + 0.):
            if p @ p < (np.linalg.norm(edge.sort.r, axis=1).max() + .1) ** 2 and tuple(p) in at: V[i] = at[tuple(p)]
        if cut: V[np.linalg.norm(r, axis=1) > cut] = 0
        return V.reshape(s.n, s.n, s.n, -1)

    def near(s, V, tol=1e-5):
        n = s.n; root = np.repeat(np.sqrt(V), 4, axis=3); shape = root.shape

        def f(x):
            y = root * x.reshape(shape); y = np.fft.fftn(y / s.turn, axes=(0, 1, 2)); y = np.matmul(s.G, y[..., None])[..., 0]; return (root * s.turn * np.fft.ifftn(y, axes=(0, 1, 2))).ravel()
        A = LinearOperator((root.size, root.size), matvec=f, dtype=complex); rng = np.random.default_rng(1); start = (root * (rng.normal(size=shape) + 1j * rng.normal(size=shape))).ravel()
        return float(eigsh(A, k=1, which="LA", tol=tol, v0=start, return_eigenvectors=False)[0])


def _near(job):
    n, V = job; return _B[n].near(V)


def near(tied):
    global _B
    out, res, t0 = [], {}, time.time(); heavy = json.load(open(os.path.join(OUT, "curve_patch_%g.json" % tied))) if os.path.exists(os.path.join(OUT, "curve_patch_%g.json" % tied)) else {}; heavy["1"] = json.load(open(os.path.join(OUT, "curve_one_%g.json" % tied)))
    sizes = (16, 24, 32)
    with Pool(4) as pool: net, D = ready(tied, pool); sets = {n: Cluster(net, D, m, pool=pool) for n, m in ((1, 47), (5, 47), (17, 87), (35, 99))}
    speed = 4 / 3 * tied; strength = 1 / (4 * np.pi * D.bulk * speed) / (SHARES * SQUARES); _B = {n: Block(net, n) for n in sizes}
    say(out, "tied part %g: light's strength on this net, from the loads' own store, 1/%.2f; %.0f s" % (tied, 1 / strength, time.time() - t0)); res["one over strength"] = 1 / strength
    with Pool(4) as pool:
        for n, cl in sets.items():
            if str(n) not in heavy: continue
            ed = Edge(cl, 191, [net.first]); inside = np.cumsum(cl.count) <= n; p = inside / n; top = heavy[str(n)]["charges"] / SHARES; jobs, tag = [], []; V = None
            for x in (.5, .7, .85, .97):
                V, bent, _ = cl.solve(x * top * p, V); full = ed.volts(V, x * top * p, bent)
                for m in sizes: jobs.append((m, _B[m].volts(cl, ed, full, x * top * p, bent))); tag.append((x * top * SHARES, m))
            got = pool.map(_near, jobs, chunksize=1); say(out, "%2d voxels, heavy loads give way at %.1f charges" % (n, top * SHARES)); res[n] = []
            for i in range(0, len(tag), len(sizes)): say(out, "   push %6.2f charges, times strength %.3f: near on blocks of %s cells a side %s" % (tag[i][0], tag[i][0] * strength, sizes, np.round(got[i:i + len(sizes)], 4))); res[n].append([tag[i][0], tag[i][0] * strength] + list(got[i:i + len(sizes)]))
            say(out, "   %.0f s" % (time.time() - t0))
    keep(out, "light_%g.txt" % tied); json.dump(res, open(os.path.join(OUT, "light_%g.json" % tied), "w"), indent=1)


def kelvin():
    global _B
    out, res, t0, sizes = [], {}, time.time(), (16, 24, 32); net = Kelvin(.812)
    with Pool(4) as pool: D = Coulomb(net, net.row(6), nq=8, nk=14, pool=pool); cl = Cluster(net, D, 59, m=6, n=18, pool=pool)
    ed = Edge(cl, 169, [1e-9], n=20); _B = {n: Block(net, n) for n in sizes}; share = 111.3 / (4 * np.pi * D.bulk * SQUARES); say(out, "%s, tie %g: %.1f shares of the mix make 1/111.3; %.0f s" % (net.name, net.tie, share, time.time() - t0))
    with Pool(4) as pool:
        for n, start in ((1, .55), (15, 1.)):
            inside = np.cumsum(cl.count) <= n; assert cl.count[inside].sum() == n; p = inside / n; Q, full, near_, V, bent = first_pair(cl, ed, p, start); say(out, "%2d voxels: heavy loads give way at %.2f charges, voltage in the middle %.3f beats" % (n, Q * share, V[0])); jobs, tag, V = [], [], None
            for x in (.6, .8, 1.) if n == 1 else (.5, .7, .85):
                V, bent, _ = cl.solve(x * Q * p, V); full = ed.volts(V, x * Q * p, bent)
                for m in sizes: jobs.append((m, _B[m].volts(cl, ed, full, x * Q * p, bent))); tag.append(x * Q * share)
            got = pool.map(_near, jobs, chunksize=1); res[n] = dict(heavy=Q * share, light=[])
            for i in range(0, len(tag), len(sizes)): say(out, "   push %6.2f charges: near of the light wave on blocks of %s cells a side %s" % (tag[i], sizes, np.round(got[i:i + len(sizes)], 4))); res[n]["light"].append([tag[i]] + list(got[i:i + len(sizes)]))
    say(out, "%.0f s" % (time.time() - t0)); keep(out, "light_kelvin.txt"); json.dump(res, open(os.path.join(OUT, "light_kelvin.json"), "w"), indent=1)


if __name__ == "__main__": kelvin() if sys.argv[1] == "kelvin" else near(float(sys.argv[2]))
