#!/usr/bin/env python3
"""
Fourth round, 2026-12-30, after the independent check
(/mnt/project-files/independent-audit/bullet-cluster-2026-12-30/CHECK.md). It asked for four things
that the first three rounds left out. Written here again from scratch on top of bullet_check.py.

  map      every reading held against a PUBLISHED lens map, not only against my own fitted lens:
           Bradac et al. 2006 (astro-ph/0608408), Table 3. Total weight in equal regions, 1e13 suns:
           small cluster, circles of 80 kpc:        galaxies 4.3 +- 0.2, gas 2.1 +- 0.2, ratio 2.05 +- 0.22
           big cluster, ellipses 125 (RA) x 250:    galaxies 16.3 +- 0.9, gas 10.8 +- 0.6, ratio 1.51 +- 0.12
           (the size of the gas regions is not printed in their rows; taken equal, which gives back
           their gas weights)
  kept     a halo kept from before the collision and carried along by the galaxies, with the strength
           that AVE-Core's rule gives for ALL visible matter of each cluster at that time
  stars    all visible matter as the source, with 1 to 30 times the usual star weight
  gal      the every-galaxy reading, listed, with the faint tail only, and with the filling to I = 20
  dim      the every-galaxy reading, with gas on the line of sight dimming the halos' lens (two numbers by hand;
           the check tried this first, this is a second run with my own lines)
  best     the best case for a kept halo: every galaxy its own, and each gas cloud's halo from before the
           collision, carried along to the galaxies. And the nearest miss with 10 % less gas or another core
  pulls    how hard the unseen part of the fitted lenses pulls, in a0
Usage: map_check.py OUT part     part = base | kept | stars | gal | dim | best | pulls
"""
import json, sys
import numpy as np
from scipy.optimize import least_squares
HERE = __file__.rsplit("/", 1)[0]
sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bullet_check as B
OUT, part = sys.argv[1], sys.argv[2]
P, G, A0, SC = B.POS, B.G, B.A0, B.SIGMA_C
D = 10.0
xs, ys = np.arange(-1150, 951, D), np.arange(-800, 751, D)
XX, YY = np.meshgrid(xs, ys)
rows = []

def ell(k, c, a, b, X=None, Y=None):
    X, Y = (XX, YY) if X is None else (X, Y)
    return float(k[((X - c[0]) / a) ** 2 + ((Y - c[1]) / b) ** 2 < 1].mean())

def report(tag, k, X=None, Y=None):
    e = lambda s, a, b: ell(k, P[s], a, b, X, Y)
    A = np.pi * SC / 1e13
    small, big = [e(s, 80, 80) for s in ("sub_gal", "sub_gas")], [e(s, 125, 250) for s in ("main_gal", "main_gas")]
    r = dict(case=tag, big=round(e("main_gal", 100, 100), 3), small=round(e("sub_gal", 100, 100), 3),
             small_gal_over_gas=round(small[0] / small[1], 2), big_gal_over_gas=round(big[0] / big[1], 2),
             weight_small=[round(q * A * 6400, 2) for q in small], weight_big=[round(q * A * 125 * 250, 1) for q in big],
             small_within_250=round(e("sub_gal", 250, 250) * A * 62500, 1), big_within_250=round(e("main_gal", 250, 250) * A * 62500, 1))
    rows.append(r)
    print(f'{tag:52s} k {r["big"]:.3f} {r["small"]:.3f} | galaxies/gas small {r["small_gal_over_gas"]:.2f} big {r["big_gal_over_gas"]:.2f} | small {r["weight_small"]} big {r["weight_big"]} | 250 kpc small {r["small_within_250"]} big {r["big_within_250"]}', flush=True)
    return r

class Tab:                                    # a halo given by its enclosed weight
    def __init__(s, r, m): s.r, s.m = r, m
    def menc(s, r): return np.interp(r, s.r, s.m)

