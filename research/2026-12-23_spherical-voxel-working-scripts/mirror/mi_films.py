"""How fast each half can run on a real film: sheets laid parallel to the boundary between voxels and gaps. Line Q572.

A sheet at the distance x from a film with outward direction n (from voxel to gap), H half the sum of its two bends and K their product has
the points X + x n, the same directions, the area element times e = 1 + 2 x H + x^2 K, and the bends (H + x K) / e and K / e.

On a sheet the wave obeys D = sigma . (n x p) + H, which joins spin along n only to spin against n. Take the two lowest waves of each kind,
S+ and S-. A half of the electron is S+ and S- in equal amounts, a quarter turn apart, and its level changes with the phase k from repeat to
repeat by the size of <S-| sigma . (n x k) |S+>. That is its top speed, in units of the wave's own speed on the sheet. On the exact
film it is two thirds.

The half on the voxel's side sits where the average bend is +BEND over the voxel's radius, the one on the gap's side where it is -BEND.
BEND is the store of 0.8 hops above the balance: on the four-port net one hop is 1 / (2 root 3) of the wave's speed over the radius.

even [cap] [top]    the exact four-port film and the formula's film with half the space in voxels: both sides, and how the speed falls with the bend
lopsided <share>    a film made by the formula for another share of space in voxels

Lengths in voxel radii. Usage: mi_films.py <task> [arguments]. Writes <arguments>.json into out/."""
import json, os, sys

import numpy as np
import scipy.linalg as la
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "tie")]
from ti_lib import Boundary, surface, smooth, bd_film        # noqa: E402

BEND = .8 / (2 * np.sqrt(3))
TURN = -8 * np.pi                                           # the two bends multiplied, added up over a repeat of two voxels


def film(kind, n, share=.5):
    """A film with the product of its bends at every point."""
    s = surface(kind, n, share)
    if kind == "exact":
        # on this film the product of the bends hangs on the direction alone (Weierstrass): it is nought along the eight body diagonals
        N = s["N"]
        with np.errstate(divide="ignore", invalid="ignore"):
            z = np.where(N[:, 2] > 0, -N[:, 2], N[:, 2])
            w = (N[:, 0] + 1j * N[:, 1]) / (1 - z)
        K = -abs(w ** 8 - 14 * w ** 4 + 1) / (1 + abs(w) ** 2) ** 4
        s["K"] = K * TURN / (s["w"] @ K)
    else:
        K = smooth(kind, share, n)[4] * bd_film.R ** 2
        s["K"] = np.tile(K, len(s["X"]) // len(K))
    s["turning"] = float(s["w"] @ s["K"] / TURN)
    return s


def sheet(s, x):
    e = 1 + 2 * x * s["H"] + x * x * s["K"]
    assert e.min() > 0, "the sheets run into each other"
    return dict(X=s["X"] + x * s["N"], N=s["N"], w=s["w"] * e, H=(s["H"] + x * s["K"]) / e, A=s["A"], c=s["c"], K=s["K"] / e)


def average(s, x=0.):
    t = sheet(s, x)
    return float(t["w"] @ t["H"] / t["w"].sum())


def distance(s, bend):
    """Where the sheet with this average bend lies, counted from the film toward the gaps."""
    return float(brentq(lambda x: average(s, x) - bend, -.45, .45, xtol=1e-14))


def half(s, cap=11., top=7.):
    """Lowest level and top speed of a half on a sheet, along the three axes."""
    b = Boundary(s, cap, top)
    k = b.K
    u, m, v = la.svd(b.D[k:, :k])
    u, v = u[:, -2:], v.conj().T[:, -2:]
    out = []
    for q in np.eye(3):
        out.append(la.svdvals(u.conj().T @ b.push(q)[k:, :k] @ v))
    out = np.array(out)
    return dict(bend=b.bend, level=float(m[-1]), next=float(m[-3]), speed=float(out.mean()), uneven=float(np.ptp(out)), lost=b.lost, waves=2 * k)


def even(cap=11., top=7.):
    out = {"bend where a half sits": BEND}
    for name, s in (("exact film", film("exact", 10)), ("formula's film, one half", film("plain", 14))):
        rows = []
        for b in (0., BEND / 2, BEND, 1.5 * BEND):
            for sign in (1, -1) if b else (1,):
                x = distance(s, sign * b) if b or name != "exact film" else 0.
                rows.append(dict(half(sheet(s, x), cap, top), wanted=sign * b, distance=x))
        mid = rows[0]["speed"]
        out[name] = {"turning": s["turning"], "rows": rows, "the two sides at BEND differ by": rows[3]["speed"] / rows[4]["speed"] - 1,
                     "speed lost, over the square of the bend": [(1 - r["speed"] / mid) / r["wanted"] ** 2 for r in rows[1:]]}
    return out


def lopsided(share):
    s = film("plain", 14, share)
    b0 = average(s)
    left, right = (half(sheet(s, distance(s, sign * BEND))) for sign in (1, -1))
    part = (right["speed"] - left["speed"]) / (.5 * (right["speed"] + left["speed"]))
    return {"share": share, "average bend of the film": b0, "distances": [distance(s, sign * BEND) for sign in (1, -1)], "left half, voxel's side": left, "right half, gap's side": right, "parting": part, "parting over the bend": part / b0,
            "bend allowed for 4.7e-25": 4.7e-25 / abs(part / b0)}


if __name__ == "__main__":
    a = sys.argv[1:]
    r = globals()[a[0]](*[float(x) for x in a[1:]])
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    json.dump(r, open(os.path.join(HERE, "out", "_".join(a) + ".json"), "w"), indent=1)
    print(json.dumps(r, indent=1)[:5000])
