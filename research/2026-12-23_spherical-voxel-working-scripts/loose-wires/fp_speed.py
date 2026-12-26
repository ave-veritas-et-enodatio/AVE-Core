"""Added after the lines were fixed, for Q1845: how fast a light end runs if it costs as little as on loose wires, and what would let it
run as fast as light. Light has 2 hops of energy for each kd, so an end whose energy rises by s steps for each kd needs steps of 2/s hops.
Usage: fp_speed.py kelvin | <seed>"""
import json
import os
import sys
from pathlib import Path

import numpy as np
import scipy.optimize as so

import fp_common as fp
import fp_halves as fh
import jo_common as jo

te = fp.te
FOLDER = Path(os.environ.get("FP_OUT", fp.HERE / "out"))
START = "one unit, whole in place", "price of one end there, mean and least and most over the corners, hops"
first = lambda name: json.loads((FOLDER / ("first_%s.json" % name)).read_text())[START[0]][START[1]][0]     # what an end costs where the right filling takes over


def parts(pl, fold=lambda t: t):
    """The table as a sum: price, walking, changing wires, cuts."""
    get = lambda **kw: fold(pl.table(**{**dict(price=0., walk=(0, 0), tie=(0, 0), cut=0.), **kw}))
    return get(price=1.), get(walk=(1, 1)), get(tie=(1, 1)), get(cut=1.)


def speeds(v, along):
    """Of the four states v: speed in each direction, and how sharp their hand is (1: all the way)."""
    V = [v.conj().T @ (m @ v) for m in along]
    s = [float(np.sqrt(np.trace(m @ m).real / 4)) for m in V]
    X = -1j * V[0] @ V[1] @ V[2] / np.prod(s)
    return s, float(abs(np.linalg.eigvalsh((X + X.conj().T) / 2)).min())


def kelvin():
    foam = te.Foam(*te.kelvin(3))
    pl = jo.Places(foam)
    _, name = jo.one_voxel(foam, pl)
    P, W, T, C = parts(pl, lambda t: jo.fold(t, name, 24, foam.n))
    at = lambda ratio, w, **k: ratio * P.at(**k) + w * W.at(**k) + T.at(**k) + C.at(**k)
    sign = P.at().diagonal().real

    def light(w):
        """All prices, in steps, at which just four levels are nought, and the speed there."""
        e = -np.linalg.eigvals(sign[:, None] * at(0., w))
        real = np.sort(e[abs(e.imag) < 1e-6].real)[::-1]
        out, i = [], 0
        while i < len(real):
            j = i
            while j + 1 < len(real) and real[i] - real[j + 1] < 1e-5:
                j += 1
            if j - i == 3 and real[i] > 0:
                x, v = np.linalg.eigh(at(real[i], w))
                out.append((float(real[i]), float(np.mean(speeds(v[:, np.argsort(abs(x))[:4]], [at(0., w, along=a) for a in range(3)])[0]))))
            i = j + 1
        return out
    price = first("Kelvin")
    ratio, s = light(1.)[0]
    out = {"price of an end, hops": price, "all steps alike": {"balance, in steps": ratio, "steps, hops": price / ratio, "share of light's speed": price / ratio * s / 2, "price it would need to run as fast as light, hops": 2 / s * ratio}}
    theirs = json.loads((fp.ROOT / "joint/out/speed.json").read_text())["steps of both ends alike: walking, tie, cut one"]
    low = min(theirs, key=lambda r: r[2]["price_then"])
    out["the other lane's settings: least price at which an end runs as fast as light, hops"] = {"walking": low[0], "changing wires": low[1], "price": low[2]["price_then"], "settings": len(theirs)}
    last = lambda w: min(light(w), key=lambda x: x[0])                      # the balance that walking against brings down to nothing
    w = so.brentq(lambda w: price * last(w)[1] / 2 / last(w)[0] - 1, -.39, -.2, xtol=1e-6)
    ratio, s = last(w)
    out["walking against the other steps"] = {"as fast as light at": w, "price in steps": ratio, "steps, hops": 2 / s, "share of light's speed at -0.32 and -0.36": [price * last(x)[1] / 2 / last(x)[0] for x in (-.32, -.36)]}
    # is it the only light thing there? The least level over the waves of the whole net
    b = te.TURN * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float) / (foam.side / 3)
    g = (np.arange(16) + .5) / 16 - .5
    ks = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ b
    shift = np.stack(np.meshgrid(*[(-1, 0, 1)] * 3, indexing="ij"), -1).reshape(-1, 3) @ b
    ks = ks[: len(ks) // 2]                                                 # the film image gives the other half the same
    size = np.linalg.norm(ks[:, None] - shift[None], axis=2).min(1)
    low = np.array([abs(np.linalg.eigvalsh(at(ratio, w, k=k))).min() for k in ks]) * 2 / s
    out["walking against the other steps"]["least level over all waves with kd over 1, hops"] = float(low[size > 1].min())
    return out


def uneven(seed):
    foam = te.Foam(*te.evened(30, seed))
    pl = jo.Places(foam)
    price = first(seed)
    known = json.loads((FOLDER / ("halves_%d.json" % seed)).read_text())["balance with this share of the uneven price"]["1.0"]
    top = known["balance, mean price in steps"]
    out = {"price of an end, hops": price, "all steps alike": {"balance, in steps": top, "share of light's speed, three directions": [price / top * s / 2 for s in known["speeds"]],
                                                              "price it would need to run as fast as light, hops": 2 / float(np.mean(known["speeds"])) * top}}
    C = np.linalg.inv(foam.corner_net().toarray() + 1 / foam.nc) - 1 / foam.nc + fp.EWALD / (4 * np.pi * foam.side)
    D = fh.ops(pl.n)[1] * np.tile(np.repeat(np.diag(C) / np.diag(C).mean(), 4), 4)
    _, W, T, K = parts(pl)
    rows = {}
    for w, guess in ((.7, top - 1.4), (.4, top - 2.9)):
        H = w * W.at(dense=False) + T.at(dense=False) + K.at(dense=False)
        r = so.minimize_scalar(lambda p: fh.low(H, D, p, 4)[0], bounds=(guess - .3, guess + .3), method="bounded", options={"xatol": 3e-3, "maxiter": 9})
        sizes, v = fh.low(H, D, float(r.x), 8, True)
        s, hand = speeds(np.linalg.qr(v[:, :4])[0], [w * W.at(along=a, dense=False) + T.at(along=a, dense=False) + K.at(along=a, dense=False) for a in range(3)])
        rows[str(w)] = {"balance, in steps": float(r.x), "four lowest and next, in steps": [float(sizes[0]), float(sizes[4])], "hand": hand, "share of light's speed, mean": price / float(r.x) * float(np.mean(s)) / 2}
    out["walking less strong than the other steps"] = rows
    return out


if __name__ == "__main__":
    a = sys.argv[1]
    out = kelvin() if a == "kelvin" else uneven(int(a))
    fp.save("speed_%s.json" % a, out)
    for k, v in out.items():
        print(a, k, "|", v)
