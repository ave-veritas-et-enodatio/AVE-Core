"""Second ways for the numbers of test 12.
  1. The slowing by a magnet against the published fit of Potekhin and others (2004), and by another way of doing the sums: levels of charges in the magnet, added up.
  2. The kept polarization from the picture on the sky: light of even brightness fills a disk evenly, each ray is traced back to the ground along its exact path.
  3. The slopes from falling things by plain ratios.
  4. The shift of the fire's depth by hand, from how fast heat outruns cooling with depth.
  5. A star's outside in the usual map: light sideways and along the radius, against the even map.
  6. The turning dipole's angle from vectors, not from the formula.

ns_check.py     writes out/check.json"""
import json
import math
import os

import numpy as np
from scipy.integrate import quad, solve_ivp

import ns_index as ni
import ns_polar as nl
import ns_teams as nt

ALPHA = ni.ALPHA


def published(b):
    q = 7 * ALPHA / (45 * math.pi) * b * b * (1 + 1.2 * b) / (1 + 1.33 * b + 0.56 * b * b)
    m = -ALPHA / (3 * math.pi) * b * b / (3.75 + 2.7 * b**1.25 + b * b)
    return q / 2, -m / 2


def levels(b):
    """a push along the magnet meets charges that only run along it. Each rung (energy^2 = m^2 (1 + 2nb), one state at n = 0, two above) is a thin line of its own and
    loads light's capacitor by (a b / 3 pi) / (1 + 2nb). Summed over the rungs, less the same without a magnet (an integral over n). This is c + e - 1"""
    N = 200000
    n = np.arange(0, N)
    g = np.where(n == 0, 1.0, 2.0)
    s = np.sum(g / (1 + 2 * n * b))
    top = N - 0.5                                                                     # rungs up to the middle between two
    smooth = np.log(1 + 2 * top * b) / b
    return ALPHA * b / (3 * math.pi) * (s - smooth)


def sky(tilt, half, far=None, many=9000):
    """even brightness on the star's round picture; ray by ray back to the ground along the exact path; patch of `half` degrees on the pole"""
    X = nl.X
    edge = 1 / math.sqrt(1 - X)
    i = np.arange(many) + 0.5
    b = edge * np.sqrt(i / many)
    phi = math.pi * (1 + 5**0.5) * i
    grid = np.linspace(0, edge * (1 - 1e-9), 400)

    def psi(bb):                                                                       # angle on the star between the spot and the line of sight
        f = lambda y: 2 * y * bb / math.sqrt(max(1 - bb * bb * (1 - y * y) ** 2 * (1 - X * (1 - y * y)), 1e-300))
        return quad(f, 0, 1, limit=400)[0]

    table = np.array([psi(g) for g in grid])
    ps = np.interp(b, grid, table)
    t = math.radians(tilt)
    s = np.array([math.sin(t), 0, math.cos(t)])
    e1, e2 = np.array([math.cos(t), 0, -math.sin(t)]), np.array([0, 1.0, 0])
    out = np.cos(phi)[:, None] * e1 + np.sin(phi)[:, None] * e2                        # where on the picture
    n = np.cos(ps)[:, None] * s + np.sin(ps)[:, None] * out
    on = n[:, 2] >= math.cos(math.radians(half))
    n, out, b, ps = n[on], out[on], b[on], ps[on]
    sa = np.minimum(b / edge, 1)
    ca = np.sqrt(1 - sa * sa)
    tang = np.cos(ps)[:, None] * out - np.sin(ps)[:, None] * s                         # along the ground, away from the middle of the picture
    k = ca[:, None] * n - sa[:, None] * tang
    f, g = nl.dipole_factors(X)
    mu = np.array([0, 0, 1.0])
    B = 2 * f * n[:, 2:3] * n + g * (n[:, 2:3] * n - mu)
    e = np.cross(k, B)
    e /= np.linalg.norm(e, axis=1, keepdims=True)
    square = np.cross(s, out)                                                          # square to the ray's own plane, the same all the way
    along0 = np.cross(square, k)
    a1, a2 = np.sum(e * square, 1), np.sum(e * along0, 1)
    E = a1[:, None] * square + a2[:, None] * np.cross(square, s)
    ang = np.arctan2(E @ e2, E @ e1)
    return abs(np.mean(np.exp(2j * ang)))


