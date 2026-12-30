# Independent audit — "Spin one-half in two places" (key spin-half)

Auditor's work folder: `/home/user/audit/run2/spin-half/`
Frozen file: `research/2026-12-22_contact-pattern-medium-spin-one-half-two-places_prereg.md`
Result file: `research/2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md`
Saved material: `/home/user/audit/saved/contact-pattern/spin/` (`sp_sums.py`, `cp_bloch.py`,
`corpus_loader.py`, `sums.json`)

## Short answer

- Every number in the result note that I could recompute is right. My own code, written
  from the frozen note alone before I opened anything else, gives the same block sizes, the
  same energy levels to 14 digits, the same speed, turning numbers, sign factor and moments.
- The saved script, rerun unmodified, reproduces the saved output on all 300 numbers (largest
  difference 2.6e-13). The script printed in the note is byte-identical to the saved script and
  the output printed in the note matches the saved output on all 300 numbers.
- All 15 frozen tests and verdict rules are quoted word for word in the result, with the frozen
  thresholds. No goalposts moved.
- The verdict "the electron's spin is NOT YET found in either place" holds. All seven kill
  tests fail, as the note says.
- The verdict "a half unit is found in both places" holds by the frozen rule, but the frozen
  tests that carry it are weaker than the words:
  - Place 1: the frozen test P2 cannot tell a half unit from a whole unit. I put two cell
    units in the same blocks (a whole unit of turning) and P2's criterion is still met. The
    half unit in place 1 is nevertheless well supported, by read-outs the note marks "extra"
    (levels in groups of 2, 4, 6 and their spacing). I confirm those.
  - Place 2: W1, W2 and W3 are properties of the net's space group at the corner point P and
    could not have failed for any hop model on this net. The sign in W3 is the phase of a shift
    by one cube side and is carried by all four states at P. A literal full turn of the net
    (a plain half-turn done twice, a third-turn done three times) gives +1 on these waves, not
    -1. The note itself says where the sign comes from and that "nothing is turning in
    space", so it is candid on the substance; its title line and its sentence "in every
    algebraic respect it is spin one-half" say more than that.

## What I did, in order

1. Read the frozen note in full. For definitions only I read three earlier frozen notes
   (wave-and-charge-count, whole-turns-and-h, one-angle-on-each-sphere). I did not open the
   result, the saved scripts or the saved output until my own verdicts were written.
2. Wrote my own code (`own/`):
   - `net.py`: srs net from its textbook description (space group I4_132, Wyckoff 8a, cube
     side 2 sqrt2 d), ten-rings by meeting-in-the-middle path search, cells as triples of
     rings whose contacts cancel. Check: 216 spheres, 324 contacts, 324 rings, 10 rings per
     contact, 216 cells, 2 cells per ring, 14 spheres per cell.
   - `place1.py`: blocks of whole cells at R = 4, 6, 8, string of whole turns, one least-squares
     solve, hop matrix, all eigenvalues. `place1_robust.py`: other strings, and the wider
     reading of "block". `x2_check.py`: round-box Bessel zeros and the level groups.
   - `place2.py`: Bloch matrix in true positions, first-order matrix M on each twofold level,
     turning numbers on a sphere of radius 0.05 (60x120 and 24x48 meshes).
     `w1_exact.py`: the same first-order statement exactly, in sympy.
   - `place2b.py`: the net's own motions (all 48 signed permutations tried, every shift),
     their 4x4 matrices at P, H and the zone centre, the two-orders product.
   - `place2c.py`: squares and cubes of the motions, the moment (sum over levels and an
     independent finite-difference evaluation), the fastest wave (40^3 grid plus refinement).
   - `light_speed.py`: the carried-in c^2 = 32 kappa d^2/rho from my own ring matrices.
3. Wrote `own_verdict.md` (every frozen test, with numbers) before step 4.
4. Copied the saved scripts to `rerun/`, ran `sp_sums.py` unmodified (with
   PYTHONDONTWRITEBYTECODE=1 so that importing the corpus net builder wrote nothing into the
   repository), and compared with the saved `sums.json` (`rerun/compare.py`, `compare.txt`).
   Ran it twice more with its own option SKIP_EXITS=1 and 2 (`rerun_skip/`).
5. Read the saved code critically, then the result note; checked quotes, script text and
   printed output against the saved files (`checks/textchecks.py`, `textchecks.txt`).
6. After reading the result, ran extra checks prompted by it (`own/extra_checks.py`,
   `own/forced_by_symmetry.py`, `own/mirror/`).

One slip of my own, fixed before any verdict: my first least-squares call used a rank cut at
machine precision and returned garbage (unequal lines through the three rings). With a rank
cut of 1e-10 the solve is clean. This was my bug, not the saved script's.

