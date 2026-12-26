"""One top speed for waves of every length, and the two free numbers behind the footprints (question 259, third part; lines Q2133 to Q2139):
what the ts_ scripts share. The foams, the ends' seas and the two vacua are those of section 9PM (footprints/fp_*.py).

New here is the electron's own level. Section 9PM set its price where the steps alone, times a wall's mean openness, take it away. The
independent check found that this leaves out what the electron's own half wins against the halves on its voxel. So one more electron at rest is
put into one kind's sea, and every answer of that sea (a wall turned over, one shut, two shut, the ends' own halves) is worked again with it. The
electron's level is what the vacuum's sum goes up by, part for part, and its price is the one at which that is nought.
Energies in pairs on the mean wall; r = steps over pairs; A = a hop over a voxel's inertia in hbar d / c.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.interpolate import CubicSpline

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "footprints")]
from fp_common import KINDS, SIGMA, Sea, foam                       # noqa: E402,F401
from fp_dark import dark                                            # noqa: E402,F401
from fp_full import TAUS, Answers, full, swings                     # noqa: E402

OUT = Path(os.environ.get("TS_OUT", HERE / "out"))
FINE = np.r_[0., np.geomspace(1e-4, 6., 600)]


def save(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    plain = lambda x: x.tolist() if hasattr(x, "tolist") else str(x)
    (OUT / name).write_text(json.dumps(data, indent=1, default=plain) + "\n")


class WithOneMore(Answers):
    """The answers of one kind's sea, and what one more electron at rest, spread evenly over the box, changes in each of them. Kelvin's foam."""

    def __init__(self, sea, E):
        super().__init__(sea, E)
        n = sea.n
        ones, still = np.ones(sea.nw), np.ones(sea.nw)
        even = np.kron(np.full((n, 1), n ** -.5), np.eye(2))                              # an even wave, spin up and down
        q = sea.table(E, ones, still)
        self.bare = float((even.conj().T @ q @ even)[0, 0].real)                          # price less all steps
        assert np.allclose(q @ even, self.bare * even) and np.allclose(even.conj().T @ q, self.bare * even.conj().T)
        # the sea at wave nought with no electron and no positron in the even wave, whatever the sign of its level
        rest = np.linalg.svd(even)[0][:, 2:]
        W, s, Vh = np.linalg.svd(rest.conj().T @ q @ rest)
        W, V = np.hstack([even, rest @ W]), np.hstack([even, rest @ Vh.conj().T])
        s = np.r_[self.bare, self.bare, s]
        up = even[:, 0]
        corners = np.diff(sea.f.d1.tocsc().indptr)
        assert set(corners) == set(self.walls)

        def more(change):
            u = ones.copy()
            for w, x in change.items():
                u[w] = x
            W1, s1, Vh1 = np.linalg.svd(sea.table(E, u, still))
            V1 = Vh1.conj().T
            full_, empty = (W1.conj().T @ W + V1.conj().T @ V) / 2, (W1.conj().T @ W - V1.conj().T @ V) / 2                # old filled levels in new filled, new empty ones
            a, b = (W1 - V1).conj().T @ up / 2, (W1 + V1).conj().T @ up / 2                # the electron in new filled, new empty ones
            K0 = np.linalg.solve(full_.T, empty.T).T
            z0 = b - K0 @ a
            out = []
            for tau in TAUS:
                d = np.exp(-tau * s1 / 2)
                K, z = d[:, None] * K0 * d[None], d * z0
                out.append(np.log((z.conj() @ np.linalg.solve(np.eye(len(z)) + K @ K.conj().T, z)).real) + tau * self.bare)
            return CubicSpline(TAUS, out)

        self.over1 = {c: more({w: -1.}) for c, (w, _) in self.walls.items()}
        self.shut1 = {c: more({w: 0.}) for c, (w, _) in self.walls.items()}
        self.both1 = {k: more({a: 0., b: 0.}) for k, (a, b, _) in self.pairs.items()}
        # the ends' own halves on one voxel, mean over voxels and over the three parts
        out = np.zeros(len(TAUS))
        for S in SIGMA:
            sig = np.kron(np.eye(n), S)
            for v in range(n):
                at = slice(2 * v, 2 * v + 2)
                x = sig[at] @ up
                go = ((W[at] + V[at]).conj().T @ x) / 4                                    # to an empty level
                go[0] = 0                                                                  # not to itself
                no = ((W[at] - V[at]).conj().T @ x) / 4                                    # a pair that now can not be made
                out += (np.abs(go) ** 2) @ np.exp(-np.outer(s - self.bare, TAUS)) - (np.abs(no) ** 2) @ np.exp(-np.outer(s + self.bare, TAUS))
        self.halves1 = CubicSpline(TAUS, out / 3 / n)
        self.number = (sea.level(E + 1e-3) - sea.level(E - 1e-3)) / 2e-3 / n              # ends of one kind on a voxel


def star(ns, over, shut, A, ends=None):
    """fp_full.star once more, with what it holds: level, and the means of a wall turned over, of one shut, of a wall lit, of S (S + 1) of the
    voxel (with the ends' halves if there are any), and the slopes of the level in ends = (g2, rate)."""
    import itertools
    root = np.sqrt(.5)
    to_s = np.array([root, -root, 0, 0, 0])
    lit = np.zeros((5, 5))
    lit[:2, :2] = np.outer(to_s[:2], to_s[:2])
    lit[2:, 2:] = np.eye(3)
    spin = np.zeros((3, 5, 5), complex)
    for a in range(3):
        t = np.eye(5)[2 + a]
        spin[a] = .5 * (np.outer(t, to_s) + np.outer(to_s, t))
        for b, c in itertools.product(range(3), repeat=2):
            spin[a, 2 + b, 2 + c] += -.5j * (a - b) * (b - c) * (c - a) / 2
    parts = []
    for n in ns:
        basis = [k for k in itertools.product(range(n + 1), repeat=5) if sum(k) == n]
        where = {k: i for i, k in enumerate(basis)}

        def many(o):
            r, c, v = [], [], []
            for i, k in enumerate(basis):
                for x, y in zip(*np.nonzero(np.abs(o) > 1e-15)):
                    if k[y] == 0:
                        continue
                    new = list(k)
                    new[y] -= 1
                    f = np.sqrt(k[y] * (new[x] + 1))
                    new[x] += 1
                    r.append(where[tuple(new)])
                    c.append(i)
                    v.append(o[x, y] * f)
            return sp.csr_matrix((v, (r, c)), shape=(len(basis), len(basis)))

        parts.append(dict(over=many(np.diag([0., 1, 0, 0, 0])), shut=many(np.diag([0., 0, 1, 1, 1])), lit=many(lit), spin=[many(s) for s in spin], size=len(basis)))
    one = [sp.identity(p["size"], format="csr") for p in parts]

    def spread(k, m):
        out = sp.identity(1, format="csr")
        for l in range(len(parts)):
            out = sp.kron(out, m if l == k else one[l], "csr")
        return out

    ops = [{k: spread(i, p[k]) for k in ("over", "shut", "lit")} for i, p in enumerate(parts)]
    own = sum(o["over"] * co + o["shut"] * cs + .75 * A * o["lit"] for o, co, cs in zip(ops, over, shut))
    spins = [sum(spread(i, p["spin"][a]) for i, p in enumerate(parts)) for a in range(3)]
    first, outs, number = 1, None, None
    if ends:
        outs, number = swings()
        first, ident = number.shape[0], sp.identity(own.shape[0], format="csr")
        wide = lambda m: sp.kron(m, sp.identity(first), "csr")
        number, outs = sp.kron(ident, number, "csr"), [sp.kron(ident, x, "csr") for x in outs]
        ops = [{k: wide(m) for k, m in o.items()} for o in ops]
        own = wide(own) + ends[1] * number
        spins = [wide(s) + np.sqrt(ends[0]) * x for s, x in zip(spins, outs)]
    H = spl.LinearOperator(own.shape, matvec=lambda x: own @ x + A * sum(s @ (s @ x) for s in spins), dtype=complex)
    start, index = np.zeros(own.shape[0], complex), 0
    for p in parts:
        index = index * p["size"] + p["size"] - 1
    start[index * first] = 1
    level, state = spl.eigsh(H, k=1, which="SA", v0=start + 1e-3, tol=1e-9)
    x = state[:, 0]
    mean = lambda m: float((x.conj() @ (m @ x)).real)
    out = dict(level=float(level[0]), over=[mean(o["over"]) for o in ops], shut=[mean(o["shut"]) for o in ops], lit=[mean(o["lit"]) for o in ops],
               S2=sum(float(np.linalg.norm(s @ x) ** 2) for s in spins))
    if ends:
        out["level"] -= 3 * A * ends[0]
        out["d_g2"] = A / np.sqrt(ends[0]) * sum(float(((s @ x).conj() @ (y @ x)).real) for s, y in zip(spins, outs)) - 3 * A
        out["d_rate"] = mean(number)
    return out


def balance(ans, N, A):
    """The vacuum full of rings with N kinds, a voxel, and the level of one more electron at rest in it, part for part. Kelvin's foam."""
    sea, e, n = ans.sea, 1.5 * A, ans.sea.n
    sorts = list(ans.walls)
    ns = [ans.walls[s][1] for s in sorts]

    def costs(x):
        """What walls cost, turned over and shut, and the ends' halves, with N kinds and x electrons more in the box."""
        time = lambda log, log1: 1 / np.trapezoid(np.exp(N * log(FINE) + x * log1(FINE)), FINE)
        over = np.array([time(ans.over[s], ans.over1[s]) for s in sorts])
        pair = {k: time(ans.both[k], ans.both1[k]) for k in ans.pairs}
        rows = [[np.sqrt(m) / pair[k] * ((k[0] == s) + (k[1] == s)) for s in sorts] for k, (_, _, m) in ans.pairs.items()]
        shut = np.linalg.lstsq(np.array(rows), np.array([np.sqrt(m) for _, _, m in ans.pairs.values()]), rcond=None)[0]
        mean = lambda y: sum(ns) / sum(m / v for m, v in zip(ns, y))
        m = N * np.exp(ans.halves(FINE)) + x * ans.halves1(FINE)
        rate = m[0] / np.trapezoid(m * np.exp(-mean(shut) * FINE), FINE) - mean(shut)
        return np.r_[over, shut, mean(over), mean(shut), m[0], rate]

    at, slope = costs(0.), (costs(.5) - costs(-.5)) * n                                   # slopes: for one electron in the whole box
    k = len(sorts)
    over, shut, mo, ms, g2, rate = at[:k], at[k:2 * k], *at[2 * k:]
    d_over, d_shut, d_mo, d_ms, d_g2, d_rate = slope[:k], slope[k:2 * k], *slope[2 * k:]
    a = star(ns, over, shut, A)
    b0, b1 = star((sum(ns),), (mo,), (ms,), A), star((sum(ns),), (mo,), (ms,), A, (g2, rate))
    alone = over / 2 - np.hypot(over, e) / 2
    out = dict(kinds=N, price=ans.E, hop=A, ratio=sea.ratio)
    out["ends"] = N * ans.level
    out["halves"] = a["level"] - sum(m / 2 * (e / 2 + y) for m, y in zip(ns, alone))
    out["ends_halves"] = b1["level"] - b0["level"]
    out["ends_that_share"] = N * A * (3 * float(np.exp(ans.halves(0.))) - .75 * ans.number)
    out["rings"] = out["ends"] + out["halves"] + out["ends_halves"] + out["ends_that_share"]
    # one more electron at rest
    steps = sum((a["over"][i] - m / 2 * (.5 - over[i] / 2 / np.hypot(over[i], e))) * d_over[i] + a["shut"][i] * d_shut[i] for i, m in enumerate(ns))
    share = 3 * A * d_g2 - .75 * A
    # d_g2 and d_rate of the ends' halves: the electron's own half against those on its voxel. d_mo, d_ms: walls that these moves shut
    own_half = b1["d_g2"] * d_g2 + b1["d_rate"] * d_rate
    walls_shut = (b1["over"][0] - b0["over"][0]) * d_mo + (b1["shut"][0] - b0["shut"][0]) * d_ms
    out.update(electron_bare=ans.bare, electron_steps_lost=steps, electron_own_half=own_half, electron_walls_shut=walls_shut, electron_shares=share,
               electron=ans.bare + steps + own_half + walls_shut + share)
    out["openness"] = {str(s): 1 - 2 * (a["over"][i] / ns[i] - (.5 - over[i] / 2 / np.hypot(over[i], e)) / 2) - a["shut"][i] / ns[i] for i, s in enumerate(sorts)}
    out["units"] = b1["S2"]                                                               # mean J (J + 1) of a voxel, walls' and ends' halves together
    out["lit"] = float(sum(a["lit"]) / sum(ns))
    return out
