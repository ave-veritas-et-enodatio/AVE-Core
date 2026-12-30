# WORK: floor under all sign patterns (part 2) and the corner net (part 3)
Blind second reader. Everything here is made with my own small scripts in this folder.
Not opened: the test note, the git folders, other workers' folders, the project's memory.

## 0. Guess, written before the first sum
Part 2, Kelvin's foam, r = 0.85, E = 14 r, walls alike: **the pattern without wrong seams wins.** I give it 90 in 100.
Part 3, corner net, r = 0.75, E = 3: **the pattern without wrong rings wins too** (4-rings and 6-rings both +1). 90 in 100.

Reasons, by hand, before any sum:
1. Write q = E(1+X), X = (-r S + B)/E, S = steps with signs, B = pairs with signs. Then to third order
   Tr|1+X| = Tr 1 + Tr Re X + (1/2)Tr b^+b + (1/2) Tr(a b^2),  a = -rS/E, b = B/E.
   Second order: 14/(2E) a state, the same for every pattern. Third order: one step and two pairs round a seam.
   The spin trace is 2 n1.n2, and n1.n2 = -cos(inner angle) < 0 in a triangle, so a RIGHT seam lowers the level by
   r * 2 * (sum of the cosines of the three inner angles) / E^2. Kelvin: 1/3 + 2/sqrt3 = 1.488, so
   0.85*2*1.488/141.61 = 0.01786 a seam, 12 seams a voxel, 0.214 a voxel. Turning a seam wrong costs 0.0357 in this order.
   Three steps round a seam cancel exactly in this order (because A = E - rS stays positive).
2. Wrong seams come in closed loops (each corner has an even number of them), so the smallest wrong pattern is one
   square wall turned over: 4 wrong seams, about 0.14 in third order.
3. What could upset it: E = 14 r is where the series is at the edge of converging (light electron).
   I expect the light electron to hurt the plain pattern a little (levels at nought give nothing), but there are few of them (k^2 dk).
4. Part 3: a mirror argument (Lieb) should work, since each ring is cut in half by a mirror that passes through
   no corner. The usual result is -1 through rings of 4 for ends without turning. Here the half unit's own turning round a square
   already gives (sx sy)^2 = -1, so the walls' signs should be +1. (This is derived below, in section 4.)

## 1. First numbers (t1.py, t2.py)
Plain pattern, endless Kelvin foam: level -1.494652 a voxel (last digit; k-sums 24..64). All walls over: -1.01845.
Single wall over in a box of 128: +0.24 (square, 4 wrong seams), +0.33 (six-sided, 6): 0.054-0.060 a wrong seam (0.036 in third order).
Floor from Tr q^+q alone: 2(E - sqrt(E^2+14(1+r^2))) = -1.94684.

