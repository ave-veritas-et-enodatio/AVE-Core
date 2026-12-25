"""Q1763 and Q1764: what a swap of neighbors takes from a wave of light, and what it takes from a sideways shake.

The ordered four-port net of section 9EE in a box of m cells a side, or the same after one random swap for every second voxel.
Light: lines f on the contacts, their partners a, H = (1/2) sum f^2 + (1/2) sum (ring of a)^2. A swap lets a-c and b-d go and
makes a-d and b-c. It hands its lines on: what ran from a to c now runs a-b-c, what ran from b to d runs b-a-d.
Springs: one number u for each voxel, a spring on each contact; a new spring starts unstretched.
A wave of the lowest shell is taken before some swaps (one for every hundred voxels), carried through them, and split into the
waves of the net as it is afterwards. All swaps are sudden, which is the worst case. Nothing is stepped in time.
Usage: python eg_swaps.py [m ...]       (sides 4, 6 and 8 are those of the test note; 12 and 16 were added; saves swaps_M.json)
"""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

from eg_common import save

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "flowing_net"))
import fn_common as fn                                                 # noqa: E402
from fn_swaps import Net4                                              # noqa: E402


class Net(Net4):
    """Net4 with contacts that keep their direction, and fields handed on through each swap."""

    def __init__(self, m):
        super().__init__(m)
        one = [None] * self.contacts
        for v in range(self.n):
            for j, s, c in self.ports[v]:
                if one[c] is None:
                    one[c] = (v, j, s)
        self.fro = np.array([o[0] for o in one])
        self.to = np.array([o[1] for o in one])
        self.shift = np.array([o[2] for o in one])

    def links(self):
        return self.fro, self.to, self.pos[self.to] + self.m * self.shift - self.pos[self.fro]

    def swap_one(self, rng):
        """One random swap. Returns the contacts ab, ac, bd with +1 or -1 for their direction before it."""
        while True:
            a = int(rng.integers(self.n))
            pa = self.ports[a]
            b, sab, kab = pa[rng.integers(4)]
            c, sac, kc = pa[rng.integers(4)]
            pb = self.ports[b]
            d, sbd, kd = pb[rng.integers(4)]
            if c == b or d == a or len({a, b, c, d}) < 4 or any(q[0] == d for q in pa) or any(q[0] == c for q in pb):
                continue
            break
        way = lambda k, v: 1.0 if self.fro[k] == v else -1.0
        got = (kab, way(kab, a)), (kc, way(kc, a)), (kd, way(kd, b))
        sad = tuple(x + y for x, y in zip(sab, sbd))
        sbc = tuple(y - x for x, y in zip(sab, sac))
        neg = lambda t: tuple(-x for x in t)
        self.ports[a] = [q for q in pa if q[2] != kc] + [(d, sad, kd)]
        self.ports[b] = [q for q in pb if q[2] != kd] + [(c, sbc, kc)]
        self.ports[c] = [q for q in self.ports[c] if q[2] != kc] + [(b, neg(sbc), kc)]
        self.ports[d] = [q for q in self.ports[d] if q[2] != kd] + [(a, neg(sad), kd)]
        self.fro[kd], self.to[kd], self.shift[kd] = a, d, sad
        self.fro[kc], self.to[kc], self.shift[kc] = b, c, sbc
        return got

    def operators(self):
        """Voxels x contacts, and rings x contacts."""
        n = self.contacts
        inc = sp.csr_matrix((np.concatenate([np.ones(n), -np.ones(n)]), (np.concatenate([self.fro, self.to]), np.tile(np.arange(n), 2))),
                            shape=(self.n, n))
        rings = self.rings()
        rows = np.concatenate([[i] * len(r[0]) for i, r in enumerate(rings)])
        cols = np.concatenate([[c for c, _ in r[0]] for r in rings])
        vals = np.concatenate([[s for _, s in r[0]] for r in rings]).astype(float)
        D = sp.csr_matrix((vals, (rows, cols)), shape=(len(rings), n))
        assert abs(D @ inc.T).max() < 1e-12
        return inc, D


def hand_on(swap, f, a):
    """Lines and their partners through one swap, in place. f and a may have several columns."""
    (kab, s), (kc, t), (kd, u) = swap
    F = s * f[kab], t * f[kc], u * f[kd]
    A = s * a[kab], t * a[kc], u * a[kd]
    f[kab], f[kc], f[kd] = s * (F[0] + F[1] - F[2]), F[1], F[2]       # new contacts run a to d and b to c
    a[kab], a[kc], a[kd] = s * A[0], A[1] - A[0], A[0] + A[2]


