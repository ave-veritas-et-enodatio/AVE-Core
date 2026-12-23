"""Write the push-pull result note from stored output.
Usage: hand_mknote.py <prereg> <out> <prereg_commit> <repo root>   (reads hand_tests.json and hand_extra.json beside it)"""
import json, re, sys, os
from math import sqrt, pi
H = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(os.path.join(H, "hand_tests.json"))); X = json.load(open(os.path.join(H, "hand_extra.json")))
prereg, outp, commit, root = sys.argv[1:5]; F = {}
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: F[m.group(1)] = m.group(2)
assert len(F) == 7, sorted(F)
fz = lambda k: f'- Frozen ({k}): "{F[k]}"'
f3 = lambda v: f"{v:.3f}"; f4 = lambda v: f"{v:.4f}"; f5 = lambda v: f"{v:.5f}"
def sci(x, d=1):
    s = f"{x:.{d}e}"; a, e = s.split("e"); return f"{a}e{int(e)}"
H1, H2, H3, H4, H5, H6 = (T[k] for k in ("H1", "H2", "H3", "H4", "H5", "H6")); X1, X2, X3 = X["X1"], X["X2"], X["X3"]
assert H1["holds"] and H2["holds"] and H3["holds"] and H4["holds"] and H2["travel_counts"] == [1] and H2["from_rest"] == [7]
verdict = "THE PUSH-PULL WAVE CARRIES A TURN OF ONE SENSE ON THE LOOSE NET, AND IT FADES WITH WAVELENGTH ONCE THE NET IS GRIPPED"
rl = lambda r: {0.25: "1/4", 0.5: "1/2", 1.0: "1", 2.0: "2"}.get(r, "2/3")
h2rows = "\n".join(f"| {rl(z['r'])} | {z['least']:.6f} | {z['greatest']:.6f} |" for z in H2["summary"])
s0 = H2["summary"][3]["least"]; deg = abs(s0) * 180 / pi
h4rows = "\n".join(f"| {x['grip']:g} | [{x['dir']}] | " + " | ".join(sci(z['s'], 2) for z in x['by_q']) + f" | {x['power']:.2f} |" for x in H4["rows"])
h5rows = "\n".join(f"| [{x['dir']}] | {x['q']:g} | {x['g']:.5f} |" for x in H5)
h6rows = "\n".join(f"| {x['inertia']:g} | {f4(x['s'][0])} | {f4(x['v2'][0])} | {100 * x['turn_share'][0]:.1f}% | {100 * x['plain_push_share'][0]:.1f}% | {x['not_travelling'][0]} |" for x in H6)
x1rows = "\n".join(f"| {x['inertia']:g} | {f4(x['s'])} | {f4(x['v2'])} | {x['pitch_in_diameters']:.1f} |" for x in X1["rows"])
x2rows = "\n".join(f"| {x['grip']:g} | {sqrt(x['w2_of_the_four'][0]):.4f} | {sqrt(x['w2_of_the_four'][1]):.4f} | {x['over_grip'][0]:.2f} | {x['over_grip'][1]:.2f} |" for x in X2)
def x3row(kap):
    out = []
    for x in X3:
        if abs(x['grip'] - kap) < 1e-12: out.append(f"| {kap:g} | [{x['dir']}] | " + " | ".join(f"{z['s']:+.4f}" for z in x['by_q']) + " |")
    return "\n".join(out)
x3rows = "\n".join(x3row(k) for k in (1e-6, 1e-4, 0.025))
w025 = [x for x in X2 if abs(x['grip'] - 0.025) < 1e-12][0]; w0 = sqrt(w025['w2_of_the_four'][0]); w1 = sqrt(w025['w2_of_the_four'][1])
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert h, (f, exc); return h[0]
D1 = 'research/2026-12-21_derivation-01-small-signal-wave-equation_result.md'
BR = 'research/2026-12-23_which-packing-gives-bulk-twice-shear-not-by-packing-fraction-and-on-none-of-five-nets-while-direction-free_result.md'
cites = [(D1, "$v_L^2 = \\tfrac{17}{92}\\,k_n d^2/m$ for every $k_t > 0$ and the same in all directions. With a"),
         (D1, "**If the sphere centres can move, there are always three long waves, not two.**"),
         (BR, "- **srs gets there with an ordinary contact** (r between 2/3 and 1) and a weak grip on"),
         ('manuscript/ave-kb/common/divergence-test-substrate-map.md', "A stable right-handed sterile neutrino would falsify the chiral LC bandgap that derives weak-force parity violation.")]
src = []; last = None
for f, exc in cites:
    n = find(f, exc); src.append(f'- same file :{n}: "{exc}"' if f == last else f'- `{f}`:{n}: "{exc}"'); last = f
