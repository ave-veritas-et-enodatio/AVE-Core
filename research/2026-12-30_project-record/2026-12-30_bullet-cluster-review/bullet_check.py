#!/usr/bin/env python3
"""
Bullet Cluster check of AVE-Core's halo rule, against the measured masses.
Standalone: numpy and scipy only, nothing imported from AVE-Core, nothing written into it.

QUESTION
  AVE-Core says the unseen pull is an extra acceleration of the vacuum,
      g = gN + sqrt(gN*a0) * sqrt(1 - (gN/a0)^2)   where gN < a0,   g = gN   where gN >= a0,
  with a0 = c*H/(2 pi) = 1.0719e-10 m/s^2 and gN the ordinary pull of the visible matter.
  Put the MEASURED gas and stars of the Bullet Cluster in. Does the light-bending land in the
  measured places with the measured strength?

LINES FIXED BEFORE THE FIRST RUN (2026-12-30)
  P (place)     each lens peak lies nearer its galaxies than its gas (galaxy to gas: 194 and 209 kpc).
  S (strength)  kappa averaged within 100 kpc of each brightest galaxy is within 2 standard errors
                of Clowe et al. 2006, Table 2: 0.36 +- 0.06 (main) and 0.20 +- 0.05 (subcluster).
  L (left over) after taking off the two round humps centred on the galaxies, as Clowe et al. did,
                what is left at the two gas clouds is within 2 standard errors of 0.05 +- 0.06 and 0.02 +- 0.06.
  A case passes only if P, S and L all hold.

CASES
  newton     the visible matter with ordinary gravity
  all        AVE-Core's rule on all visible matter, arrows added first, then the rule
  all_4      AVE-Core's rule on each of the four lumps by itself, then added (how its scripts add)
  stars      AVE-Core's rule with the stars as the only source (gas weighs, but gets no halo)
  control    ordinary gravity with two unseen halos put on the galaxies by hand, to show that the
             test can be passed at all. Not a prediction: the halos are fitted to the lens.

DATA
  Clowe et al. 2006 (astro-ph/0608407) Table 2: positions, gas, stars and kappa in 100 kpc circles.
  Brownstein & Moffat 2007 (astro-ph/0702146): shape of the main cluster's gas (beta 0.803, core
  278 kpc, edge 2620 kpc) and Sigma_c = 3.1e9 Msun/kpc^2 for Clowe's map.
"""
import json, sys
import numpy as np
from scipy.optimize import nnls
from scipy.ndimage import maximum_filter

# ---------- units: kpc, Msun, (km/s)^2/kpc
G = 4.30091e-6
KPC = 3.0856775814913673e19
C = 299792.458                       # km/s
ACC = 1e6 / KPC                      # (km/s)^2/kpc -> m/s^2
A0_SI = 1.071912e-10                 # AVE-Core's own a0, printed by its script
A0 = A0_SI / ACC
SIGMA_C = 3.1e9                      # Msun/kpc^2
SCALE = 4.413                        # kpc per arcsec

# ---------- Clowe et al. 2006, Table 2
T2 = {  # RA seconds after 06:58, Dec arcsec south of -55:56, gas, err, stars, err, kappa, err
    "main_gal": (35.3, 56.3, 5.5, 0.6, 0.54, 0.08, 0.36, 0.06),
    "main_gas": (30.2, 35.9, 6.6, 0.7, 0.23, 0.02, 0.05, 0.06),
    "sub_gal":  (16.0, 35.1, 2.7, 0.3, 0.58, 0.09, 0.20, 0.05),
    "sub_gas":  (21.2, 30.0, 5.8, 0.6, 0.12, 0.01, 0.02, 0.06),
}
SPOTS = ["main_gal", "main_gas", "sub_gal", "sub_gas"]
cosd = np.cos(np.radians(55.0 + 56.0 / 60 + 40.0 / 3600))
ra0, de0 = T2["sub_gas"][:2]
POS = {k: ((ra0 - v[0]) * 15.0 * cosd * SCALE, (de0 - v[1]) * SCALE) for k, v in T2.items()}  # x west, y north

RAP = 100.0


# ---------- round lumps: enclosed mass M(<r) for unit amplitude
class Beta:
    def __init__(s, rc, beta, rout):
        s.r = np.concatenate([[0.0], np.logspace(-2, np.log10(rout), 6000)])
        rho = (1 + (s.r / rc) ** 2) ** (-1.5 * beta)
        f = 4 * np.pi * s.r ** 2 * rho
        s.m = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(s.r))])
        s.tot = s.m[-1]
        s.m = s.m / s.tot
    def menc(s, r):
        return np.interp(r, s.r, s.m)

