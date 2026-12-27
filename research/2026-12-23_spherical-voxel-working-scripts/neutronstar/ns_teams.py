"""The magnetar on which two teams disagree, 1E 1547.0-5408 (Q2582). Published over seven parts of its turn (arXiv 2601.15452, table 4 and 2): degree and angle of the
x-rays' polarization in two bands, and the flux. Asked here:
  1. Does the angle alone tell from where we look? The turning dipole (rotating vector model) is fitted at every line of sight.
  2. What do both teams' own geometries keep of the polarization over the turn, with and without the slowing?
  3. Is there any plain round patch that fits degree AND angle without the slowing, from the place where the radio pulses put us, and from anywhere?
  4. Does a plain patch on the magnet's pole give the pulse too?

ns_teams.py     writes out/teams.json"""
import json
import math
import os
from multiprocessing import Pool

import numpy as np
from scipy.optimize import least_squares

import ns_polar as nl

PHASE = (np.arange(7) + 0.5) / 7
BANDS = {"2-3 keV": dict(degree=[65.5, 73.1, 61.0, 42.4, 61.2, 67.5, 93.9], error=[17.6, 16.7, 14.6, 12.6, 11.6, 12.9, 11.0],
                         angle=[-66.0, -82.4, -80.2, 89.7, -78.5, -67.7, -51.1], angle_error=[7.8, 6.4, 6.9, 8.6, 5.5, 5.5, 4.7]),
         "3-6 keV": dict(degree=[59.5, 78.1, 37.7, 44.9, 53.4, 47.3, 59.6], error=[14.5, 13.1, 10.8, 9.3, 8.4, 9.6, 12.1],
                         angle=[-54.7, -77.2, 89.3, 85.4, -85.7, -63.6, -47.5], angle_error=[7.0, 4.8, 8.5, 6.0, 4.5, 5.9, 5.9])}
FLUX = np.array([3.63, 3.84, 5.26, 7.25, 8.57, 6.71, 4.65])
RADIO = dict(magnet=3.4, magnet_up=1.3, magnet_down=1.2, view=7.5, view_up=3.0, view_down=2.6)     # arXiv 2509.19446


def swing(view, magnet, p0, base, sense, p=PHASE):
    g = 2 * np.pi * (p - p0)
    return base + sense * np.degrees(np.arctan2(np.sin(magnet) * np.sin(g), np.sin(view) * np.cos(magnet) - np.cos(view) * np.sin(magnet) * np.cos(g)))


def fold(d):
    return (d + 90) % 180 - 90


def misfit(q, view, sense, magnet=None):
    if magnet is None:
        magnet, p0, base = q
    else:
        p0, base = q
    m = swing(view, magnet, p0, base, sense)
    return np.concatenate([fold(np.array(b["angle"]) - m) / np.array(b["angle_error"]) for b in BANDS.values()])


def best_swing(view, magnet=None):
    """least misfit of the angles at one line of sight (radians); magnet free unless given"""
    top = (1e9, None, None)
    for sense in (1, -1):
        for p0 in (0.05, 0.2, 0.45, 0.7):
            for base in (-74.0, 16.0):
                if magnet is None:
                    for m in (0.35 * view, 0.7 * view):
                        r = least_squares(misfit, [m, p0, base], args=(view, sense), bounds=([1e-5, -1, -300], [math.pi / 2, 2, 300]))
                        if 2 * r.cost < top[0]:
                            top = (2 * r.cost, r.x, sense)
                else:
                    r = least_squares(misfit, [p0, base], args=(view, sense, magnet))
                    if 2 * r.cost < top[0]:
                        top = (2 * r.cost, [magnet, *r.x], sense)
    return top


def stokes():
    q, e = [], []
    for b in BANDS.values():
        d, a = np.array(b["degree"]) / 100, np.radians(b["angle"])
        q.append(d * np.exp(2j * a))
        e.append((np.array(b["error"]) / 100))
    return q, e


