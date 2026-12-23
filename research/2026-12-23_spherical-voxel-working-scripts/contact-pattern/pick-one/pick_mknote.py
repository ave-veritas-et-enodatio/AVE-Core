"""Write the what-picks-one-pattern result note from stored output.
Usage: pick_mknote.py <prereg> <out> <prereg_commit> <repo root>   (reads pick_tests.json and pick_list.json beside it)"""
import json, re, sys, os, math
H = os.path.dirname(os.path.abspath(__file__)); B = json.load(open(os.path.join(H, "pick_tests.json"))); L = json.load(open(os.path.join(H, "pick_list.json")))["patterns"]
prereg, outp, commit, root = sys.argv[1:5]; F = {}
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: F[m.group(1)] = m.group(2)
assert len(F) == 7, sorted(F)
fz = lambda k: f'- Frozen ({k}): "{F[k]}"'
f2 = lambda v: f"{v:.2f}"; f3 = lambda v: f"{v:.3f}"; f4 = lambda v: f"{v:.4f}"; f1 = lambda v: f"{v:.1f}"
def sci(x, d=1):
    s = f"{x:.{d}e}"; a, e = s.split("e"); return f"{a}e{int(e)}"
V1, V2, V3, V4, V5, V6 = (B[k] for k in ("V1", "V2", "V3", "V4", "V5", "V6")); V6p = B["V6_with_the_patterns_of_B7_added"]; C = B["counts"]; SL = B["sign_reversed_levels"]
assert V1["holds"] and V2["holds"] and V3["holds"] and V4["holds"]
sg = V6["no load + sign"]; nl = V6["no load"]; ev = V6["no load + even"]; se = V6["no load + sign + even"]; sep = V6p["table"]["no load + sign + even"]
first = sg["lightest_level_holds"] == "one single pattern" and sg["groups_at_it"] == 1
added = nl["lightest_level_holds"] == "one single pattern" and abs(nl["lightest_level"] - 6) < 1e-6 and nl["groups_at_it"] == 1 and V5["lightest_level"] > 6 - 1e-6
assert first and added
verdict = "THE SIGN AND LEAST WEIGHT PICK ONE, ON AN INCOMPLETE LIST; WITHOUT THE SIGN THE LIGHTEST IS ONE SPHERE TURNED HALF ROUND"
pk = [d for d in L if d["sign_round_the_chain"] == -1 and abs(d["energy"] - sg["lightest_level"]) < 1e-6]; assert len(pk) == 1; pk = pk[0]
r0 = min(range(7), key=lambda j: pk["hub_turns"][j]); hub = [pk["hub_turns"][(r0 + j) % 7] for j in range(7)]; chn = [pk["chain_turns"][(r0 + j) % 7] for j in range(7)]
assert abs(hub[1] - hub[6]) < 1e-3 and abs(hub[2] - hub[5]) < 1e-3 and abs(hub[3] - hub[4]) < 1e-3 and abs(chn[0] - chn[6]) < 1e-3 and abs(chn[1] - chn[5]) < 1e-3 and abs(chn[2] - chn[4]) < 1e-3   # mirror about its first sphere
ce = [1 - math.cos(math.radians(v)) for v in hub + chn]; big = [e for v, e in zip(hub + chn, ce) if v > 140]; assert abs(sum(ce) - pk["energy"]) < 1e-3
pkrows = "\n".join(f"| {j} | {f2(hub[j])}° | {f2(chn[j])}° |" for j in range(7))
names = {"no load": "No load alone", "no load + rest": "with each contact at rest", "no load + sign": "with the sign reversed", "no load + even": "with even", "no load + rest + sign": "with each contact at rest and the sign reversed",
         "no load + rest + even": "with each contact at rest and even", "no load + sign + even": "with the sign reversed and even", "no load + rest + sign + even": "with all three"}
def row(k, v):
    if v is None: return f"| {names[k]} | 0 | 0 | 0 | none | | |"
    return f"| {names[k]} | {v['levels']} | {v['groups']:,} | {v['single_patterns']} | {f4(v['lightest_level'])} | {v['lightest_level_holds']} | {f4(v['lightest_single'])}{' (alone at its level)' if v['lightest_single_alone_at_its_level'] else ''} |"
