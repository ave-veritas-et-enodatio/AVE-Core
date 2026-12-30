# Q2, worked blind: which vacuum lies lower on Kelvin's net of corners with N = 24 kinds?

Own folder: /home/user/audit28/run/vacuum. Opened: QUESTION.md, prereg.md, src/sections, src/scripts. Nothing else.
Units: p = 1 (strength of making a pair on a seam), s = 1 (length of a seam), hbar c = 4/3 p s.

## 0. What I expect, written before any number (26 Dec, 15:20Z)

1. Light's cap on r: some 0.8 (0.75 to 0.88), the longest waves are the first to outrun light. Price in the sea P = 4 r.
2. The turning is concave: F(L) at m = 0 charges 3.77 for the FIRST unit and little for more. The note's A = 0.45 is the slope in a crowd,
   not the price of a unit. So the full vacuum should pay more than "1.5 A" at small m, some 3 to 5 p a corner at m = 0 if it is a plain
   product state. I expect the lead of the full vacuum to be small or doubtful at m = 0 (0 +- 2) and clear at m = 8 (2 to 3).
3. Kinds needed: some 10 at m = 0 (wide), some 4 at m = 8.
4. A third state: the obvious candidate is a sea whose corners are pulled towards L = 0 (halves tied inside corners). By hand the hop then
   keeps only 1/4 of its strength if corners are held at L = 0 for good, so a firm version must lose; a soft one (sea with corners leaning to
   small L) is the same phase as the full vacuum and only a better sum for it.
5. The price: P0 = 4 r (openness) less the own half's share of turning, some 0.35 at m = 0 and 0.2 at m = 8.

Plan. (a) free sums on the net; (b) strict upper limits: product state X = 1 times a sea (all moments of L in full), clusters for the dark one;
(c) sums beyond (second order); (d) a sampling in imaginary time that has no minus signs: the turning at a corner is written as a random
rotation of all halves on it, seams as +-1 lines; it solves the model with seams held to {dark, tied pair} exactly on a small box, which is a
strict upper limit for the whole model. From two starts (full, dark). This is "truly different" from the sums.

## 0b. Second sitting (26 Dec, 15:25Z on)
The first sitting was cut off after the scripts net, cap*, free, turning, flux, mknet, boxsea, ed and the sampler qmc.cpp had been written and all but the
sampler had been run (outputs in out/). Nothing of that was done twice except compiling. From here on: tests of the sampler, then its runs.

## 1. How I read the model
As in the question sheet. Seams with the tied state sigma.n times the cancelling one, over sqrt2. X acts on {dark, tied} only. The price enters every end alike.
"In the box" = 12, 24 or 48 corners with waves turned over at the faces. "In-step" and "strict" are the sampler's two energies (section 3). Energies in p a corner.

## 2. Light's cap (cap.py, cap2.py, cap3.py; out/cap.txt)
P = 4 r makes the end at rest cost nothing; E = (4/3) k for long waves for any r. The next order goes with the direction and changes sign at
r = 0.75119 along the cube's axes, 0.891 along (210), 0.944 along (110), (211), (321), 0.984 along (111). So the cap is **r = 0.751192** (30-digit arithmetic, k = 1e-4, good to 1e-6),
set by long waves along the cube's axes. At the cap no wave of the lowest level is faster than light (1,500 waves over the zone + 26 lines), and no higher level (600 waves: 0.995 at most).
By numbers, not by proof, for the whole zone. At r = 1: phase 1.069, group 1.124 times light.

## 3. Tools and their tests
- free.py: sea by singular values. turning.py: exact chance of each L at a corner in a product state, whole units only (character integrals). Both agree with <L(L+1)> by hand.
- strict.py, more.py: strict upper limits on the endless net: product states (X = +-1 on each seam, sea on top), F(L) in full, no expansion.
- second.py: second order in V = sum F - s N, with exact rotation integrals of the 24th power of the determinants (norms come out 0.9999). A first version was wrong
  (too few angle points; ends counted in the wrong basis); its norm check failed, it was thrown away.
- qmc.cpp: sampling in imaginary time. The turning at a corner is a mean over rotations with weight > 0, a seam is a line of +-1 between rotations, each kind gives one
  determinant >= 0 (time reversal), so there is no minus sign at any number of kinds. Seams are held to {dark, tied} at every step but the middle one. The measured "strict" energy is the
  mean of the full Hamiltonian in a true state of the full space (mirror-symmetric steps), so it is an upper limit for the box at any step size, up to its sampling error.
  "In-step" is less noisy, has a step error c eps^2 (c = -290 to -400), and is used for differences and for step -> 0.
- Test: the very same finite-step state built from all states of tiny pieces (ed_path.py): 24 cases (2 and 3 corners, 1 and 2 kinds, both tied states, both starts, m = 0 and 4), rms pull 1.13.

