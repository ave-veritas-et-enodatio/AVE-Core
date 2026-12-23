"""Write the trapped-wave result note from stored output.
Usage: wave_mknote.py <prereg> <out> <prereg_commit> <first_commit> <repo root>   (reads wave_tests.json, wave_extra.json, published_table_check.json beside it)"""
import json, re, sys, os, math
H = os.path.dirname(os.path.abspath(__file__)); J = json.load(open(os.path.join(H, "wave_tests.json"))); X = json.load(open(os.path.join(H, "wave_extra.json"))); PB = json.load(open(os.path.join(H, "published_table_check.json")))
prereg, outp, commit, first, root = sys.argv[1:6]
F = {}
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: F[m.group(1)] = m.group(2)
assert len(F) == 15, sorted(F)
fz = lambda k: f'- Frozen ({k}): "{F[k]}"'
def sci(x, d=1):
    s = f"{x:.{d}e}"; a, e = s.split("e"); return f"{a}e{int(e)}"
lst = lambda v: ", ".join(str(i) for i in v); f2 = lambda v: f"{v:.2f}"; f3 = lambda v: f"{v:.3f}"; pc = lambda v: f"{100*v:.1f}%"
n7 = J["arrangements"]["seven"]; n8 = J["arrangements"]["eight"]
for k in ("P1_holds", "P2_holds", "P3_holds", "P6_holds", "P7_holds", "P9_holds", "Q1_holds"): assert J[k], k
assert not J["Q2_holds"] and J["S1"] == "THE CAGE PICKS A WHOLE NUMBER AND NO SCALE, AND THE CAGE ALONE DOES NOT PUSH BACK"
P1, P2, P3, P4, P5, P6, P8, Q2, Q3 = (J[k] for k in ("P1", "P2", "P3", "P4", "P5", "P6", "P8", "Q2", "Q3"))
assert P1["V"]["arrangements_as_expected"] == n7 and P1["S"]["arrangements_as_expected"] == n7 and P3["seven"] == n7 and P3["eight"] == n8
def lowest(c): i = next(i for i, v in enumerate(c) if v > 0); return i + 1, c[i]
def p4(key):
    d = P4[key]; b = d["about_best_axis"]; return d, b
sv, bv = p4("seven_V"); ss, bs = p4("seven_S"); av, bav = p4("antiprism_V"); as_, bas = p4("antiprism_S")
shares = lambda b: ", ".join(f"m = {m}: {100*v:.1f}%" for m, v in enumerate(b["share_by_m"]) if v > 0.0005)
p5rows = "\n".join(f"| {l} | {d['patterns']} | {f2(d['least_greatest_motion_at_a_contact_over_rms'])} | {f2(d['least_root_mean_square_motion_at_the_contacts_over_rms'])} |" for l, d in P5.items())
s7 = P6["seven"]; s8 = P6["eight"]; sa = P6["antiprism"]; assert s7["taken_up"] == n7 and s8["taken_up"] == 0 and sa["remainder"] < 1e-9
x2 = X["X2"]["greatest_move_per_unit_swelling"]
def p8rows():
    names = dict(seven_V="Seven round one, twisting", seven_S="Seven round one, one number", antiprism_V="Antiprism, twisting", antiprism_S="Antiprism, one number"); r = []
    for k, nm in names.items():
        d = P8[k]
        for case, key in (("size cannot give", "size_cannot_give"), ("steady pressure", "steady_pressure"), ("skin tension", "skin_tension")):
            r.append(f"| {nm} | {lst(d['levels'])} | {case} | " + " : ".join(f2(v) for v in d[key]) + " |")
    return "\n".join(r)
