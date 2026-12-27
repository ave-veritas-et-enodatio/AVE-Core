"""Q2729 and Q2730: nets of corners without a stop, every lane written out, against the equation for the corners alone. Writes out/lanes_<kind>.json.

Lanes: each seam has four, one for each half and each way. One tick: what is on a lane at its end goes over into the lanes that leave there (ho_corner.passes, the
triangle's strengths). With times of their own on the seams a level is an E at which the table of all lanes, each with its phase E tau, has the number one.
corners(net, tau, E, k)   4N x 4N, nought on the corner amplitudes of a level E: the equation of section 3e of the test note, at a quarter turn"""
import json
import os
import sys
import time

import ho_corner as hc
import ho_net as ho
import numpy as np


def lanes(net, theta, k=None):
    """C X: lanes (seam, half, way) at the start of their run -> the same one tick later, without the phase of the run; way 0 is a to b"""
    seam, other, sign = ho.ports(net)
    M, N = net["M"], net["N"]
    ix = lambda e, h, way: 4 * e + 2 * h + way
    U = np.zeros((4 * M, 4 * M), complex)
    turn = np.ones(M) if k is None else np.exp(1j * net["length"] * (net["n"] @ np.asarray(k)))      # what a wave k picks up from a to b
    for c in range(N):
        n, w = net["n"][seam[c]] * sign[c][:, None], net["w"][seam[c]]
        S = gauge(n, sign[c], hc.corner(n, w, theta))
        away = (sign[c] < 0).astype(int)                                  # way of a lane that leaves c: 0 if c is the seam's a
        inn = np.concatenate([ix(seam[c], h, 1 - away) for h in (0, 1)])
        out = np.concatenate([ix(seam[c], h, away) for h in (0, 1)])
        ph = np.concatenate([np.where(sign[c] > 0, turn[seam[c]], turn[seam[c]].conj())] * 2)        # what comes in from the other end, seen from here
        U[np.ix_(out, inn)] += S * ph[None]
    return U


def gauge(n, sign, S):
    """ho_corner writes every half unit from the way out of its corner. On a net one lane has two corners: write both from the way a to b."""
    f, g = hc.up(n)
    F, G = hc.up(n * sign[:, None])                                       # |a to b>, |b to a>
    pf = np.where(sign > 0, (F.conj() * f).sum(1), (G.conj() * f).sum(1))     # |n> = phase x the lane's own
    pg = np.where(sign > 0, (G.conj() * g).sum(1), (F.conj() * g).sum(1))
    o = np.concatenate([pf, pg])                                          # forward half leaves as |n>, backward half as |-n>
    i = np.concatenate([pg, pf])
    return o[:, None] * S * i.conj()[None]


def corners(net, tau, E, k=None, w=None):
    """dense, 4N x 4N on (half, corner, up or down) in the halves of section 3e"""
    a, b, N, w = net["a"], net["b"], net["N"], net["w"] if w is None else w
    W = np.zeros(N)
    np.add.at(W, a, w), np.add.at(W, b, w)
    ph = np.ones(len(a)) if k is None else np.exp(1j * net["length"] * (net["n"] @ np.asarray(k)))
    ns = np.einsum("ei,ist->est", net["n"], ho.SIG)
    f = w / np.sqrt(W[a] * W[b]) / np.cos(E * tau) * ph
    J = np.einsum("e,hg,st->ehsgt", f, ho.TX, ho.S0) + np.einsum("e,hg,est->ehsgt", f, 1j * ho.TY, ns)
    D = np.zeros((N, 2, 2, N, 2, 2), complex)
    v = D.transpose(0, 3, 1, 2, 4, 5)
    np.add.at(v, (a, b), J)
    np.add.at(v, (b, a), J.conj().transpose(0, 3, 4, 1, 2))
    tan = np.tan(E * tau)
    for c, s in ((a, 1), (b, -1)):
        loc = np.einsum("e,hg,st->ehsgt", w / W[c] * tan, np.eye(2), ho.S0) + s * np.einsum("e,hg,est->ehsgt", w / W[c] * tan, ho.TZ, ns)
        np.add.at(v, (c, c), loc)
    i = np.arange(N)
    v[i, i] -= np.einsum("hg,st->hsgt", ho.TX, ho.S0)
    return D.reshape(4 * N, 4 * N)


if __name__ == "__main__":
    t = time.time()
    for kind, vox in ((k, dict(evened=18, fell=20)[k]) for k in sys.argv[1:] or ("evened", "fell")):
        net = ho.foam(kind, vox)
        k = np.array([0.31, -0.17, 0.23])
        row = dict(corners=net["N"], lanes=4 * net["M"])
        # ticks alike: every level of the lanes has to solve the corners' equation
        U = lanes(net, -np.pi / 2, k)
        row["lossless"] = float(abs(U.conj().T @ U - np.eye(len(U))).max())
        lam = np.linalg.eigvals(U)
        E = np.sort(-np.angle(lam))
        pick = E[np.abs(np.abs(E) - np.pi / 2) > 0.05][:: max(1, len(E) // 40)]
        one = np.ones(net["M"])
        # a wave that has run a time tau has the phase e^(i E tau); U holds the net's part, so U v = e^(-i E) v
        row["ticks_alike"] = float(max(abs(np.linalg.eigvalsh(corners(net, one, e, k))).min() for e in pick))
        # times by the seam's length: a level is an E with e^(iE tau) U having the number one
        tau = net["length"] / 3
        def misses(e):
            ph = np.repeat(np.exp(1j * e * tau), 4)
            z = np.linalg.eigvals(U * ph[None])
            return np.angle(z[np.argsort(abs(z - 1))[:6]])
        roots = []
        for start in (0.42, 1.9, 2.6):
            lo = start
            for _ in range(40):
                d = misses(lo)
                step = -d[0] / (tau * 1).mean()
                lo += np.clip(step, -0.05, 0.05)
                if abs(d[0]) < 1e-13:
                    break
            roots.append(float(lo))
        row["roots"] = roots
        row["times_by_length"] = float(max(abs(np.linalg.eigvalsh(corners(net, tau, e, k))).min() for e in roots))
        # the unused lanes' phase
        stuck = {}
        for deg in (0, 15, 30, 45, 60, 75, 90, 120, 150, 165, 180):
            e = np.sort(abs(np.angle(np.linalg.eigvals(lanes(net, -np.radians(deg))))))
            stuck[deg] = [int((e < 1e-7).sum()), float(e[e > 1e-7][0])]
        row["at_nought"] = stuck
        print(kind, json.dumps(row), f"{time.time()-t:.0f} s", flush=True)
        json.dump(row, open(os.path.join(ho.OUT, f"lanes_{kind}.json"), "w"), indent=1)
