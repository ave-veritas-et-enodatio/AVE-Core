"""Write the roll-and-agree result note from stored output.
Usage: both_mknote.py <prereg> <out> <prereg_commit> <repo root>   (reads both_tests.json and both_T5_list.json beside it)"""
import json, re, sys, os, math, collections
H = os.path.dirname(os.path.abspath(__file__)); B = json.load(open(os.path.join(H, "both_tests.json"))); L = json.load(open(os.path.join(H, "both_T5_list.json")))
prereg, outp, commit, root = sys.argv[1:5]; F = {}
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: F[m.group(1)] = m.group(2)
assert len(F) == 8, sorted(F)
fz = lambda k: f'- Frozen ({k}): "{F[k]}"'
f2 = lambda v: f"{v:.2f}"; f3 = lambda v: f"{v:.3f}"; f4 = lambda v: f"{v:.4f}"
def sci(x, d=1):
    s = f"{x:.{d}e}"; a, e = s.split("e"); return f"{a}e{int(e)}"
assert B["T1_holds"] and B["T2_holds"] and B["T3_holds"] and B["S1"] == "KEPT BY ROLLING, WEIGHED BY AGREEMENT, WHICH AGREEMENT ALONE LETS GO"
n7 = B["arrangements"]["seven"]; n8 = B["arrangements"]["eight"]; T1, T2, T3, T4, T5, T6, T7 = (B[k] for k in ("T1", "T2", "T3", "T4", "T5", "T6", "T7"))
t1rows = "\n".join(f"| {m} | {f4(T1[m]['energy'])} | {sci(T1[m]['greatest_first_difference'])} | {T1[m]['two_valued_form_round_the_chain']} | {f2(T2[m]['least_second_difference'])} | {T2[m]['number_below_minus_1e_7']} | {f2(T3[m]['least'])} | {f2(T3[m]['median'])} | {f2(T3[m]['greatest'])} |" for m in ("1", "2", "3"))
e = [T1[m]["energy"] for m in ("1", "2", "3")]
ch = T4["centres_held"]; al = T4["alone"]
half = [d for d in L if d["every_turn_nothing_or_a_half_turn"]]; oth = [d for d in L if not d["every_turn_nothing_or_a_half_turn"]]
by = collections.defaultdict(lambda: [0, 0, set(), set()])
for d in half:
    r = by[round(d["energy"])]; r[0] += 1; r[1] += d["times_found"]; r[2].add(d["contacts_that_differ"]); r[3].add(d["second_differences_below_minus_1e_7"])
assert all(len(r[2]) == 1 and 2*list(r[2])[0] == k for k, r in by.items())
halfrows = "\n".join(f"| {k} | {list(r[2])[0]} | {r[0]} | {r[1]} | {min(r[3])} to {max(r[3])} |" for k, r in sorted(by.items()))
en_o = sorted(set(round(d["energy"], 6) for d in oth)); en_all = sorted(set(round(d["energy"], 6) for d in L))
flat = sum(d["second_differences_within_1e_7_of_zero"] > 6 for d in L); negmin = min(d["second_differences_below_minus_1e_7"] for d in L); least = min(L, key=lambda d: d["energy"])
rev = sum(d["sign_round_the_chain"] == "reversed" for d in L); unc = sum(d["sign_round_the_chain"] == "unchanged" for d in L)
t6rows = "\n".join(f"| {k[0].upper() + k[1:]} | {f4(v['energy'])} | {'yes' if v['no_load'] else 'no'} | {f2(v['least_second_difference_of_agreement_alone'] + 0.0 if abs(v['least_second_difference_of_agreement_alone']) > 5e-3 else 0.0)} | {f2(v['second_difference_along_the_free_motion_min_max'][0])} to {f2(v['second_difference_along_the_free_motion_min_max'][1])} | {v['cases_below_minus_1e_7']} of {v['cases']} | {'kept' if v['kept_by_the_two_rules_together'] else 'not kept'} |" for k, v in T6.items())
def only(d): assert len(d) == 1; return list(d.items())[0]
t7rows = "\n".join(f"| {k[0].upper() + k[1:]} | {v['cages']} | {f2(v['least_second_difference_min_max'][0])} to {f2(v['least_second_difference_min_max'][1])} | {only(v['motions_that_cost_nothing'])[0]} in {only(v['motions_that_cost_nothing'])[1]} of {v['cages']} | {only(v['motions_rolling_alone_leaves'])[0]} | {v['motions_agreement_alone_leaves']} |" for k, v in T7.items())
def find(f, ex):
    Ls = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(Ls) if ex in l]; assert h, (f, ex); return h[0]
