#!/usr/bin/env python3
"""
One more reading of AVE-Core's halo rule at the Bullet Cluster, ADDED AFTER bullet_check.py had run:
every galaxy is a body with its own halo, each gas cloud is one body with its own halo, and all halos
simply add. That is what Volume 3, line 212 claims ("a linear LC network", "perfect spatial
superposition") and how its scripts add two points. bullet_check.py gave all galaxies of a cluster
one shared halo, so it did not test this.

SAME PASS LINES as bullet_check.py (P place, S strength, L left over). Written down before this run:
  - the weight of one galaxy is the free number, scanned from 3e9 to 1e12 suns;
  - the reading passes here only if P, S and L hold for a weight that real cluster galaxies have.
    For a Schechter function the weight that matters is m_eff = (sum m / sum sqrt(m))^2, which is
    m*/3.1 for a faint slope of -1 and m*/8.8 for -1.25. With m* = 5e10 to 1.5e11: 6e9 to 5e10 suns.
  - the stars add up to the measured star weights in Clowe's four circles, for a narrow and a wide
    spread, with and without a brightest galaxy of 3e11 suns set apart in each cluster.

Also printed: weight within 250 kpc against the James Webb lens (Cha et al. 2025: 1.59 to 1.67e14 and
0.87e14 suns), and within 2 Mpc of the big cluster against its weak-lensing weight (about 1.5e15).
"""
import json, sys
import numpy as np
from scipy.signal import fftconvolve
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import bullet_check as B

G, A0, SC = B.G, B.A0, B.SIGMA_C
D = 10.0                                    # grid step, kpc
H = 4000.0
xs = np.arange(-H - 165, H - 165 + D / 2, D)
ys = np.arange(-H, H + D / 2, D)
XX, YY = np.meshgrid(xs, ys)

def kernel(m, soft=8.0, edge=4000.0):
    """surface density (Msun/kpc^2) of one galaxy's halo under the rule: extra pull
    sqrt(G m a0)/r * sqrt(1-(rM/r)^4) outside rM, nothing inside."""
    n = int(2 * H / D)
    q = np.arange(-n, n + 1) * D
    X, Y = np.meshgrid(q, q)
    R = np.hypot(X, Y)
    rM = np.sqrt(G * m / A0)
    # enclosed unseen weight in 3D: mph(r) = sqrt(m a0/G) r sqrt(1-(rM/r)^4). Projected by Gauss on a
    # fine radial grid, then laid on the map.
    r = np.logspace(np.log10(rM * 1.0001), np.log10(60000.0), 4000)
    mph = np.sqrt(m * A0 / G) * r * np.sqrt(1 - (rM / r) ** 4)
    rho = np.gradient(mph, r) / (4 * np.pi * r * r)
    Rg = np.logspace(0, np.log10(2.0 * H * 1.5), 260)
    zz = np.concatenate([[0], np.logspace(-1, np.log10(50000), 1500)])
    S = np.array([2 * np.trapezoid(np.interp(np.hypot(Rq, zz), r, rho, left=0.0, right=0.0), zz) for Rq in Rg])
    K = np.interp(np.maximum(R, soft), Rg, S)
    return K, rM

def plummer2d(c, m, rc):
    return m * rc ** 2 / np.pi / ((XX - c[0]) ** 2 + (YY - c[1]) ** 2 + rc ** 2) ** 2

def circ(k, c, R=100.0):
    return float(k[np.hypot(XX - c[0], YY - c[1]) < R].mean())

def lens_of_gas(gas, stars):
    """visible matter by its own weight, and the halo of each gas cloud as one body"""
    z, w = B.zgrid(n=161)
    vis, halo = [np.zeros_like(XX), np.zeros_like(XX)], [np.zeros_like(XX), np.zeros_like(XX)]
    for zz, ww in zip(z[z >= 0], w[z >= 0]):
        f = (1.0 if zz == 0 else 2.0) * ww
        Z = np.full_like(XX, zz)
        for L in gas:
            gx, gy, gz = B.field([L[:3]], XX, YY, Z)[0]
            hx, hy, hz = B.rule(gx, gy, gz)
            vis[0] += f * gx; vis[1] += f * gy
            halo[0] += f * (hx - gx); halo[1] += f * (hy - gy)
        for L in stars:
            gx, gy, gz = B.field([L[:3]], XX, YY, Z)[0]
            vis[0] += f * gx; vis[1] += f * gy
    div = lambda F: -(np.gradient(F[0], D, axis=1) + np.gradient(F[1], D, axis=0)) / (4 * np.pi * G) / SC
    return div(vis), div(halo)

