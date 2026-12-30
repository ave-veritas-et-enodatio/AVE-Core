#!/usr/bin/env python3
"""
Fifth round, 2026-12-30, after the second reading by the independent check
(/mnt/project-files/independent-audit/bullet-cluster-2026-12-30/readers/settle/). Its two readers named nine
places where the page said more than was shown. Each is run again here with my own lines.

  kept     the halo kept from before the collision, held against the three lines of the first round
           (P place, S strength, L left over; see bullet_check.py) and not only against the published map
  edge     a kept halo of the small cluster that pulls at the rule's ceiling (0.62 a0) and then stops at an edge
  stars    20 to 40 times the usual star weight against P, S, L
  dim      gas that dims the lens, with the two galaxy counts the page now uses (listed; listed and the faint tail)
  cores    my fitted lens with tighter cores, against the published map
  pull     the largest ordinary pull for other cores of the stars, and of the gas alone
  energy   what falling together sets free when both halos end at their usual edge (200 times the mean density needed)
  strain   the price of the strain that makes the small cluster's lens, by Newton's field formula and by AVE-Core's own
           (u = (c^4 / 7G) |grad e|^2 / 2 with e = 7 G M / c^2 r, src/ave/gravity/backreaction.py), beside what the
           visible matter of that cluster can set free by falling together inside the same pull
  loop     a lossless loop that flew along and had held the pull of the gas: it can keep no more than that ordinary pull
  hotgas   hot gas that weakens the halos' pull (counter_cases.py, part 3) with the faint tail only
  bigsize  the big cluster's regions: the map's table prints 125 x 250 kpc beside 0.47 x 0.59 arcminutes, and 0.59
           arcminutes are 156 kpc. Galaxies over gas for both sizes
Usage: last_checks.py OUT part
"""
import json, sys
import numpy as np
HERE = __file__.rsplit("/", 1)[0]
sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bullet_check as B
OUT, part = sys.argv[1], sys.argv[2]
P, G, A0, SC = B.POS, B.G, B.A0, B.SIGMA_C
D = 7.5
xs, ys = np.arange(-1150, 951, D), np.arange(-800, 751, D)
XX, YY = np.meshgrid(xs, ys)
rows = []

def ell(k, c, a, b, X=None, Y=None):
    X, Y = (XX, YY) if X is None else (X, Y)
    return float(k[((X - c[0]) / a) ** 2 + ((Y - c[1]) / b) ** 2 < 1].mean())

def judge(tag, k):
    """the three lines of the first round, the two humps, and galaxies over gas in equal regions"""
    kb, ks = ell(k, P["main_gal"], 100, 100), ell(k, P["sub_gal"], 100, 100); m = B.smooth(k, D, 60.0)
    near = lambda s: float(m[np.hypot(XX - P[s][0], YY - P[s][1]) < 60].max()); d = {}
    for n, a, b in (("small", "sub_gal", "sub_gas"), ("big", "main_gal", "main_gas")):
        p = B.peak_near(m, xs, ys, P[a], P[b])
        d[n] = [round(float(np.hypot(p[0] - P[a][0], p[1] - P[a][1]))), round(float(np.hypot(p[0] - P[b][0], p[1] - P[b][1]))), round(near(a) / near(b), 2)]
    lo = B.leftover(k, xs, ys)
    r = dict(case=tag, big=round(kb, 3), small=round(ks, 3), peak_to_galaxies_to_gas_and_hump_ratio=d,
             P=bool(all(q[0] < q[1] for q in d.values())), S=bool(abs(kb - .36) <= .12 and abs(ks - .20) <= .10),
             L=bool(all(abs(lo[s] - B.T2[s][6]) <= 2 * B.T2[s][7] for s in lo)),
             small_gal_over_gas=round(ell(k, P["sub_gal"], 80, 80) / ell(k, P["sub_gas"], 80, 80), 2),
             big_gal_over_gas=round(ell(k, P["main_gal"], 125, 250) / ell(k, P["main_gas"], 125, 250), 2),
             small_within_250=round(ell(k, P["sub_gal"], 250, 250) * np.pi * SC * 62500 / 1e13, 1))
    rows.append(r); print(f'{tag:58s} k {kb:.3f} {ks:.3f} peaks {d} {"P" if r["P"] else "-"}{"S" if r["S"] else "-"}{"L" if r["L"] else "-"} galaxies/gas {r["small_gal_over_gas"]:.2f} {r["big_gal_over_gas"]:.2f} 250 kpc {r["small_within_250"]}', flush=True)
    return r