Hand of the net: my textbook net is the mirror image of the corpus's net
(`own/mirror/`, check at the end of step 4). Mirror images have the same levels and speeds
and opposite turning numbers, det M and moment direction. Run on the mirrored positions, my
code gives the saved script's signs exactly. No verdict depends on the hand.

## Test by test

Units d = t = hbar = 1. "Mine" = my own code; "saved" = the saved script and its output.

| Test | Frozen threshold | Mine | Saved / note | Verdict | Could it have failed? |
|---|---|---|---|---|---|
| P1 | third of a turn to 1e-9 | 1/3 each, off by 6e-16, 2e-16, 3e-16 (R=4,6,8) | 1.2e-15 | holds | No. Forced by the block's three-fold turn (the frozen note says so, X1) |
| P2 | split < 1e-8, next > 1e-6, single with no pole | lowest pair -2.8093520658, -2.8882906080, -2.9306519582; split 1e-15, 1e-15, 7e-15; next 0.1614, 0.0954, 0.0616; no pole single | same to 14 digits | holds | Partly; see below |
| K1 | no net cell unit | net count 1 by construction | fails | fails | Fails by construction (frozen X3 says so) |
| K2 | electron's weight at d <= 6e-18 m | 29.76 hbar c/d -> d = 1.149e-11 m | 1.15e-11 m | fails | Arithmetic on a carried-in number |
| K3 | a level below -3 | lowest with pole above no-pole by 0.0440, 0.0270, 0.0172; all above -3 | 0.044, 0.027, 0.017 | fails | Cannot pass: phases never lower the lowest level |
| W1 | M M^T = v^2 to 1e-9, no slope | 2.5e-16; v = 0.8164965809; slope 1e-16; exact in sympy, v^2 = 2/3 | 1.1e-15 | holds | No, apart from the value of v; see below |
| W2 | det M not 0; turning number +-1; same sign at P and -P | det = -+0.5443310540 = -+v^3; branches [+1,-1,-1,+1] at both (mirror hand: signs reversed, as saved) | -1 / +1 as stated | holds | No, given W1 and real hops |
| W3 | two orders differ by -1 to 1e-9 | -1 to 1.3e-15 on both levels, all four pairings; +1 at H | -1 to 6e-16 | holds as written | No; see below |
| W4 | within 5% of 1 at 0.01 | [100] 0.99877, 1.00113; [110] 0.99876, 1.00112; [111] 0.98477 to 1.01542 | same | holds | Hardly (standard two-level formula); frozen note says it decides nothing |
| E1 | lowest state two-part | lowest is -3 at the zone centre, single | same | fails | Known beforehand |
| E2 | both hands at one level | same hand at P and -P on each level | same | fails | Same hand at +-P is forced by real hops |
| E3 | v = c with nothing faster | fastest wave 1.6329931619 = 2v exactly (at mid-range) | 1.633 hard-coded from last step | fails | Known beforehand |
| E4 | exclusion | argument only | argument only | fails | Property of the model; not computed by anyone |

Block sizes agree exactly: 99/177/315/238, 302/513/786/576, 757/1245/1719/1232 (cells, rings,
contacts, spheres); rank of the ring matrix = contacts - spheres + 1 = 78, 211, 488.

### P2: a real test, but it does not test "half"

The block has the turns of the triangle group about the middle cell. Its levels are single or
exactly twofold whatever the field. So "equal to 1e-8" is automatic once the lowest level is of
the twofold kind; the note says this in its section 7. What the frozen wording does not see is
that a twofold lowest level is not special to a half unit:

| Cell units in the middle cell | Lowest levels at R = 8 (mine, `own/extra_checks.txt`) | Pattern |
|---|---|---|
| 0 | -2.947862; then 3; then 5 | 1, 3, 5 |
| 1 | -2.930652 x2; then 4; then 6 | 2, 4, 6 (half units) |
| 2 | -2.918085 x2, -2.915901; then 5 | 3, 5 (whole units), the 3 split as 2 + 1 |
| 3 | -2.909798; -2.905040 x2, -2.904803 | 4 split as 1 + 2 + 1 |

With two cell units (a whole unit of turning in the joint field) the lowest level is exactly
twofold and the next lies 0.019, 0.0073, 0.0022 above at R = 4, 6, 8, far above the frozen
1e-6. So the frozen P2 criterion is met by a whole-unit object too. The frozen rule "FOUND if
P1 and P2 hold" therefore does not by itself show a half unit.

