"""Fills the result note of the step on the surface and the row, from the saved outputs in this folder.
Usage: coat_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob, math
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); me, la, le, to, th, ne, ta = [J(n) for n in ("medium", "label", "lead", "touching", "through", "needs", "taper")]; A = {j: J("more_%d_30" % j) for j in (1, 3, 5, 7, 9)}; B = {j: J("more_%d_10" % j) for j in A}; TU = {j: J("turned_%d" % j) for j in A}
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=1): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
assert min(me["differs from the even medium by at most"]) < 1e-10 and me["levels of the two patterns"] == [-1, 1]                                                                                   # Q170
assert la["things kept by both"] == 1 and la["patterns"] == 40                                                                                                                                 # Q171
m, t, p = le["mark by degree"], le["third-degree mark ties j = 1/2 to 2j ="], le["a point contact ties j = 1/2 to 2j ="]; assert max(m["1"], m["2"], t["1"], t["3"], t["9"]) < 1e-9 and min(m["3"], t["5"], t["7"]) > .01 and list(p.values()) == sorted(p.values())   # Q172
lo = {j: min(A[j]["10 per cent weaker"], A[j]["10 per cent stronger"], *A[j]["same, least on a grid of the zone"]) for j in A}; assert min(lo.values()) > .03                                          # Q173
u = [to[n] for n in ("4", "8", "12", "16")]; assert min(u) > .1 and max(u) / min(u) < 1.05                                                                                                      # Q174
v = [th[n] for n in ("4", "8", "12", "16")]; f = th["factor a sheet"]; ns = th["sheets to the electron's weight"]; assert all(.4 < x < .55 for x in f) and 35 < ns < 55 and all(x[1] < 1e-12 for x in v) and th["least anywhere else, 6 sheets"] > .3; sp = th["speed by direction, 12 sheets"]; assert max(sp) / min(sp) - 1 < 1e-3   # Q175
assert ne["held exactly when within 8c"] and ne["others change by less than a third"] and len(ne["rows"]) == 36                                                                                 # Q176
T3 = [ta[k] for k in ("0.98", "1.0", "1.02")]; P = [x["places of the two hands"] for x in T3]; L = [x["leftover"] for x in T3]; assert max(L) < 1e-6 and min(P[1][0] - P[0][0], P[2][0] - P[1][0]) > 1 and ta["by number of sheets"]["96"] < 1.75e-15 < ta["by number of sheets"]["84"]   # Q177
assert all(not any("one electron" in x[1] for x in TU[j]["20"]) for j in (5, 7, 9)) and all(any("one electron" in x[1] for x in TU[j][a]) for j in A for a in ("10", "54"))
V = dict(Q170="**Holds,** to %s." % sci(min(me["differs from the even medium by at most"])), Q171="**Holds.** One thing is kept, the total, of 40 patterns.", Q172="**Holds.** The strength even grows, from %.1f to %.1f." % (p["1"], p["9"]), Q173="**Holds,** at %.3f of the lowest level or more. But see section 3: from 5/2 on the balance itself has moved by ten times or more." % (math.floor(1000 * min(lo.values())) / 1000), Q174="**Holds.** %.4f at 4 sheets and %.4f at 16." % (u[0], u[-1]), Q175="**Holds.** Factors of %.3f, %.3f and %.3f, so about %.0f sheets." % (*f, ns), Q176="**Holds,** in all 36.", Q177="**Holds.** At most %s; the inner hand moves by %.1f sheets each way." % (sci(max(L)), P[1][0] - P[0][0]))
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 8
g_ = [(one("2026-12-24_what-holds-the-balance*_result.md"), "a surface can carry many patterns side by side"), (one("2026-12-24_four-alike-ports*_result.md"), "but the voxel has to be given two inside states"), (one("2026-12-24_one-superconducting-coat-is*_result.md"), "stops light"), ("research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md", "which can only exists on surfaces of voxels")]
S = "\n".join('- `%s`:%d: "%s"' % (a, find(a, e), e) for a, e in g_); T = open(os.path.join(F, "coat_note_template.txt"), encoding="utf-8").read(); sens = math.log(L[2] / L[0]) / .04; assert round(L[1] / L[0]) == 57 and int(L[2] / L[1]) == 34
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES=S, FACT="%.2f" % f[-1], NS="%.0f" % ns, TE="%.1f" % min(th["least anywhere else, 6 sheets"], *[x[2] for x in v]), SQ="a part in " + sci(sens * 1e6, 0))
for j in A: R["A%d" % j], R["B%d" % j] = "%.2f" % A[j]["balance at a hop of"], "%.2f" % B[j]["balance at a hop of"]
for n, x, y in zip((4, 8, 12, 16), v, u): R["T%d" % n], R["U%d" % n] = sci(x[0]), "%.3f" % y
for i in range(3): R["P%d" % (i + 1)], R["O%d" % (i + 1)], R["L%d" % (i + 1)] = "%.1f" % P[i][0], "%.1f" % P[i][1], sci(L[i])
for x, y in R.items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T.rstrip("\n") + "\n"); print("written", len(T.split("\n")), "lines")
