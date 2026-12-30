# Own verdicts on the frozen tests — "The sign that gives exclusion"

Written by the auditor BEFORE opening the saved scripts, the saved outputs or the RESULT note.
Sources read so far: the frozen note of this item, and for definitions only the frozen notes
`one-angle-on-each-sphere`, `spin-one-half-two-places`, `whole-turns-and-h`, `wave-and-charge-count`
and `small-cluster-exact-levels` (their §Model/§Method sections).

All code is mine, in `/home/user/audit/run2/sign-exclusion/own/`:
`srsnet.py` (net and rings from the textbook Wyckoff 8a positions of I4_1 32), `algebra.py` (sign algebra),
`tests_algebra.py` (W1, W2, X1-X6), `tests_levels.py` (X7, X8), `tests_bands.py` (Y1-Y3),
`check_explicit.py` (the symbolic algebra against explicit 4096-by-4096 matrices), `check_x7_matrix.py`,
`extra_sheets.py` (an extra, not a frozen test). Outputs: `own_algebra.json/.log`, `own_levels.json`,
`own_bands.json`, `own_explicit.json`, `own_x7_matrix.json`, `own_sheets.json`.

## The frozen tests, counted

Thirteen numbered tests: W1, W2 (checks of the method), X1 to X8 (the claim), Y1 to Y3 (what the rule leaves).
Two verdict lines.

## What I built

- Net: 8 points per cube from Wyckoff 8a, bonds at squared distance 8 (units A/8), body-centred repeats.
  Closed blocks L = 4, 5: 256 / 500 spheres, 384 / 750 contacts, 384 / 750 ten-rings (found as every closed
  path of ten contacts in the unbounded net, then folded in), six kinds of ring per repeat, every contact on
  10 rings, every sphere on 15, no ring folds onto itself (widest ring spans 2 repeats). Cells found as
  triples of rings whose contacts cancel in pairs: 256 / 500 cells, every ring on exactly two. These
  reproduce the frozen counts.
- Operators: sign times whole-number powers of X times parities of Z, multiplied exactly
  (Z X = -X Z on one contact). Checked against explicit matrices on a 6-contact graph (60 random words,
  products and inverses): agree.
