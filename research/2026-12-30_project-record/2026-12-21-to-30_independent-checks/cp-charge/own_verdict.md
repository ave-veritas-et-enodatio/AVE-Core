# Own verdicts on the frozen tests (charge part), written BEFORE opening the saved scripts, saved outputs or the RESULT file

Auditor's independent work. Date 2026-12-23. Frozen file read:
`research/2026-12-21_contact-pattern-medium-wave-and-charge-count_prereg.md` (all of it).
Nothing else in the repository was opened. All code is my own and is in `own/`:
`own_net.py`, `own_cells.py`, `own_struct.py`, `own_green.py`, `own_green_analyse.py`,
`own_charge.py`, `own_dynamicsP.py`, `own_farfield.py`; outputs are the `own_*.json` / `.log` files beside them.

Scope: structure tests K1 to K3 (K2, K3 are "how the rings close into cells"), charge tests F1 to F5 for
each reading, and the overall charge verdict. Wave tests T1 to T5 are another auditor's and were not done.

## How I built things

- **Net.** srs from the textbook description: space group I4_1 32, Wyckoff 8a, representative (1/8,1/8,1/8)
  and the three others (3/8,7/8,5/8), (7/8,5/8,3/8), (5/8,3/8,7/8) plus body centring; cube side a = 2 sqrt2 d;
  joins at distance a sqrt2 / 4 = d. Found: 3 joins per vertex, the three bonds coplanar and summing to zero,
  4 vertices per primitive cell, no closed walk shorter than 10, 15 ten-rings through every vertex,
  6 ten-ring classes per primitive cell (so rings = contacts in number).
- **Cells.** Searched for all sets of three ten-rings whose edges cancel in pairs (two rings can never cancel).
  Found exactly 4 per primitive cell. Each has 14 spheres and is three five-step paths joining two spheres,
  the three rings being the three pairs of paths.
- **Operators.** Integer tables d0 (spheres to contacts), d1 (contacts to rings), d2 (rings to cells) on
  periodic blocks of 3^3 and 4^3 cubes, and their 6x4, 6x6, 4x6 forms at a wave vector.

## Ambiguities in the frozen text and the reading I took

1. **F2, "least energy ... R times that energy".** I took "that energy" to be the part of the pair's least
   energy that depends on R (pair energy minus its value at infinite separation). On a finite grid of wave
   vectors the pair function carries an offset of about -0.58/N per unit product (N^3 grid over the primitive
   cell), which at N = 64 is larger than 2 per cent of the Coulomb term; I removed it by extrapolating
   N = 64, 96, 128. Raw 64^3 values with no correction give R x G between 0.30 and 0.38, not a constant, so
   how the saved script handles this matters.
2. **F2 directions.** I used every pair of spheres (same or different sublattice) whose separation lies along a
   member of the families <100>, <110>, <111>, 8 d <= R <= 17 d (396 pairs, 15 distinct distances).
3. **F1 "kept exactly in time" with the angle.** With P the whole number on a ring is the nearest one, so it
   can jump when a ring sum passes an odd multiple of pi. I read "kept" as: the net count inside any closed
   surface of rings changes only when a whole unit crosses that surface. The count of one given cell is not an
   invariant at large amplitude (see below).
4. **F3.** Read as its name says: is the count a whole number that cannot be dialled continuously.
5. **Method step 4** names only the 4x4 sphere matrix. For reading S the matching matrix is the 4x4 cell
   matrix d2 d2^dagger; I built that independently and did not rely on K3 to borrow the sphere result.

## Structure

