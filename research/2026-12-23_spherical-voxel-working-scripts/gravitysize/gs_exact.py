"""Q2657, Q2661: foams with all voxels alike in the closed bent space, foams in good order in flat space, and closed formulas for one ball and for pure chance.

Closed foams: 5, 8, 10, 48 and 120 alike voxels. Only the ones of 5, 8 and 120 also balance as soap does, with every angle just right (published, arXiv 0810.5724).
Flat: Kelvin's, Weaire and Phelan's A15, the Laves order C15 (sizes as in walllaw/), twelve walls. Noise with springs, and with whole lines wall by wall as in
section 9UD, so that the two spaces are counted alike; for the flat ones also by the finer sum of hd_lib (lightw). On the foam of twelve walls some seams have
no length, so only the finer sum has a value there.

Pure chance, any n: a point lies on a wall if two corners are just as far from it and none nearer. With V(r) the room of a ball of radius r, the walls of n corners
thrown on the closed space come to  n(n-1)/2 (1/2pi^2) (4/3)(4 pi)^2 / 1  integral of sin^4 r (1 - V/2pi^2)^(n-2) dr  in all (mine; 4/3 is the mean way between two
points of a unit ball's skin)."""
import json

import gs_lib as gs
import numpy as np
from numpy.polynomial.legendre import leggauss

say = gs.Say("exact.txt")
hd, bd, bb = gs.hd, gs.bd, gs.bb


def flat(kind):
    hair = np.eye(3) + 1e-5 * np.random.default_rng(3).standard_normal((3, 3))
    if kind == "Kelvin":
        X, L = hd.bcc(1)
        return hd.Foam(X, np.zeros(2), L), 10
    if kind == "twelve walls":
        L = np.linalg.inv(np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1.0]])) * 4 ** (1 / 3)
        L = L @ hair
        L /= abs(np.linalg.det(L)) ** (1 / 3)
        return hd.Foam(np.zeros((1, 3)), np.zeros(1), L, rng=2), 8
    if kind == "A15":
        X, big, w = [(0, 0, 0), (.5, .5, .5), (.25, 0, .5), (.75, 0, .5), (.5, .25, 0), (.5, .75, 0), (0, .5, .25), (0, .5, .75)], 2, 0.0
    else:
        fcc = np.array([(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)])
        X = np.vstack([p + fcc for p in np.array([(0, 0, 0), (.25, .25, .25), (.625, .625, .625), (.625, .875, .875), (.875, .625, .875), (.875, .875, .625)])]) % 1
        big, w = 8, -0.075
    X = np.array(X, float)
    n = len(X)
    a = n ** (1 / 3)
    return hd.Foam(X * a, np.r_[np.full(big, w), np.zeros(n - big)], np.eye(3) * a), 2


def flat_row(kind):
    F, k = flat(kind)
    ks = hd.grid(k, F.L)
    n = F.n
    C = F.A / F.l
    ring = np.zeros(F.m)
    np.add.at(ring, F.tc.ravel(), np.repeat(F.K, 3))
    e = F.light(ks) / n if kind != "twelve walls" else np.nan
    return dict(foam=kind, x=0.0, corners=F.nt / n - F.m / n + 1, walls=F.A.sum() / n, span2=(F.A * F.l ** 2).sum() / n, springs=e, whole=e + bb.alone(C, ring).sum() / n,
                finer=F.lightw(ks, tol=1e-9) / n, plain=F.plain(ks) / n, rooms=float(F.V.std()))


say("PART 1. Foams in good order, a voxel")
say("  %-24s %6s %8s %8s %10s %8s %8s %8s %8s" % ("foam", "x", "corners", "walls", "walls l^2", "springs", "whole", "finer", "plain"))
rows = []
for kind in ("Kelvin", "A15", "C15", "twelve walls"):
    r = flat_row(kind)
    rows.append(r)
    say("  %-24s %6.3f %8.3f %8.4f %10.4f %8.4f %8.4f %8.4f %8.4f   rooms differ by %.3f" % tuple(r[k] for k in ("foam", "x", "corners", "walls", "span2", "springs", "whole", "finer", "plain", "rooms")))
for n in (120, 48, 10, 8, 5):
    p = gs.exact(n) + 1e-9 * np.random.default_rng(1).standard_normal((n, 4))
    p /= np.linalg.norm(p, axis=1)[:, None]
    v = gs.weigh("bent", p)
    r = dict(foam=f"{n} alike, closed", x=bd.bend_of(n), corners=v[0], walls=v[1], span2=v[3], springs=v[4], whole=v[5], finer=float("nan"), plain=v[7], rooms=v[9])
    rows.append(r)
    say("  %-24s %6.3f %8.3f %8.4f %10.4f %8.4f %8.4f %8s %8.4f   rooms differ by %.3f" % (r["foam"], r["x"], r["corners"], r["walls"], r["span2"], r["springs"], r["whole"], "", r["plain"], r["rooms"]))
