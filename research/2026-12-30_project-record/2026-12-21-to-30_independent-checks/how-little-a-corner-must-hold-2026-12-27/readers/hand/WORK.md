# WORK, blind second reader (hand part). Started Sun Dec 27 20:28:32 UTC 2026
Read so far: only QUESTION.md and FLIP_RULE_SETTING.md. No notes, no other folder. No answer of the asker seen.

## GUESSES (written before any sum), Sun Dec 27 20:28:32 UTC 2026
Part 1. One seam, K kinds in one seat: gap of one more end = sqrt(x^2+4K) - t (quick head sum), so best price is nought and what is
  left is 2 sqrt K - t = 1.25, 2.08, 2.71 at t=0.75. Guess for Kelvin's closed voxel: stays off nought, grows with K. (A) is out.
Part 2. Guess: lone end shuts all pairs at its corner: costs 4/x, gets 2/x back by trading with a flicker pair next door; 2/x is left.
  First order: x - 4t + 2/x, best near x=1.4; it could cross nought on paper but the series is no good there. Guess: stays about 0.5-0.8 in truth, does
  not shrink with the box. Which count is lowest on (B): guess the plus, by a little (0.01).
Part 3. Guess: (C) and (D) tie at order 1/x; first differ at 1/x^3 by the "two pairs on one seam" term; (D) lies lower or equal; best axes of (C)
  can make it a tie on one seam. At light price D lower by some 0.03-0.1 a corner on Kelvin, WP.
Part 4. Guess: the three axis ways lie above (- - -) and mostly near or above (+ + +).
Part 5. Guess: (C) does condense (a light plus-counting end piles up) in a wide foam at x=3, but gains less than (D)'s lead.
Part 6. Guess: one-time drop, about (difference) x 619 kJ a corner; nobody pays; nothing for a cycle.
Fair? Guess: fifth corner = one seat for each charge (one electron up OR down, one positron up OR down), looks alike in all directions;
  and "plus between corners, minus on one corner" (+ - -). "Four switches" does hold "never two alike" along the painted axis.