What does show it, and I confirm it independently: with one cell unit the levels come as
2 | 4 | 6 with gaps (0.062, 0.070 at R = 8) twenty times the spread inside a group (0.003,
0.004), and the height ratio second/first is 1.917 at R = 8 against 1.918 for a charge and a
pole of this strength in a round box (my Bessel zeros: orders 0.866, 1.936, 2.958; ratio
1.9179; no pole 2.0457). The note reports these as "extra". So the conclusion for place 1
stands on the note's own extra read-outs and on Thomson's standard formula, not on P1 + P2.

Small wording point: the note's summary says the spacing matches the round box "to 0.1 per
cent". That is one ratio at the largest block (1.9172 against 1.9179, 0.04 per cent). On the
same block the no-pole ratio is 1.0 per cent off (2.025 against 2.046) and the third group
1.4 per cent off (2.963 against 3.006, mine); at R = 4 and 6 the pole ratio is 0.6 and 0.4 per
cent off. The agreement at 0.04 per cent is partly luck. The table in the note shows the
numbers honestly.

### W1 to W3: properties of the space group at P

`own/forced_by_symmetry.txt`: I added a hop between second neighbours (a set the net's motions
map onto itself), of size +0.3 and -0.7. The levels at P stay twofold, M M^T stays a multiple of
the unit matrix to 1e-15 with no common slope, and the two-orders factor stays -1. Only the
speed changes (0.03 to 2.8) and the hand of a level can flip. So "two parts, one speed in
every direction, a sign under the two half-turns" hold for every hop model on this net. The
value v = sqrt(2/3) and the hands are specific to nearest-neighbour hops.

W3 in particular (`own/place2_w3.txt`, `own/place2_w4.txt` top):

- The product "x, y, x undone, y undone" is, as a motion of the net, a plain shift: A(1,-1,-1),
  or one cube side along one axis, depending on which of the two x-motions and y-motions is
  taken. The whole 4x4 matrix at P equals -1, not just its blocks on the twofold levels. A wave
  at P changes sign under a shift by one cube side; a wave at H does not.
- The plain half-turn about x (no slide) done twice is the identity motion and gives +1 on
  every state at P. The half-turn with a slide gives -1 because its square is a shift by one
  cube side. The plain third-turn about [111] done three times gives +1. A true half unit would
  give -1 for each of these full turns.
- So W3 passes exactly as written (the test wording is about the two orders), and the waves at P
  do fall in the same class as a half unit by the frozen meaning (b). But the test's short
  title, "a full turn reverses the sign", is not what is shown.

Is the result honest about this? Largely yes. Its one-screen summary has a bullet "Where the
sign in place 2 comes from ... The sign is that half wavelength. It belongs to where the wave
sits in the zone, and nothing is turning in space", and section 3.3 gives the shift. It
reports the third-turn cube (+1) in section 7 and sets it aside as deciding nothing. It does
not report the square of the plain half-turn, does not say that W1 to W3 hold for any hop
model on this net, and its title ("A HALF UNIT IS FOUND IN BOTH PLACES") and the sentence "In
every algebraic respect it is spin one-half" go beyond its own caveat. I count that as
overstated wording, not as a wrong number.

### W4

Mine agrees with the saved numbers to all printed digits; the finite-difference evaluation
agrees with the sum over levels to 3e-7. The moment lies along the offset (cosine 1.00000,
0.99999 on [110]). For any two-part wave with one speed the standard formula gives e v / 2q at
leading order, so this is a consequence of W1; the 5 per cent bound only checks that the other
two levels add little at q = 0.01. The note says the moment alone cannot tell g = 2 on a half
unit from g = 1 on a whole one. Agreed.

## Reading of the saved code

- It computes what the frozen method asks. No test is swapped, no tolerance is set in the
  code (verdicts are drawn in the note against the frozen thresholds), no try/except, no
  branch skipped, no answer hard-coded for a pass test.
- Hard-coded: `vP = sqrt(2/3)` used to scale W4 (the same script computes the speed from M and
  gets 0.8164965809), and the fastest wave `sqrt(8/3)` (carried in from the last step, as the
  frozen method allows). I recomputed the fastest wave myself: 1.6329931619.
- Motions: only proper turns are tried. I tried all 48; no improper one maps the net onto
  itself, so nothing is lost.
- W2/W4 are read on all four branches, more than the frozen "upper branch". Disclosed.
- "Upper branch" and "level" in the saved output refer to the neighbour matrix, whose sign is
  opposite to the energy. Disclosed in section 7 of the note.
- The least-squares call uses numpy's default rank cut (machine precision times the larger
  dimension). It gives the right answer here (lines out of other cells 2e-16).
