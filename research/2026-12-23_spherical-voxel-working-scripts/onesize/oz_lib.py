"""Long waves on a foam whose voxels tremble, for the oz_ scripts (test 10 of the plan: one voxel size for gravity and cosmic rays).

A foam is given by its bubbles' middles in a box that repeats (holdtime/ht_lib.py). Every net here stands still. That its voxels tremble enters by a sum of
second order: one voxel moved by a hair and the wave together set off a short wave, and take it back.

light   a value a on each line between two middles that share a wall, its partner D on the wall; stores C = area/gap, seams spring by K = length/area of the
        seam's triangle, H = D.D/2C + K (ring of a)^2/2
plain   a value q on each voxel, stores V = room, walls spring by area/gap
Waves carry a twist k on the box: a value sits at the middle of its line, of its triangle, of its voxel.

Values when voxel i moves by v (all linear in v and in the fields):
held    a, D (or q and its partner) stay
handed  a changes by S.b, b the ring sums, and D by -(ring)^T S^T D, so that a and D stay a pair and no field line ends. S reaches only the blocks that meet at i.
        Even fields come out even:  sum_f S_ef F_f = -(L_e x v)/2  (even magnetic field, F_f a triangle's area vector, for the lines that end at i)
                                    sum_e S_ef A_e = -(w_f x l_f)  (even electric field, l_f a seam, w_f the mean speed of its two ends, A_e a wall's area vector)
        and S is the least such change: sum S^2 ("alike") or sum S^2 C_e/K_f ("energy").
        plain: q_i changes by v times the slope at i, read from how the rooms change (exact for an even slope), its partner so that rooms are followed.

Lengths in s (the side of a cube with the mean room), rates in c/s, inertia in beats/c^2."""
import os
import sys

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "holdtime"))
import ht_lib as ht                                                                                           # noqa: E402
import numpy as np                                                                                            # noqa: E402
import scipy.linalg as sla                                                                                    # noqa: E402
from ht_liquid import liquid                                                                                  # noqa: E402

OUT = os.path.join(HERE, "out")
SPRING = 95.0                                                                # what light's noise gives one voxel, beats/s^2 (section 9UE)
LEAST_STORE = 1e-8                                                           # a wall without area holds nothing; kept off nought for the numbers' sake. At 1e-5, my
#                                                                              first choice, some walls of the liquid lay under it, and even fields weren't kept even
dot, cross = ht.dot, ht.cross