- Markings: cyclic (round each sphere's three contacts) and random pair by pair (my seed 20261222; the
  author's seed is not in the frozen note, so sample-dependent counts need not match).

## Readings taken where the frozen text is open

1. X3 "exchange test": the hopping identity as written in the small-cluster frozen note,
   t_il t_ki t_ij = e^{i theta} t_ij t_ki t_il, with t_ab the dressed hop that moves a unit from b to a.
2. X4 "ordered product of the three ring variables": the three rings taken in the senses in which their
   plain parts cancel; all six orders formed.
3. X5 "the same wherever the path starts": all ten starting points of every ring.
4. X6 "carries": S t S^-1 equals the other marking's dressed hop exactly, sign included, with one S for all hops.
5. X7: contacts outside the cell carry no push; states E = j1 n_a + j2 n_b with |j1|,|j2| <= 6 (169 states),
   the three rings shifting (j1,j2) by (1,0), (0,1), (-1,-1); kappa = 1.927746, hbar^2/rho = 0.016210642
   (from alpha = 7.2973525693e-3). The frozen text does not say which cell or which marking; I did every
   cell of the L = 4 block with both markings.
6. X8: the frozen text does not fix the marking at the middle sphere; I did all eight.
7. Y2, Y3 "a grid of 24 points a side": k = (i b1 + j b2 + l b3)/24, i,j,l = 0..23 (contains the zone centre,
   H and P). A half-step-shifted grid was run as a second reading; the verdicts are the same.
8. Y3 "levels": measured from the middle of the unit's range, i.e. -t times the eigenvalues of the
   neighbour matrix.

## Verdicts

| Test | Own verdict | Numbers |
|---|---|---|
| W1 | HOLDS | no marks: 147,456 / 562,500 ordered pairs of hops all commute; exchange value +1 at all 256 / 500 spheres |
| W2 | HOLDS | 768 / 1500 pairs of contacts sharing a sphere, exactly one in the other's set for each, both markings; no set holds a non-neighbour; set sizes 2 (cyclic), 0-4 (random) |
| X1 | HOLDS | all 1536 / 3000 ordered sharing pairs anticommute, every other pair commutes, both markings (all pairs by vectorised sign; L=4 additionally every pair by forming both products) |
| X2 | HOLDS | 0 non-commuting among 147,456 / 562,500 ring-ring and as many ring-hop pairs, both markings |
| X3 | HOLDS | exchange value -1 at all 256 / 500 spheres, both markings |
| X4 | HOLDS | product of the three ring variables = +1 exactly (no X, no Z, sign +) for all 256 / 500 cells, all six orders, both markings |
| X5 | HOLDS | Z-support inside own contacts and legs for every ring; plain part is the plain ring variable; identical from all ten starts; ring signs both + and - occur (e.g. L=4 cyclic: 172 plus, 212 minus) |
| X6 | HOLDS | S = (-1)^(sum over the pairs on which the markings differ of E_c E_c'), 400 / 769 such pairs (my seed); carries every hop exactly; also verified with explicit matrices on the 6-contact graph |
| X7 | HOLDS | forty lowest levels with and without the rule differ by 0.0 (below 1e-15) for every one of the 256 cells and both markings; lowest level -5.108102, fortieth 0.302580 hbar c/d |
| X8 | HOLDS | without the rule: -2.0010, -0.9995 x2, +1.0005 x2, +1.9990 (worst deviation 0.0010 t); with the rule (all 8 markings): -1.73155 x2, -0.0030, +0.0010, +1.73255 x2 (worst deviation 0.0030 t); tolerance 0.01 t |
| Y1 | HOLDS | the hop carried round a ring is the ring variable itself, for all rings, both blocks, both markings, so +1 at rest; lowest level -3t at the zone centre only, single (next level there +t) |
| Y2 | FAILS | top of lowest band -1.0000 t (at H); bottom of second band -1.7321 t (at P); the bands overlap |
| Y3 | FAILS | product of the four levels runs from -3.000 t^4 (zone centre) to +9.000 t^4 (P); 1518 grid points negative, 12,230 positive, 76 zero |

Count: 11 of 13 hold in my own work (W1, W2, X1-X8, Y1); Y2 and Y3 fail.

Verdict lines as frozen:
- W1, W2 and X1 to X8 all hold -> "THE SIGN CAN BE LAID ON THIS NET, COSTS NOTHING IN SYMMETRY OR LIGHT, AND GIVES EXCLUSION" is the line the frozen rule gives.
- Y1 holds, Y2 and Y3 both fail -> "EXCLUSION ALONE DOES NOT MAKE THE TWO-PART WAVES THE LOW STATES" is the line the frozen rule gives.

## Which of these could have failed (my own derivations, pencil)

Once the marking of W2 exists (and it exists on any net: orient each pair at each sphere any way you like),
almost everything else is an identity:

- X1: the commutation sign of two dressed hops is (-1)^([c in T(c')] + [c' in T(c)]). By W2 this is -1 for a
  sharing pair, +1 otherwise. Identity.
- X2: for a hop c and any simple closed path r on any net with no doubled contact, the number of contacts
  of r, other than c, that share a sphere with c is 2 at each end of c that lies on r (or 1 + 1 if c is on
  r). Always even. So every such loop commutes with every dressed hop, and ring-ring follows because a ring
  variable is a product of dressed hops. Not special to the srs net; it would hold on any three-contact net.
  The only thing the blocks could break is a ring folding onto itself, and none does.
- X3: reordering three hops swaps three pairs, each -1. Follows from X1.
- X4: with the two spheres on the cell's threefold line as ends and the three chains A, B, C between them,
  the rings are B^-1 A, C^-1 B, A^-1 C; their product in that order telescopes to 1; other orders follow
  from X2. Identity given X2.
- X5: support is W2's locality; start independence is X2 (moving the start conjugates by one hop).
- X6: the two markings differ on a set of pairs; the product of (-1)^(E_c E_c') over that set does it. Identity.
- X7: follows from X2 and X4 (the three dressed ring variables on the cell commute and multiply to 1, so a
  sign that depends on the pushes removes them). In the no-unit states of a lone cell the Z-strings all
  evaluate to +1 and the rule reduces to flipping the sign of an even number of the three rings (e.g.
  -, +, -). My control with the rule broken on one ring moves the levels by 2.69, so the numerical test
  has teeth against a wrong implementation, but not against the mathematics.
- X8: the six states with the units apart form a ring of six; the product of the six hop signs is
  (-1)^3 = -1 for every marking (one sign per pair of contacts at the middle sphere). So half a turn is
  threaded. This is X3 restated as levels. The +-0.003 t offsets are second order in t/U through the four
  doubly occupied states.
- Y1: by rule 3 the ring variable IS the hop carried round the ring; "at rest" means it is +1. True by
  definition. That the lowest state is single is a fact of the plain neighbour matrix.
- Y2, Y3: facts of the plain neighbour matrix of the srs net (levels 3,-1,-1,-1 at the zone centre;
  1,1,1,-3 at H; +-sqrt3 twice at P). Nothing of the sign rule enters once Y1 is granted.

So the suite is a check of the construction and of its implementation. It could have failed through a coding
error or a wrongly built net; it could not have failed as mathematics. The one place where the particular
net matters is that its rings are simple closed paths in the blocks used.

## Extra, not a frozen test (done before step 3)

On a closed block the ring variables obey three relations beyond the cells (products over the three closed
sheets that wrap the block; 258 = 256 - 1 + 3 relations at L = 4, 502 at L = 5, ranks confirmed). I built
the three sheets and formed the dressed products: +1 for all three sheets, both blocks, both markings. So
"every ring at rest" is not obstructed on these closed blocks. Caveat: I showed the sheets are closed and
independent of the cells over the rationals; that they generate all relations over the whole numbers is
my expectation from how they were built, not a proof.

## Things the frozen tests do not reach (to compare with the RESULT's wording later)

- "With no unit present the medium's levels are unchanged" is tested on one cell with two freedoms (X7).
  For the whole medium it rests on X2 + X4 (+ the sheet products), i.e. on the pencil argument.
- "Picks out no direction" is not a numbered test; it rests on X1 (the same at every sphere) and X6.
- Y1 presumes every ring at rest with a unit present; no test asks whether that is the lowest state once
  units are present (the frozen §7 says so).
