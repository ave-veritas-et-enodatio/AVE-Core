"""Added after the lines were fixed: with like signs no level at rest comes down to nought. Do waves that are not at rest?

For each price the least level is run down from the lowest places of an even net of waves. On Kelvin's foam only.
'window' asks over which prices that holds with like signs, and whether the waves at nought are single ones or whole lines.
Usage: jo_nought.py <part> <parts> | window <part> <parts>"""
import sys

import numpy as np
import scipy.optimize as so

import jo_common as jo
from jo_sign import KINDS, with_foursomes

te = jo.te
PRICES = np.r_[np.arange(0, 10.01, .5), 12., 15., 20., 30.]


def run(part, parts):
    foam = te.Foam(*te.kelvin(3))
    pl = jo.Places(foam)
    _, name = jo.one_voxel(foam, pl)
    b = 2 * np.pi * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float) / (foam.side / 3)
    m = 8
    g = (np.arange(m) + .37) / m - .5
    net = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ b
    cases = {"like signs, no foursomes": ({"plain": 0.}, dict(minus=1), 1), "opposite signs, no foursomes": ({"plain": 0.}, dict(minus=-1), -1)}
    for kind, four in KINDS.items():
        for s in (1., 4.):
            cases["%s, strength %.0f" % (kind, s)] = ({q: s * v for q, v in four.items()}, dict(tie=(0, 0)), -1 if "odd" in kind else 1)
    out = {}
    for tag, (four, kw, sign) in list(cases.items())[part::parts]:
        t = jo.fold(with_foursomes(pl, 0., four, **kw), name, 24, foam.n)
        sd = jo.Sides(24, sign)
        up, down = sd.plus.toarray(), sd.minus.toarray()
        E = np.diag(np.r_[np.ones(48), -np.ones(48)])
        e = up.conj().T @ E @ down
        q0 = lambda k: up.conj().T @ t.at(k) @ down
        Q = np.array([q0(k) for k in net])
        rows = []
        for price in PRICES:
            low = np.linalg.svd(Q + price * e, compute_uv=False)[:, -1]
            f = lambda k: np.linalg.svd(q0(k) + price * e, compute_uv=False)[-1]
            best = (low.min(), net[low.argmin()])
            for i in np.argsort(low)[:3]:
                r = so.minimize(f, net[i], method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-9, "maxfev": 260})
                if r.fun < best[0]:
                    best = (r.fun, r.x)
                if best[0] < 1e-6:
                    break
            rows.append([float(price), float(best[0]), float(np.linalg.norm(best[1]))])
        out[tag] = {"price, least level found, wave number there": rows,
                    "prices at which a level is nought (under 1e-5)": [p for p, x, _ in rows if x < 1e-5]}
        print(tag, "|", out[tag]["prices at which a level is nought (under 1e-5)"], "|", [(p, float("%.2g" % x), round(k, 2)) for p, x, k in rows], flush=True)
    return out


def window(part, parts):
    foam = te.Foam(*te.kelvin(3))
    pl = jo.Places(foam)
    _, name = jo.one_voxel(foam, pl)
    b = 2 * np.pi * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float) / (foam.side / 3)
    m = 10
    g = (np.arange(m) + .37) / m - .5
    net = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ b
    t = jo.fold(pl.table(0., minus=1), name, 24, foam.n)
    sd = jo.Sides(24, 1)
    up, down = sd.plus.toarray(), sd.minus.toarray()
    e = up.conj().T @ np.diag(np.r_[np.ones(48), -np.ones(48)]) @ down
    q0 = lambda k: up.conj().T @ t.at(k) @ down
    Q = np.array([q0(k) for k in net])
    rng = np.random.default_rng(1)
    way = rng.normal(size=(150, 3))
    way /= np.linalg.norm(way, axis=1)[:, None]
    rows = []
    for price in np.arange(.1, 6.01, .1)[part::parts]:
        low = np.linalg.svd(Q + price * e, compute_uv=False)[:, -1]
        f = lambda k: np.linalg.svd(q0(k) + price * e, compute_uv=False)[-1]
        best = (low.min(), net[low.argmin()])
        for i in np.argsort(low)[:5]:
            r = so.minimize(f, net[i], method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-10, "maxfev": 300})
            if r.fun < best[0]:
                best = (r.fun, r.x)
            if best[0] < 1e-7:
                break
        row = [round(float(price), 2), float(best[0]), [float(x) for x in best[1]]]
        if best[0] < 1e-6:                                          # round the wave at nought: does one way stay at nought?
            r = .03
            round_it = np.array([f(best[1] + r * w) for w in way])
            i = round_it.argmin()
            h = lambda a: f(best[1] + r * np.array([np.sin(a[0]) * np.cos(a[1]), np.sin(a[0]) * np.sin(a[1]), np.cos(a[0])]))
            a0 = [np.arccos(way[i, 2]), np.arctan2(way[i, 1], way[i, 0])]
            s = so.minimize(h, a0, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-10, "maxfev": 200})
            row += [float(s.fun / r), float(np.median(round_it) / r)]
        rows.append(row)
        print(row, flush=True)
    return {"like signs, Kelvin: price, least level, its wave, and round a wave at nought: least and middle level over distance": rows}


if __name__ == "__main__":
    a = sys.argv[1:]
    jo.save("nought_%s.json" % "_".join(a), window(*map(int, a[1:3])) if a[0] == "window" else run(*map(int, a[:2])))
