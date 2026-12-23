"""Write the result note for why the spacing closes near a mass, from stored output.
Usage: closing_mknote.py <prereg> <out> <prereg_commit> <repo root>   (reads closing_tests.json and closing_extra.json beside it)"""
import json, re, sys, os
H = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(H, "closing_tests.json"))); X = json.load(open(os.path.join(H, "closing_extra.json")))
prereg, outp, commit, root = sys.argv[1:5]; F = {}
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: F[m.group(1)] = m.group(2)
assert sorted(F) == ["F1", "F2", "F3", "G1", "S1"], sorted(F)
fz = lambda k: f'- Frozen ({k}): "{F[k]}"'
def sci(x, d=1):
    s = f"{x:.{d}e}"; a, e = s.split("e"); return f"{a}e{int(e)}"
f1, f2, f3, g1 = T["F1"], T["F2"], T["F3"], T["G1"]
hold = lambda b: "**Holds.**" if b else "**Fails.**"
# verdict by the rule S1
if f2["holds"] and f3["holds"]: c1 = "SPHERES THAT ONLY SHIFT UNDER FIXED PULLS GIVE NO CLOSING THAT FALLS AS ONE OVER DISTANCE"
elif not f2["holds"]: c1 = "A NET OF FIXED PULLS DOES NOT HOLD ITS SHAPE"
else: c1 = "THE CLOSING ROUND A PATTERN DOES NOT FALL OFF FAST AND THE BY-HEAD ARGUMENT IS WRONG"
c2 = "ONE OVER DISTANCE IS GAUSS'S LAW ON THE NET, WITH A PERMITTIVITY THAT IS A FORCE" if g1["holds"] else "THE BY-HEAD PERMITTIVITY IS WRONG"
verdict = c1 + "; " + c2
assert (not f2["holds"]) and (not f3["holds"]) and g1["holds"] and f1["holds"]
G = X["grid"]; assert G["free_off_plane"] == 0 and G["on_plane_not_free"] == 0 and G["most_free_motions_at_one_point"] == 1
LW = X["long_waves_200_directions"]; LB = X["lowest_branch_distribution"]; SW = {(r["dir"], r["q"]): r for r in X["sideways_waves"]["rows"]}
FM = X["free_motion_sample"]; LN = X["lines"]
sh_rows = "\n".join(f"| {s['r']} | {s['contacts']} | {s['rms']:.3g} | {s['mean_closing']:+.3g} | {s['r_times_rms']:.3g} |" for s in f3["shells"])
F0 = g1["F_by_head"]; s12 = g1["shell_12"]
import math
def gr(p):
    if p["r"] == 12: return "(reference)"
    return f"{(p['mean_s'] - s12['mean_s']) / ((p['mean_inverse_r'] - s12['mean_inverse_r']) / (4 * math.pi * F0)):.3f}"
g_rows = "\n".join(f"| {p['r']} | {p['spheres']} | {p['mean_s']:.5f} | {gr(p)} |" for p in g1["profile"])
DC = T["dimension_counting"]
gh = lambda d: SW[(d, 0.001)]["split_over_q"] / 0.25 / 2
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
RV = 'research/2026-12-23_settling-the-far-boundary-and-four-circuit-basics-a-review-of-todays-steps-what-stands-and-what-is-redone_note.md'
D1 = 'research/2026-12-21_derivation-01-small-signal-wave-equation_result.md'
DR = 'research/2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md'
DS = 'research/2026-12-23_do-the-spheres-move-where-each-step-holds-the-sphere-centres-and-where-it-frees-them_note.md'
cites = [(RV, "**A. A regular net with one scale on each section.** One scale means every rate at a"),
         (RV, "**B. A crowded net.** $g$ is up by $U$ and $\\tau$ is up by $U$, with $N$ fixed. This"),
         (RV, "**C. A regular net with a second scale.** $g$ is fixed, $\\tau$ is up by $2U$, and $E$"),
         (D1, "**If the sphere centres can move, there are always three long waves, not two.**"),
         (D1, "| rotation only on srs, [100] | 0.177 | $1.8\\times10^{-50}$ m |"),
         (D1, "| rotation only on srs, [111] | 0.295 | $1.1\\times10^{-50}$ m |"),
         (DS, "- **B. The centres move freely.** The medium then has a bulk and a shear stiffness and"),
         (DR, "| 5 | Link carrying a fixed force, fixed action | an action; a force | 1 | -1 | 1 | 0 | 1 | 1 | **Passes** (by construction) |")]
