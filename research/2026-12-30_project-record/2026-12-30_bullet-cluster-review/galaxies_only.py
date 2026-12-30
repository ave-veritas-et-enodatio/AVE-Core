#!/usr/bin/env python3
"""
The reading that could pass: every galaxy is one body with its own halo, the halos simply add, and
the hot gas between the galaxies gets NO halo (it only weighs). ADDED LAST, after the others failed,
so a pass here is a lead and not a prediction. Same pass lines P and S as bullet_check.py.
Free number: the weight of one galaxy. Star weights solved from Clowe's circles, as before.
Beside it: weight within 250 kpc against the James Webb lens (1.6e14 and 0.87e14 suns), and the
weight in a ball of 2.1 Mpc round the big cluster against its weak lensing (1.5e15 suns).
"""
import json, sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import bullet_check as B
import per_galaxy as PG
from scipy.signal import fftconvolve
from scipy.ndimage import maximum_filter, gaussian_filter

D, SC, G, A0 = 10.0, B.SIGMA_C, B.G, B.A0
XX, YY, xs, ys = PG.XX, PG.YY, PG.xs, PG.ys
gas, stars, _ = B.build()
vis, gh = PG.lens_of_gas(gas, stars)
K1, _ = PG.kernel(2e10); K1 = K1 / np.sqrt(2e10)
area = np.pi * 1e4
P0 = B.POS
def halo_of_one(m, c):
    K, _ = PG.kernel(m); n = K.shape[0] // 2
    i = int(round((c[1] - ys[0]) / D)); j = int(round((c[0] - xs[0]) / D))
    return K[n - i:n - i + len(ys), n - j:n - j + len(xs)] / SC
def pair(rc, c, own, other):
    p = PG.plummer2d(c, 1.0, rc)
    return p, PG.circ(p, P0[own]) * area, PG.circ(p, P0[other]) * area, fftconvolve(p * D * D, K1, mode="same") / SC
blur = lambda k: gaussian_filter(k, 60 / 2.355 / D)
def hump(kb, a, b):
    da, db = np.hypot(XX - a[0], YY - a[1]), np.hypot(XX - b[0], YY - b[1])
    w = np.hypot(XX - 0.5 * (a[0] + b[0]), YY - 0.5 * (a[1] + b[1])) < 250
    h = np.where((kb >= maximum_filter(kb, size=5)) & w, kb, -9)
    j = np.argmax(h)
    return float(da.ravel()[j]), float(db.ravel()[j]), float(np.where(db < da, h, -9).max()), float(h.max())
rows = []
SH = {}
for rk in (40., 80.):
    for rw in (220., 400.):
        SH[(rk, rw)] = {k: (pair(rk, P0[k + "_gal"], k + "_gal", k + "_gas"), pair(rw, P0[k + "_gal"], k + "_gal", k + "_gas")) for k in ("main", "sub")}
for mb in (1e11, 3e11):
    OB = {k: halo_of_one(mb, P0[k + "_gal"]) for k in ("main", "sub")}
    for (rk, rw), sh in SH.items():
        w = {}
        for k, (sg, sc) in {"main": (0.54e12, 0.23e12), "sub": (0.58e12, 0.12e12)}.items():
            a, b = sh[k]
            mk, mw = np.linalg.solve([[a[1], b[1]], [a[2], b[2]]], [sg - mb, sc])
            if mk < 0:                       # no knot needed: one spread through both circles, least squares
                mk, mw = 0.0, (b[1] * (sg - mb) / 0.08e12 ** 2 + b[2] * sc / 0.02e12 ** 2) / (b[1] ** 2 / 0.08e12 ** 2 + b[2] ** 2 / 0.02e12 ** 2)
            w[k] = (mk, mw)
        unit = sum(w[k][0] * sh[k][0][3] + w[k][1] * sh[k][1][3] for k in w)
        for m in (3e9, 6e9, 1e10, 1.5e10, 2e10, 3e10, 5e10, 7e10, 1e11, 2e11, 4e11):
            k = vis + OB["main"] + OB["sub"] + unit / np.sqrt(m)
            kg, ks = PG.circ(k, P0["main_gal"]), PG.circ(k, P0["sub_gal"])
            kb = blur(k)
            ps, pm = hump(kb, P0["sub_gal"], P0["sub_gas"]), hump(kb, P0["main_gal"], P0["main_gas"])
            M = lambda c, R: float((k * SC)[np.hypot(XX - c[0], YY - c[1]) < R].sum() * D * D) / 1e14
            A = sum(w["main"]) / np.sqrt(m) + np.sqrt(mb)
            ball = (np.sqrt(A0 / G) * A * 2100.0 * 0.85 + 3.9e14) / 1e15   # 0.85: galaxies spread inside the ball, rough
            rows.append(dict(brightest=mb, knot=rk, wide=rw, one=m, number={k_: [round(q / m) for q in w[k_]] for k_ in w},
                             main=round(kg, 3), sub=round(ks, 3), peak_sub=[round(ps[0]), round(ps[1])], peak_main=[round(pm[0]), round(pm[1])],
                             gas_hump_sub=round(ps[2], 3), top_sub=round(ps[3], 3), M250=[round(M(P0["main_gal"], 250), 2), round(M(P0["sub_gal"], 250), 2)],
                             ball_1e15=round(ball, 1),
                             P=bool(ps[0] < ps[1] and pm[0] < pm[1]), S=bool(abs(kg - .36) <= .12 and abs(ks - .20) <= .10)))
json.dump(rows, open((sys.argv[1] if len(sys.argv) > 1 else ".") + "/galaxies_only.json", "w"), indent=1)
print("bright knot wide  one gal | number main, sub            | k main, sub    | peak sub (gal,gas) main | hump on gas / top | M250 big, small | ball | P S")
for r in rows:
    print(f'{r["brightest"]:.0e} {r["knot"]:3.0f} {r["wide"]:3.0f} {r["one"]:.1e} | {str(r["number"]["main"]):12s} {str(r["number"]["sub"]):12s} | {r["main"]:.3f} {r["sub"]:.3f} | {str(r["peak_sub"]):10s} {str(r["peak_main"]):10s} | {r["gas_hump_sub"]:7.3f} {r["top_sub"]:.3f} | {str(r["M250"]):13s} | {r["ball_1e15"]:.1f} | {"P" if r["P"] else "-"} {"S" if r["S"] else "-"}')
