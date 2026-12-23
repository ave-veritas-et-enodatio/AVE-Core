"""Write the result note of the level step from the stored outputs.

Usage: level_mknote.py <prereg> <out> <prereg_commit> <repo root> <folder holding level_tests.json and level_extra.json>
"""
import sys, os, re, json, math
pre, outp, pc, root, jf = sys.argv[1:6]
J = json.load(open(os.path.join(jf, "level_tests.json"))); X = json.load(open(os.path.join(jf, "level_extra.json")))
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def sci(v, n=2):
    if v == 0: return "0"
    e = int(math.floor(math.log10(abs(v)))); m = v / 10 ** e
    if round(abs(m), n) >= 10: m /= 10; e += 1
    return f"{m:.{n}f}e{e}"
def big(v): return f"{v:,.0f}"
fro = []
for l in open(os.path.join(root, pre), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fro.append((m.group(1), m.group(2)))
FR = {k: f'- Frozen ({k}): "{v}"' for k, v in fro}; assert len(FR) == 12
LG = 'manuscript/ave-kb/vol3/cosmology/ch04-generative-cosmology/lattice-genesis-hubble-tension.md'
PH = 'manuscript/ave-kb/vol3/cosmology/ch04-generative-cosmology/phantom-energy-equation-of-state.md'
FD = 'manuscript/ave-kb/common/full-derivation-chain.md'
MC = 'manuscript/ave-kb/common/mathematical-closure.md'
CO = 'src/ave/core/constants.py'
DR = 'research/2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md'
SR = 'research/2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md'
cites = [(LG, "metric expansion is modelled as the discrete, real-time **crystallisation** of new"),
         (LG, "the underlying hardware generation rate asymptotes to this geometric bound"),
         (LG, "| Planck 2018 (CMB) | $67.4 \\pm 0.5$ | Early universe | $+2.9\\%$ |"),
         (PH, "guarantees a stable **Phantom Energy** state ($w < -1$)"),
         (FD, "(Planck 2018: $67.4 \\pm 0.5$, SH0ES: $73.0 \\pm 1.0$---the AVE"),
         (MC, "one identity in (G, H_∞), not two independent predictions"),
         (CO, "# Input 3: The Machian boundary"),
         (DR, "| 7 | Fixed pressure, fixed action | an action; a pressure | 3 | -3 | 0.333 | 0 | 1 | 0.667 | Impedance and clocks right; light two thirds |"),
         (DR, "| Light slowed near the Sun (Bertotti, Iess and Tortora 2003, Cassini) | $\\gamma = 1 + (2.1 \\pm 2.3)\\times10^{-5}$, so the slowing per 2U is 1 within about 1 part in 100,000 | 1 |"),
         (SR, "**What the net does resist is turning, and only turning** (added after). With the sphere")]
src = []; last = None
for f, exc in cites:
    n = find(f, exc); q = exc.replace('"', '\\"')
    src.append(f'- same file :{n}: "{q}"' if f == last else f'- `{f}`:{n}: "{q}"'); last = f
src = "\n".join(src)

A1, A2, A3, A4, R = J["A1"], J["A2"], J["A3"], J["A4"], J["rates"]
f, l = R["H0_fit"], R["H0_ladder"]
assert A1["holds"] and A2["holds"] and not A4["holds"] and not f["B1"]["passes"]
def a2rows(k):
    return "\n".join(f"| {k} | {r['x']:g} | {r['B11']:.6f} | {r['B44']:.6f} | {r['B12']:.6f} | {r['K_waves']:.6f} | {r['K_energy']:.6f} |" for r in A2[k])
def a3row(k):
    return " | ".join(f"{r['failing']:,} of {r['wave_vectors']:,} (smallest {sci(r['smallest'])})" for r in A3[k])
T = {
 "A1spring": f"{A1['spring']['rows'][0]['d']:.7f}", "A1lj": f"{A1['12-6']['rows'][0]['d']:.7f}", "A1cube": f"{A1['cube']['rows'][0]['d']:.7f}",
 "A1xs": f"{A1['spring']['rows'][0]['slope_x']:.2f}, {A1['12-6']['rows'][0]['slope_x']:.1f} and {A1['cube']['rows'][0]['slope_x']:.2f}",
 "A1spread": sci(max(A1[k]['spread_minimiser'] for k in ('spring', '12-6', 'cube')), 1), "A1gap": sci(max(A1[k]['rel_gap'] for k in ('spring', '12-6', 'cube')), 1),
 "A2max": sci(A2["max_abs_diff"], 1), "A2srs": a2rows("srs"), "A2fcc": a2rows("fcc"), "A3srs": a3row("srs"), "A3fcc": a3row("fcc"),
 "glarge": f"{A4['largest_gamma_for_x_above_2']:.4f}", "xlo": sci(A4["slope_allowed"][0], 1), "xhi": sci(A4["slope_allowed"][1], 1),
 "turn": f"{A4['fixed_pull_scan']['-0.5']['turning_points'][0]:.3f}",
 "Hf": sci(f["H_per_yr"]), "Hl": sci(l["H_per_yr"]), "q1": f"{f['one_plus_q']:.4f}", "gb": sci(f["B1"]["bound"]),
 "B1f": sci(f["B1"]["rate"]), "B1l": sci(l["B1"]["rate"]), "B1of": big(f["B1"]["over"]), "B1ol": big(l["B1"]["over"]),
 "B2of": big(f["B2"]["over"]), "B2ol": big(l["B2"]["over"]),
 "U": sci(f["B3"]["U"]), "need": sci(f["B3"]["needed"]), "avf": sci(f["B3"]["available"]), "avl": sci(l["B3"]["available"]), "B3of": sci(f["B3"]["over"], 1), "B3ol": sci(l["B3"]["over"], 1),
 "setf": sci(f["B4"]["settle"]), "B4of": sci(f["B4"]["over"], 1), "B4ol": sci(l["B4"]["over"], 1),
 "B5": big(R["B5"]["ratio"]), "Or": sci(R["B5"]["Or"]), "OL": f"{R['B5']['OL']:.3f}",
 "CGf": sci(f["C1"]["G_bound_over_H"], 1), "CAf": sci(f["C1"]["alpha_bound_over_H"], 1), "ab": sci(abs(J["MEAS"]["adot"][0]) + 2 * J["MEAS"]["adot"][1], 1),
 "stf": f"{f['H_steady']:.1f}", "stl": f"{l['H_steady']:.1f}", "cof": f"{(f['corpus_over_steady'] - 1) * 100:.0f}", "col": f"{(l['corpus_over_steady'] - 1) * 100:.0f}",
 "ud": sci(f["u_dark"]), "udl": sci(l["u_dark"]), "ucmb": sci(R["R1b"]["u_cmb"]), "Fg": sci(R["R1b"]["pull_N"]),
 "sg": sci(R["R1b"]["stress_at_largest_grain"]), "sp": sci(R["R1b"]["stress_at_planck"]),
 "rdg": sci(R["R1b"]["stress_at_largest_grain"] / f["u_dark"], 1), "rdp": sci(R["R1b"]["stress_at_planck"] / f["u_dark"], 1),
 "rcg": sci(R["R1b"]["stress_at_largest_grain"] / R["R1b"]["u_cmb"], 1), "rcp": sci(R["R1b"]["stress_at_planck"] / R["R1b"]["u_cmb"], 1),
 "gm": sci(R["R1b"]["grain_that_would_match_dark"]), "hz": sci(R["R1b"]["horizon_c_over_H"]),
 "e0s": sci(X["srs"][0]["smallest"], 1), "e0v": f"{X['srs'][0]['speed_ratio'] * 100:.1f}", "e0ox": f"{X['srs'][0]['smallest_over_x']:.3f}", "e0b": f"{X['srs'][0]['B11_over_x']:.3f}",
 "FA1": FR["A1"], "FA2": FR["A2"], "FA3": FR["A3"], "FA4": FR["A4"], "FB1": FR["B1"], "FB2": FR["B2"], "FB3": FR["B3"], "FB4": FR["B4"], "FB5": FR["B5"], "FC1": FR["C1"], "FR1": FR["R1"], "FS1": FR["S1"],
 "PRE": pre, "PC": pc, "SRC": src,
}
body = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "level_note_template.txt"), encoding="utf-8").read()
for k, v in sorted(T.items(), key=lambda kv: -len(kv[0])):
    body = body.replace("<<" + k + ">>", v)
left = re.findall(r"<<[A-Za-z0-9]+>>", body); assert not left, left
open(outp, "w", encoding="utf-8").write(body)
print("written", outp, body.count("\n"), "lines")
