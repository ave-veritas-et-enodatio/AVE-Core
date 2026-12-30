#!/usr/bin/env python3
"""
The best case AGAINST each "fails" of the review, tried. Written 2026-12-30, after the first two rounds,
because a verdict without its counter-case is only a label.

LINES, written before the first run (P and S as in bullet_check.py):
  P  the small cluster's highest hump (map blurred to 60 kpc) is nearer its galaxies than its gas.
  S  strength within 2 errors of 0.36 +- 0.06 and 0.20 +- 0.05.
  Printed with it: hump at the galaxies over hump at the gas. The lens fitted to the measurement has 1.64;
  1.3 or more is called a clear place, 0.8 to 1.25 is called level.

COUNTER-CASES
  1 near    the nearest miss (a halo for every real galaxy, none for the gas), with the gas 10 % lighter
            and the bullet's core 30, 60 or 100 kpc wide: does it reach the galaxies inside the errors?
  2 a0      a0 may have been larger 3.4 billion years ago. If it goes with the expansion rate it was
            sqrt(0.3*1.296^3+0.7) = 1.163 times today's. Run with: counter_cases.py OUT 1.163
  3 plasma  hot gas is a conductor, so it could act as a shorted turn on the vacuum's answer.
            a) taken literally: the depth c/omega_p at which a plasma shuts a field out
            b) softened, one free number n_c: where the gas has n electrons per cm3, the galaxies' halo
               pull is cut to 1/(1 + n/n_c). Scanned. (Places along the line of sight are drawn, 6 draws.)
  4 braking a back EMF goes with the change of motion: how hard were gas and galaxies braked?
"""
import json, sys
import numpy as np
HERE = __file__.rsplit("/", 1)[0]
sys.path.insert(0, HERE); sys.dont_write_bytecode = True
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
FA = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
import bullet_check as B
B.A0 *= FA                                   # before per_galaxy copies it
import per_galaxy as PG
src = open(HERE + "/real_galaxies.py").read().split("\nres = {")[0]
RG = {"__file__": HERE + "/real_galaxies.py", "__name__": "rg"}
exec(compile(src, "real_galaxies.py", "exec"), RG)
XX, YY, xs, ys, D, SC, G = PG.XX, PG.YY, PG.xs, PG.ys, RG["D"], RG["SC"], B.G
rows = []

def judge(k):
    ps, pm = RG["hump"](k, B.POS["sub_gal"], B.POS["sub_gas"]), RG["hump"](k, B.POS["main_gal"], B.POS["main_gas"])
    b, s = PG.circ(k, B.POS["main_gal"]), PG.circ(k, B.POS["sub_gal"])
    return dict(big=round(b, 3), small=round(s, 3), ratio=round(ps[2] / ps[3], 2), ratio_big=round(pm[2] / pm[3], 2),
                P=bool(ps[0] < ps[1] and pm[0] < pm[1]), S=bool(abs(b - .36) <= .12 and abs(s - .20) <= .10))

def show(tag, r):
    rows.append(dict(case=tag, a0_times=FA, **r))
    print(f'{tag:46s} big {r["big"]:.3f} small {r["small"]:.3f}  small cluster: galaxies/gas {r["ratio"]:.2f}  big {r["ratio_big"]:.2f}  {"P" if r["P"] else "-"} {"S" if r["S"] else "-"}{"  PASSES" if r["P"] and r["S"] else ""}', flush=True)

print(f"a0 x {FA}")
halo = {c: RG["build"](c, 2.0)[0] for c in ("listed", "20", "all")}
if FA != 1.0:
    g_, s_, _ = B.build()
    for case in ("all", "stars"):
        k = {q: B.aperture_kappa(case, g_, s_, [], B.POS[q])[0] for q in ("main_gal", "sub_gal")}
        print(f"  one halo per cluster, {case}: {k['main_gal']:.3f} {k['sub_gal']:.3f}")
        rows.append(dict(case="one halo per cluster, " + case, a0_times=FA, big=round(k["main_gal"], 3), small=round(k["sub_gal"], 3)))
print("1 near" if FA == 1.0 else "2 a0")
for core in ((30.0, 60.0, 100.0) if FA == 1.0 else (60.0,)):
    gas, stars, _ = B.build(rc_bullet=core)
    for fg in ((0.9, 1.0) if FA == 1.0 else (1.0,)):
        vis, _g = PG.lens_of_gas([(c, m * fg, p, l) for c, m, p, l in gas], stars)
        for c in halo:
            show(f"every galaxy, {c}, gas x{fg}, core {core:.0f}", judge(vis + halo[c]))
json.dump(rows, open(OUT + f"/counter_cases{'' if FA == 1 else '_a0'}.json", "w"), indent=0)
if FA != 1.0: sys.exit()

print("3 plasma")
gas, stars, _ = B.build()
vis, _g = PG.lens_of_gas(gas, stars)
NE = 1.98841e33 / 3.0856776e21 ** 3 / (1.17 * 1.6726e-24)          # Msun/kpc3 -> electrons per cm3
(cm, mm, pm_, _), (cb, mb, pb, _) = gas
def ne(x, y, z):
    r2 = (x - cm[0]) ** 2 + (y - cm[1]) ** 2 + z * z
    a = mm / pm_.tot * (1 + r2 / 278.0 ** 2) ** (-1.5 * 0.803) * (r2 < 2620.0 ** 2)
    q2 = (x - cb[0]) ** 2 + (y - cb[1]) ** 2 + z * z
    return NE * (a + 3 * mb / (4 * np.pi * pb.rc ** 3) * (1 + q2 / pb.rc ** 2) ** -2.5)
