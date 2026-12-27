"""Up and down in turn: a pair of neighbors, and all voxels. Lines Q2541 and Q2542, on the four-port net.

pair TIED    voxel A holds +Q, its neighbor B holds -Q, every other voxel neutral. Bent loads on a cluster round the middle of the contact. For each push the least level
             that is left between the filled and the empty ones, from the answer at rest: a level at nought would let one half of a pair go
all TIED     the two kinds of voxel at +V/2 and -V/2: charge, store and the least gap over the whole zone
Writes out/pair_<tied>.txt, out/turn_<tied>.txt and .json"""
import json
import sys
import time
from multiprocessing import Pool

from kn_curve import SHARES, ready
from kn_lib import *


class Pair:
    """a cluster without use of symmetry; the voltages of A's side and B's are equal and opposite"""

    def __init__(s, net, D, most, m=8, n=12, pool=None):
        s.net, s.D = net, D; mid = net.e[0] / 2; s.C, s.K, _ = net.near(most, center=mid); s.r = net.place(s.C, s.K); s.N = len(s.C); do = pool.map if pool else map; o, u = beats(-9, 12, .75)
        s.G = list(do(_reach, [(net, t, 1j * o, s.C, s.K, n) for t, _ in net.row(m)])); s.w = [u * w for _, w in net.row(m)]; s.pool = pool; s.sq = SQUARES
        s.Dcc = D.table(s.r, s.K, s.r, s.K) / s.sq; s.chi = s.charge(np.zeros(s.N))[1]; s.rest = [reach(net, t, [0.], s.C, s.K, 14)[0] for t in (np.pi, np.pi / 2, 1e-9)]
        s.a = int(np.argmin(np.linalg.norm(s.r, axis=1))); s.b = int(np.argmin(np.linalg.norm(s.r - net.e[0], axis=1)))

    def charge(s, V):
        jobs = [(j, b * V) for _, b in MIX for j in range(len(s.G))]; got = list(map(s._one, jobs)); q, J, i = 0., 0., 0
        for a, b in MIX:
            for _ in s.G: q = q + a * b * got[i][0]; J = J + a * b * b * got[i][1]; i += 1
        return q, J

    def _one(s, job):
        j, v = job; G, w, m = s.G[j], s.w[j], s.N; X = np.linalg.solve(np.eye(4 * m) - G * np.repeat(v, 4)[None, None, :], G)
        return -np.einsum("n,nii->i", w, X).real.reshape(m, 4).sum(1), -np.einsum("n,nij->ij", w, (X * X.swapaxes(1, 2)).real).reshape(m, 4, m, 4).sum((1, 3))

    def solve(s, Q, V, tol=1e-7):
        for turn in range(40):
            q, J = s.charge(V); bent = q - s.chi @ V; F = V - s.Dcc @ (Q - bent); e = abs(F).max()
            if e < tol: return V, bent
            d = np.linalg.solve(np.eye(s.N) + s.Dcc @ (J - s.chi), F); V = V - d * min(1., .8 / max(abs(d).max(), 1e-12))
        raise RuntimeError("no rest %.1e" % e)

    def least(s, V, charge=1.):
        """least size of a level in the cluster's reach, for three waves of the row: levels solve det(1 - V G(E)) = 0; here how far 1 - V G(0) is from being singular"""
        return [float(np.linalg.svd(np.eye(4 * s.N) - np.repeat(charge * V, 4)[:, None] * g, compute_uv=False)[-1]) for g in s.rest]


def _reach(job): net, t, z, C, K, n = job; return reach(net, t, z, C, K, n)


