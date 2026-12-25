"""Q2050, Q2051, Q2052. What light's noise at first order does to the electron on all parts, with a beat as
one more step. Light lives on contacts and seams; a part takes the mean phase of its corners.

First order: one wave of light given off and taken up again, plus the trembling of every hop, summed over
the waves q of a box of N a side (half a step off nought). Everything is in units of e^2 = 4 pi/137.

Usage: ap_noise.py cubic N [N ..] | grips N [N ..] | halfsteps N [N ..]      (four cores; each well under a minute)
       ap_noise.py reach       how strongly light joins levels that count with unlike signs, for long waves
"""
import itertools
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

import ap_nets as nets

E2 = 4 * np.pi / 137.036
STEP = 1e-4


class Hops:
    """A sum of hops with light's phase on them, each given from the row part's home."""

    def __init__(self, items, size, ties):
        self.row = np.array([h[0] for h in items])
        self.col = np.array([h[1] for h in items])
        self.off = np.array([h[2] for h in items], float)
        self.val = np.array([h[3] for h in items], complex)
        self.size, self.ties = size, ties
        w = [(i, a, o, c) for i, h in enumerate(items) for a, o, c in h[4]]
        self.hop = np.array([x[0] for x in w])
        self.tie = np.array([x[1] for x in w])
        self.at = np.array([x[2] for x in w], float)
        self.part = np.array([x[3] for x in w], float)

    def bare(self, k):
        k = np.atleast_2d(k)
        K = np.zeros((len(k), self.size, self.size), complex)
        ph = np.exp(1j * (k @ self.off.T)) * self.val
        for h, (r, c) in enumerate(zip(self.row, self.col)):
            K[:, r, c] += ph[:, h]
        return K

    def group(self, where):
        o, inv = np.unique(where, axis=0, return_inverse=True)
        return o, inv.reshape(-1)

    def right(self, K, R):
        """F(q)[tie, row, :] = V(K + q <- K; q) R, as a sum over few phases."""
        o, inv = self.group(self.at)
        W = np.zeros((len(o), self.ties, self.size, R.shape[1]), complex)
        RH = (self.val * np.exp(1j * (self.off @ K)))[:, None] * R[self.col]
        np.add.at(W, (inv, self.tie, self.row[self.hop]), self.part[:, None] * RH[self.hop])
        shape = W.shape[1:]
        W = W.reshape(len(o), -1)
        return lambda q: (np.exp(1j * (q @ o.T)) @ W).reshape(len(q), *shape)

    def left(self, K, L):
        """U(q)[tie, col, :] = L^T V(K <- K - q; q)."""
        o, inv = self.group(self.at - self.off[self.hop])
        W = np.zeros((len(o), self.ties, self.size, L.shape[1]), complex)
        LH = (self.val * np.exp(1j * (self.off @ K)))[:, None] * L[self.row]
        np.add.at(W, (inv, self.tie, self.col[self.hop]), self.part[:, None] * LH[self.hop])
        shape = W.shape[1:]
        W = W.reshape(len(o), -1)
        return lambda q: (np.exp(1j * (q @ o.T)) @ W).reshape(len(q), *shape)

    def trembling(self, q, D):
        """Sum over q of the mean square phase of each hop."""
        o, inv = self.group(self.at)
        ph = np.exp(-1j * (q @ o.T))
        P = np.zeros((len(self.row), self.ties, len(o)))
        np.add.at(P, (self.hop, self.tie, inv), self.part)
        out = 0
        for s in np.array_split(np.arange(len(q)), max(1, len(q) // 256)):
            v = np.einsum("hao,qo->qha", P, ph[s], optimize=True)
            out = out + np.einsum("qha,qab,qhb->h", v.conj(), D[s], v, optimize=True).real
        return out

    def with_factor(self, f):
        g = Hops.__new__(Hops)
        g.__dict__.update(self.__dict__)
        g.val = self.val * f
        return g


def hop_of(net):
    items = []
    for (c, f, off, v), path in zip(net.hops, net.paths):
        items.append((c, f, off, v, path))
        items.append((f, c, tuple(-x for x in off), -v, [(a, tuple(x - y for x, y in zip(o, off)), -g) for a, o, g in path]))
    return Hops(items, net.size, len(net.ties))


def light(net, q, xi=1.0):
    """The noise of the ties' phases for waves q, in units of e^2. xi is the choice light's phase leaves free."""
    s = net.start
    K = net.bloch(q)
    up = K[:, s[2]:s[3], s[1]:s[2]]
    down = K[:, s[1]:s[2], s[0]:s[1]]
    ct = lambda x: np.conj(np.swapaxes(x, 1, 2))
    T = ct(up) @ up + down @ ct(down) / xi
    w = np.sqrt(np.asarray(net.stores[1]))
    return np.linalg.inv(T) / (w[:, None] * w[None, :])


def box(N, n=4):
    x = 2 * np.pi * (np.arange(N) + 0.5) / N
    return np.stack(np.meshgrid(*[x] * n, indexing="ij"), -1).reshape(-1, n)


def dress(hop, net, K):
    """Long waves with what they drag along of the heavy ones, right and left."""
    P = net.even_waves()
    Q = np.linalg.svd(P, full_matrices=True)[0][:, P.shape[1]:]
    if Q.shape[1] == 0:
        return P.astype(complex), P.astype(complex)
    H = hop.bare(K)[0]
    X = np.linalg.inv(Q.T @ H @ Q)
    return P - Q @ (X @ (Q.T @ H @ P)), P - (P.T @ H @ Q @ X @ Q.T).T


def share(job):
    name, N, xi, part, of = job
    net = nets.cubic(4) if name == "cubic" else nets.twentyfour()
    hop = hop_of(net)
    q = box(N)[part::of]
    ways = {"0": np.zeros(4), "+": np.array([0, 0, 0, STEP]), "-": np.array([0, 0, 0, -STEP])}
    out = {w: 0 for w in ways}
    out["m"] = out["t"] = 0
    fun = {}
    for w, K in ways.items():
        R, L = dress(hop, net, K)
        fun[w] = hop.left(K, L), hop.right(K, R)
    for c in np.array_split(q, max(1, len(q) // 128)):
        D = light(net, c, xi)
        out["t"] = out["t"] + hop.trembling(c, D)
        for w, K in ways.items():
            G = np.linalg.inv(hop.bare(K - c))
            U, F = fun[w][0](c), fun[w][1](-c)
            DF = np.einsum("qba,qacx->qbcx", D, F, optimize=True)
            GF = G[:, None] @ DF
            out[w] = out[w] + np.einsum("qbcy,qbcx->yx", U, GF, optimize=True)
            if w == "0":
                out["m"] = out["m"] - np.einsum("qbcy,qbcx->yx", U, G[:, None] @ GF, optimize=True)
    return out


def total(pool, name, N, xi=1.0, of=16):
    res = pool.map(share, [(name, N, xi, i, of) for i in range(of)], chunksize=1)
    return {k: sum(r[k] for r in res) / N**4 for k in res[0]}


def shifts(net, hop, tot):
    """Slope along the beats, weight part, and the four levels of an electron at rest, in units of e^2."""
    P = net.even_waves()
    trem = hop.with_factor(-0.5 * tot["t"])
    G1 = {}
    for w, K in (("0", 0), ("+", STEP), ("-", -STEP)):
        K = np.array([0, 0, 0, K], float)
        R, L = dress(hop, net, K)
        G1[w] = L.T @ trem.bare(K)[0] @ R + tot[w]
    S = (G1["+"] - G1["-"]) / (2j * STEP)
    C = tot["m"]
    e = STEP * np.array([0, 0, 0, 1.0])
    slope = P.T @ ((hop.bare(e) - hop.bare(-e))[0] / (2j * STEP)) @ P
    ev, U = np.linalg.eigh(0.5 * (slope + slope.conj().T))
    U = U[:, ev > 0.5]
    H = U.conj().T @ (C - S) @ U
    return G1["0"], S, C, H, U


def degree_of_rest(net, U):
    """For each level at rest: how much of it sits on parts that lie in the room of one beat, by order."""
    forms = [I for p in range(5) for I in itertools.combinations(range(4), p)]
    room = np.array([sum(i < 3 for i in I) for I in forms])
    return forms, room


def tell(name, N, tot, xi):
    net = nets.cubic(4) if name == "cubic" else nets.twentyfour()
    hop = hop_of(net)
    G0, S, C, H, U = shifts(net, hop, tot)
    forms, room = degree_of_rest(net, U)
    lev, v = np.linalg.eig(H)
    who = (np.abs(U @ v) ** 2 / (np.abs(U @ v) ** 2).sum(0)).T @ np.eye(4)[room]
    order = np.argsort(who.argmax(1) * 10 + lev.real)
    lev, who = lev[order], who[order]
    print(f"{name}, box of {N}, light's free choice {xi}: mean square phase of a hop {tot['t'].min() * E2:.5f} to {tot['t'].max() * E2:.5f};"
          f" weight given to a weightless one {np.abs(G0).max() * E2:.0e} of a hop")
    print("   levels at rest, shift over weight: " + ", ".join(f"{x.real * E2:+.6f} ({['voxels', 'contacts', 'seams', 'corners'][w.argmax()]} {w.max():.2f})" for x, w in zip(lev, who))
          + f"; largest part that is not real {np.abs(lev.imag).max() * E2:.0e}; spread {np.ptp(lev.real) * E2:.3e}", flush=True)
    return lev.real


# ---- light on every half step of the cubic net

def share_half(job):
    N, part, of = job
    net = nets.cubic(4)
    index = {I: net.start[p] + i for p in range(5) for i, (_, I) in enumerate(net.cells[p])}
    bits = np.array([[int(m in I) for m in range(4)] for I in sorted(index, key=index.get)])
    q = box(N)[part::of]
    hop = hop_of(net)
    P = net.even_waves().astype(complex)
    # each hop runs on one half step: along mu, starting at the lower of its two ends (counted in half steps)
    mu, start = [], []
    for h in range(len(hop.row)):
        a, b = bits[hop.row[h]], bits[hop.col[h]] + 2 * hop.off[h]
        d = b - a
        assert np.abs(d).sum() == 1
        mu.append(int(np.abs(d).argmax())), start.append(np.minimum(a, b))
    mu, start = np.array(mu), np.array(start)
    sign = np.array([1.0 if (bits[r] + 0 < bits[c] + 2 * o).any() else -1.0 for r, c, o in zip(hop.row, hop.col, hop.off)])
    etas = np.array(list(itertools.product((0, 1), repeat=4)))
    ways = {"0": 0.0, "+": STEP, "-": -STEP}
    out = {w: 0 for w in ways}
    out["m"], tre = 0, 0
    for c in np.array_split(q, max(1, len(q) // 256)):
        for eta in etas:
            p = c / 2 + np.pi * eta                                         # phase for a half step
            D = 1 / (4 * np.sin(p / 2) ** 2).sum(1)
            tre = tre + D.sum() / 16
            for w, x in ways.items():
                K = np.array([0, 0, 0, x])
                G = np.linalg.inv(hop.bare(K - c))
                e_in = hop.val * np.exp(1j * (hop.off @ K)) * sign
                for m in range(4):
                    s = np.nonzero(mu == m)[0]
                    # right: V(K - q <- K; -q) P; left: P^T V(K <- K - q; q)
                    F = np.zeros((len(c), 16, 16), complex)
                    ph = np.exp(-1j * (p @ start[s].T)) * e_in[s]
                    U = np.zeros((len(c), 16, 16), complex)
                    pl = np.exp(1j * (p @ start[s].T)) * hop.val[s] * sign[s] * np.exp(1j * ((K - c) @ hop.off[s].T))
                    for j, h in enumerate(s):
                        F[:, hop.row[h]] += ph[:, j, None] * P[hop.col[h]]
                        U[:, :, hop.col[h]] += pl[:, j, None] * P[hop.row[h]]
                    GF = G @ F
                    out[w] = out[w] + np.einsum("q,qyc,qcx->yx", D, U, GF, optimize=True) / 16
                    if w == "0":
                        out["m"] = out["m"] - np.einsum("q,qyc,qcx->yx", D, U, G @ GF, optimize=True) / 16
    out["t"] = np.full(len(hop.row), tre)
    return out


def reach():
    """A smooth wave of light on the electron's long waves: the table of the push, less the plain push of a
    charge, and the piece of it that joins levels counted plus with levels counted minus."""
    rng = np.random.default_rng(11)
    A, u, w = rng.normal(size=(3, 4))
    u, w = u / np.linalg.norm(u), w / np.linalg.norm(w)
    for name, net in (("cubic", nets.cubic(4)), ("24 grips", nets.twentyfour())):
        hop = hop_of(net)
        B = net.basis
        mid = np.array([np.mean([np.array(c) @ B for c in s], 0) for cells in net.cells for s, _ in cells])
        P = net.even_waves()
        ties = np.array(net.ties) @ B
        e = 1e-5
        slope = [P.T @ ((hop.bare(e * B @ d) - hop.bare(-e * B @ d))[0] / (2j * e)) @ P for d in np.eye(4)]
        forms = [I for p in range(5) for I in itertools.combinations(range(4), p)]
        Y = slope[3] @ np.diag([(-1.0) ** sum(i < 3 for i in I) for I in forms])
        plain = sum(a * g for a, g in zip(A, slope))
        got = []
        sizes = (0.2, 0.1, 0.05)
        for x in sizes:
            q, K = x * u, x * w
            Kn, qn = B @ K, B @ q
            # the phase a smooth wave A exp(i q x) puts on a tie, measured from its start
            z = 1j * (ties @ q)
            th = (ties @ A) * (np.exp(z) - 1) / z
            F = np.einsum("a,acx->cx", th, hop.right(Kn, np.eye(net.size))(qn[None])[0].reshape(len(ties), net.size, -1))
            turn = lambda k: np.exp(1j * (mid @ k))
            # long waves with each part's phase taken at its middle
            RP = turn(K)[:, None] * P
            LP = turn(K + q)[:, None] * P
            H = lambda k: hop.bare(k)[0]
            Q = np.linalg.svd(P, full_matrices=True)[0][:, P.shape[1]:]
            if Q.shape[1]:
                QR, QL = turn(K)[:, None] * Q, turn(K + q)[:, None] * Q
                XR = np.linalg.inv(QR.conj().T @ H(Kn) @ QR)
                XL = np.linalg.inv(QL.conj().T @ H(Kn + qn) @ QL)
                RP = RP - QR @ (XR @ (QR.conj().T @ H(Kn) @ RP))
                LPd = LP.conj().T - (LP.conj().T @ H(Kn + qn) @ QL) @ XL @ QL.conj().T
            else:
                LPd = LP.conj().T
            push = LPd @ F @ RP
            rest = push + plain                                                 # a phase of light takes away from the wave number
            unlike = 0.5 * (rest - Y @ rest @ Y)
            got.append((np.linalg.norm(rest, 2), np.linalg.norm(unlike, 2)))
        got = np.array(got) / np.linalg.norm(A)
        power = np.log2(got[:-1] / got[1:])
        print(f"{name}: push of a long wave less the plain one, over the plain one, at {sizes}: {np.round(got[:, 0], 7)}; the piece between unlike signs {np.round(got[:, 1], 7)};"
              f" falls with power {power[-1, 0]:.2f} and {power[-1, 1]:.2f} of the wave number")


if __name__ == "__main__":
    what, sizes = sys.argv[1], [int(x) for x in sys.argv[2:]]
    if what == "reach":
        reach()
        sys.exit()
    with Pool(4) as pool:
        if what in ("cubic", "grips"):
            last = None
            for N in sizes:
                lev = tell(what, N, total(pool, what, N), 1.0)
                if last is not None:
                    print(f"   grows by {np.mean(lev - last[1]) / np.log(N / last[0]):.5f} e^2 for each e-fold of the box; by head 3/(8 pi^2) = {3 / 8 / np.pi**2:.5f}; the levels' distances change by {np.ptp(lev - last[1]) * E2:.1e}")
                last = N, lev
            lev2 = tell(what, sizes[0], total(pool, what, sizes[0], xi=0.3), 0.3)
        elif what == "halfsteps":
            for N in sizes:
                res = pool.map(share_half, [(N, i, 16) for i in range(16)], chunksize=1)
                tot = {k: sum(r[k] for r in res) / N**4 for k in res[0]}
                tell("cubic", N, tot, "1, light on every half step")
