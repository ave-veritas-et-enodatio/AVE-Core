#!/usr/bin/env python3
"""How far does the verdict of bullet_check.py lean on the choices made there? And three side checks:
the July script's own masses, slicing one cluster into many bodies, and the holes in the manuscript figure."""
import json, sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import bullet_check as B

out = {}
def short(r):
    return {c: {"main": (r[c]["kappa_100kpc"]["main_gal"], r[c]["peak_main"] and (r[c]["peak_main"]["to_galaxies_kpc"], r[c]["peak_main"]["to_gas_kpc"])),
                "sub": (r[c]["kappa_100kpc"]["sub_gal"], r[c]["peak_sub"] and (r[c]["peak_sub"]["to_galaxies_kpc"], r[c]["peak_sub"]["to_gas_kpc"])),
                "P": r[c]["P_place"], "S": r[c]["S_strength"]} for c in ("newton", "all", "all_4", "stars")}
cases = ("newton", "all", "all_4", "stars")

def go(name, gas, stars, sigma_c=3.1e9):
    B.SIGMA_C = sigma_c
    r, *_ = B.run(gas, stars, name, cases=cases + ("control",))
    B.SIGMA_C = 3.1e9
    out[name] = short(r)

def scale(L, f): return [(c, m * f, p, n) for c, m, p, n in L]

g0, s0, _ = B.build()
go("as in bullet_check", g0, s0)
for rb in (30.0, 100.0):
    g, s, _ = B.build(rc_bullet=rb); go(f"bullet gas core {rb:.0f} kpc", g, s)
g, s, _ = B.build(rc_ext=(450.0, 400.0)); go("stars spread twice as wide", g, s)
out["stars spread twice as wide: totals"] = [m for _, m, _, _ in s]
go("stars x1.5 (mass to light 3)", g0, scale(s0, 1.5))
go("stars x0.25 (mass to light 0.5)", g0, scale(s0, 0.25))
go("Sigma_c 2.84e9 (sources at redshift 1)", g0, s0, 2.84e9)
go("gas x0.9", scale(g0, 0.9), s0)
go("gas x0.7", scale(g0, 0.7), s0)
go("gas x0.3", scale(g0, 0.3), s0)
go("gas x0.1", scale(g0, 0.1), s0)

# --- the July script's own masses and cores, through this pipeline
P = B.Plummer
mg = [(B.POS["main_gas"], 5 * 0.11 * 2.5e14, P(300.0), "main gas"), (B.POS["sub_gas"], 5 * 0.11 * 2.0e14, P(80.0), "sub gas")]
ms = [(B.POS["main_gal"], 0.11 * 2.5e14, P(50.0), "main stars"), (B.POS["sub_gal"], 0.11 * 2.0e14, P(50.0), "sub stars")]
go("July script's masses", mg, ms)
out["July masses inside the four 100 kpc circles, 1e12 Msun"] = {
    s: {"gas": round(sum(B.aperture_kappa("newton", [q], [], [], B.POS[s])[1] for q in mg) / 1e12, 1),
        "gas measured": B.T2[s][2],
        "stars": round(sum(B.aperture_kappa("newton", [q], [], [], B.POS[s])[1] for q in ms) / 1e12, 2),
        "stars measured": B.T2[s][4]} for s in B.SPOTS}

# --- one body or many: the extra pull at 1 Mpc from 1e14 Msun
def extra(M, r):
    y = B.G * M / r ** 2 / B.A0
    return 0.0 if y >= 1 else np.sqrt(y) * np.sqrt(1 - y * y)
out["extra pull at 1000 kpc, 1e14 Msun, in a0"] = {f"{n} bodies": round(float(n * extra(1e14 / n, 1000.0)), 3) for n in (1, 2, 10, 100, 1000)}

# --- the holes in the manuscript figure: gN = a0 at
out["edge of the hole, kpc"] = {"1e14": round(float(np.sqrt(B.G * 1e14 / B.A0)), 1), "1e13": round(float(np.sqrt(B.G * 1e13 / B.A0)), 1)}

# --- the 100 kpc sphere of measured matter: gN/a0
for s in B.SPOTS:
    XX = np.array([B.POS[s][0] + 100.0]); YY = np.array([B.POS[s][1]])
print(json.dumps(out, indent=1))
json.dump(out, open((sys.argv[1] if len(sys.argv) > 1 else ".") + "/sensitivity.json", "w"), indent=1)