src = []; last = None
for f, exc in cites:
    n = find(f, exc); q = exc.replace('"', '\\"')
    src.append(f'- same file :{n}: "{q}"' if f == last else f'- `{f}`:{n}: "{q}"'); last = f
src = "\n".join(src)
body = f"""# Why the spacing closes near a mass: a net of fixed pulls does not hold its shape, and one over distance is Gauss's law on the net

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Result of the test note
below. Hypothesis level. Nothing here is a ruling. Paper only: static linear algebra on
the regular net (eigenvalues of fixed matrices and static linear solves by sums over
wave-vectors). No stepping in time and no relaxation.

Prereg-file: `{prereg}`
Prereg-commit: `{commit}`

**Tags.** Kind: static response of a fixed net, with bookkeeping. Where: bulk, round one
pattern, from 1 to 14 spacings away. How fast: static, plus the speeds of long waves as
a reported figure. How strong: small signal. Depends on our net: yes for every number
and for where the free motions lie; the one-over-distance law of G1 is any net's.

**Labels.** *Grant*: his words. *Standard*: textbook, from memory, not retrieved today.
*Exact*: a count or an identity. *Mine*: my argument, unaudited. Anything marked "added
after" was worked after the tests and is not covered by the test note.

## 0. The result in plain words

**Verdict, by the rule fixed beforehand:** {verdict}.

**Fixed pulls do not close the spacing near a mass.** Points joined by links that pull
with the same force at every length resist being turned and do not resist a change of
length. The net has motions that cost nothing at all, and its long push-pull wave has no
speed. Round a pattern the contact lengths change by amounts that swing from one sign to
the other from shell to shell and die away. There is no steady closing that falls as one
over distance.

**Two of the four tests failed, one of them against what I wrote beforehand.** I had
written that F3 would hold with a ratio of about 1/36, as for an ordinary elastic solid;
the ratio found is {f3['ratio_12_to_2']:.2f}. I had also taken it for granted, without writing it, that
the net would hold its shape (F2). The net is softer than an elastic solid in one
respect and I had not seen that by head.

**What the net does resist is turning, and only turning** (added after). With the sphere
centres free it carries exactly two sideways long waves, at one speed in every
direction, and no push-pull long wave. A medium whose energy depends only on local
turning is the one MacCullagh wrote down for light in 1839 (*standard*). On our net it
is handed at the first order in grain over wavelength, with the same figures as the
near miss of the first derivation, so the same bound rules it out as light's medium as
it stands (Sources 5 and 6).

**One over distance is Gauss's law.** A variable whose energy opposes only differences
between neighbours falls as one over distance from a source on our net, with the
constant worked by head beforehand, $B/(4\\sqrt2\\,d)$, confirmed to
{abs(g1['ratio'] - 1) * 100:.1f} per cent.

**What follows for the question** (*mine*, by head, added after). Fixed pulls leave the
length of every contact free, so they cannot be what sets the spacing in the first place.
If the spheres are hard and touching, the spacing is the sphere's size, and a closing
near a mass means smaller spheres. Smaller spheres on the same regular net is case A of
the review (Sources 1): it gives half the measured slowing of light. The full amount
needs more spheres as well as smaller ones, a graded net like a mesh refined round a
point, which cannot be regular (case B, Sources 2), or a second scale in a pattern
(case C, Sources 3).

## 1. The tests

{fz('F1')}
  **Holds.** Sums below {sci(max(s['sum_norm'] for s in f1['per_sphere']))}; singular values {f1['per_sphere'][0]['singular_values'][0]:.4f}, {f1['per_sphere'][0]['singular_values'][1]:.4f} and 0 at each sphere; the
  null vector's entries equal within {sci(max(s['null_spread'] for s in f1['per_sphere']))}. A check of the stored net, as said.
{fz('F2')}
  **Fails.** At zero wave-vector there are exactly three free motions, as there should
  be. But {G['with_free_motion']} of the {G['points']} other grid points carry one free motion each (smallest
  eigenvalue {sci(f2['smallest_on_grid'])}, zero to rounding), and {f2['random_points_with_free_motions']} of the 2,000 random wave-vectors have
  a smallest eigenvalue under 1e-6 (the least is {sci(f2['smallest_random'])}).
{fz('F3')}
  **Fails.** The ratio is {f3['ratio_12_to_2']:.3f}. Between 4 and 12 spacings the root-mean-square falls as
  distance to the power {f3['rms_power_4_to_12']:.2f}, not the power -3 of an elastic solid. The solve had to leave
  out {f3['free_motions_left_out']:,} free motions of {24**3*12:,}, so these figures describe only the part of the answer
  that the net resists.
{fz('G1')}
  **Holds.** Found {g1['difference_found']:.5f}, wanted {g1['difference_wanted']:.5f}, ratio {g1['ratio']:.4f}.
{fz('S1')}
  Applied: F2 fails, so the first clause is the second of its three; G1 holds.

## 2. Where the free motions are and what they are (added after)

All {G['free_and_on_plane']} grid points with a free motion, and no others, have a wave-vector lying across
one of the cube's four body diagonals (at right angles to it, up to the net's own
repeats). At 300 random wave-vectors on each of the four planes the lowest eigenvalue is
zero to rounding (largest {sci(max(v['largest_lowest'] for v in X['planes_300_random_points_each'].values()))}), and the second is not.

Each sphere's three contacts lie in a plane at right angles to one body diagonal. Six
contact directions in all: three lie across any one diagonal. In the free motion for
that diagonal the spheres move only across it, the three contacts lying across it change
length (by {FM['contacts'][0]['length_change']:.2f}, {FM['contacts'][1]['length_change']:.2f} and {FM['contacts'][2]['length_change']:.2f} in the sample), the other three do not change, and
no contact turns. So the net can be redrawn freely, sheet by sheet, in ways that only
lengthen and shorten contacts. Because the pulls balance at every sphere the total
length does not change, so the motion costs nothing at any size, not only to second
order (*exact*).

Away from those planes nothing is exactly free, but the lowest motion is very soft:
over 200,000 random wave-vectors its eigenvalue has median {LB['median']:.4f} and is under 0.01
for {LB['share_below_1e-2']*100:.0f} per cent of them, against 0.25 times wave-number squared for the sideways waves.

## 3. The answer round a pattern (F3 in full)

An extra pull $f$ on one contact shortens that contact by {abs(f3['own_contact_change']):.0f} times $f/F_0$ of its
length, which says how soft the net is. Lengths are in units of $d$ and of $f/F_0$.

| Distance | Contacts in shell | Root-mean-square change of length | Mean closing | Distance times root-mean-square |
|---|---|---|---|---|
{sh_rows}

The mean closing swings between signs from shell to shell. The sum of all changes of
length over the block is {sci(abs(f3['sum_of_all_length_changes']))}, zero as balance requires.

## 4. What the net resists: turning only (added after)

For spheres of mass $m$, in units of $F_0 d/m$:

- Over 200 random directions the two sideways long waves have speed squared between
  {LW['second_min']:.5f} and {LW['third_max']:.5f} at a wave-number of 0.001; their mean is {SW[('100', 0.001)]['mean']:.7f}.
- The value 0.25 is exactly what the turning part of the energy alone gives if the
  spheres follow the average strain: $F_0/(8\\sqrt2\\,d^2)$ per volume over a mass density
  of $m/(2\\sqrt2\\,d^3)$. The shear part of that estimate, which I had written down
  beforehand as one fifth, is gone entirely once the four spheres of a cell move on
  their own. So the net's long-wave energy is the turning part and nothing else.
- The third long wave has no speed: its frequency squared goes as wave-number to the
  power {LN['100']['power_small_q']:.2f} (coefficient {LN['100']['rows'][0]['lowest'] / 0.01**4:.5f} along a cube edge, {LN['111']['rows'][0]['lowest'] / 0.01**4:.6f} along a body diagonal,
  zero along a face diagonal).
- The two sideways waves differ in speed by sense of turning, at first order: relative
  split {gh('100'):.3f} times wave-number times $d$ along a cube edge and {gh('111'):.3f} along a body
  diagonal. These are the figures of the first derivation's near miss (Sources 5 and 6).

*Standard*: a medium that resists only local turning has two sideways waves and no
push-pull wave, and its equations are those of light (MacCullagh, 1839; FitzGerald,
1880). *Mine*: the first derivation found that sphere contacts with free centres always
give a third, push-pull long wave (Sources 4), and the note on whether the spheres move
listed that as the cost of freeing the centres (Sources 7). Links that pull equally at
every length are a way round it that neither note had: the centres are free and there
is still no push-pull long wave. The price is the free motions of section 2 and the
handedness.

For these waves to travel at light's speed the spheres' mass would have to be
$F_0 d/(4c^2)$. Reported; nothing was aimed at.

## 5. Gauss's law on our net (G1 in full)

Unit source at one sphere, $B = 1$, $d = 1$. The last column is the found difference
from the shell at 12 over the difference wanted from $F = B/(4\\sqrt2\\,d)$.

| Distance | Spheres in shell | Mean of $s$ | Found over wanted |
|---|---|---|---|
{g_rows}

So on our net $s = 1/(4\\pi F r)$ from two spacings outward, within a few per cent.

**By counting dimensions only** (reported, not a test): matching Newton's law needs
$F = c^4/(4\\pi G) = {sci(DC['c4_over_4piG_newton'], 2)}$ newtons. If the variable's stiffness is $B = b\\,F_0 d$,
the pull is $F_0 = {sci(DC['F0_times_b_newton'], 2)}/b$ newtons, and with this morning's passing reading
written $\\kappa = n_5 F_0 d$ the grain is ${DC['grain_over_planck_times_sqrt_n5_over_b']:.2f}\\sqrt{{b/n_5}}$ Planck lengths. Neither pure
number is known. This reaches nothing.

## 6. What this does to this morning's passing reading

The delay table's one pass (Sources 8) needs two things: a fixed pull on each contact,
and a spacing that closes near a mass. This step shows that the first does not supply
the second, and does not even hold the spacing: with fixed pulls alone every contact's
length is free. Something else has to set the spacing. The plainest candidate is that
the spheres are hard and touch, so that the spacing is the sphere's own size. That is
an assumption and is his to rule on.

## 7. For Grant

1. Are the spheres hard, so that a contact's length is the sphere's size and a closing
   means smaller spheres?
2. May the net be graded near a mass, with more and smaller spheres as in a mesh refined
   round a point (case B), or is it to stay regular with a second scale in a pattern
   (case C)?
3. Is a medium that resists only turning wanted for anything? It appeared here without
   being looked for, with the centres free, and it is handed.

## 8. Limits

- Spheres are points here. Hard, touching spheres would block the free motions of
  section 2, since those only change lengths; that case is not worked.
- A pattern as an extra pull on one contact is a stand-in.
- F3's figures leave out the free motions and are for a block with images 59 spacings
  away.
- Section 0's last paragraph and sections 2, 4 and 6 were added after the tests.
- The Gauss variable is put in by hand. Nothing here says what it is.
- Cases B and C are not tested. A graded net cannot be built here without a run, which
  needs his word.
- No figure is aimed at. The muon's ratio is not touched.

## Sources

{src}
"""
open(outp, "w", encoding="utf-8").write(body); print("written", len(body.split("\n")), "lines;", verdict)