def gap(net, r, C, K, V, t, n=6):
    """the levels themselves: a closed block of n^3 cells with the pair in its middle; the two next to nought"""
    c = np.array(list(itertools.product(range(n), repeat=3))); at = {tuple(x): i for i, x in enumerate(c)}; N = len(c); H = np.zeros((8 * N, 8 * N), complex); big = 1 + 2 * net.ports * np.cos(t)
    own = net.store * np.kron(Z, ONE) + 2 * net.wound * np.sin(t) * np.kron(Y, ONE); hop = [(0, 0, 0), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]      # e_b = e_0 - (cell edge b)
    for i, x in enumerate(c):
        for a in (0, 1): H[8 * i + 4 * a:8 * i + 4 * a + 4, 8 * i + 4 * a:8 * i + 4 * a + 4] = own
        for b, h in enumerate(hop):
            y = x + h; j = at[tuple(y % n)]; f = np.prod(np.where((y < 0) | (y >= n), -1., 1.)); H[8 * i:8 * i + 4, 8 * j + 4:8 * j + 8] += f * big * net.step[b]; H[8 * j + 4:8 * j + 8, 8 * i:8 * i + 4] += f * big * net.step[b].conj().T
    for x, k, v in zip(C, K, V):
        i = at[tuple(x % n)]; H[range(8 * i + 4 * k, 8 * i + 4 * k + 4), range(8 * i + 4 * k, 8 * i + 4 * k + 4)] += v
    e = np.linalg.eigvalsh(H); return e[4 * N - 1], e[4 * N]


def pair(tied):
    out, res, t0 = [], [], time.time()
    with Pool(4) as pool: net, D = ready(tied, pool); p = Pair(net, D, 26, pool=pool)
    say(out, "tied part %g, two neighbors pushed up and down alike, bent loads on %d voxels" % (tied, p.N)); Q = np.zeros(p.N); Q[p.a], Q[p.b] = 1, -1; V = np.zeros(p.N); last = None
    for q in (1, 25, 50, 75, 100, 125, 150, 175, 200, 250, 300):
        V, bent = p.solve(q / SHARES * Q, V if last is None else V * q / last); last = q; g = [gap(net, None, p.C, p.K, V, t) for t in (np.pi, np.pi / 2, 1e-9)]; res.append([q, V[p.a], V[p.b]] + p.least(V) + [x for y in g for x in y])
        say(out, "  %3d charges on each: voltages %.4f and %.4f hops; distance of 1 - V G from singular, three waves %s; levels next to nought in a closed block %s   %.0f s" % (q, V[p.a], V[p.b], np.round(res[-1][3:6], 4), np.round(res[-1][6:], 3), time.time() - t0))
    keep(out, "pair_%g.txt" % tied); json.dump(res, open(os.path.join(OUT, "pair_%g.json" % tied), "w"), indent=1)


def _turn(job):
    net, t, n, volts = job; k = net.wave_numbers(n); H = net.H(k, t); P = np.diag([1.] * 4 + [-1.] * 4) / 2; rows = []
    for v in volts: e, U = np.linalg.eigh(H + v * P); rows.append([-2 * np.einsum("kiv,ij,kjv->", U[:, :, :4].conj(), P, U[:, :, :4]).real / len(k) / 2, (e[:, 4] - e[:, 3]).min()])
    return rows


def turn_all(tied):
    out = []; net = FourPorts(tied); volts = np.arange(0, 24.01, .5)
    with Pool(4) as pool: got = [np.array(pool.map(_turn, [(net, t, n, volts) for t, _ in net.row(12)])) for n in (12, 16)]
    q = [g[:, :, 0].mean(0) for g in got]; least = got[0][:, :, 1].min(0); mix = lambda z: sum(a * b * np.interp(b * volts, volts, z) for a, b in MIX); store = np.gradient(q[0], volts)
    j = int(np.argmax(store)); say(out, "tied part %g, all voxels, +V/2 on one kind and -V/2 on the other: for waves of charge one the store grows %.2f times, up to %.2f hops a contact; there a voxel has taken %.2f of 2 charges a wave; finer set of waves changes the charge by %.1e"
                                          % (tied, store[j] / store[0], volts[j], q[0][j], abs(q[1] - q[0]).max())); say(out, "  the least gap between filled and empty levels anywhere: %.3f hops at rest, never less than %.3f" % (least[0], least.min()))
    m = mix(q[0]) * SHARES; say(out, "  known mix, 15 waves a side: charges on each voxel at 2, 4, 6, 8, 12 hops: %s" % np.round(np.interp([2, 4, 6, 8, 12], volts, m), 1))
    keep(out, "turn_%g.txt" % tied); json.dump(dict(volts=volts.tolist(), charge=m.tolist(), one=q[0].tolist(), gap=least.tolist()), open(os.path.join(OUT, "turn_%g.json" % tied), "w"), indent=1)


if __name__ == "__main__": {"pair": pair, "all": turn_all}[sys.argv[1]](float(sys.argv[2]))
