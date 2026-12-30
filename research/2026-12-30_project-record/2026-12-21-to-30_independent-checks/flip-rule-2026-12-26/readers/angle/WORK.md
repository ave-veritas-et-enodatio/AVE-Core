# WORK, reader "angle": Part 3 and Part 4 (blind)

## 0. Guess, written before any machine sum (only pencil lines so far)

Pencil picture used: at one corner put for every switch j the two "flip" operators
A_j = X_j * (minus for each lit switch before j), B_j = i A_j Z_j (own switch counted too).
All of these anticommute for different switches (Jordan-Wigner, textbook).

G1 (3a). "Minus for each lit switch strictly between" equals A_j*psi_k if the seam j stands AFTER the end k
   and B_j*psi_k if it stands BEFORE it. So I guess: NOT exclusion for every order. If a seam stands between two
   end states, those two ends use A_j and B_j of the same seam, which anticommute, and "up crosses, then down"
   gets the opposite sign from "down, then up". Fine only if the four end states stand together (2880 of 40320 orders).
   Counting the seam's own switch when it stands before the end should repair every order.
G2 (3a). Even for the good orders two side effects: rings of odd length get products +-i in place of +-1, and the
   word "seam 1, seam 2, seam 1, seam 2" at a corner gets a minus, so on two-coloured nets the count should be
   (- - -) with the positron's step TURNED OVER, not with the same step.
G3 (3b). Definite signs need (U2^-1 U1)^2 = +-1, scalar part zero: tan^2(phi/2) = -1/(n1.n2). With the tetrahedral
   corner phi = 120 or 240 degrees (and 0, 360). For any other four directions with sum nought: only 0, 360.
G4 (3b). Costly: difference at 1/x^3, proportional to cos(2 theta), cos theta = (1+2cos phi)/3; lowest at a third of a turn
   as long as |t^2| is not large. Light: also a third of a turn, for both signs of the positron's step.
G5 (Part 4). b and c drop out (never two at a corner), only a is left. Costly: tie up to 1/x^3 on nets without rings of
   four, split at 1/x^5. Guess: a = + (no exclusion) lies LOWEST, costly and light, by little (1e-3 to 1e-2 per corner).

## 1. Words
Switch = lit/dark or end there/not. "Same / turned step": the positron steps with +t / -t when a pair is written electron
first and n runs from electron to positron (one-body form: h1() in count3a.py). Way (a,b,c) as in the question.
W = product of bare seam flips round a ring (a fixed number). Units: pair strength 1. "Per corner" everywhere unless it says "star".

