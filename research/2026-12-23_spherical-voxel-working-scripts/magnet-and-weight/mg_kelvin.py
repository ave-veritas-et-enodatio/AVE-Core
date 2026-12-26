"""Magnet and inertia of the end on Kelvin's foam, folded to one voxel: against its price, with other strengths, at other balances, pushed.

Usage: mg_kelvin.py price | strengths | pushed. Writes kelvin_<what>.json"""
import sys

import numpy as np

import mg_common as mg
import jo_light as jl

jo = mg.jo
FOAM = mg.foam("Kelvin", 3)
PLACES = jo.Places(FOAM)
NAME = jo.one_voxel(FOAM, PLACES)[1]
STRENGTHS = {"all alike": {}, "changes of wire twice as strong": dict(tie=(2, 2)), "pairs half as strong": dict(cut=.5), "steps without a change of wire: none": dict(walk=(0, 0)),
             "partner's end three times as fast": dict(walk=(1, 3), tie=(1, 3)), "partner's end three times as slow": dict(walk=(1, 1 / 3), tie=(1, 1 / 3))}


def table(price, **kw):
    return jo.fold(PLACES.table(price, **kw), NAME, 24, FOAM.n)


def slopes(t):
    """The table at rest, its slopes and its bends along the three axes."""
    H, V = t.at(), [t.at(along=a) for a in range(3)]
    W = np.zeros((3, 3) + H.shape, complex)
    for a in range(3):
        for b in range(3):
            np.add.at(W[a, b], (t.R, t.C), -t.V * t.D[:, a] * t.D[:, b])
    return H, V, W


def up(t):
    """The lowest level above nought: its height, one over its inertia, its magnet."""
    H, V, W = slopes(t)
    e, u = np.linalg.eigh(H)
    E = e[e > 0].min()
    here = abs(e - E) < 1e-9
    P, Q, far = u[:, here], u[:, ~here], e[~here]
    X = [Q.conj().T @ v @ P for v in V]
    D = np.array([[X[a].conj().T @ (X[b] / (E - far)[:, None]) for b in range(3)] for a in range(3)])
    S = np.array([[P.conj().T @ W[a, b] @ P for b in range(3)] for a in range(3)])
    return E, S + D + D.transpose(1, 0, 2, 3), -.5j * np.einsum("abc,abij->cij", mg.EPS, D)


def speed(t):
    """Top speed of the four states at a balance."""
    H, V, _ = slopes(t)
    e, u = np.linalg.eigh(H)
    P = u[:, np.argsort(abs(e))[:4]]
    v = P.conj().T @ V[0] @ P
    return float(np.sqrt(np.trace(v @ v).real / 4))


def twofold(t, c):
    E, inv, mu = up(t)
    if inv.shape[-1] != 2:
        return {"rest energy": E, "states in the level": inv.shape[-1]}
    M, G, _ = mg.numbers(inv, mu)
    return {"rest energy": E, "inertia times own speed squared over rest energy": float(c ** 2 / E / M[0, 0]), "half of g": mg.half_g(M, G, np.array([0, 0, 1.])),
            "half of g along the body's diagonal": mg.half_g(M, G, np.ones(3) / 3 ** .5)}


def by_price():
    top = jl.balances(table(0.))[0]
    c = speed(table(top[0]))
    above = [1e-3, 2e-3, 5e-3, .01, .02, .05, .1, .2, .3, .5, .7, 1., 1.5, 2., 3., 4., 6., 10., 20., 50., 100., 1000.]
    return {"balance and levels there": top, "own top speed": c, "above": [{"above": x, **twofold(table(top[0] + x), c)} for x in above],
            "below": [{"below": x, **twofold(table(top[0] - x), c)} for x in (1e-3, .01, .1, .5)]}


def by_strengths():
    out = {}
    for tag, kw in STRENGTHS.items():
        b = jl.balances(table(0., **kw))
        first = next(x for x in b if x[1] == 4)                             # the first balance with one twofold level and its opposite
        c = speed(table(first[0], **kw))
        near, far = twofold(table(first[0] + 1e-3, **kw), c), twofold(table(first[0] + .3, **kw), c)
        out[tag] = {"balances from the top, and levels there": b[:3], "first with a twofold level": first[0], "own top speed": c, "a thousandth of a step above": near, "three tenths above": far,
                    "half of g less one, for each step of rest energy": (near["half of g"] - 1) / near["rest energy"],
                    "inertia's miss, for each step of rest energy": (near["inertia times own speed squared over rest energy"] - 1) / near["rest energy"]}
    # a level of four that comes down to nought
    for tag, kw in (("all alike", {}), ("partner's end three times as slow", STRENGTHS["partner's end three times as slow"])):
        b = next(x for x in jl.balances(table(0., **kw)) if x[1] == 8)
        E, inv, mu = up(table(b[0] + 1e-3, **kw))
        w = np.linalg.eigvalsh((inv[2, 2] + inv[2, 2].conj().T) / 2)
        m = np.linalg.eigvalsh((mu[2] + mu[2].conj().T) / 2)
        out["fourfold level, " + tag] = {"balance": b[0], "rest energy": E, "states in the level": len(w), "one over the inertia along an axis, times rest energy": w * E, "magnet along an axis, times rest energy": m * E}
    return out


def pushed():
    top = jl.balances(table(0.))[0][0]
    c = speed(table(top))
    out = {"own top speed": c}
    for above in (.01, .1):
        t = table(top + above)
        E = twofold(t, c)["rest energy"]
        rows = []
        for share in (.1, .3, .5, .7, .9, .99):                             # speed over own top speed that E and k should give
            k = E / c * share / np.sqrt(1 - share ** 2)
            miss = []
            for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (3, 2, 1)):
                e = np.linalg.eigvalsh(t.at(k * np.array(d) / np.linalg.norm(d)))
                e = e[e > 0][:2]
                miss += list(e / np.sqrt(E ** 2 + (c * k) ** 2) - 1)
            rows.append({"speed over own top speed": share, "wave number": k, "energy over the law's, less one: least and largest": [min(miss), max(miss)]})
        out["rest energy %.5f" % E] = rows
    return out


if __name__ == "__main__":
    what = sys.argv[1]
    out = {"price": by_price, "strengths": by_strengths, "pushed": pushed}[what]()
    mg.save("kelvin_%s.json" % what, out)
    for k, v in out.items():
        print(k, "|", v if not isinstance(v, (dict, list)) or len(str(v)) < 200 else "")
        if len(str(v)) >= 200:
            for r in (v if isinstance(v, list) else v.items()):
                print("     ", r)