class Tab:
    def __init__(s, r, m): s.r, s.m = r, m
    def menc(s, r): return np.interp(r, s.r, s.m)
rr = np.concatenate([[0.0], np.logspace(-1, np.log10(6000), 3000)]); r_ = np.maximum(rr, 1e-9)
def rule_halo(lumps):
    M = sum(m * p.menc(rr) for m, p in lumps); y = G * M / r_ ** 2 / A0
    return Tab(rr, np.maximum.accumulate(np.sqrt(np.maximum(y, 0)) * np.sqrt(np.clip(1 - y * y, 0, 1)) * A0 * r_ ** 2 / G))
newton = lambda L: B.kappa_map("newton", L, [], [], xs, ys)

gas, stars, _ = B.build()
ms = [(m, p) for c, m, p, l in stars if l == "main stars"]; ss = [(m, p) for c, m, p, l in stars if l == "sub stars"]
M1 = gas[0][1] * gas[0][2].menc(1000.0)
def big_before(rc):
    p = B.Beta(rc, 0.803 if rc == 278.0 else 0.65, 2620.0); return [(M1 / p.menc(1000.0), p)] + ms

if part == "kept":
    vis = newton(B.strip(gas + stars)); big = {rc: newton([(P["main_gal"], 1.0, rule_halo(big_before(rc)))]) for rc in (278.0, 150.0)}
    for rc in big:
        for core in (30.0, 60.0, 100.0):         # today's bullet, tight inside, plus gas it lost on the way
            g2, s2, _ = B.build(rc_bullet=core)
            for env in (0.0, 1.7e13, 3e13):
                L = [(g2[1][1], B.Plummer(core))] + ss + ([(env, B.Beta(120.0, 0.65, 1200.0))] if env else [])
                judge(f"kept, big core {rc:.0f}, bullet core {core:.0f} inside, lost {env:.1e}", newton(B.strip(g2 + s2)) + big[rc] + newton([(P["sub_gal"], 1.0, rule_halo(L))]))
        for core in (60.0, 120.0):               # all of its earlier gas as one lump
            for m in (gas[1][1], gas[1][1] + 1.7e13, gas[1][1] + 3e13):
                judge(f"kept, big core {rc:.0f}, one lump of core {core:.0f}, {m:.1e}", vis + big[rc] + newton([(P["sub_gal"], 1.0, rule_halo([(m, B.Plummer(core))] + ss))]))
    print(len(rows), "settings:", sum(r["P"] and r["S"] and r["L"] for r in rows), "hold all three lines,", sum(r["P"] for r in rows), "the place;",
          "galaxies over gas", min(r["small_gal_over_gas"] for r in rows), "to", max(r["small_gal_over_gas"] for r in rows), "; hump ratio", min(r["peak_to_galaxies_to_gas_and_hump_ratio"]["small"][2] for r in rows), "to", max(r["peak_to_galaxies_to_gas_and_hump_ratio"]["small"][2] for r in rows))
if part == "edge":
    base = newton(B.strip(gas + stars)) + newton([(P["main_gal"], 1.0, rule_halo(big_before(150.0)))])
    for Mb in (3e12, 7e12, 1e13, 2e13, 3e13):
        pull = np.minimum(.62 * A0, np.sqrt(G * Mb * A0) / r_); judge(f"ceiling out to where {Mb:.0e} suns reach it, then 1/r", base + newton([(P["sub_gal"], 1.0, Tab(rr, pull * r_ ** 2 / G))]))
    for e in (80.0, 120.0, 140.0, 160.0, 180.0, 200.0, 250.0, 300.0):
        q = np.minimum(rr, e); judge(f"ceiling, and an edge at {e:.0f} kpc", base + newton([(P["sub_gal"], 1.0, Tab(rr, .62 * A0 * q ** 2 / G))]))
