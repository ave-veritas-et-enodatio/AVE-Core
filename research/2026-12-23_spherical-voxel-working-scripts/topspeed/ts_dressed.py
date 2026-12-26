"""Does the cap still hold once the vacuum full of rings hangs on the electron? (Added after the fixed lines)

Usage: ts_dressed.py <alike|area> <r>
ts_cap.py takes the electron's waves by themselves. In the vacuum full of rings a moving electron loses steps and pairs at walls that are not
open, and its own half turns against the halves that it passes. If that were more or less as it runs faster, the cap would move. Here it is
worked by the same sums that set the price at rest (ts_common.balance), for one electron at wave k more in a box of 16 voxels, repeated:
its bare level e and what the vacuum adds to it, against the level of the bare electron of ts_cap.py, light at rest. First order in what is
added; that leaves out some 7 in 1,000 at k d = 0.6, 2 in 1,000 at 1 and less above. Inertia hbar d / c, 24 kinds.
"""
import itertools
import json
import sys

import numpy as np
from scipy.interpolate import CubicSpline

from ts_common import FINE, KINDS, OUT, SIGMA, TAUS, Answers, Sea, WithOneMore, balance, foam, save, star

WAYS = {"six-sided": np.ones(3) / np.sqrt(3), "square": np.array([0, 0, 1.])}
WAVES = (.6, .8, 1., 1.25, 1.5)


class Bill:
    """At one price: how the vacuum's sum answers when the costs of its walls and the ends' halves change a little."""

    def __init__(self, sea, E, N, A):
        self.ans, self.N, self.A = Answers(sea, E), N, A
        ans, e = self.ans, 1.5 * A
        self.sorts, self.ns = list(ans.walls), [n for _, n in ans.walls.values()]
        nought = lambda t: 0. * t
        self.nought = dict(over={s: nought for s in self.sorts}, shut={s: nought for s in self.sorts}, both={k: nought for k in ans.pairs}, halves=nought)
        c = self.costs(self.nought, 0.)
        k = len(self.sorts)
        over, shut = c[:k], c[k:2 * k]
        mo, ms, g2, rate = c[2 * k:]
        a = star(self.ns, over, shut, A)
        b0, b1 = star((sum(self.ns),), (mo,), (ms,), A), star((sum(self.ns),), (mo,), (ms,), A, (g2, rate))
        self.slope = np.r_[[a["over"][i] - m / 2 * (.5 - over[i] / 2 / np.hypot(over[i], e)) for i, m in enumerate(self.ns)], a["shut"],
                           b1["over"][0] - b0["over"][0], b1["shut"][0] - b0["shut"][0], b1["d_g2"] + 3 * A, b1["d_rate"]]

    def costs(self, more, x):
        ans, N = self.ans, self.N
        time = lambda log, log1: 1 / np.trapezoid(np.exp(N * log(FINE) + x * log1(FINE)), FINE)
        over = np.array([time(ans.over[s], more["over"][s]) for s in self.sorts])
        pair = {k: time(ans.both[k], more["both"][k]) for k in ans.pairs}
        rows = [[np.sqrt(m) / pair[k] * ((k[0] == s) + (k[1] == s)) for s in self.sorts] for k, (_, _, m) in ans.pairs.items()]
        shut = np.linalg.lstsq(np.array(rows), np.array([np.sqrt(m) for _, _, m in ans.pairs.values()]), rcond=None)[0]
        mean = lambda y: sum(self.ns) / sum(m / v for m, v in zip(self.ns, y))
        m = N * np.exp(ans.halves(FINE)) + x * more["halves"](FINE)
        rate = m[0] / np.trapezoid(m * np.exp(-mean(shut) * FINE), FINE) - mean(shut)
        return np.r_[over, shut, mean(over), mean(shut), m[0], rate]

    def extra(self, more, ends):
        """What one electron more adds, beyond its own bare level. `ends`: by how much it raises the number of ends, m / e."""
        d = (self.costs(more, .5) - self.costs(more, -.5)) * self.ans.sea.n
        return float(self.slope @ d - .75 * self.A * ends)


