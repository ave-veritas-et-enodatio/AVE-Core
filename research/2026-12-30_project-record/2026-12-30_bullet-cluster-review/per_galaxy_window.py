#!/usr/bin/env python3
"""
Is there ANY way to bunch the small cluster's galaxies so that "a halo for every galaxy, simply added"
puts the lens on the galaxies at the measured strength? Second step of per_galaxy.py, same reading.

Halos add, so the unseen part of the satellites only depends on how they are spread and on
A = sum over galaxies of sqrt(m). For each spread and each weight of the brightest galaxy the scan
finds the smallest A for which the small cluster's highest hump (60 kpc blur, as before) moves from
the gas to the galaxies, and asks: is the strength there still within 2 standard errors of
0.20 +- 0.05, that is at most 0.30? And how high does the hump on the gas still stand?
The stars have to fit Clowe's circles (0.58 +- 0.09 and 0.12 +- 0.01, 1e12 suns) within 2 errors.
"""
import json, sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import bullet_check as B
import per_galaxy as PG
from scipy.signal import fftconvolve
from scipy.ndimage import maximum_filter

G, A0, SC = B.G, B.A0, B.SIGMA_C
D = 10.0
gas, stars, _ = B.build()
vis, gh = PG.lens_of_gas(gas, stars)
XX, YY, xs, ys = PG.XX, PG.YY, PG.xs, PG.ys
base = vis + gh
gal, cloud = B.POS["sub_gal"], B.POS["sub_gas"]
win = (np.hypot(XX - 0.5 * (gal[0] + cloud[0]), YY - 0.5 * (gal[1] + cloud[1])) < 250)
K1, _ = PG.kernel(2e10)                      # shape hardly depends on the weight below 1e11
K1 = K1 / np.sqrt(2e10)

def bcg_map(m):
    K, _ = PG.kernel(m)
    n = K.shape[0] // 2
    i = int(round((gal[1] - ys[0]) / D)); j = int(round((gal[0] - xs[0]) / D))
    return K[n - i:n - i + len(ys), n - j:n - j + len(xs)] / SC

def big_cluster(A):
    """the big cluster's galaxies, spread 220 kpc, strength A"""
    s = PG.plummer2d(B.POS["main_gal"], A, 220.0) * D * D
    return fftconvolve(s, K1, mode="same") / SC

BIG = {A: big_cluster(A) for A in (0.0, 1.2e7)}      # none, and enough for the big one's 0.36
print("big cluster's strength with these:", [round(PG.circ(base + b, B.POS["main_gal"]), 3) for b in BIG.values()])
rows = []
for rc in (40., 70., 100., 140., 180., 250.):
    sat = fftconvolve(PG.plummer2d(gal, 1.0, rc) * D * D, K1, mode="same") / SC    # per unit A
    prof = PG.plummer2d(gal, 1.0, rc)
    f0, f1 = PG.circ(prof, gal) * np.pi * 1e4, PG.circ(prof, cloud) * np.pi * 1e4
    for mb in (0.0, 2e11, 4e11):
        M = max((0.12e12) / f1, 0.0)                    # star weight of the satellites from the circle on the gas
        at_gal = M * f0 + mb
        ok_stars = abs(at_gal - 0.58e12) <= 2 * 0.09e12
        bm = bcg_map(mb) if mb else 0.0
        for Ab, big in BIG.items():
            lo, hi = 0.0, 3e8
            def ratio(A):
                ks = B.smooth(base + big + bm + A * sat, D, 60.0)
                hump = np.where((ks >= maximum_filter(ks, size=5)) & win, ks, -9)
                dg = np.hypot(XX - gal[0], YY - gal[1]); dc = np.hypot(XX - cloud[0], YY - cloud[1])
                a = np.where(dg < dc, hump, -9).max(); b = np.where(dc <= dg, hump, -9).max()
                return a - b, a, b
            if ratio(hi)[0] <= 0:
                A = None
            else:
                for _ in range(16):
                    mid = 0.5 * (lo + hi)
                    if ratio(mid)[0] > 0: hi = mid
                    else: lo = mid
                A = hi
            rec = {"spread_kpc": rc, "brightest": mb, "big_cluster_A": Ab, "stars_fit": bool(ok_stars),
                   "stars_in_circle_1e12": round(at_gal / 1e12, 2), "satellites_total_1e12": round(M / 1e12, 2)}
            if A:
                k = base + big + bm + A * sat
                r, a, b = ratio(A * 1.02)
                rec.update(A_needed=A, strength_at_galaxies=round(PG.circ(k, gal), 3),
                           strength_at_gas=round(PG.circ(k, cloud), 3), hump_gas=round(float(b), 3),
                           weight_of_one_galaxy=(M / A) ** 2, number=round(A * A / M) if M else None,
                           S=bool(PG.circ(k, gal) <= 0.30))
            rows.append(rec)
json.dump(rows, open((sys.argv[1] if len(sys.argv) > 1 else ".") + "/per_galaxy_window.json", "w"), indent=1)
print("spread bright  bigA   stars(0.58)  sat.tot  | when the galaxies win: strength gal, gas | hump on gas | one galaxy, number | S ok, stars ok")
for r in rows:
    print(f'{r["spread_kpc"]:5.0f} {r["brightest"]:.0e} {r["big_cluster_A"]:.0e}  {r["stars_in_circle_1e12"]:5.2f}   {r["satellites_total_1e12"]:6.2f}   |', 
          (f'{r["strength_at_galaxies"]:.3f} {r["strength_at_gas"]:.3f} | {r["hump_gas"]:.3f} | {r["weight_of_one_galaxy"]:.1e} {r["number"]:6d} | {r["S"]} {r["stars_fit"]}' if "S" in r else "never"))