class Net(ht.Foam):
    """a foam, how its sizes change with every middle, and its instances of lines and triangles for a twist"""

    def __init__(self, pts, side):
        super().__init__(pts, side)
        c = self.c
        self.nt, self.ne, self.nf = c["nt"], c["ne"], c["nf"]
        self.t, self.x = c["t"], c["x"]
        first = np.unique(c["f_of_t"].ravel(), return_index=True)[1]
        ft, fc = first // 4, first % 4
        self.corner = self.x[ft[:, None], ht.T3[fc]]                         # triangles x 3 corners x xyz, in one of their two blocks
        p = self.corner
        self.F = 0.5 * cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])           # area vector, the ring runs round it by SIGNS
        self.center = p.mean(1)
        self.mid = np.stack([(p[:, 1] + p[:, 2]) / 2, (p[:, 0] + p[:, 2]) / 2, (p[:, 0] + p[:, 1]) / 2], 1)     # of its three lines
        self.S0 = np.maximum(self.C, LEAST_STORE)                            # stores
        self.live = self.C > LEAST_STORE
        self.Avec, self.Lvec = self.A[:, None] * self.u, self.L[:, None] * self.u
        self._moves()

    def _moves(self):
        """slopes of all sizes with every middle: ne x n x 3 (walls, gaps), nf x n x 3 (seams, triangles), and of the blocks' middles"""
        c, n, nt = self.c, self.n, self.nt
        inv = np.linalg.inv(self.at)                                         # at . dcen = (x_m - cen).v_m - (x_0 - cen).v_0
        r = self.x - self.cen[:, None]
        col = np.concatenate([-inv.sum(2)[:, None], inv.transpose(0, 2, 1)], 1)                               # blocks x 4 corners x xyz
        self.dcen = col[..., :, None] * r[..., None, :]                      # blocks, corner, xyz of the middle, xyz of the move
        ft = c["f_of_t"]
        half = 0.5 * self.l[ft][..., None, None] * self.w                    # a wall grows by half the seam's length times the way out of it
        dA = np.zeros((self.ne, n, 3))
        dl = np.zeros((self.nf, n, 3))
        for m in range(4):
            g = np.einsum("tfsx,txv->tfsv", half, self.dcen[:, m])
            np.add.at(dA, (self.fe, np.broadcast_to(self.t[:, m][:, None, None], self.fe.shape)), g)
            np.add.at(dl, (ft, np.broadcast_to(self.t[:, m][:, None], ft.shape)), np.einsum("tfx,txv->tfv", self.inn, self.dcen[:, m]))
        dL = np.zeros((self.ne, n, 3))
        e = np.arange(self.ne)
        np.add.at(dL, (e, self.b), self.u)
        np.add.at(dL, (e, self.a), -self.u)
        df = np.zeros((self.nf, n, 3))
        nrm = self.F / np.linalg.norm(self.F, axis=1)[:, None]
        first = np.unique(ft.ravel(), return_index=True)[1]
        tags = self.t[(first // 4)[:, None], ht.T3[first % 4]]
        p = self.corner
        for k in range(3):
            np.add.at(df, (np.arange(self.nf), tags[:, k]), 0.5 * cross(p[:, (k + 1) % 3] - p[:, (k + 2) % 3], nrm))
        self.dA, self.dL, self.dl, self.df = dA, dL, dl, df
        self.dC = np.where(self.live[:, None, None], dA / self.L[:, None, None] - (self.A / self.L ** 2)[:, None, None] * dL, 0.0)
        self.dK = dl / self.f[:, None, None] - (self.l / self.f ** 2)[:, None, None] * df

    # ---------------------------------------------------------------- waves with a twist
    def ringed(self, k):
        R = np.zeros((self.nf, self.ne), complex)
        ph = np.exp(1j * ((self.mid - self.center[:, None]) @ k)) * ht.SIGNS
        np.add.at(R, (np.arange(self.nf)[:, None], self.ring), ph)
        return R

    def light_waves(self, k):
        """rates and shapes of all waves of light with this twist, the two long ones first; shapes X with X^H C X = 1"""
        R = self.ringed(k)
        r = 1 / np.sqrt(self.S0)
        W = (np.sqrt(self.K)[:, None] * R) * r
        lam, y = sla.eigh(W.conj().T @ W, driver="evd", check_finite=False)
        k2 = k @ k
        lam, y = lam[self.n:], y[:, self.n:]                                 # as many shapes without any ring sum as there are voxels
        assert lam[0] > 0.5 * k2 and lam[1] < 1.5 * k2 < 0.7 * lam[2], (lam[:4], k2)
        return np.sqrt(lam), r[:, None] * y, R

    def ends(self, k):
        """voxels' values with a twist: the difference over each wall"""
        E = np.zeros((self.ne, self.n), complex)
        e, half = np.arange(self.ne), np.exp(0.5j * (self.Lvec @ k))
        E[e, self.b] += half
        E[e, self.a] -= half.conj()
        return E

    def plain_waves(self, k):
        E = self.ends(k)
        r = 1 / np.sqrt(self.V)
        W = (np.sqrt(self.C)[:, None] * E) * r
        lam, y = sla.eigh(W.conj().T @ W, check_finite=False)
        return np.sqrt(np.maximum(lam, 0)), r[:, None] * y, E

    # ---------------------------------------------------------------- handing on
    def wall_middles(self):
        """from the middle between the two voxels to the middle of the wall"""
        q = self.x[:, ht.T3]
        h = dot(self.cen[:, None] - q[:, :, 0], self.inn)
        foot = self.cen[:, None] - h[..., None] * self.inn
        mid = 0.5 * (self.x[:, ht.EDGE[..., 1]] + self.x[:, ht.EDGE[..., 2]])
        area = 0.5 * dot(foot[:, :, None] - mid, self.w) * h[..., None]
        at = (foot[:, :, None] + self.cen[:, None, None] - 2 * mid) / 3
        out = np.zeros((self.ne, 3))
        np.add.at(out, self.fe, area[..., None] * at)
        return out / self.A[:, None]

    def around_voxel(self, i):
        """the blocks that meet at voxel i, shifted so that i sits where it sits: their lines and triangles, each instance once"""
        ts, ms = np.nonzero(self.t == i)
        X = self.x[ts] + (self.pts[i] - self.x[ts, ms])[:, None]
        P = np.array(ht.PAIRS)
        mid = 0.5 * (X[:, P[:, 0]] + X[:, P[:, 1]])
        ctr = X[:, ht.T3].mean(2)
        e, f = self.c["e_of_t"][ts], self.c["f_of_t"][ts]
        ek = np.concatenate([e.reshape(-1, 1), np.rint(1e4 * mid.reshape(-1, 3)).astype(np.int64)], 1)
        fk = np.concatenate([f.reshape(-1, 1), np.rint(1e4 * ctr.reshape(-1, 3)).astype(np.int64)], 1)
        _, e1, eo = np.unique(ek, axis=0, return_index=True, return_inverse=True)
        _, f1, fo = np.unique(fk, axis=0, return_index=True, return_inverse=True)
        eo, fo = eo.reshape(-1, 6), fo.reshape(-1, 4)
        Z = np.zeros((len(e1), len(f1)), bool)
        Z[eo[:, :, None], fo[:, None, :]] = True
        ends = (self.t[ts][:, P] == i).any(2)                                # lines that end at i
        return dict(ts=ts, ms=ms, e=e.ravel()[e1], f=f.ravel()[f1], mid=mid.reshape(-1, 3)[e1], ctr=ctr.reshape(-1, 3)[f1], Z=Z, fo=fo, touch=ends.ravel()[e1])

    def seams(self):
        nrm = self.F / np.linalg.norm(self.F, axis=1)[:, None]
        return self.l[:, None] * nrm

    def rule(self, i, weigh="alike"):
        """the least S that keeps even fields even when voxel i moves: (its lines, its triangles, S for the three directions, largest miss)"""
        q = self.around_voxel(i)
        e, f, Z = q["e"], q["f"], q["Z"]
        F, A, seam = self.F[f], self.Avec[e], self.seams()[f]
        speed = np.zeros((len(f), 3, 3))                                     # mean way of a seam's two ends for each move
        np.add.at(speed, q["fo"], np.repeat(0.5 * self.dcen[q["ts"], q["ms"]][:, None], 4, 1))
        I = np.eye(3)
        p = np.zeros((len(e), 3, 3))                                         # lines, xyz, move
        qf = np.zeros((len(f), 3, 3))
        for d in range(3):
            p[:, :, d] = -0.5 * np.cross(self.Lvec[e], I[d]) * q["touch"][:, None]
            qf[:, :, d] = -np.cross(speed[:, :, d], seam)
        W = Z * 1.0
        if weigh == "energy":
            W = Z * (np.maximum(self.K[f], 1e-6)[None, :] / np.maximum(self.S0[e], 1e-3)[:, None])
        ne, nf = len(e), len(f)
        M = np.zeros((3 * (ne + nf),) * 2)
        FF, AA = np.einsum("fi,fj->fij", F, F), np.einsum("ei,ej->eij", A, A)
        ee = np.einsum("ef,fij->eij", W, FF)
        ff = np.einsum("ef,eij->fij", W, AA)
        for m in range(ne):
            M[3 * m:3 * m + 3, 3 * m:3 * m + 3] = ee[m]
        for m in range(nf):
            j = 3 * (ne + m)
            M[j:j + 3, j:j + 3] = ff[m]
        X = np.einsum("ef,fi,ej->eifj", W, F, A).reshape(3 * ne, 3 * nf)     # line e's demand (i) by the triangle's multiplier (j)
        M[:3 * ne, 3 * ne:] = X
        M[3 * ne:, :3 * ne] = X.T
        rhs = np.concatenate([p.reshape(-1, 3), qf.reshape(-1, 3)])
        w, v = sla.eigh(M, check_finite=False)
        on = w > 1e-10 * w[-1]
        lam = v[:, on] @ ((v[:, on].T @ rhs) / w[on][:, None])
        le, lf = lam[:3 * ne].reshape(ne, 3, 3), lam[3 * ne:].reshape(nf, 3, 3)
        S = W[..., None] * (np.einsum("eid,fi->efd", le, F) + np.einsum("fid,ei->efd", lf, A))
        miss = max(np.abs(np.einsum("efd,fi->eid", S, F) - p).max(), np.abs(np.einsum("efd,ei->fid", S, A) - qf).max())
        return q, S, miss

    def free_change(self, i, rng, q):
        """a change at random that leaves even fields alone (for the sloppy rules), as large as S is asked to be"""
        e, f, Z = q["e"], q["f"], q["Z"]
        F, A = self.F[f], self.Avec[e]
        at = np.nonzero(Z)
        rows = np.zeros((3 * (len(e) + len(f)), len(at[0])))
        j = np.arange(len(at[0]))
        for x in range(3):
            rows[3 * at[0] + x, j] = F[at[1], x]
            rows[3 * (len(e) + at[1]) + x, j] = A[at[0], x]
        y = rng.standard_normal((len(j), 3))
        w, v = sla.eigh(rows @ rows.T, check_finite=False)
        on = w > 1e-10 * w[-1]
        y -= rows.T @ (v[:, on] @ ((v[:, on].T @ (rows @ y)) / w[on][:, None]))
        out = np.zeros(Z.shape + (3,))
        out[at] = y
        return out


def best_rule(net, long_waves, i, inertias, reach=1, at=0.9):
    """of all S that leave even fields even, the one that takes least off the slowing at the inertia `at`. Gives S and, for each inertia, what it takes and what the
    least change takes (this voxel's share, mean over the given long waves and both ways of swinging). reach 1: a line takes from triangles of its own block;
    2: from all triangles round voxel i. long_waves: list of (k, waves)"""
    q, S1, _ = net.rule(i)
    e, f = q["e"], q["f"]
    on_ = np.nonzero(q["Z"] if reach == 1 else np.ones_like(q["Z"]))
    N, s0 = len(on_[0]), S1[on_]
    F, A = net.F[f], net.Avec[e]
    rows = np.zeros((3 * (len(e) + len(f)), N))
    j = np.arange(N)
    for x in range(3):
        rows[3 * on_[0] + x, j] = F[on_[1], x]
        rows[3 * (len(e) + on_[1]) + x, j] = A[on_[0], x]
    w, v = np.linalg.eigh(rows @ rows.T)
    good = w > 1e-10 * w[-1]
    V = rows.T @ (v[:, good] / np.sqrt(w[good]))                             # what the demands fix
    dC, dK = net.dC[:, i], net.dK[:, i]
    G, T, wt = [], [], []
    for k, (w, X, R) in long_waves:
        B, CX = R @ X, net.S0[:, None] * X
        ph = np.exp(1j * ((q["ctr"][on_[1]] - q["mid"][on_[0]]) @ k))
        m = np.arange(len(w)) > 1
        wn, share = w[m], 1 / ((k @ k) ** 2 * 2 * 2 * len(long_waves))
        for o in (0, 1):
            left = (B[f[on_[1]], o] * ph).conj()[:, None] * CX[e[on_[0]]][:, m]
            right = (CX[e[on_[0]], o].conj() * ph)[:, None] * B[f[on_[1]]][:, m]
            G += [(left * wn ** 2 + w[o] ** 2 * right).T, (left + right).T]
            T += [((B[:, o].conj() * dK.T) @ B[:, m]).T, ((X[:, o].conj() * dC.T) @ X[:, m]).T]
            wt += [(wn, share / wn ** 2), (wn, share * w[o] ** 2)]
    G, T = np.vstack(G), np.vstack(T)
    wn, share = np.concatenate([a for a, _ in wt]), np.concatenate([np.broadcast_to(b, a.shape) for a, b in wt])

    def weight(M):
        rate, u2 = sway(M)
        return np.sqrt(u2 * rate / (rate + wn) * share)[:, None]
    W = weight(at)
    Gw, r0 = G * W, (T + G @ s0) * W
    Gw, r0 = np.vstack([Gw.real, Gw.imag]), np.vstack([r0.real, r0.imag])
    Gw -= (Gw @ V) @ V.T
    H = Gw.T @ Gw
    H[np.diag_indices(N)] += 1e-10 * np.trace(H) / N
    y = -sla.solve(H, Gw.T @ r0, assume_a="pos", check_finite=False)
    s = s0 + y - V @ (V.T @ y)
    S = np.zeros((len(e), len(f), 3))
    S[on_] = s
    best, least = T + G @ s, T + G @ s0
    return q, S, {M: (float((np.abs(best * weight(M)) ** 2).sum()), float((np.abs(least * weight(M)) ** 2).sum())) for M in inertias}


def twisted(net, k, rules):
    """each voxel's S with the twist, as (3n) x ne x nf would be; kept as lists of (lines, triangles, table) for each voxel"""
    out = []
    for q, S, _ in rules:
        ph = np.exp(1j * ((q["ctr"][None] - q["mid"][:, None]) @ k))
        out.append((q["e"], q["f"], S * ph[..., None]))
    return out


def light_turns(net, waves, rules=None, k=None, long=(0, 1)):
    """for each long wave: how springs and stores between it and every wave change when a middle moves: two tables 3n x waves"""
    w, X, R = waves
    B = R @ X
    CX = net.S0[:, None] * X
    n, got = net.n, []
    dC = net.dC.transpose(1, 2, 0).reshape(3 * n, -1)
    dK = net.dK.transpose(1, 2, 0).reshape(3 * n, -1)
    tw = twisted(net, k, rules) if rules is not None else None
    for o in long:
        P = (B[:, o].conj() * dK).astype(complex)                            # 3n x nf, to be put on B
        Q = np.zeros((3 * n, net.ne), complex)                               # 3n x ne, to be put on C X
        D = (X[:, o].conj() * dC).astype(complex)                            # 3n x ne, to be put on X
        PC = np.zeros((3 * n, net.nf), complex)
        if tw is not None:
            for i, (e, f, S) in enumerate(tw):
                s1 = np.einsum("efd,f->de", S, B[f, o]).conj()               # (S b0)^*
                h0 = np.einsum("efd,e->df", S, CX[e, o].conj())              # (C x0)^* S
                for d in range(3):
                    np.add.at(Q[3 * i + d], e, s1[d])
                    np.add.at(PC[3 * i + d], f, h0[d])
        Kp = (P + w[o] ** 2 * PC) @ B + (Q @ CX) * w ** 2
        Cp = D @ X + PC @ B + Q @ CX
        got.append((Kp, Cp))
    return got


def plain_turns(net, waves, handed, k):
    w, X, E = waves
    n = net.n
    dC = (net.dA / net.L[:, None, None] - (net.A / net.L ** 2)[:, None, None] * net.dL).transpose(1, 2, 0).reshape(3 * n, -1)
    EX = E @ X
    T = np.zeros((n, 3, n), complex)                                         # voxel i moved along d: q_i changes by T[i, d] . q
    off = net.wall_middles()
    ph = np.exp(1j * (net.Lvec @ k))
    ga = (net.A / net.L)[:, None] * (off + net.Lvec / 2)                     # room that comes to a when a moves, by direction
    gb = (net.A / net.L)[:, None] * (off - net.Lvec / 2)
    dV = np.zeros((n, 3, n))
    for (at, to, g, p) in ((net.a, net.b, ga, ph), (net.b, net.a, gb, ph.conj())):
        for d in range(3):
            np.add.at(T[:, d], (at, to), g[:, d] * p)
            np.add.at(T[:, d], (at, at), -g[:, d])
            np.add.at(dV[:, d], (at, to), -g[:, d])
            np.add.at(dV[:, d], (at, at), g[:, d])
    T /= net.V[:, None, None]
    VX = net.V[:, None] * X
    Kp = (EX[:, 0].conj() * dC) @ EX
    Cp = (X[:, 0].conj() * dV.reshape(3 * n, n)) @ X
    if handed:
        s1 = np.einsum("idj,j->id", T, X[:, 0]).conj()                       # sits on voxel i alone
        h0 = VX[:, 0].conj()[:, None, None] * T                              # i, d, j
        a = (s1[:, :, None] * VX[:, None, :]).reshape(3 * n, -1)
        b = (h0 @ X).reshape(3 * n, -1)
        Kp = Kp + a * w ** 2 + w[0] ** 2 * b
        Cp = Cp + a + b
    return [(Kp, Cp)], dV


def second_order(w, o, Kp, Cp, rate, skip):
    """what is added to the square of long wave o's rate by a trembling at `rate` beyond what a slow sway does, for u^2 = 1. Section 9 of the note of the 26th"""
    m = np.ones(len(w), bool)
    m[list(skip)] = False
    w0, wn = w[o] ** 2, w[m]
    S = rate + wn
    K2 = (np.abs(Kp[:, m]) ** 2).sum(0)
    C2 = (np.abs(Cp[:, m]) ** 2).sum(0)
    KC = (Kp[:, m] * Cp[:, m].conj()).real.sum(0)
    a = S / (wn * (S ** 2 - w0)) - 1 / (wn ** 2 - w0)
    b = 1 / (S ** 2 - w0) - 1 / (wn ** 2 - w0)
    c = 1 - wn * S / (S ** 2 - w0) + w0 / (wn ** 2 - w0)
    return -(K2 * a - 2 * w0 * KC * b - w0 * C2 * c).sum()


def sway(M, spring=SPRING):
    """rate and mean square of a voxel's trembling in one direction"""
    rate = np.sqrt(spring / M)
    return rate, 1 / (2 * M * rate)


def even(pts, side, steps):
    """each middle moved to the middle of its room, `steps` times over"""
    for _ in range(steps):
        f = ht.Foam(pts, side)
        q = Net.__new__(Net)
        q.__dict__.update(f.__dict__)
        q.ne = f.c["ne"]
        q.x = f.c["x"]
        off = Net.wall_middles(q)
        way = np.zeros_like(pts)
        v = f.A * f.L / 6
        for at, sign in ((f.a, 1), (f.b, -1)):
            for d in range(3):                                               # a cone from the voxel's middle to its wall has its own middle at 3/4 of the way
                way[:, d] += np.bincount(at, v * 0.75 * (off[:, d] + sign * f.L * f.u[:, d] / 2), f.n)
        pts = (pts + way / f.V[:, None]) % side
    return pts


def kelvin(n, seed, shake=1e-6):
    """the body-centered foam (Kelvin's), n = 54 or 128 voxels, in a corner of nobody's choosing"""
    m = round((n / 2) ** (1 / 3))
    assert 2 * m ** 3 == n
    cube = 2 ** (1 / 3)
    base = np.array([(a, b, c) for a in range(m) for b in range(m) for c in range(m)], float) * cube
    pts = np.vstack([base, base + cube / 2]) + 0.01 + shake * np.random.default_rng(seed).standard_normal((n, 3))
    return pts % (m * cube), m * cube


def foams(kind, n, count, seed):
    if kind == "kelvin":
        return [kelvin(n, seed)] * count
    side = n ** (1 / 3)
    out = liquid(n, side, 0.30, count, seed)
    if kind == "evened":
        out = [even(x, side, 10) for x in out]
    return [(x, side) for x in out]


def ways(rng, count):
    """directions: three square to each other, turned at random, then the six between them"""
    q = np.linalg.qr(rng.standard_normal((3, 3)))[0]
    between = [(q[:, a] + s * q[:, b]) / np.sqrt(2) for a, b in ((0, 1), (0, 2), (1, 2)) for s in (1, -1)]
    return ([q[:, j] for j in range(3)] + between)[:count]


def takes(net, i, q, S, long_waves, M):
    """what voxel i's rule S takes off the slowing at inertia M, for any long waves"""
    e, f = q["e"], q["f"]
    rate, u2 = sway(M)
    out = 0.0
    for k, (w, X, R) in long_waves:
        B, CX, m = R @ X, net.S0[:, None] * X, np.arange(len(w)) > 1
        St = S * np.exp(1j * ((q["ctr"][None] - q["mid"][:, None]) @ k))[..., None]
        share = rate / (rate + w[m])
        for o in (0, 1):
            s1, h0 = np.einsum("efd,f->de", St, B[f, o]).conj(), np.einsum("efd,e->df", St, CX[e, o].conj())
            Kp = (B[:, o].conj() * net.dK[:, i].T) @ B + (s1 @ CX[e]) * w ** 2 + w[o] ** 2 * (h0 @ B[f])
            Cp = (X[:, o].conj() * net.dC[:, i].T) @ X + s1 @ CX[e] + h0 @ B[f]
            out += u2 * ((np.abs(Kp[:, m]) ** 2 * share / w[m] ** 2).sum() + w[o] ** 2 * (np.abs(Cp[:, m]) ** 2 * share).sum()) / (k @ k) ** 2 / 2 / (2 * len(long_waves))
    return float(out)
