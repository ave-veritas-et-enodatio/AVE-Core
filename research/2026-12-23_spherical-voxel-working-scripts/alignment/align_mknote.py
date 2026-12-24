"""Fills the result note of the step on alignment and the (2,3), from the saved outputs in this folder.
Usage: align_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; t = {}
for f in ("follow", "size", "charge", "line"): t.update(json.load(open(os.path.join(F, "align_%s.json" % f))))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
def sci(v, n=1): m, e = (("%." + str(n) + "e") % abs(v)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
assert all(t["Q%d" % n]["holds"] for n in range(28, 34)) and not t["Q34"]["holds"]
nb = t["Q28"]["neighbors_follow_by"]; pr = t["Q28"]["product_range"]; w = t["Q31"]["weight_in_electrons"]; sh = t["Q30"]["shapes"]; ME = 9.109e-31; ton = lambda x: "%.1f" % (x * ME / 1000)
sl = sorted(t["Q32"]["first_slip_at_size"].values()); r32 = [r for r in t["Q32"]["rows"] if r["knot"] == "(1, 1)" and r["size"] == 5 and r["centre"] == "a point of no symmetry"][0]; c5 = [r for r in t["Q33"]["rows"] if r["size"] == 5.0]; c2 = [r for r in t["Q33"]["rows"] if r["size"] == 2.0]; L = t["Q34"]["rows"]
assert all(c["where_the_sign_disagrees"] == 0 for r in L for c in r["circuits_added_after"] if c["kept_clear_by"] >= 1); assert max(r["farthest_flipped_ring_centre_from_the_line"] for r in L) < 1.4
V = dict(
 Q28="**Holds.** %.4f for each of the four; distance times turn between %.3f and %.3f." % (nb[0], *pr),
 Q29="**Holds** (bookkeeping). Two ways for every row tried, of 2 to 12 voxels; $2^{16}=65536$.",
 Q30="**Holds** (bookkeeping). %.6f and %.6f by adding up; two full turns leave a spin-half as it was, three reverse it." % (sh["(2,3)"][0], sh["(1,1)"][0]),
 Q31="**Holds.** %s and %s electrons." % (sci(w["(1,1)"]), sci(w["(2,3)"])),
 Q32="**Holds.** First slip between %.1f and %.1f diameters for four places of its middle; below the smooth formula at every size." % (sl[0], sl[-1]),
 Q33="**Holds** (bookkeeping). %d voxels; largest difference %s hops." % (t["Q33"]["voxels"], sci(max(r["largest_difference"] for r in c5))),
 Q34="**Fails as written.** The six-rings at the line itself do not follow the rule; every circuit one diameter clear of it does (section 3). The weight holds: %s electrons." % sci(t["Q34"]["weight_in_electrons_at_the_electrons_circumference"]))
fz = []
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 7
tab = "\n".join(["", "", "| knot | whole number | energy, in $K$ times size over $d$ | weight at the electron's width |", "|---|---|---|---|"] + ["| %s | %.0f | %.0f | %s electrons |" % (k, sh[k][0], sh[k][1] * 2 * t["Q31"]["stiffness_A_in_K_over_d"], sci(w[k])) for k in ("(1,1)", "(1,2)", "(2,3)")] + ["", "The size is that of the simplest shape with these windings, not the best one. At best the energy could be lower by a number of order one, against", "thirty-three powers of ten."])
rows = "\n".join(["of radius %s diameters:" % ", ".join("%g" % r["radius"] for r in L), "", "| radius | six-rings threaded | six-rings flipped | in both |", "|---|---|---|---|"] + ["| %g | %d | %d | %d |" % (r["radius"], r["threaded"], r["flipped"], r["flipped"] - r["flipped_not_threaded"]) for r in L] + ["", "Every flipped ring has its middle within 1.4 diameters of the line."])
B = one("2026-12-23_what-holds-a-wide-pattern-open*_result.md"); A = one("2026-12-24_the-three-extra-waves-do-not*_result.md"); P = "manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/"
g = [("manuscript/ave-kb/common/vocabulary-register.md", "Clifford-torus **phasor coordinate space**"), (P + "electron-identification.md", "$(2,3)$ Clifford-torus phase-space winding"), (B, "2. **A pattern with the electron's weight, spread over the electron's width, is a small"), (A, "degrees, a third of the way to a flipped sign, $\\sqrt{KI}$ must be at least")]
S = "\n".join(['- `%s`:%d: "%s"' % (f, find(f, e), e.replace("**", "")) for f, e in g] + ["- *Standard, from memory, not looked up:* that a knot of even number can only have whole spin (Finkelstein and Rubinstein, 1968); that such knots", "  shrink when only a stiffness holds them (Derrick, 1964)."])
T = open(os.path.join(F, "align_note_template.txt"), encoding="utf-8").read()
for a, b in dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), NB="%.2f" % nb[0], W23=sci(w["(2,3)"]), W11=sci(w["(1,1)"]), T23=ton(w["(2,3)"]), T11=ton(w["(1,1)"]), PLO="%.3f" % pr[0], PHI="%.3f" % pr[1], PSM="%.3f" % t["Q28"]["smooth_formula_product"], TABLE=tab,
                 SLIPS="%.1f to %.1f" % (sl[0], sl[-1]), E5="%.0f" % r32["energy"], S5="%.0f" % r32["smooth"], NVOX=str(t["Q33"]["voxels"]), MT5="%.0f" % c5[0]["largest_misturn"], DQ33=sci(max(r["largest_difference"] for r in c5)), SLIPMOVE="%.2f" % max(r["largest_difference"] for r in c2), Q34ROWS=rows,
                 WL=sci(t["Q34"]["weight_in_electrons_at_the_electrons_circumference"]), SOURCES=S).items(): T = T.replace("<<%s>>" % a, b)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
