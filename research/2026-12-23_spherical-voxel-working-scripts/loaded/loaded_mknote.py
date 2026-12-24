"""Fills the result note of the step on Volume 9's loaded ports, from the saved outputs in this folder.
Usage: loaded_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); r, wh = J("loaded_8"), J("where"); jd, ja, j5 = J("jump_1_d"), J("jump_1_a"), J("jump_05_d"); st = [J("settle_" + n)["0.5"] for n in ("05_d", "1_d", "1_a", "1_d_low")]
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def sci(x): a, b = ("%.1e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
al = 1 / 137.035999; li, ch, an = r["light"], r["charge"], r["answers"]; a1, a2, e1, e2, d, c, c3 = [an[k] for k in ("a chokes, L0/S, rate", "a chokes, L0/S, one over L", "e opens, mu0 S, rate", "e opens, mu0 S, one over L", "d opens, Y0/sqrt S", "c opens, C0/S", "c opens, C0/S^3")]
g = lambda v: v["whole"]["gain"]; W1, W2 = wh["strength, power 1.0"], wh["strength, power 0.5"]; other = wh["the other current limit the corpus prints"]
assert .01 < li["level_over_Vsnap2"] < .05 and li["level_over_Vyield2"] > 1 and li["flow_over_Imax2"] > 5 and ch["level_load_two_labels"] < 1e-3 and max(g(d), g(c), g(c3)) < .01
assert max(v[k]["gain"] for v in (a1, a2) for k in ("whole", "own_flow_only", "other_way_of_counting")) < .05 and all(.1 < v["own_flow_answer"] < .3 for v in (e1, e2))
assert W1["first_is_clean"] and not W2["first_is_clean"] and g(e2) > 1 > g(e1) and not e2["whole"]["first_is_clean"] and all(abs(x - 1) > .01 for x in [g(v) for v in an.values()] + [v["other_way_of_counting"]["gain"] for v in (e1, e2)])
assert all(s["port_past_its_limit"] for s in st) and jd["0.4"]["load"] < jd["0.1"]["load"] < W1["load_at_first_pattern"]
V = dict(Q99="**Holds.** %.3f of $V_{snap}^2$, %.1f of $V_{yield}^2$, %.0f of $I_{max}^2$." % (li["level_over_Vsnap2"], li["level_over_Vyield2"], li["flow_over_Imax2"]), Q100="**Holds.** The charge's load is %s; the gains are %s and %s where 1 is needed." % (sci(ch["level_load_two_labels"]), sci(g(c)), sci(g(c3))),
         Q101="**Holds.** The gain is nought by its own flow; with the charge on the two voxels counted as well it is %.3f and %.3f." % (g(a1), g(a2)), Q102="**Holds.** %.2f and %.2f." % (e1["own_flow_answer"], e2["own_flow_answer"]),
         Q103="**Fails.** With strength as one over the inductance, the clean ripple is the first to grow as the limit is moved, at a load of %.4f. It holds for the other reading, and at the limit as set." % W1["load_at_first_pattern"], Q104="**Holds** (*bookkeeping*).", Q105="**Holds** (*bookkeeping*).",
         Q106="**Holds.** The nearest is %.2f. And where a pattern does grow it does not start small (section 5)." % g(e1))
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 8
S9 = "manuscript/vol_9_vacuum_datasheet/chapters/"; K = "manuscript/ave-kb/"; g_ = [(S9 + "07_saturation_characteristics.tex", "Inductor shorts (Meissner analog)"), (S9 + "10_magnetic_microrotational_characteristics.tex", "keyed on the circulating current $I$"), (S9 + "03a_device_circuit_models.tex", "the lumped series-$L$/shunt-$C$ section"), (S9 + "05_ac_electrical_characteristics.tex", "probe on the series-bond compliance ($Z_{bulk}$) reads the A1 tangent $C_0/S^3$"), (K + "vol4/circuit-theory/ch1-vacuum-circuit-analysis/vacuum-varactor-scatter-operator.md", "varactor map $Y_{bond}=Y_0/\\sqrt{S(A)}$ so that the assembled lattice operator"), (K + "common/theorem-thesaurus.md", "TWO ceilings that differ by a KNOWN, EXACT, NON-UNITY factor")]
S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g_); T = open(os.path.join(F, "loaded_note_template.txt"), encoding="utf-8").read(); rnd = lambda x: "{:,}".format(int(float("%.1g" % x)))
for x, y in dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES=S, SHORT1=rnd(1 / g(c3)), SHORT2=rnd(1 / g(d)), LVS="%.4f" % li["level_over_Vsnap2"], LVY="%.1f" % li["level_over_Vyield2"], LIM="%.0f" % li["flow_over_Imax2"], CVS=sci(ch["level_load_two_labels"]), CVY="%.3f" % (ch["level_load_two_labels"] / al), CIM="%.2f" % ch["flow_load_two_labels"],
                 GA="%.3f to %.3f" % (g(a1), g(a2)), GC=sci(g(c)), GC3=sci(g(c3)), GD=sci(g(d)), GE1="%.2f" % g(e1), GE2="%.2f" % g(e2), GE2C="%.2f" % e2["whole"]["clean_ripple_gain"], OF1="%.2f" % e1["own_flow_answer"], OF2="%.2f" % e2["own_flow_answer"], GX1="%.2f" % e1["other_way_of_counting"]["gain"], GX2="%.2f" % e2["other_way_of_counting"]["gain"], L1="%.2f" % other["load"], GS1="%.2f" % other["strength, power 0.5"]["gain"],
                 TH1="%.4f" % W1["load_at_first_pattern"], TH2="%.4f" % W2["load_at_first_pattern"], TH2C="%.4f" % W2["load_for_the_clean_ripple"], J0="%.3f" % W1["load_at_first_pattern"], J1="%.3f" % jd["0.1"]["load"], J2="%.3f" % jd["0.4"]["load"], RUNS="four tried, at loads of 0.50 and 0.65", STR="%.0f" % max(s["strongest"] for s in st)).items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