v6rows = "\n".join(row(k, V6[k]) for k in names)
b7 = V4["built"]
def b7row(n, d):
    s = d["sign_round_the_chain"]; return f"| {n} | {f4(d['energy'])} | {sci(d['greatest_first_difference']) if d['greatest_first_difference'] > 0 else '0'} | {'yes' if d['even'] else 'no'} | {'single' if d['single'] else 'one of a family'} | {'reversed' if s == -1 else 'unchanged' if s == 1 else 'not defined'} | {d['below_zero']} | {V4['levels_found'].get(f'{round(d['energy'], 6) + 0.0:.6f}', 0)} | {'yes' if V5['patterns_of_B7_found'][n] else 'no'} |"
b7rows = "\n".join(b7row(n, d) for n, d in b7.items())
slrows = "\n".join(f"| {f4(r['level'])} | {r['groups']} | {r['single']} | {'yes' if r['every_hub_turn_a_half_turn'] else 'no'} |" for r in SL)
ps = V5["per_search"]; psrows = "\n".join(f"| {p['search']} | {p['points']:,} | {p['starts_that_did_not_reach_a_point']} | {p['levels']} | {p['levels_new_to_these_searches']} | {p['levels_not_in_the_stored_list']} |" for p in ps)
pts = sum(p["points"] for p in ps); missed = [n for n, v in V5["patterns_of_B7_found"].items() if not v]
m1 = b7["(c) wound, m = 1"]["energy"]; hill = b7["(d) the hill"]["energy"]
def find(f, ex):
    Lx = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(Lx) if ex in l]; assert h, (f, ex); return h[0]
RA = "research/2026-12-23_roll-and-agree-together-on-the-cage-kept-by-rolling-weighed-by-agreement-and-nothing-picked_result.md"; C7R = "research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_result.md"
cites = [(RA, "**The list is known to be incomplete.** The search did not reach the state in which all"), (C7R, "| F | 1 | 0.0000 | 600 of 600 | 3 | all 0° | all 0° |")]
src = "\n".join(f"- `{f}`:{find(f, ex)}: \"{ex}\"" for f, ex in cites)

