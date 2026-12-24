"""Fills the result note of the step on light with the coat, from the saved outputs in this folder.
Usage: cl_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob, math
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json"))); ct, st, ot, s16, s20, ex, t12, lo, lo2 = [J(n) for n in ("count", "step", "others", "sea_16", "sea_20", "exact", "tie_12_10", "long_12", "long_10")]; P = {n: J("push_%d_17" % n) for n in (4, 6, 8, 10, 12)}; P14 = {n: J("push_%d_14" % n) for n in P}; NAMES = {"C": "steps' stores 0.1", "B": "steps' stores 1", "A": "steps' stores 10"}
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def sci(x, n=1): a, b = (f"%.{n}e" % x).split("e"); return "$%s\\times10^{%d}$" % (a, int(b))
assert all(ct["tied"][n]["free"] == [2] and ct["untied"][n]["free"] == [2 * int(n)] and ct["tied"][n]["still"] == [2 * int(n)] for n in ("2", "4", "8"))                     # Q178
assert max(ct["speed differs by at most"], ct["far field differs by at most"]) < 1e-3                                                                                 # Q179
assert all(st["ports of one sheet in step, %s" % j]["free"] == 0 for j in ("0.001", "0.1", "1")) and all(st["sheets in step on each voxel, %s" % j]["free"] == 2 for j in ("0.1", "1", "10")) and st["sheets in step on each voxel, no tie"]["free"] == 16   # Q180
e = s20["costs, lowest first"]; assert s20["free choices"] == 11 and max(abs(x) for x in e[:3]) < 1e-5 and min(e[3:]) > .01 and s20["even shift costs"] < s16["even shift costs"] < 1e-4 and abs(e[3] / s16["costs, lowest first"][3] - 1) < 2e-3                                          # Q181
assert all(x["mirror with filled and empty swapped, off by"] < 1e-12 and max(abs(x[d]["hand"]) for d in ("port", "cube axis")) < 1e-13 for x in ex.values()) and ex["oneway"]["mirror with the sheets turned over, off by"] > .1                       # Q182
v = {a: [P[n][k]["43 times"][0] for n in (4, 6, 8, 10, 12)] for a, k in NAMES.items()}; fa = {a: [math.sqrt(y / x) for x, y in zip(q, q[1:])] for a, q in v.items()}; assert all(.3 < x < .7 for q in fa.values() for x in q) and all(abs(P14[n][k]["43 times"][0] / P[n][k]["43 times"][0] - 1) < 1e-3 for n in P for k in NAMES.values())   # Q183
assert ot["electrons"] > 1e13                                                                                                                                       # Q184
assert {k: x for k, x in lo.items() if not isinstance(x, list)} == {k: x for k, x in lo2.items() if not isinstance(x, list)}
V = dict(Q178="**Holds.**", Q179="**Holds,** to %s and %s." % (sci(ct["speed differs by at most"], 0), sci(ct["far field differs by at most"], 0)), Q180="**Holds.**", Q181="**Holds.** The least cost is %.4f of a hop." % e[3], Q182="**Fails, the coat's way.** The one-way coat turns light by nothing either, exactly.", Q183="**Holds,** narrowly at one end: from %.3f to %.4f a sheet." % (min(min(q) for q in fa.values()), max(max(q) for q in fa.values())), Q184="**Holds.** %s electrons." % sci(ot["electrons"]))
fz = []
for l in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 7
g_ = [(one("2026-12-24_one-smooth-surface*_result.md"), "A coat with some thickness does, if it runs on through every port."), (one("2026-12-24_one-smooth-surface*_result.md"), "a superconducting coat *in step* across all ports would stop light"), (one("2026-12-24_one-superconducting-coat-is*_result.md"), "across the ports, in empty space"), (one("2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md"), "| gear medium, derivation 1 | rotation of polarization (handedness)")]
S = "\n".join('- `%s`:%d: "%s"' % (a, find(a, x), x) for a, x in g_); T = open(os.path.join(F, "cl_note_template.txt"), encoding="utf-8").read(); need = lambda r, M: lo["steps' stores %s, bare store %s: sheets needed at their own strength" % (r, M)]; w = lambda x: "none" if x is None else str(x); have = [need(r, M) for r in ("0.1", "1", "10") for M in ("4.2", "3.6")]; low = [need(r, "3.6") for r in ("0.1", "1", "10")]; assert need("0.1", "4.2") is None and need("1", "4.2") is None and need("10", "4.2") == 56 and None not in low
assert abs(2 * 1e-16 * 1.616e-35 / 1e-5 / 3e-46 - 1) < .1                                                                                                          # grain for a hand of 1e-5
z = [P[n]["no field"][0] for n in (4, 6, 8, 10, 12)]
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES=S, N="43", F10="%.2f" % fa["A"][-1], F01="%.2f" % fa["C"][-1], LASTF="%.4f" % fa["C"][-1], NLO=str(min(low)), NHI=str(max(low)), SPD=sci(ct["speed differs by at most"], 0), FAR=sci(ct["far field differs by at most"], 0), OTH=sci(ot["electrons"]), EV16=sci(s16["even shift costs"], 0), EV20=sci(s20["even shift costs"], 0), NPOS=str(len(e) - 3), LEAST="%.3f" % e[3], TIE=sci(t12["the same in electrons"]), TIEH="%.3f" % t12["for 43 sheets: lightest of the others, hops"], ZF="%.2f" % math.sqrt(z[4] / z[3]))
for i, n in ((0, 4), (2, 8), (4, 12)): R["Z%d" % n] = sci(z[i])
for a in "ABC":
    for i, n in ((0, 4), (2, 8), (4, 12)): R["%s%d" % (a, n)] = sci(v[a][i])
    R[a + "F"] = "%.2f" % fa[a][-1]; R["S" + a] = "%.2f" % P[12][NAMES[a]]["store and hop gained at 43 times"][0]
for r, a in (("0.1", "a"), ("1", "b"), ("10", "c")): R["L42" + a], R["L36" + a] = w(need(r, "4.2")), w(need(r, "3.6"))
for x, y in R.items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T.rstrip("\n") + "\n"); print("written", len(T.split("\n")), "lines")