for s in B.SPOTS:
    n = float(ne(B.POS[s][0], B.POS[s][1], 0.0))
    print(f"  {s}: {n:.1e} electrons per cm3, a plasma shuts a field out within {5.314e5 / np.sqrt(n) / 1e5:.0f} km; gas within 100 kpc on the sky {B.T2[s][2]}e12 suns")
    rows.append(dict(case="plasma at " + s, electrons_per_cm3=float(f"{n:.2e}"), shut_out_km=round(5.314e5 / np.sqrt(n) / 1e5)))

# 3b: what the cut takes away, on a grid round the two clusters
rng = np.random.default_rng(1)
g2 = 15.0
gx, gy = np.arange(-1050, 851, g2), np.arange(-750, 751, g2)
t = np.linspace(-np.arcsinh(2500 / 60.), np.arcsinh(2500 / 60.), 61); zz = 60 * np.sinh(t); wz = 60 * np.cosh(t) * (t[1] - t[0])
X3, Y3, Z3 = [q.astype(np.float32) for q in np.meshgrid(gx, gy, zz, indexing="xy")]
N3 = ne(X3, Y3, Z3)
def sources(count):
    """(x, y, z, sqrt of weight) of the listed galaxies and of the added ones, the added ones scattered by 100 kpc"""
    out, big = [], []
    for g, wi in zip(RG["gal"], RG["w"]):
        c = B.POS["sub_gal"] if g["sub"] else B.POS["main_gal"]
        R = np.hypot(g["x"] - c[0], g["y"] - c[1]); q = np.sqrt(g["L"] * RG["ML"])
        zof = lambda R: float(np.clip(max(R, 0) * np.tan(np.pi * (rng.random() - .5)), -2000, 2000))
        out.append((g["x"], g["y"], zof(R), q))
        if count != "listed" and wi > 1:
            for _ in range(3): out.append((g["x"] + rng.normal(0, 100), g["y"] + rng.normal(0, 100), zof(max(R, 100)), (wi - 1) * q / 3))
        if not g["sub"] and g["I"] >= 17.2: big.append((g["x"], g["y"], R, wi))
    if count == "all":
        root = sum(np.sqrt(g["L"] * RG["ML"]) * wi for g, wi in zip(RG["gal"], RG["w"]) if not g["sub"]); W = sum(b[3] for b in big)
        for x, y, R, wi in big:
            for _ in range(2): out.append((x + rng.normal(0, 100), y + rng.normal(0, 100), float(np.clip(max(R, 100) * np.tan(np.pi * (rng.random() - .5)), -2000, 2000)), RG["tail_root"] * root * wi / W / 2))
    return np.array(out, dtype=np.float32)
def pull(count):
    """the galaxies' halo pull sideways, on the grid"""
    Fx, Fy = np.zeros_like(X3), np.zeros_like(X3)
    for x, y, z, q in sources(count):
        r2 = (X3 - x) ** 2 + (Y3 - y) ** 2 + (Z3 - z) ** 2 + 15.0 ** 2
        a = -np.sqrt(G * B.A0) * q / r2
        Fx += a * (X3 - x); Fy += a * (Y3 - y)
    return Fx, Fy
from scipy.interpolate import RegularGridInterpolator as RGI
P3 = np.stack([YY.ravel(), XX.ravel()], 1)
inside = (np.abs(XX + 100) < 930) & (np.abs(YY) < 730)
NC = (1e-4, 3e-4, 1e-3, 2e-3, 3e-3, 5e-3, 1e-2, 3e-2)
for count in halo:
    acc = {n: 0.0 for n in NC}
    for draw in range(6):
        Fx, Fy = pull(count)
        for n in NC:
            cut = (N3 / n) / (1 + N3 / n)
            sx, sy = (cut * Fx * wz).sum(2), (cut * Fy * wz).sum(2)
            acc[n] = acc[n] + -(np.gradient(sx, g2, axis=1) + np.gradient(sy, g2, axis=0)) / (4 * np.pi * G) / SC / 6
    for n in NC:
        d = RGI((gy, gx), acc[n], bounds_error=False, fill_value=0.0)(P3).reshape(XX.shape)
        k = np.where(inside, vis + halo[count] - d, 0.0)
        show(f"every galaxy, {count}, cut by plasma, n_c {n:.0e}", judge(k))

print("4 braking")
Myr = 3.156e13
for T in (100, 200):
    a = 2 * 194.1 * B.KPC / (T * Myr) ** 2 / B.A0_SI
    print(f"  gas left 194 kpc behind in {T} million years: braked {a:.1f} a0 harder than the galaxies")
    rows.append(dict(case=f"braking over {T} Myr", gas_minus_galaxies_in_a0=round(a, 1)))
json.dump(rows, open(OUT + "/counter_cases.json", "w"), indent=0)