class Plummer:
    def __init__(s, rc): s.rc = rc
    def menc(s, r): return r ** 3 / (r * r + s.rc ** 2) ** 1.5

class Iso:   # cored isothermal halo with an edge (for the control only)
    def __init__(s, rc, rout):
        s.rc, s.ro = rc, rout
        s.norm = rout - rc * np.arctan(rout / rc)
    def menc(s, r):
        q = np.minimum(r, s.ro)
        return (q - s.rc * np.arctan(q / s.rc)) / s.norm


def zgrid(zmax=12000.0, n=241, s=40.0):
    t = np.linspace(-np.arcsinh(zmax / s), np.arcsinh(zmax / s), n)
    z = s * np.sinh(t)
    w = np.gradient(z); w[0] *= 0.5; w[-1] *= 0.5
    w = s * np.cosh(t) * (t[1] - t[0]); w[0] *= 0.5; w[-1] *= 0.5
    return z, w


def field(lumps, X, Y, Z):
    """list of (gx, gy, gz) of each lump, pointing inward"""
    out = []
    for (x0, y0), m, prof in lumps:
        dx, dy = X - x0, Y - y0
        r = np.sqrt(dx * dx + dy * dy + Z * Z) + 1e-9
        k = -G * m * prof.menc(r) / r ** 3
        out.append((k * dx, k * dy, k * Z))
    return out


def rule(gx, gy, gz):
    g = np.sqrt(gx * gx + gy * gy + gz * gz)
    y = np.maximum(g / A0, 1e-14)
    nu = np.where(y < 1, 1 + np.sqrt(np.clip(1 - y * y, 0, 1)) / np.sqrt(y), 1.0)
    return gx * nu, gy * nu, gz * nu


def total(case, gas, stars, halos, X, Y, Z):
    add = lambda L: tuple(sum(c) for c in zip(*L))
    if case == "newton":
        return add(field(gas + stars, X, Y, Z))
    if case == "all":
        return rule(*add(field(gas + stars, X, Y, Z)))
    if case == "all_4":     # one lump of gas and one of stars for each cluster
        groups = {}
        for L in gas + stars:
            groups.setdefault(L[3], []).append(L[:3])
        return add([rule(*add(field(g, X, Y, Z))) for g in groups.values()])
    if case == "stars":
        a = add(field([L[:3] for L in gas], X, Y, Z))
        b = rule(*add(field([L[:3] for L in stars], X, Y, Z)))
        return tuple(p + q for p, q in zip(a, b))
    if case == "control":
        return add(field([L[:3] for L in gas + stars] + halos, X, Y, Z))
    raise ValueError(case)


def strip(L):
    return [q[:3] for q in L]


def aperture_kappa(case, gas, stars, halos, centre, R=RAP, nphi=72):
    """mean kappa in a circle, by Gauss's law on a long cylinder (no derivative taken)"""
    z, w = zgrid()
    ph = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
    P, Z = np.meshgrid(ph, z, indexing="ij")
    X, Y = centre[0] + R * np.cos(P), centre[1] + R * np.sin(P)
    gg = gas if case in ("all_4", "stars", "control") else strip(gas)
    ss = stars if case in ("all_4", "stars", "control") else strip(stars)
    gx, gy, gz = total(case, gg, ss, halos, X, Y, Z)
    side = ((gx * np.cos(P) + gy * np.sin(P)) * w[None, :]).sum() * R * 2 * np.pi / nphi
    # end caps
    rr = (np.arange(8) + 0.5) * R / 8
    Rr, Pp = np.meshgrid(rr, ph, indexing="ij")
    Xc, Yc = centre[0] + Rr * np.cos(Pp), centre[1] + Rr * np.sin(Pp)
    cap = 0.0
    for sgn, zz in ((1, z[-1]), (-1, z[0])):
        g = total(case, gg, ss, halos, Xc, Yc, np.full_like(Xc, zz))
        cap += sgn * (g[2] * Rr).sum() * (R / 8) * 2 * np.pi / nphi
    M = -(side + cap) / (4 * np.pi * G)
    return M / (np.pi * R * R) / SIGMA_C, M