## 2. The floor that worked (lp1.py): derivation
For any P > 0: |q| <= in trace 1/2 (q^+q P + 1/P). Take P = g(A), A = E - rS (this uses the pattern's own S).
q^+q = A^2 + B^+B + [A,B]; the last drops out under the trace with g(A). So for every pattern
   Tr|q| <= 1/2 Tr[ phi(A) + B^+B g(A) ],   phi(a) >= g(a) a^2 + 1/g(a) on 0 <= a <= 28 r.
(A >= 0 for every pattern, since |S| <= 14 = number of neighbours.)
Write phi and g as polynomials in S. The trace is a sum over closed walks. One walk of L steps has the sign of its ring
and, summed over its L starting points, the weight  2 * sum_v [ phi_L + g_(L-2) cos(theta_v) ],
theta_v the inner angle at corner v (B_ij B_jk gives 2 n_ij.n_jk = -2 cos theta, and B^+ = -B).
If phi_L + g_(L-2) * mean cos >= 0 for every closed walk, every ring wants the sign +1, and the plain pattern is the maximum
of the right hand side. Mean cos of a closed polygon lies between -cos(2 pi/L) (Fenchel: a closed line turns by at least 2 pi) and 1.
So the best floor of this kind is a linear program over the coefficients. No cut-off, no search.

## 3. The floor made tighter (area.py, rings.py, rings8.py, lp3.py, verify.py)
Section 2 asks that EVERY ring wants +1. That alone gives -1.50882 (short of the plain level by 0.0142; lp1.py, 12 to 20 steps).
Better: a ring may want -1 if the seams pay for it. A ring spanned by A seams has the sign (product of those seams), so
   (1 - sign of ring) <= sum over the spanning seams of (1 - sign of seam).
All 12 seams a voxel are alike by symmetry, so on the average each seam is asked for sum(|weight| x A)/12.
Rings of 3 to 8 steps are counted one by one (rings.py: number, mean cosine, spanning area; 12.4 million walks for 8 steps;
912 of them were given the too large area 99, which only weakens the floor). Longer ones: spanning discs from a tree of paths (area.py).
Rings that are one seam with tails count with their own sign. Rings that want +1 are dropped (they only help).
Linear program lp3.py; result checked from scratch by verify.py (2,000,001 points in a, trace over the zone exact for these degrees):

| certificate | proved for every pattern of wall signs, endless Kelvin foam, r = 0.85, E = 14 r, walls alike |
|---|---|
| lp3_M8.npz | level >= -1.498813 a voxel; the plain pattern has -1.494652. **No pattern lies lower than the plain one by more than 0.0042 a voxel (0.28 %).** |
| lp3_M8_dense.npz | level >= -1.499975 + 0.02345 x (wrong seams a voxel). **A pattern that beats the plain one has fewer than 1.89 % of its seams wrong.** |
| same | A pattern that repeats after n voxels has 0 or at least 4 wrong seams a repeat, so for n <= 17 it lies above the plain one. **Every pattern that repeats after 2x2x2 cubes (16 voxels) or less is settled: the plain one wins.** |

More steps (up to 20) take the 0.0042 only to 0.0040. The rest is the price of the method, not a sign of a better pattern:
long rings want -1 (light electron, section 5), and adding their sizes without their signs does not converge at E = 14 r.
Proof status: the inequality, the sign count and the area count are by hand; the coefficients are floating point, checked with a margin
(breach of phi >= g a^2 + 1/g at most 8e-6, lifted; error of the floor < 1e-5). Not formal interval arithmetic.

## 4. An exact statement at a higher price (series.py, series2.py, tail.py)
Tr|q| written out in full as closed walks. Weights of rings of 3 to 7 steps exact, longer ones by the majorant
2 c_L with sum c_L z^L = (E-rz) - sqrt((E-rz)^2 - z^2) (each order in the pairs has one sign, being an integral over e^(-tA), and |sigma.n| = 1).
Then for **E >= 3 x 14 r = 35.7 the plain pattern is the lowest one of all, and each wrong seam costs at least 0.0016** at 35.7.
(The seams' part times E^2 grows with E, the others' shrinks, so it holds for all higher E.)
Between 14 r and 42 r only the floors: short by 0.0037 (1.05), 0.0032 (1.1), 0.0023 (1.2), 0.0009 (1.5), 0.0004 (2), 0.0002 (2.5) (lp3E.out).

## 5. Why the plain pattern wins (why.py, series.py, dilute.py)
Gain of the plain pattern from walks of L steps, a voxel (all rings taken together):
  2 steps  1.1765  a pair made and taken back over the same wall. Same for every pattern.
  3 steps  0.2144  round a seam: a pair over one wall, one end steps over the second, the two meet over the third.
  4 steps  0.0871  (0.0730 with the ringless walks) two seams that share a wall; wants them both right or both wrong.
  5 steps  0.0227 | 6 steps, with ringless ones 0.0078 | 7: 0.0022 | 8: 0.0004
  9 and more: -0.0022 in all. These want the sign -1.
Three plain steps round a seam give nothing: with E >= 14 r no level of the steps alone is below nought in any pattern.
The sign of the seams' term: the half unit turns with the direction of the wall, a factor cos(inner angle) = 1/3, 0.577, 0.577: all positive,
because triangles of three neighbours are never blunt here. So seams want +1.
Light electron: HELPS on the whole. As the price comes down to 14 r, one square turned over costs 1.30 times (E = 3 x 14 r), 1.51 (2 x), 2.2 times
(1 x) what third order says. States that cost less than 2 gain 1.32 each against 0.75 on average. It hurts only through the last few states at nought
(cost < 1: 9 in 100,000 states, 2e-5 a voxel) and, the same thing seen in space, through rings of 9 steps and more (-0.0022, against +0.33 for the short ones).
Direct costs (boxes of 250 to 686 voxels, with the best sheets): one square over +0.305(3), 0.076 a wrong seam; one six-sided +0.383(2), 0.064 a seam;
two touching walls 0.068 to 0.076 a seam; patches of up to 7 walls 0.076 to 0.094; two endless straight lines 0.071 to 0.073 a seam;
chance 2.5 to 50 % wrong 0.066 to 0.056; all wrong 0.040. Nothing cheap was found in the thin range that the floor leaves open. *That part is computed, not proved.*

## 6. Traps in the sheet
* "Whole sheets of walls turned over round the box change none": true for the seams, NOT for the level of a closed box. Plain closed box against its best sheets:
  54 voxels -1.384 / -1.538, 128: -1.464 / -1.504, 250: -1.4825 / -1.4980, 686: -1.4916 / -1.4954. In 54 voxels a pattern with 12 wrong seams (-1.516)
  lies below the plain box without sheets. Compare with the best sheets, or average over Bloch waves. (In the smallest closed corner box a wrong pattern
  even beats the plain one with its best sheets, -1.3579 against -1.3472; on the endless net it is the other way, -1.2860 against -1.3302.)
* Not said: n_w has length 1 (I took that). "Smallest singular value's lowest dip" for foams without order is read by me as: the E at which it is least.
* Against 9PL: same tied pair (half-turned about the wall's own line), same price 14 steps, and 9PL's "turned over: 6 steps, two light electrons" is the
  all-walls-over pattern here (largest eigenvalue of -S is 6). Different: 9PL takes steps as strong as pairs (r = 1), the sheet r = 0.85.
  9PL has two halves on a voxel that pull on each other and a rule "whole units only"; the sheet keeps only "even in number", at no cost. That is a new assumption, and the sheet says so.

## 7. Foams without order (anyfoam.py)
The proof of section 2 uses only that a closed line turns by at least 2 pi, so it holds on any foam with positive t_w. Three chance foams of 120 voxels:
walls alike: plain -1.440, floor -1.512 (short by 0.072, 5 %); by area: plain -2.11 to -2.15, floor short by 0.085 to 0.088 (4 %).
All walls over: -1.015 / -1.63 to -1.67. (Closed boxes, no sheets, rings round the box not treated: read these as estimates.)

## 8. Part 3: the corner net, r = 0.75, E = 3 (corner.py, corner2.py, corner3.py)
**Theorem: for r <= 1 and any E the pattern with every ring +1 has the lowest level a corner on the endless net of Kelvin's corners.**
1. Matrix inequality. a, b Hermitian, w >= 0:  Tr|[a w; w b]| <= 1/2 Tr|[a w; w -a]| + 1/2 Tr|[-b w; w b]|.
   Proof: log|det(i omega - h)| integrated over omega gives Tr|h|. Up to a sign det(i omega - h) = det(w)^2 det(1 + X Y),
   X = w^(-1/2)(i omega - a)w^(-1/2), Y = w^(-1/2)(b - i omega)w^(-1/2), and |det(1+XY)|^2 <= det(1+XX^+) det(1+Y^+Y)
   (expand in minors, Cauchy-Schwarz). (3000 chance matrices: no breach.)
2. Every bond of this net is cut in the middle, at a right angle, by a mirror x-y = m (and the like, six directions) that passes through no corner,
   and mirrors turn the net into itself. Every ring of 4 or 6 is cut in half by such mirrors.
3. h = tz (E - rS) + i ty B. A bond through the mirror with normal m has the block w0 = -tz (r - tx sigma.m) = U |w0|, with U = i ty sigma.m if r < 1.
   The best partner of a half with table a is -U^+ a U, and that is exactly its mirror image with THE SAME signs, the same E and r
   (U^+ tz U = -tz, so -U^+ (E tz) U = +E tz; sigma.m sigma.n sigma.m = -sigma.(mirrored n)). Signs on the bonds through the mirror can all be made +1 by turning
   corners over on one side. So a ring that is cut becomes (half) x (its mirror image) = +1, for 4 and for 6.
4. Mirror again and again in one direction (box with 2^j slabs): level >= mean level of patterns in which all rings cut in that direction are right and the share
   of wrong rings among the others is unchanged on average. Go round the six directions: the share of wrong rings goes to nought, the level never goes up.
   The level a corner depends continuously on the pattern, so the plain one is lowest. (It does not say that no other pattern ties.)
Known theorem: Lieb, Phys. Rev. Lett. 73, 2158 (1994), arXiv cond-mat/9410025; see also arXiv cond-mat/9604043. For ends WITHOUT turning it gives -1 through 4 and +1 through 6.
Read naively it has the wrong sign for the squares. Rightly read it agrees: pairs turn the half unit, once round a square that is (sx sy)^2 = -1, round a six-ring with i^6 it is +1.
So the -1 is already built in and the walls' signs must be +1. This needs r < 1, pairs stronger than steps. For r > 1, U becomes -tz, the image has -E, and the
argument stops; at E = 0 and r = 2 or 3 the winner found is indeed all squares -1, six-rings +1.
Numbers: endless net, all 1024 ring patterns that repeat with one cube: plain -1.33024(1) lowest, next -1.30549 (4 six-rings wrong), all squares wrong -1.21065,
all six-rings wrong -1.28597, all rings wrong -1.19322. One bond over in 96 corners: +0.29. 12 chance starts on 96 corners end at -1.3188 to -1.3267, above the plain box with its best sheets, -1.33155.
r = 0 to 3, E = 4r and 6r: plain lowest each time (beyond r = 1 found, not proved).

## 9. How to run
python3 mincos.py; area.py; rings.py 7 2; rings8.py 8 2 (5 min); lp1.py 12; lp3.py rings8.npy; lp3.py rings8.npy E; verify.py lp3_M8.npz lp3_M8_dense.npz;
series2.py; tail.py; why.py; dilute.py; check.py; smallbox.py; anyfoam.py 120; corner.py; corner2.py; corner3.py (its 324-corner chance starts were stopped, not used).
Chance starts on closed boxes of 16, 24, 54 voxels (smallbox.py): lowest end is the plain pattern with its best sheets each time.

## 10. What is not proved
At E = 14 r: that patterns with fewer than 1.9 % wrong seams and a repeat of more than 17 voxels cannot win by up to 0.0042 a voxel.
Mirrors do not help on the voxel net: the mirror in a square wall's plane passes through other voxels, and a six-sided wall's plane is no mirror of the net.
My guess of section 0 held in both parts; the hand value 0.0357 a wrong seam (third order) is too small by about 2 at E = 14 r.