by = {r["foam"]: r for r in rows}
end = by["120 alike, closed"]
g = (1 + 5 ** .5) / 2
# one twelve-sided voxel of the 120: angle of a five-sided wall between tangents at a corner is that of a tetrahedron's edges, so its area on the unit sphere follows
angle = np.arccos(-1 / 3)
wall = 5 * angle - 3 * np.pi
unit = bd.side_of(120)
say(f"  the 120 by formula: a wall's angle at each corner is arccos(-1/3), so it covers 5 x {angle:.6f} - 3 pi = {wall:.6f}; six walls a voxel in units of s^2: {6 * wall / unit ** 2:.6f}, by the net {end['walls']:.6f}")

say("PART 2. From a settled flat foam to the foam of 120, for each x = 1")
flat_ones = [(k, by[k]["walls"], by[k]["whole"], by[k]["springs"], by[k]["plain"]) for k in ("Kelvin", "A15", "C15", "twelve walls")] + [("no order, soap (published 5.330/2)", 2.665, None, None, None)]
for k, a, w, s, pl in flat_ones:
    t = f"  {k:36s} walls {100 * (a - end['walls']) / end['x'] / gs.A1:.3f} per cent of Kelvin's"
    if w and np.isnan(w):
        t += f"; light's noise about {(by[k]['finer'] + by['Kelvin']['whole'] - by['Kelvin']['finer'] - end['whole']) / end['x']:.1f} (from the finer sum); a plain wave {(pl - end['plain']) / end['x']:.4f}"
    elif w:
        t += f"; light's noise {(w - end['whole']) / end['x']:.3f} beats with whole lines, {(s - end['springs']) / end['x']:.3f} with springs; a plain wave {(pl - end['plain']) / end['x']:.4f}"
    say(t)
say("  (Only a guide: a foam in good order does not turn into the 120 when space bends a little. It would keep its neighbors or tear.)")

say("PART 3. Closed formulas")
r02 = (3 / (4 * np.pi)) ** (2 / 3)
say(f"  one ball of given room: its skin shrinks by r^2/30 = {100 * r02 / 30:.4f} per cent for each x = 1; as a share of Kelvin's walls {100 * r02 / 30 * 4 * np.pi * r02 / 2 / gs.A1:.3f}")
t, w = leggauss(400)


def chance(n):
    """walls a voxel, in s^2, for n corners thrown by pure chance on the closed space"""
    r = (t + 1) * np.pi / 2
    V = np.pi * (2 * r - np.sin(2 * r)) / (2 * np.pi ** 2)
    total = n * (n - 1) / 2 / (2 * np.pi ** 2) ** 2 * (4 * np.pi) ** 2 * (4 / 3) * (w * np.pi / 2 * np.sin(r) ** 4 * (1 - V) ** (n - 2)).sum() * 2 * np.pi ** 2
    return total / n / bd.side_of(n) ** 2


from math import gamma                                                        # noqa: E402
flat0 = 2 * (4 * np.pi / 3) ** (1 / 3) * gamma(5 / 3)
slope = flat0 / 5 * r02 / 6 * gamma(7 / 3) / gamma(5 / 3)
say(f"  pure chance: {flat0:.5f} walls a voxel in flat space, and {slope:.5f} less for each x = 1, {100 * slope / flat0:.3f} per cent of itself, {100 * slope / gs.A1:.3f} of Kelvin's")
for n in (70, 150, 400):
    m = {70: 1500, 150: 500, 400: 100}[n]
    got = np.array([(lambda f: f.area.sum() / n)(bd.Bent(bd.throw("bent", n, 50000 + i, 0.0))) for i in range(m)])
    say(f"  n = {n}, x = {bd.bend_of(n):.3f}: formula {chance(n):.4f}, {m} foams {got.mean():.4f}({got.std(ddof=1) / m ** .5:.4f}), flat less slope {flat0 - slope * bd.bend_of(n):.4f}")
json.dump(dict(rows=rows, ball=float(r02 / 30), ball_of_kelvin=float(r02 / 30 * 4 * np.pi * r02 / 2 / gs.A1), chance_flat=float(flat0), chance_slope=float(slope)), open(f"{gs.OUT}/exact.json", "w"), indent=1)
say.keep()
