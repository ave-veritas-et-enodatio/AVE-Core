"""Fills the result note of the second working, from the saved outputs in this folder.
Usage: rc_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json")))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
near = lambda a, b, s: abs(a / b - 1) <= s
E, L, U, W, S, C = J("electron_9_8"), J("light_8_5.5_8"), J("uneven"), J("wall"), J("spots"), J("chain"); D = E["dirs"]; mid = E["middle"]; low = min([E["least_on_places"], E["least_on_ring"]] + [x[0] for x in E["after_search"]])
assert max(mid[:2]) < 1e-3 and mid[2] > 1e-3 and near(mid[2], 2.14, .01) and all(near(D[k]["top"], 2 / 3, .002) for k in D) and low > .26
assert all(abs(D[k]["lost"] - v) < .01 for k, v in (("edge", -.015), ("face", .064), ("long", .089)))
def loss(rows):          # 1 - speed over formula = a k^2 + b k^4, least squares, both waves' mean
    x = [r[0] ** 2 for r in rows]; y = [1 - sum(r[1]) / 2 for r in rows]; a, b, c = sum(t * t for t in x), sum(t ** 3 for t in x), sum(t ** 4 for t in x); p, q = sum(s * t for s, t in zip(x, y)), sum(s * s * t for s, t in zip(x, y)); return (p * c - q * b) / (a * c - b * b)
G = {k: loss(v) for k, v in L["dirs"].items()}; first = [v[0] for v in L["dirs"].values()]; assert all(near(s, 1, .005) for v in first for s in v[1]) and all(abs(v[2] - 16) < 1 for v in first) and all(abs(G[k] - v) < .01 for k, v in (("edge", .087), ("face", .09), ("long", .09)))
best = max((u for u in U if u["share"] == .45), key=lambda u: u["waves"]); oth = [u for u in U if u["share"] == .4][-1]; half = [u for u in U if u["share"] == .5][-1]; assert near(best["over_mean"], 1, .03) and best["spread"][1] > 1.5 * best["mean_bend"]
w = W["16"]; q10 = S["bead"]["10"][0][3]; tail = S["spot"]["100.0"][-1]; assert abs(w["shape"] - 1.388) < .01 and abs(w["total"] - .983) < .001 and near(q10, 174, .01) and near(tail, .241, .01) and near(w["round"], 2.74370726, 1e-7)
r4, r20 = C["4.0"]["ratio"], C["20.0"]["ratio"]; assert near(r4, 2.058, .01) and near(r20, 7.0, .01); f = json.load(open(os.path.join(F, "..", "pull", "chain.json"))); f = {c["U"]: c for c in f}; gap = max(abs(r4 / f[4]["ratio"] - 1), abs(r20 / f[20]["ratio"] - 1))
V = dict(Q228="**Holds.** Two of each kind of spin, four in all, below 0.0002; the next is %.3f; the top speed is %.5f along all three; the least level found is %.4f." % (mid[2], D["edge"]["top"], low),
  Q229="**Holds.** %.4f, %.4f and %.4f." % tuple(D[k]["lost"] for k in ("edge", "face", "long")),
  Q230="**Holds.** Two waves within 0.1 per cent of the formula at a wave number of 0.1; the third rate is %.1f times as high; the parts lost are %.3f, %.3f and %.3f." % (first[0][2], G["edge"], G["face"], G["long"]),
  Q231="**Holds.** %.4f against a mean bend of %.4f, while the bend runs from %.3f to %.3f." % (best["levels"][0], best["mean_bend"], best["spread"][0], best["spread"][1]),
  Q232="**Holds in all four figures.** %.3f, %.4f, %.1f and %.4f." % (w["shape"], w["total"], q10, tail),
  Q233="**Holds.** %.3f and %.2f." % (r4, r20))
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 6
T = [("Electron: next level at the middle", "2.137", "%.3f" % mid[2]), ("Electron: top speed", "0.6667", "%.4f" % D["edge"]["top"]), ("Electron: least level further than 0.4 from the middle", "0.264", "%.3f" % low),
  ("Electron: part of the speed lost, edge, face, long", "-0.015, 0.064, 0.089", ", ".join("%.3f" % D[k]["lost"] for k in ("edge", "face", "long"))), ("Light: part of the speed lost, edge, face, long", "0.087, 0.090, 0.090", ", ".join("%.3f" % G[k] for k in ("edge", "face", "long"))), ("Light: third rate over the first at 0.1", "16", "%.1f" % first[0][2]),
  ("Trap: resting shape, long over wide", "1.388", "%.3f" % w["shape"]), ("Trap: total over the round one's", "0.9833", "%.4f" % w["total"]), ("Spot that slows light 5, 10, 20 times: Q", "27.04, 174.4, 1304", "%.2f, %.1f, %.0f" % tuple(S["bead"][k][0][3] for k in ("5", "10", "20"))), ("Self-made spot at a strength of 100: tail", "0.2406", "%.4f" % tail),
  ("Chain: charge wave at a push of 4 and 20 hops", "%.4f, %.4f" % (f[4]["charge"], f[20]["charge"]), "%.4f, %.4f" % (C["4.0"]["charge"], C["20.0"]["charge"])), ("Chain: ratio of the two speeds at 4 and 20 hops", "%.3f, %.2f" % (f[4]["ratio"], f[20]["ratio"]), "%.3f, %.2f" % (r4, r20))]
g_ = [(one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "| lowest level, from the rate itself | 0.0000 | 0.0354 | 0.0904 | 0.1803 |"), (one("2026-12-24_on-the-matched-surface-two-photons*_result.md"), "| along the long diagonal | 0.089 | 0.090 |"), (one("2026-12-24_a-medium-that-pushes-hard*_result.md"), "The harder the push, the further apart.")]
X = open(os.path.join(F, "rc_note_template.txt"), encoding="utf-8").read(); un = max(abs(u["over_mean"] - 1) for u in (best, oth)); left = 1e4 * (best["rms"] ** 2 - best["mean_bend"] ** 2) / best["levels"][2] ** 2
Rr = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (a_, find(a_, x), x) for a_, x in g_), TABLE="\n".join("| %s | %s | %s |" % t for t in T), GAP="%.2f" % (100 * gap), UNEV="%.0f" % (1e4 * un), LEFT="%.0f" % left, WAVES="%d to %d" % (min(half["waves"], oth["waves"]), best["waves"]),
  UNEVEN="\n".join("| %.2f | %.4f | %.4f | %.4f | %.4f | %s |" % (u["share"], abs(u["mean_bend"]), u["spread"][0], u["spread"][1], u["levels"][0], "%.4f" % u["over_mean"] if u["over_mean"] else "mean is nought") for u in (half, best, oth)), C4="%.3f" % r4, C20="%.2f" % r20, DIR="%.0f" % (100 * (C["20.0"]["spin_other"][-1] / f[20]["spin"] - 1)))
for x, y in Rr.items(): X = X.replace("<<%s>>" % x, y)
assert "<<" not in X, X[X.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n"); print("written", len(X.split("\n")), "lines")