## 4. Price of a light electron
Product state: P0 = 4 r - (own half's share). The sampler then measures what one more end at rest costs (a test kind with plain boundaries): -0.037(7), -0.028(6), -0.014(3) at m = 0, 2, 8.
P0 = 2.79, 2.80, 2.80, 2.83, 2.87 (+-0.01) for m = 0, 1, 2, 4, 8 (m = 1 and 4 between their neighbours). Own half's share 0.21 to 0.13.

## 5. The table, 24 kinds (final.py, out/final.txt)
| m | P0 | strict, endless, full | strict, endless, dark | full, best | dark, best | lead | floor |
|---|---|---|---|---|---|---|---|
| 0 | 2.79 | -27.437 | -25.62(3) | -27.7 | -25.9 | 1.78 | -34.8 |
| 1 | 2.80 | -28.501 | -26.68(3) | -28.8 | -27.0 | 1.79 | -34.7 |
| 2 | 2.80 | -29.268 | -27.44(3) | -29.5 | -27.7 | 1.80 | -34.5 |
| 4 | 2.83 | -30.207 | -28.38(3) | -30.4 | -28.6 | 1.82 | -34.2 |
| 8 | 2.87 | -31.008 | -29.17(3) | -31.1 | -29.2 | 1.84 | -33.5 |

Strict columns are at the product-state price (2.7555 ... 2.8597), "best" at P0 of the table, with second order (box of 24) and untied halves. Error of the best levels +-0.07, of the lead +-0.1
(draw of patterns 0.03, sampling 0.04, price 0.02, box 0.05).
"Dark" here is the state in which every seam has a definite lit/dark count at bottom, dressed by the sea = all ring signs laid over each other with one weight.
- Ways that differ, full vacuum, box of 12, m = 0, 1, 2, 4, 8: product + second order -27.93, -28.95, -29.67, -30.50, -31.17; sampled (step -> 0) -27.93(2), -28.96(3), -29.66(2), -30.49(2), -31.16(1).
- Lead, box of 24, 8 patterns: product 1.90(11), strict sampled 1.96(11), in-step 1.92(11), at m = 0; at m = 4 1.91, 1.96, 1.92. Box of 48, 2 patterns: 1.94, 2.06, 1.98.
  The spread is the patterns'; pair by pair sampling adds 0.02 to 0.06 to the product's lead. Endless net, 72 patterns: 1.82(3).
- **At 24 kinds the dark vacuum is no state that lasts.** Started dark (every seam |0>), box of 12, m = 0: at depth 0.4/p in imaginary time already lit 0.48, 7 ends; energy -26.0(1) and -26.3(1)
  from random starts, frozen ring patterns that slide down; one of four runs went over to the plain one. From an even start -27.62(4), -27.86(6), -27.90(7) at depth 0.4, 0.8, 1.6: the full vacuum.
  Seams flip their sign 0.001 to 0.004 times per 1/p, so ring moves bring the dark one at most 0.01. "Next to no line runs through" does not occur: a seam alone would win 5.6 a corner.
- Estimate: order of the rings is lost at some 3 wrong rings in 100 (published numbers for the cubic net), 0.1 p a corner over the full vacuum (wrongrings.py). So no hump holds the dark one up.

## 6. Third states (third.py, patterns.py, flux.py)
- All 8,192 ring patterns that repeat with the cube: plain lowest, next 0.59 higher, mean 1.82 higher, at every m. Descent from random starts on 48 corners ends 0.5 higher.
- Seams lit less or more than half: +0.25 at 0.45, +0.38 at 0.55 (best at 0.495, gains 0.003). One seam in four shut +8.7; half of them +15; pairs of corners +22; squares alone +15.
  Curvature of the energy against uneven seams at least 128 p for a cube cell in 24 random directions of the seams' angles: a local minimum (by draw, not proved).
- Halves tied firmly inside corners (turning 30 times dearer, L = 0 at 0.998 of corners): -3.2(1) at the best. 24 p too high. Softer leaning to small L is in the second order (-0.6 to -0.2).
- Halves untied and tied again: -0.094 to -0.03, in both vacua alike.
- Surplus of ends in every kind: costs at every density tried.
- Sampling from either start, depth up to 1.6, box of 12: nothing lower than the full vacuum. This covers every state of the box with charge nought in each kind and seams at {dark, tied} between steps.
- Floor: F >= 0 and the sea is concave in the seams' strengths, so no state lies under the lowest sea at price P0: -34.8 to -33.5 if the plain pattern is the lowest (checked, not proved).

## 7. Kinds and the thing that turns
- Lead of the product states: 0.076 p for each kind, at any m. Against it stand the seams' flips at few kinds.
- m = 0: 4 kinds, dark lower (-3.2 against -2.7, box of 24); 5 and 6 kinds, both starts end in ordered rings (X6 0.8 to 0.9); level at 4.5(5). By sums (lone seams against product + second order) 5.5.
  m = 4: level at 3(1), sums 4. m = 8: 2 kinds are enough, 1 is open. Prices by the product state, off by 0.25 at 4 kinds, m = 0.
- Turning y times dearer than F, 24 kinds, m = 0, price re-set by sampling (2.62, 2.38, 2.19, 2.0 at y = 2, 4, 6, 8): full lower at y = 4 (by 2) and 6 (by 1 to 1.6), dark lower at 8 (by some 2);
  level at y = 7(1). With m = 0 F goes as one over the rim's radius: radius over 0.07(1) s, the note's s/2 is seven times that. Heavier only helps. No least weight.
  At y = 10 and 30 there is a real dark vacuum: lit 0.06 and 0.03, 0.6 to 1.3 ends, L = 0 at 0.91 and 0.998.

## 8. If the two halves simply cancelled
Product states: the same to the last digit. Sampled, box of 12, step 0.025: m = 0 in-step -28.13(4) against -28.16(3), m = 4 -30.71(2) against the same runs of sigma.n within 0.05. Both states change sign
when a seam is walked the other way, as the note's signs ask. What changes is how halves untie (tiny pieces, out/ed.txt: up to 0.2 a piece).

## 9. Expected and found
Cap 0.8: found 0.751. Lead small or doubtful at m = 0: wrong, 1.8 at every m. Kinds 10 at m = 0, 4 at m = 8: found 4 to 6 and 1 to 2. Third state none: held. Price as expected, share 0.21 and not 0.35.

## 10. Slips on the way
The curvature first came out as 9, which was only the start value of the search; run again with the start value taken away.
Two queued lists did not start or stopped (a wait that matched itself); the stiffness runs of list2 had a wrong price, never ran, and were replaced by list7 and list8. all.sh repeats everything.