## Sun Dec 27 20:31:18 UTC 2026 check of the one-body program (prog/nets.py, onebody.py, kel.py)
H: electrons x + t s_ij, holes -(x + t s_ij), pair block s_ij n_ij.sigma (positron steps with the electron's sign). K5 simplex -1.76515, Kelvin's
endless foam -1.33035 with all seam signs alike (= the best class): both known levels met. (A first descent missed -1.33035: only 6 tries. Slip, mended.)
In that best class the lone electron at rest costs exactly x - 4t = 0: sum of n is nought at a corner, so an even wave has no pair term. Exact, all orders.

## Hand: order 1/x. Each seam lowers the vacuum by (both ways round, 2 spin pairs each) 4/(2x) = 2/x. SLIP in my guess: I had 1/x a seam.
One seam, K kinds in one seat: vacuum block [[0, 2sqrtK],[2sqrtK, 2x]] -> E0 = x - sqrt(x^2+4K). One more end: both corners full when a pair is there,
 so no pair can be made: E1 = x - t. Gap = sqrt(x^2+4K) - t. Best x = 0: 2sqrtK - t = 1.25, 2.078, 2.714 (t=.75).
Lone electron, wave psi, A = step sum, D = pair block, <DD+> = 0 for the even wave:
 (D) four places, minus : x + t<A> + (4 - 4 + <DD+>)/(2x)          -> x - 4t + 0
 (C) four switches, plus: x + t<A> + (4 + 4 - <DD+>)/(2x)          -> x - 4t + 4/x
 (B) one seat, minus    : x + t<A> + (16 - 4 + <DD+>)/(2x)         -> x - 4t + 6/x
 (B) one seat, plus     : x + t<A> + (16 + 4 - <DD+>)/(2x)         -> x - 4t + 10/x
 (A) one seat, K kinds, minus: x - 4t + (8K-2)/x.
 Best price sqrt(6)=2.449 for (B): 2 sqrt6 - 4t = 1.899. Nought needs t > sqrt6/2 = 1.2247. Nothing in it knows the size of the box.

## Sun Dec 27 20:35:37 UTC 2026 Hand: where (C) and (D) part, orders in 1/x (pull 1, step t; eta=+1: positron steps with the electron's sign)
Same-seam double pair (both electrons at i, both positrons at j): D gets 4|det M|^2 = 4, C gets 4 cos^2(phi), phi = angle between the positron axis at j
 and the electron axis at i turned half a cycle about the seam. So C pays sin^2(phi)/(4x^3) for each seam and each way round. Nought if axes fit.
 Two pairs sharing one corner only: same weight for C and D whatever the axes (rows of a unitary matrix). One-pair moves: no sign, no axis at all.
 Axes fit on Kelvin's foam all through: half-cycles about the seam directions multiply to one round a flat square and a flat regular hexagon.
Program (t2.py, 2 bent seams): C-D is nought to 1/x^3 with fitted axes; first left over at pull^4 t^2/x^5: +0.47/x^5 for eta=+1, -0.28/x^5 for eta=-1.
Rings of four (sign s, D^4 term and A D A D+ term), energy a square x x^3: one-pair term -4 t^2 eta s (both), two-pair term -2 s (D), +2 s (C);
 a seam: + eta t^2 (both). Kelvin has half a square and two seams a corner:
   D eta=+1: 2t^2-(4t^2+2)/2=-1 ; D eta=-1: -2t^2-|4t^2-2|/2=-1.25 ; C eta=+1: 2t^2-|4t^2-2|/2=+1 ; C eta=-1 (squares s=-1): -2t^2-(4t^2+2)/2=-3.25 (t=.75)
 So for DEAR ends on Kelvin (C) lies LOWER than (D), by 2/x^3 a corner. My guess said tie or D lower: wrong for dear ends. To be checked by program.

## Sun Dec 27 20:37:20 UTC 2026 checks and a general rule at order 1/x^3 (own programs t3.py, t4.py)
Square of 4 corners, up = its normal (axes fit): x=12: x^3(level+8/x): D -0.45 (eta+), -0.81 (eta-, s=-1); C -4.98 (eta-, s=-1). x=3, a corner: D -0.6653, C -0.7073.
 So on a square ring (C) IS lower, also at price 3. Signs of the hand sum hold.
General rule: two pairs that share a corner through two ends of one charge commute only if ab=+, through an electron and a positron only if ac=+.
 If not, the two orders cancel: cost 6/x^3 a corner for ab=-, 12/x^3 for ac=- (four seams). Checked on 2 bent seams: 0.337 against 1/3 a corner for (+ - +).
 SLIP: I first thought (+ - +) ties with (C) at this order. It does not (ab=-).
Kelvin, x^3 x (level a corner + 4/x) less the common 7-6t^2, t=.75, best eta and square sign:
 (+++) -3.25, (---) -1.25, (+-+) 2.75, (-+-) 4.75, (--+) 8.75, (++-) 10.75, (-++) 14.75, (+--) 16.75.
Nets with no rings of 3 or 4 (Weaire-Phelan, four ports): (---) -2t^2 ; (+++) -2t^2 + axis cost sum sin^2(phi)/4 over 4 directed seams a corner. So D <= C there.

## Sun Dec 27 20:37:52 UTC 2026 axis cost of (C) at 1/x^3 (axcost.py), a corner, best axes found (40 starts)
Kelvin 0 (fits exactly), five corners on the sphere 0.200, Weaire-Phelan 0.104, four ports 0.182 in a cell of 8, 0.129 in a cell of 64 (a longer pattern is better there).
So dear ends: Kelvin (C) lower by 2/x^3; Weaire-Phelan and four ports (D) lower by 0.10 and at most 0.13/x^3.

## Sun Dec 27 20:40:45 UTC 2026 Kelvin's endless foam, sums over connected pieces (nlce.py, nlceC.py), price 3
(D) known exactly in each class: checks the way. eta=+1, all rings +: 2..6 corners -1.298 -1.247 -1.315 -1.302 -1.327 (true -1.3304).
 eta=-1, squares -: -1.373 -1.144 -1.224 -1.211 -1.216.
(C), axes that fit, eta=-1, squares -: -1.373 -1.149 -1.280 (up to 4 corners); eta=+1: -1.298 -1.239 -1.241/-1.242.
 The direction of the axis at the first corner matters by 0.001 only. SLIP: first run weighed clusters wrongly (-0.89), mended.

## Sun Dec 27 20:45:41 UTC 2026 nlceC5.out: up to 5 corners. Price 3: (C) eta- sq-: -1.373 -1.149 -1.280 -1.213 (swings, about -1.245 +-0.02); eta+ sq-: -1.298 -1.239 -1.242 -1.244.
 (D) true best -1.3304. So at price 3 (D) lies lower by about 0.085 +-0.02 on Kelvin, although dear ends go the other way.
 Price 6: (C) -0.656 -0.654 against (D) -0.6652: (D) lower by 0.011. So the turn-over price is above 6.
Print read (page tool): 1401.2090, 1302.0013, cond-mat/0302460, cond-mat/0407140, cond-mat/0506438, cond-mat/0508353.

## Sun Dec 27 20:48:18 UTC 2026 SLIP FOUND by the program and mended (dx.py): the sum at 1/x^3
I had left out the bent two-seam walks in the one-pair term A D A D+ (they give -4 eta t^2 a corner, since the four n add to nought). With them the one-pair
term is -2 eta t^2 a corner, not +2 eta t^2. Mended table for Kelvin, x^3 (level a corner + 4/x) = 7 - 6t^2 + X:
 X = -2 eta t^2 - 2 t^2 eta s + a s + 6[ab=-] + 12[ac=-] + axis cost (b=+ only)
 (---) -4t^2-1 = -3.25 ; (+++) -1.25 (eta+, s+; -1 for eta-, s-) ; (-+-) 2.75 ; (+-+) 4.75 ; (--+) 8.75 ; (++-) 10.75 ; (-++) 14.75 ; (+--) 16.75
Program: (D) at x=40: 0.374 (hand 0.375). (C) eta-, s-: 2.618 (hand 2.625). So for dear ends too (D) lies LOWER on Kelvin, by min(2, 4t^2)/x^3 a corner.
The square ring by itself stays true: there (C) lies lower than (D) (two seams a corner only; -0.7073 against -0.6653 a corner at price 3).
The text above that says "(C) lower for dear ends on Kelvin" is WRONG.

## Sun Dec 27 20:51:25 UTC 2026 eight.out: the table above holds for all eight ways, both eta, both square signs (32 numbers, price 40, pieces to 4 corners): e.g. (---) .38/.38, (+++) 2.38/2.38,
 (-+-) 6.36/6.38, (+-+) 8.36/8.38, (--+) 12.31/12.38, (++-) 14.30/14.38, (-++) 18.23/18.38, (+--) 20.22/20.38.
Part 1, Kelvin's voxel closed on itself (6 corners, 12 seams, opposite faces glued by shifting), K=1, minus: gap (each with its own best signs) 1.24, 1.68, 2.11, 2.53 at price 0,1,2,3;
 with the vacuum's own signs 2.07 ... 3.75. Plus: 1.43, 1.90, 2.38, 2.96. Best price nought, never near nought.

## Sun Dec 27 20:55:18 UTC 2026 p1.out: Kelvin's voxel closed on itself, one seat, K kinds, gap at price 0 / 1 / 3 (each side own best signs; K=2,3 only the three best sign classes of K=1)
 minus: K=1 1.24/1.68/2.53, K=2 2.85/3.12/4.27, K=3 3.65/3.92/5.09.  plus: K=1 1.43/1.90/2.96, K=2 2.48/3.02/4.39, K=3 3.27/3.83/5.25.
lone.py/out: lone electron at rest on (B),(C),(D), order pull^2, all orders in the step; series x - 4t + c1/x + c2/x^2:
 (D) 0, 0 exact; (C) 4, 8t; (B) minus 6, 9t; (B) plus 10, 15t. SAME numbers in a box of 12 corners (Kelvin) and of 64 (four ports): nothing shrinks.
 pull^2, full step, price 4: (B-) 2.99 (12 corners), 3.24 (64); (C) 2.42, 2.60; (D) 1.000 = x-4t.

## Sun Dec 27 20:57:54 UTC 2026 seatnlce.out: (B) on Kelvin's endless foam, pieces up to 6 corners (sums swing; meaned by halves)
 price 3: minus -0.942 (sums -.771 -1.053 -.868 -1.003), plus -0.925 -> minus lower by about 0.017. price 2: -1.145 against -1.119 -> about 0.025. price 1: sums run away, no word.
 Closed voxel of 6 corners: minus lower at every price 0..3: -1.8428/-1.8253, -1.4960/-1.4676, -1.2244/-1.1921, -1.0149/-0.9908. My guess (plus) was wrong.
 By hand, dear ends, Kelvin: minus lower by min(2,4t^2)/x^3 a corner, from the rings of four; no difference at that order on nets with no rings of 3 or 4.

## Sun Dec 27 21:04:21 UTC 2026 boxes.out: (B), one kind, lone electron less vacuum; first number each with own best signs (also own positron sign), second with the vacuum's signs
 minus: 5 corners (sphere) 3.587|4.298, 3.062|3.755, 2.540|3.237 at price 3,2,1 ; voxel of 6: 2.214|3.754, 1.693|3.144, 1.281|2.593 ;
 four ports 8: 2.058|3.615, 1.248|2.343, 1.232|2.530
 plus : 3.372, 2.826, 2.349 ; 2.905, 2.379, 1.897 ; four ports 8: 2.623, 1.965 ..
 On five corners and on the box of 8 the PLUS vacuum lies lower (-1.2244 against -1.155; -0.9852 against -0.9753 at price 3): small boxes with short odd or many square rings. On Kelvin (voxel, pieces) the minus.

## Sun Dec 27 21:07:05 UTC 2026 box10.out: (B) minus, one kind, four-port boxes with ALL SEAM SIGNS ALIKE (the class in which a step can have -4t)
 lone electron less vacuum at price 4,3,2,1: 8 corners 2.220 1.431 0.704 0.066 ; 10 corners 2.235 1.452 0.735 0.112. Grows a little with the box.
 So the hand floor 2 sqrt6 - 4t = 1.90 is NOT a floor: at low price the series is off, and the cost runs to nought near price 0.9 in this class.
 But in these small boxes that class is not the vacuum's best (-0.8808 against -0.9753 at price 3, 8 corners). On Kelvin's wide foam it is the best at price 3 and 2.

## Sun Dec 27 21:08:36 UTC 2026 low8.out: (B), all seam signs alike, one more electron less vacuum (N_e-N_p = 1)
 minus: voxel 6: 1.236 (price 3) .454 (2) .087 (1.5) -.26 (1) ; four ports 8: 1.431 .704 .372 .066 (1) -.074 (.75) -.41 (0). Crosses nought at price 1.4 / 0.9.
 plus: never: voxel 6 2.03 .. .42 (0); four ports 8 2.43 .. 1.15 (0). Two electrons cost more than twice one: they push apart, no clumping.
 So (B) minus CAN bring a lone electron to nought, by tuning the price to about 0.9 instead of 3, in the class of even signs. (D) too is light only by tuning: x = 4t.

## Sun Dec 27 21:10:41 UTC 2026 p1b.out: Kelvin's voxel closed on itself (6 corners), one seat, K kinds. Lone end less vacuum, price 0 / 1 / 3
 each side own best signs: minus K=1 .967/1.281/2.214, K=2 2.141/2.529/3.489, K=3 2.987/3.414/4.407 ; plus 1.430/1.897/2.905, 2.479/3.018/4.028, 3.268/3.742/4.867.
 the vacuum's signs:       minus 2.069/2.593/3.754, 2.996/3.554/4.758, 3.730/4.304/5.528 ; plus 1.442/1.923/3.367, 2.479/3.018/4.440, 3.268/3.830/5.252.
 (these replace the first p1.out row, where both sides had the same positron sign; K=2,3 use the best classes of K=1 only)

## Sun Dec 27 21:17:08 UTC 2026 p1c: voxel 6, even signs, K kinds in one seat, lone end at price 3/1/0: minus K=1 1.236/-.26/-.30, K=2 2.332/.978/.417, K=3 3.167/1.86/1.30 ; plus 2.03/.83/.42, 2.96/1.76/1.28, 3.71/2.50/1.99.
product.py: (C) with each corner on its own, best axes: at price 3 a pile-up of plus-ends pays: -0.03 (cell of 12), -0.23 (cell of 96, turning pattern) with even signs, -0.25/-0.36 with random signs, a corner.
 So a crude sum does see a long turning pattern, and it wants wide cells. But it holds 0.36 only, the flicker holds 1.25. Next: does the pile-up outlive the flicker (squares of 4 in a mean field)?

## Sun Dec 27 21:18:57 UTC 2026 Fairness, by hand
1. (C)'s filled state of one kind at a corner, up-switch and down-switch on, plus sign: |ud>+|du> = |>>>-|<<<| written along x: two alike along x for sure.
   So (C) forbids two alike along ONE axis only. In (D) it is |ud>-|du>, the same along every axis: never two alike whichever way is up. Proved (two lines).
2. Plus-ends with no limit at a corner: level has no floor at x <= 4t: near the even wave the pair term grows as k, x+tA_k-... as k^2, and for free plus-ends
   one needs (x+tA)^2 > |D|^2. So a plus NEEDS an "on or off" put in by hand; a minus brings its own.
3. Other corners left out: (i) one seat for each charge (an electron up or down, a positron up or down): 9 states, looks alike in all directions, b never asked.
   (ii) plus between corners, minus for two alike at one corner (+ - +), looks alike in all directions, needs no axis; (iii) no limit (falls, see 2).
4. (D) too is on/off switches: Jordan-Wigner / the flip rule: the sign is read off seam and end switches. So (C) against (D) is not "less room", it is "same room, no sign read".
5. 24 kinds: signs between different kinds are free choice (multiply by (-1)^(number of kind k), each kind's oddness is kept): levels just add.

## Sun Dec 27 21:22:47 UTC 2026 cl5b.out: five corners on the sphere, price 3, D's best seam signs, axes made best (2 starts, 14 steps): (C) -1.9075 against (D) -1.7651. (C) LOWER by 0.142 a corner!
 (C)'s lone electron there, same signs and axes: 1.874 ; (D)'s 3.369. Checked the switch program against plain Kronecker switches on 3 corners (kron.py).

## Sun Dec 27 21:26:21 UTC 2026 v6.out: Kelvin's voxel closed on itself, price 3: (D) -1.4347 (best of 128 sign classes, both positron signs). (C) at that same class, axes that fit: -1.3412.
 (C)'s own best class was not searched here (each run 2 minutes).

## Sun Dec 27 21:28:45 UTC 2026 Part 5 by hand: when does a sea of plus-ends start to pile up?
 Even wave turned by q (four ports): step x-4t+(2/3)t q^2, pair (4/3)q, and each end shuts out its like: +4/x. Pile-up needs pair > step + 4/x.
 Price 3: .5q^2+1.33 against 1.33q: best q 1.33, short by 0.44: no pile-up. Price 2: short by 0.11. Price 1.5: by 0.28. Close, never there (crude, first order).
cmf.py: squares of 4 solved in full, coupled by a field that may carry a pile-up, price 3, even signs: the pile-up dies out (0.012 and falling after 14 rounds), cell of 12.

## Sun Dec 27 21:32:07 UTC 2026 cmf.out third run: random seam signs, price 3: a pile-up of 0.23 is still there after 14 rounds, level -0.6361 (a lone square with its own best signs has -0.7073). So not shut out in every sign class.
ways5.out, fifth corner "one seat for each charge", Kelvin, price 3, pieces to 5 corners: minus -1.158 -1.111 (even signs), plus -1.107 -1.086 / -1.178 -1.035: about -1.13 and -1.10.
 Its lone electron by hand, minus: x - 4t + (8-4)/(2x) = x - 4t + 2/x. Ladder of what is left at order 1/x: (D) 0, one seat a charge 2, (C) 4, (B) 6.

## Sun Dec 27 21:40:51 UTC 2026 last sums
ways5.out, Kelvin's endless foam, price 3, pieces to 5 corners, last two sums meaned, best class among pieces to 4: (---) -1.308 (true -1.330), (+++) -1.245, (-+-) -1.157, (+-+) -1.128,
 (--+) -1.074, (++-) -1.050, (-++) -0.994, (+--) -0.974. Same order as the hand table at 1/x^3. (Run stopped before the last two C / -+- rows.)
k5ring.py: rings of four with (D)'s best signs. Five corners: (C)-(D) = (-6 + 0.2)/x^3 a corner, (C) lower. Voxel 6: +2/x^3, (D) lower. So the ring signs of four decide who is lower.
lone1c.py: one seat for each charge, minus: 2/x + 3/x^2 (4t) left; plus 6/x + 9/x^2 (12t).
wpc.py: Weaire-Phelan, all seam signs minus: (D) -1.3136 (own unrelaxed corners; known -1.3145), 40 of 40 single seam flips raise it. There the even wave costs x-4t = 0 if the n add to nought.
Not done: (C) at price 3 on Weaire-Phelan and four ports in the light; (C)'s own best class on the voxel of 6 and on five corners; (B) on Weaire-Phelan; slave-particle print.
No answer of the asker seen.
