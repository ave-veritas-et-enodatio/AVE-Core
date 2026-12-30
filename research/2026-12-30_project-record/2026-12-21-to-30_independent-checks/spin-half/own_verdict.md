# Own verdict on the frozen tests — spin one-half in two places

Written BEFORE opening the result note, the saved scripts or the saved outputs.
Basis: the frozen note `2026-12-22_contact-pattern-medium-spin-one-half-two-places_prereg.md`
(read in full) and, for definitions only, three earlier frozen notes
(wave-and-charge-count, whole-turns-and-h, one-angle-on-each-sphere).

All numbers below are from my own code in `/home/user/audit/run2/spin-half/own/`
(`net.py`, `place1.py`, `place1_robust.py`, `x2_check.py`, `place2.py`, `place2b.py`,
`place2c.py`, `light_speed.py`) and their output files beside them. Units d = 1, t = 1, hbar = 1.
Energies of the moving unit are E = -t * (eigenvalue of the neighbour matrix).

## How I built things (independent of the saved code)

- srs net from the textbook description: space group I4_132, vertices at Wyckoff 8a
  (1/8,1/8,1/8), (3/8,7/8,5/8), (7/8,5/8,3/8), (5/8,3/8,7/8) plus body centring, cube side
  A = 2 sqrt2 d. Neighbours differ by (A/8)(+-2,+-2,0) and permutations. Check on a 3^3 block:
  216 spheres, all of degree 3, 324 contacts, 324 ten-rings, 10 rings on every contact,
  216 cells (triples of rings whose contacts cancel in pairs), each ring in exactly 2 cells,
  14 spheres per cell. These match the counts the frozen notes quote.
- Block: the cells whose centroid lies within R of the centroid of one chosen cell; rings,
  contacts and spheres are those of these cells. Pole: a string of rings with m = +-1 from the
  middle cell out through the surface (net count 1 in the middle cell, 0 in every other block
  cell, asserted); angles by one dense least-squares solve (SVD, rank cut 1e-10).
- Hop matrix: -exp(+-i a) on each block contact; all eigenvalues by dense Hermitian solver.
- Place 2: 4x4 Bloch matrix in true positions; first-order problem by projecting dH/dk on each
  twofold level; turning numbers by products of overlaps on a 60x120 mesh of a sphere of
  radius 0.05 (and 24x48 as a check); the net's motions found by trying all 48 signed
  permutations with every shift that takes one sphere to another; moment from the sum over
  the other three levels and, separately, from finite differences of the wave.

## Ambiguities in the frozen text and the reading taken

1. "The block is those cells, with their rings, contacts and spheres." A few ten-rings
   (6, 12, 18 at R = 4, 6, 8) have all contacts in the block but bound no block cell. I left
   them out of the ring energy (the literal reading). Counting them in changes the low levels
   in the 6th decimal place and no verdict (checked at R = 4 and 6).
2. "within a radius R": I used centroid distance <= R. No cell sits on the boundary.
3. P1 "a third of a turn of ring sum through each ring": I read this as the pole's lines
   (ring sum less the string), which is what the phase of a carried unit sees.
4. W2/W4 "the upper branch": I report every branch of both twofold levels.
5. W3 "half-turn motions about a line along x and a line along y": for each direction the net
   has two motions modulo cube translations (a plain half-turn and a half-turn with a slide
   of A/2). I formed the product for all four pairings.
6. K1, K2, K3 and E1 to E4 are statements about the object, decided by argument plus the
   numbers; only parts of them are numerical.

## Place 1

Block sizes (mine): R=4: 99 cells, 177 rings, 315 contacts, 238 spheres;
R=6: 302 cells, 513 rings, 786 contacts, 576 spheres; R=8: 757 cells, 1245 rings,
1719 contacts, 1232 spheres. Rank of the ring matrix = contacts - spheres + 1 at each size
(78, 211, 488), so every closed path is a sum of block rings.

