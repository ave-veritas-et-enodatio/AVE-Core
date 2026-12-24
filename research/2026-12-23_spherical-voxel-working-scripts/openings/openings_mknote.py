"""Fills the result note of the step on openings that fill, from the saved outputs.
Usage: openings_mknote.py <prereg> <template> <out> <prereg commit> <repo root> <openings_tests.json> <openings_extra.json> <clock>"""
import sys, re, os, json
prereg, template, outp, commit, root, tj, xj, clock = sys.argv[1:9]
t = json.load(open(tj)); x = json.load(open(xj)); B = t["Y5"]["blocks"]; ro = t["readouts"]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
def sci(v, n=1):
    m, e = (("%." + str(n) + "e") % abs(v)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
assert all(t["Y%d" % i]["holds"] for i in range(1, 8))
near = {n: min(p["separation"] for p in x[k] if p["held"]) if isinstance(x[k], list) else min(p["separation"] for p in x[k]["pairs"] if p["held"]) for n, k in (("srs", "srs_wide"), ("diamond", "diamond"), ("sc", "sc"))}
assert (round(near["srs"], 1), round(near["diamond"], 1), round(near["sc"], 1)) == (4.9, 2.3, 1.4) and not any(p["held"] for p in x["srs"]["pairs"])
for n in ("srs", "diamond", "sc"):
    assert not x[n]["push_ever_nought"] and x[n]["followed_to"] == 360 and max(b[1] for b in x[n]["unit_disturbed_comes_back"]) < 1e-6
    assert all((p["search_energy"] > 1e-6) == p["held"] for p in x[n]["pairs"])
big = dict(srs="srs 8", diamond="diamond 10", sc="sc 12"); small = dict(srs="srs 5", diamond="diamond 6", sc="sc 8")
assert all(abs(ro[n]["saving"][0] - ro[n]["saving"][1]) < 0.01 for n in big)
y1, y2, y3, y6, y7 = (t[k] for k in ("Y1", "Y2", "Y3", "Y6", "Y7"))
op = {n: y6["nets"][n]["one_opening"] for n in big}
verdict = dict(
 Y1="**Holds** (an identity). Largest differences %s for the sine, %s for $S$ as the cosine, %s for the law that levels off and %s for the capped one; the cap is 0.5 at $A=0.7071$." % (sci(y1["sine"]), sci(y1["S_is_cosine"]), sci(y1["levels_off"]), sci(y1["capped_law"])),
 Y2="**Holds** (textbook). The threshold with no push is %.4f. At $\\beta=2$ two states exist for pushes between %.1f and %.1f degrees; at $\\beta=4.60$ one state with no push, at 4.61 three (one empty, one over each way)." % (y2["threshold_no_push"], *y2["push_range_degrees"]["2.0"]),
 Y3="**Holds** (an identity on nets of this kind). Largest difference %s over six blocks. $\\beta$ is 1/2, 1 and 2." % sci(max(v["worst_difference"] for v in y3["blocks"].values())),
 Y4="**Holds** (counting). 120, 90 and 60 degrees to better than $10^{-6}$ under both laws.",
 Y5="**Holds; it was open.** Least curvature %.3f and %.3f on our net, %.3f and %.3f on diamond, %.3f and %.3f on simple cubic, for the smaller and larger block. A count of the curvatures by a second method finds none below 0.02." % tuple(B[k]["least_curvature"] for n in ("srs", "diamond", "sc") for k in (small[n], big[n])),
 Y6="**Holds; it was open.** On all three the search ends in the empty state. Taking one opening round while the rest follows costs %.2f, %.2f and %.2f at half a turn, the push needed is never nought on the way to a full turn, and so there is no resting place on it (*added after* beyond half a turn)." % tuple(op[n]["energy_at_half_turn"] for n in ("srs", "diamond", "sc")),
 Y7="**Holds.** Largest difference %s on the chain. At the electron's rate half the power is turned back at $S=%.2f\\times10^{-16}$; openings at $+1/2$ and $-1/2$ turn back %s and %s of it." % (sci(y7["worst"]), y7["S_for_half"] * 1e16, sci(y7["power_turned_back"]["0.5"]), sci(y7["power_turned_back"]["-0.5"])))
fz = []
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), verdict[m.group(1)]))
assert len(fz) == 7
nm = dict(srs="ours (srs)", diamond="diamond", sc="simple cubic"); rows = []
for n in ("srs", "diamond", "sc"):
    b = B[big[n]]; S = {"srs": "$-1/2$", "diamond": "0", "sc": "$+1/2$"}[n]; assert abs(b["own_stiffness"][0] - {"srs": -.5, "diamond": 0, "sc": .5}[n]) < 1e-6
    ea = ro["ours_law_a_from_the_exact_straight_value"] if n == "srs" else ro[n]["straight"] - ro[n]["saving"][1]; es = 15.43997 if n == "srs" else ro[n]["straight"]
    rows.append("| %s | %d | %.0f | %s | %.1f | %.3f | %.2f | %.2f |" % (nm[n], round(360 / b["own_degrees"][0]), b["own_degrees"][0], S, b["largest_other_degrees"], b["least_curvature"], es, ea))
V = "manuscript/vol_9_vacuum_datasheet/chapters/"; R = "research/"
WH = R + "2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md"; WT = "manuscript/ave-kb/common/wall-taxonomy.md"
groups = [("Sources 1, carried from the branch:", [(WH, "**Cell count RULED OUT. Sphere count ADMITTED.**"), (R + "2026-12-21_contact-pattern-medium-lock-and-mass_result.md", "| energy, $48^3$ and $96^3$ grids extrapolated | $15.43997\\,\\kappa$ |")]),
 ("Sources 2, the corpus:", [(V + "03_pin_port_configuration.tex", "at the topologically saturated core of any AVE-identified particle"), (V + "03a_device_circuit_models.tex", "confinement cage"),
   (V + "03a_device_circuit_models.tex", "Axiom~3 forces only $|\\Gamma| = 1$"), (WT, "There can still be a gradient toward the wall vs the wall itself"),
   ("manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/dielectric-plateau-prediction.md", "**crosses zero at $E/E_{yield}=1/\\sqrt2$**"),
   ("manuscript/backmatter/06_spice_verification_manual.tex", "from 0 to 45~kV in 100~V steps, the derivative $dQ/dV$ yields"), (V + "03a_device_circuit_models.tex", "since $Q = C_0 V/S(V)$, the AC-propagation capacitance is the $S^3$ form")])]
src = []
for h, g in groups:
    src += [h, ""]
    for f, e in g: src.append('- `%s`:%d: "%s"' % (f, find(f, e), e.strip().replace("**", "")))
    src.append("")
w = ro["ours_weight_in_electrons_at_5e-28_m"]; assert abs(ro["srs"]["straight"] - 15.44) < 0.1
T = open(template, encoding="utf-8").read()
for a, b in (("CLOCK", clock), ("PREREG", prereg), ("COMMIT", commit), ("WEIGHT", sci(w)), ("FROZEN", "\n".join(fz)), ("ROWS", "\n".join(rows)), ("EXTR", "%.2f" % ro["srs"]["straight"]), ("SOURCES", "\n".join(src).rstrip())): T = T.replace("<<%s>>" % a, b)
assert "<<" not in T; open(outp, "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines")
