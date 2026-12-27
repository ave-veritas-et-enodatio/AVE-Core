"""The top speed of a light electron on foams whose voxels tremble, for values held (Q1466). Two halves, hop by half a wall's area times the spin along its way, a
second tie by r/2 times area over gap. Held: what sits on a voxel stays on it. Second order, as for light; an electron's level is of first order in time, so its waves
under nought take part with the other sign (they are filled).

oz_electron.py kind voxels first count     writes out/electron_<kind>_<voxels>_<first>.json"""
import json
import os
import sys
import time
from multiprocessing import Pool

import oz_lib as oz                                                                                           # first: it holds numpy to one core each
import numpy as np
from oz_moving import INERTIAS

SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
KS = (0.1, 0.2)


def table(net, hop, tie, k):
    """hop: ne x 3 (a's outward area vector over the root of the rooms), tie: ne (off the diagonal), with diagonal entries by voxel -> 4n x 4n"""
    n, (off, da) = net.n, tie
    ph = np.exp(1j * (net.Lvec @ k))
    P, W = np.zeros((n, 2, n, 2), complex), np.zeros((n, n), complex)
    h = np.einsum("ec,cst->est", -0.5j * hop, SIG) * ph[:, None, None]
    np.add.at(P.transpose(0, 2, 1, 3), (net.a, net.b), h)
    np.add.at(P.transpose(0, 2, 1, 3), (net.b, net.a), h.conj().transpose(0, 2, 1))
    np.add.at(W, (net.a, net.b), -off * ph)
    np.add.at(W, (net.b, net.a), -off * ph.conj())
    W[np.diag_indices(n)] += da
    P, W = P.reshape(2 * n, 2 * n), np.kron(W, np.eye(2))
    return np.block([[P, W], [W, -P]])


def one(job):
    kind, n, seed, r = job
    x, side = oz.foams(kind, n, 1, seed)[0]
    net = oz.Net(x, side)
    a, b, V = net.a, net.b, net.V
    root = np.sqrt(V[a] * V[b])
    G = 0.5 * r * net.A / net.L
    diag = lambda g: np.bincount(a, g / V[a], n) + np.bincount(b, g / V[b], n)
    rng = np.random.default_rng(1000 + seed)
    k0 = 0.1 * oz.ways(rng, 1)[0]
    dV = oz.plain_turns(net, net.plain_waves(k0), False, k0)[1]              # n x 3 x n
    out = {}
    for K in KS:
        for d in oz.ways(rng, 2):
            k = K * d
            H = table(net, net.Avec / root[:, None], (G / root, diag(G)), k)
            E, y = np.linalg.eigh(H)
            up = 2 * n                                                       # as many under nought as over it
            long = [up, up + 1]
            assert abs(E[up] / K - 1) < 0.05 and E[up + 2] > 1.5 * K, E[up - 2:up + 4]
            g2 = np.zeros((2, 4 * n))
            for i in range(n):
                for c in range(3):
                    du = (np.eye(3)[c] - net.u * net.u[:, [c]]) / net.L[:, None] * ((b == i).astype(float) - (a == i))[:, None]
                    dA = net.dA[:, i, c]
                    share = -0.5 * (dV[i, c, a] / V[a] + dV[i, c, b] / V[b])
                    dhop = (dA[:, None] * net.u + net.A[:, None] * du + share[:, None] * net.Avec) / root[:, None]
                    dG = 0.5 * r * (dA / net.L - net.A / net.L ** 2 * net.dL[:, i, c])
                    ddiag = diag(dG) - np.bincount(a, G / V[a] ** 2 * dV[i, c, a], n) - np.bincount(b, G / V[b] ** 2 * dV[i, c, b], n)
                    dH = table(net, dhop, ((dG + share * G) / root, ddiag), k)
                    g2 += np.abs(y[:, long].conj().T @ dH @ y) ** 2
            keep = np.ones(4 * n, bool)
            keep[[up - 2, up - 1, up, up + 1]] = False
            for M in INERTIAS:
                rate, u2 = oz.sway(M)
                e, s = np.abs(E[keep]), np.sign(E[keep])
                v = [-u2 * (g2[o][keep] * s * (1 / (rate + e - s * E[l]) - 1 / (e - s * E[l]))).sum() for o, l in enumerate(long)]
                out.setdefault(M, []).append((K, 2 * np.mean(v) / np.mean(E[long])))
    gain = {}
    for M, rows in out.items():
        p, q = (np.mean([v for K, v in rows if K == t]) for t in KS)
        gain[str(M)] = float(p - (q - p) * KS[0] ** 2 / (KS[1] ** 2 - KS[0] ** 2))
    return gain


if __name__ == "__main__":
    kind, n, first, count = sys.argv[1], *map(int, sys.argv[2:5])
    t0, got = time.time(), {}
    for r in (0.81, 1.01):
        with Pool(4) as pool:
            rows = pool.map(one, [(kind, n, s, r) for s in range(first, first + count)], chunksize=1)
        got[str(r)] = {M: (float(np.mean([q[M] for q in rows])), float(np.std([q[M] for q in rows]) / np.sqrt(max(count - 1, 1)))) for M in rows[0]}
        print(f"{kind}, {count} foams of {n}, second tie {r}: the square of a held electron's top speed gains", {M: f"{v[0]:.3f} +- {v[1]:.3f}" for M, v in got[str(r)].items()}, f"{time.time() - t0:.0f} s", flush=True)
    json.dump(got, open(os.path.join(oz.OUT, f"electron_{kind}_{n}_{first}.json"), "w"), indent=1)