def moving(ans, k):
    """What one electron at wave k changes in the answers of its kind's sea: logs for walls turned over, shut and two shut, its half's turning."""
    sea, E, n = ans.sea, ans.E, ans.sea.n
    ones, ph = np.ones(sea.nw), np.exp(-1j * sea.f.way @ k)
    q = sea.table(E, ones, ph)
    even = np.kron(np.full((n, 1), n ** -.5), np.eye(2))
    q2 = even.T @ q @ even
    m, s = q2.trace().real / 2, np.array([(q2 @ S).trace().imag / 2 for S in SIGMA])
    e = np.sqrt(m ** 2 + s @ s)
    chi = np.linalg.eigh(np.tensordot(s, SIGMA, 1))[1][:, 1]
    V = even @ np.stack([chi, [-chi[1].conj(), chi[0].conj()]], 1)
    W = q @ V / e
    rest = np.linalg.svd(even)[0][:, 2:]
    Wr, sr, Vr = np.linalg.svd(rest.T @ q @ rest)
    W, V, levels = np.hstack([W, rest @ Wr]), np.hstack([V, rest @ Vr.conj().T]), np.r_[e, e, sr]
    u, v = W[:, 0], V[:, 0]

    def more(change):
        x = ones.copy()
        for w, y in change.items():
            x[w] = y
        W1, s1, Vh1 = np.linalg.svd(sea.table(E, x, ph))
        V1 = Vh1.conj().T
        same, other = (W1.conj().T @ W + V1.conj().T @ V) / 2, (W1.conj().T @ W - V1.conj().T @ V) / 2
        a, b = (W1.conj().T @ u - V1.conj().T @ v) / 2, (W1.conj().T @ u + V1.conj().T @ v) / 2
        K0 = np.linalg.solve(same.T, other.T).T
        z0, out = b - K0 @ a, []
        for tau in TAUS:
            d = np.exp(-tau * s1 / 2)
            K, z = d[:, None] * K0 * d[None], d * z0
            out.append(np.log((z.conj() @ np.linalg.solve(np.eye(len(z)) + K @ K.conj().T, z)).real) + tau * e)
        return out

    corners, at0 = np.diff(sea.f.d1.tocsc().indptr), sea.walls_of[0]
    way = {w: (1 if sea.i[w] == 0 else -1) * sea.f.way[w] / np.linalg.norm(sea.f.way[w]) for w in at0}
    pairs = {}
    for a, b in itertools.combinations(at0, 2):
        pairs.setdefault((*sorted((int(corners[a]), int(corners[b]))), round(float(way[a] @ way[b]), 3)), []).append((a, b))
    mean = lambda changes: CubicSpline(TAUS, np.mean([more(c) for c in changes], 0))
    out = dict(over={c: mean([{w: -1.} for w in at0 if corners[w] == c]) for c in ans.walls}, shut={c: mean([{w: 0.} for w in at0 if corners[w] == c]) for c in ans.walls},
               both={key: mean([{a: 0., b: 0.} for a, b in ps]) for key, ps in pairs.items()})
    y = np.zeros(len(TAUS))
    for S in SIGMA:
        for c in range(n):
            at = slice(2 * c, 2 * c + 2)
            p, r = W[at].conj().T @ (S @ u[at]), V[at].conj().T @ (S @ v[at])
            go, no = (p + r) / 4, (p - r) / 4
            go[0] = 0
            y += (np.abs(go) ** 2) @ np.exp(-np.outer(levels - e, TAUS)) - (np.abs(no) ** 2) @ np.exp(-np.outer(levels + e, TAUS))
    out["halves"] = CubicSpline(TAUS, y / 3 / n)
    return out, m, float(np.linalg.norm(s))


if __name__ == "__main__":
    which, r = sys.argv[1], sys.argv[2]
    r = json.loads((OUT / "cap.json").read_text())[which]["cap"] if r == "cap" else float(r)
    sea = Sea(foam("kelvin", 2), which == "area", r)
    A, E = sea.hop, 1.01 * sea.open_price
    for _ in range(8):
        level = balance(WithOneMore(sea, E), KINDS, A)["electron"]
        if abs(level) < 1e-6:
            break
        E -= level / 1.1
    far = np.linalg.norm(sea.f.way, axis=1).mean()
    bill = Bill(sea, E, KINDS, A)
    out = dict(walls=which, ratio=r, price=E, rows=[])
    print("walls %s, steps %.4f of a pair: light at rest at a price of %.3f" % (which, r, E), flush=True)
    for name, n in WAYS.items():
        for kd in WAVES:
            more, m, s = moving(bill.ans, kd / far * n)
            e = float(np.hypot(m, s))
            alone, dressed = float(np.hypot(m - E + sea.open_price, s)), e + bill.extra(more, m / e)
            out["rows"].append(dict(way=name, kd=kd, alone=alone, dressed=dressed))
            print("  toward a %-9s wall, k d = %.2f: by itself %.4f, in the vacuum full of rings %.4f, %.4f of it" % (name, kd, alone, dressed, dressed / alone), flush=True)
    save("dressed_%s_%s.json" % tuple(sys.argv[1:]), out)