mu = P8["for_the_muons_ratio_the_pure_number_would_be_times_the_lowest"]
def q3rows():
    r = []
    for cg, nm in (("seven", "Seven round one"), ("antiprism", "Antiprism")):
        d = Q3[f"{cg}_twisting"]; r.append(f"| {nm} | twisting | none | {lst(d['levels'])} | " + " : ".join(f2(v) for v in d["over_lowest"]) + " | |")
        d = Q3[f"{cg}_one_number"]; r.append(f"| {nm} | one number | none | {lst(d['levels'])} | " + " : ".join(f2(v) for v in d["over_lowest"]) + " | |")
        for kap in ("0.5", "1.0", "3.0"):
            d = Q3[f"{cg}_mixed_kappa_{kap}"]
            r.append(f"| {nm} | mixed, lower family | {kap} | {lst(d['levels'])} | " + " : ".join(f"{v:.4f}" for v in d["lower_over_lowest"]) + f" | lowest is {pc(d['lowest_lower_rate_as_a_share_of_its_ceiling'])} of its ceiling |")
            r.append(f"| {nm} | mixed, upper family | {kap} | {lst(d['levels'])} | " + " : ".join(f2(v) for v in d["upper_over_lowest"]) + f" | lowest upper is {f2(d['lowest_upper_over_lowest_lower'])} times lowest lower |")
    return "\n".join(r)
