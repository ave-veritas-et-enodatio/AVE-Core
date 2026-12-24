"""Fills the first-pass result note of the step on one port locked to one neighbor, from the saved outputs in this folder.
Usage: pair_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda p: json.load(open(os.path.join(F, "pair_%s.json" % p)))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
def sci(v, n=1): m, e = (("%." + str(n) + "e") % abs(v)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
low = {}; [low.update(J("gap%d" % i)["Q40"]["nearest_level_to_nought"]) for i in range(3)]; near = {n: J("near%d" % n)["Q41"] for n in (6, 8, 10)}; c = J("cost"); b = J("ball")["Q45"]["rows"]
assert len(low) == 54 and min(low.values()) > 0.3 - 1e-9 and all(r["voxel_cut_off_levels_at_the_ripple"] == 2 and r["pair_shut"] > 1e-4 for r in near.values()) and all(r["strength_within_3_d"] < 0.5 for r in near.values()) and all(c[k]["holds"] for k in ("Q42", "Q43", "Q44")) and sum(r["lowest_level"] < 1e-9 for r in b) == 4
V = dict(
 Q40="**Holds, at the wrong level** (bookkeeping). 54 nets of 1024 voxels; the nearest level is 0.3 away to %s." % sci(0.3 - min(low.values())),
 Q41="**Fails in its last clause, and at the wrong level.** The counts hold: none for the pair, two in the net round the lone voxel. Within 3 diameters those two have only %s of their strength on blocks of 432, 1024 and 2000 voxels: with lines of meeting levels they spread." % ", ".join("%.2f" % near[n]["strength_within_3_d"] for n in (6, 8, 10)),
 Q42="**Holds, for a sea half full, which is not the right one.** %.2f hop, %s electrons." % (c["Q42"]["cost_in_hops"], sci(c["Q42"]["cost_in_electron_weights"])),
 Q43="**Holds** (bookkeeping).",
 Q44="**Holds, for a sea half full.** Levels at %.3f hops for a ripple of 0.3; cost %.1f hops." % (max(c["Q44"]["levels_of_the_pair"]), c["Q44"]["cost_in_hops"]),
 Q45="**Fails.** Four of the six balls have levels at nought itself, on or near the surface, and the other two at 0.06 and 0.05 $\\hbar c$ over the radius. No push at this level.")
fz = []
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 6
H = one("2026-12-23_both-hands*_result.md"); L = one("2026-12-23_linking-the-two-hands-a-ripple*_result.md")
g = [(H, "| diamond | lines at half filling | passes (§3) | passes at 120° only |"), (H, "- **Diamond.** The cone's speed is $2/\\sqrt3 = 1.1547$."), (L, "level alternating between the two colours has no first-order action on the meeting space")]
S = "\n".join(['- `%s`:%d: "%s"' % (f, find(f, e), e.replace("**", "")) for f, e in g])
T = open(os.path.join(F, "pair_note_template.txt"), encoding="utf-8").read()
for x, y in dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES=S).items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
