"""The bend alone, a coat alone, and both, on the four-port boundary: lines Q560 to Q563. See ti_lib.py for the equations.

alone           Q561: the plain grips on the exact film and on an uneven one with like sides, at three strengths of the coat, and what
                kind of electron a coat on one side leaves.
bent <share>    Q560 and Q563: one film with that share of space in voxels (0.45 and 0.4 were added after).
random <part> <of>   Q562: 200 random coats on the exact film.
sizes <film>    reported: the same sizes with the twins taken out more weakly and more strongly, with fewer and more waves kept, and
                with the twins struck from the list of waves.
uneven <share>  reported: how far a light half is lifted if the hiding is not alike for plus and minus.

Levels in the wave's speed on the boundary over the voxel's radius, "the voxel's own level". Usage: ti_film.py <task> [arguments].
Each run writes <arguments>.json in the current folder."""
import json, sys

import numpy as np
import scipy.linalg as la

from ti_lib import E2, SG, Boundary, Pair, _spread, lattice, surface

HIDE, PLAIN = .5, ("on the spot", "along", "bulge", "one side")


def alone():
    out = {}
    for name, s in (("exact film", surface("exact", 10)), ("formula's film, one half", surface("plain", 14, .5))):
        b = Boundary(s)
        p = Pair(b, HIDE)
        o = out[name] = {"waves kept on a strand": 2 * b.K, "average bend": b.bend, "bend, root mean square": b.rms, "speed of the still waves": p.speed,
                         "level of a hidden twin": float(np.sort(abs(la.eigvalsh(p.HA)))[2]), "grips": {}}
        for level in (.05, .3, 1.):
            for g in PLAIN:
                r = p.between(level, b.grip(g))
                o["grips"].setdefault(g, {})[str(level)] = r["weight"] / level
        # the electron that a coat on one side leaves, a twentieth of the voxel's own level strong
        level, J = .05, b.grip("one side")
        rows = []
        for q in (0., .02, .05, .1, .15):
            for d in ((1, 0, 0), (1, 1, 1)):
                k = q * np.array(d) / np.linalg.norm(d)
                e, u = la.eigh(Pair(b, HIDE, k=k).whole(level, J))
                j = np.argsort(abs(e))
                rows.append((q, d, np.sort(abs(e))[:5].tolist()))
                if q == 0.:
                    v, n, m = u[:, j[:4]], p.size, p.m
                    has = lambda x: float(np.linalg.norm(x.conj().T @ v) ** 2 / 4)
                    pad = lambda c, strand: np.vstack([np.zeros((strand * n, 2)), c, np.zeros(((2 - strand) * n - len(c), 2))])
                    y = lambda strand: np.eye(2 * n)[:, strand * n + m:strand * n + m + 2 * p.ny]
                    r = b.right()[0]
                    o["electron"] = {"left, with label": has(pad(b.still(-r), 0)) + has(y(0)), "left, without": has(pad(b.still(-r), 1)),
                                     "right, with label": has(pad(b.still(r), 0)), "right, without": has(pad(b.still(r), 1)) + has(y(1))}
        w = rows[0][2][0]
        # the still waves' speed is slowed by the same dressing as the weight; fit it on the smallest phase
        speed = np.sqrt(rows[2][2][0] ** 2 - w * w) / .02
        o["electron"].update({"weight over level": w / level, "speed": float(speed), "next level": rows[0][2][4],
                              "levels against root(w^2 + (speed k)^2), worst": max(abs(r[2][i] / np.sqrt(w * w + (speed * r[0]) ** 2) - 1) for r in rows for i in range(4)),
                              "levels": rows})
    return out


def bent(share):
    s = surface("plain", 14, float(share))
    b = Boundary(s)
    p = Pair(b, HIDE)
    e = np.sort(abs(la.eigvalsh(p.HA)))
    f = np.sort(abs(la.eigvalsh(p.HB)))
    out = {"share": float(share), "average bend": b.bend, "bend, root mean square": b.rms, "rest rate with all waves in place": float(b.rates[0]),
           "rest rate over average bend": float(b.rates[0] / abs(b.bend)), "twins out: level of the left half on A": e[:2].tolist(), "and of the right half on B": f[:2].tolist(),
           "next level": float(min(e[2], f[2])), "grips": {}}
    for level in (.05, 1.):
        for g in PLAIN:
            r = p.between(level, b.grip(g))
            out["grips"].setdefault(g, {})[str(level)] = {"weight over level": r["weight"] / level, "share": r["weight"] / level / abs(b.bend), "halves lifted by": max(r["left"], r["right"])}
    # all levels at once, for a small coat
    for g in PLAIN:
        out["grips"][g]["by all levels"] = float(np.sort(abs(la.eigvalsh(p.whole(.01, b.grip(g)))))[0] / .01)
    return out


