"""Fills the result note of the step on trapping light, from the saved outputs in this folder.
Usage: tr_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json")))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=0): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
B, S, A, E, M = J("bead"), J("self"), J("sum"), J("even"), J("mirror")
b = {r[0]: r for r in B["TE1"]}; others = min(r[1] for k in ("TM1", "TE2", "TE3") for r in B[k]); assert all(r[2] < 0 for r in B["TE1"]) and len(b) == 28 and b[10][3] < 1000 and 1e18 < B["law"]["nneed"] < 1e21
assert all(r[1] < {q[0]: q for q in B[k]}[r[0]][1] for r in B["TE1"] for k in ("TM1", "TE2", "TE3"))                                          # it is the lowest at every slowing
s = {(o["rule"], o["s"]): o["tail"] for o in S}; t1 = min(v for (r, x), v in s.items() if r == "square"); t2 = min(v for (r, x), v in s.items() if r == "level"); assert min(t1, t2) > .001
R = A["round"]; assert abs(R["push"]["Er"] / 3.66 - 1) < .01 and abs(R["tension"]["Er"] / 4.12 - 1) < .01 and R["push"]["turns"] == R["tension"]["turns"] == 1
st, wh, rest = A["standing"], A["whirling"], A["rest"]; ks = [x for x in sorted(st["push"], key=float, reverse=True) if .1 <= float(x) <= 1]
assert all(st[k][a] > st[k][c] for k in st for a, c in zip(ks, ks[1:])) and st["push"]["0.1"] < .65
P, T = rest["push"], rest["tension"]; assert 1.05 < P["eta"] < 2 and .9 < P["total"] < 1.1 and abs(P["along"] - 1) < 1e-6 and abs(P["across"] - 1) < 1e-6 and abs(rest["round standing"]["push"]["along"] - 1) > .1
assert all(abs(rest[n]["tension"]["mean"] - 8 / 9) < 1e-9 for n in ("round standing", "flat standing", "round whirling"))
V = dict(Q216="**Holds,** and its leak could hardly fail. Q is %.0f at ten times, and the electron's life needs light slowed %s times." % (b[10][3], sci(B["law"]["nneed"])),
  Q217="**Holds,** and could hardly fail. The least tail is %.2f with the square rule and %.2f with the one that levels off." % (t1, t2),
  Q218="**Holds,** and could hardly fail: %.3f and %.3f." % (R["push"]["Er"], R["tension"]["Er"]),
  Q219="**Holds,** as expected. It falls at each of nine steps, to %.2f for the push and %.2f for the tension." % (st["push"]["0.1"], st["tension"]["0.1"]),
  Q220="**Holds.** The resting shape is %.2f times as long as wide, with a total %.3f of the round one's." % (P["eta"], P["total"]),
  Q221="**Fails in its first half as worded.** It is exact on the average of directions, and in every direction only where the box is at rest in shape: the round box with a standing wave gives %.2f along and %.2f across. The second half holds: 8/9 on average, and different by direction." % (rest["round standing"]["push"]["along"], rest["round standing"]["push"]["across"]))
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 6
big = lambda x: "%.1f" % x if x < 100 else ("%.0f" % x if x < 1e4 else sci(x)); m = {r[0]: r for r in M["rows"]}
row = lambda *c: "| " + " | ".join(c) + " |"; e3 = lambda n, d: row(n, "%.3f" % d["along"], "%.3f" % d["across"], "%.3f" % d["mean"])
sh = [row(n, *["%.3f" % d[k][x] if x in d[k] else "not worked" for d in (st, wh) for k in ("push", "tension")]) for x, n in (("0.05", "0.05"), ("0.1", "0.1"), ("0.2", "0.2"), ("0.5", "0.5"), ("0.9", "0.9"), ("1.0", "1 (round)"), ("1.4", "1.4"), ("1.5", "1.5"), ("2.0", "2"), ("3.0", "3"))]
g_ = [(one("2026-12-24_nothing-in-the-matched-surface-ties*_result.md"), "The trap must be made by the wave itself."), (one("2026-12-23_what-could-hold-a-pattern-of-the-electrons-size_result.md"), "a pattern weighing about one electron needs a level"), ("research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md", "Waves slow under strain: yes.")]
X = open(os.path.join(F, "tr_note_template.txt"), encoding="utf-8").read(); u = E["resting whirling, push"]; kA = 59.5
Rr = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (a_, find(a_, x), x) for a_, x in g_), ETA="%.2f" % P["eta"], ETT="%.2f" % T["eta"], GAIN="%.1f" % (100 * (1 - P["total"])),
  EA="60", RA="%s" % sci(m[kA][4]), RB=sci(m[100][4]), LAW="to the power %.2f between 50 and 100 times" % B["law"]["p"], BEAD="\n".join(row("%.0f" % n, big(b[n][3])) for n in (2, 3, 5, 10, 20, 50, 100)),
  SELF="\n".join(row("%g" % x, "%.2f" % s[("square", x)], "%.2f" % s[("level", x)]) for x in (.1, 1, 3, 10, 30, 100)), ERP="%.3f" % R["push"]["Er"], ERT="%.3f" % R["tension"]["Er"], SHAPES="\n".join(sh),
  UNEVEN="%.0f" % (100 * max(1 - u["lo"], u["hi"] - 1)), INERTIA="\n".join([e3("round, standing, even push", rest["round standing"]["push"]), e3("round, whirling, even push", rest["round whirling"]["push"]), e3("resting shape, whirling, even push", P), e3("resting shape, whirling, tension without inertia", T)]),
  MIRROR="\n".join(row("%g keV" % x, sci(m[x][2], 1) + " m²", sci(m[x][3], 1) + " m²", big(m[x][4]) if m[x][4] < 1000 else sci(m[x][4])) for x in (10, 30, 59.5, 100, 383)), SCHW="%.1f" % (100 * M["over_schwinger"]), ZN="%.0f" % M["Znuc"])
for x, y in Rr.items(): X = X.replace("<<%s>>" % x, y)
assert "<<" not in X, X[X.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n"); print("written", len(X.split("\n")), "lines")
