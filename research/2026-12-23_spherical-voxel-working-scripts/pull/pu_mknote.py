"""Fills the result note of the step on the hard-pushing medium, from the saved outputs in this folder.
Usage: pu_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob, math
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json")))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=0): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
N, C = J("need"), J("chain"); n = N["need"]; L = N["length"]; lim, start = 2.45e-20, 0.2
assert 2.0 < n["ceiling"]["pull"] < 2.3 and 1.4 < n["Planck"]["pull"] < 1.6 and 3.5 < n["old"]["pull"] < 3.8 and 17 < N["stretch"]["2.5"] < 18 and N["room"] > 18
assert N["most"][0] < 1000; r = [c["ratio"] for c in C if c["U"] <= 20]; assert r[0] < 1.01 and all(a < b for a, b in zip(r, r[1:])) and r[-1] > 3 and C[0]["U"] == .01 and max(c["change"] for c in C) < 1e-5
sheet = 8 / (3 * math.pi ** 2 * 2) * 6 / 5 * 2; magnet, direction = 2 * 1.25, 2.022665; assert sheet < .5 and magnet > 1.5 and abs(direction - 2) < .1
need = lambda p, s=start: L * (lim / s) ** (1 / p); ad, ad2 = need(direction, .1), need(direction, .02); assert ad < 1e-31
limL, LL = 2 * (0.51099895e6 / 1.1e15) ** 2, 1.973269804e-7 / 1.1e15; pl = lambda a: math.log(start / limL) / math.log(LL / a); nl = lambda p, s: LL * (limL / s) ** (1 / p); assert 4e-19 < limL < 4.5e-19 and nl(direction, .1) > 1e-31      # light ahead: added after
V = dict(Q222="**Holds;** it is arithmetic. %.2f, %.2f and %.2f, and %.1f factors for a pull of 2.5, where there is room for %.0f." % (n["ceiling"]["pull"], n["Planck"]["pull"], n["old"]["pull"], N["stretch"]["2.5"], N["room"]),
  Q223="**Holds,** and could hardly fail. The most is %.0f times, for a hundred kinds of charge, which leaves far too weak a charge; %.0f for one kind." % (N["most"][0], N["one_kind"][0][0]),
  Q224="**Holds.** The ratio goes from %.4f to %.2f over thirteen strengths and rises at each." % (r[0], r[-1]),
  Q225="**Holds.** About 2.5 for a magnet at its critical point, and %.2f for the flat sheet with two kinds of charge." % sheet,
  Q226="**Holds, with a mark against it.** Sudden with no electrons; a charge that tends to nought with electrons and no slips; sudden again with both, where one group speculates that a push might stay alive.",
  Q227="**First part holds; the last clause is not shown.** The pull is 2.0227. The voxels must be closer than %s m if the leftover starts at a tenth and the electron is the one ahead. Where light is ahead it is %s m." % (sci(ad), sci(nl(direction, .1))))
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 6
g_ = [(one("2026-12-24_nothing-in-the-matched-surface-ties*_result.md"), "It would need a pull of about 1.3 for each factor of 2.72 all the way up"), (one("2026-12-24_light-cannot-hold-itself*_result.md"), "That stays the one way to tie the two speeds that has not been judged.")]
X = open(os.path.join(F, "pu_note_template.txt"), encoding="utf-8").read(); c = {x["U"]: x for x in C}
Rr = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (a_, find(a_, x), x) for a_, x in g_), R20="%.0f to 1" % r[-1], ONE="%.0f" % (10 * round(N["one_kind"][0][0] / 10)), A2=sci(need(2)), A2L=sci(nl(2, start)), P5L="%.1f" % pl(5e-28), PCL="%.1f" % pl(1.1e-31), PPL="%.1f" % pl(1.616255e-35), ADL=sci(nl(direction, .1)), A25=sci(need(2.5)),
  F5="%.1f" % n["old"]["factors"], P5="%.1f" % n["old"]["pull"], FC="%.1f" % n["ceiling"]["factors"], PC="%.1f" % n["ceiling"]["pull"], FP="%.0f" % n["Planck"]["factors"], PP="%.1f" % n["Planck"]["pull"], Q3="%.2f" % sheet, AD=sci(ad), AD2=sci(ad2, 1),
  CHAIN="\n".join("| %g | %.3f | %.3f | %.3f |" % (u, c[u]["charge"], c[u]["spin"], c[u]["ratio"]) for u in (.01, .1, 1, 4, 10, 20)))
for x, y in Rr.items(): X = X.replace("<<%s>>" % x, y)
assert "<<" not in X, X[X.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n"); print("written", len(X.split("\n")), "lines")
