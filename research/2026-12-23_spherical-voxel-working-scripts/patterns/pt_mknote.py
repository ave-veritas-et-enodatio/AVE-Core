"""Fills the result note of the step on the higher patterns, from the saved outputs in this folder.
Usage: pt_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob, math
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); W, D = (20, 30, 40, 54), (15, 21, 27, 31)
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=1): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
def runs(d):
    """The first strength at which one electron passes, and the strength at which it is lost again (or the last one tried)."""
    c = d["changes"]; i = next((k for k, x in enumerate(c) if x[2] == "one electron"), None); return None if i is None else (c[i][0], c[i + 1][0] if i + 1 < len(c) else 4.)
U = {w: {j: runs(J("settle_%d_%d" % (j, w))) for j in D} for w in W}; S = {w: {j: runs(J("kept_%d_%d" % (j, w))) for j in D} for w in W}; f4, f6, f8 = [J("full_%d" % n) for n in (4, 6, 8)]; on, ru, gr, c9, c15, rk, gk, sw, sh = [J(n) for n in ("one", "rule", "grow", "coats_9_54", "coats_15_54", "rule_kept", "grow_kept", "swap", "shift_21")]; ok = [J("one_kept_%d_2" % i) for i in (0, 1)]; ek = [J("edge_kept_%d" % i) for i in range(4)]
ch = {w: (None if not (U[w][21] and U[w][31]) else abs(U[w][31][0] / U[w][21][0] - 1)) for w in W}; assert ch[54] < .05 and ch[40] > .05 and ch[30] is None and U[30][21] is None and U[30][31] is None        # Q185 fails
assert U[54][31][1] >= 1.5 * U[54][31][0] and U[40][31][1] >= 1.5 * U[40][31][0]                                                                                                                      # Q186 fails for want of a balance at 30
assert U[20][31] is None and U[20][15] is not None                                                                                                                                                    # Q187 holds
l = [x["leftover"] for x in (f4, f6, f8)]; fa = [math.sqrt(b / a) for a, b in zip(l, l[1:])]; assert min(fa) > .8                                                                                      # Q188 fails
assert on["least after a search"] > 1 / 40 and min(on["face"], on["edge"]) > 1 / 40                                                                                                                 # Q189 holds
ins = [x for x in ru["rows"] if x[5]]; good = sum(x[6] for x in ins); assert not ru["held exactly when inside"] and not any(x[6] for x in ru["rows"] if not x[5])                                    # Q190 fails
G = [gr[k]["leftover"] for k in ("0.9", "1.0", "1.1")]; assert max(G) > 1 / 400                                                                                                                       # Q191 fails
k9, k15 = c9["leftover"], c15["leftover"]; assert all(.45 < x < .53 for x in c9["factor a sheet"] + c15["factor a sheet"]); sp = c9["speed by direction, 8 sheets"] + []; assert max(sp) / min(sp) - 1 < 1e-4
rim = {(x["share"], x["leak"]): x["leftover, 12, 18, 24 sheets"] for x in ek}; assert all((x[5] if (x[0], x[1]) not in rim else rim[x[0], x[1]][2] < rim[x[0], x[1]][0] / 5) == x[4] for x in rk["rows"]) and len(rk["rows"]) == 12
assert sw["spin kept to the surface"]["off by"] < 1e-11 and abs(sw["spin kept to the surface"]["middle at a strength of 0.36"]) < 1e-13 and sw["spin unchanged"]["off by"] > .1 and all(sh[w]["shift over parting"] > 1.1 for w in ("44", "48", "52", "54"))
for w, a in ((44, .61), (48, .49)): v = [runs(J("kept_%d_%d" % (j, w)))[0] for j in (21, 27)]; assert abs(v[1] / v[0] - 1) < .01 and round(v[1], 2) == a
Rn = 5e-28 / 3.8615927e-13; ns = [n + math.log(Rn * c["speed by direction, 8 sheets"][0] / c["leftover"][-1]) / math.log(c["factor a sheet"][-1]) for n, c in ((12, c9), (8, c15))]
V = dict(Q185="**Fails.** It settles at 54 degrees, to %.1f per cent. At 40 it moves by %.0f per cent, and at 30 there is no balance to settle." % (100 * ch[54], 100 * ch[40]), Q186="**Fails,** for want of a balance at 30 degrees. At 40 and 54 the count stays to the strongest port tried.", Q187="**Holds.** None at 31/2, though there was one at 15/2.", Q188="**Fails.** Factors of %.2f and %.2f: no electron." % tuple(fa), Q189="**Holds,** at %.2f of the store. But it is empty: there is no electron for another to compete with." % (math.floor(100 * on["least after a search"]) / 100), Q190="**Fails.** Of the %d settings inside the window %d holds the electron." % (len(ins), good), Q191="**Fails.** %.4f, %.4f and %.4f of the store." % tuple(G))
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 7
g_ = [(one("2026-12-24_one-smooth-surface*_result.md"), "The row of the table does not settle down as patterns are added."), (one("2026-12-24_with-the-coat-in-place*_result.md"), "The higher surface patterns, which stay the largest mark against the coat."), (one("2026-12-24_with-the-coat-in-place*_result.md"), "and swap filled with empty"), ("research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md", "which can only exists on surfaces of voxels")]
LOOK = "On the edge of any space with a wave of this kind the wave's own motion $D$ and the turn $\\gamma$ along the outward direction obey $D\\gamma=-\\gamma D$, and on a closed edge the levels are even about nought: <https://arxiv.org/pdf/math/0701843>."
T = open(os.path.join(F, "pt_note_template.txt"), encoding="utf-8").read(); num = lambda x: "none" if x is None else "%.2f" % x[0]; P = c9["share of the wave by pattern"]; hold = [gk[k] for k in ("0.9", "1.0", "1.1")]
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (a, find(a, x), x) for a, x in g_), LOOK=LOOK, KF="%.2f to %.2f" % (c9["factor a sheet"][-1], c15["factor a sheet"][-1]), NX="%.2f" % c9["next level"][-1], ONE="%.2f" % (math.floor(100 * min(min(x["least on them"], x["least after a search"], x["at half a unit from the middle"]) for x in ok)) / 100), G9=sci(hold[0]["leftover"]), G0=sci(hold[1]["leftover"]), G1=sci(hold[2]["leftover"]), PL="%.1f" % hold[0]["places of the hands"][0], PH="%.1f" % hold[2]["places of the hands"][0], S1="%.0f" % (100 * P["1"]), S5="%.0f" % (100 * P["5"]), NS="%.0f to %.0f" % (min(ns), max(ns)))
for w in W: R["U%d" % w], R["S%d" % w] = " | ".join(num(U[w][j]) for j in D), " | ".join(num(S[w][j]) for j in D)
for w in ("44", "48", "52", "54"): R["P" + w], R["M" + w] = "%.2f" % sh[w]["parting"], "%.2f" % abs(sh[w]["shift"])
for n, x in zip((4, 6, 8), l): R["L%d" % n] = "%.3f" % x
for n, x in zip((4, 6, 8, 10, 12), k9): R["K%d" % n] = sci(x)
for n, x in zip((4, 6, 8), k15): R["H%d" % n] = sci(x)
for x, y in R.items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T.rstrip("\n") + "\n"); print("written", len(T.split("\n")), "lines")
