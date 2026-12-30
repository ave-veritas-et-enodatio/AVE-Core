#!/usr/bin/env python3
"""
"Every galaxy is one body with its own halo, the halos simply add, the gas between them has none":
the one reading left by galaxies_only.py, now on the REAL galaxies, so that no number is free.

GALAXIES  Barrena et al. 2002 (astro-ph/0202323), Table 1: 78 confirmed members, B and B-I, places.
          Seven belong to the small cluster (ids 8, 9, 10, 12, 13, 16, 17 by place and velocity).
          The list is 65 % complete to I = 19 and 45 % to I = 20 (their section 2). The big cluster's
          faint ones follow a Schechter function, slope -1.23, M*_R = -23.01, counted to M_R = -14;
          the small cluster has "a lack of faint galaxies" (their section 3.3), so none are added.
STARS     weight = 2 suns per unit of I light, as Clowe et al. 2006 took it (they allow 0.5 to 3).
LINES     fixed before this run, the same as in bullet_check.py:
          P each lens peak nearer its galaxies than its gas; S strength within 2 errors of
          0.36 +- 0.06 and 0.20 +- 0.05.
          Three counts are run: listed galaxies only; completed to I = 20; faint ones added too.
          The last one is the full count and therefore the prediction. The first two show how far
          the answer leans on what is counted as a galaxy.
Also run: the same galaxies with a halo for each gas cloud as well.
"""
import json, sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import bullet_check as B
import per_galaxy as PG
from scipy.signal import fftconvolve
from scipy.ndimage import gaussian_filter, maximum_filter
from scipy.integrate import quad

D, SC, G, A0 = 10.0, B.SIGMA_C, B.G, B.A0
XX, YY, xs, ys = PG.XX, PG.YY, PG.xs, PG.ys
HERE = __file__.rsplit("/", 1)[0]
ML = 2.0
SUB = {8, 9, 10, 12, 13, 16, 17}
gal = []
for l in open(HERE + "/barrena2002_members.tsv"):
    if l.startswith("#"): continue
    q = l.rstrip("\n").split("\t")
    if not q[3]: continue                                    # six without photometry, all far out
    i = int(q[0]); I = float(q[3]) - float(q[5])
    x = (B.ra0 - float(q[1])) * 15 * B.cosd * B.SCALE; y = (B.de0 - (float(q[2]) - 3360)) * B.SCALE
    gal.append(dict(id=i, x=x, y=y, I=I, L=10 ** (0.4 * (4.10 + 40.92 + 0.15 - I)), sub=i in SUB))
I = np.array([g["I"] for g in gal])
n19, n20 = (I <= 19).sum(), (I <= 20).sum()
bright = I < 17.2                                            # taken as complete
w = np.ones(len(gal))
w[(I <= 19) & ~bright] = (n19 / 0.65 - bright.sum()) / (n19 - bright.sum())
w[(I > 19) & (I <= 20)] = (n20 / 0.45 - n19 / 0.65) / (n20 - n19)
# faint ones of the big cluster: share of sum(sqrt L) and sum(L) below I = 20 (M_R = -20.1)
xc, x0 = 10 ** (-0.4 * (-20.1 + 23.01)), 10 ** (-0.4 * (-14 + 23.01))
f = lambda p, a, b: quad(lambda t: t ** (-1.23 + p) * np.exp(-t), a, b)[0]
tail_root, tail_light = f(.5, x0, xc) / f(.5, xc, 40), f(1, x0, xc) / f(1, xc, 40)

def at(c): return int(round((c[1] - ys[0]) / D)), int(round((c[0] - xs[0]) / D))
Ks = {}
def one_halo(m):
    key = round(np.log10(m), 1)
    if key not in Ks: Ks[key] = PG.kernel(10 ** key)[0] / np.sqrt(10 ** key)
    return Ks[key] * np.sqrt(m)
K1 = one_halo(2e10) / np.sqrt(2e10)
gas, stars, _ = B.build()
vis, gh = PG.lens_of_gas(gas, stars)

def build(count, ml=ML):
    k = np.zeros_like(XX); smooth = np.zeros_like(XX); root = {True: 0.0, False: 0.0}; mass = {True: 0.0, False: 0.0}
    for g, wi in zip(gal, w):
        m = g["L"] * ml; i, j = at((g["x"], g["y"]))
        if not (0 <= i < len(ys) and 0 <= j < len(xs)): continue
        K = one_halo(m); n = K.shape[0] // 2
        k += K[n - i:n - i + len(ys), n - j:n - j + len(xs)] / SC
        extra = 0.0 if count == "listed" else (wi - 1) * np.sqrt(m)
        if count == "all" and not g["sub"]: extra += 0.0 if g["I"] < 17.2 else 0.0
        smooth[i, j] += extra
        root[g["sub"]] += np.sqrt(m) + extra; mass[g["sub"]] += m * (1 if count == "listed" else wi)
    if count == "all":                                     # faint ones follow the big cluster's other galaxies
        t = np.zeros_like(XX)
        for g, wi in zip(gal, w):
            if g["sub"] or g["I"] < 17.2: continue
            i, j = at((g["x"], g["y"])); t[i, j] += wi
        smooth += t / t.sum() * tail_root * root[False]
        root[False] *= 1 + tail_root; mass[False] *= 1 + tail_light
    k += fftconvolve(gaussian_filter(smooth, 100.0 / D), K1, mode="same") / SC
    return k, root, mass

