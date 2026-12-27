"""How much of its polarization the light of a hot patch of a neutron star keeps on the way out, with and without the magnet slowing it (Q2581, Q2582).
WITHOUT slowing every patch keeps its own plane of swing, square to ray and magnet where it starts, carried along the bent ray. WITH it the plane follows the magnet
out to `far` star radii, where all rays see one direction. Dipole magnet with gravity's own correction, light bent as round any star (Beloborodov's rule, checked).

ns_polar.py     writes out/polar.json and out/map.npz"""
import json
import math
import os

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

U = 0.17                                                                                # offset at the ground
X = 2 * U


def dipole_factors(x):
    """radial and sideways strength of a dipole near a mass, over its flat values (Ginzburg and Ozernoi)"""
    f = -3 / x**3 * (math.log(1 - x) + x + x * x / 2)
    g = math.sqrt(1 - x) * (-2 * f + 3 / (1 - x))
    return f, g


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def patch(center_colat, center_long, half, many=1200, wedge=None):
    """points on the star in the magnet's frame, even in area: a round patch, or a wedge (colat lo, hi, long lo, hi), in degrees"""
    i = np.arange(many) + 0.5
    if wedge is None:
        c = 1 - i / many * (1 - math.cos(math.radians(half)))
        phi = math.pi * (1 + 5**0.5) * i
        s = np.sqrt(1 - c * c)
        p = np.stack([s * np.cos(phi), s * np.sin(phi), c], -1)
        a, b = math.radians(center_colat), math.radians(center_long)
        tilt = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
        turn = np.array([[math.cos(b), -math.sin(b), 0], [math.sin(b), math.cos(b), 0], [0, 0, 1]])
        return p @ (turn @ tilt).T
    lo, hi, l0, l1 = np.radians(wedge)
    c = math.cos(lo) - (math.cos(lo) - math.cos(hi)) * i / many
    phi = l0 + (l1 - l0) * ((i * (5**0.5 - 1) / 2) % 1)
    s = np.sqrt(1 - c * c)
    return np.stack([s * np.cos(phi), s * np.sin(phi), c], -1)


def seen(n, sight, sky, far=None, x=X):
    """light of the points n (magnet along z) for the line of sight `sight`; sky: two directions square to it. Returns flux and the complex polarization sum"""
    cpsi = n @ sight
    calpha = 1 - (1 - cpsi) * (1 - x)
    on = calpha > 0
    n, cpsi, calpha = n[on], cpsi[on], calpha[on]
    if len(n) == 0:
        return 0.0, 0j
    normal = np.cross(n, sight)
    size = np.linalg.norm(normal, axis=-1)
    normal = normal / np.maximum(size, 1e-12)[:, None]
    if far is None:
        spsi = np.maximum(size, 1e-12)
        alpha, psi = np.arccos(np.clip(calpha, -1, 1)), np.arccos(np.clip(cpsi, -1, 1))
        k = (np.sin(alpha)[:, None] * sight + np.sin(psi - alpha)[:, None] * n) / spsi[:, None]
        f, g = dipole_factors(x)
        mu = np.array([0.0, 0.0, 1.0])
        radial = n[:, 2:3] * n
        B = 2 * f * radial + g * (radial - mu)                                          # 2 cos t along the radius, sin t sideways
        e = unit(np.cross(k, B))
        a, b = np.sum(e * normal, -1), np.sum(e * np.cross(normal, k), -1)
        out = a[:, None] * normal + b[:, None] * np.cross(normal, sight)
    else:
        impact = np.sqrt(np.maximum(1 - calpha**2, 0)) / math.sqrt(1 - x)
        side = unit(np.cross(sight, normal))
        P = unit(far * sight + impact[:, None] * side)
        mu = np.array([0.0, 0.0, 1.0])
        B = 3 * P[:, 2:3] * P - mu
        out = unit(np.cross(sight, B))
    angle = np.arctan2(out @ sky[1], out @ sky[0])
    return float(calpha.sum()), complex(np.sum(calpha * np.exp(2j * angle)))


