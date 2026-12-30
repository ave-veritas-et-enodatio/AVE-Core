# Check of the bending number (Q1442 to Q1445, first half of Q1448), 2026-12-26

Order kept: test note, own work, own_verdict.md (dated line in it), then scripts and outputs, then the result note, then the living document.

## 1. In plain words
- The number is right for what was computed. Own nets, own code, own seeds: light's noise a voxel falls by 2.25 +- 0.05 beats for each R s^2 with plain springs (note: 2.21 +- 0.07) and by 1.63 to 1.76 with whole lines (note: 1.70 +- 0.04). The sign is safe by far more than the fit's freedom (+-0.1 to 0.2).
- It also holds for a wave of gravity. Tested by an own direct sum, not only by the argument.
- It does not hold "for any foam" as a number or as a ratio to sliding. The sign holds for all I tried. The ratio runs from 0.5 (thrown) through 1 (corners moved toward the middle of their rooms) to about 5 (good order, if it can re-form in the bent space).
- Two sentences claim more than the work shows: "nothing but the lost contacts makes the sign", and "more even voxels: nothing, the ratio stays under one".
- One condition is not spelled out with its weight: the room must not change with the bend. Ten per cent of a voxel's side for each R s^2 undoes the sign or makes the match.

## 2. What I ran (all in this folder)
- own_poisson.py: closed integral for plain chance. Slope at nought -0.5224; 5 points give 5 blocks. A straight line over 70 to 700 voxels gives -0.505 (3 per cent short), with a free start -0.496, with a second-power term -0.5225 (right to 0.0001).
- own_lib/own2/corners.c, stat2.py, an2.py: nets on the ball by hull, flat by periodic Delaunay. Checks: Euler count, room by A g/3, lowest rates 2/rho six times and 3/rho sixteen times, number of waves = blocks + 1 (ball), - 2 (flat). Noise split into a sum over contacts p (many nets, up to 3,200 voxels) and u - p (nearly constant, few nets with all levels).

| foam | blocks flat | their slope | noise flat | slope (plain) | C (whole lines) | slope/C |
|---|---|---|---|---|---|---|
| plain chance | 6.767 | -0.521(3) | 27.7 | -2.75(9) | 4.52(15) | 0.61 |
| thrown 0.5 | 6.726 | -0.516(3) | 25.1 | -2.62(7) | 4.61(21) | 0.57 |
| thrown 0.8 | 6.536 | -0.492(2) | 21.3 | -2.25(5) | 3.42(7) | 0.66 |
| balls 0.9 | 6.403 | -0.477(3) | 19.7 | -2.25(10) | 2.85(7) | 0.79 |
| balls 0.95 | 6.298 | -0.466(3) | 18.2 | -1.87(7) | 2.58(7) | 0.73 |
| centroidal, 200 steps | 5.98 | -0.447(9) | 13.8 | -1.6(2) | 1.01(3) | 1.6 |
| A15 to the 120-corner solid | 5.75 | -0.42 | 10.8 | -1.09 | 0.20 | 5.4 |
| C15 to the same | 5.67 | -0.37 | 10.6 | -0.94 | 0.19 | 5.0 |

  (last two: chord between a flat crystal and one ball of 120 corners, R s^2 = 1.8; two different patterns, so a hint only)
- cvt_whole.py: thrown at 0.8, then each corner moved k times to the middle of its room. Whole lines in both numbers. k = 0: 0.50(3); 2: 0.57(2); 10: 0.76(4); 60: 1.24(7) (line fit 1.08(5)). Narrow walls 0.71, 0.60, 0.43, 0.27 a voxel.
- gwnet.py, gw.c, gwrun.py: flat periodic box, metric dz^2 + e^phi dx^2 + e^-phi dy^2, phi = h cos kz, R = -phi'^2/2 exactly, room unchanged. Straightest distances to the order needed (checked against relaxed paths to a few parts in 10^4), blocks by empty balls in that metric. 183 nets of 1,690 voxels, h = 1.5: blocks -0.480(7) a unit of R s^2 (ball: -0.492), noise -2.1(2) (ball: -2.25). A second box (h = 0.8, 86 nets): -0.49(2), -2.1(5).
  Own faults on the way: a first run put the middle of small walls slightly off the wall and gave no slope of the noise; found because the narrow walls were too large, mended, rerun. Kept in old/.