def fit_patch(n, magnet, view, far=None, fine=84):
    """best misfit of degree and angle (28 numbers) over start of the turn, tilt on the sky, sense, and one own degree (at most 1) for each band"""
    p = (np.arange(fine) + 0.5) / fine
    F, P = nl.turn(n, magnet, view, p, far)
    q, e = stokes()
    step = fine // 7
    top = (1e9,)
    for sense in (1, -1):
        for shift in range(0, fine, 2):
            idx = (np.arange(fine) - shift) % fine
            f, s = F[idx], P[idx] if sense == 1 else np.conj(P[idx])
            fb = f.reshape(7, step).sum(1)
            m = s.reshape(7, step).sum(1) / np.maximum(fb, 1e-12)
            # common tilt: weigh the two bands; then a degree for each
            z = sum(np.sum(np.conj(m) * qq / ee**2) for qq, ee in zip(q, e))
            t = np.exp(1j * np.angle(z))
            chi, own = 0.0, []
            for qq, ee in zip(q, e):
                a = np.sum((np.conj(m * t) * qq).real / ee**2) / np.sum(np.abs(m) ** 2 / ee**2)
                a = min(max(a, 0.0), 1.0)
                own.append(a)
                chi += np.sum(np.abs(qq - a * m * t) ** 2 / ee**2)
            if chi < top[0]:
                top = (chi, shift / fine, sense, own, fb / fb.mean())
    return top


def pulse(f):
    return (max(f) - min(f)) / (max(f) + min(f))


WIDTHS = (1.5, 3, 4.5, 6, 10, 17)


def try_pair(pair):
    m, v = pair
    w = fit_patch(nl.patch(0, 0, 3, 60), m, v, 100 if v > 14 else 50)
    got = []
    for half in WIDTHS:
        for colat in (0, 1.5, 3, 6, 10, 17, 40):
            for long in (0,) if colat == 0 else range(0, 360, 60):
                r = fit_patch(nl.patch(colat, long, half, 120), m, v, None, 42)
                got.append((r[0], m, v, half, colat, long, r[3], pulse(r[4])))
    return (w[0], m, v, w[3]), got