def main():
    out = {}
    print("1. slowing, along and across, in parts in 10,000: here | published fit;   load on light's capacitor along the magnet: here | rung by rung")
    out["index"] = {}
    for b in (0.5, 1, 4.5, 5, 7, 10, 50):
        a, x, _ = ni.slowing(b)
        e, m, c = ni.stiffness(b)
        p, q = published(b)
        L = levels(b)
        out["index"][b] = (a, p, x, q, c + e - 1, L)
        print("   b = %4g: along %.3f | %.3f    across %.3f | %.3f    load %.4f | %.4f" % (b, a * 1e4, p * 1e4, x * 1e4, q * 1e4, (c + e - 1) * 1e4, L * 1e4))
    print("2. share kept without slowing, by points on the ground | by rays on the sky")
    out["kept"] = {}
    for t, h in ((60, 20), (90, 20), (30, 20), (90, 180), (30, 180), (7.5, 6), (10, 17)):
        a, s = nl.kept(nl.patch(0, 0, h, 8000), t), sky(t, h, many=400000 if h < 10 else 60000)
        out["kept"]["%g_%g" % (t, h)] = (a, s)
        print("   seen from %4.1f degrees, patch %3d: %.3f | %.3f" % (t, h, a, s))
    print("3. falling things, by hand")
    print("   metals 7.0e-15 / 2.0e-3 = %.1e; star 2.3e-6 / 1.0e-4 = %.3f; gravity 2.3e-6 / 0.16 = %.1e; electron's weight 7.0e-15 / 3.1e-5 = %.1e" % (7.0e-15 / 2.0e-3, 2.3e-6 / 1.0e-4, 2.3e-6 / 0.16, 7e-15 / 3.1e-5))
    print("4. depth of the fire, by hand: burning falls by exp(-39.9 keV/kT) for one per cent, and heat gains on cooling with depth as the power w")
    import ns_flash as nf
    flash = json.load(open("out/flash.json"))
    out["fire"] = {}
    for name, (X, Z, mdot, q) in {"helium": (0.0, 0.01, 1.2e4, 0.1), "hydrogen 0.7 (GS 1826-24)": (0.7, 0.02, 8.0e3, 0.1)}.items():
        L = nf.Layer(X, Z, 0.0)
        L.mdot = mdot
        crust = q * nf.MEV / nf.MU * mdot * 2
        y = flash[name]["base"]["depth"]
        w = (L.base(1.05 * y, crust)["over"] - L.base(0.95 * y, crust)["over"]) / math.log(1.05 / 0.95)
        kt = nf.KB * flash[name]["base"]["T"] / nf.MEV * 1000
        hand = 39.9 / kt / w * 100
        out["fire"][name] = dict(by_hand=hand, full=flash[name]["power"])
        print("   %-26s w = %.1f, so the wait goes as the power %.0f by the burning alone; full sum %.0f" % (name, w, hand, flash[name]["power"]))
    print("5. at an offset of 0.17: usual map, light sideways %.4f and along the radius %.4f of its pace; ground's radius over the even map's %.4f" % (math.sqrt(0.66), 0.66, 1.2177))
    print("6. the plane's swing over the turn, vectors against the formula")
    p = np.arange(40) / 40
    worst = 0
    for m, v in ((3.4, 7.5), (22.3, 73.4)):
        F, P = nl.turn(nl.patch(0, 0, 0.05, 40), m, v, p, 1e6)
        a = np.degrees(np.angle(P)) / 2
        f = nt.swing(math.radians(v), math.radians(m), 0.0, 0.0, 1, p)
        d = min(np.max(np.abs(nt.fold(a - s * f - c - nt.fold(a[0] - s * f[0] - c)))) for s in (1, -1) for c in (0, 90))
        worst = max(worst, d)
        print("   magnet %.1f, view %.1f: apart by at most %.3f degrees" % (m, v, d))
    out["swing_apart"] = worst
    json.dump(out, open("out/check.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()
