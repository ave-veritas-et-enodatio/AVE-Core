"""Could four plain switches a corner all fall in step in a wide foam? A rough estimate, for question 157w: it is a pointer and no proof.

Usage: co_waves.py closed file ...                      levels in these files (written by co_switch.py for closed nets) beside the estimate for the same axes and signs
       co_waves.py foam net rule start [seconds]        an endless foam, net kelvin or wp; rule 0 to 3 as in co_switch.py; start: loss, the axes of least loss, one, one axis for all,
                                                        or lot0, lot1 ... by lot. First the signs of the seams are sought for these axes, then the axes down the slopes
The sum over pieces in co_switch.py starts from a foam in which every switch is off but for the flicker. If all switches could sit half on, in step from corner to corner, that sum
would miss it. Here every switch is an arrow: down is off, up is on, sideways is half on and in step with others. First the arrows that lie lowest if each has a direction of its own,
then what small waves on them add, to second order (textbook spin waves, for the shortest arrows there are). In the endless foam the waves are summed over four wave vectors, or one.
Price 3, step 0.75. Unit: a pair. Levels for one corner.
"""
import sys
import time

import numpy as np
import scipy.optimize

from co_common import load, save
from co_switch import RULES, along, axis, by_lot, cell, closed, least_loss, loss, strengths, tables, ties, word

SOME = {"kelvin": [(.25, .25, .25), (.75, .25, .25), (.25, .75, .25), (.25, .25, .75)], "wp": [(.25, .25, .25)]}


