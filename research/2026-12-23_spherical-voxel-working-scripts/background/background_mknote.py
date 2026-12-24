"""Fills the two result notes of the step on what makes and holds the background, from the saved outputs in this folder.
Usage: background_mknote.py <folder of outputs> <repository root> <clock> <prereg 1> <commit 1> <out 1> <prereg 2> <commit 2> <out 2>"""
import sys, re, os, json, glob, math
F, root, clock, p1, c1, o1, p2, c2, o2 = sys.argv[1:10]
J = lambda n: json.load(open(os.path.join(F, n)))
t = J("background_tests.json"); S = [r for i in range(3) for r in J("background_search_%d.json" % i)["rows"]]; L = J("linkage_tests.json"); XL = J("linkage_extra_levels.json"); XH = J("linkage_extra_hold.json"); XS = J("linkage_extra_search.json"); E = J("linkage_edge.json")
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l]; assert h, (f, exc); return h[0]
def sci(v, n=1):
    m, e = (("%." + str(n) + "e") % abs(v)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
def sources(g): return "\n".join(["Carried from the branch:", ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e.strip().replace("**", "")) for f, e in g])
def fill(tmpl, out, prereg, commit, verdict, kv):
    fz = []
    for l in open(prereg, encoding="utf-8").read().split("\n"):
        m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
        if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), verdict[m.group(1)]))
    assert len(fz) == len(verdict)
    T = open(os.path.join(F, tmpl), encoding="utf-8").read()
    for a, b in dict(kv, CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz)).items(): T = T.replace("<<%s>>" % a, b)
    assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T); print("written", os.path.basename(out)[:60], len(T.split("\n")), "lines")
# ---------------------------------------------------------------- first note
assert all(t["Q%d" % i]["holds"] for i in (1, 2, 3, 4, 6)); gap = max(r["gap"] for r in S); assert len(S) == 72 and gap < 0.01
b = t["Q4"]["rows"]; C = list(t["Q6"]["C_hops_per_contact_of_the_axis"].values())
v1 = dict(
 Q1="**Holds.** Half a turn in all three: %.4f hops a sphere against %.4f with none; %.4f hops for each ring." % (t["Q1"]["rows"][0]["sea_energy_per_sphere"][-1], t["Q1"]["rows"][-1]["sea_energy_per_sphere"][-1], t["Q1"]["gain_per_ring"]),
 Q2="**Holds; it was open.** %.4f against %.4f with none, and %.4f for the six patterns with two kinds at half a turn; %.4f hops for each ring." % (t["Q2"]["rows"][0]["sea_energy_per_sphere"][-1], t["Q2"]["rows"][-1]["sea_energy_per_sphere"][-1], t["Q2"]["rows"][1]["sea_energy_per_sphere"][-1], t["Q2"]["gain_of_all_half_over_none_per_ring"]),
 Q3="**Holds.** None: %.4f; the next is %.4f." % (t["Q3"]["rows"][0]["sea_energy_per_sphere"][-1], t["Q3"]["rows"][1]["sea_energy_per_sphere"][-1]),
 Q4="**Holds.** %.0f times on the cosine law and %.0f times on the straight one; they would match at a fine-structure constant of %.1f and %.1f." % (b["simple cubic, cosine"]["price_over_gain"], b["simple cubic, straight"]["price_over_gain"], b["simple cubic, cosine"]["alpha_at_which_they_match"], b["simple cubic, straight"]["alpha_at_which_they_match"]),
 Q5="**Holds; it was open.** 72 starts; the largest least gap is %s hops." % sci(gap),
 Q6="**Holds.** $C$ lies between %.4f and %.4f hops for each contact of the axis, a spread of %.2f per cent." % (min(C), max(C), 100 * t["Q6"]["spread"]))
rows = []
for k, n, lab in (("Q1", "simple cubic, half", "of three kinds of square"), ("Q2", "diamond, a quarter", "of four kinds of six-ring"), ("Q3", "ours, half", "of six kinds of ten-ring")):
    seen = {}
    for r in t[k]["rows"]: seen.setdefault(r["number_of_half_turn_kinds"], []).append(r["sea_energy_per_sphere"][-1])
    for m, e in seen.items():
        assert max(e) - min(e) < 1e-5; rows.append("| %s | half a turn in %s %s (%d alike) | %.4f |" % (n, "none" if m == 0 else m, lab, len(e), e[0]))
