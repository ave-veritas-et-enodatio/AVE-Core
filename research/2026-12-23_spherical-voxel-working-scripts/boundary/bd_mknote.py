"""Fills the result note of the step on what the boundary alone can say, from the saved outputs in this folder.
Usage: bd_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json")))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
E, S, U, L = J("electron"), J("store"), J("shut"), J("light"); FIVE = [("plain", .5), ("plain", .45), ("cubic", .45), ("uneven", .5), ("uneven", .45)]
last = lambda D, k, s: [d for d in D if d["kind"] == k and d["share"] == s][-1]; e = {f: last(E, *f) for f in FIVE}; s = {f: last(S, *f) for f in FIVE}; cutup = last(S, "plain", .05)
for f in FIVE: assert s[f]["main"][0] > .5 * s[f]["main"][2]
assert max(abs(x) for x in cutup["main"]) < 1e-3 * .6
li = {f: [v for d in s[f]["speeds"].values() for v in d] for f in FIVE}; el = {f: [d["top"] for d in e[f]["dirs"].values()] for f in FIVE}; mean = lambda v: sum(v) / len(v); spread = lambda v: (max(v) - min(v)) / mean(v)
p, c, u5, u = FIVE[1], FIVE[2], FIVE[3], FIVE[4]; dl, de = mean(li[c]) / mean(li[p]) - 1, 1 - mean(el[c]) / mean(el[p]); assert 0 < dl < .02 and 0 < de < .01 and all(spread(v[f]) < .005 for v in (li, el) for f in (p, c)) and spread(li[u]) > .01 and spread(el[u]) > .01
off = {f: abs(mean(e[f]["middle"][:2]) - abs(e[f]["mean_bend"])) for f in FIVE}; assert max(off.values()) < .0035
apart = {f: [d["apart"] for d in e[f]["dirs"].values()] for f in FIVE}; assert max(max(apart[f]) for f in FIVE[:3]) < 1e-4 and min(min(apart[f]) for f in FIVE[3:]) > 3e-4
pair = lambda m: max(abs(m[i + 1] - m[i]) for i in (0, 2)); gaps = {f: pair(e[f]["middle"]) for f in FIVE}; bi = max(d[1] / d[0] - 1 for d in s[u]["speeds"].values())
sh = {(k["share"], k["open"]): k["carried"] for k in U}; v = lambda q: sh[q] ** -.5; half, ratio = v((.5, "gaps")), v((.45, "gaps")) / v((.45, "voxels")); assert abs(half / 1.58 - 1) > .03 and abs(ratio / .887 - 1) < .03 and abs(v((.5, "voxels")) / half - 1) < .01
fl = L[-1]; worst = max(abs(a / b - 1) for d in ("edge", "face", "long") for a, b in zip(fl["dirs"][d]["speeds"], s[u]["speeds"][d])); third = [x["third"] for x in fl["dirs"].values()]; assert worst < .01 and min(third) > 10
V = dict(Q234="**Holds,** and could hardly fail. The least store is %.2f of the largest at worst; with the voxels cut apart all three are nought." % min(s[f]["main"][0] / s[f]["main"][2] for f in FIVE),
  Q235="**Fails in its first part.** Light's speed moves by %.1f per cent and the electron's by %.1f, both less than I had said. The rest holds: alike in every direction on plain and cubic, and on the uneven film spread by %.1f and %.1f per cent." % (100 * dl, 100 * de, 100 * spread(li[u]), 100 * spread(el[u])),
  Q236="**Holds,** and with room to spare: the largest miss is %.4f." % max(off.values()),
  Q237="**Second half holds; the first is not reached on the uneven films.** At a wave number of 0.3 the pair stays together to three parts in a million on plain and cubic, and parts by %.0f to %.0f per cent on the uneven films. At the middle the pairs on the uneven films are still %.4f apart with 283 waves, against %.4f with 65, and the lowest pair on the film at 0.50 is 0.8 per cent of its own small level apart." % (100 * min(min(apart[f]) for f in FIVE[3:]), 100 * max(max(apart[f]) for f in FIVE[3:]), gaps[u5], pair([x for x in E if (x["kind"], x["share"]) == u5][0]["middle"])),
  Q238="**Fails in its first figure.** There are still two free waves whichever side is shut, and at 0.50 the side makes no difference. But they run %.2f times as fast and not 1.58. The last figure is %.3f and holds." % (half, ratio),
  Q239="**Holds.** The largest miss is %.1f per cent; the third rate is %.1f to %.1f times as high." % (100 * worst, min(third), max(third)))
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 6
rng = lambda v: "%.3f" % mean(v) if spread(v) < .002 else "%.3f to %.3f" % (min(v), max(v)); g_ = [(one("2026-12-24_on-the-matched-surface-light-stays-free*_result.md"), "Light's magnetic part has to pass through voxels and gaps."), (one("2026-12-24_todays-main-results-stand*_result.md"), "So the weight does not need an even bend."), (one("2026-12-24_one-electron-on-the-voxels*_result.md"), "needs a wall whose two sides send it back half a turn apart")]
X = open(os.path.join(F, "bd_note_template.txt"), encoding="utf-8").read()
Rr = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (a_, find(a_, x), x) for a_, x in g_), DL="%.1f" % (100 * dl), DE="%.1f" % (100 * de), BI="%.1f" % (100 * bi), PART="%.0f" % (100 * max(max(apart[f]) for f in FIVE[3:])), PAIRGAP="%.4f" % max(gaps[u5], gaps[u]),
  FILMS="\n".join("| %s | %.2f | %.2f | %.4f | %.4f | %s | %s |" % (f[0], f[1], e[f]["rms"], abs(e[f]["mean_bend"]), mean(e[f]["middle"][:2]), rng(li[f]), rng(el[f])) for f in FIVE), SHUT="\n".join("| %.2f | %s | %.3f | %.2f |" % (a, b, sh[(a, b)], v((a, b))) for a in (.5, .45) for b in ("gaps", "voxels")))
for x, y in Rr.items(): X = X.replace("<<%s>>" % x, y)
assert "<<" not in X, X[X.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n"); print("written", len(X.split("\n")), "lines")