class Arrows:
    """Four arrows at a corner: electron up, down, positron up, down."""

    def __init__(self, n, seams, way, mirror, quarter, straight=None, over=None, ks=((0, 0, 0),), price=3., step=.75):
        self.n, self.seams, self.X, self.rule, self.price, self.step = n, seams, tables(way, straight), (mirror, quarter), price, step
        self.a, self.b = np.array(seams).T
        self.at = [4 * x[:, None] + np.arange(4) for x in (self.a, self.b)]
        self.phase = np.exp(2j * np.pi * np.array(ks, float) @ (np.zeros((3, len(seams))) if over is None else np.array(over, float).T))

    def ties(self, U, V, s):
        """For each seam: J, an end moves from a to b, and K, a pair comes, one end at a and one at b."""
        S = strengths(self.seams, U, V, *self.X, s, self.step, *self.rule)
        J, K = np.zeros((2, len(self.seams), 4, 4), complex)
        J[:, :2, :2], J[:, 2:, 2:], K[:, :2, 2:], K[:, 2:, :2] = S[:, 0], S[:, 1], S[:, 2], S[:, 3].transpose(0, 2, 1)
        return J, K

    def field(self, J, K, z):
        """What the neighbors ask of each arrow; z is its sideways part, as a complex number."""
        F, a, b = np.zeros((self.n, 4), complex), self.a, self.b
        np.add.at(F, b, np.einsum("sij,sj->si", J, z[a])), np.add.at(F, a, np.einsum("sij,si->sj", J.conj(), z[b]))
        np.add.at(F, a, np.einsum("sij,sj->si", K, z[b].conj())), np.add.at(F, b, np.einsum("sij,si->sj", K, z[a].conj()))
        return F

    def rest(self, J, K, first=None, starts=1, seed=0):
        """Lowest place of the arrows, each with a direction of its own."""
        def ask(v):
            m = v.reshape(self.n, 4, 3)
            long = np.linalg.norm(m, axis=2, keepdims=True)
            m = m / long
            z = .5 * (m[..., 0] - 1j * m[..., 1])
            F = self.field(J, K, z)
            g = np.stack([F.real, -F.imag, np.full(z.shape, self.price / 2)], 2)
            return self.price * (1 + m[..., 2]).sum() / 2 + (z.conj() * F).sum().real, ((g - (g * m).sum(2, keepdims=True) * m) / long).ravel()
        best = None
        for k in range(starts):
            v = first.ravel() if first is not None and k == 0 else np.random.default_rng([157, 43, seed, k]).normal(size=12 * self.n)
            r = scipy.optimize.minimize(ask, v, jac=True, method="L-BFGS-B", options=dict(maxiter=20000, maxfun=20000, ftol=1e-16, gtol=1e-10, maxcor=20))
            if best is None or r.fun < best[0] - 1e-10:
                m = r.x.reshape(self.n, 4, 3)
                best = (r.fun, m / np.linalg.norm(m, axis=2, keepdims=True))
        return best

    def waves(self, J, K, m):
        """Half the sum of all wave rates, less what the arrows' own fields put in; nan if the arrows do not rest there."""
        N, z = 4 * self.n, .5 * (m[..., 0] - 1j * m[..., 1])
        u = np.cross(np.where(abs(m[..., 2:]) < .9, np.array([0, 0, 1.]), np.array([1., 0, 0])), m)
        u /= np.linalg.norm(u, axis=2, keepdims=True)
        v = np.cross(m, u)
        p, q = [.5 * ((u[..., 0] - i * v[..., 0]) - 1j * (u[..., 1] - i * v[..., 1])).ravel() for i in (1j, -1j)]       # taking an end away = z + p (a wave less) + q (a wave more)
        own = -(self.price * m[..., 2] + 4 * (z.conj() * self.field(J, K, z)).real).ravel()
        R = np.block([[np.diag(p), np.diag(q)], [np.diag(q.conj()), np.diag(p.conj())]])
        eta, out, (ia, ib) = np.r_[np.ones(N), -np.ones(N)], [], self.at
        for c in self.phase[:, :, None, None]:
            W = np.zeros((2 * N, 2 * N), complex)

            def put(rows, cols, block):
                np.add.at(W, (np.repeat(rows[:, :, None], 4, 2), np.repeat(cols[:, None, :], 4, 1)), block)
            for one, two, block in ((ib, ia, J), (ia, ib + N, K)):                                   # and what goes with them: turned round, and at the opposite wave vector
                other = [(x + N) % (2 * N) for x in (one, two)]
                f = c.conj() if block is J else c
                put(one, two, block * f), put(two, one, block.conj().transpose(0, 2, 1) * f.conj()), put(*other, block.conj() * f), put(*other[::-1], block.transpose(0, 2, 1) * f.conj())
            M = R.conj().T @ W @ R + np.diag(np.r_[own, own])
            try:
                L = np.linalg.cholesky((M + M.conj().T) / 2 + 1e-7 * np.eye(2 * N))
            except np.linalg.LinAlgError:
                return np.nan
            out.append((np.linalg.eigvalsh(L.conj().T @ (eta[:, None] * L))[N:].sum() - np.trace(M[:N, :N]).real) / 2)
        return float(np.mean(out))

    def level(self, x, s, first=None, starts=1, seed=0):
        J, K = self.ties(along(x[0]), along(x[1]), s)
        E, m = self.rest(J, K, first, starts, seed)
        return (E + self.waves(J, K, m)) / self.n, E / self.n, m


def signs(A, x, s, got):
    """Signs of single seams turned over as long as that lowers the estimate."""
    while True:
        tries = []
        for e in range(len(s)):
            s[e] *= -1
            tries.append((A.level(x, s, got[2], 2, e), e))
            s[e] *= -1
        new, e = min((t for t in tries if not np.isnan(t[0][0])), key=lambda t: t[0][0], default=(got, 0))
        if new[0] > got[0] - 1e-6:
            return s, got
        got, s[e] = new, -s[e]