C7 = "research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_result.md"; c7 = "| F | 1 | 0.0000 | 600 of 600 | 3 | all 0° | all 0° |"
RR = "research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_result.md"; rr = "| Seven round one | centres held | 24 | 28 | 24 | 4 | 0 |"
D1 = "research/2026-12-21_derivation-01-small-signal-wave-equation_result.md"; d1 = "- Any grip at all on twist or roll gives the wave a rest frequency, which for light is a"
src = f'- `{C7}`:{find(C7, c7)}: "{c7}"\n- `{RR}`:{find(RR, rr)}: "{rr}"\n- `{D1}`:{find(D1, d1)}: "{d1}"'
PR = os.path.relpath(prereg, root)
note = f'''# Roll and agree together on the cage: wound patterns that press on nothing are kept by rolling and weighed by agreement, and so is every pattern on a long list; nothing picks one, and the weights stand within a factor of five

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Closed-form first and second
differences of a fixed energy at fixed patterns, the rolling tables of the earlier cage
steps, eigenvalues of fixed matrices, least-squares solutions, and static searches. No
engine code, nothing stepped in time, no KB or manuscript edit, no claim minted, no
matrix row, no status changed.

Prereg-file: {PR}
Prereg-commit: {commit}

**What this is.** The result of the paper step Grant chose by decision card on
2026-12-23 14:00Z, "Roll and agree together". The earlier note fixed the two rules, the
reading that joins them, the patterns, the tests and the verdict rule, and was committed
before its tests were run. It declares that T1 was worked by head and that under exact
rolling every pattern is kept, so the holding of T1 and T3 confirms that reasoning and
is not a discovery. What was not known beforehand: the figures of T3, all of T4, the
list of T5, which wound patterns eight keeps (T6), and the figures of T7. Every figure
below is filled by script from stored output.

**Tags.** Kind: energies and stability of defined patterns under two rules at once.
Where: one cage of seven to nine spheres (local, three grains across). How fast: static.
How strong: the patterns are large (half turns); the tests of keeping are small signal
about them. Depends on our net: not on the net; the srs net has no trapped sphere and
only even closed chains.

**Labels.** *Grant*, *Mine*, *Standard*, *Exact*: as in the other notes on this branch.
$J$ is the strength of agreement at one contact and is the unit of energy here; $d$ is
the diameter; $k_t$ is the stiffness of a rolling contact against slide. A **no-load**
pattern is one on which agreement puts no turning moment on any sphere. A **resting
state** is a no-load pattern that no small turn lowers.

## 0. Verdict

By the rule fixed beforehand: **{B["S1"]}.**

In plain words:

1. With both rules on the cage of seven there are wound patterns that press on no
   contact, each with one definite energy: {f2(e[0])}, {f2(e[1])} and {f2(e[2])} $J$ for one, two and three
   turns round the chain.
2. Agreement alone lets every one of them go. Rolling holds them, once its grip
   $k_t d^2/J$ is above a figure between {f2(min(T3[m]["least"] for m in T3))} and {f2(max(T3[m]["greatest"] for m in T3))}, depending on the pattern, the
   arrangement and how the pattern lies in the cage.
3. **Nothing picks the wound patterns out.** A search found {T5["groups"]:,} groups of no-load
   patterns (two of the wound ones among them) at {len(en_all)} distinct energies from {f2(en_all[0])} to {f2(en_all[-1])} $J$, many of them in
   continuous families, and under exact rolling every pattern at all is kept. The
   lightest found is one sphere turned half round, at {f2(least["energy"])} $J$.
4. The weights stand close: the three wound patterns as 1 : {f2(e[1]/e[0])} : {f2(e[2]/e[0])}, and the whole
   list within a factor of {en_all[-1]/en_all[0]:.1f}.
5. The (2,3) of the earlier notes is not a no-load pattern. Rolling holds it by force,
   and a cage taken alone can do so only if some of its contacts pull.

## 1. The tests, one by one

{fz("T1")}

{fz("T2")}

{fz("T3")}

**All three hold.**

| Turns $m$ | Energy, $J$ | Greatest first difference, $J$ | Two-valued form round the chain | Least second difference under agreement alone, $J$ | Number of lowering turns | Grip $k_t d^2/J$ needed: least | middle | greatest |
|---|---|---|---|---|---|---|---|---|
{t1rows}

The energies are $14J + 7J(1-\\cos(2\\pi m/7))$ exactly: 14 from the seven contacts with
the trapped sphere, each a half turn, and the rest from the winding. The grip is over
{T3["1"]["cases"]} cases for each $m$ ({n7} arrangements, 20 settings in space); just above the figure
no small turn lowers the pattern and just below it one does (checked on the stored
arrangement).

{fz("T4")}

The measure, which I had not fixed: {T4["measure"]}.
It hardly matters: the least is {f4(T4["root_sum_square_first_difference"])} $J$ against {f4(T4["over_random_frames_of_the_trapped_sphere_min_max"][0])} to {f2(T4["over_random_frames_of_the_trapped_sphere_min_max"][1])} over random frames
of the trapped sphere, and the moment on the trapped sphere itself is {sci(T4["turning_moment_on_the_trapped_sphere"])} $J$.

| The (2,3) of the earlier notes on seven round one | |
|---|---|
| Agreement energy | {f4(T4["energy"])} $J$ |
| Largest turning moment agreement puts on a sphere | {f3(T4["greatest_turning_moment_on_a_sphere"])} $J$ |
| Least second difference under agreement alone | {f2(T4["least_second_difference_of_agreement"])} $J$ |
| Centres held: greatest slide force at a contact | {f2(ch["greatest_slide_force"][0])} to {f2(ch["greatest_slide_force"][1])} $J/d$ |
| Centres held: greatest force put on a centre | {f2(ch["greatest_force_on_a_centre"][0])} to {f2(ch["greatest_force_on_a_centre"][1])} $J/d$ |
| Alone: greatest push at a contact | {f2(al["greatest_push"][0])} to {al["greatest_push"][1]:,.0f} $J/d$ |
| Alone: greatest pull at a contact | {f2(al["greatest_pull"][0])} to {al["greatest_pull"][1]:,.0f} $J/d$ |
| Alone: sum of the pushes | within {sci(max(abs(v) for v in al["sum_of_pushes"]))} of nothing |
| Alone: contacts that must pull, of 14 | {al["contacts_that_pull"][0]:.0f} to {al["contacts_that_pull"][1]:.0f} |

Over {T4["cases"]} cases. So a cage of spheres that only touch cannot hold this pattern alone:
at least {al["contacts_that_pull"][0]:.0f} contacts would have to pull, as the sum of the pushes being nothing
requires (declared beforehand). The largest forces, in the tens of thousands, I take to
come from arrangements near special positions; that was not checked.

{fz("T5")}

{T5["points_found"]} of {T5["starts"]} starts reached a no-load pattern; {T5["starts_that_did_not_reach_a_point"]} did not. They fall into {T5["groups"]} groups
at {len(en_all)} distinct energies. The whole list is stored with the scripts.

*Groups in which every turn is nothing or a half turn* ({len(half)} groups):

| Energy, $J$ | Contacts that differ | Groups | Times found | Lowering turns under agreement alone |
|---|---|---|---|---|
{halfrows}

These are the patterns foreseen by head: energy $2J$ for each contact that differs.

*Groups with other turns:* {len(oth)}, at {len(en_o)} distinct energies from {f4(en_o[0])} to {f4(en_o[-1])} $J$. In {flat} of
the {T5["groups"]} groups there are more than the six flat directions that the two common turns
give, so the pattern can be changed continuously at no cost in agreement: these are
families, and the grouping by turns cuts one family into many groups. The two-valued
form round the chain is reversed in {rev} groups and unchanged in {unc}, where it is defined.

**Every pattern found has at least {negmin} turn that lowers it under agreement alone.** That
agrees with the earlier result that all eight agreeing is the only resting state of F.

**The list is known to be incomplete.** The search did not reach the state in which all
agree (0 $J$) nor the wound pattern with one turn ({f4(e[0])} $J$), both of which are
no-load patterns; it did reach the wound patterns with two and three turns
({", ".join("yes" if v else "no" for v in T5["the_wound_patterns_of_T1_are_in_the_list"])} for $m$ = 1, 2, 3).

{fz("T6")}

| Pattern on eight round one | Energy, $J$ | No-load | Least second difference under agreement alone, $J$ | Second difference along the one motion rolling leaves, $J$ | Cases in which that motion lowers it | With both rules |
|---|---|---|---|---|---|---|
{t6rows}

So the one motion that rolling leaves free on eight does not let everything go. It
costs agreement energy at the all-agree state and at the patterns with one and two
turns, which eight therefore keeps; it lowers the patterns with three and four turns.

{fz("T7")}

| Cage | Arrangements | Least second difference of the two energies together, $J$ | Motions that cost nothing | Motions rolling alone leaves | Motions agreement alone leaves |
|---|---|---|---|---|---|
{t7rows}

With both rules every small turn costs, on all three cages. The three motions agreement
leaves (all turning together) are stopped by rolling, and the one motion rolling leaves
on eight is stopped by agreement.

{fz("S1")}

## 2. What it means (mine; his to rule)

- **The two halves fit, as hoped.** The earlier steps found a weight without a hold
  (agreement) and a hold without a weight (rolling). Put together under the reading
  that the frame is the sphere's own orientation, a pattern has both.
- **But the hold is indiscriminate.** Rolling keeps whatever is put on the cage, and
  agreement gives each thing a weight. The wound patterns are a few members of a long
  list. There is no smallest wound object here and no reason for one count of turns
  over another. If this were the electron's lock, the lightest thing it kept would be
  one sphere turned half round.
- **No large ratio.** The no-load energies found lie between {f2(en_all[0])} and {f2(en_all[-1])} $J$. Nothing
  like the muon's ratio is on offer, and it was not tested.
- **The (2,3) of the earlier notes is not among the no-load patterns.** It can be held
  by rolling, by force at the contacts, and then it presses on whatever holds the
  centres.
- **Eight behaves better than expected.** Its one free motion does not undo the lighter
  wound patterns.
- **Both rules cannot be the medium's law for light.** T7 is the cage's version of what
  the first derivation found for the medium: with any grip on rolling as well as on
  agreement, every small turn costs, so a wave of turning has a rest frequency
  (Sources). This step is about what a cage would do if it had both; it does not make
  that medium.

## 3. Asked while this was being written

*Grant* (typed, 2026-12-23 14:55Z): "What’s the value of strain from the engine mode, or
how hard it’s pushed in supported, actually just the locking energy versus the actual
rest mass being separate intuitively from first principles, what does the energy making
the lock make sense for it to come from and represent"

He was answered, with the warning that it had not been checked on this branch: keep the
two separate; the lock is a hold and not a store; the rest mass is the trapped wave; the
energy of closing a cavity comes from the bulk, as pressure times volume, and is the
stress that holds the thing together; and the ratio of the two is fixed by the balance.

Checked against this branch (*mine*):

- **The lock is a hold and not a store: agrees with three results.** Rolling holds any
  pattern and gives it no energy (the rolling-contact result). The locked seven keeps no
  strain alone (the cage-store result). And here the springs of rolling are seated at
  the pattern and carry nothing; all the weight is agreement's.
- **The bulk's share is fixed by the balance: agrees with the algebra of the
  trapped-wave step** (its test P7, which held): at the balance the bulk's share is one
  third of the wave's energy under a steady pressure, one half under a skin tension,
  and nothing if the size cannot give. Which of these the bulk does is not derived.
- **Where the energy of making a lock comes from: not worked on this branch.** No step
  here forms a lock; every step starts with the pattern in place. Two things should be
  kept apart: the energy *in* the lock, which is none for a rolling lock, and the work
  of *making* it, which is unknown.
- The engine's stored strain value was not looked up.

## 4. Limits

One law of agreement (F) and one reading of how the rules join. Centres held for the
tests of keeping; a hold is assumed and not supplied. The search of T5 is incomplete.
The grip figures depend on the arrangement and on how the pattern lies in the cage.
Nothing here was audited by anyone but me.

## 5. For Grant

1. Whether touching voxels roll, agree, or both, is still his to rule. This step shows
   what both together would do on a cage.
2. If both: what picks one pattern from the list.
3. Whether the frame is the sphere's own orientation, the reading used here.

## Sources

{src}
'''
open(outp, "w", encoding="utf-8").write(note); print("written", len(note.split("\n")), "lines")