- own_slide.py: cranking sum with a single contact with whole lines. Plain springs have no mean (hundreds to thousands), as the note says.
- lines_shift.py, lines2.py: whole lines. Flat -4.45(3) of 21.3 (note -4.38), slope +0.49(3) (note +0.50). A second way (narrow walls taken out of the net with their triangles and put back alone) agrees to 0.04 to 0.14 beat and to 0.02 in the slope. So "each wall by itself" is good enough here.
- eq.py, eq2.py: same corners through both codes agree to 2 parts in 10^9. Balls of 0.95 stirred 200 rounds by the saved code: 6.319(3) blocks; 1,500 rounds by the same code: 6.300(4); own: 6.299(2). So 200 rounds are too few there.
- refit.py: their saved table refitted.

## 3. Derived
- Smooth light: rates n/rho, 2(n^2-1) each. Given shortest wave -L^2 R/24pi^2, given number +L^2 R/24pi^2, sliding L^2/40pi^2. 5/3 for any cut that counts each wave with a weight; the second half only for a sharp edge (the note says so: -2.0 with a soft one). With a cut that respects Einstein's symmetry (heat kernel) light's sign is the other one; so smooth light by itself does not vouch for the sign.
- Conversion to d and d': right.
- Room: noise = A/s, so s -> s(1 + c R s^2) gives slope kappa - A c, A = 16.9 to 21.3. c = -0.10 undoes the sign, c = +0.10 gives the match with sliding. It drops out only if the TOTAL energy is at its least with respect to the room at no bend. Then light's share at fixed room is the right partial share. But what holds the foam against the noise's push has a bending share of its own, and the note's own figure (2.3 to 3.3 beats a contact make the match) shows that a small part of 17 to 21 beats is enough.
- One term only: right if the energy is local, even in space, the foam has no memory, no change of the pace of time enters, and the term with no slopes (17 to 21 beats a voxel times the change of room) is cancelled by the rest. The test note names none of the last two.
- Fewer blocks: the angles of a block in a round space add up to more, so fewer fit. Estimate -(blocks)/(4 pi gap) = -0.42 to -0.44, found -0.37 to -0.52. The sign of the count is nearly geometry; the size is not.
- A rule for all foams tried: the noise falls by 9 to 12 per cent for each R s^2. No rule for the ratio to sliding.

## 4. Is "the lost contacts" a finding?
Leftover in the noise (their data, plain / whole lines): power 1: -0.60 / -0.43; power 4/3: -0.07 / -0.01; power 2: +1.00 / +0.84. Own: per contact -0.86, per block -0.65, mean gap unchanged, mean wall +5 per cent, mean rate a contact -5 per cent. The 4/3 comes from smooth light and is not shown for foams (between flat crystals it is nearer 2). Fair words: the lost contacts make two thirds to all of it, by how one divides.

## 5. Faults
- B1 (medium) result sections 7 and 10, living 9UD "What does not help", "What failed": evenness is called no dial. True for hard balls of 0.6 to 0.95 only. Moving corners toward the middle of their rooms takes the ratio through one.
- B2 (medium) result title/sections 1, 2, 5, living 9UD: "nothing but the lost contacts", "nothing is left of it", "Bending counts contacts". Hangs on the power 4/3.
- B3 (medium) result sections 1, 2, 4: the room. Named as put in, but not how much hangs on it, nor the condition, nor that the holding energy's share is uncounted.
- B4 (low) living 9UD: "any dial moves one and hardly the other". In its own table ticks take bending from 1.70 to 0.57.
- B5 (low) the errors +-0.04 and "42 errors" are for one form of fit; with a cubic term 1.47(13) and 1.99(19).
- B6 (low) balls of 0.95 not settled after 200 rounds; noise there 2 per cent too high.
- B7 (low) test note: conditions of "only this one term" missing; the result does not say that the number was not computed for a wave. The claim itself passed my test.
- B8 (low) result section 5: all known smooth waves "minus 0.4": 20 - 18.75 - 1.67, holds for plain waves with no direct tie to curvature and one highest rate; with the other common tie (1/6) it is +1.25. "Nearly cancel" stands.

## 6. Verified directly / inferred / not checked
Verified directly: all numbers of section 2 above; both codes on the same corners; the refit; arithmetic of lags, shares, joules.
Inferred: that a weak bend gives what 0.17 < R s^2 < 2.6 extrapolates to (backed by plain chance); the ordered row; the condition on the room (algebra).
Not checked: ticks, cubic net, freezing at other pressures, the voxels' own trembling, Nesterov and Solodukhin, Collins and others. Kleinert and Zaanen: abstract page and a machine reading of the paper; the curvature term is kept and the stress term dropped at long distances, which is near what the note says.