bill = ["| %s | %s | %.1f | %.4f | %.0f | %.1f |" % (k.split(", ")[0], k.split(", ")[1], x["price_hbarc_over_d"], x["gain_hbarc_over_d"], x["price_over_gain"], x["alpha_at_which_they_match"]) for k, x in b.items()]
HR = one("2026-12-23_both-hands-at-one-level-found*_result.md"); CR = one("2026-12-23_a-voxel-with-a-core-the-exchange*_result.md"); PR = one("2026-12-23_a-phase-in-the-link-a-phase-with*_result.md")
fill("angles_note_template.txt", o1, p1, c1, v1, dict(R_SC="%.0f" % b["simple cubic, cosine"]["price_over_gain"], R_DI="%.0f" % b["diamond, cosine"]["price_over_gain"], A_SC="%.0f" % b["simple cubic, cosine"]["alpha_at_which_they_match"], A_DI="%.0f" % b["diamond, cosine"]["alpha_at_which_they_match"],
     NSTART="72", GAP=sci(gap), CC="%.3f" % (sum(C) / 4), ROWS="\n".join(rows), BILL="\n".join(bill), SOURCES=sources([(HR, "| (a) hop that makes the cone's speed light's, in $\\hbar c/d$ | 0.5000 | 0.8660 | 0.3536 |"), (PR, "5. **The phase must sit off the contacts.** A phase on the contacts themselves has no")])))
# ---------------------------------------------------------------- second note
assert all(L[q]["holds"] for q in ("Q7", "Q8", "Q10", "Q11", "Q12")); assert max(x["largest_difference"] for x in XL.values()) < 1e-10 and all(x["best_laying"] == "(0.5, 0.5, 0.5)" for x in XL.values())
srs = L["Q8"]["rows"]["srs"]["closes_at"]; assert len(srs) == 1 and abs(srs[0]["degrees"] - 109.4712) < 1e-3 and srs[0]["sign_by_ring"] == [1] * 6
assert round(sum(E["lower"]) / 2, 1) == 44.5 and round(sum(E["upper"]) / 2, 1) == 191.3
for d in (80, 100, 140, 160):
    for N in (2, 4): x = XS["block %d, own twist %d" % (N, d)]; assert abs(x["least_found_per_sphere"] - x["closed_state"]) < 1e-9
for d in (50, 60): x = XS["block 4, own twist %d" % d]; assert x["least_found_per_sphere"] < min(x["closed_state"], x["not_turned"]) - 0.1
KMS = 3.15576e7 / 3.0856776e19; dr = [h * KMS for h in (67.4, 73.5)]; la = (1.8 + 1.96 * 2.5) * 1e-19; lm = (8 + 1.96 * 36) * 1e-18; assert dr[0] / la > 1000 and dr[0] / lm > 1000 and round(la * 1e19, 1) == 6.7 and round(lm * 1e17, 1) == 7.9
q12 = L["Q12"]; rx = L["reported_expansion"]; sel = [r for r in L["Q10"]["rows"]["diamond"]["rows"] if 100 <= r["own_twist"] <= 140]
v2 = dict(
 Q7="**Holds** (algebra). 0, 0, 0 for the directed number; 1, 1, 1 for the twist with turns only; 0 and 0 with mirrors, and our net has 24 turns and no mirror.",
 Q8="**Holds.** 180.0000 and 120.0000 degrees, reversed on every ring. On our net the rings close at 109.4712 degrees only, and there every ring returns the unit as it was.",
 Q9="**Holds, once the half turns are laid the same way through the doubled cell** (section 7). Largest differences %s and %s hops at 50 wave vectors." % (sci(XL["simple cubic"]["largest_difference"]), sci(XL["diamond"]["largest_difference"])),
 Q10="**Holds; it was open.** No push on any sphere; no stiffness below nought and exactly three at nought at every one of the nine settings; energy %.2f to %.2f $K$ a sphere against %.2f to %.2f not turned. The full range is 44.5 to 191.3 degrees (*added after*)." % (min(r["energy"] for r in sel), max(r["energy"] for r in sel), min(r["energy_not_turned"] for r in sel), max(r["energy_not_turned"] for r in sel)),
 Q11="**Holds.** One at each of the three places half-way along the zone where two of the three reciprocal steps are halved; three also when not turned.",
 Q12="**Holds.** (a) At most %s of the churn rate. (b) Handed ones turn, at least %s of it; mirror-symmetric ones do not. (c) The largest value of the square over the product is %.2f." % (sci(q12["balance_largest_turning_over_churn"]), sci(q12["driven_least_turning_over_churn"]), q12["largest_of_J2_over_D_sigma"]),
 Q13="**Holds.** %s times for the first and %s times for the second, at the lower of the two expansion rates." % (sci(dr[0] / la, 0), sci(dr[0] / lm, 0)))
ex = 2.59e-15 / 0.0403; leave = ex / (120 * dr[1]) * 3.15576e7
fill("linkage_note_template.txt", o2, p2, c2, v2, dict(EXACT=sci(ex, 0), LEAVE="%.0f" % leave, RATIO=sci(rx["rate_ratio"]), BAL="$10^{-14}$", DA=sci(dr[0] / la, 0), DM=sci(dr[0] / lm, 0), LOSE=sci(rx["seconds_to_lose_one_radian"], 0),
     SOURCES=sources([(HR, "ring comes back as itself with a minus sign, to $5.0\\times10^{-16}$ (*added after*). So these are"), (HR, "after*). It grows in proportion: 0.1047 and 0.0403 hops for each degree."), (CR, "a sphere carries a turn about the same line, in the same proportion, in every")])))
print("leave", leave, "exact", ex)