def main():
    out = {}
    print("1. the angle alone (14 numbers). Best misfit at each line of sight, magnet's tilt, start and sense free:")
    out["sight"] = {}
    for v in (1.5, 3, 5, 7.5, 10, 15, 20, 30, 45, 60, 72, 75, 80, 90):
        c, x, s = best_swing(math.radians(v))
        out["sight"][v] = (c, math.degrees(x[0]))
        print("   looking %4.1f degrees from the spin: misfit %.2f, magnet %.1f degrees from the spin, so we look %.0f to %.0f degrees off its axis" % (v, c, math.degrees(x[0]), abs(v - math.degrees(x[0])), v + math.degrees(x[0])))
    print("   published pairs held fixed (view, magnet): ")
    out["fixed"] = {}
    for name, v, m in (("radio, Nature", 7.5, 3.4), ("radio, within its errors", 7.5, 2.5), ("radio, first version", 5.2, 2.4), ("radio of 2007, refitted", 8.4, 4.9), ("second team", 180 - 106.6, 180 - 157.7)):
        c, x, s = best_swing(math.radians(v), math.radians(m))
        out["fixed"][name] = c
        print("     %-26s (%5.1f, %4.1f): %.1f" % (name, v, m, c))
    print("\n2. what is kept over the turn, without | with the slowing (to 30 star radii near the axis, 100 from the side)")
    p = np.arange(28) / 28
    shapes = {"first team, wedge": (nl.patch(0, 0, 0, 3000, (0, 17, 0, 120)), 3.4, 7.5, 50), "first team, wedge at its best angles": (nl.patch(0, 0, 0, 3000, (0, 17, 0, 120)), 0.0, 1.5, 30),
              "first team, round patch beside the pole": (nl.patch(17.5, 180, 10, 3000), 2.0, 5.5, 50), "round patch of 6 degrees on the pole, seen from the radio's place": (nl.patch(0, 0, 6, 3000), 3.4, 7.5, 50),
              "round patch of 17 degrees on the pole, the same": (nl.patch(0, 0, 17, 3000), 3.4, 7.5, 50), "second team, patch of 6 degrees on the pole": (nl.patch(0, 0, 6, 3000), 22.3, 73.4, 100)}
    out["kept"] = {}
    for name, (n, m, v, far) in shapes.items():
        F, P = nl.turn(n, m, v, p)
        G, Q = nl.turn(n, m, v, p, far)
        way = np.unwrap(np.angle(P)) / 2
        turned = math.degrees(way[-1] - way[0] + np.angle(P[0] / P[-1]) / 2)
        way2 = np.unwrap(np.angle(Q)) / 2
        k, kk = np.abs(P) / F, np.abs(Q) / G
        rec = dict(kept=[float(k.min()), float(k.max())], mean=float(abs(P.sum()) / F.sum()), slowed=[float(kk.min()), float(kk.max())], slowed_mean=float(abs(Q.sum()) / G.sum()), turned=turned,
                   swing=float(np.degrees(way.max() - way.min())), slowed_swing=float(np.degrees(way2.max() - way2.min())), pulse=float(pulse(F)))
        out["kept"][name] = rec
        print("   %-66s at a moment %.2f to %.2f | %.2f to %.2f; over the turn %.2f | %.2f; the plane swings by %.0f | %.0f degrees; plain pulse %.2f" % (
            name, *rec["kept"], *rec["slowed"], rec["mean"], rec["slowed_mean"], rec["swing"], rec["slowed_swing"], rec["pulse"]))
    print("\n3. best plain round patch, degree and angle together (28 numbers), without the slowing")
    print("   (an even degree with the plane following the magnet, that is with the slowing, for comparison)")
    out["fits"] = {}
    places = {"radio's place": [(3.4, 7.5)], "within the radio's errors": [(m, v) for m in (2.2, 2.8, 3.4, 4.0, 4.7) for v in (4.9, 6.2, 7.5, 9.0, 10.5)],
              "from the side": [(m, v) for v in (45, 60, 73, 90) for m in (0.27 * v, 22.3 * v / 73.4)]}
    with Pool(4) as pool:
        for place, pairs in places.items():
            got = pool.map(try_pair, pairs)
            w = min(g[0] for g in got)
            out["fits"][place] = dict(with_=dict(misfit=w[0], magnet=w[1], view=w[2], own=w[3]), without={})
            print("   %-26s with %.1f" % (place, w[0]))
            for half in WIDTHS:
                t = min((x for g in got for x in g[1] if x[3] == half), key=lambda x: x[0])
                out["fits"][place]["without"][half] = dict(misfit=t[0], magnet=t[1], view=t[2], colat=t[4], long=t[5], own=t[6], pulse=t[7])
                print("      without, patch of %4.1f degrees: %.1f (magnet %.1f, view %.1f, patch %g degrees from the pole, own degree %s, plain pulse %.2f)" % (
                    half, t[0], t[1], t[2], t[4], "/".join("%.2f" % a for a in t[6]), t[7]))
    print("\n4. the pulse: seen %.2f (2 to 6 keV), brightest at %.2f of the turn" % (pulse(FLUX), PHASE[np.argmax(FLUX)]))
    c, x, s = best_swing(math.radians(72.3))
    F, _ = nl.turn(nl.patch(0, 0, 6, 1500), math.degrees(x[0]), 72.3, (np.arange(7) + 0.5) / 7 - x[1])
    grid = np.arange(200) / 200
    G, _ = nl.turn(nl.patch(0, 0, 6, 1500), math.degrees(x[0]), 72.3, grid - x[1])
    out["pulse"] = dict(seen=pulse(FLUX), plain=pulse(F), when=float(grid[np.argmax(G)]), angle_says=float(x[1] % 1))
    print("   a plain patch on the pole, seen as the angle asks from the side: %.2f, brightest at %.2f" % (pulse(F), grid[np.argmax(G)]))
    json.dump(out, open("out/teams.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    main()