def random(part, of):
    s = surface("exact", 10)
    b = Boundary(s)
    p = Pair(b, HIDE)
    # the step from voxel to gap: half the cube's edge, which is four radii long
    cube = [t @ s["A"] for t in np.array(np.meshgrid(*[np.arange(-2, 3)] * 3, indexing="ij")).reshape(3, -1).T]
    step = next(t for t in cube if abs(np.linalg.norm(t) - 4) < 1e-6) / 2
    inv = np.linalg.inv(s["A"])
    assert _spread(s["X"][:40] + step, -s["N"][:40], s["X"], s["N"], inv) < 1e-6
    G = lattice(s["A"], 5.6)
    odd = np.round(G @ step / np.pi).astype(int) % 2 == 1
    P = np.exp(1j * s["X"] @ G.T)
    w = s["w"] / s["w"].sum()
    flat = np.eye(3) - s["N"][:, :, None] * s["N"][:, None, :]
    rows = []
    for i in range(int(part), 200, int(of)):
        rng = np.random.default_rng(1000 + i)
        c = rng.normal(size=(5, len(G))) + 1j * rng.normal(size=(5, len(G)))
        row = []
        for alike in (True, False):
            # alike for both sides: what stands by itself comes back after the step, and what goes with n (or lies in the sheet) changes sign
            a = P @ (c[0] * (odd != alike))
            r = P @ (c[1] * (odd == alike))
            t = np.einsum("pij,pj->pi", flat, P @ (c[2:] * (odd == alike)).T)
            M = a[:, None, None] * E2 + 1j * r[:, None, None] * b.nS + np.einsum("pl,lab->pab", t, SG)
            M *= 1 / 3 / np.sqrt(w @ (abs(M) ** 2).sum((1, 2)) / 2)
            row.append(p.between(1., b.put(M))["weight"] * 3)
        rows.append([i] + row)
    return {"waves in the pattern": len(G), "rows": rows}


def sizes(film):
    s = surface("exact", 10) if film == "exact" else surface("plain", 14, float(film))
    over = lambda g, b: 1 if g == "one side" else max(abs(b.bend), 1e-3)
    out = {"film": film, "rows": []}
    for top in (5., 7., 9.):
        b = Boundary(s, 11., top)
        for hide in (.1, .25, .5, 1., 2.):
            p = Pair(b, hide, 6.5 if top < 9 else 8.)
            out["rows"].append({"top": top, "hide": hide, "level of a hidden twin": float(np.sort(abs(la.eigvalsh(p.HA)))[2]),
                                **{g: p.between(.01, b.grip(g))["weight"] / .01 / over(g, b) for g in ("one side", "along", "bulge")}})
    # the twins struck from the list: only the two light halves are left at the middle
    r = b.right()[0]
    out["twins struck out"] = {g: float(la.svdvals(b.still(-r).conj().T @ b.grip(g) @ b.still(r)).max() / over(g, b)) for g in ("one side", "along", "bulge")}
    return out


def uneven(film):
    """The wave that hides a twin is lifted by u times its hold, so that plus and minus are no longer alike."""
    b = Boundary(surface("plain", 14, float(film)))
    out = {"film": film, "average bend": b.bend, "rows": []}
    for u in (.003, .01, .03):
        p = Pair(b, HIDE)
        for H in (p.HA, p.HB):
            H[p.m:, p.m:] += u * HIDE * np.eye(2 * p.ny)
        r = p.between(0., b.grip("on the spot"))
        out["rows"].append({"unevenness": u, "left half lifted by": r["left"], "over the hold and the unevenness": r["left"] / HIDE / u})
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    r = globals()[a[0]](*a[1:])
    json.dump(r, open("_".join(a) + ".json", "w"), indent=1)
    print(json.dumps(r)[:3500])