rr = np.concatenate([[0.0], np.logspace(-1, np.log10(6000), 3000)])
def rule_halo(lumps):
    """unseen weight that the rule gives a round body made of (weight, profile) lumps"""
    M = sum(m * p.menc(rr) for m, p in lumps); r = np.maximum(rr, 1e-9); y = G * M / r ** 2 / A0
    h = np.sqrt(np.maximum(y, 0)) * np.sqrt(np.clip(1 - y * y, 0, 1)) * A0 * r ** 2 / G
    return Tab(rr, np.maximum.accumulate(h))

gas, stars, _ = B.build()
strip = B.strip
if part == "base":
    for case in ("newton", "all", "all_4", "stars"):
        report({"newton": "plain gravity", "all": "rule, all visible matter", "all_4": "rule, July's way", "stars": "rule, stars only"}[case], B.kappa_map(case, *( (gas, stars) ), [], xs, ys))
    R, MAPS, x, y = B.run(gas, stars, "control", maps=True, cases=("control",))
    X, Y = np.meshgrid(x, y); report("my fitted lens (0.36, 0.20)", MAPS["control"], X, Y)
    # the same kind of lens fitted to the published table instead
    vis = B.kappa_map("newton", gas, stars, [], xs, ys)
    tgt = np.array([4.3, 2.1, 16.3, 10.8]); err = np.array([.2, .2, .9, .6]); A = np.pi * SC / 1e13
    def model(q):
        L = [(P["main_gal"], 10 ** q[0], B.Iso(10 ** q[2], 1500.0)), (P["sub_gal"], 10 ** q[1], B.Iso(10 ** q[3], 800.0))]
        return vis + B.kappa_map("newton", L, [], [], xs, ys)
    def res(q):
        k = model(q); w = [ell(k, P["sub_gal"], 80, 80) * A * 6400, ell(k, P["sub_gas"], 80, 80) * A * 6400, ell(k, P["main_gal"], 125, 250) * A * 31250, ell(k, P["main_gas"], 125, 250) * A * 31250]
        return (np.array(w) - tgt) / err
    f = least_squares(res, [14.8, 14.5, 1.6, 1.3], bounds=([14, 13.5, 0.3, 0.3], [16, 15.5, 2.5, 2.3]), diff_step=0.02, max_nfev=25)
    print("fit to the table: errors", f.x.round(2), "left", f.fun.round(2))
    report("the same kind of lens, fitted to Bradac's table", model(f.x))
if part == "kept":
    main, bul = gas[0], gas[1]
    ms = [(m, p) for c, m, p, l in stars if l == "main stars"]; ss = [(m, p) for c, m, p, l in stars if l == "sub stars"]
    M1 = main[1] * main[2].menc(1000.0)
    vis = strip(gas + stars)
    def big_before(rc):                      # the big cluster's gas centered on its galaxies again
        p = B.Beta(rc, 0.803 if rc == 278.0 else 0.65, 2620.0); return [(M1 / p.menc(1000.0), p)] + ms
    def small_before(core, env):             # the bullet, plus gas it may have lost on the way
        L = [(bul[1], B.Plummer(core))] + ss
        return L + ([(env, B.Beta(120.0, 0.65, 1200.0))] if env else [])
    for rc in (278.0, 150.0):
        for env in (0.0, 1.7e13, 3e13):
            H = [(P["main_gal"], 1.0, rule_halo(big_before(rc))), (P["sub_gal"], 1.0, rule_halo(small_before(60.0, env)))]
            report(f"kept halo, big core {rc:.0f}, lost gas {env:.1e}", B.kappa_map("newton", vis + H, [], [], xs, ys))
    for core in (30.0, 60.0, 120.0):         # the small cluster's earlier gas as one lump, or a tighter bullet
        for m in (bul[1], bul[1] + 1.7e13, bul[1] + 3e13):
            H = [(P["main_gal"], 1.0, rule_halo(big_before(150.0))), (P["sub_gal"], 1.0, rule_halo([(m, B.Plummer(core))] + ss))]
            report(f"kept halo, small gas one lump {m:.1e}, core {core:.0f}", B.kappa_map("newton", vis + H, [], [], xs, ys))
    b, s = rule_halo(big_before(150.0)), rule_halo(small_before(60.0, 1.7e13))
    for Mb in (1e12, 1e13, 1e14):            # the small cluster's kept halo pulling at the rule's ceiling (0.62 a0) wherever the rule could reach it
        r = np.maximum(rr, 1e-9); pull = np.minimum(0.62 * A0, np.sqrt(G * Mb * A0) / r)
        report(f"kept halo at the ceiling, small visible {Mb:.0e}", B.kappa_map("newton", vis + [(P["main_gal"], 1.0, b), (P["sub_gal"], 1.0, Tab(rr, pull * r * r / G))], [], [], xs, ys))
    for f in (2.0, 3.0):
        report(f"kept halo, {f:.0f} times the rule's strength", B.kappa_map("newton", vis + [(P["main_gal"], f, b), (P["sub_gal"], f, s)], [], [], xs, ys))
    for w in (0.5,):
        mid = lambda a, g: tuple(w * np.array(P[a]) + (1 - w) * np.array(P[g]))
        report("kept halo, put halfway to the gas", B.kappa_map("newton", vis + [(mid("main_gal", "main_gas"), 1.0, b), (mid("sub_gal", "sub_gas"), 1.0, s)], [], [], xs, ys))