def kappa_map(case, gas, stars, halos, xs, ys):
    z, w = zgrid(n=161)
    XX, YY = np.meshgrid(xs, ys)
    Fx, Fy = np.zeros_like(XX), np.zeros_like(XX)
    gg = gas if case in ("all_4", "stars", "control") else strip(gas)
    ss = stars if case in ("all_4", "stars", "control") else strip(stars)
    for zz, ww in zip(z[z >= 0], w[z >= 0]):         # the field is even in z
        f = 1.0 if zz == 0 else 2.0
        gx, gy, _ = total(case, gg, ss, halos, XX, YY, np.full_like(XX, zz))
        Fx += f * ww * gx; Fy += f * ww * gy
    d = xs[1] - xs[0]
    S = -(np.gradient(Fx, d, axis=1) + np.gradient(Fy, d, axis=0)) / (4 * np.pi * G)
    return S / SIGMA_C


def peak_near(k, xs, ys, a, b):
    """highest hump within 250 kpc of the midpoint of galaxies a and gas b"""
    XX, YY = np.meshgrid(xs, ys)
    m = 0.5 * (np.array(a) + np.array(b))
    ok = (k >= maximum_filter(k, size=5)) & (np.hypot(XX - m[0], YY - m[1]) < 250)
    if not ok.any():
        return None
    j = np.argmax(np.where(ok, k, -9))
    return float(XX.ravel()[j]), float(YY.ravel()[j]), float(k.ravel()[j])


def smooth(k, d, fwhm):
    from scipy.ndimage import gaussian_filter
    return gaussian_filter(k, fwhm / 2.355 / d)


def leftover(k, xs, ys):
    """take off two round humps centred on the galaxies (free radial shape, least squares), then
    average what is left within 100 kpc of each gas cloud"""
    XX, YY = np.meshgrid(xs, ys)
    r1 = np.hypot(XX - POS["main_gal"][0], YY - POS["main_gal"][1])
    r2 = np.hypot(XX - POS["sub_gal"][0], YY - POS["sub_gal"][1])
    use = ((r1 < 600) | (r2 < 600))
    knots = np.arange(0, 1500, 50.0)
    def basis(r):
        B = np.zeros((r.size, knots.size))
        i = np.clip((r / 50).astype(int), 0, knots.size - 2)
        f = r / 50 - i
        B[np.arange(r.size), i] = 1 - f; B[np.arange(r.size), i + 1] = f
        return B
    step = 3
    sel = np.zeros_like(use); sel[::step, ::step] = True
    u = use & sel
    A = np.hstack([basis(r1[u]), basis(r2[u])])
    c, *_ = np.linalg.lstsq(A, k[u], rcond=1e-8)
    full = np.hstack([basis(r1.ravel()), basis(r2.ravel())]) @ c
    res = k - full.reshape(k.shape)
    return {s: float(res[np.hypot(XX - POS[s][0], YY - POS[s][1]) < RAP].mean()) for s in ("main_gas", "sub_gas")}


def aperture_mass(prof, centre, spot):
    """mass of a unit lump inside the 100 kpc circle at `spot`"""
    k, M = aperture_kappa("newton", [(centre, 1e12, prof, "x")], [], [], POS[spot])
    return M / 1e12


def build(rc_bullet=60.0, rc_star=20.0, rc_ext=(220.0, 180.0), verbose=False):
    main = Beta(278.0, 0.803, 2620.0)
    bul = Plummer(rc_bullet)
    gA = np.array([[aperture_mass(main, POS["main_gas"], s), aperture_mass(bul, POS["sub_gas"], s)] for s in SPOTS])
    gb = np.array([T2[s][2] for s in SPOTS]) * 1e12
    ge = np.array([T2[s][3] for s in SPOTS]) * 1e12
    gm, _ = nnls(gA / ge[:, None], gb / ge)
    comp = [(POS["main_gal"], Plummer(rc_star)), (POS["main_gal"], Plummer(rc_ext[0])),
            (POS["sub_gal"], Plummer(rc_star)), (POS["sub_gal"], Plummer(rc_ext[1]))]
    sA = np.array([[aperture_mass(p, c, s) for c, p in comp] for s in SPOTS])
    sb = np.array([T2[s][4] for s in SPOTS]) * 1e12
    se = np.array([T2[s][5] for s in SPOTS]) * 1e12
    sm, _ = nnls(sA / se[:, None], sb / se)
    gas = [(POS["main_gas"], gm[0], main, "main gas"), (POS["sub_gas"], gm[1], bul, "sub gas")]
    stars = [(c, m, p, "main stars" if i < 2 else "sub stars") for i, ((c, p), m) in enumerate(zip(comp, sm)) if m > 0]
    fit = {"gas_fit_1e12": dict(zip(SPOTS, (gA @ gm / 1e12).round(2).tolist())),
           "stars_fit_1e12": dict(zip(SPOTS, (sA @ sm / 1e12).round(3).tolist())),
           "main_gas_total": gm[0], "bullet_gas_total": gm[1], "stars_total": sm.tolist()}
    return gas, stars, fit


