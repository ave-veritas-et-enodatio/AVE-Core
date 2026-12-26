"""Q2069 and Q2071: how many light electrons, and at which price of an end.

At rest (k = 0) the levels of the table are nought just where minus the price is an eigenvalue of the table without price, times plus one
for ends and minus one for holes. So one solving gives all balances at once. The index then counts from the waves of the whole net.
Usage: jo_light.py kelvin | like | uneven <seed> <voxels> | wp | index <seed> <voxels> <price> <waves a side> <part> <parts>"""
import sys

import numpy as np
import scipy.linalg as sl
import scipy.optimize as so
import scipy.sparse as sp
import scipy.sparse.linalg as spl

import jo_common as jo

te = jo.te


def balances(table, k=(0, 0, 0)):
    """All prices at which a level is nought for waves k, from the top, each with how often it comes."""
    V = table.at(k)
    half = table.n // 2
    s = np.r_[np.ones(half), -np.ones(half)]
    e = -np.linalg.eigvals(s[:, None] * V)
    real = np.sort(e[np.abs(e.imag) < 1e-5].real)[::-1]
    out = []
    for x in real:
        if out and abs(out[-1][0] - x) < 1e-4:
            out[-1][1] += 1
        else:
            out.append([float(x), 1])
    return out


def least(table, k=(0, 0, 0)):
    return np.abs(np.linalg.eigvalsh(table.at(k))).min()


def kelvin_small(places, name, copies, **kw):
    return jo.fold(places.table(**kw), name, 24, copies)


B = 2 * np.pi * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float)      # waves that repeat Kelvin's foam, per side of the cube