def bloch(net, D):
    """The twelve longest waves of light on the ordered net as real vectors, two for each of six pairs of direction and way
    of swinging. Contact 4 i + j leaves corner i through port j."""
    m, half = net.m, net.n // 2
    x = net.pos[:half]
    K = (D.T @ D).tocsr()
    out, rates = [], []
    for axis in np.eye(3):
        phase = np.exp(2j * np.pi / m * (x @ axis))
        B = np.zeros((4, 4), complex)
        for j in range(4):
            e = np.zeros(net.contacts, complex)
            e[j::4] = phase
            y = K @ e
            B[:, j] = [(phase.conj() @ y[i::4]) / half for i in range(4)]
        w, u = np.linalg.eigh(B)
        use = [i for i in range(4) if w[i] > 0.2 * (2 * np.pi / m) ** 2][:2]
        for i in use:
            e = np.zeros(net.contacts, complex)
            for j in range(4):
                e[j::4] = u[j, i] * phase
            out += [e.real, e.imag]
            rates += [w[i], w[i]]
    v = np.stack(out, 1)
    return np.sqrt(rates), v / np.linalg.norm(v, axis=0)


def solve_shifted(K, sigma, rhs, x, tol):
    """(K - sigma) x = rhs column by column, by conjugate gradients. rhs must hold nothing that K sends to nought."""
    r = rhs - (K @ x - sigma * x)
    p = r.copy()
    rr = (r * r).sum(0)
    goal = tol**2 * (rhs * rhs).sum(0)
    for _ in range(6000):
        if (rr < goal).all():
            break
        q = K @ p - sigma * p
        al = rr / (p * q).sum(0)
        x = x + al * p
        r = r - al * q
        new = (r * r).sum(0)
        p = r + (new / rr) * p
        rr = new
    return x


def lowest_near(A, start, guess, rounds=6, tol=1e-9):
    """The lowest waves of A^T A above nought from a good first guess, by a few rounds of solving with a shift that lies
    below them. The first round starts from A^T A times the guess, so that nothing without a rate is left. The third value
    is what the last round still changed."""
    K = (A.T @ A).tocsr()
    v = np.linalg.qr(solve_shifted(K, 0.5 * guess, K @ start, np.zeros_like(start), tol))[0]
    change = 1.0
    for _ in range(rounds):
        w = np.linalg.eigvalsh(v.T @ (K @ v))
        x = np.linalg.qr(solve_shifted(K, 0.7 * w[0], v, v / (0.3 * w.mean()), tol))[0]
        w, u = np.linalg.eigh(x.T @ (K @ x))
        x = x @ u
        change = float(np.sqrt(max(0.0, 1 - np.linalg.svd(v.T @ x, compute_uv=False)[-1] ** 2)))
        v = x
    return np.sqrt(w), v, change


def low_light(D, m, want=12):
    """The lowest shell of a net without order, or None if it runs into the next one."""
    k2 = (2 * np.pi / m) ** 2
    w, v = fn.lowest((D.T @ D).tocsr(), sp.identity(D.shape[1]), 1.1 * k2, want=36, extra=12)
    return (np.sqrt(w[:want]), v[:, :want]) if w[want] > 1.1 * w[want - 1] else None


def low_shake(inc, m, want=6):
    k2 = (2 * np.pi / m) ** 2
    w, v = fn.lowest((inc @ inc.T).tocsr(), sp.identity(inc.shape[0]), k2 / 8, want=18, extra=8)
    return np.sqrt(w[:want]), v[:, :want]


