"""Fills the result note on one light electron among several lines, from the saved outputs in this folder. Usage: cr_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json")))
def find(f, exc): h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def wide(l): r_ = glob.glob(os.path.join(F, "block_%d_0*_1*_13.json" % l)); assert len(r_) == 1, (l, r_); return json.load(open(r_[0]))
f = lambda x, n=2: (f"%.{n}f" % x).replace("-", "$-$")
B0, B40, L, W, E = J("block_0"), J("block_40"), J("lanes"), J("weaker")["moves weaker by f"], J("endless_20"); T = {l: wide(l) for l in (2, 4, 6, 10, 40, 0)}; Z = [J("frozen_%d_1" % d)["draws"][0] for d in range(10)]
jit = B0["lines on a contact, root mean square"][0]; ring = L["one ring, 40 lanes: jitter, and by the formula"]; nets = ("cubic", "four-port", "three-port"); nl = [L[n]["lanes"] for n in nets]; v, g = E["voxels"], E["gaps"]; near = min(p["nearest to nought after"] for s in (v, g) for k, p in s["places"].items() if k != "at rest"); lev = [z["levels, v/R, each up and down"] for z in Z]
part = "shift: pull, weaker moves, give and take"; x0 = next((a, b) for a, b in zip(W, W[1:]) if a["margin"] >= .5 > b["margin"]); ff = x0[0]["f"] + (x0[0]["margin"] - .5) / (x0[0]["margin"] - x0[1]["margin"]) * (x0[1]["f"] - x0[0]["f"])
assert B0["changes"] == B40["changes"] == 1 and 1.3 < jit < 2.2 and abs(B0["shift"][0]) < .1 and abs(B40["shift"][0]) < .15 and T[2]["changes"] == 2 and all(T[l]["changes"] == 2 for l in T)
assert abs(ring[0] / ring[1] - 1) < .05 and all(35 < x < 70 for x in nl) and v["shift"] < .1 and g["shift"] < .1 and abs(v["shift"] - g["shift"]) < .03 and near > 1
assert all(w["first"] == "at rest" and w["levels at once"] == 4 for w in W) and all(w["margin"] >= .5 for w in W if w["f"] >= .3) and .08 < ff < .3 and len(lev) == 10 and all(z[1] < .6 and z[2] > 1.2 for z in lev)
room = {l: T[l]["changes at K"][0] - T[l]["changes at K"][1] for l in T}; free = 2.738 - 3.683; two = T[2]["shift"]
V = dict(Q266="**Holds.** Jitter %.2f; one change; shift %s." % (jit, f(B0["shift"][0], 3)), Q267="**Holds.** %.3f and %.3f; nearest elsewhere %.1f." % (v["shift"], g["shift"], near), Q268="**Holds.** Jitter %.3f against %.3f; %.0f, %.0f and %.0f lanes." % (*ring, *nl),
  Q269="*With 40 lanes* holds: one change, shift %s. *With two lanes* **fails:** two changes, %.2f and %.2f below." % (f(B40["shift"][0], 3), -two[0], -two[1]), Q270="**Holds.** Room %.2f at $f=1$ and %.2f at 0.3; one half at %.2f." % (W[0]["margin"], next(w["margin"] for w in W if w["f"] == .3), ff), Q271="**Holds.** In all ten: %.2f to %.2f, and the next at %.2f or more." % (min(z[0] for z in lev), max(z[1] for z in lev), min(z[2] for z in lev)))
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 6
C = [(one("2026-12-25_data-sheet*_note.md"), "The count of exactly one electron (9CD) was made for one end at a time"), (one("2026-12-25_equal-top-speeds-do-not-fix*_result.md"), "at 1/137 the number of lines on any contact jitters by about three either way"), (one("2026-12-25_an-end-that-reaches*_result.md"), "three more waves come only where an end costs −2.6."), (one("2026-12-25_one-supply-for-every-part-keeps*_result.md"), "What the same field adds to the end's cost once the filled sea is counted")]
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (a, find(a, e), e) for a, e in C), SHV="%.3f" % v["shift"], SHG="%.3f" % g["shift"], HALF="0.5", LC="%.0f" % nl[0], LF="%.0f" % nl[1], LT="%.0f" % nl[2], DIFF="%.3f" % abs(v["shift"] - g["shift"]), NEAR="%.1f" % near, FF="%.2f" % ff,
  **{"P%d" % i: "%.3f" % x for i, x in enumerate(v[part] + [v["shift"]])}, **{"Q%d" % i: "%.3f" % x for i, x in enumerate(g[part] + [g["shift"]])},
  LANES="\n".join("| %s | %s | %.2f |" % (n, f(T[l]["shift"][0], 3), room[l]) for n, l in (("two", 2), ("four", 4), ("six", 6), ("ten", 10), ("forty", 40), ("no limit", 0))) + "\n| no light at all | 0 | %.3f |" % -free,
  WEAK="\n".join("| %g | %.2f |" % (w["f"], w["margin"]) for w in W if w["f"] in (1, .8, .5, .3, .2, .14, .12, .08)), FA="%.2f to %.2f" % (min(z[0] for z in lev), max(z[0] for z in lev)), FB="%.2f to %.2f" % (min(z[1] for z in lev), max(z[1] for z in lev)), FC="%.2f to %.2f" % (min(z[2] for z in lev), max(z[2] for z in lev)))
X = open(os.path.join(F, "cr_note_template.txt"), encoding="utf-8").read()
for x, y in R.items(): assert "<<%s>>" % x in X, x; X = X.replace("<<%s>>" % x, y)
assert "<<" not in X, X[X.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n"); print("written", len(X.split("\n")), "lines")