def downhill(A, x, s, got, until):
    """Axes down the slopes, which are taken by differences; each step remembers the one before."""
    h, size, last = 1e-4, .3, None
    while time.time() < until:
        ref = np.where(abs(x[..., 2:]) < .9, np.array([0, 0, 1.]), np.array([1., 0, 0]))
        side = np.cross(ref, x)
        side /= np.linalg.norm(side, axis=-1, keepdims=True)
        S = np.zeros_like(x)
        for d in (side, np.cross(x, side)):
            for i, j in np.ndindex(2, A.n):
                y = x.copy()
                y[i, j] = (y[i, j] + h * d[i, j]) / np.sqrt(1 + h * h)
                S[i, j] += (A.level(y, s, got[2])[0] - got[0]) / h * d[i, j]
        if np.isnan(S).any():
            break
        D = -S if last is None else -S + max(0, ((S - last[0]) * S).sum() / (last[0] ** 2).sum()) * last[1]
        for _ in range(12):
            y = x + size * D * A.n / 6
            y /= np.linalg.norm(y, axis=2, keepdims=True)
            new = A.level(y, s, got[2])
            if new[0] < got[0] - 1e-9:
                break
            size /= 3
        else:
            break
        gain, x, got, last, size = got[0] - new[0], y, new, (S, D), min(1.8 * size, 3.)
        if gain < 1e-6:
            break
    return x, got


if __name__ == "__main__":
    what, arg, rows = sys.argv[1], sys.argv[2:], []
    on = lambda m: float((1 + m[..., 2]).sum() / 2 / len(m))
    if what == "closed":
        for r in sorted((r for f in arg for r in load(f)), key=lambda r: r["level"]):
            net, straight = closed(r["net"])
            A = Arrows(net.n, net.seams, net.way, r["mirror"], r["quarter"], straight, price=r["price"], step=r["step"])
            E, still, m = A.level(np.array([r["electrons"], r["positrons"]]), np.array(r["signs"]), starts=20)
            rows.append(dict(net=r["net"], mirror=r["mirror"], quarter=r["quarter"], pairs=r.get("pairs"), exact=r["level"], arrows=still, waves=E, ends=on(m)))
            print(f"{r['net']}, {word(r['mirror'], r['quarter'])}: {r['level']:.5f} ({'all states' if not r.get('pairs') else 'at most ' + str(r['pairs']) + ' pairs'}); arrows alone {still:.5f}, with waves {E:.5f}, ends at a corner {on(m):.2f}", flush=True)
    else:
        name, (m, quarter), start, t0, limit = arg[0], RULES[int(arg[1])], arg[2], time.time(), float((arg + [50])[3])
        P, seams = cell(name)
        n, pairs, way = len(P), [(i, j) for i, j, _, _ in seams], [v for *_, v in seams]
        A = Arrows(n, pairs, way, m, quarter, over=[d for _, _, d, _ in seams], ks=SOME[name])
        if start == "loss":
            x = np.array([axis(U) for U in least_loss()] if name == "wp" else loss(n, ties(n, pairs, way), 6)[0][1:])
        elif start == "one":
            x = np.tile([0, 0, 1.], (2, n, 1))
        else:
            rng = np.random.default_rng([157, 44, int(start[3:])])
            x = np.array([axis(by_lot(rng, n)) for _ in (0, 1)])
        best = None
        for k in range(6):                                  # signs from all plus, then from some by lot
            s = np.random.default_rng([157, 45, k]).choice([1., -1.], len(pairs)) if k else np.ones(len(pairs))
            got = A.level(x, s, starts=3)
            if not np.isnan(got[0]):
                s, got = signs(A, x, s, got)
                best = min((best, (got, s)), key=lambda t: t[0][0]) if best else (got, s)
            if time.time() - t0 > limit / 2:
                break
        if best is None:
            print(f"{name}, {word(m, quarter)}, axes {start}: no resting place found", flush=True)
        else:
            (first, s), x = best, x
            y, got = downhill(A, x, s, best[0], t0 + limit)
            rows.append(dict(net=name, mirror=m, quarter=quarter, start=start, first=first[0], waves=got[0], arrows=got[1], ends=on(got[2]), electrons=y[0], positrons=y[1], signs=s))
            print(f"{name}, {word(m, quarter)}, axes {start}: {first[0]:.5f} with the best signs found, then axes down the slopes {got[0]:.5f} (arrows alone {got[1]:.5f}, ends at a corner {on(got[2]):.2f}), {time.time() - t0:.0f} s", flush=True)
    save(f"waves_{'_'.join(x.replace('.json', '') if what == 'closed' else x for x in sys.argv[1:])[:120]}.json", rows)