def one(job):
    """One net and one batch of swaps: loss for one swap a voxel, light and shake."""
    m, before, share, seed = job
    rng = np.random.default_rng([m, int(100 * before), seed])
    net = Net(m)
    for _ in range(int(round(before * net.n))):
        net.swap_one(rng)
    inc, D = net.operators()
    way0 = net.links()[2]
    count = max(1, int(round(share * net.n)))
    per = net.n / count                                               # from this batch to one swap a voxel

    # light: twelve waves, each in its running state; an even field of lines and an even field of flux
    first = bloch(net, D) if before == 0 else low_light(D, m)
    if first is None:
        return None
    w, v = first
    a = (v / np.sqrt(2 * w)).astype(complex)
    f = -1j * a * w
    v3 = float(m) ** 3
    L = (inc @ inc.T).tolil()
    L[0, :] = 0
    L[:, 0] = 0
    L[0, 0] = 1
    rhs = -(inc @ way0)
    rhs[0] = 0
    E = way0 + inc.T @ spla.spsolve(L.tocsc(), rhs)                    # even fields, no lines end
    even = E.copy()
    dummy = np.zeros_like(even)
    mean0 = way0.T @ even / v3

    # shake: six waves, and an even stretch with its stress
    ws, vs = low_shake(inc, m)
    stretch = E.copy()                                                # the springs' own stretch under an even strain, at rest
    stress0 = way0.T @ stretch / v3
    cos = -(inc.T @ vs)                                               # stretch of each spring in a wave at its widest (to minus from)
    cos_new = cos.copy()

    for _ in range(count):
        s = net.swap_one(rng)
        hand_on(s, f, a)
        hand_on(s, even, dummy)
        for k in (s[1][0], s[2][0]):
            stretch[k] = 0
            cos_new[k] = 0

    way1 = net.links()[2]
    inc1, D1 = net.operators()
    out = dict(m=m, voxels=net.n, before=before, count=count, seed=seed)
    out["mean_field"] = float(abs(way1.T @ even / v3 - mean0).max() / abs(mean0).max())
    out["ends"] = float(abs(inc1 @ f).max() / abs(f).max())
    out["quanta"] = float(abs(2 * np.imag(a.conj() * f).sum(0) + 1).max())
    w1, v1, out["left_light"] = lowest_near(D1, a.real, (w**2).min())
    root = np.sqrt(w1 / 2)[:, None]
    aa, ff = v1.T @ a, v1.T @ f
    plus, minus = root * aa + 1j * ff / (2 * root), root * aa - 1j * ff / (2 * root)
    kept = (abs(plus) ** 2 - abs(minus) ** 2).sum(0)
    out["light"] = float((1 - kept).mean() * per)
    was = w                                                           # energy of each wave before
    shell = (w1[:, None] * (abs(plus) ** 2 + abs(minus) ** 2)).sum(0)
    whole = (abs(f) ** 2).sum(0) + (abs(D1 @ a) ** 2).sum(0)
    out["light_energy_in_shell"] = float((shell / was - 1).mean() * per)
    out["light_ripple"] = float(((whole - shell) / was).mean() * per)
    out["light_given_by_swaps"] = float((whole / was - 1).mean() * per)
    out["ks"] = float(2 * np.pi / m * np.sqrt(3) / 4)

    # springs: the stress left after the net has settled
    L1 = (inc1 @ inc1.T).tolil()
    L1[0, :] = 0
    L1[:, 0] = 0
    L1[0, 0] = 1
    solve = spla.factorized(L1.tocsc())
    settle = lambda x: x + np.stack([inc1.T @ solve(np.concatenate([[0], -(inc1 @ x[:, i])[1:]])) for i in range(x.shape[1])], 1)
    stress1 = way1.T @ settle(stretch) / v3
    out["stress"] = float((1 - np.trace(stress1) / np.trace(stress0)) * per)
    # the wave at its widest: stretch of the springs measured from the new rest position; at its fastest: nothing changes but the net
    w2, v2, out["left_shake"] = lowest_near(inc1.T, vs, (ws**2).min())
    push = v2.T @ -(inc1 @ cos_new)                                    # force on each new wave
    at_widest = ((push / w2[:, None]) ** 2).sum(0)                     # stored energy times two, in the new lowest shell
    at_fastest = ((v2.T @ vs) ** 2 * ws**2).sum(0)
    out["shake"] = float((1 - (at_widest + at_fastest) / (2 * ws**2)).mean() * per)
    return out


def table(ms):
    jobs = [(m, b, 0.01, s) for m in ms for b in ((0.0, 0.5) if m <= 8 else (0.0,)) for s in range({4: 64, 6: 32, 8: 16}.get(m, 6))]
    with ProcessPoolExecutor(4) as pool:
        got = list(pool.map(one, jobs))
    rows = []
    for m in ms:
        for b in (0.0, 0.5):
            g = [r for r in got if r and r["m"] == m and r["before"] == b]
            if len(g) < 2:
                continue
            row = dict(m=m, voxels=g[0]["voxels"], swaps_before=b, nets=len(g), ks=g[0]["ks"])
            for k in ("light", "shake", "stress", "light_energy_in_shell", "light_ripple", "light_given_by_swaps"):
                x = np.array([r[k] for r in g])
                row[k], row[k + "_err"] = float(x.mean()), float(x.std(ddof=1) / np.sqrt(len(x)))
            for k in ("mean_field", "quanta", "ends", "left_light", "left_shake"):
                row[k] = max(r[k] for r in g)
            row["eta"] = row["light"] / row["ks"] ** 2
            rows.append(row)
    return rows


if __name__ == "__main__":
    ms = [int(x) for x in sys.argv[1:]] or [4, 6, 8]
    rows = table(ms)
    save("swaps_%s.json" % "_".join(str(m) for m in ms), rows)
    for r in rows:
        print({k: (float("%.4g" % v) if isinstance(v, float) else v) for k, v in r.items()})
