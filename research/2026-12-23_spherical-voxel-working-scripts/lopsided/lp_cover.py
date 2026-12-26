"""A quick look at the next question, no line fixed for it: a tie that is hardware. Steps of the net trade the two wires of a line.

If a line's two wires trade places where it crosses a wall, a line that goes once round a seam crosses three walls and comes back in the other
wire; it closes after two rounds. Nothing has to fill the vacuum. Three nets: only walls trade, only steps along seams trade, every step trades.
A cut is one step of each kind. So in the first two its two ends lie in different wires, and in the third it stays in one wire. The third is the
table of section 9PG without the steps that keep the wire. The one dial is a sign: minus ends may trade as plus ends do, or with an extra minus.
CORRECTION, 2026-12-26 04:30Z: the shortcut for "every step trades" in table() is a SLIP. A cut passes over a place on its way; there it lies in the wire of the
ends, as in section 9PG, and where every step trades it has to lie in the other one. The light electron at 1.91 steps comes from that and is void. The code is left
as it ran, so that the saved numbers can be made again. Done right: ../swapped-wires/sw_slip.py, section 9PI.
Usage: lp_cover.py kelvin | <seed of a foam without order with 16 voxels>"""
import sys

import numpy as np
from scipy.optimize import minimize, minimize_scalar

import lp_common as lp

jo = lp.jo
NETS = {"walls trade": (1, 0), "seams trade": (0, 1), "every step trades": (1, 1)}


def table(pl, price, sign, trade):
    """The table of section 9PG for such a net: plus ends in wire 1 and 2, then holes of minus ends in wire 1 and 2."""
    if trade == (1, 1):
        return pl.table(price, walk=(0., 0.), tie=(1., 1.), cut=1., minus=sign)
    n, i, nil = pl.n, np.arange(pl.n), np.zeros((pl.n, 3))
    R, C, V, D = [], [], [], []

    def put(r, c, v, d):
        R.append(r), C.append(c), V.append(v), D.append(d)

    phase, over, other = jo.phase, jo.over, jo.other
    lean = [pl.z, other(pl.z)]
    for s in (0, 1):
        put(s * n + i, s * n + i, np.full(n, price, complex), nil)
        put((2 + s) * n + i, (2 + s) * n + i, np.full(n, -price, complex), nil)
        for t, f, to, d in ((trade[0], pl.wf, pl.wt, pl.wd), (trade[1], pl.sf, pl.st, np.zeros((len(pl.sf), 3)))):     # across walls, along seams
            q, extra = (1 - s, sign) if t else (s, 1)
            w = -phase(over(lean[q][to], lean[s][f]))
            put(q * n + to, s * n + f, w, d)
            put((2 + q) * n + to, (2 + s) * n + f, -extra * w.conj(), d)
        # the minus end stays at h in wire s, the plus end goes to a: by g it crosses the wall first, by b it runs along the seam first
        q, (a, b, g, h) = (s + sum(trade)) % 2, pl.cut.T
        ua, ug, ub, uh = lean[q][a], lean[(s + trade[0]) % 2][g], lean[(s + trade[1]) % 2][b], lean[s][h]
        one = phase(over(ua, ub)) * phase(over(ub, other(ug))) * phase(over(uh, ug))
        two = -phase(over(ua, ug)) * phase(over(ug, other(ub))) * phase(over(uh, ub))
        v = (one + two) / 2
        put(q * n + a, (2 + s) * n + h, v, pl.cd)
        put((2 + s) * n + h, q * n + a, v.conj(), -pl.cd)
    return jo.Table(*map(np.concatenate, (R, C, V, D)), 4 * n)


def turned(n, sign, trade):
    """The line turned round: plus ends for minus ends, with the sign in wire 2. Where a cut trades wires the way back takes the sign once more."""
    s, back = np.kron(np.diag([1, sign]), np.eye(n)), 1 if sum(trade) == 2 else sign
    return np.block([[np.zeros_like(s), s], [back * s, np.zeros_like(s)]])


def mirror(x, z):
    """Through the voxel's middle: a place goes to the far side and to the other wire."""
    n, o = len(x), jo.other(z)
    far = np.array([np.argmin(np.linalg.norm(x + q, axis=1)) for q in x])
    lean, M = [z, o, o, -z], np.zeros((4 * n, 4 * n), complex)
    for a, b in ((0, 1), (1, 0), (2, 3), (3, 2)):
        M[b * n + far, a * n + np.arange(n)] = jo.over(lean[b][far], lean[a])
    return M / np.sqrt((M @ M)[0, 0] + 0j)


def others(f, price, waves, back):
    """The least level of all waves that are not near rest: a sample of all waves, then downhill from the six lowest."""
    low = lambda k: np.abs(np.linalg.eigvalsh(f.at(k) + price)).min()
    rest = lambda k: np.linalg.norm(k - back, axis=1).min()
    far = [k for k in waves if rest(k) > .5]
    best = sorted(far, key=low)[:6]
    ends = [minimize(low, k, method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-9, "maxiter": 250}) for k in best]
    return min((e.fun, list(e.x)) for e in ends if rest(e.x) > .5)