if part == "stars":
    for f in (8, 20, 25, 30, 35, 40):
        judge(f"all visible matter, stars x{f}", B.kappa_map("all", gas, [(c, m * f, p, l) for c, m, p, l in stars], [], xs, ys))
if part == "dim":
    import per_galaxy as PG
    src = open(HERE + "/real_galaxies.py").read().split("\nres = {")[0]
    RG = {"__file__": HERE + "/real_galaxies.py", "__name__": "rg"}; exec(compile(src, "real_galaxies.py", "exec"), RG)
    vis, _g = PG.lens_of_gas(gas, stars); col = np.maximum(PG.lens_of_gas(gas, [])[0] * SC * np.pi * 1e4 / 1e12, 0); w = RG["w"].copy()
    for name, count, ww in (("listed", "listed", w), ("listed and the faint tail", "all", np.ones_like(w))):
        RG["w"] = ww; H = RG["build"](count, 2.0)[0]; t = n = both = 0
        for q in (1, 2, 4, 8):
            for Nc in (1, 2, 3, 4, 5, 6, 8):
                k = vis + H / (1 + (col / Nc) ** q); t += 1
                a, b = RG["hump"](k, P["sub_gal"], P["sub_gas"]), RG["hump"](k, P["main_gal"], P["main_gas"]); kb, ks = PG.circ(k, P["main_gal"]), PG.circ(k, P["sub_gal"])
                if a[0] < a[1] and b[0] < b[1] and abs(kb - .36) <= .12 and abs(ks - .20) <= .10:
                    n += 1; e = lambda s, x, y: ell(k, P[s], x, y, PG.XX, PG.YY)
                    s_, b_ = e("sub_gal", 80, 80) / e("sub_gas", 80, 80), e("main_gal", 125, 250) / e("main_gas", 125, 250); ok = abs(s_ - 2.05) <= .44 and abs(b_ - 1.51) <= .24; both += ok
                    rows.append(dict(count=name, p=q, N_c=Nc, big=round(kb, 3), small=round(ks, 3), small_gal_over_gas=round(s_, 2), big_gal_over_gas=round(b_, 2), small_within_250=round(e("sub_gal", 250, 250) * np.pi * SC * 62500 / 1e13, 1), ratios_match=bool(ok)))
                    print(rows[-1], flush=True)
        print(f"{name}: {n} of {t} settings pass place and strength, {both} match both ratios of the map")
if part == "cores":
    vis = newton(B.strip(gas + stars)); g2 = lambda k: np.array([ell(k, P["main_gal"], 100, 100), ell(k, P["sub_gal"], 100, 100)])
    for cb, cs in ((40, 40), (40, 20), (40, 10), (40, 5), (20, 20), (80, 80)):
        a, b = newton([(P["main_gal"], 1e14, B.Iso(cb, 1500.0))]), newton([(P["sub_gal"], 1e14, B.Iso(cs, 800.0))])
        h = np.linalg.solve(np.array([g2(a), g2(b)]).T, np.array([.36, .20]) - g2(vis)); judge(f"fitted to Clowe's strengths, cores {cb} and {cs} kpc", vis + h[0] * a + h[1] * b)
if part == "pull":
    X, Y = np.meshgrid(np.arange(-1150, 951, 4.0), np.arange(-800, 751, 4.0))
    def largest(L):
        f = [sum(c) for c in zip(*B.field(B.strip(L), X, Y, np.zeros_like(X)))]; y = np.hypot(f[0], f[1]) / A0; j = y.argmax()
        d = {s: round(float(np.hypot(X.ravel()[j] - P[s][0], Y.ravel()[j] - P[s][1]))) for s in P}; s = min(d, key=d.get); return round(float(y.max()), 2), f"{d[s]} kpc from {s}"
    for rs in (10.0, 20.0, 30.0):
        for core in (30.0, 40.0, 60.0, 100.0):
            g_, s_, _ = B.build(rc_bullet=core, rc_star=rs); a, b = largest(g_ + s_), largest(g_)
            rows.append(dict(star_core=rs, bullet_core=core, all_matter=a, gas_alone=b)); print(f"star core {rs:.0f}, bullet core {core:.0f}: all visible matter {a}, gas alone {b}", flush=True)