| Test | My verdict | Numbers (file `own/own_struct.json`) |
|---|---|---|
| K1 alike | PASS | every contact on 10 ten-rings (3^3 and 4^3 blocks); the 6 ring classes have one and the same multiset of 45 sphere-to-sphere distances {1:10, 1.732:10, 2.236:6, 2.449:6, 2.646:8, 2.828:2, 3:3} |
| K2 cells | PASS | 3^3 block: 216 spheres, 324 contacts, 324 rings, 216 cells; 4^3: 512, 768, 768, 512. Every cell bounded by exactly 3 rings, every ring in exactly 2 cells, d2 d1 = 0 as integers, a consistent orientation exists (every ring +1 in one cell, -1 in the other). Ranks d0, d1, d2 = 215, 106, 215 (3^3) and 511, 254, 511 (4^3); rings minus rank(d1) = 218 and 514 = (cells - 1) + 3. The triple search returned no extra triples: exactly 4 per primitive cell, so no selection was needed. |
| K3 mirror | PASS | cell graph is 3-regular, no double joins, girth 10, 324 (768) ten-cycles; joined cells are at distance exactly d; the cell centres are exactly the point-inversion images of the sphere sites and the inversion carries joins to joins (a graph isomorphism realised by an improper motion); a hand-sensitive number (mean over 3-step paths of (e1 x e2 . e3)(e1 . e3)) is -0.176777 for spheres and +0.176777 for cells. No cell centre is on a sphere site. |

Caveat on K2: the three "faces" of a cell are three ten-rings sharing two spheres; "cell" here is a
combinatorial statement (edges cancel, d2 d1 = 0, Euler count 4 - 6 + 6 - 4 = 0 per primitive cell). I did not
build spanning surfaces for the rings; none is needed for the counts.

## Charge tests

Units d = kappa = rho = 1. G is the lattice Green's function of the 3-neighbour net; I find, for the infinite net,
G(0) = 0.782197 and R x G(R) -> sqrt2/pi = 0.450158 (analytic: uniform-mode stiffness k^2/2 per 4 spheres,
primitive-cell volume 8 sqrt2 d^3, no relaxation because the three bonds at a sphere sum to zero).

### Reading R (field rho adot on contacts, count on a sphere)

| Test | My verdict | Basis |
|---|---|---|
| F1 | holds, but it is an identity | d1 d0 = 0 as integers, so d/dt (d0^T rho adot) = -kappa d0^T d1^T d1 a = 0 for every sphere separately. Exact evolution on the 3^3 block from random data: largest drift of any sphere's count over t = 0..200 is 7.6e-14 (counts of size up to 4.4). Flux through a closed surface = enclosed count for 200 random fields and sphere sets to 3.6e-14; for a relaxed +/- pair the flux through 8 nested surfaces is 1.000000000000 each time. This is the discrete divergence theorem; it could not have failed once M2 is assumed. Note also the count of each sphere is frozen in place: the object cannot move. |
| F2 | PASS | 396 pairs, 8 d <= R <= 17 d, along <100>, <110>, <111>: R x G in [0.447411, 0.453499]; largest departure from sqrt2/pi 0.74 per cent, from the mean 0.69 per cent. With the 64^3 grid alone (self term extrapolated): 0.79 per cent. Energy of a pair = Q1 Q2 x 0.4502 d / (rho R). A real numerical test, though any cubic net with a 3-D Laplacian passes it far enough out. |
| F3 | FAILS | count = d0^T rho adot is linear in the rates: any real value. |
| F4 | FAILS (as worded) | reversing every rate reverses the field and the count. |
| F5 | holds | least-energy field at fixed counts is a pure gradient (ring sums of the field 0). Shell energies of one unit match Coulomb (ratio 0.94 to 1.09 for shells between 3 d and 32 d), the eight octants agree to about 1 per cent beyond 8 d, and no single contact holds more than the Coulomb bound. |

Reading R alone: F3 and F4 fail, so not a pass.

### Reading S without the angle

Count in a cell = kappa d2 d1 a. d2 d1 = 0 as integers (both blocks), so every count is exactly zero for every
state (numerically 3e-16 relative; during the time evolution above 2.6e-13). There is no object; F1 to F5 have
nothing to act on. Not a pass. (This is also an identity once K2 holds.)

### Reading S with the angle P

Count in a cell = kappa x (sum outward of (ring sum - 2 pi m)) = -2 pi kappa (d2 m). One unit = 2 pi kappa.
It lives in a cell of three rings, whose centre is a node of the opposite-hand net.