body = f'''# What picks one pattern on the cage: the sign and least weight pick one, on an incomplete list, and it is not a wound one; without the sign the lightest is one sphere turned half round

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Counts, closed-form first and second
differences of a fixed energy at fixed patterns, eigenvalues of fixed matrices, and static
searches. No engine code, nothing stepped in time, no KB or manuscript edit, no claim
minted, no matrix row, no status changed.

Prereg-file: {prereg}
Prereg-commit: {commit}

**What this is.** The result of the paper step Grant chose by decision card on
2026-12-23 15:04Z, "What picks one pattern". The earlier note fixed the candidate rules,
the tests and the verdict rule, and was committed before its tests were run. It declares
that V1 is bookkeeping, that V3 and V4 were worked by head, and that the lightest stored
no-load pattern was already known. What was not known beforehand: the floor of V2, how
far the list reaches (V5), and what the sign leaves (V6). Every figure below is filled by
script from stored output.

**Tags.** Kind: rules of choice among the static patterns of a defined object, and counts
of what each leaves. Where: one cage of eight spheres (local, three grains). How fast:
static. How strong: large signal (half turns and whole turns). Depends on our net: not on
the net; that whole turns of a frame count only as odd or even holds on any net.

**Labels.** *Grant*, *Mine*, *Standard*, *Exact*: as in the other notes on this branch.
$J$ is the strength of agreement at one contact and the unit of energy; $d$ is the
diameter. A **no-load** pattern leans on no contact. A **single** pattern is not one of a
continuous family. **Sign reversed**: the two-valued form of the frames comes back
reversed once round the chain of seven, which on frames is the same as an odd number of
whole turns. **Even**: the pattern looks the same from every place on the chain. These
are the candidate rules of the earlier note; none is Grant's.

## 0. Verdict

By the rule fixed beforehand (S1): **{verdict}.**

1. **The sign cuts the long list to a short one.** Of {V5['groups']:,} groups of no-load
   patterns at {V5['levels']} levels, {C['sign_reversed']} have the sign reversed. Every one
   of the {C['sign_reversed']} is a single pattern with a level of its own, from
   {f4(SL[0]['level'])} to {f4(SL[-1]['level'])} $J$. The lightest, at {f4(sg['lightest_level'])} $J$,
   is alone at its level, so the sign with least weight picks it.
2. **What is picked is not a wound pattern.** It is uneven (§1, V6): three spheres of the
   chain close to the trapped sphere's frame, the next one on each side turned
   {f1(hub[2])}° from it, and the last two at {f1(hub[3])}° from it and {f1(chn[3])}° from
   each other. It is lighter than the pattern wound once ({f4(m1)} $J$) by
   {f2(m1 - sg['lightest_level'])} $J$. Nothing in it looks like two counts.
3. **The list is incomplete in a way that matters.** In {V5['starts']:,} starts the search
   never reached {len(missed) - 2} of the single no-load patterns that are known by
   construction: the state in which all agree, and the pattern wound once. So "lightest"
   stands only among what this search can reach. A floor is known: no pattern with the
   sign reversed can weigh less than {f4(V2['least_energy'])} $J$ (V2). Between that and
   {f4(sg['lightest_level'])} $J$ nothing is excluded.
4. **Without the sign, least weight picks the least defect:** one sphere of the chain
   turned half round, {f2(nl['lightest_level'])} $J$, single, alone at its level. The search
   reached it {nl['lightest_level_example']['times_found']} time in {V5['starts']:,} starts.
5. **Evenness picks the wound pattern, and is put in by hand.** With the sign reversed and
   even, the lightest is the pattern wound once. But no arrangement of seven round one
   can be even in space: the best motion that steps the chain one place misses by
   {f3(V3['misfit_seven_least'])} to {f3(V3['misfit_seven_greatest'])} $d$ (V3). Even alone picks
   the trapped sphere turned half round against all seven, {f2(ev['lightest_level'])} $J$.

Nothing here is carried into the other notes as settled.

## 1. The tests, one by one

{fz('V1')}
  - Outcome: HOLDS (bookkeeping). {V1['steps_taken']:,} steps taken on {V1['paths']} paths
    ({V1['steps_refused']:,} refused for coming near a half turn): {V1['sign_changes']} changes
    of any sign, {V1['product_mismatches']} cases where the chain's sign was not the product of
    the seven. {V1['sets_of_signs']} sets of signs, {V1['up_to_stepping_or_reversing']} up to
    stepping or reversing the chain, {V1['of_those_with_the_chain_sign_reversed']} of them with
    the chain's sign reversed. The paths started in {V1['kinds_met_at_the_starts']} different
    sets.

{fz('V2')}
  - Outcome: HOLDS. Least energy {f4(V2['least_energy'])} $J$, reached from
    {V2['starts_within_1e_6_of_it']} of {V2['starts']} starts. {V2['chain_contacts_at_a_half_turn']}
    contact of the chain is at a half turn there. Turns round the chain:
    {", ".join(f1(v) + "°" for v in V2['chain_turns'])}; to the trapped sphere:
    {", ".join(f1(v) + "°" for v in V2['hub_turns'])}. All these turns are about one axis:
    the chain is spread over one whole turn, with the half turn between the two spheres
    that stand at a right angle to the trapped one. It is not a no-load pattern (greatest
    first difference {f2(V2['greatest_first_difference'])} $J$): left to agreement alone it
    slides through the half turn and loses the sign. So no pattern with the sign reversed
    rests under agreement alone, as the earlier result had it (Sources).

{fz('V3')}
  - Outcome: HOLDS. Seven: misfit of the best motion from {f3(V3['misfit_seven_least'])} to
    {f3(V3['misfit_seven_greatest'])} $d$ over the {V3['arrangements']} arrangements, median
    {f3(V3['misfit_seven_median'])} $d$. The regular zigzag of eight: {sci(V3['zigzag_of_eight']['misfit'])} $d$,
    with its neighbours touching and its nearest others {f1(V3['zigzag_of_eight']['least_angle_between_others_deg'])}°
    apart. The figures of the argument by head: $\\sin\\rho$ = {f3(V3['by_head']['sin_rho'][0])},
    {f3(V3['by_head']['sin_rho'][1])}, {f3(V3['by_head']['sin_rho'][2])} for steps of one, two and
    three sevenths of a turn, and centres next to each other on the circle
    {f1(V3['by_head']['angle_between_centres_next_on_the_circle_deg'][1])}° and
    {f1(V3['by_head']['angle_between_centres_next_on_the_circle_deg'][2])}° apart for the last two.

{fz('V4')}
  - Outcome: HOLDS. The search inside the even patterns found {V4['points_found']:,} no-load
    points from {V4['starts']:,} starts, every one even by the test and every one at an
    expected energy ({V4['points_off_the_expected_energies']} off). The eight built patterns:

    | Pattern of B7 | Energy ($J$) | Greatest first difference | Even | Single | Sign round the chain | Second differences below zero | Times found inside the even patterns (its level) | Found by the searches of V5 |
    |---|---|---|---|---|---|---|---|---|
{chr(10).join("    " + r for r in b7rows.split(chr(10)))}

    The turn of (d) is {f2(V4['theta0_deg'])}°. Pattern (d) stands {f2(hill - m1)} $J$ above
    the pattern wound once, on the even path from it down to all agreeing. The two
    patterns (e) are members of a family, as the count by head said (four more flat
    directions than common turns).

{fz('V5')}
  - Outcome: reported.

    | Search | Points | Starts that reached none | Levels | Levels new to these searches | Levels not in the stored list |
    |---|---|---|---|---|---|
{chr(10).join("    " + r for r in psrows.split(chr(10)))}

    In all {pts:,} points in {V5['groups']:,} groups ({V5['groups_by_the_grouping_of_the_last_result']:,}
    by the grouping of the last result) at {V5['levels']} levels from {f2(V5['lightest_level'])}
    to {f2(V5['heaviest_level'])} $J$. All {V5['stored_levels_found_again']} of the {V5['stored_levels']}
    stored levels were found again, and {V5['levels_not_in_the_stored_list']} new one. {V5['single_patterns']}
    groups are single patterns; {V5['family_members']:,} are members of families, so the
    number of groups mostly counts how often families were sampled. The levels have nearly
    stopped growing, **and yet the search does not reach everything**: of the patterns of
    B7 it found (b), the wound patterns with $m = 2$ and $3$, and (d); it did not find all
    agreeing nor the pattern wound once. (The two patterns (e) lie in a family whose level
    was found; those two members were not.) A search of this kind looks for points where
    the first differences vanish and has no leaning toward light ones.

{fz('V6')}
  - Outcome: reported, in the list of V5.

    | Rules | Levels left | Groups left | Single patterns left | Lightest level ($J$) | It holds | Lightest single pattern ($J$) |
    |---|---|---|---|---|---|---|
{chr(10).join("    " + r for r in v6rows.split(chr(10)))}

    Of all groups: sign reversed {C['sign_reversed']}, unchanged {C['sign_unchanged']}, not
    defined (a contact of the chain at a half turn) {C['sign_not_defined']:,}; each contact
    at rest {C['each_contact_at_rest']}; even {C['even']}; with no contact at all at a half
    turn {C['inside_a_kind']}, in {C['kinds_met_inside']} of the 18 kinds.

    **The pattern the sign and least weight pick**, {f4(pk['energy'])} $J$, found
    {pk['times_found']} times, {pk['below_zero']} second differences below zero, not even,
    not every contact at rest. Counting round the chain from the sphere nearest the
    trapped sphere's frame (it is its own mirror image about that sphere):

    | Sphere | Turn from the trapped sphere | Turn to the next sphere |
    |---|---|---|
{chr(10).join("    " + r for r in pkrows.split(chr(10)))}

    **Every level with the sign reversed:**

    | Level ($J$) | Groups | Single | Every turn to the trapped sphere a half turn |
    |---|---|---|---|
{chr(10).join("    " + r for r in slrows.split(chr(10)))}

    Added after the tests were fixed, and outside V6 as worded: with the patterns of B7
    that the searches missed put into the list ({len(V6p['added'])} of them), the sign with
    least weight still gives {f4(V6p['table']['no load + sign']['lightest_level'])} $J$, and the
    sign with even gives the pattern wound once, {f4(sep['lightest_level'])} $J$, where the
    list of V5 alone gives (d) at {f4(se['lightest_level'])} $J$.

{fz('S1')}
  - Outcome: **{verdict}.** First branch: the lightest no-load level with the sign reversed
    holds one single pattern and nothing else. Added line: one sphere turned half round is
    single and alone at {f2(nl['lightest_level'])} $J$, and no lighter level was found.

## 2. What it means (mine; his to rule)

1. **On frames, whole turns and the sign are one rule, and it does real work.** It is the
   only label a closed chain of frames can keep, it is the part of a (2,3) that such a
   chain can carry, and it cuts {V5['groups']:,} groups to {C['sign_reversed']} separate
   patterns with separate weights. That is the first rule on this branch that turns the
   long list into a short ladder.
2. **The ladder's bottom rung is not the picture anyone had.** The lightest pattern with
   the sign is lopsided: {len(big)} of its fourteen contacts are turned more than 140° and
   carry {f2(sum(big))} of its {f2(pk['energy'])} $J$. One pattern on the ladder, at
   {f4([r['level'] for r in SL if r['every_hub_turn_a_half_turn']][0])} $J$, is built like the wound ones (every
   chain frame a half turn from the trapped one) but with unequal steps. The even wound
   patterns are further up. If the electron's pattern is asked to carry
   the sign and nothing else, this object is the candidate, and it should be looked at
   before any more is built on the wound ones.
3. **"Lightest" is not something the cage does.** Under exact rolling nothing sheds
   weight, so the lightest is picked only by whatever makes the pattern. No step on this
   branch makes one.
4. **The sign is kept by the hold and not by agreement.** The floor of V2 is not at rest;
   every pattern with the sign has second differences below zero. Take the rolling away
   and the sign goes.
5. **None of the {C['sign_reversed']} has every contact at rest.** A reversed sign needs
   turns that are neither nothing nor a half turn, so its moments cancel sphere by sphere
   and not contact by contact.
6. **Evenness would give the wound pattern, and the cage of seven cannot be even.** A cage
   that can be even in space exists at eight. That is one reason to look at eight again,
   noted and not followed here.
7. **The ratios stay small.** The levels with the sign run from {f2(SL[0]['level'])} to
   {f2(SL[-1]['level'])} $J$, a factor of {f2(SL[-1]['level']/SL[0]['level'])}. No large number
   appears. The muon's ratio is not tested here.

## 3. Limits

One law of agreement (F), one cage, exact rolling. The list is incomplete, and V5 shows
that the search misses single patterns that exist, so every "lightest" above is among the
patterns reached. Single is judged from second differences within $10^{{-7}}J$ of zero.
Patterns are told apart by their fourteen turns, which could count two different patterns
with equal turns as one. The picked pattern has one contact {f2(180 - max(chn))}° short of
a half turn, where the sign stops being defined; it is defined there, with that margin.
Nothing is said about how a pattern comes to be, about the two-valued laws, or about
other cages.

## 4. For Grant

1. Is the reversed sign round the chain what you ask of the electron's pattern? It is the
   part of the (2,3) that a chain of frames can keep.
2. May "lightest" be used as a rule? It needs a making process that no step has supplied.
3. Must the pattern look the same from every place on the chain? If so the answer is the
   pattern wound once, and the cage has to be one that can be even in space, which seven
   is not.

The next step is the one you named at 15:22Z and 15:27Z (which packing and contact
stiffness give the bulk twice the shear), so no card follows this note.

## Sources

{src}
'''
open(outp, "w", encoding="utf-8").write(body); print("written", len(body.split("\n")), "lines")
