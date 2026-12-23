"""Table for the law of the contact's delay: lines L1, L2, L3, L5 of the test note. Arithmetic only.
Usage: delay_table.py <out json>"""
import json, sys
from math import sqrt, pi
f = (1 / 100) / (99 / 100)                       # standing overlap over the spacing (L2)
R = [("1", "Rigid balls and springs", 2.0, 2.0), ("2", "Pressed elastic balls", 2 - 1 / (2 * f), 0.0),
     ("3", "Wave on each sphere's surface", -1.0, 1.0), ("4", "Field in the gaps", -1.0, 1.0),
     ("5", "Link carrying a fixed force, fixed action", 1.0, -1.0), ("6", "Fixed energy level, fixed action", 0.0, 0.0),
     ("7", "Fixed pressure, fixed action", 3.0, -3.0), ("8", "Fixed force, ball mass", 1.0, 2.0)]
rows = []
for n, name, ek, er in R:
    if ek == 0:
        rows.append({"n": n, "name": name, "e_kappa": ek, "e_rho": er, "no_weight": True, "passes": False}); continue
    A = (ek + er) / (2 * ek); C = (ek - er) / (2 * ek); L = (1 + (ek - er) / 2) / (2 * ek)
    rows.append({"n": n, "name": name, "e_kappa": ek, "e_rho": er, "closing_per_U": 1 / ek, "alpha_shift_per_U": A, "clock_slowing_per_U": C,
                 "light_slowing_per_2U": L, "no_weight": False, "passes": bool(abs(A) < 1e-3 and abs(C - 1) < 1e-3 and abs(L - 1) < 1e-3)})
passed = [r["n"] for r in rows if r["passes"]]
if passed == ["5"]: v = "ONLY A FIXED FORCE ON EACH CONTACT, WITH A FIXED ACTION, GIVES THE MEASURED SLOWING; EVERY OTHER READING ON THE LIST FAILS"
elif not passed: v = "NO READING ON THE LIST GIVES THE MEASURED SLOWING"
else: v = "OTHER READINGS PASS: " + ", ".join(passed)
# L5 (reported): force = kappa/d with the branch's bookkeeping kappa = hbar c/(16 sqrt2 pi alpha d)
hbar = 1.054571817e-34; c = 299792458.0; G = 6.67430e-11; ainv = 137.035999177; me = 9.1093837139e-31
num = ainv / (16 * sqrt(2) * pi); lnode = hbar / (me * c); T = me * c * c / lnode; lP = sqrt(hbar * G / c ** 3)
F = lambda d: num * hbar * c / d ** 2
out = {"rows": rows, "passed": passed, "verdict": v, "overlap_over_spacing": f,
       "L5": {"pure_number": num, "force_at_5e-28_m_N": F(5e-28), "planck_length_m": lP, "force_at_planck_length_N": F(lP), "c4_over_G_N": c ** 4 / G,
              "corpus_tension_N": T, "electron_length_m": lnode, "spacing_for_corpus_tension_m": sqrt(num * hbar * c / T), "that_over_electron_length": sqrt(num * hbar * c / T) / lnode},
       "measured": {"gamma_minus_1": [2.1e-5, 2.3e-5], "redshift_deviation": [0.19e-5, 2.48e-5], "alpha_shift_per_U": [14e-9, 11e-9]}}
json.dump(out, open(sys.argv[1], "w"), indent=1)
for r in rows: print(r)
print(out["L5"]); print("VERDICT", v)