def kelvin(like=False):
    foam = te.Foam(*te.kelvin(3))
    pl = jo.Places(foam)
    _, name = jo.one_voxel(foam, pl)
    side = foam.side / 3
    b = B / side
    vol = abs(np.linalg.det(b))
    out = {}

    def small(**kw):
        return kelvin_small(pl, name, foam.n, **kw)

    def grid(m):
        g = (np.arange(m) + .5) / m - .5
        return np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ b

    if not like:
        t = small(price=0.)
        bal = balances(t)
        out["balances at rest from the top, opposite signs"] = bal[:6]
        top = bal[0][0]
        special = {"Gamma": (0, 0, 0), "H": (.5, .5, .5), "N": (.5, 0, 0)}
        for n, c in special.items():
            out["balances at %s from the top" % n] = balances(t, np.array(c) @ b)[:3]
        sides = jo.Sides(24, -1)
        for price in (top + 2, top + .5, top - .3):
            tb = small(price=price)
            out["index at a price of %.3f" % price] = {str(m): jo.index(tb, sides, grid(m), vol) for m in (12, 20)}
        # how the four levels leave nought
        tb = small(price=top)
        out["levels at the balance, lowest twelve sizes"] = np.sort(np.abs(np.linalg.eigvalsh(tb.at())))[:12]
        v = {}
        for nm, d in (("100", (1, 0, 0)), ("110", (1, 1, 0)), ("111", (1, 1, 1))):
            d = np.array(d) / np.linalg.norm(d)
            v[nm] = [float(x) for x in np.sort(np.abs(np.linalg.eigvalsh(tb.at(1e-3 * d))))[:4] / 1e-3]
        out["energy over wave number, hops times d, three directions"] = v
        # what walking and tie win alone, and the strengths
        out["lowest level of an end, no cuts: walking, walking and tie"] = [np.linalg.eigvalsh(small(price=0., tie=(0, 0), cut=0).at()[:48, :48])[0],
                                                                            np.linalg.eigvalsh(small(price=0., cut=0).at()[:48, :48])[0]]
        # how strong the tie has to be
        rows = []
        for u in np.arange(.5, 1.21, .02):
            r = balances(small(price=0., tie=(u, u)))
            rows.append([float(u), r[0] if r else None])
        out["first balance by strength of the tie, cut at one"] = rows

        def has(u):                                                 # the leans' own balance: fourfold and above 4.5 hops
            r = balances(small(price=0., tie=(u, u)))
            return any(x > 4.5 and m == 4 for x, m in r)
        lo, hi = .5, 1.2
        for _ in range(16):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if has(mid) else (mid, hi)
        out["least tie for the leans' own balance"] = hi
        rows = {}
        for nm, kw in {"tie 2": dict(tie=(2, 2)), "cut 0.5": dict(cut=.5), "partner's end 3 times slower": dict(walk=(1, 1 / 3), tie=(1, 1 / 3)),
                       "partner's end 3 times faster": dict(walk=(1, 3), tie=(1, 3)), "all at 4": dict(walk=(4, 4), tie=(4, 4), cut=4.)}.items():
            rows[nm] = balances(small(price=0., **kw))[:1]
        out["first balance with other strengths"] = rows
    else:
        for nm, kw in (("like signs", dict(minus=1)), ("one wire alone", dict(wires=(1,)))):
            t = small(price=0., **kw)
            r = balances(t)
            low = []
            for price in np.arange(0, 30.01, .25):
                low.append(least(small(price=price, **kw)))
            out[nm] = {"balances at rest": r[:4], "least level at rest over prices 0 to 30 in steps of a quarter": [min(low), float(np.arange(0, 30.01, .25)[int(np.argmin(low))])]}
        sides = jo.Sides(24, 1)
        g = grid(12)
        idx, gap = {}, {}
        for price in (0.5, 2., 4., 5.5, 7., 9., 15.):
            tb = small(price=price, minus=1)
            idx[str(price)] = jo.index(tb, sides, g, vol)
            gap[str(price)] = min(least(tb, k) for k in g[: len(g) // 2 + 1])
        out["like signs: index by price"] = idx
        out["like signs: least level over 865 waves by price"] = gap
    return out


def uneven(foam, tag):
    pl = jo.Places(foam)
    n = pl.n
    half = 2 * n

    def low(price, k=(0, 0, 0), m=12):
        t = pl.table(price)
        H = t.at(k, dense=False).tocsc()
        e = spl.eigsh(H + 1e-7 * sp.eye(H.shape[0]), k=m, sigma=0, which="LM", return_eigenvectors=False)
        return np.sort(np.abs(e))

    f = lambda p: low(p, m=8)[0]
    # the first balance from above
    ps = np.arange(9.5, 4.9, -.25)
    fs = np.array([f(p) for p in ps])
    i = next(j for j in range(1, len(ps) - 1) if fs[j] <= fs[j - 1] and fs[j] <= fs[j + 1])
    r = so.minimize_scalar(f, bounds=(ps[i + 1], ps[i - 1]), method="bounded", options={"xatol": 1e-5})
    top = float(r.x)
    out = {"voxels": foam.n, "corners": foam.nc, "balance": top, "lowest sizes there": low(top), "scan": [[float(p), float(x)] for p, x in zip(ps, fs)]}
    t = pl.table(top)
    v = []
    for d in np.eye(3):
        v.append([float(x) for x in low(top, .05 * d, 8)[:4] / .05])
    out["energy over wave number 0.05 at the balance, three directions"] = v
    return out


def larger(foam):
    """Added after: the same balance in a larger box, looked for between 5.8 and 6.8 hops only."""
    pl = jo.Places(foam)

    def low(price, m=6):
        H = pl.table(price).at(dense=False).tocsc()
        return np.sort(np.abs(spl.eigsh(H + 1e-7 * sp.eye(H.shape[0]), k=m, sigma=0, which="LM", return_eigenvectors=False)))

    r = so.minimize_scalar(lambda p: low(p, 4)[0], bounds=(5.8, 6.8), method="bounded", options={"xatol": 1e-4, "maxiter": 14})
    return {"voxels": foam.n, "corners": foam.nc, "balance": float(r.x), "lowest sizes there": low(float(r.x), 8), "looks": int(r.nfev)}


def uneven_index(foam, price, m, part, parts):
    """The index of an uneven foam at one price, a share of its waves. Half the waves do, since the film image gives the same."""
    pl = jo.Places(foam)
    sides = jo.Sides(pl.n, -1)
    b = te.TURN / foam.side
    g = ((np.arange(m) + .5) / m - .5) * b
    ks = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
    ks = ks[: len(ks) // 2]
    tb = pl.table(price)
    s = sum(2 * jo.index(tb, sides, [k], 1., small=True) for k in ks[part::parts])
    return {"price": price, "waves": m ** 3, "share of the index": s * b ** 3 / m ** 3, "part": [part, parts]}


if __name__ == "__main__":
    a = sys.argv[1]
    if a == "kelvin":
        out = kelvin()
    elif a == "like":
        out = kelvin(True)
    elif a == "wp":
        out = uneven(te.Foam(*te.weaire_phelan(2)), "wp")
    elif a == "larger":
        out = larger(te.Foam(*te.evened(int(sys.argv[3]), int(sys.argv[2]))))
    elif a == "index":                                      # index <seed or wp> <voxels> <price> <waves a side> <part> <parts>
        foam = te.Foam(*(te.weaire_phelan(2) if sys.argv[2] == "wp" else te.evened(int(sys.argv[3]), int(sys.argv[2]))))
        out = uneven_index(foam, float(sys.argv[4]), *map(int, sys.argv[5:8]))
    else:
        out = uneven(te.Foam(*te.evened(int(sys.argv[3]), int(sys.argv[2]))), "uneven")
    jo.save("light_%s.json" % "_".join(sys.argv[1:]), out)
    for k, v in out.items():
        print(k, "|", v)