MS, KP, c = 1.98841e30, 3.0856776e19, 2.99792458e8
if part == "energy":
    H2 = (70e3 / 3.0856776e22) ** 2 * (.3 * 1.296 ** 3 + .7); rho = 3 * H2 / (8 * np.pi * 6.6743e-11)
    r200 = lambda M: (3 * M * MS / (800 * np.pi * rho)) ** (1 / 3) / KP
    def enc(kind, M, a, edge):                   # enclosed weight; kind iso (core a) or nfw (concentration a)
        if kind == "iso": h = B.Iso(a, edge); return lambda x: M * h.menc(x)
        f = lambda t: np.log(1 + t) - t / (1 + t); return lambda x: M * f(np.minimum(x, edge) * a / r200(M)) / f(edge * a / r200(M))
    def U(m1, m2, e2, d):
        x = np.concatenate([[1e-2], np.geomspace(.1, 3e4, 8000)]); g = G * m1(x) / x ** 2; I = np.concatenate([[0], np.cumsum(.5 * (g[1:] + g[:-1]) * np.diff(x))]); phi = -(I[-1] - I) - G * m1(x[-1]) / x[-1]
        q = np.linspace(0, e2, 1201); dm = np.diff(m2(np.maximum(q, 1e-6))); q = .5 * (q[1:] + q[:-1]); mu, w = np.polynomial.legendre.leggauss(48)
        s = np.sqrt(np.maximum(q[:, None] ** 2 + d * d + 2 * q[:, None] * d * mu, 1e-4)); return (dm * (np.interp(s, x, phi) * w).sum(1) / 2).sum() * MS * 1e6 / 1e57
    a, b = 1.51e15, 1.49e14; print(f"usual edges {r200(a):.0f} and {r200(b):.0f} kpc")
    for kind, ca, cb in (("iso", 100, 60), ("iso", 40, 40), ("nfw", 2, 4), ("nfw", 3, 6), ("nfw", 4, 5), ("nfw", 6, 8)):
        m1, m2 = enc(kind, a, ca, r200(a)), enc(kind, b, cb, r200(b)); u0, u1 = U(m1, m2, r200(b), 0.0), U(m1, m2, r200(b), 720.0)
        rows.append(dict(shape=f"{kind} {ca} {cb}", freed=round(-u0, 2), climb=round(u1 - u0, 2))); print(rows[-1], flush=True)
if part == "strain":
    h = B.Iso(40.0, 800.0); vis = (gas[1][1], B.Plummer(60.0)); r = np.linspace(.5, 800.0, 6000)
    proj = B.aperture_kappa("newton", [((0.0, 0.0), 1e14, h, "x")], [], [], (0.0, 0.0), R=250.0)[1]
    for name, W in (("James Webb, 8.7e13 suns within 250 kpc", 8.7e13), ("Bradac, 23e13", 23e13)):
        f = W / proj; g = G * 1e14 * f * h.menc(r) / r ** 2 * B.ACC; dV = 4 * np.pi * (r * KP) ** 2 * (r[1] - r[0]) * KP
        new = np.cumsum(g ** 2 / (8 * np.pi * 6.6743e-11) * dV); own = np.cumsum(.5 * c ** 4 / (7 * 6.6743e-11) * (7 * g / c ** 2) ** 2 * dV); at = lambda q, R: float(np.interp(R, r, q))
        print(f"{name}: Newton's formula {at(new, 250):.1e} J within 250 kpc, {new[-1]:.1e} within 800; AVE-Core's as written {at(own, 250):.1e} and {own[-1]:.1e}, {own[-1] / new[-1]:.0f} times; with the 4 pi of its source law taken out {own[-1] / new[-1] / (4 * np.pi):.1f} times, {at(own, 250) / (4 * np.pi):.1e} and {own[-1] / (4 * np.pi):.1e}")
        # what the small cluster's visible matter sets free when it falls from R0 to where it is, inside the full pull of this lens (an upper value: the pull is there from the start)
        phi = lambda x: np.interp(x, r, np.cumsum(g * (r[1] - r[0]) * KP))
        for R0 in (800.0,):
            for tag, L in (("gas and stars now", [vis] + ss), ("with 1.7e13 suns of lost gas", [vis] + ss + [(1.7e13, B.Beta(120.0, .65, 1200.0))]), ("with 3e13", [vis] + ss + [(3e13, B.Beta(120.0, .65, 1200.0))])):
                E = 0.0; M = 0.0
                for m, p in L:
                    q = np.linspace(.5, 800.0, 3000); dm = m * np.gradient(p.menc(q), q) * (q[1] - q[0]); E += (dm * (phi(R0) - phi(q))).sum() * MS; M += dm.sum()
                rows.append(dict(lens=name, matter=tag, suns=float(f"{M:.2e}"), freed_J=float(f"{E:.2e}"))); print(f"   {tag}: {M:.1e} suns falling in from {R0:.0f} kpc set free at most {E:.1e} J")