if part == "stars":
    for f in (1, 4, 8, 12, 20, 30):
        report(f"rule, all visible matter, stars x{f}", B.kappa_map("all", gas, [(c, m * f, p, l) for c, m, p, l in stars], [], xs, ys))
if part == "gal":
    import per_galaxy as PG
    src = open(HERE + "/real_galaxies.py").read().split("\nres = {")[0]
    RG = {"__file__": HERE + "/real_galaxies.py", "__name__": "rg"}; exec(compile(src, "real_galaxies.py", "exec"), RG)
    vis, gh = PG.lens_of_gas(gas, stars)
    w = RG["w"].copy()
    for name, count, ww in (("listed", "listed", w), ("listed and the faint tail", "all", np.ones_like(w)), ("filled to I = 20", "20", w), ("filled, and the faint tail", "all", w)):
        RG["w"] = ww; k = vis + RG["build"](count, 2.0)[0]
        h = RG["hump"](k, P["sub_gal"], P["sub_gas"])
        r = report("a halo per galaxy, " + name, k, PG.XX, PG.YY); r["humps"] = round(h[2] / h[3], 2); print("   humps galaxies/gas", r["humps"])
        if name == "listed": report("a halo per galaxy and gas cloud, listed", k + gh, PG.XX, PG.YY)
if part == "dim":                              # gas on the line of sight dims the halos' lens: H / (1 + (N / N_c)^p), both numbers by hand
    import per_galaxy as PG
    src = open(HERE + "/real_galaxies.py").read().split("\nres = {")[0]
    RG = {"__file__": HERE + "/real_galaxies.py", "__name__": "rg"}; exec(compile(src, "real_galaxies.py", "exec"), RG)
    vis, _ = PG.lens_of_gas(gas, stars); col = np.maximum(PG.lens_of_gas(gas, [])[0] * SC * np.pi * 1e4 / 1e12, 0)   # 1e12 suns of gas per 100 kpc circle
    at = lambda s: float(col[np.hypot(PG.XX - P[s][0], PG.YY - P[s][1]) < 20].mean())
    print("gas column at the four spots, 1e12 suns per 100 kpc circle", {s: round(at(s), 1) for s in ("main_gal", "main_gas", "sub_gal", "sub_gas")})
    tried = passed = 0
    for count in ("listed", "20", "all"):
        H = RG["build"](count, 2.0)[0]
        for q in (1, 2, 4, 8):
            for Nc in (1, 2, 3, 4, 5, 6, 8):
                k = vis + H / (1 + (col / Nc) ** q); tried += 1
                ps, pm = RG["hump"](k, P["sub_gal"], P["sub_gas"]), RG["hump"](k, P["main_gal"], P["main_gas"])
                kb, ks = PG.circ(k, P["main_gal"]), PG.circ(k, P["sub_gal"])
                if ps[0] < ps[1] and pm[0] < pm[1] and abs(kb - .36) <= .12 and abs(ks - .20) <= .10:
                    passed += 1; r = report(f"dimmed by gas, {count}, p {q}, N_c {Nc}", k, PG.XX, PG.YY)
                    r["matches_the_map"] = bool(abs(r["small_gal_over_gas"] - 2.05) <= .44 and abs(r["big_gal_over_gas"] - 1.51) <= .24); print("   within two errors of the map in both clusters:", r["matches_the_map"])
    print(f"{passed} of {tried} settings pass place and strength,", sum(r["matches_the_map"] for r in rows), "of them match the map too")
