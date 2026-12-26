"""Which vacuum lies lower on foams without order, with steps at Kelvin's cap? (Q2138; walls by area beside it)

Usage: ts_foams.py <kelvin|seed> <alike|area> <r>        r a number, "cap" for Kelvin's foam's cap or "own" for the foam's own (ts_uneven.py)
All walls are unlike, so 60 of them, drawn at random, are asked what it costs to turn their sign over and to shut them, with N kinds and x
electrons more in the box. Each wall gives back on its own what it can. What a voxel gives back is worked for one with as many walls as the
foam has on the mean, in two sorts, the easier and the harder half of the walls that are lit half of the time; walls too weak for that are
left out there. The electron's own level is what the whole vacuum's sum goes up by for one electron more, and the price is the one at which
that is nought. Inertia hbar d / c, 24 kinds. On Kelvin's foam the sorts are its own, and the outcome is a check against ts_balance.py.
"""
import json
import sys

import numpy as np
from scipy.interpolate import CubicSpline

from ts_common import FINE, KINDS, OUT, SIGMA, Sea, dark, foam, save, star
from fp_full import star as old_star

TAUS = np.r_[0., np.geomspace(5e-3, 2.5, 14)]
SHORT = np.r_[0., np.geomspace(1e-4, 2.5, 500)]


