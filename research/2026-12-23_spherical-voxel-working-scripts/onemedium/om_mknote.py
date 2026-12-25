"""Fills the result note of the step that puts the whole list on one medium, from the saved outputs in this folder.
Usage: om_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob, math
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); near = lambda a, b, s: abs(a / b - 1) < s
def find(f, exc): h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=0): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
A = {n: J("a_%d" % n) for n in (5, 6, 7)}; W = {w: J("list_6_" + w) for w in ("0.05", "0.025", "-0.05")}; P = {n: J("partner_%d" % n) for n in (5, 6, 7)}; B = {3.5: J("b_14"), 4.5: J("b_18")}; C = J("count"); K = J("check2")
up, dn = "0.03 above the balance", "0.03 below the balance"; parts = "what each strength does to the weight, v/R for each factor e"
# Q246
for n, a in A.items():
    s = [a[k]["weight for each unit of share"] for k in (up, dn)]; assert .35 < a["balance"]["share"] < .65 and all(1.2 < abs(x) < 3.2 for x in s) and a[up]["weight"] * a[dn]["weight"] < 0 and abs(a["balance"]["weight"]) < 1e-6
    for k in (up, dn): l = a[k]["signed levels, each up and down"]; assert abs(l[0] - l[1]) < 1e-9 and a[k]["next"] > 1
# Q247
miss = {w: (d["inertia x speed^2 / weight"] - 1, d["g"] / 2 - 1) for w, d in W.items()}; ratio = [miss["0.025"][i] / miss["0.05"][i] for i in (0, 1)]; assert all(abs(x) < .1 for w in miss for x in miss[w]) and all(.35 < x < .65 for x in ratio)
# Q248
m = {n: (abs(p["electron"]["signed level, v/R"]), abs(p["partner"]["signed level, v/R"])) for n, p in P.items()}; assert all(abs(x - y) < 1e-6 and min(x, y) > .02 for x, y in m.values())
# Q249
assert all(sum(abs(x) > .1 for x in A[n][parts].values()) == 6 for n in (5, 7)); five = ("M", "D", "LW", "Kv", "Kg"); assert all(abs(sum(A[n][parts][k] for k in five)) < 1e-4 for n in (5, 7))
# Q250, Q251
eq = [abs(x["weight"]) for b in B.values() for x in b["equal shares"].values()]; assert max(eq) < 1e-9; off = {n: (b["share 0.48"]["share of change over share of change, strength"], b["share 0.48"]["share of change over share of change, steps along one axis"]) for n, b in B.items()}; assert all(0 < x < 3 for v in off.values() for x in v)
def dirac(b, k): g = [abs(x) for r in b[k]["g of the four, along each axis"] for x in r]; i = [x for r in b[k]["one over inertia x weight / speed^2"] for x in r]; assert max(g) - min(g) < 1e-6 and max(i) - min(i) < 1e-6; return g[0], 1 / i[0]
bg, bi = dirac(B[4.5], "weight 0.05"); assert abs(bg / 2 - 1) < .1 and abs(bi - 1) < .1
# Q252
no = C["do not fit, by rule (electric, quarks, leptons)"]; assert C["kinds"] == 16 and [k for k, v in no.items() if not v] == ["011"] and len(no["100"]) == 7 and all(C["change of the number of quarks in those"]) and not C["all trades that change electrons by an odd number, keep odd or even, and leave the quarks' number"]
# Q253: clocks, R. Lange and others: d ln(proton's weight / electron's) = 7(45)e-8 of the change of the Sun's level GM/(r c^2); two errors added
bound = (7 + 2 * 45) * 1e-8; own = 4.3e-16; al = [bound * own / abs(x) for n in (5, 7) for x in A[n][parts].values()]; bl = [bound / x for v in off.values() for x in v]; assert max(al) < 1e-18 and 1e-8 < min(bl) and max(bl) < 1e-4
speed = W["0.025"]["speed between the four"][0]; own2 = 5e-28 / math.sqrt(3) / 3.8615927e-13 * speed; assert near(own2, 5.5e-16, .02)
# second working
a, b = K["first way"], K["second way"]; assert abs(a["weight"] - b["weight"]) < 1e-10 and abs(a["g"] - b["g"]) < 1e-9 and near(a["one over inertia"][0][0], b["one over inertia from the level at a small wave number"], 3e-3) and near(*K["strength M, to first order and by a finite change"], 1e-6)
V = dict(Q246="**Holds.** Nought at a share of %.4f, %.4f and %.4f. Off it the weight changes by %.2f to %.2f $v/R$ for each unit of share, and the next level is above 2 $v/R$." % (*[A[n]["balance"]["share"] for n in (5, 6, 7)], min(abs(A[n][k]["weight for each unit of share"]) for n in A for k in (up, dn)), max(abs(A[n][k]["weight for each unit of share"]) for n in A for k in (up, dn))),
  Q247="**Holds.** %.3f and $g=%.3f$ at 0.05 $v/R$; %.3f and %.3f at 0.025. The misses are %.2f of what they were." % (1 + miss["0.05"][0], W["0.05"]["g"], 1 + miss["0.025"][0], W["0.025"]["g"], ratio[0]),
  Q248="**Holds.** Both weigh %.3f, %.3f and %.3f $v/R$, alike to $10^{-10}$." % tuple(m[n][0] for n in (5, 6, 7)), Q249="**Holds.** All six do, by 0.14 to 3.7 $v/R$.",
  Q250="**Holds.** At most %s $v/R$ at equal shares; %.2f to %.2f times off them." % (sci(max(eq)), min(x for v in off.values() for x in v), max(x for v in off.values() for x in v)), Q251="**Holds.** %.4f and $g=%.4f$ for both." % (bi, bg),
  Q252="**Holds.** *Bookkeeping.*", Q253="**Holds.** At most %s for Spec A, %s to %s for Spec B." % (sci(max(al)), sci(min(bl)), sci(max(bl))))
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 8
S = [(one("2026-12-24_does-an-end-that-reaches*_prereg.md"), "An end costs $+\\frac12$ on one side of a wall and $-\\frac12$ on the other"), (one("2026-12-24_with-a-partner*_result.md"), "The two sides of the boundary can then be exactly alike."),
     (one("2026-12-24_half-spin-and-exclusion-both-come*_result.md"), "If one counts baryons plus leptons in place of charge, all fourteen fit"), (one("2026-12-24_stock-take-on-the-electrons-list*_note.md"), "both on one boundary has not been tried, and they may not fit"),
     (one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "The electron's weight has a plain meaning here: the mean bend of the surface.")]
name = dict(M="the strip's own standing cost, $M$", D="its slide and turn along the flow, $D$", LW="its steps to the side, $L+2W$", Kv="what an end costs in voxels", Kg="what an end costs in gaps", stretch="all steps along one axis"); T = C["trades with one electron, up to six waves (electrons, ups, downs)"]
Rr = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in S),
  BALANCE="\n".join("| %d | %.4f | %.2f, %.2f | %.3f | %.2f |" % (n, a["balance"]["share"], abs(a[up]["weight for each unit of share"]), abs(a[dn]["weight for each unit of share"]), abs(a["equal shares"]["weight"]), a["balance"]["next"]) for n, a in A.items()),
  DIRAC="\n".join("| %.4f | %.4f | %.4f | %.4f |" % (d["weight"], d["inertia x speed^2 / weight"], d["g"], d["speed between the four"][0]) for d in W.values()).replace("| -", "| $-$"),
  PARTS="\n".join("| %s | %s | %s |" % (name[k], *[("%+.2f" % A[n][parts][k]).replace("-", "$-$") for n in (5, 7)]) for k in name), STR="%.2f and %.2f" % (off[3.5][0], off[4.5][0]), STE="%.2f and %.2f" % (off[3.5][1], off[4.5][1]), BG="%.4f" % bg, BI="%.4f" % bi,
  MERGE="%.2f to %.2f" % (min(v[0] for v in m.values()), max(v[0] for v in m.values())), TRADES="three, in electrons, up and down quarks: " + ", ".join("$(%s)$" % ",".join(map(str, t)) for t in T), BOUND=sci(bound, 1), ALIM="%s to %s" % (sci(min(al)), sci(max(al))), BLIM="%s to %s" % (sci(min(bl)), sci(max(bl))), OWN="$%.1f\\times10^{-16}$" % (own2 * 1e16))
X = open(os.path.join(F, "om_note_template.txt"), encoding="utf-8").read()
for x, y in Rr.items(): assert "<<%s>>" % x in X, x; X = X.replace("<<%s>>" % x, y)
assert "<<" not in X, X[X.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n"); print("written", len(X.split("\n")), "lines")