x1 = X["X1"]; odd = x1["arrangements_off_with_zero_at_1e_9"]; assert len(odd) == 1 and x1["arrangements_as_expected_with_zero_at_1e_12"] == n7; odd = odd[0]
assert Q2["arrangements_as_expected"] == n7 - 1 and Q2["antiprism"] == Q2["expected_antiprism"]
wk = odd["weakest_condition_over_strongest"]; offs = [abs(r[k]) for r in PB["rows"] for k in ("lower_off", "upper_off") if r[k] is not None]; offs_s = sorted(offs)
assert offs_s[-2] < 5e-4 and offs_s[-1] > 1e-2; n5 = next(r for r in PB["rows"] if r["n"] == 5)
def find(f, ex):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if ex in l]; assert h, (f, ex); return h[0]
CS = "research/2026-12-23_what-a-locked-cage-can-store-a-contact-that-re-seats-and-what-is-kept_result.md"
c1 = "| Seven round one (201 arrangements) | 14 | 4 in 201 of 201 | 0 in 201 of 201 | 0 | 0 |"; c2 = "| Eight round one (201 arrangements) | 16 | 6 in 201 of 201 | 1 in 201 of 201 | 1 | 1 |"
src = f'- `{CS}`:{find(CS, c1)}: "{c1}"\n- same file :{find(CS, c2)}: "{c2}"'
PR = os.path.relpath(prereg, root)
note = f'''# A trapped wave on the inner voxel's surface: each kind of wave gets a lowest whole number from the cage and no scale; the cage of seven alone does not push back; neighbouring patterns weigh nearly alike

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Ranks and null vectors of fixed tables
of surface harmonics at fixed contact points, exact rational algebra, quadrature, and
static searches for a direction or a least value. No engine code, nothing stepped in
time, no KB or manuscript edit, no claim minted, no matrix row, no status changed.

Prereg-file: {PR}
Prereg-commit: {commit}

**What this is.** The result of the paper step Grant asked for in typed words on
2026-12-23 ("Yes let’s pursue this next, Les define") and widened three times in spoken
words the same hour. The definition fixed tests P1 to P10 in commit `{first[:7]}`, and
Q1 to Q3 in a dated section added before any test was worked (the commit named above).
The definition declares that P1, P2, P3, P6, P7 and P9 were expected by head, so their
holding confirms that reasoning and is not a discovery. What was not known beforehand:
the figures of P4 and P5, what eight round one does in P6, the size of the moves in P6,
the figures of Q3, and that Q2 would fail. Every figure below is filled by script from
stored output.

**Tags.** Kind: counts and rates of the wave patterns of a defined object. Where: the
surface of one sphere inside a cage of seven to nine spheres (local, three grains
across). How fast: rates in units of the surface speed over the radius, which is not
derived; at rest. How strong: small signal; the balance of pushes is second order in the
wave's strength. Depends on our net: not on the net; the srs net has no trapped sphere.

**Labels.** *Grant*, *Mine*, *Standard*, *Exact*: as in the other notes on this branch.
An **untouched** pattern has no motion at any contact. **Twisting**, **mixed** and **one
number** are the kinds of wave of the definition's section 9. The **antiprism** is six
round one in two triangles on opposite sides, the smallest full lock found so far.

## 0. Verdict

By the rule fixed beforehand: **{J["S1"]}.**

The second verdict line, on the kinds, is **not awarded by its letter**: Q2 fails in one
arrangement of {n7}. The cause was found afterwards and is in §4. The table of kinds is
given in §3, as that line's rule asks when Q2 fails.

In plain words:

1. Each kind of wave has patterns the cage does not touch. The cage decides the lowest
   whole number at which they begin, by how many contacts it has and whether they sit
   opposite one another, and it decides nothing else.
2. No scale comes out. Every rate is a pure number times the surface speed over the
   radius.
3. The cage of seven taken alone takes up a swelling of the trapped sphere with no force
   at any contact, in {s7["taken_up"]} of {s7["of"]} arrangements. Eight round one, which
   is not locked, does push back, in {s8["of"] - s8["taken_up"]} of {s8["of"]}.
4. Neighbouring patterns weigh nearly alike: ratios of 1.1 to 1.4 between next levels,
   whatever the bulk pushes with. Nothing here is near the muon's 206.77.
5. The moving-pattern test P10 is not yet applicable, and is not counted as passed.

## 1. Asked while this was being worked

*Grant* (typed, 2026-12-23 14:34Z): "That last major sentence, rolling grips squeezing as
much as twisting… Is that not how inductance and capacitance scales relatively linear
together?"

Answered (*mine*): not the same fact, though a true one sits beside it. That rolling
holds squeezing as much as twisting is a statement about the contact: a spot of the
surface that cannot slide cannot move along the surface in any direction, so the contact
ends both kinds of wave alike. How inductance and capacitance grow with size is a
statement about the cavity: for any one kind, their product grows as the size squared,
so the rate falls as one over the size (in a line or a cell each grows with the length,
as $\\mu_0\\ell$ and $\\epsilon_0\\ell$ do in the corpus). That is the rule the balance of
pushes uses, and it holds for every kind. Where the two kinds differ, in those terms:
they move one surface, so they share one inertia, one inductance; twisting leans on the
shear stiffness and squeezing on the area stiffness, two capacitances. Their ratio is
the pure number $\\kappa$ of §3. **Open: what, if anything, fixes $\\kappa$.**

*Grant* (spoken, machine-transcribed; may be misheard; 14:44Z to 14:45Z): "With the wave
pattern of the 7, not including the inner voxel, right, only on the outside of the
spheres, not on the total surfaces of them."; "Or would it encapsulate all of them except
where the contact points are made?"; "And that's if it was the exclusion of the inner
voxels -1 coefficient of reflection, right? Like, I don't know if there's some boundary
conditions where, because we have to have lossless propagation, right? So if our outer
surfaces don't make contact with any of the other spheres that it's gliding through, then
there would have to be some sort of repelling force. Or basically what we're saying is
the -1 coefficient of reflection of Pauli exclusion. What would that imply for the inner
voxel versus the outer voxels of our hypothetical electron here?" He was answered: the
whole surface of each sphere, with the contacts as pins; that $-1$ means a node at the
wall, which for the inner voxel fixes its patterns; that the bulk-facing sides of the
outer seven would be mirrors off which the bulk's waves bounce and press inward; and
that Pauli's sign comes from swapping two electrons, so that tying it to a reflection is
a hypothesis. He said: "Fair enough. Let's also make sure we've been documenting
appropriately."

Those answers, checked (*mine*). None of this is tested in this note.

- **The whole surface: right.** A closed surface has no edge between an outward side and
  an inward side, so nothing keeps a wave to one of them; the contacts are spots that
  are held. In the definition the cage spheres are rigid and carry no wave; a wave on
  them is a variant that is not defined. By head only: an outer sphere of seven round
  one has three contacts inside the cage, so by the counts of §2 its lowest untouched
  patterns would be at level 3 (twisting) and level 2 (one number) if those three were
  all that touched it. It also touches the bulk, which is not defined, so no count can
  be given.
- **$-1$ and a node: right, and already in the definition** (its O4 puts his "short" at
  each contact). The untouched patterns of this result are exactly the patterns with a
  node at every contact. They pass nothing through a contact, so in the small-signal
  model they lose nothing.
- **Mirrors pressed inward by the bulk's waves: not to be assumed.** A wave thrown back
  by a wall does press on it (*standard*). Which way the sum presses depends on what
  waves there are inside and outside. The nearest published case is a warning:
  Casimir's model of the electron as a conducting shell held together by the pressure of
  the vacuum's own waves, and Boyer's calculation of it (Phys. Rev. 174, 1764 (1968); a
  lecture page retrieved 2026-12-23), which gave the coefficient 0.09235 with the sign
  opposite to the one presumed; I recall that as the shell being pushed outward. So this
  is one candidate for what the bulk pushes with, and it has to be derived.
- **Exclusion as a reflection of $-1$: a hypothesis, with one exact case behind it.**
  Pauli's sign is the sign under the exchange of two like particles (*standard*). In one
  dimension the two are the same thing: particles that throw one another back with $-1$
  behave exactly as excluded ones (*standard*, from memory: Girardeau 1960). In three
  dimensions they are not, since two particles can pass round one another. On this
  branch the sign that gives exclusion was put in by hand (the result of 2026-12-22).
- **Gliding without loss** is the moving pattern, which is not defined: test P10.

## 2. The tests, one by one

{fz("P1")}

**Holds.** Untouched patterns at levels 1 to 12, twisting: {lst(P1["V"]["stored_arrangement"])}; one number:
{lst(P1["S"]["stored_arrangement"])}; the same in {P1["V"]["arrangements_as_expected"]} of {n7} and {P1["S"]["arrangements_as_expected"]} of {n7} arrangements.

{fz("P2")}

**Holds.** Antiprism, twisting: {lst(P2["V"]["antiprism"])}; one number: {lst(P2["S"]["antiprism"])}.
The prism, whose contacts are not opposite, has twisting: {lst(P2["V"]["prism"])}; one number:
{lst(P2["S"]["prism"])}; so its lowest are level {lowest(P2["V"]["prism"])[0]} and level {lowest(P2["S"]["prism"])[0]}. (Whether the prism locks was not
tested; it is here only to show what opposite contacts do.) Eight round one, for
comparison: twisting {lst(J["eight_counts"]["V"]["zigzag"])}; one number {lst(J["eight_counts"]["S"]["zigzag"])}; the same in all {n8}.

{fz("P3")}

**Holds.** No untouched pattern at level 1 in {P3["seven"]} of {n7} sevens, {P3["eight"]} of {n8} eights, the
antiprism or the prism. (For eight this is no lock: its one free motion turns the
outer spheres and leaves the trapped one still.)

{fz("P4")}

| Cage | Kind | Lowest untouched level | Patterns there | Rate in $v/R$ | Shares by waves round the best axis | Two or more from level |
|---|---|---|---|---|---|---|
| Seven round one (stored) | twisting | {sv["lowest_level"]} | {sv["patterns_there"]} | $\\sqrt{{{sv["rate_squared"]}}}$ = {f3(sv["rate_in_v_over_R"])} | {shares(bv)} | {sv["lowest_level_with_two_or_more"]} ({sv["patterns_at_that_level"]} patterns) |
| Seven round one (stored) | one number | {ss["lowest_level"]} | {ss["patterns_there"]} | $\\sqrt{{{ss["rate_squared"]}}}$ = {f3(ss["rate_in_v_over_R"])} | {shares(bs)} | {ss["lowest_level_with_two_or_more"]} ({ss["patterns_at_that_level"]}) |
| Antiprism | twisting | {av["lowest_level"]} | {av["patterns_there"]} | $\\sqrt{{{av["rate_squared"]}}}$ = {f3(av["rate_in_v_over_R"])} | {shares(bav)} | {av["lowest_level_with_two_or_more"]} ({av["patterns_at_that_level"]}) |
| Antiprism | one number | {as_["lowest_level"]} | {as_["patterns_there"]} | $\\sqrt{{{as_["rate_squared"]}}}$ = {f3(as_["rate_in_v_over_R"])} | {shares(bas)} | {as_["lowest_level_with_two_or_more"]} ({as_["patterns_at_that_level"]}) |

On the antiprism the best axis is its threefold axis (cosine {f3(av["cosine_of_best_axis_with_the_threefold_axis"])} and {f3(as_["cosine_of_best_axis_with_the_threefold_axis"])}). On
seven round one no axis gathers the pattern into one count of waves: the best holds
{pc(bv["largest_share"])} (twisting) and {pc(bs["largest_share"])} (one number).

{fz("P5")}

| Level | Patterns | Least greatest motion at a contact, over the surface's root-mean-square motion | Least root-mean-square motion at the seven contacts, over the same |
|---|---|---|---|
{p5rows}

So below the first untouched level there are patterns that nearly miss the contacts: at
level 6 one moves at the worst contact only {pc(P5["6"]["least_greatest_motion_at_a_contact_over_rms"])} of its typical motion. The first column
comes from a static search and may not be the least there is.

{fz("P6")}

**Holds, and eight does the opposite.**

| Cage, alone, trapped sphere held still | Taken up with no force | Kept strains | Greatest move of an outer sphere per unit of swelling |
|---|---|---|---|
| Seven round one ({n7} arrangements) | {s7["taken_up"]} of {s7["of"]} (greatest remainder {sci(s7["greatest_remainder"])}) | 0 | {f2(s7["greatest_move_min_max"][0])} to {s7["greatest_move_min_max"][1]:.0f}; stored arrangement {f2(s7["greatest_move_stored"])} |
| Antiprism | yes (remainder {sci(sa["remainder"])}) | 0 | {f3(sa["greatest_move"])} |
| Eight round one ({n8} arrangements) | {s8["taken_up"]} of {s8["of"]} (remainder {f3(s8["remainder_min_max"][0])} to {f2(s8["remainder_min_max"][1])} of a demand of size 2.83) | 1 | not taken up; the share of the demand that falls on its one kept strain is {pc(s8["share_of_the_demand_along_kept_min_max"][0])} to {pc(s8["share_of_the_demand_along_kept_min_max"][1])} |

{fz("P7")}

**Holds** ({J["P7"]["cases_checked"]} exact cases, {J["P7"]["failures"]} failures). Bookkeeping: an identity.

{fz("P8")}

| Cage and kind | Levels | What the bulk pushes with | Weights over the lowest |
|---|---|---|---|
{p8rows()}

For the muon's ratio the pure number would have to be {mu["size_cannot_give"]:.0f}, {mu["steady_pressure"]:,.0f} or {mu["skin_tension"]:,.0f} times
the lowest, in the three cases.

{fz("P9")}

**Holds** ({J["P9"]["speeds_checked"]} speeds, exact; {J["P9"]["failures"]} failures). Bookkeeping: identities of standard relativity.

{fz("P10")}

**Not yet applicable.** The pattern as defined has no way to move. Not counted as passed.

{fz("S1")}

{fz("Q1")}

**Holds.** Worst difference {sci(J["Q1"]["worst_difference_as_a_share"])} over {J["Q1"]["cases"]} cases. So the by-head rates stand.

{fz("Q2")}

**Fails by its letter.** As expected in {Q2["arrangements_as_expected"]} of {n7} arrangements of seven and on the
antiprism ({lst(Q2["antiprism"])} at levels 1 to 14). In one arrangement the count is one
higher from level 10 on: {lst(Q2["others"][0])}. See §4.

{fz("Q3")}

| Cage | Kind | $\\kappa$ | Five lowest untouched levels | Rates over the lowest | |
|---|---|---|---|---|---|
{q3rows()}

For the mixed kind on seven round one only four levels are given, not five: its tables
were built to level 14 and its untouched patterns begin at 11.

{fz("S2")}

## 3. The kinds side by side, as found

| Kind | Squared rate at level $l$, in $(v/R)^2$ | Free pure number | Lowest untouched: seven round one | antiprism | Spread of rates over its lowest untouched levels (seven; five levels, four for the mixed kind) | In-surface speeds |
|---|---|---|---|---|---|---|
| Twisting | $(l-1)(l+2)$ (Q1) | none | {lowest(P1["V"]["stored_arrangement"])[1]} at $l$ = {lowest(P1["V"]["stored_arrangement"])[0]} | {lowest(P2["V"]["antiprism"])[1]} at $l$ = {lowest(P2["V"]["antiprism"])[0]} | 1 to {f2(Q3["seven_twisting"]["over_lowest"][-1])} | one |
| Mixed, lower family | lesser root of the equation of Q1 | $\\kappa$ | {lowest(Q2["stored_arrangement"])[1]} at $l$ = {lowest(Q2["stored_arrangement"])[0]} | {lowest(Q2["antiprism"])[1]} at $l$ = {lowest(Q2["antiprism"])[0]} | 1 to {Q3["seven_mixed_kappa_1.0"]["lower_over_lowest"][-1]:.4f} at $\\kappa = 1$ | none at high $l$: it levels off |
| Mixed, upper family | greater root | $\\kappa$ | the same | the same | 1 to {f2(Q3["seven_mixed_kappa_1.0"]["upper_over_lowest"][-1])} at $\\kappa = 1$ | one, $\\sqrt{{\\kappa+1}}$ times the twisting speed |
| One number | $l(l+1)$ | none | {lowest(P1["S"]["stored_arrangement"])[1]} at $l$ = {lowest(P1["S"]["stored_arrangement"])[0]} | {lowest(P2["S"]["antiprism"])[1]} at $l$ = {lowest(P2["S"]["antiprism"])[0]} | 1 to {f2(Q3["seven_one_number"]["over_lowest"][-1])} | one |

## 4. Added after the tests were worked

1. **Why Q2 failed in one arrangement.** In arrangement {odd["arrangement"]} two of the seven contacts are
   {odd["angle_short_of_opposite_in_degrees"]:.3f} of a degree short of opposite. Exactly opposite contacts repeat one another's
   conditions (that is the antiprism's count). This near, one condition is left with
   {sci(wk["10"])} to {sci(wk["14"])} of the strength of the strongest, below the $10^{{-9}}$ I had fixed
   as zero, so it was counted as gone; the next weakest there is {sci(odd["next_weakest_over_strongest_at_l_10"])}. With the zero
   set at $10^{{-12}}$ all {x1["arrangements_as_expected_with_zero_at_1e_12"]} of {x1["of"]} come out as expected. The next nearest arrangement is
   {x1["angle_short_of_opposite_next_nearest_in_degrees"]:.2f} of a degree short and counted as expected. So the count of Q2 is right for
   contacts in general position, and my line was wrong to say "every": a nearly opposite
   pair leaves a pattern that is all but untouched one level lower. *Lesson:* a count
   over "every arrangement" has to say what happens near the special positions, and fix
   its zero with that in mind.
2. **How far the cage of seven moves when the trapped sphere swells.** Per unit of
   swelling the farthest outer sphere moves {f2(x2["least"])} at the least, {f2(x2["median"])} in the middle
   arrangement, {f2(x2["three_quarters"])} at the three-quarter mark, and more than 100 in {x2["above_100"]} of {x2["of"]}
   (greatest {x2["greatest"]:.0f}). So the cage gives way to a swelling with no force but with large
   moves, and "first order" here means swellings small against a tenth of the diameter
   at best.
3. **The rates against a published table.** {len(offs)} entries of a published membrane-theory
   table for a thin spherical shell (§5), scaled to its breathing rate: {len(offs) - 1} agree with
   the formula of Q1 to within {sci(offs_s[-2])}; one, the lower rate at $n = 5$, is printed as
   {n5["published_lower"]} where the formula gives {f2(n5["mine_lower"])} and the printed column itself is not smooth
   (236.56, 239.56, 247.37). I take that entry for a misprint; that is my reading.

## 5. Published, retrieved after the tests were worked

- **Thin spherical shells.** A structural benchmark page (retrieved 2026-12-23) tabulates
  membrane-theory rates for a thin spherical shell and cites Lamb, Proc. London Math.
  Soc. 14 (1882) 50; Baker, J. Acoust. Soc. Am. 33 (1961) 1749; Silbiger, the same
  journal 34 (1962) 862; and Kalnins, the same journal 36 (1964) 74, on the effect of
  bending. Its table is the one used in §4 item 3: two families at each level, the lower
  approaching a limit, a rate of zero at $n = 1$ in the lower family. The papers
  themselves were not read.
- **Dirac's 1962 model.** An encyclopedia page on the Dirac membrane (retrieved
  2026-12-23): a charged membrane whose electric repulsion is balanced by its tension,
  meant "to explain the mass of the muon as an excitation of the ground state
  corresponding to an electron", the first excitation coming out at "about a quarter of
  the observed muon mass". That agrees with the 53 I recalled. So the nearest published
  attempt at his thought, a ratio of weights from the patterns of one balanced cavity,
  missed by a factor of four. The paper itself was not read.
- **The muon does not drop to the electron by giving off light.** MEG II (arXiv
  2504.15711, 2025; abstract retrieved): the share of muons decaying to an electron and
  a photon is below $1.5\\times10^{{-13}}$ at 90% confidence.
- **From memory, not retrieved today:** the bag model's weights as the pure number to
  the power 3/4; Poincaré's stresses and the 4/3; the slowing of fast muons' decay to
  about a part in a thousand; that a point does not hold a wave in two dimensions.

## 6. What it means (mine; his to rule)

- **The cage counts and does nothing else.** It sets the lowest untouched level by the
  number of its contacts and by whether they are opposite: 7 and 4 on seven round one, 8
  and 4 on eight, 6 and 3 on the prism, 3 and 2 on the antiprism (twisting and one
  number), 11 and 5 for the mixed kind.
- **The three and the two on the antiprism.** On the smallest lock the lowest untouched
  twisting pattern is at level 3 and is {pc(bav["share_by_m"][3])} three waves round the threefold axis; the
  lowest of the one-number kind are at level 2 and are {pc(bas["share_by_m"][2])} two waves round it. This was
  seen by head and declared before the tests, and it is **not leaned on**: the two
  belong to different kinds of wave, they are the least whole numbers whose patterns
  outnumber the conditions, and seven round one gives 7 and 4 by the same count.
- **The locked cage does not push back and the unlocked one does.** With the result on
  what a cage can store this is one fact seen twice: seven round one keeps no strain
  alone, so it meets any demand by moving; eight keeps one strain, and a swelling loads
  it. So a wave pushing outward inside the locked seven is resisted by the bulk and by
  nothing nearer, which is the picture in his spoken words, and the cage is the
  go-between that fixes the count.
- **Ratios.** Every kind puts its neighbouring untouched patterns within a factor of
  about 1.1 to 1.4 of each other, and the balance brings them nearer still. The lower
  family of the mixed kind is the extreme: its untouched patterns lie within
  {100*(1 - Q3["seven_mixed_kappa_1.0"]["lowest_lower_rate_as_a_share_of_its_ceiling"]):.1f}% of one ceiling at $\\kappa = 1$. A ratio like the muon's does not come from two
  neighbouring patterns of one such cavity. What could still give a large ratio, none of
  it worked here: two cavities or two sizes; touched patterns, whose rates hang on the
  contact's size; a ladder of whole numbers of quanta, which can meet any figure and so
  means nothing.
- **The moving test would choose between the kinds.** A skin that can both shear and
  squeeze has two speeds in its surface, the squeezing one $\\sqrt{{\\kappa+1}}$ times the
  other, and they cannot be equal in a skin that holds its shape. If everything in the
  object must run at the speed of light (P10, first condition), at most one of them
  can. Twisting and the one-number kind have one speed each.
- **Still true from the definition:** if the wave runs at the speed of light the cavity
  is the electron's size and not the grain's; a grain-sized cavity needs a surface speed
  of about $10^{{-16}}c$.

## 7. Limits

Untouched patterns only: the touched ones need a contact size and were not worked.
Contacts are points. The cage spheres are rigid and do not carry the wave. P6 is first
order in the swelling. The arrangements are the same {n7} and {n8} as in the earlier cage
steps. One threshold for zero, $10^{{-9}}$, was fixed beforehand and is what failed Q2.
The mixed kind has no stiffness against bending. Nothing here was audited by anyone but
me.

## 8. For Grant

1. Which kind the entrained wave is, or whether that is to be left to the contact test.
2. What the bulk pushes with, and so whether a sphere may change size.
3. Whether the wave runs at the speed of light. If so the cavity is the electron's size.
4. Whether a pair of levels on one sphere is what (2,3) means. Two windings it cannot be.
5. What fixes $\\kappa$, if the mixed kind is kept.

## Sources

{src}
'''
open(outp, "w", encoding="utf-8").write(note); print("written", len(note.split("\n")), "lines")