def spreads():
    """star weights that fit Clowe's four circles, for two spreads and with a brightest galaxy set apart"""
    from scipy.optimize import nnls
    out = {}
    for name, ext in (("narrow", (220.0, 180.0)), ("wide", (450.0, 400.0))):
        for bcg in (0.0, 3e11):
            comp = [(B.POS["main_gal"], ext[0]), (B.POS["sub_gal"], ext[1])]
            A = np.array([[circ(plummer2d(c, 1.0, rc), B.POS[s]) * np.pi * 1e4 for c, rc in comp] for s in B.SPOTS])
            b = np.array([B.T2[s][4] for s in B.SPOTS]) * 1e12
            e = np.array([B.T2[s][5] for s in B.SPOTS]) * 1e12
            fixed = np.array([bcg if s.endswith("_gal") else 0.0 for s in B.SPOTS])
            m, _ = nnls(A / e[:, None], np.maximum(b - fixed, 0) / e)
            out[(name, bcg)] = (comp, m, fixed, dict(zip(B.SPOTS, ((A @ m + fixed) / 1e12).round(2).tolist())))
    return out

def main():
    gas, stars, _ = B.build()
    vis, ghalo = lens_of_gas(gas, stars)
    base = vis + ghalo
    res = {"visible matter and the gas clouds' own halos": {s: round(circ(base, B.POS[s]), 3) for s in B.SPOTS}}
    rows = []
    for (name, bcg), (comp, m, fixed, fit) in spreads().items():
        for mg in (3e9, 6e9, 1e10, 2e10, 3e10, 5e10, 1e11, 2e11, 4e11, 1e12):
            K, rM = kernel(mg)
            sat = sum(plummer2d(c, w, rc) for (c, rc), w in zip(comp, m)) / mg * D * D
            k = base + fftconvolve(sat, K, mode="same") / SC
            if bcg:
                Kb, _ = kernel(bcg)
                n = Kb.shape[0] // 2
                for s in ("main_gal", "sub_gal"):
                    i = int(round((B.POS[s][1] - ys[0]) / D)); j = int(round((B.POS[s][0] - xs[0]) / D))
                    k = k + Kb[n - i:n - i + len(ys), n - j:n - j + len(xs)] / SC
            kap = {s: circ(k, B.POS[s]) for s in B.SPOTS}
            ks = B.smooth(k, D, 60.0)
            rec = {"stars": name, "brightest_apart": bcg, "one_galaxy": mg, "number": [round(float(q / mg)) for q in m],
                   "star_total_1e12": [round(float(q) / 1e12, 2) for q in m],
                   "kappa": {s: round(v, 3) for s, v in kap.items()}}
            P = True
            for nm, a, b in (("sub", "sub_gal", "sub_gas"), ("main", "main_gal", "main_gas")):
                p = B.peak_near(ks, xs, ys, B.POS[a], B.POS[b])
                da, db = (None, None) if p is None else (float(np.hypot(p[0] - B.POS[a][0], p[1] - B.POS[a][1])), float(np.hypot(p[0] - B.POS[b][0], p[1] - B.POS[b][1])))
                rec["peak_" + nm] = None if p is None else [round(da), round(db)]
                P = P and p is not None and da < db
            win = (np.abs(XX + 100) < 1050) & (np.abs(YY) < 800)
            lo = B.leftover(k[np.ix_((np.abs(ys) < 800), (np.abs(xs + 100) < 1050))], xs[np.abs(xs + 100) < 1050], ys[np.abs(ys) < 800])
            rec["left_over"] = {s: round(v, 3) for s, v in lo.items()}
            S = all(abs(kap[s] - B.T2[s][6]) <= 2 * B.T2[s][7] for s in ("main_gal", "sub_gal"))
            L = all(abs(lo[s] - B.T2[s][6]) <= 2 * B.T2[s][7] for s in lo)
            M = lambda c, R: float((k * SC)[np.hypot(XX - c[0], YY - c[1]) < R].sum() * D * D)
            rec["within_250kpc_1e14"] = [round(M(B.POS["main_gal"], 250) / 1e14, 2), round(M(B.POS["sub_gal"], 250) / 1e14, 2)]
            rec["within_2Mpc_of_the_big_one_1e14"] = round(M(B.POS["main_gal"], 2000) / 1e14, 1)
            rec.update(P=bool(P), S=bool(S), L=bool(L), PASS=bool(P and S and L))
            rows.append(rec)
        res.setdefault("star fits, 1e12 suns", {})[f"{name}, brightest {bcg:.0e}"] = fit
    res["rows"] = rows
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    json.dump(res, open(out + "/per_galaxy.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1))
    print("stars   bright  one gal  number      k main  k sub   peak sub (gal,gas)  peak main (gal,gas)  M250 big,small   M2Mpc  left over       P S L")
    for r in rows:
        print(f'{r["stars"]:7s} {r["brightest_apart"]:.0e} {r["one_galaxy"]:.0e} {str(r["number"]):12s} {r["kappa"]["main_gal"]:.3f}  {r["kappa"]["sub_gal"]:.3f}   {str(r["peak_sub"]):18s} {str(r["peak_main"]):18s}  {str(r["within_250kpc_1e14"]):15s} {r["within_2Mpc_of_the_big_one_1e14"]:5.1f}  {r["left_over"]["main_gas"]:+.3f} {r["left_over"]["sub_gas"]:+.3f}  {"P" if r["P"] else "-"} {"S" if r["S"] else "-"} {"L" if r["L"] else "-"}{"   PASS" if r["PASS"] else ""}')

if __name__ == "__main__":
    main()