def ordered():
    net = lp.Net("kelvin", 2)
    pl, n, fold = net.places, 24, net.fold
    k, price = np.array([.3, -.2, .5]), np.r_[np.ones(48), -np.ones(48)]
    out = {"no step trades, against the table of section 9PG": np.abs(fold(table(pl, 3., 1, (0, 0))).at(k) - fold(pl.table(3., tie=(0., 0.))).at(k)).max()}
    M = mirror(net.x, net.z)
    side = np.abs(pl.wd).max()                                                  # of the cube with a voxel at each corner and one in the middle
    base = 2 * np.pi / side * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]])        # waves that far apart are the same
    back = np.array(np.meshgrid(*[range(-2, 4)] * 3)).reshape(3, -1).T @ base
    waves = np.random.default_rng(1).uniform(size=(400, 3)) @ base
    assert np.abs(np.linalg.eigvalsh(fold(table(pl, 1., -1, (1, 1))).at(k + base[0])) - np.linalg.eigvalsh(fold(table(pl, 1., -1, (1, 1))).at(k))).max() < 1e-4       # fold rounds ways to 1e-6
    for name, trade in NETS.items():
        for sign in (1, -1):
            f = fold(table(pl, 0., sign, trade))
            H, X = f.at(), turned(n, sign, trade)
            level = lambda p: np.linalg.eigvalsh(H + p * np.diag(price))[2 * n]
            row = {"line turned round, miss": np.abs(X @ f.at(-k).conj() @ X.T + f.at(k)).max(), "and twice counts": (X @ X)[0, 0],
                   "mirror, miss": np.abs(M @ f.at(-k) @ M.conj().T - f.at(k)).max()}
            grid = np.arange(0, 12.001, .02)
            w = [level(p) for p in grid]
            dips = [minimize_scalar(level, bounds=(grid[i - 1], grid[i + 1]), method="bounded", options={"xatol": 1e-9}) for i in range(1, len(grid) - 1) if w[i] < min(w[i - 1], w[i + 1])]
            row["dips of the weight at rest"] = []
            for d in dips:
                e = np.linalg.eigvalsh(H + d.x * np.diag(price))
                dip = {"price": d.x, "weight": d.fun, "levels there": int((np.abs(np.abs(e) - d.fun) < 1e-6).sum())}
                if d.fun < 1e-6:
                    ways = [np.array(v) / np.linalg.norm(v) for v in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (.3, .5, -.8))]
                    speed = [np.sort(np.linalg.eigvalsh(f.at(1e-3 * v) + d.x * np.diag(price)))[2 * n:2 * n + dip["levels there"] // 2] / 1e-3 for v in ways]
                    dip["speeds in four directions, least and most"] = [np.min(speed), np.max(speed)]
                    dip["least level of any other wave, and which"] = others(f, d.x * np.diag(price), waves, back)
                row["dips of the weight at rest"].append(dip)
            row["pairs at rest, mirror sign odd and even"] = {}
            for p in (0., 1., 2., 4., 6.5, 10.):
                e, v = np.linalg.eigh(H + p * np.diag(price))
                a, b = (np.linalg.eigvals(v[:, c].conj().T @ M @ v[:, c]).real for c in (np.abs(e - e[q]) < 1e-6 for q in (2 * n, 2 * n - 1)))
                pairs = np.outer(a, b).ravel()
                row["pairs at rest, mirror sign odd and even"]["price %.1f" % p] = [int((pairs < -.99).sum()), int((pairs > .99).sum())]
            out["%s, minus ends %s" % (name, "as plus ends do" if sign == 1 else "with an extra minus")] = row
    return out


def uneven(seed):
    pl = jo.Places(lp.uneven(int(seed)))
    n, out = pl.n, {}
    price = np.r_[np.ones(2 * n), -np.ones(2 * n)]
    for name, trade, sign in (("walls trade, minus ends as plus ends do", (1, 0), 1), ("every step trades, minus ends with an extra minus", (1, 1), -1)):
        H, X = table(pl, 0., sign, trade).at(), turned(n, sign, trade)
        levels = {}

        def level(p):
            levels[p] = np.linalg.eigvalsh(H + p * np.diag(price))
            return levels[p][2 * n]

        best = minimize_scalar(level, bounds=(1., 3.), method="bounded", options={"xatol": 2e-3, "maxiter": 9})
        e = levels[best.x]
        up, low = np.sort(e[e > 0]), np.sort(-e[e < 0])
        out[name] = {"line turned round, miss": np.abs(X @ H.conj() @ X.T + H).max(), "best price": best.x, "weight there": best.fun, "next pair up": up[2],
                     "spin up against down": np.abs(up[1::2] - up[::2]).max(), "ends against opposite ends": np.abs(up - low).max()}
    return out


if __name__ == "__main__":
    res = ordered() if sys.argv[1] == "kelvin" else uneven(sys.argv[1])
    for k, v in res.items():
        print(sys.argv[1], k, v)
    lp.save("cover_%s.json" % sys.argv[1], res)
