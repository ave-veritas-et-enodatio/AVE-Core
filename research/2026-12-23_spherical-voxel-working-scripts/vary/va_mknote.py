"""Fills the result note of the step on a boundary that differs from place to place, from the saved outputs in this folder.
Usage: va_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob, numpy as np
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json")))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=0): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
S = {(e["c0"], e["c1"], e["edges"]): e for n in ("el1", "el2", "el3") for e in J(n)}; X_ = {(c["c0"], c["c1"], c["edges"]): c for c in J("expected")["cases"]}; L = J("limits"); near = lambda a, b, s=.05: abs(a / b - 1) < s
a, b, w = (.25, .25, 4), (.15, .15, 2), (0, .25, 4); assert near(S[a]["middle"][0], .128) and near(S[b]["middle"][0], .106) and S[w]["middle"][0] < .01 and near(S[w]["middle"][2], .301) and near(S[w]["along"]["0.1"][0], .067)
assert L["one_voxel"] < 1e-12 and L["worst"] < 1e-18 and 1e-11 < L["bend"] < 1e-10 and L["ratio"] > 1e4 and L["spacing"] < 1e-13
A, B = np.array(L["a"]), np.array(L["best"]); at = lambda x: float(np.exp(np.interp(np.log(x), np.log(A), np.log(B)))); heap = 5e-28 * (1.9e-13 / .1) ** (2 / 3)
V = dict(Q240="**Holds.** %.4f and %.4f." % (S[a]["middle"][0], S[b]["middle"][0]), Q241="**Holds.** %.4f, %.4f and %.4f. The first falls toward nought as the list of waves grows; it was 0.0053 with 577 waves and is this with %d." % (S[w]["middle"][0], S[w]["middle"][2], S[w]["along"]["0.1"][0], S[w]["waves"]),
  Q242="**Holds.** %s for one voxel, and %s at the worst width, near 9 km." % (sci(L["one_voxel"], 1), sci(L["worst"])), Q243="**Holds.** %s, which is %.0f thousand times the electron's own mean bend." % (sci(L["bend"], 1), L["ratio"] / 1e3),
  Q244="**Holds.** $4\\times10^{-7}$ at redshift 0.89 by the lines the authors trust most ($1.1\\times10^{-7}$ with one more), and $2\\times10^{-8}$ among cold clouds up to about 300 parsecs from us. \"Within our own\" is thus shown for our own part of it; $8\\times10^{-8}$ is quoted for masers farther out.".replace('"', "'"), Q245="**Holds.** %s." % sci(L["spacing"]))
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 6
g_ = [(one("2026-12-24_the-boundary-alone-carries*_result.md"), "The weight is the mean bend to 0.003,"), (one("2026-12-24_a-melted-skin-does-not*_result.md"), "carried light at speeds that differ by more than two parts in $10^{13}$, light of 2.5 PeV")]
X = open(os.path.join(F, "va_note_template.txt"), encoding="utf-8").read(); z = lambda v: ("%.3f" % (v + 0.0)).replace("-0.000", "0.000")
Rr = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (a_, find(a_, x), x) for a_, x in g_), WORST=sci(L["worst"]), ONE=sci(L["one_voxel"]), HEAP=sci(heap), VOX=sci(L["voxels"]), RATIO="%d,000" % round(L["ratio"] / 1e3), BEND=sci(L["bend"], 1), OWN=sci(L["own"], 1), AVG=sci(L["averaged"]), SPACING=sci(L["spacing"]),
  SURF="\n".join("| %s | %s | %d | %s | %s | %.4f | %s | %.4f |" % (z(X_[k]["low"]), z(X_[k]["high"]), k[2], z(abs(S[k]["mean"])), z(abs(X_[k]["line"][0])), S[k]["middle"][0], z(abs(X_[k]["line"][2])), S[k]["middle"][2]) for k in (a, b, w)),
  LIGHT="\n".join("| %s | %s | %s |" % (n, sci(at(x)), s) for x, n, s in ((1e-20, "$10^{-20}$ m", "the same"), (1e-15, "$10^{-15}$ m, a proton", "gamma rays of 100 GeV"), (1e-10, "$10^{-10}$ m, an atom", "the same"), (1e-3, "a millimeter", "X-rays of 1 keV"), (1, "a meter", "infrared light"), (1e7, "$10^7$ m, the Earth", "radio waves of 1.3 mm"))))
for x, y in Rr.items(): X = X.replace("<<%s>>" % x, y)
assert "<<" not in X, X[X.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n"); print("written", len(X.split("\n")), "lines")