def kept(n, tilt, far=None, x=X):
    """share of the polarization that is left, looking `tilt` degrees off the magnet's axis"""
    t = math.radians(tilt)
    sight = np.array([math.sin(t), 0, math.cos(t)])
    F, P = seen(n, sight, (np.array([math.cos(t), 0, -math.sin(t)]), np.array([0, 1.0, 0])), far, x)
    return abs(P) / F if F else float("nan")


def turn(n, magnet_tilt, view, phases, far=None):
    """the same over a turn: magnet's axis `magnet_tilt` from the spin, line of sight `view` from the spin; flux and polarization, angles from the spin's direction on the sky.
    The magnet comes closest at phase 0; longitude 0 on the star points away from the spin axis"""
    F, P = [], []
    a, z = math.radians(magnet_tilt), math.radians(view)
    for p in phases:
        w = 2 * math.pi * p
        mu = np.array([math.sin(a) * math.cos(w), math.sin(a) * math.sin(w), math.cos(a)])
        ex = np.array([math.cos(a) * math.cos(w), math.cos(a) * math.sin(w), -math.sin(a)])
        ey = np.cross(mu, ex)
        s = np.array([math.sin(z), 0, math.cos(z)])
        up = np.array([-math.cos(z), 0, math.sin(z)])                                   # spin's direction on the sky
        left = np.cross(s, up)
        into = lambda v: np.array([v @ ex, v @ ey, v @ mu])
        f, q = seen(n, into(s), (into(up), into(left)), far)
        F.append(f)
        P.append(q)
    return np.array(F), np.array(P)


def bend_check():
    """Beloborodov's rule against the exact path"""
    worst = 0.0
    for alpha in (0.3, 0.7, 1.0, 1.3, 1.5):
        b = math.sin(alpha) / math.sqrt(1 - X)
        g = lambda y: 2 * y / math.sqrt(max((1 - b * b * (1 - y * y) ** 2 * (1 - X * (1 - y * y))) * 1.0, 1e-300)) * b
        psi = quad(g, 0, 1, limit=400)[0]
        rule = math.acos(1 - (1 - math.cos(alpha)) / (1 - X))
        worst = max(worst, abs(rule - psi))
        print("   leaves at %5.1f degrees: turned to %.2f, by the rule %.2f" % (math.degrees(alpha), math.degrees(psi), math.degrees(rule)))
    return math.degrees(worst)


def main():
    out = {}
    print("light's bending at an offset of %.2f:" % U)
    out["bend_error_deg"] = bend_check()
    f, g = dipole_factors(X)
    print("dipole near the mass: along the radius %.3f, sideways %.3f of the flat values" % (f, g))
    whole = patch(0, 0, 180, 20000)
    cap = patch(0, 0, 20, 4000)
    print("\nshare kept, a round patch of 20 degrees on the pole | the whole star, evenly bright")
    out["cap20"], out["whole"] = {}, {}
    for t in (0, 10, 20, 30, 45, 60, 75, 90):
        a = [kept(cap, t), kept(cap, t, 100), kept(whole, t), kept(whole, t, 100)]
        out["cap20"][t], out["whole"][t] = a[:2], a[2:]
        print("  seen %2d degrees off the axis: patch %.2f, slowed %.2f | star %.2f, slowed %.2f" % (t, *a))
    flat = [kept(whole, 90, None, 1e-4), kept(cap, 60, None, 1e-4)]
    print("  without bending: star from the side %.2f, patch from 60 degrees %.2f" % tuple(flat))
    # what would the measured share need
    widths, tilts = np.arange(2, 91, 4.0), np.arange(0, 91, 3.0)
    M = np.array([[kept(patch(0, 0, w, 1500), t) for t in tilts] for w in widths])
    np.savez("out/map.npz", widths=widths, tilts=tilts, kept=M)
    print("\nwidest patch on the pole that keeps 0.65 without slowing, by the angle of view:")
    out["widest"] = {}
    for t in (5, 10, 15, 20, 30, 45, 60, 75, 90):
        g2 = lambda w: kept(patch(0, 0, w, 3000), t) - 0.65
        w = 90.0 if g2(90) > 0 else brentq(g2, 0.5, 90, xtol=0.05) if g2(0.5) > 0 else 0.0
        out["widest"][t] = w
        print("  %2d degrees off: %.0f degrees" % (t, w))
    json.dump(out, open("out/polar.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()