def run(gas, stars, label, maps=True, cases=("newton", "all", "all_4", "stars", "control")):
    out = {}
    # the control's halos: fitted so that the two galaxy circles come out right
    h = [Iso(40.0, 1500.0), Iso(40.0, 800.0)]
    c = [POS["main_gal"], POS["sub_gal"]]
    base = np.array([aperture_kappa("control", gas, stars, [], POS[s])[0] for s in ("main_gal", "sub_gal")])
    A = np.array([[aperture_kappa("newton", [(c[j], 1e14, h[j], "x")], [], [], POS[s])[0] for j in (0, 1)] for s in ("main_gal", "sub_gal")])
    hm = np.linalg.solve(A, np.array([0.36, 0.20]) - base) * 1e14
    halos = [(c[j], hm[j], h[j]) for j in (0, 1)]
    xs = np.arange(-1150, 951, 7.5); ys = np.arange(-800, 751, 7.5)
    MAPS = {}
    for case in cases:
        k = {s: aperture_kappa(case, gas, stars, halos, POS[s])[0] for s in SPOTS}
        rec = {"kappa_100kpc": {s: round(v, 4) for s, v in k.items()}}
        if maps:
            m = kappa_map(case, gas, stars, halos, xs, ys)
            MAPS[case] = m
            ms = smooth(m, 7.5, 60.0)     # a gentle blur, finer than any weak-lensing map
            for name, a, b in (("sub", "sub_gal", "sub_gas"), ("main", "main_gal", "main_gas")):
                p = peak_near(ms, xs, ys, POS[a], POS[b])
                if p is None:
                    rec["peak_" + name] = None
                else:
                    rec["peak_" + name] = {"to_galaxies_kpc": round(float(np.hypot(p[0] - POS[a][0], p[1] - POS[a][1])), 1),
                                           "to_gas_kpc": round(float(np.hypot(p[0] - POS[b][0], p[1] - POS[b][1])), 1),
                                           "kappa": round(p[2], 3)}
            rec["left_over"] = {s: round(v, 4) for s, v in leftover(m, xs, ys).items()}
            P = all(rec["peak_" + n] and rec["peak_" + n]["to_galaxies_kpc"] < rec["peak_" + n]["to_gas_kpc"] for n in ("sub", "main"))
            S = all(abs(k[s] - T2[s][6]) <= 2 * T2[s][7] for s in ("main_gal", "sub_gal"))
            L = all(abs(rec["left_over"][s] - T2[s][6]) <= 2 * T2[s][7] for s in ("main_gas", "sub_gas"))
            rec["P_place"], rec["S_strength"], rec["L_left_over"], rec["PASS"] = map(bool, (P, S, L, P and S and L))
        out[case] = rec
    out["control_halos_Msun"] = hm.tolist()
    return out, MAPS, xs, ys


if __name__ == "__main__":
    gas, stars, fit = build()
    res = {"positions_kpc": {k: [round(v[0], 1), round(v[1], 1)] for k, v in POS.items()},
           "gal_to_gas_kpc": {"sub": round(float(np.hypot(*np.subtract(POS["sub_gal"], POS["sub_gas"]))), 1),
                              "main": round(float(np.hypot(*np.subtract(POS["main_gal"], POS["main_gas"]))), 1)},
           "a0_kms2_per_kpc": A0, "model_of_the_visible_matter": fit}
    r, MAPS, xs, ys = run(gas, stars, "measured")
    res["cases"] = r
    # how strong is the ordinary pull of the visible matter, in units of a0?
    g = 5.0
    XX, YY = np.meshgrid(np.arange(-1150, 951, g), np.arange(-800, 751, g))
    f = [sum(c) for c in zip(*field(strip(gas + stars), XX, YY, np.zeros_like(XX)))]
    y = np.sqrt(f[0] ** 2 + f[1] ** 2) / A0
    res["pull_of_visible_matter_over_a0"] = {"largest_in_the_plane": round(float(y.max()), 3),
        "share_of_the_plane_with_gN_over_a0_above_1": float((y >= 1).mean()),
        "median_within_250_kpc_of_the_four_spots": {s: round(float(np.median(y[np.hypot(XX - POS[s][0], YY - POS[s][1]) < 250])), 3) for s in SPOTS}}
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    json.dump(res, open(out + "/results.json", "w"), indent=1)
    np.savez_compressed(out + "/maps.npz", xs=xs, ys=ys, **MAPS)
    print(json.dumps(res, indent=1))