if part == "best":                             # the best case for a kept halo, and the nearest miss with lighter or wider gas, on the same yardstick
    import per_galaxy as PG
    src = open(HERE + "/real_galaxies.py").read().split("\nres = {")[0]
    RG = {"__file__": HERE + "/real_galaxies.py", "__name__": "rg"}; exec(compile(src, "real_galaxies.py", "exec"), RG)
    w = RG["w"].copy(); H = {}
    for name, count, ww in (("listed", "listed", w), ("with the faint tail", "all", np.ones_like(w))): RG["w"] = ww; H[name] = RG["build"](count, 2.0)[0]
    def show(tag, k):
        h, g = RG["hump"](k, P["sub_gal"], P["sub_gas"]), RG["hump"](k, P["main_gal"], P["main_gas"]); r = report(tag, k, PG.XX, PG.YY)
        r["humps"] = [round(h[2] / h[3], 2), round(g[2] / g[3], 2)]; print("   humps galaxies/gas, small and big", r["humps"], flush=True)
    vis, _ = PG.lens_of_gas(gas, stars)
    for core in (30.0, 60.0, 100.0):
        gb, _s, _ = B.build(rc_bullet=core)
        moved = [(P["main_gal"],) + tuple(gb[0][1:]), (P["sub_gal"],) + tuple(gb[1][1:])]
        kept = PG.lens_of_gas(moved, [])[1]
        for name in H: show(f"every galaxy ({name}) and each gas cloud's halo kept with the galaxies, core {core:.0f}", vis + H[name] + kept)
    for core in (30.0, 60.0, 100.0):
        gb, sb, _ = B.build(rc_bullet=core)
        for fg in (0.9, 1.0):
            v, _ = PG.lens_of_gas([(c, m * fg, p, l) for c, m, p, l in gb], sb)
            for name in H: show(f"every galaxy ({name}), none for gas, gas x{fg}, core {core:.0f}", v + H[name])
if part == "pulls":                            # how hard the unseen part pulls near each cluster's brightest galaxy, in a0
    R_, *_ = B.run(gas, stars, "control", maps=True, cases=("control",)); hm = R_["control_halos_Msun"]
    lens = {"fitted to Clowe's strengths": [(hm[0], B.Iso(40.0, 1500.0)), (hm[1], B.Iso(40.0, 800.0))],
            "fitted to Bradac's table": [(10 ** 15.03, B.Iso(10 ** 1.73, 1500.0)), (10 ** 14.58, B.Iso(10 ** 1.62, 800.0))]}
    ms = [(m, p) for c, m, p, l in stars if l == "main stars"]; ss = [(m, p) for c, m, p, l in stars if l == "sub stars"]
    M1 = gas[0][1] * gas[0][2].menc(1000.0); pb = B.Beta(278.0, 0.803, 2620.0)
    lens["kept halo, AVE's rule"] = [(1.0, rule_halo([(M1 / pb.menc(1000.0), pb)] + ms)), (1.0, rule_halo([(gas[1][1], B.Plummer(60.0))] + ss))]
    for tag, L in lens.items():
        for (m, p), who in zip(L, ("big", "small")):
            q = {r: round(G * m * float(p.menc(r)) / r ** 2 / A0, 2) for r in (40, 80, 150, 250)}
            rows.append(dict(case=tag, cluster=who, pull_in_a0_by_kpc=q)); print(f"{tag:30s} {who:6s}", q)
json.dump(rows, open(f"{OUT}/map_check_{part}.json", "w"), indent=0)
