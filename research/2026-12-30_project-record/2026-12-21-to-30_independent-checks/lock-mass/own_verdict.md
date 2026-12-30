# Own verdict on the frozen tests — "The lock and its mass" (key lock-mass)

Written by the auditor BEFORE opening the saved scripts, the saved outputs or the RESULT note.
Only the frozen note (`2026-12-21_contact-pattern-medium-lock-and-mass_prereg.md`) and, for the
model definitions M0 to M5 only, the earlier frozen note
(`2026-12-21_contact-pattern-medium-wave-and-charge-count_prereg.md`) had been read.

All code is my own, in `/home/user/audit/run2/lock-mass/own/`:

- `srsnet.py`: srs net from its textbook description (space group I4_1 32, Wyckoff 8a,
  cubic side 2 sqrt2 d), all closed walks of length ten, and the three-ring cells found as
  sets of rings whose oriented contacts cancel.
- `bloch.py`: my own zero-marks -> contacts -> rings -> cells matrices at a wave vector.
- `field.py`, `unbounded.py`: sums over grids of wave vectors, fields, shares, pairs.
- `block.py`, `block_tests.py`, `block_potential.py`: my own periodic 3^3 and 4^3 blocks,
  least-squares solves at fixed whole numbers.
- `physical.py`: conversion to physical units.

Units d = kappa = rho = 1.

## Structure found by my own builder (not a frozen test of this note, but everything rests on it)

- 4 spheres, 6 contacts, 6 ten-rings and 4 cells per repeating cell; no closed walk shorter
  than ten; every contact on 10 rings; each cell bounded by 3 rings (14 spheres), each ring
  shared by 2 cells with opposite sign.
- Cell centres are 1 d apart, three neighbours each, ring middle exactly at the midpoint.
- Periodic blocks: 3^3 gives 216 / 324 / 324 / 216 with ranks 215, 106, 215; 4^3 gives
  512 / 768 / 768 / 512 with ranks 511, 254, 511. These match the corpus counts quoted in the
  frozen notes (324, 215, 106, three left over).
- contacts-to-rings times shifts-to-contacts = 0 and cells-to-rings times contacts-to-rings = 0
  exactly; ranks 4, 2, 4 at 200 random wave vectors.

## How I read the model