- **P1: PASS.** Lines through the three rings of the middle cell: 1/3, 1/3, 1/3 of a turn,
  deviation 6e-16, 2e-16, 3e-16 of a turn at R = 4, 6, 8 (threshold 1e-9). Net lines out of
  every other cell below 2e-15. Same for three other strings.
  *Could it have failed?* No. The block is unchanged by the three-fold turn about the middle
  cell and the least-energy lines do not depend on the string, so the thirds are forced by
  symmetry. This is a check of the construction, not a finding.
- **P2: PASS.** Lowest two energies with the pole: -2.8093520658 (x2), -2.8882906080 (x2),
  -2.9306519582 (x2) at R = 4, 6, 8; split 1e-15, 1e-15, 7e-15 (threshold 1e-8); next level
  0.1614, 0.0954, 0.0616 above (threshold 1e-6). No pole: lowest -2.8533162144,
  -2.9152945031, -2.9478622171, single, next level 0.1438, 0.0846, 0.0531 above.
  Independent of the string to 7e-15.
  *Could it have failed?* Partly. The block has the turns of the triangle group about the
  middle cell (order 6), whose levels are single or exactly twofold, so "equal to 1e-8" is
  forced once the lowest level is of the twofold kind. That it is the twofold kind rather
  than a single one is the real content, and it is what the continuum charge-pole problem
  (lowest j = 1/2) predicts. A twofold level of this group is not by itself a sign of a half
  unit: with no pole the second level is also exactly twofold (plus a single one close by).
  The stronger evidence is the grouping 2, 4, 6 against 1, 3, 5, which is approximate:
  at R = 8 with pole 2 | 4 (spread 0.0029) | 6 (spread 0.0036), no pole 1 | 3 | 5.
  Height ratio second group / first group above -3: 1.917 with pole, 2.025 without at R = 8
  (continuum round box, my Bessel zeros: 1.918 and 2.046). So X2 holds too.
- **K1: FAIL** (as the frozen note expects). The object is one sphere unit in the field of
  one cell unit; its net cell count is 1 by construction (asserted in my block).
- **K2: FAIL.** Arithmetic: 29.8 hbar c/d = 0.510999 MeV needs
  d = 29.76 x 197.327 MeV fm / 0.510999 MeV = 1.149e-11 m, far above 6e-18 m. The 29.8 is
  carried in; my blocks give ring energies 25.82, 27.02, 27.71 hbar c/d at R = 4, 6, 8 with
  kappa = 1.92775, and a 1/R extrapolation from R = 6, 8 gives 29.80 (rough, but agrees).
- **K3: FAIL.** With the pole the lowest level is above the no-pole lowest level at every
  size (-2.8094 > -2.8533, -2.8883 > -2.9153, -2.9307 > -2.9479) and all are above -3. No
  level lies below -3 (it cannot: the largest eigenvalue of a hop matrix with unit-size
  entries on a degree-3 net is at most 3).

## Place 2

- **W1: PASS.** Levels at P and -P: +-sqrt3, each twofold (to 1e-15). On each twofold level
  M M^T - v^2 * 1 has largest entry 2.5e-16 (threshold 1e-9), v = 0.8164965809 = sqrt(2/3)
  to 4e-16, common slope 0 to 1e-16. Splitting along three random directions by finite
  difference gives 0.81649 to 0.81650.
- **W2: PASS.** det M = -0.5443310540 on the level E = -sqrt3 and +0.5443310540 on
  E = +sqrt3 (= -+v^3), same at P and -P. Turning numbers on a sphere of radius 0.05, branches
  by rising energy: [+1, -1, -1, +1] at P and the same at -P (my orientation; both meshes).
  Upper branch of the level at +sqrt3: +1 at both; upper branch of the level at -sqrt3: -1 at
  both. At the zone centre [0, +2, 0, -2], at H [-2, 0, +2, 0]; each branch adds to zero over
  the zone (X5 holds).
  *Could it have failed?* Given W1, no: M M^T = v^2 with v not zero forces det M = +-v^3 and
  turning number +-1, and equal signs at P and -P follow from the hops being real (time
  reversal). W2 is not independent of W1.