class Asked:
    """What `some` walls and the ends' own halves answer at the price E, and what one more electron at rest changes in that."""

    def __init__(self, sea, E, some):
        self.sea, self.E, self.some = sea, E, some
        n, ones, still = sea.n, np.ones(sea.nw), np.ones(sea.nw)
        changes = [{w: x} for x in (-1., 0.) for w in some]
        logs, _ = sea.answers(E, changes, TAUS)
        self.logs = [CubicSpline(TAUS, y) for y in logs]
        self.halves = CubicSpline(TAUS, np.log(sea.halves(E, TAUS)))
        self.level = sea.level(E) / n
        self.number = (sea.level(E + 1e-3) - sea.level(E - 1e-3)) / 2e-3 / n
        W, s, Vh = np.linalg.svd(sea.table(E, ones, still))
        W, s, V = W[:, ::-1], s[::-1].copy(), Vh.conj().T[:, ::-1]                         # lowest first: the two states of an electron at rest
        if np.trace(V[:, :2].conj().T @ W[:, :2]).real < 0:                               # below the dip
            W[:, :2] *= -1
            s[:2] *= -1
        self.bare, u, v = s[0], W[:, 0], V[:, 0]
        ones1 = []
        for change in changes:
            x = ones.copy()
            for w, y in change.items():
                x[w] = y
            W1, s1, Vh1 = np.linalg.svd(sea.table(E, x, still))
            V1 = Vh1.conj().T
            same, other = (W1.conj().T @ W + V1.conj().T @ V) / 2, (W1.conj().T @ W - V1.conj().T @ V) / 2
            a, b = (W1.conj().T @ u - V1.conj().T @ v) / 2, (W1.conj().T @ u + V1.conj().T @ v) / 2
            K0 = np.linalg.solve(same.T, other.T).T
            z0 = b - K0 @ a
            y = []
            for tau in TAUS:
                d = np.exp(-tau * s1 / 2)
                K, z = d[:, None] * K0 * d[None], d * z0
                y.append(np.log((z.conj() @ np.linalg.solve(np.eye(len(z)) + K @ K.conj().T, z)).real) + tau * self.bare)
            ones1.append(CubicSpline(TAUS, y))
        self.logs1 = ones1
        out = np.zeros(len(TAUS))
        for S in SIGMA:
            for k in range(n):
                at = slice(2 * k, 2 * k + 2)
                p, q = W[at].conj().T @ (S @ u[at]), V[at].conj().T @ (S @ v[at])
                go, no = (p + q) / 4, (p - q) / 4
                go[0] = 0
                out += (np.abs(go) ** 2) @ np.exp(-np.outer(s - self.bare, TAUS)) - (np.abs(no) ** 2) @ np.exp(-np.outer(s + self.bare, TAUS))
        self.halves1 = CubicSpline(TAUS, out / 3 / n)

    def sums(self, N, A, x=0., parts=False):
        """The vacuum full of rings, a voxel, with N kinds and x electrons at rest more in the box."""
        sea, e, k = self.sea, 1.5 * A, len(self.some)
        rate = np.array([1 / np.trapezoid(np.exp(N * a(SHORT) + x * b(SHORT)), SHORT) for a, b in zip(self.logs, self.logs1)])
        over, shut = rate[:k], rate[k:]
        walls = 2 * sea.nw / sea.n
        alone = lambda y: y / 2 - np.hypot(y, e) / 2
        strong = self.strong = over > e if x == 0. else self.strong
        if x == 0.:
            order = np.argsort(over)
            order = order[strong[order]]
            self.sorts = getattr(self, "own_sorts", None) or np.split(order, [len(order) // 2])
            both = int(round(walls * strong.mean()))
            first = int(round(both * len(self.sorts[0]) / sum(map(len, self.sorts))))
            self.ns = [first, both - first]
        mean = lambda y, g: 1 / np.mean(1 / y[g])
        overs, shuts = [mean(over, g) for g in self.sorts], [mean(shut, g) for g in self.sorts]
        a = star(self.ns, overs, shuts, A)
        voxel = a["level"] - sum(m * (e / 2 + alone(y)) for m, y in zip(self.ns, overs))
        every = np.concatenate(self.sorts)
        n, mo, ms = sum(self.ns), mean(over, every), mean(shut, every)
        m = N * np.exp(self.halves(SHORT)) + x * self.halves1(SHORT)
        slow = m[0] / np.trapezoid(m * np.exp(-ms * SHORT), SHORT) - ms
        ends = old_star((n,), (mo,), (ms,), A, ends=(m[0], slow))[0] - old_star((n,), (mo,), (ms,), A)[0]
        out = dict(ends=N * self.level + x * self.bare / sea.n, halves_cost=walls / 2 * e / 2, walls_give=walls / 2 * alone(over).mean(), voxel_gives=voxel, ends_halves=ends,
                   share=A * (3 * m[0] - .75 * (N * self.number + x / sea.n)))
        total = sum(out.values())
        out.update(rings=total, strong=float(strong.mean()), ns=self.ns)
        return out if parts else total


def weigh(which, by_area, r, draw=60, seed=3):
    sea = Sea(foam(which, 3), by_area, r)
    A = sea.hop
    some = np.sort(np.random.default_rng(seed).choice(sea.nw, min(draw, sea.nw), replace=False))
    own = None
    if which == "kelvin":
        corners = np.diff(sea.f.d1.tocsc().indptr)
        some = np.r_[np.flatnonzero(corners == 4)[:3], np.flatnonzero(corners == 6)[:4]]
        own = [np.arange(3), np.arange(3, 7)]
    light, rows, E = sea.light_price(), [], None
    E, slope = light * 1.01, 1.1
    for _ in range(5):
        x = Asked(sea, E, some)
        if own:
            x.own_sorts = own
        p = x.sums(KINDS, A, parts=True)
        level = sea.n * (x.sums(KINDS, A, .5) - x.sums(KINDS, A, -.5))
        rows.append((E, level))
        if abs(level) < 2e-3:
            break
        if len(rows) > 1:
            slope = np.clip((rows[-1][1] - rows[-2][1]) / (rows[-1][0] - rows[-2][0]), .4, 2.)
        E -= float(np.clip(level / slope, -1., 1.))
    low = dark(sea, rows[-1][0], KINDS, A, draws=3)["best"]
    p.update(foam=which, by_area=by_area, ratio=r, price=rows[-1][0], electron=level, light_price_all_open=light, dark=low, margin=low - p["rings"], margin_J=(low - p["rings"]) * sea.joule, tries=rows)
    return p


if __name__ == "__main__":
    which = sys.argv[1] if sys.argv[1] == "kelvin" else int(sys.argv[1])
    if sys.argv[3] == "cap":
        r = json.loads((OUT / "cap.json").read_text())[sys.argv[2]]["cap"]
    elif sys.argv[3] == "own":
        r, = [x["cap"] for x in json.loads((OUT / "uneven.json").read_text()) if x["foam"] == which and x["by_area"] == (sys.argv[2] == "area")]
    else:
        r = float(sys.argv[3])
    p = weigh(which, sys.argv[2] == "area", r)
    print("walls %-5s foam %-7s steps %.3f of a pair: price %.3f (electron's level there %+.4f; %.3f with all walls open), rings %.2f (ends %.2f, halves +%.2f, given back %.2f %.2f %.2f, sharing %.2f), dark %.2f: rings lower by %.2f = %.0f J; %d in 100 walls strong, %s in the voxel's sum" % (
        sys.argv[2], which, r, p["price"], p["electron"], p["light_price_all_open"], p["rings"], p["ends"], p["halves_cost"], p["walls_give"], p["voxel_gives"], p["ends_halves"], p["share"], p["dark"], p["margin"], p["margin_J"], round(100 * p["strong"]), p["ns"]))
    save("foam_%s_%s_%s.json" % (which, sys.argv[2], sys.argv[3]), p)
