"""Fills the result note of the step on a locked center, from the saved outputs in this folder.
Usage: center_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob, math
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, "center_%s.json" % n)))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
def sci(v, n=1): m, e = (("%." + str(n) + "e") % abs(v)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
r = J("rim"); fa = {m: J("far_%s" % m) for m in ("0.1", "0.05", "0.025")}; gr = {m: J("group_%s" % m)["by_open_ports"] for m in ("0.1", "0.05")}; c = J("cost_0.1")["by_open_ports"]; af = J("after_0.1")["by_center_and_further_ports_shut"]; D, LAM = 5e-28, 3.8615926744e-13; HOP = 6.688475e14
assert all(v < 1e-12 for k, v in r["round_rim"].items() if k != "0") and all((v > .999) == (int(k) % 3 == 0) for k, v in r["three_places"].items())
q = r["cheapest_with_no_nought"]; assert q["cost"] == 4 and q["cheapest_of_all"] == 2 and len(q["sets"]) == 6 and r["least_magnet"] > 1 and r["push_sum"] < 1e-12 and r["twist_sum"] < 1e-12
ms = [fa[m]["mean_square"] for m in ("0.1", "0.05", "0.025")]; md = [fa[m]["mean_distance"] for m in ("0.1", "0.05", "0.025")]; ra = [ms[1] / ms[0], ms[2] / ms[1]]; assert all(1.5 < x < 2.5 for x in ra) and all(v["residue_at_center"] < 1e-12 for v in fa.values())
rms = math.sqrt(ms[2] * 0.025 * HOP) * D; geo = math.sqrt(D * LAM); assert geo / 5 < rms < 5 * geo and rms < 1e-19
mean = md[2] + (md[2] - md[1]) * math.log2(0.025 * HOP); mag = mean * D / LAM; assert mag < 1e-11
assert all(g["3"]["cases_with_none"] == 0 and all(g[k]["cases_with_none"] == g[k]["cases"] for k in "210") for g in gr.values()); lc = [c[k]["cost_in_hops"][0] for k in "3210"]; assert all(b - a > .1 for a, b in zip(lc, lc[1:]))
b = r["balance"]; assert abs(b["radius_in_electron_lengths"] - 4 / 3) < 1e-6 and 1e22 < b["pressure_J_per_m3"] < 1e23 and b["worth_on_a_voxel_in_electrons"] < 1e-40 and b["over_the_other"] > 1e58 and b["stiffness"] > 0 and abs(b["two_units_weight"] - 2 ** .75) < 1e-6 and b["wall_of_shut_ports_in_electrons"] > 1e45
s = r["light"]["scatter_over_electron"]
V = dict(
 Q60="**Holds** (textbook).",
 Q61="**Holds** (bookkeeping).",
 Q62="**Holds, read at the electron's rest rate;** see section 5. The share in the center is nought to rounding.",
 Q63="**Fails.** The cost rises at every step (%s hops). The level is there in all 8 cases with three left open and in none of the 648 with two or one." % ", ".join("%.2f" % x for x in lc),
 Q64="**Holds.** The mean square grows by %.2f and %.2f." % tuple(ra),
 Q65="**Holds,** on two standard limits.",
 Q66="**Holds** (bookkeeping). The four pushes and their twists add to nought.",
 Q67="**Holds.** Radius %.4f, pressure %s J/m3; on a voxel %s electrons; the ratio is %s." % (b["radius_in_electron_lengths"], sci(b["pressure_J_per_m3"], 2), sci(b["worth_on_a_voxel_in_electrons"]), sci(b["over_the_other"])),
 Q68="**Holds** (bookkeeping and *standard*). Two units would weigh %.3f electrons, %.2f MeV." % (b["two_units_weight"], b["two_units_MeV"]))
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 9
OP = "\n".join("| %s | %.2f | %s | %s |" % (n, c[k]["cost_in_hops"][0], sci(c[k]["cost_in_electrons"][0]), "yes, always" if k == "3" else "no, in none of the patterns") for k, n in zip("3210", ("three", "two", "one", "none")))
FA = "\n".join("| %s | %.2f | %.1f | %.2f | %.2f |" % (m, v["mean_distance"], v["mean_square"], v["share_within"]["1.8"], v["share_within"]["10"]) for m, v in fa.items())
assert af["0:1"]["with_a_level"] == 12 and 0 < af["0:2"]["with_a_level"] < 66 and af["0:3"]["with_a_level"] == 0 and af["2:1"]["with_a_level"] == 0
N = one("2026-12-24_one-port-locked-to-one-neighbor-holds*_result.md"); T_ = one("2026-12-24_circulating-current*_result.md")
g = [(N, "| What conserves it? | nothing: it can be opened by degrees and no level crosses | nothing found |"), (N, "| 0.1 | -0.55 or +0.44 | 0.31 |"), (T_, "*Standard:* a contact between two skins passes no net current when the phase")]
S = "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g) + "\n\nPublished, looked up on 2026-12-24 after the lines were worked: K. A. Milton, \"The Casimir effect: Recent controversies and progress\", arXiv hep-th/0406024, for Casimir's proposal and the sign of Boyer's result. The\nyears and the size of the electron's measured bound are from memory and from the branch."
T = open(os.path.join(F, "center_note_template.txt"), encoding="utf-8").read()
for x, y in dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), OPEN=OP, FAR=FA, RMS=sci(rms), UNDER="%.0f" % (1e-19 / rms), MEAN="%.0f" % mean, SCAT="%s to %s" % (sci(s[1]), sci(s[0])), MAG=sci(mag), P=sci(b["pressure_J_per_m3"], 2),
                 BOYER="So that push cannot be the inward one, unless the wall is of another kind.", SOURCES=S).items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