- **W3: PASS as written.** 24 motions map the net onto itself (all proper turns, none
  improper); 12 keep P. For all four pairings of the x and y half-turns the product "first,
  second, first undone, second undone" is -1 to 1.3e-15 on each twofold level at P (and on
  -P); at H it is +1 on every level.
  *Could it have failed?* No, and this matters for the reading. The product of the two
  motions in the two orders is, as a motion of the net, a plain shift by one cube side
  (A along one axis, or A(1,-1,-1)); a wave at P changes sign under that shift, a wave at H
  does not. So the -1 holds for every wave of any kind at P on any net with this space
  group; it is the whole 4x4 matrix that equals -1, not a property of the twofold levels or
  of this hop model. It is not a full turn in the literal sense: the plain half-turn about
  x done twice is the identity and gives +1 on every level at P (I checked: D^2 = +1; the
  half-turn with slide gives -1 because its square is a shift by A); a plain third-turn done
  three times gives +1. For a true half unit both would give -1. So W3 shows that the waves
  at P belong to the same class of "two-orders differ by a sign" as a half unit, by
  translation phases, as the frozen note's quotation from Bradlyn et al. says; it does not
  show that a full turn of the wave reverses its sign.
- **W4: PASS.** |m| * 2q / (e v) at q = 0.01, P: [100] 0.99877 (upper branch of +sqrt3),
  1.00113 (upper branch of -sqrt3); [110] 0.99876, 1.00112; [111] 0.98477, 1.01542. All within
  5 per cent. At q = 0.001: within 0.16 per cent. Moment along the offset line (cosine 1.0000,
  0.99999 on [110]). Finite-difference evaluation agrees to 3e-7.
  *Could it have failed?* Hardly: for any two-part wave with one speed (W1) the standard
  formula gives e v / 2q at leading order; the test only checks that the other two levels
  add less than 5 per cent at q = 0.01. The frozen note says W4 decides nothing.
- **E1: FAIL.** Lowest level of the unit is E = -3 at the zone centre, single (levels there
  -3, 1, 1, 1).
- **E2: FAIL.** At one level the two crossings (P and -P) have the same hand; the opposite
  hand is at the other level 2 sqrt3 away and at the threefold points.
- **E3: FAIL.** Largest group speed over the zone (40^3 grid + refinement): 1.6329931619 =
  2 sqrt(2/3) = exactly 2 v, at E = 0. Setting v = c (t = 1.2247 hbar c/d) puts that wave at 2 c.
- **E4: FAIL.** By argument only (not computed): the count on a sphere is any whole number
  and the hop terms for different units commute, so any number of units can share a state.

## Verdicts (mine)

- Half unit in the two counts together: P1 and P2 hold -> FOUND by the frozen rule.
- Half unit in the two-part waves: W1, W2, W3 hold -> FOUND by the frozen rule, with the
  caveat on W3 above (the sign is a shift phase common to all waves at P).
- Electron's spin: NOT YET in either place (K1, K2, K3 fail; E1 to E4 fail).

## Carried-in numbers I recomputed

- c^2 = 32 kappa d^2 / rho: my ring matrices at wave vector k give exactly two non-zero
  branches with omega^2 rho / (kappa k^2) = 31.99999 at kd = 1e-3 in five directions. Confirmed.
- e^-7.03: pi^2 * 0.065335 / (4 pi alpha) = 7.032. Arithmetic confirmed (T itself not rechecked).
- 68.5 = 1/(2 alpha) = 68.518. Confirmed.
- 29.8 = 0.8688/(4 alpha) = 29.764; my block extrapolation 29.80. Consistent.
- t = 1.2247 for v = c: 1/sqrt(2/3) = 1.22474. Confirmed. Fastest wave then 2 c. Confirmed.
- Not rechecked: "a hop of less than 0.6 hbar c/d" (rests on the earlier one-angle result).