## 2. Part 3a, the count
A_j (all lit switches before j counted, then flip j) and B_j = i A_j Z_j anticommute between different switches; A_j B_j = -B_j A_j.
Bare rule "strictly between", seam j and end k at one corner:  j after k: -A_j c+_k and +A_j c_k ;  j before k: -i B_j c+_k and -i B_j c_k.
PROVED (algebra) and checked on every level of small nets:
 (i) If at some corner a seam has end states on both sides in the order, those ends use A_j and B_j of one seam: two ends of
   different sort that cross this seam one after the other get opposite signs for the two orders, and the products round rings
   through the seam no longer stay fixed (pairs join every sort to every sort for a general direction). Smallest case by hand:
   order "up, seam, down" at corner 1, "seam, up, down" at corner 2; up and down go from 2 to 1: up first +, down first -;
   both end alike, so they cancel. Exclusion says they add. So NOT exclusion for every order.
   Good: the four ends stand together, 5!4! = 2880 of 40320 orders (1 in 14).
 (ii) If the ends stand together the model is free fermions with, on each seam, step -i exp(i(al_v-al_v')) W and pair
   i exp(i(al_v+al_v')) W (al = pi if the seam stands after the ends, -pi/2 if before): h1gen() in run3a_b.py.
   Hence: seams all on one side at each corner (any order inside, sides may differ from corner to corner; 2*4!4! = 1152 orders, 1 in 35)
   on a net of two colours = (- - -) with the positron's step TURNED, for any number of ends. On rings of odd length the ring
   products are +-i, not +-1: not the vacuum of the question (mirror images of each other, level differs).
   Seams on both sides of the ends: electrons alone still exclude, but the sign of "seam 1, seam 2, seam 1, seam 2" depends on
   which seams, so the corner no longer looks alike in all directions.
 (iii) Repair for EVERY order, also different ones at different corners: if the seam stands before the end count also the seam's own
   switch, as it stands while the end is out; if after, one fixed minus. (This is A_j c_k always; changing the order is then only a
   change of signs of the basis states.) Same content as in (ii) with all seams on one side.
 (iv) A local rule that is (- - -) with the SAME step on every net, odd rings too: put an arrow on each seam; order at a corner: leaving
   seams, ends, arriving seams; bare count; one more minus for each pair made or unmade with its electron at the tail.
 (v) Electrons of one sort only: every order gives exclusion (ring products +-1 or +-i). Up and down that only step: no seam may stand between
   up and down (1 order in 3), or the same way at both corners.
 Runs: run3a.py (two corners, 2-4 seams, all levels, out_run3a.txt), run3a_own.py (random orders per corner, 25 draws, out_own.txt),
   run3a_b.py (all 720 orders with two seams: 96 equal to (---) turned, 48 with seams on both sides equal to the closed formula only,
   576 parted equal to neither; rings of 3,4,5; out_run3a_b.txt), run3a_c.py (square, triangle, arrow rule; out_run3a_c.txt),
   t6.py (against all eight ways). Agreement 1e-13, disagreement 0.1 to 3.
 "If it flips one they all flip", taken literally:
   - all eight switches flip: then the seams' other corners flip too, the whole net has two states, nothing can step. Not possible.
   - every other lit switch counts, no order: the number of lit switches at a corner is even, so the sign is (-1)^(own two) and drops out:
     way (+,+,+), no exclusion at all (t6.py, level list equal to 1e-8).
   - one flip turns the sign of all other flips (eight flips that anticommute pairwise): no order needed, the author's count
     is then only a way to write it down, and only when done as in (iii). This is the reading that gives exclusion.
   - a thing at the corner that turns as a whole: part 3b.

## 3. Part 3b, the turning thing
Model (angle.py): ends at one corner b = c = -1, ends at different corners commute, at every corner a two-component thing;
a crossing multiplies it by U_j = cos(phi/2) - i sin(phi/2) n_j.sigma if the number of ends there was even, by U_j^-1 if odd.
PROVED
 - phi = 0: way (+,-,-). phi -> phi+360: a minus per crossing, each corner has an even number in any closed move, so nothing changes.
 - The closed move "in by 1, out by 2, in by 1, out by 2" gives (U2^-1 U1)^2. It is +-1 only if U1 = +-U2 (phi = 0 mod 360) or if the scalar
   part cos theta = cos^2(phi/2) + n1.n2 sin^2(phi/2) = 0. For all six pairs at once: all n_i.n_j equal, so tetrahedral, and
   tan^2(phi/2) = 3: phi = 120 or 240. (Sum nought alone is not enough: the straight Kelvin corner has cosines 0 and -1/2 and no such angle.)
 - At 120 the four U_j are unit quaternions at right angles to each other: they are the four seam flips A_j of section 2 with
   A1A2A3A4 tied to the evenness of the ends. So 120 (and 240) IS the count with all seams on one side: (- - -), step turned on two-coloured
   nets, +-i on odd rings. The thing then carries the ring signs itself.
 - A thing that came home after ONE turn (whole spin j) would have (..)^2 = +1 at 120: no exclusion. The "two full turns" is needed.
Costly electron BY HAND, order 1/x^3 (1/x does not depend on phi). Only the word 1212 at a corner turns the thing:
   one pair walks through: both kinds together 4 t t' (-c)(q^2+q^-2) per pair of seams, three times 1/(2x);  c = n1.n2
   two pairs with ends at the same corner: -(16-4) (q^2+q^-2), weights 1/(2x) 1/(4x) 1/(2x).   q = U2^-1 U1, q^2+q^-2 = 2 cos 2theta (j = 1/2)
   => E(phi) = const + (1/x^3) sum over the six pairs (3/2 + t t' c) cos 2theta  =  const + (9 - 2 t t') cos 2theta / x^3 (tetrahedral),
   cos theta = (1+2 cos phi)/3.  Lowest possible value of every term is -1, reached at 120 and 240 and only there, if t t' < 9/2, for any spin j
   of the thing (norm bound). phi=0 is the highest: E(0)-E(120) = (18 - 4 t t')/x^3 per corner = 15.75 (t'=t=0.75), 20.25 (t'=-t). At 180: 14.0/18.0 below phi=0.
   Checked on the star of five corners at x = 30 (run_angle1.py): 15.64 / 20.08 and the values at 60 and 180.
   Beyond t t' = 9/2 the answer turns over (run_star3.py). Straight Kelvin corner: lowest at 118.5 / 116.0 deg, 0.52 / 0.56 above the full gain (t9.py).
Light electron BY NUMBERS (t=0.75, x=3): run_star.py, run_star2.py (star), run_angle2.py (4 corners, 8 seams, all ring signs),
   run_angle3.py (endless tree by linked pieces, nlce.py). Test of nlce.py: free fermions on the endless tree against the exact cavity
   recursion (exact_free in tree.py): 3e-7 (same step) and 1e-4 (turned) with 7 seams; with 3 seams 2e-4 and 3e-3.
Cost of turning. H holds the thing only through left turns, which commute with J^2 at every corner. PROVED: a term kappa J^2 only adds
   kappa j(j+1) per corner and blurs no sign; but j = 0 (no exclusion, level as phi = 0 for every phi) is then cheaper by 3 kappa/4. Exclusion wins only
   for kappa < (4/3)(E(0)-E(120)): costly (24 - 16tt'/3)/x^3; light about 0.32 (t'=+t), 0.41 (t'=-t).
   With no cost at all the free thing takes half-odd spin by itself. A spring to a rest direction: at order 1/x^3 and 120 deg the gain is
   (9-2tt')/x^3 times the "one full turn" operator P (g -> -g); a spring that is blind to a full turn costs only the splitting between
   the two wells, one that knows the full turn mixes P = +1 and -1 and eats the gain. (Estimate, valid if spring and kappa are small against x.)

## 4. Part 4, room for one end
b and c drop out (PROVED: two ends never share a corner). Left: a, and the positron's step.
Costly BY HAND/exact listing: 1/x: same. 1/x^3: a = + and a = - equal on nets without rings of four; the step enters as -2tt'/x^3 per corner, so
   the SAME step lies lower by 4 t^2/x^3 = 2.25/x^3. a first shows at 1/x^5 (words.py, t3.py, t5.py: exact sums over the six-step words):
     endless tree: E(a=-) - E(a=+) = -2(t^2+t'^2)/x^5 per corner = -2.25/x^5. (stars of three seams +(t+t')^2 , paths of three seams outweigh it:
     two pairs side by side, the inner ends meet and go: that zigzag adds up for a = -.)
     net of four ports: rings of six come in at the same order, best ring sign for each: total -8.73/x^5 (same step), -0.83/x^5 (turned).
     straight Kelvin net (rings of four, right angles): already at 1/x^3: E(-)-E(+) = -2/x^3 (same), +2/x^3 (turned); over both steps the lowest is a=-, same.
Light: run_room1.py 7 3 (endless tree, up to 6 seams), run_ring6.py / run_ring7.py (rings of six on the endless net of four ports),
   run_room1_cells.py (closed pieces, all ring signs; kinds checked one by one in t8.py).

## 5. Numbers
3b light, level over phi (min over ring signs):
 phi                         0        60       90       105      120      135      150      180
 star (5 corners), t'=+t  -2.19669 -2.38363 -2.50013 -2.53139 -2.54121 -2.53352 -2.51657 -2.49413   (240 = 120; slope at 120 zero, run_star2.py)
 4 corners, per corner    -1.30216 -1.39589 -1.51640    -     -1.57188    -     -1.52314 -1.50327   (t'=+t)
 endless tree, t'=+t      -0.96(2) -1.092   -1.175   -1.200   -1.207   -1.201   -1.188   -1.172    (120 exact: -1.204824)
 endless tree, t'=-t      -0.94(2) -1.098   -1.210   -1.244   -1.255   -1.246   -1.227   -1.202    (120 exact: -1.255122)
 (tree: pieces up to 3 seams, resummed, about 0.003 off near 120, more near 0; phi = 0 with 4 seams.)
4 light, endless tree, up to 6 seams resummed (last two estimates differ by 2e-4 to 3e-4, differences a=-/a=+ steadier, about 1e-4):
   same step  a=+ -0.9261  a=- -0.9268  difference -0.0007(2);  turned step a=+ -0.9093  a=- -0.9100  difference -0.0007(2)
 rings of six on the endless net of four ports (best sign; orders of 6 and 7 seams, badly converging: six seams alone / Aitken guess):
   same step a=+ -0.0067 / -0.003 , a=- -0.0118 / -0.005 ;  turned: |all| below 0.001. So a=-, same step lowest, by 0.001 to 0.006: ESTIMATE.
 closed pieces (per corner; all have short cuts = rings of two or four that the endless net has not, so they do not agree):
   piece      same: a=+      a=-        turned: a=+     a=-
   4a      -1.17292  -1.17292      -1.17292  -1.17292
   4b      -1.10322  -1.08685      -1.08307  -1.09903
   6       -1.04570  -1.06046      -1.05649  -1.04634
   8cube   -0.98515  -0.94152      -0.93215  -0.97533
   8ring   -0.94883  -0.96397      -0.92544  -0.94367
   Mean over ALL ring signs (rings wash out): a=- lower in every piece, by 0.0005 to 0.0012, as on the tree.

## 6. How the guess did
G1, G2, G3, G4 right. G4 was cautious on "t^2 not large": the border is t t' = 9/2. G5 WRONG on the tree: I had guessed a=+ lowest; a=- lies lower
(I had looked only at the exchange through a corner, which does favour a=+, and missed the zigzag of two pairs side by side). Right that it is small and first at 1/x^5.

## 7. Weak spots
- Closed pieces up to 8 corners cannot decide Part 4 light; the smallest closed piece of this net without rings of four has 26 corners.
- Linked-piece sums at x=3 swing and need resumming. No bound, only the free test tells the error.
- tree.py (tree tensor state) was tried and dropped: at 9 states per seam still 0.035 above the exact free value. Only exact_free() of it is used.
- The first version of the repaired count was not hermitian (own switch read at the wrong moment); corrected before use.
- "Same / turned step" is a convention tied to "pair written electron first"; on two corners (a=-, same) and (a=+, turned) are one and the same model.
Run order: every script stands alone, `OPENBLAS_NUM_THREADS=1 python3 NAME.py`; arguments: run_angle2.py 22 ; run_room1.py 7 3 ; run_ring6.py 3 ; run_ring7.py 3 ;
 run_room1_cells.py 4a,4b,6 (or 8cube, 8ring). Outputs in out_*.txt.