With the whole numbers m fixed, the ring field is F = (ring sum) - 2 pi m and the energy is
(1/2) |F|^2. Least energy over all contact numbers leaves F with no component that a change
of the numbers can reach. On the unbounded net that is F = 2 pi (phi_c - phi_c') with
(net-of-cells Laplacian) phi = count. So E = (1/2)(2 pi)^2 G(0), G the lattice Green's function
of the three-connected net of cells. This is the frozen method 1.

## Verdict on each frozen test

### L1 exists — PASS
- Unbounded net: ring fields in units of a turn: 0.333333 on the three own rings, 0.166667 on
  the next six, falling after that. Largest of all rings within 16 lattice steps: 1/3 turn,
  under 1/2.
- 4^3 block, unit plus opposite unit 12 cells away, honest least squares over the 768 contact
  numbers at fixed whole numbers: gradient 7e-14, largest ring field 0.729 pi, and the whole
  numbers nearest to the relaxed ring sums are the ones put in. So it is a stationary point
  of the energy under P inside one quadratic branch.
- Note: "least energy" can only mean a local minimum. The state of no count has energy 0.
- By construction: the 1/3 turn is forced by the threefold symmetry of a cell plus the count
  being one. The only thing that could have failed is a ring somewhere exceeding half a turn.

### L2 stable — PASS (with one remark on the block)
- Second derivatives with whole numbers fixed = (contacts-to-rings)^T (contacts-to-rings):
  least eigenvalue -4e-14 on the 4^3 block, 254 positive (smallest 9.03), 514 zero.
- The zero ones: 511 are shifts of zero marks, 3 are uniform patterns a = A.(contact vector).
  On the unbounded net those three are also shifts of zero marks (chi = A.x); on a periodic
  block they are not. On the unbounded net at every sampled nonzero wave vector the zero
  patterns number exactly 4 = the shifts. So the frozen wording holds on the unbounded net;
  on a periodic block there are three extra free patterns, which should be said.
- Gaining or losing a turn: at fixed numbers a ring lowers the energy by a whole turn only if
  its field exceeds half a turn; largest is 1/3. With the numbers let go afterwards the
  change is 2 pi (2 pi/3 - |F|) >= 0, zero exactly on the three own rings (the unit sits in
  the next cell at the same energy). Nothing lowers it.
- By construction: positivity is automatic for a sum of squares.

### L3 one energy — PASS
- Raw sums: E(48^3) = 15.201755, E(96^3) = 15.320852; they differ by 0.777 per cent, inside
  1 per cent (not by a wide margin: the raw sums converge as 1/N).
- Extrapolated: 15.439950 from (48, 96); 15.439947 from a three-point fit on (24, 48, 96);
  15.439946 from the 96 sum plus the correction predicted from the bcc Wigner-lattice constant
  0.895929 and the far field (coefficient -0.5792020 predicted, -0.5792023 fitted).
- G(0) = 0.782197. E = 2 pi^2 G(0) = 15.43995 kappa. No free amplitude: the whole numbers fix it.

### L4 finite — PASS
- Finite: yes (15.43995).
- R times the energy outside R, total (extrapolated) less the part on rings whose middles lie
  within R of the centre of the unit's cell, fields from the 96^3 grid (and with the inner part
  also corrected to an unbounded grid, second number), against 2 sqrt2 pi = 8.885766:

  | R | rings inside | R x E_out (96 fields) | ratio | R x E_out (inner part extrapolated) | ratio |
  |---|---|---|---|---|---|
  | 8 | 1116 | 8.8795 | 0.9993 | 8.8775 | 0.9991 |
  | 10 | 2217 | 8.8733 | 0.9986 | 8.8695 | 0.9982 |
  | 12 | 3804 | 8.9201 | 1.0039 | 8.9136 | 1.0031 |
  | 14 | 6093 | 8.8732 | 0.9986 | 8.8629 | 0.9974 |
  | 16 | 9084 | 8.8854 | 1.0000 | 8.8700 | 0.9982 |

  All within 0.4 per cent; threshold 5 per cent.
- The extrapolated total carries this test: with the raw 96^3 total the ratios would be 0.89
  down to 0.79, a fail. The frozen method does specify the extrapolated energy.
- By construction in part: the limit 2 sqrt2 pi is the continuum far field of this net
  (acoustic eigenvalue of the net of cells = k^2/2 in five directions, cell density 1/(2 sqrt2));
  what is tested is that it is reached to 5 per cent already at 8 d.

### L5 turns — FAIL
- The state is at rest: every rate is zero, so any momentum or angular momentum built from
  rates is zero. Nothing reverses under time reversal because nothing moves. Not computed; this
  is an argument, not a number.

### U1 moves freely — FAIL
- Unbounded net: share of each ring in the patterns that a change of numbers can reach = 1/3
  for all six rings (average over a 16^3 shifted grid of wave vectors: 0.333333333333). So the
  stiffness of one ring's field at fixed counts is 3, and the least energy with the shared ring
  held at half a turn exceeds the rest energy by (1/2)(3)(pi - 2 pi/3)^2 = pi^2/6 = 1.644934.
  That is 10.654 per cent of 15.43995. Threshold: 0.1 per cent. Fails by a factor of about 107.
- 4^3 block, opposite unit 12 cells (9.80 d) away, explicit linear solve with one constraint:
  stiffness 3.02362 (= 768/254). With the honest whole numbers the three own rings do not hold
  equal fields (0.3646, 0.3333, 0.3021 turn) because a pair in a periodic block carries a
  uniform closed-sheet part (7.40 of the 35.04 total), and the three barriers are 1.094, 1.658,
  2.338. Without that part (field taken as 2 pi times a potential difference) the block gives
  27.637 for the pair, 1/3 turn on each own ring and a barrier 1.65789. Either way 3 to 7 per
  cent of the pair's energy, 7 to 15 per cent of one unit's. Fail.
- Ambiguity: the frozen text does not say whether the block solve keeps the closed-sheet part.
  I report both.

