"""Figures from the stored outputs for line Q130: the largest grain at which a fast electron of known energy, going round in a nebula through every direction, keeps its energy, and at which light of known energy arrives whole.
Usage: ceiling.py <fast.json> <out json> <electron energy, eV> <light energy, eV>
Energies are written E = ck(1 + b (kd)^2) + m^2c^3/2k: b from fast.json. An electron sheds light if some share x of its momentum can leave with energy to spare; light parts if some share y can go to the electron."""
import sys, json, numpy as np
from scipy.optimize import minimize_scalar
f = json.load(open(sys.argv[1])); Ee, El = map(float, sys.argv[3:5]); hc, m = 1.973269804e-7, 510998.95; r = dict(electron_energy_eV=Ee, light_energy_eV=El); x = np.linspace(1e-4, 1 - 1e-4, 200001); y = np.linspace(1e-4, .5, 100001)
def shed(be, bl): g = ((be * (1 - (1 - x) ** 3) - bl * x ** 3) * (1 - x) / x).max(); return hc / Ee * (m / Ee) * np.sqrt(.5 / g) if g > 0 else None
def part(be, bl): g = ((bl - be * (y ** 3 + (1 - y) ** 3)) * y * (1 - y)).max(); return hc / El * (m / El) * np.sqrt(.5 / g) if g > 0 else None
for s, v in f.items():
    if not isinstance(v, dict) or "electron_term" not in v: continue
    e, l = v["electron_term"], f["light_term"]; r[s] = {n: dict(electron_keeps_its_energy_m=shed(max(e[n]), min(l[n])), light_arrives_whole_m=part(min(e[n]), max(l[n]))) for n in ("cube_axis", "face_diagonal", "port")}
json.dump(r, open(sys.argv[2], "w"), indent=1); print(json.dumps(r, indent=0))