src = "\n".join(src); pre = os.path.relpath(prereg, root)
body = f"""# The push-pull wave carries a turn of one sense on the loose net, and it fades with wavelength once the net is gripped

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`.
Prereg-file: `{pre}`
Prereg-commit: `{commit}`

The tests were fixed in that commit before any was worked. Section 5 below was added after
they were worked and is labelled so. Hypothesis level. Nothing here is a ruling. Paper
only: wave vectors and frequencies of fixed matrices. Nothing was stepped in time and no
engine code was used.

**Tags.** Kind: what a small wave of the medium of touching spheres carries. Where: bulk,
every cell alike. How fast: long waves down to wavelengths of some fifteen grains. How
strong: small signal. Depends on our net: yes; the effect is the hand of srs. Four nets
with no hand show none, and the mirror net shows the opposite.

**Labels.** *Grant*: his words. *Standard*: textbook. *Exact*: algebra or a count. *Mine*:
my argument, unaudited.

## 0. The result in plain words

**His guess holds on our net.** On srs with the sphere centres free and no grip on
turning, one wave travels, the push-pull wave, and it is a screw. As a sphere shifts
along the line of travel it turns about that line, always the same way: for a uniform
ball, {f3(abs(s0))} of a radian ({deg:.1f} degrees) for each diameter it shifts, in every
direction of travel and for every sliding stiffness. The mirror-image net turns the
other way by the same amount. The four nets with no hand do not turn at all.

**On the loose net it is total, not small.** There is no travelling wave of the other
sense. Six other motions start from rest and none of them travels.

**A grip makes it fade.** Any grip on turning gives the turning motions a rest
frequency. Waves well above that frequency are still the full screw. Waves below it
carry only a trace, a quarter as large for each doubling of the wavelength. So a
gripped net is handed for short, fast push-pull waves and nearly blind to its own hand
for long, slow ones.

**What it is not.** It is not the weak force. Nothing on the branch feels this wave, the
wave itself has no rest frequency (only its turning partner does), and the effect
depends on how heavy a sphere is to turn. It shows that a hand can sit, whole, in the
wave that light does not use, and can fade for long waves. That is the shape he asked
after and no more than the shape.

## 1. What was asked

*Grant*, spoken (machine-transcribed; may be misheard), 2026-12-23 16:07:07Z: "I like the
last paragraph. Go into more depth on that. Maybe it's a preferred direction of
circulation on the push-pull. Curl, so to speak."

## 2. The lines fixed beforehand, and what each gave

{fz('H1')}

**Holds.** {H1['cases']} cases; greatest screw number {sci(H1['worst'])}.

{fz('H2')}

**Holds.** One wave travels in every case; its screw number is the same in all 23
directions and at all five sliding stiffnesses (section 3.1).

{fz('H3')}

**Holds.** Greatest sum of a screw number and its mirror's: {sci(max(H3['worst_sum'], 1e-99))}.

{fz('H4')}

**Holds.** The power is 2.00 in all nine cases (section 3.2).

{fz('H5')}

Given in section 3.3.

{fz('H6')}

Given in section 3.4.

{fz('S1')}

**Verdict: {verdict}.**

## 3. Results

Units: $d = 1$, $m = 1$, $k_n = 1$. The screw number $s$ is the turn about the line of
travel, in radians, for a shift of one diameter along it; positive is a right-handed
screw. Turning inertia 0.1 (a uniform ball) unless stated.

### 3.1 The loose net (H2, H3)

| Slide over push, r | Least $s$ over 23 directions | Greatest |
|---|---|---|
{h2rows}

The part a quarter cycle out of step is zero (below {sci(max(H2['worst_quarter'], 1e-16))}): turn and
shift rise and fall together. The stored net is a left-handed screw by this count; its
mirror image is right-handed by the same amount. Of the {H2['from_rest'][0]} motions
that start from rest, {H2['travel_counts'][0]} travels.

### 3.2 The gripped net (H4)

Equal grips on twist and roll, r = 1.

| Grip | Direction | $s$ at $qd$ = 0.2 | 0.1 | 0.05 | 0.025 | Power of $q$ |
|---|---|---|---|---|---|---|
{h4rows}

Once gripped the trace is small, goes as the square of the wave number, and its sign
depends on the direction of travel. It is no longer one sense for all directions.

### 3.3 The sideways waves on the gripped net (H5)

| Direction | $qd$ | Difference of the two sideways frequencies, over their mean and over $qd$ |
|---|---|---|
{h5rows}

Along [111] the two sideways waves split in proportion to the wave number, which is a
turning of polarisation that fades for long waves. Along [100] the split is smaller
again and fades faster.

### 3.4 Inertia and shares on the loose net (H6)

| Turning inertia | $s$ | $v^2$ of the wave | Share of its energy of motion that is turning | Share of a plain push it takes up | Motions from rest that do not travel |
|---|---|---|---|---|---|
{h6rows}

The speed of 17/92 in the first derivation's note (Sources) is the value for a uniform
ball; it moves with the turning inertia. A plain push does not all go into the wave:
part of it stays in motions that cost nothing and go nowhere.

## 4. Verdict

By the rule fixed beforehand: **{verdict}.**

H1 and H3 could hardly fail. H4 was expected with a power of 2 and gave it. H2 was not
known beforehand, and it holds more cleanly than I had any reason to expect: one figure
for every direction and every sliding stiffness.

## 5. What a grip does, and closed forms (added after the tests were worked)

**Closed forms, read off the numbers** and checked at eight turning inertias and 23
directions (greatest misfit {sci(X1['worst'])}), with $I$ in units of $m d^2$:
$s = -\\sqrt2/(1 + 36 I)$, $v^2 = \\tfrac16\\,(1 + 1/(2 + 72 I))$, and the share of a plain
push taken up is $(2 + 72 I)/(3 + 72 I)$.

| Turning inertia | $s$ | $v^2$ | Pitch of the screw, in diameters |
|---|---|---|---|
{x1rows}

A sphere that is very light to turn makes a tighter screw, up to $\\sqrt2$ radians a
diameter; one that is heavy to turn hardly turns, and the wave's speed falls to what the
static bulk stiffness gives (1/6).

**A grip gives the turning motions a rest frequency.** At rest, with equal grips
$\\kappa$ and r = 1, the four motions that cost nothing on the loose net take these
frequencies (units $\\sqrt{{k_n/m}}$):

| Grip | Lowest | Next three | Lowest squared over grip | Next squared over grip |
|---|---|---|---|---|
{x2rows}

For a weak grip the rest frequency goes as the square root of the grip.

**The screw number across that frequency** (r = 1, uniform ball):

| Grip | Direction | $s$ at $qd$ = 0.4 | 0.2 | 0.1 | 0.05 | 0.025 | 0.0125 |
|---|---|---|---|---|---|---|---|
{x3rows}

Read with the table above it. Waves whose frequency is well above the rest frequency
carry the full screw of the loose net (about $-0.31$). Near it the turn is larger. Below
it the sense is reversed and the turn falls with the square of the wave number. This is
how any driven thing with a rest frequency behaves on either side of it (*standard*).

At the grip that gave the bulk about twice the shear as an average over directions
(about 0.025; Sources), the rest frequencies are {f3(w0)} and {f3(w1)}, and a push-pull
wave has that frequency only at a wavelength of a few grains. So with that grip the
full screw lives at the grain's own scale and every longer wave carries a trace.

## 6. Reading for his idea (*mine; his to rule*)

What fits:

- The hand of the net does show as "a preferred direction of circulation on the
  push-pull". His word curl picks the right freedom: a push-pull wave has no curl of
  its own, so the turning it carries is the spheres' own.
- On the loose net it is total: one sense travels, the other does not. A small effect
  could not give the weak force's total handedness; this one is not small.
- With a grip it has a rest frequency and fades for long waves, while light, which is
  not this wave, never sees it. Those were the two catches he was given, and here they
  are one fact.
- The corpus already ties the weak force's hand to the net's hand (Sources).

What does not fit, or is not there:

- The rest frequency belongs to the turning partner, not to the push-pull wave. The wave
  itself still travels at any frequency, so by itself it would carry a long-range
  effect, where the weak force's is short.
- Nothing on the branch feels this wave. The cage, the charge and light were all worked
  with the centres held or absent.
- On this medium with the centres free the loose net has no sideways wave at all, and
  the gripped one has three waves, which is the first derivation's failure for light
  (Sources). The screw is found on the medium that light was moved off.
- The size depends on how heavy a sphere is to turn, which nothing fixes.
- The sense reverses below the rest frequency. Whether that matters is not known.

## 7. Published

*From memory, not retrieved today* beyond finding the titles by search: a lattice that
twists one way when pushed (Frenzel, Kadic and Wegener, "Three-dimensional mechanical
metamaterials with a twist", 2017), and handed solids whose parts can turn (Lakes and
Benedict, 1982). Both concern a bar, whose axis gives the twist its direction. A wave of
one sense in the bulk of a loose net, with the other sense not travelling, I have not
seen stated; I have not searched for it.

## 8. Limits

- One net with a hand, equal rigid spheres, one contact law, small waves.
- The loose net is not rigid in shear and cannot be the whole medium as it stands.
- The closed forms are read off numbers and checked, not derived by hand.
- The wave vectors of the gripped net are exact at each wave number; "fades" is shown
  down to $qd$ = 0.0125 and by the power of 2, not for all wave numbers.
- No figure was aimed at. The muon's ratio is not touched by this step.

## 9. Files

In `research/2026-12-23_spherical-voxel-working-scripts/push-pull-hand/`: hand_tests.py
with hand_tests.json and run_log.txt (the tests fixed beforehand; it loads the first
derivation's script); hand_extra.py with hand_extra.json and extra_log.txt (section 5,
added afterwards); hand_mknote.py (writes this note from the stored output).

## Sources

{src}
"""
open(outp, "w", encoding="utf-8").write(body); print("written", outp, len(body.split("\n")), "lines")