| Test | My verdict | Basis |
|---|---|---|
| F1 | holds, by construction, in the sense of reading 3 above | flux of the ring field through 7 nested closed ring surfaces round one unit of a relaxed pair (4^3 block) = -1.000000000000 x 2 pi every time (identity: d2 d1 = 0). In time (my own run, 3^3 block, frozen P energy with m = nearest whole number): with random rates of size up to 0.6 the two units stay in their cells for t = 60; at size 1.0 units hop, the first change at t = 2.13, and the pair has annihilated by the end. In every step the total stayed 0 and every change was a +1/-1 on cells sharing a ring. So the count is conserved locally, not cell by cell, and a pair can be made or destroyed at finite amplitude with no added law. |
| F2 | PASS (given P and K2) | least energy at fixed whole numbers = (1/2)(2 pi)^2 n^T (d2 d2^T)^+ n (my derivation; plus a uniform-field term on a periodic block). The 4x4 cell matrix has the same spectrum as the sphere matrix at every wave vector (6.7e-15), and its pair function gives the same table: R x G in [0.447411, 0.453499], within 0.74 per cent of sqrt2/pi for 8 d <= R <= 17 d. Pair energy = n1 n2 x 4 pi sqrt2 kappa d / R = 17.77 kappa d/R; in terms of counts Q = 2 pi kappa n: Q1 Q2 x 0.4502 d/(kappa R). |
| F3 | holds, by construction | the count is 2 pi kappa times a sum of whole numbers. That is what P says. |
| F4 | holds, by construction | the count and the field are functions of the numbers a only; no rate enters. |
| F5 | holds, by construction, with one caveat | 4^3 block, two cells 5.000 d apart: row 1 (7 rings) and row 2 (9 rings) give the same energy 28.709659210003 and the same ring field ring by ring (largest difference 7.5e-15); row1 - row2 is a ring-sum pattern of whole numbers on contacts (residual 1.4e-15), i.e. the two differ by a relabelling a -> a + 2 pi (whole number), which P declares to be no change. Caveat: on a periodic block a row that goes round the block the other way (my row 3, 15 rings) gives 34.878162, because the block then carries a different uniform field (1.9277 against 8.0962 on top of the same Coulomb part 26.782002). That is a property of the closed block, not a line that stores energy, but it means "the same energy for two rows" is only true for rows in the same class, and that the 4^3 block energy is not the open-space pair energy. Largest ring field in the relaxed pair is 0.715 pi, below pi, so m = nearest whole number is self-consistent. |

### Field energy of one unit (my numbers)

- Infinite net G(0) = 0.782197 (three-grid extrapolation; 64^3 alone gives 0.773147).
- Reading R: (1/2) G(0) Q^2 / rho = 0.39110 Q^2/rho.
- Reading S with P: 2 pi^2 G(0) kappa = 15.4399 kappa per unit (finite, no cut-off needed, because the unit is
  spread over a cell). Equivalently 0.39110 Q^2/kappa with Q = 2 pi kappa.

## Overall charge verdict (mine)

**PASS ONLY WITH THE ANGLE**, under the frozen rule: reading R fails F3 and F4; reading S without P has no
non-zero count at all; reading S with P satisfies F1 to F5.

What I would insist on being said beside that verdict:

- With P, F1, F3, F4 and F5 are true by construction (they restate what P and M2 put in: this is the textbook
  compact lattice gauge field and its monopole). Only F2 is a numerical test with a threshold, and it is the
  generic far field of a lattice Laplacian. K2 and K3 are the genuine structural findings.
- The count that passes is the ring-sum ("magnetic-type") count, not the rate ("electric-type") count. The model
  does not contain both a passing electric count and this one; which is "charge" is a labelling choice.
- "Kept exactly" means locally conserved. Units can hop and a +/- pair can annihilate when ring sums reach pi.
- Without added law nothing fixes that there is one sign or one size of unit beyond 2 pi kappa, and nothing was
  tested about what makes or holds a unit.
