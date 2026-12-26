"""Q1844 and Q1845: what tells the light electron's left half from its right half, and whether an uneven price spoils a light end.

Uses the table of "Test phase handover in foam swaps" (joint/jo_common.py): ends in wire 1 and 2, and missing opposite ends in wire 1 and 2.
At the balance four of its levels come down to nought. The hand is the product of the three parts of the speed on these four.
Usage: fp_halves.py kelvin | <seed>"""
import json
import sys

import numpy as np
import scipy.linalg as sl
import scipy.optimize as so
import scipy.sparse as sp
import scipy.sparse.linalg as spl

import fp_common as fp
import jo_common as jo
import jo_light as jl

te = fp.te


def ops(n):
    """Which wire, and end or missing opposite end, for the order plus 1, plus 2, missing minus 1, missing minus 2."""
    return np.repeat([1, -1, 1, -1], n), np.repeat([1, 1, -1, -1], n)


def look(table, P, n):
    """P: the four states at the balance, as columns."""
    wire, end = ops(n)
    V = [P.conj().T @ (table.at(along=a, dense=False) @ P) for a in range(3)]
    c = [np.sqrt(np.trace(v @ v).real / 4) for v in V]
    X = -1j * V[0] @ V[1] @ V[2] / np.prod(c)
    e, u = np.linalg.eigh((X + X.conj().T) / 2)
    half = [P @ u[:, :2], P @ u[:, 2:]]                                     # one hand and the other, two spins each
    Z = P.conj().T @ (end[:, None] * P)                                     # end or missing opposite end, on the four states
    b = np.linalg.eigvalsh(Z)
    H = u @ np.diag(np.sign(e)) @ u.conj().T
    B = Z / np.sqrt(np.trace(Z @ Z).real / 4)
    L, R = P @ H, P                                                         # one half less the other, on all places, is L R+
    m = 2 * n
    where = (L * R.conj()).sum(1).real                                      # two spins each, so each half adds up to 2
    size = lambda a, b: float(np.sqrt(abs(np.trace((a.conj().T @ a) @ (b.conj().T @ b)))))
    return {"speeds, hops times d": c, "hand": e, "wire 1 less wire 2 in each half, both spins": [float(np.sum(wire[:, None] * abs(h) ** 2) / 2) for h in half],
            "ends less missing ends in each half": [float(np.sum(end[:, None] * abs(h) ** 2) / 2) for h in half],
            "one half less the other: largest difference in where they sit": float(abs(where).max()),
            "share of a half that sits elsewhere than the other: by place and wire and kind, by place and wire, by place": [float(abs(where.reshape(2, 2, n).sum(s)).sum() / 4) for s in ((), 0, (0, 1))],
            "largest difference between the wires at one place, in each half": [float(abs(np.diff((abs(h) ** 2).sum(1).reshape(2, 2, n), axis=1)).max()) for h in half],
            "one half less the other: between ends, between missing ends, between the two": [size(L[:m], R[:m]), size(L[m:], R[m:]), size(L[:m], R[m:])],
            "the two states at rest: ends less missing ends": b, "do they make the halves as equal shares with opposite signs, remainder of 2": float(np.linalg.norm(B @ H + H @ B, 2))}


def kelvin():
    foam = te.Foam(*te.kelvin(3))
    pl = jo.Places(foam)
    _, name = jo.one_voxel(foam, pl)
    out = {}
    for tag, kw in {"all at 1": {}, "changing wires 2": dict(tie=(2, 2)), "no walking": dict(walk=(0, 0)), "cuts 0.5": dict(cut=.5),
                    "partner's end 3 times slower": dict(walk=(1, 1 / 3), tie=(1, 1 / 3))}.items():
        small = lambda price: jo.fold(pl.table(price=price, **kw), name, 24, foam.n)
        all_ = jl.balances(small(0.))
        top, times = next(b for b in all_ if b[1] == 4)                     # the highest price at which just four levels are nought
        t = small(top)
        e, v = np.linalg.eigh(t.at())
        P = v[:, np.argsort(abs(e))[:4]]
        out[tag] = {"balance with four levels": top, "all balances from the top, and how many levels": all_[:4], **look(t, P, 24)}
    return out


def low(T, D, price, m, vectors=False):
    H = (T + price * sp.diags(D)).tocsc()
    e, v = spl.eigsh(H + 1e-7 * sp.eye(H.shape[0]), k=m, sigma=0, which="LM", v0=np.ones(H.shape[0]))
    i = np.argsort(abs(e))
    return (abs(e[i]), v[:, i]) if vectors else abs(e[i])


def uneven(seed):
    foam = te.Foam(*te.evened(30, seed))
    pl = jo.Places(foam)
    known = json.loads((fp.ROOT / "joint/out" / ("light_uneven_%d_30.json" % seed)).read_text())["balance"]
    t = pl.table(known)
    P = np.linalg.qr(low(t.at(dense=False), np.zeros(4 * pl.n), 0., 4, True)[1])[0]
    out = {"balance": known, **look(t, P, pl.n)}
    # each corner with its own price, as on loose wires: a partner's end at the corner
    C = np.linalg.inv(foam.corner_net().toarray() + 1 / foam.nc) - 1 / foam.nc + fp.EWALD / (4 * np.pi * foam.side)
    own = np.repeat(np.diag(C) / np.diag(C).mean(), 4)                      # four places at each corner
    T, sign = pl.table(0.).at(dense=False), ops(pl.n)[1]
    out["price from corner to corner, spread over the mean"] = float(own.std())
    rows = {}
    for part in (.5, 1.):
        D = sign * np.tile(1 + part * (own - 1), 4)
        ps, f = [7.4], [low(T, D, 7.4, 4)[0]]
        while len(f) < 3 or f[-1] < f[-2]:                                  # down from above to the first lowest place
            ps.append(ps[-1] - .3)
            f.append(low(T, D, ps[-1], 4)[0])
        r = so.minimize_scalar(lambda p: low(T, D, p, 4)[0], bounds=(ps[-1], ps[-3]), method="bounded", options={"xatol": 1e-3})
        sizes, v = low(T, D, float(r.x), 8, True)
        rows[str(part)] = {"balance, mean price in steps": float(r.x), "lowest sizes there": sizes,
                           "speeds": look(pl.table(0.), np.linalg.qr(v[:, :4])[0], pl.n)["speeds, hops times d"]}
    out["balance with this share of the uneven price"] = rows
    return out


if __name__ == "__main__":
    a = sys.argv[1]
    out = kelvin() if a == "kelvin" else uneven(int(a))
    fp.save("halves_%s.json" % a, out)
    for k, v in out.items():
        print(k, "|", v if not isinstance(v, dict) else "")
        if isinstance(v, dict):
            for s, t in v.items():
                print("    ", s, ":", t)
