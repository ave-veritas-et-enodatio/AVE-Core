#!/usr/bin/env python3
"""
Last step of the "halo for every galaxy, simply added" reading: the small cluster's galaxies in two
parts, a tight knot round the brightest one and a wide spread. Their star weights are solved from
Clowe's two circles (0.58 and 0.12, 1e12 suns), so the only free number is the weight of one galaxy.
For each it asks: does the highest hump sit on the galaxies (P), and is the strength there within
2 standard errors of 0.20 +- 0.05 (S)? Prints the best compromise for every shape.
"""
import json, sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import bullet_check as B
import per_galaxy as PG
from scipy.signal import fftconvolve
from scipy.ndimage import maximum_filter, gaussian_filter

D, SC = 10.0, B.SIGMA_C
gas, stars, _ = B.build()
vis, gh = PG.lens_of_gas(gas, stars)
XX, YY, xs, ys = PG.XX, PG.YY, PG.xs, PG.ys
gal, cloud = B.POS["sub_gal"], B.POS["sub_gas"]
K1, _ = PG.kernel(2e10); K1 = K1 / np.sqrt(2e10)
area = np.pi * 1e4
cut = (slice(np.searchsorted(ys, -460), np.searchsorted(ys, 460)), slice(np.searchsorted(xs, -360), np.searchsorted(xs, 560)))
X, Y = XX[cut], YY[cut]
dg, dc = np.hypot(X - gal[0], Y - gal[1]), np.hypot(X - cloud[0], Y - cloud[1])
win = np.hypot(X - 0.5 * (gal[0] + cloud[0]), Y - 0.5 * (gal[1] + cloud[1])) < 250
blur = lambda k: gaussian_filter(k, 60 / 2.355 / D)[cut]
big = fftconvolve(PG.plummer2d(B.POS["main_gal"], 1.2e7, 220.0) * D * D, K1, mode="same") / SC
def unit(rc):
    p = PG.plummer2d(gal, 1.0, rc)
    h = fftconvolve(p * D * D, K1, mode="same") / SC
    return dict(blur=blur(h), gal=PG.circ(h, gal), cloud=PG.circ(h, cloud), sg=PG.circ(p, gal) * area, sc=PG.circ(p, cloud) * area)
def one(m):
    K, _ = PG.kernel(m); n = K.shape[0] // 2
    i = int(round((gal[1] - ys[0]) / D)); j = int(round((gal[0] - xs[0]) / D))
    k = K[n - i:n - i + len(ys), n - j:n - j + len(xs)] / SC
    return dict(blur=blur(k), gal=PG.circ(k, gal), cloud=PG.circ(k, cloud))
U = {rc: unit(rc) for rc in (30., 50., 80., 180., 250., 400.)}
base = [dict(blur=blur(b), gal=PG.circ(b, gal), cloud=PG.circ(b, cloud)) for b in (vis + gh, vis + gh + big)]
rows = []
for mb in (1e11, 2e11, 3e11, 4e11):
    O = one(mb)
    for rk in (30., 50., 80.):
        for rw in (180., 250., 400.):
            a, w = U[rk], U[rw]
            for sg, sc in ((0.58e12, 0.12e12), (0.76e12, 0.10e12)):       # measured, and pushed 2 errors in favour
                mk, mw = np.linalg.solve([[a["sg"], w["sg"]], [a["sc"], w["sc"]]], [sg - mb, sc])
                if mk < 0 or mw < 0: continue
                for ib, b0 in enumerate(base):
                    for m in np.logspace(8.5, 11.7, 65):
                        f = 1 / np.sqrt(m)
                        kb = b0["blur"] + O["blur"] + f * (mk * a["blur"] + mw * w["blur"])
                        hump = np.where((kb >= maximum_filter(kb, size=5)) & win, kb, -9)
                        hg, hc = np.where(dg < dc, hump, -9).max(), np.where(dc <= dg, hump, -9).max()
                        s = b0["gal"] + O["gal"] + f * (mk * a["gal"] + mw * w["gal"])
                        c = b0["cloud"] + O["cloud"] + f * (mk * a["cloud"] + mw * w["cloud"])
                        rows.append(dict(brightest=mb, knot=rk, wide=rw, stars_at_galaxies=sg, with_big=ib, one=m,
                                         n_knot=mk / m, n_wide=mw / m, strength=float(s), at_gas=float(c), hump_gal=float(hg), hump_gas=float(hc),
                                         P=bool(hg > hc), S=bool(abs(s - 0.20) <= 0.10)))
ok = [r for r in rows if r["P"] and r["S"]]
print(len(rows), "cases,", len(ok), "with place and strength both right")
for sg in (0.58e12, 0.76e12):
    q = [r for r in rows if r["stars_at_galaxies"] == sg]
    p = [r for r in q if r["P"]]
    print(f"stars in the circle {sg:.2e}:", len(q), "cases,", sum(r["P"] and r["S"] for r in q), "pass both; weakest lens with the right place:",
          {k: (round(v, 3) if isinstance(v, float) and v < 1e4 else v) for k, v in min(p, key=lambda r: r["strength"]).items()} if p else None)
json.dump({"cases": len(rows), "pass_both": ok, "weakest_right_place": min((r for r in rows if r["P"]), key=lambda r: r["strength"])},
          open((sys.argv[1] if len(sys.argv) > 1 else ".") + "/per_galaxy_two_part.json", "w"), indent=1)
for r in sorted(ok, key=lambda r: r["strength"])[:25]:
    print({k: (round(v, 3) if isinstance(v, float) and v < 1e4 else (f"{v:.1e}" if isinstance(v, float) else v)) for k, v in r.items()})
