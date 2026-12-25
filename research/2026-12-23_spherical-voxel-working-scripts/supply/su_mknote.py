"""Fills the result note of the step on one supply, from the saved outputs in this folder. Usage: su_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json")))
def find(f, exc): h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=0): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
def sg(x, n=2): return (f"%+.{n}f" % x).replace("-", "$-$")
S = J("sum"); L = {R: J("lever_%d" % R) for R in (5, 7)}; lev = {R: L[R]["for each unit of share of change of the standing cost"] for R in L}; f = J("field"); pay = f["who pays"]; own, rail = S["own field"], S["one rail alone"]
win = sorted((e["change, per cent"], [abs(x) for x in e["signed levels, v/R"]], e["signed levels, v/R"][0]) for n in glob.glob(os.path.join(F, "window_*.json")) for e in json.load(open(n))["equal shares"]); z = {s: J("shares_" + s)["balance at a change of, per cent"] for s in (".35", ".5", ".65")}
assert 45 < lev[5] < 75 and 30 < lev[7] < 55 and all(abs(L[R]["all parts 0.1 per cent higher"]) < 1e-6 for R in L)
inside = [w for w in win if abs(w[0]) <= 1.5]; assert all(a[2] < b[2] for a, b in zip(inside, inside[1:])) and .2 < abs(z[".5"]) < .7 and all(min(w[1]) > .8 for w in win if abs(w[0]) == 2.5) and abs(z[".35"]) < 1.5 and abs(z[".65"]) < 1.5
assert pay["field over the lower of them"] < 1e-3 and pay["field over the least"] < 1 / 500
ex = f["exchange, long list"]; assert .001 < ex < .01 and own["1/137 may follow the level by"] <= 1e-18 and own["direct over that"] >= 1e9
assert rail["Spec A, over the weight"] > 1e4 and 1e-5 < rail["Spec A at 1e7 V/m"] < 1e-2 and 1e-13 < rail["Spec B in hydrogen"][0] and rail["Spec B in hydrogen"][1] < 1e-10
T = S["table: rows 1/137, top speeds, weight; columns stiffness, store, hops, standing cost"]; assert all(abs(x) < 1e-3 for x in S["rows add up to"]) and min(S["singular values"]) > .3 and 1 < abs(T[1][3]) < 10
V = dict(Q254="**Holds.** %.0f and %.0f. All together: under $10^{-13}$." % (lev[5], lev[7]), Q255="**Holds.** At %.2f per cent; at least %.1f $v/R$ outside; %.2f and %.2f per cent." % (z[".5"], min(min(w[1]) for w in win if abs(w[0]) == 2.5), z[".35"], z[".65"]),
  Q256="**Holds.** One part in %d and one in %d." % (round(1 / pay["field over the lower of them"], -1), round(1 / pay["field over the least"], -1)), Q257="**Holds.** %.4f; %s of the level; %s times less." % (ex, sci(own["1/137 may follow the level by"]), sci(own["direct over that"])),
  Q258="**Holds.** %s; %s; %s to %s." % (sci(rail["Spec A, over the weight"]), sci(rail["Spec A at 1e7 V/m"]), *[sci(x) for x in rail["Spec B in hydrogen"]]), Q259="**Holds.** Under $10^{-4}$; %.2f; %.1f." % (min(S["singular values"]), T[1][3]))
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 6
C = [(one("2026-12-25_the-whole-list-fits-on-one-medium*_result.md"), "A bridge fed from a single source does not care how the source drifts"), (one("2026-12-25_an-end-that-reaches*_result.md"), "On the voxels' surface exactly one light electron is left."), ("manuscript/ave-kb/CLAUDE.md", "scale together by the same factor so $Z_0$ stays invariant"),
     ("manuscript/ave-kb/claim-quality.md", "(strong EM field only): only $\\varepsilon$ scales by $S$"), ("src/ave/core/constants.py", "E_YIELD: float = V_YIELD / L_NODE  # ≈ 1.13e17 V/m"), ("src/ave/core/constants.py", "kernel  ε_eff = ε₀·√(1 − r²)"), ("research/2026-07-05_problem3-muonic-lamb_RESULT.md", "The static-E sector of the SVE continuum kernel is EXCLUDED as written for muonic hydrogen."), ("research/2026-07-05_problem3-muonic-lamb_RESULT.md", "weak-field A²~6e−7, dynamic ε-varactor read at optical/X-ray")]
names = ("1/137", "Electron's top speed over light's", "Electron's weight, $v/R$"); fm = lambda x: "0" if abs(x) < 1e-9 else (sg(x, 3) if abs(x) < .1 else sg(x))
rows = sorted([(w[0], w[2]) for w in win] + [(0., -abs(json.load(open(glob.glob(os.path.join(F, "..", "onemed*", "a_5.json"))[0]))["equal shares"]["weight"]))])
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (a, find(a, e), e) for a, e in C), ALPHA=sci(own["1/137 may follow the level by"]), TABLE="\n".join("| %s | %s | 0 |" % (n, " | ".join(fm(x) for x in r)) for n, r in zip(names, T)), SING="%.2f" % min(S["singular values"]),
  WINDOW="\n".join("| %s per cent | %s%s |" % (sg(a) if a else "0", sg(b), ", no electron" if abs(a) > 1.7 else "") for a, b in rows), ZERO=sg(z[".5"]), Z35=sg(z[".35"]), Z65=sg(z[".65"]), SPAN="%.1f" % (z[".65"] - z[".35"]), FIELD="%.4f" % pay["field, in v over a grain"], COST="%.1f in voxels, %.1f in gaps" % tuple(pay["standing cost in voxels and gaps"]), LEAST="%.1f" % (3 * pay["least standing cost, over D"]), EXCH="%.4f" % ex,
  TIMES=sci(own["over the electron's own"]), HA=sci(rail["Spec A, over the weight"]), HL="%d" % round(rail["Spec A if only light's store is loaded"], -1), HB="%s to %s" % tuple(sci(x) for x in rail["Spec B in hydrogen"]), LAB=sci(rail["Spec A at 1e7 V/m"]), LASER=sci(own["over the electron's own"] * 3e-7), WIDER=sci(own["direct over that"]))
X = open(os.path.join(F, "su_note_template.txt"), encoding="utf-8").read()
for x, y in R.items(): assert "<<%s>>" % x in X, x; X = X.replace("<<%s>>" % x, y)
assert "<<" not in X, X[X.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n"); print("written", len(X.split("\n")), "lines")
