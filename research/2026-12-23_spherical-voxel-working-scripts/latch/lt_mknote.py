"""Fills the result note on the electron's latch, from the saved outputs in this folder. Usage: lt_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json")))
def find(f, exc): h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
B, P, R, G = J("block")["shares"], J("plain"), J("rest"), J("pull_20_1")["level, and how deep the pull has to be, and how many levels come at once"]; add = [x["one end adds"] for x in B]; pull = G["-0.499"][0]; c = R["circulation about one axis, the two spins"]; big = R["largest it could be"]; ways = R["turning stopped: lowest level, states in it"][1]
assert [x["share"] for x in B] == [1, .75, .5, .25, 0] and all(b > a for a, b in zip(add, add[1:])) and abs(add[-1] - B[-1]["bare cost"]) < .01 and all(abs(x["count"] - 1) < 1e-9 for x in B)
assert 40.5 < P["first comes for nothing at a cost of"] < 42.5 and P["dearer by, share"] < .25 and R["net flow through the contacts, largest"] < 1e-9 and abs(c[0] + c[1]) < 1e-9 and c[1] / big > .1 and ways >= 12 and not 8 < pull < 40 and abs(pull - J("pull_16_1")[list(J("pull_16_1"))[0]]["-0.499"][0]) < .01
V = dict(Q277="**Holds.** " + ", ".join("%.2f" % x for x in add[:-1]) + " and %.2f." % add[-1], Q278="**Holds.** %.2f, which is %.2f or %.0f per cent dearer." % (P["first comes for nothing at a cost of"], P["dearer by"], 100 * P["dearer by, share"]), Q279="**Holds.** %.0e; %.2f of the largest; %d states." % (R["net flow through the contacts, largest"], c[1] / big, ways), Q280="**Fails.** %.2f, and not 8. The count far away stays." % pull)
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 4
C = [(one("2026-12-25_where-lines-break-by-themselves*_result.md"), "the lightest state of a plain end is single, has no spin and lies 3.515 lower than the lightest with the minus"), (one("2026-12-25_several-lines-on-every-contact*_result.md"), "One ring of four grains, all states of ends and lines, worked exactly."), (one("2026-12-25_one-supply-for-every-part-keeps*_result.md"), "Its weight")][:2]
part = R["how the level comes about"]
X_ = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (a, find(a, e), e) for a, e in C), PULL="%.1f" % pull, DEAR="%.0f" % (100 * P["dearer by, share"]), NEED="%.1f" % P["first comes for nothing at a cost of"], CIRC="%.2f" % (c[1] / big), WAYS="Twenty-four" if ways == 24 else str(ways),
  BLOCK="\n".join("| %s | %.2f | %.0f | %.2f |" % ({1: "all", .75: "three quarters", .5: "one half", .25: "one quarter", 0: "none"}[x["share"]], x["one end adds"], x["count"], x["where the end's charge sits"][2]) for x in B), PARTS="\n".join("| %s | %s |" % (k, ("%+.2f" % v).replace("-", "$-$")) for k, v in part.items()))
X = open(os.path.join(F, "lt_note_template.txt"), encoding="utf-8").read()
for x, y in X_.items(): assert "<<%s>>" % x in X, x; X = X.replace("<<%s>>" % x, y)
assert "<<" not in X, X[X.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n"); print("written", len(X.split("\n")), "lines")