### U2 mass — FAIL
- Two units at distance R: energy (2 pi)^2 G(R) -> 4 sqrt2 pi kappa d / R = 17.7715 kappa d/R
  (my numbers at R of 8 to 9 d: 17.78 to 17.94). Setting that equal to alpha hbar c / R:
  kappa = 0.056270 alpha hbar c / d, so E = 0.868802 alpha hbar c / d.
- E = m_e c^2 at d = 0.868802 x 2.817940 fm = 2.4482 fm.
- Against 5e-28 m that is 4.9e12 times too large. At d = 5e-28 m the unit would weigh
  2.5e12 MeV = 4.9e12 electron masses. Against 6e-18 m: 408 times too large.
- I have not yet checked where 5e-28 m comes from. My own wave numbers: speed^2 = 32
  (c = 5.65685 = 4 sqrt2), first correction v = c (1 - beta (kd)^2) with beta = 0.146 to 0.173
  by direction.

### Overall, as frozen
- LOCK STANDS (L1 to L4 hold). L5 fails, reported apart.
- NOT YET A PARTICLE: U1 fails by a factor of about 107 (10.65 per cent against 0.1), U2 fails
  by a factor of about 5e12 in the contact length.

## Things the frozen note says are reported whatever the outcome (my numbers)

- Motions of its own: none. The matrix of second derivatives does not contain the whole
  numbers; finite differences of the energy under P about the relaxed state with the unit agree
  with the bare matrix to 2e-8. True by construction for this energy.
- Shares of the energy: three own rings 6.579736 = 42.615 per cent; with the next six
  9.869582 = 63.92 per cent; with the next twelve 11.515431 = 74.58 per cent.
- Field needed to push it over the step: the ring must go from 1/3 to 1/2 turn, so an added
  1/6 turn on that ring. For a uniform applied field along the step that is 0.370 e/(4 pi eps0 d^2),
  the field of one unit about 1.6 d away; 8.9e19 V/m at d = 2.448 fm. (My own reading of what
  "the field needed" means; the frozen note does not define it.)
- Pairs, unbounded net (from differences of G on a 64^3 grid):

  | cells apart | energy | largest ring field / half turn | allowed |
  |---|---|---|---|
  | 1 | 13.1595 | 1.3333 | no |
  | 2 | 19.7392 | 1.0000 (exactly half a turn, by the recursion G0-G1 = 1/3, G1-G2 = 1/6) | marginal: not under half a turn |
  | 3 | 22.951 to 23.107 | 0.829 to 0.837 | yes |
  | 4 | 24.444 to 25.137 | 0.742 to 0.770 | yes |
  | 5 | 24.444 to 26.367 | 0.667 to 0.742 | yes |
  | 6 | 26.306 to 27.143 | 0.698 to 0.732 | yes |

- Pairs, 4^3 block. Honest solve over the contact numbers at whole numbers along a shortest
  row: 1 apart 13.2109, 1.3385 (no); 2 apart 19.8934, 1.0078 (no); 3 apart 23.20 to 23.42,
  0.837 to 0.848 (yes); 4: 24.80 to 25.72; 5: 24.75 to 27.28; 6: 27.06 to 28.47 (all yes).
  Potential-only on the block: 2 apart gives 19.6621 and 0.99609 (yes, by 0.4 per cent).
  So whether a pair two cells apart "holds" depends on the formulation and on the block size:
  exactly marginal on the unbounded net, just over on the block with the closed-sheet part,
  just under without it. The safe statement is that the least distance at which a pair
  certainly holds is 3 cells.

## Ambiguities in the frozen text and the reading taken

1. "Extrapolated in the grid size as in the earlier result": I have not read the earlier
   result. I took a 1/N law (48 and 96), and checked it three ways.
2. L3 "the same to 1 per cent from the two grids": I compared the two raw sums.
3. "Rings whose middles lie within R of the unit's cell": middle = mean position of the ring's
   ten spheres; unit's cell = mean position of its 14 spheres.
4. "Within one and two further steps of the net of cells": the 6 rings joining first to second
   neighbours, then the 12 joining second to third.
5. "As far away as the block allows": farthest by straight distance (9.80 d), which is also at
   the largest count of steps (12). Nine other cells are also 12 steps away.
6. "1 to 6 cells apart": steps on the net of cells; all cells at each number of steps.
7. Whether block solves keep the uniform closed-sheet part of a pair's field: both reported.