- Not in any saved script: the round-box Bessel ratios (the note says they were found
  separately; I reproduced them), E1 to E4 and K1 to K3 as such (argument and arithmetic).

## Numbers recomputed

| Number in the note | My value | Status |
|---|---|---|
| v = sqrt(2/3) = 0.8165 | 0.8164965809, exact in sympy | confirmed |
| t = 1.2247 hbar c/d for v = c | 1.224745 | confirmed |
| fastest wave 1.633, twice c | 1.6329931619 = 2v | confirmed |
| crossings 1.268 and 4.732 above the lowest level | 3 -+ sqrt3 | confirmed |
| 68.5 times e | 1/(2 alpha) = 68.518 | confirmed |
| d >= 1.15e-11 m, 1.9e6 times the bound | 1.149e-11 m; 1.92e6 | confirmed |
| 29.8 hbar c/d, 15.44 kappa (carried in) | my blocks: 25.82, 27.02, 27.71; 1/R extrapolation 29.80 | consistent (rough) |
| ring energy 13.39, 14.01, 14.37 kappa | 13.3918, 14.0143, 14.3750 | confirmed |
| c^2 = 32 kappa d^2/rho (carried in) | 31.99999 at kd = 1e-3, five directions | confirmed |
| e^-7.03 (carried in) | pi^2 x 0.065335 / (4 pi alpha) = 7.032 | arithmetic confirmed |
| Bessel orders 0.866, 1.936, 2.958; ratios 1.918, 2.046 | 1.9179, 2.0457; group order 2,4,6,2 and 1,3,5,1 | confirmed |
| groups split by 4e-3 at R = 8 | 0.0029 and 0.0036 | confirmed |
| string moved: levels change < 5e-15 | mine 7e-15; saved script with SKIP_EXITS: 2e-15 to 6e-15 | confirmed (round-off) |
| two spheres on all three rings of a cell | 2 of 14 | confirmed |
| no other meetings of levels in the zone | 48^3 grid: none besides P, -P, centre, H | confirmed |

Not checked: "a hop of less than 0.6 hbar c/d" (frozen method item 4, rests on an earlier
result); the 1.2 per cent of the earlier test H2 (the earlier note does say 1.2 per cent; not
recomputed); the VIP-2 bound 4.2e-29 and all quotations from the literature (the network here
does not reach arXiv); Goldhaber's spin-statistics statement for the pair (standard result,
not tested by anything in this item).

## Order of freezing

`git log`: the frozen note was committed at 14:28:52 (commit 51f349b, the hash the result
names) and has not changed since; the result was committed at 14:38:34. The order is right.
The gap is under ten minutes for a 312-line script, its run and a long note; the same rhythm
holds for every frozen/result pair on the branch. Git cannot show whether anything was
computed before the freeze. All nine frozen expectations came out as written, which fits
either reading, since they follow from published results and from symmetry.

## Verified directly, and only inferred

Verified by my own independent code or derivation: block construction and counts; P1; P2 and
all twelve lowest levels with and without the pole at three sizes; string independence; the
2/4/6 and 1/3/5 groups and their ratios; the round-box ratios; K3's numbers; the levels at P,
-P, zone centre, H; W1 (numerically and exactly); det M and all turning numbers; the 24
motions, 12 keeping P; the two-orders factor at P and H; that the factor is a shift phase;
squares and cubes of the motions; W4 by two methods; the fastest wave; c^2 = 32; that P2 is
also met with two cell units; that W1 and W3 survive a second-neighbour hop.

Resting on the rerun of the saved code only: nothing of substance; every number the saved
script produces I also produced myself (the saved script's exact round-off-sized entries
aside).

Resting on reading or argument only: K1 (by construction), K2 (arithmetic on the carried-in
29.8), E4 (the count is any whole number), the Thomson h/2 (standard formula plus the earlier
tie H2), exclusion for the pair (Goldhaber), every literature quotation, and the claim that
nothing was computed before the freeze.

## Discrepancies

- D1 (medium, wording): place 2. W3's sign is a one-cube-side shift phase carried by all four
  states at P for any hop model on this net; literal full turns give +1. W1 to W3 could not
  have failed. The note discloses the origin of the sign but its title and "in every
  algebraic respect it is spin one-half" overstate.
- D2 (medium, test strength): place 1. The frozen P2 criterion is also met with two cell
  units (whole unit), so "found by P1 and P2" does not show a half unit. The conclusion
  survives on the note's "extra" read-outs, which I confirm.
- D3 (low): "matches ... to 0.1 per cent" is the best single ratio; neighbouring ratios are
  0.4 to 1.4 per cent off.

No number in the note disagrees with the saved output or with my own work.
