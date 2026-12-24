"""Fills the result note of the step on fixed ports and seats, from the saved outputs in this folder.
Usage: seats_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; t = json.load(open(os.path.join(F, "seats_tests.json")))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
def sci(v, n=1): m, e = (("%." + str(n) + "e") % abs(v)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
assert all(t["Q%d" % n]["holds"] for n in range(35, 39)) and not t["Q39"]["holds"]; q39 = t["Q39"]; h = [x[1] for x in q39["half_turn_contacts_by_wrong_seat"]]; assert sorted(h) == [0] * 7 + [3] * 4 and q39["rings_flipped_of_twelve_added_after"] == {"120": [6] * 8, "180": [8] * 6}
f36, pt = t["Q36"], t["Q38"]["patches"]; a, b = f36["fade"]["0.05"], f36["fade"]["0.02"]
V = dict(
 Q35="**Holds** (bookkeeping). One free, eight at 120 degrees, three at 180; levels the same to %s hops; steps of -120, 0 and 120 about each of the four contacts." % sci(t["Q35"]["levels_differ_by"]),
 Q36="**Holds.** Read %.2f and %.2f diameters against %.2f and %.2f; at the least hold %s diameters, %.4f of the electron's length." % (a["read"], b["read"], a["formula"], b["formula"], sci(f36["reach_at_the_least_hold_in_d"]), f36["share_of_the_electrons_length"]),
 Q37="**Holds** (bookkeeping). Three axes and four for four ports; three axes and one for three flat ports.",
 Q38="**Holds.** Dearest single step in either patch %.0f $K$; dearest over every case of seats, 0 for the cosine law and 0 with a half turn at twice a third." % max(p["dearest_step"] for p in pt.values()),
 Q39="**Fails in its last clause.** 6 and 8 grips, at least %s electrons, and 12 of 44 all hold; but seven of the eleven wrong seats have no contact at half a turn." % sci(q39["weight_in_electrons"][0]))
fz = []
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 5
pat = "\n".join(["| patch | wrong seats | cost at the start | cost at the end | dearest single step | steps that cost and save nothing |", "|---|---|---|---|---|---|"] + ["| %s knot, rounded to seats | %d | %.0f $K$ | 0 | %.0f | %d |" % (k, p["wrong_seats"], p["cost_at_start_in_K"], p["dearest_step"], p["steps_that_cost_nothing"]) for k, p in pt.items()])
rch = "With a hold a turn fades as $e^{-r/\\lambda}/r$ with $\\lambda=d\\sqrt{2K/3P}$. At $P=4\\times10^{-26}K$ that is %s diameters. For waves at light's\nspeed $\\lambda$ is $\\hbar c$ over their rest energy, an identity. So to reach the electron's length the waves would have to be as light as the electron, and the\nhold no more than %s of the grip." % (sci(f36["reach_at_the_least_hold_in_d"]), sci(f36["hold_that_reaches_it"]))
A = one("2026-12-24_the-three-extra-waves-do-not*_result.md"); P = "manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/"; N = one("2026-12-24_neighboring-voxels-line-up*_result.md")
g = [(P + "finkelstein-misner-spin-half-derivation.md", "the rotation group of the K4 tetrahedral lattice is $T = A_4$, order 12"), (A, "- *And then the waves are gone.* A hold $P$ against sliding off the ports adds $P$ to every stiffness"), (N, "2. **The actor.** The electron is a whole count on this stage.")]
S = "\n".join(['- `%s`:%d: "%s"' % (f, find(f, e), e.replace("**", "")) for f, e in g])
T = open(os.path.join(F, "seats_note_template.txt"), encoding="utf-8").read()
for x, y in dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SAME=sci(t["Q35"]["levels_differ_by"]), REACH=rch, PATCHES=pat, WL=sci(q39["weight_in_electrons"][0]), SOURCES=S).items(): T = T.replace("<<%s>>" % x, y)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