if part == "loop":
    vis = newton(B.strip(gas + stars))
    for rc in (278.0, 150.0):
        for env in (0.0, 1.7e13, 3e13):          # the gas as it lay on the galaxies before, by its ordinary pull only
            old = [(P["main_gal"],) + big_before(rc)[0], (P["sub_gal"], gas[1][1], B.Plummer(60.0))] + ([(P["sub_gal"], env, B.Beta(120.0, 0.65, 1200.0))] if env else [])
            judge(f"kept: the gas's ordinary pull only, big core {rc:.0f}, lost {env:.1e}", vis + newton(old))
if part == "hotgas":
    src = open(HERE + "/counter_cases.py").read(); a, b, c_, d = src.index('print("1 near"'), src.index('print("3 plasma")'), src.index('halo = {c: RG["build"]'), src.index('print("4 braking")')
    CC = {"__file__": HERE + "/counter_cases.py", "__name__": "cc"}; argv, sys.argv = sys.argv, ["counter_cases.py", OUT]
    exec(compile(src[:c_], "counter_cases.py", "exec"), CC); CC["RG"]["w"][:] = 1.0; CC["halo"] = {"all": CC["RG"]["build"]("all", 2.0)[0]}
    exec(compile(src[b:d], "counter_cases.py", "exec"), CC); rows = [r for r in CC["rows"] if "ratio" in r]; sys.argv = argv
    print("listed and the faint tail:", sum(r["S"] for r in rows), "of", len(rows), "settings have the strength,", sum(r["P"] for r in rows), "the place; hump ratio at the small cluster", min(r["ratio"] for r in rows), "to", max(r["ratio"] for r in rows))
if part == "bigsize":
    import per_galaxy as PG
    src = open(HERE + "/real_galaxies.py").read().split("\nres = {")[0]
    RG = {"__file__": HERE + "/real_galaxies.py", "__name__": "rg"}; exec(compile(src, "real_galaxies.py", "exec"), RG)
    vis, gh = PG.lens_of_gas(gas, stars); H = {"listed": RG["build"]("listed", 2.0)[0]}; RG["w"][:] = 1.0; H["with the faint tail"] = RG["build"]("all", 2.0)[0]
    M = {c: (B.kappa_map(c, gas, stars, [], xs, ys), XX, YY) for c in ("newton", "all", "all_4", "stars")}
    M.update({f"every galaxy ({n}), none for the gas": (vis + h, PG.XX, PG.YY) for n, h in H.items()}); M.update({f"every galaxy ({n}) and gas cloud": (vis + h + gh, PG.XX, PG.YY) for n, h in H.items()})
    for n, (k, X, Y) in M.items():
        q = [round(ell(k, P["main_gal"], 125, b, X, Y) / ell(k, P["main_gas"], 125, b, X, Y), 2) for b in (250, 156)]; rows.append(dict(case=n, big_125x250=q[0], big_125x156=q[1])); print(f"{n:52s} {q}", flush=True)
json.dump(rows, open(f"{OUT}/last_checks_{part}.json", "w"), indent=0)