def star_circles(count, ml=ML):
    """star weight in Clowe's circles from this list, to set beside theirs"""
    out = {}
    for s in B.SPOTS:
        out[s] = round(sum(g["L"] * ml * (1 if count == "listed" else wi) for g, wi in zip(gal, w) if np.hypot(g["x"] - B.POS[s][0], g["y"] - B.POS[s][1]) < 100) / 1e12, 2)
    return out

def hump(k, a, b):
    """the highest hump, and the heights of the best hump within 60 kpc of the galaxies and of the gas"""
    kb = gaussian_filter(k, 60 / 2.355 / D)
    da, db = np.hypot(XX - a[0], YY - a[1]), np.hypot(XX - b[0], YY - b[1])
    win = np.hypot(XX - .5 * (a[0] + b[0]), YY - .5 * (a[1] + b[1])) < 250
    h = np.where((kb >= maximum_filter(kb, size=5)) & win, kb, -9); j = np.argmax(h)
    return float(da.ravel()[j]), float(db.ravel()[j]), float(np.where(da < 60, kb, -9).max()), float(np.where(db < 60, kb, -9).max())

res = {"members with photometry": len(gal), "weights": {"I<17.2": 1.0, "17.2-19": round(float(w[(I <= 19) & ~bright][0]), 2), "19-20": round(float(w[(I > 19) & (I <= 20)][0]), 2)},
       "faint tail of the big cluster": {"sum sqrt": round(tail_root, 2), "light": round(tail_light, 2)},
       "stars in Clowe's circles, 1e12 suns": {"theirs": {s: B.T2[s][4] for s in B.SPOTS}, "listed": star_circles("listed"), "completed": star_circles("20")}, "rows": []}
print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1))
print("count      M/L gas halo | big   small | peak small (gal,gas)  big (gal,gas) | M250 big small | one galaxy that counts (big, small) | P S")
for count in ("listed", "20", "all"):
    for ml in ((1.0, 2.0) if count == "listed" else (2.0,) if count == "20" else (1.0, 2.0, 3.0)):
        h, root, mass = build(count, ml)
        for halo_gas in (False, True):
            k = vis + h + (gh if halo_gas else 0)
            kb, ks = PG.circ(k, B.POS["main_gal"]), PG.circ(k, B.POS["sub_gal"])
            ps, pm = hump(k, B.POS["sub_gal"], B.POS["sub_gas"]), hump(k, B.POS["main_gal"], B.POS["main_gas"])
            M = lambda c: float((k * SC)[np.hypot(XX - c[0], YY - c[1]) < 250].sum() * D * D) / 1e14
            r = dict(count=count, ml=ml, gas_halo=halo_gas, big=round(kb, 3), small=round(ks, 3), at_gas=[round(PG.circ(k, B.POS["main_gas"]), 3), round(PG.circ(k, B.POS["sub_gas"]), 3)],
                     peak_small=[round(ps[0]), round(ps[1])], peak_big=[round(pm[0]), round(pm[1])], small_height_at_galaxies_and_gas=[round(ps[2], 3), round(ps[3], 3)], big_height_at_galaxies_and_gas=[round(pm[2], 3), round(pm[3], 3)], M250=[round(M(B.POS["main_gal"]), 2), round(M(B.POS["sub_gal"]), 2)],
                     m_eff=[float(f"{(mass[s] / root[s]) ** 2:.1e}") for s in (False, True)], star_total=[float(f"{mass[s]:.2e}") for s in (False, True)],
                     P=bool(ps[0] < ps[1] and pm[0] < pm[1]), S=bool(abs(kb - .36) <= .12 and abs(ks - .20) <= .10))
            res["rows"].append(r)
            print(f'{count:9s} {ml:.0f}   {"yes" if halo_gas else "no ":3s}      | {kb:.3f} {ks:.3f} | {str(r["peak_small"]):12s} {ps[2]:.3f}/{ps[3]:.3f}  {str(r["peak_big"]):12s} {pm[2]:.3f}/{pm[3]:.3f} | {str(r["M250"]):13s} | {r["m_eff"]} {r["star_total"]} | {"P" if r["P"] else "-"} {"S" if r["S"] else "-"}')
json.dump(res, open((sys.argv[1] if len(sys.argv) > 1 else ".") + "/real_galaxies.json", "w"), indent=1)
