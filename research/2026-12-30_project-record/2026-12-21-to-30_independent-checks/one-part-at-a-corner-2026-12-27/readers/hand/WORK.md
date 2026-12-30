# WORK, blind second reader (hand), question 157v
Read: QUESTION.md, FLIP_RULE_SETTING.md only.  Started 2026-12-27 16:58:37Z

## GUESSES (written 16:58:37Z, before any sum on paper or program)

Part 1. Only half-odd gears (1/2, 3/2, 5/2 ...). In a whole gear there is always a state along the axis that no turn moves, so
  it can never give minus. At the right angles all half-odd gears do it equally well; on the way they do not (a higher gear feels
  more of a small turn, like j(j+1)). So the flicker alone does NOT pick 1/2: the price B j(j+1) does. Guess also: the rule means that
  the four port turns are four mutually perpendicular arrows in four dimensions, so four ports is the most one such body can serve.
Part 2 rules. Upper edge: two different ones. (a) at the end: J < G - 2k (G = what the flicker gains, plain -> right), (b) on the way:
  gears are only mixed by T, so the start is downhill only if the bit of j=1/2 mixed in by T, about (T/4J)^2, times gain beats k: J < about 0.1.
  (b) is the binding one, I guess. Lower edge: J about G/10, below which gear 1 catches the body at a smaller port angle.
Part 4. They add: y as it is, T in second order (T^2/16 over the gear gap) as a price for a corner that a lit loop passes.
  Together no more than about twice the ring strength K; guess 0.05 pairs or so for y alone.
Part 5. A single wrong wall cannot be; an even number at every cell; lines without end. Weight 0.1 pairs per voxel (guess 0.03 to 0.3).
  So about 6e13 kg/m at 3.5e-29 m, G mu/c^2 4e-14; 7e18 kg/m and 5e-9 at 1e-31 m: under the background light's limit (1e-7), over pulsar timing's (1e-10).
Part 6. Yes, one body, and it must be the same one for electron and neutrino. A W turns it by none (forward, then back). Twice a turn would break the rule.
Part 7. In: J + 2k + a little of T; out: G - J - 2k. Payer: flicker of the pairs. Danger: G is part of the vacuum's level per corner, so it is counted twice if that level is booked in 9MG for a right corner already.
Fairness. Half yes: the possibility of a half unit is put in, that it is there is not. Less would do: a body with eight stands (1,i,j,k and minus) or one switch per corner.

## WORK (after the guesses)

### Part 1, proof
Two crossings by ports a, b, corner even before: body gets q_b^-1 q_a; other order q_a^-1 q_b = its inverse. With r = q_b^-1 q_a the rule asks
D(r) = -D(r^-1), i.e. D(r r) = -1. r r is a turn about an axis. Along the axis its phases are exp(-i m angle), m = -j..j. Whole j has m = 0: phase 1, never -1. QED no whole gear.
Half-odd j: m = 1/2 asks angle(r r) = one full turn, then all odd multiples give -1 too. So every half-odd gear, and only if r r = -1, i.e. Re(q_b^-1 q_a) = 0,
i.e. q_a and q_b perpendicular as arrows in 4 dimensions. Same condition for the other order (q_b q_a^-1). Four ports = a full frame; a fifth cannot be served. QED.
Port price k sum(1 - Re q_p); in a frame the Re q_p are the parts of the arrow "no turn", squares add to 1, so the sum is at most 2, only at 1/2 each: phi = 120 deg, tetrahedral axes. Cheapest exact corner = the right corner, 2k. QED.
About own seams with tetrahedral n: Re = cos^2 - sin^2/3 = 0 -> tan^2(phi/2) = 3 -> 120 deg. In flat Kelvin corners two seam pairs stand at 90 deg: then no port angles at all fit (cos cos = 0 and sin sin/2 = 0 clash). Needs the bent seams of a real foam.
r in {i,j,k}: gear j is (2j+1)/2 copies of gear 1/2 for the left hand: same flicker. Checked: 3/2 gives -2.489705 as 1/2 does (p1.py, idle.py).
On the way: small turn, first power gone by tetrahedral symmetry, second power j(j+1): gain ~ 0.22 phi^2 j(j+1)/(3/4) (s2.py: ratios 2.6, 4.7, 7.3 against 8/3, 5, 8).
Gear 1 best near 56 deg (0.63 G), nothing at 120 deg. G = 0.344 pairs.
Hands: q1 q2^-1 q3 q4^-1 = +1 right hand, -1 left hand. Same level (turn the sign of one port = relabel with that seam's lit/dark sign). A corner has two hands and nothing picks.

### Part 2 rules
Upper: start downhill if (share of gear 1/2 from ties) x 0.22 > k/2; share = (1 - J/sqrt(J^2+T^2/4))/2 ~ (T/4J)^2 -> J < (T/4) sqrt(0.44/k) = 0.115. Numbers (s3): 0.10 runs down, 0.115 and more stops at the start (end lower still, up to J ~ G-2k).
Lower: gear 1 at 56 deg lies under gear 1/2 if 0.0475 > 5J/3 -> J < 0.029 without ties. Ties smooth the crossing: numbers 0.012 runs, 0.008 and less stop at 56 deg, 88 percent gear 1.
Ports stop at 118 deg: cos(alpha) = 1.5 k/G = 0.022.

### Part 4
Ties in pure gear: T/2 for all. Second order: corner with 2 lit seams dearer than with 0 or 4 by d = (T^2/16)(1/(G-J) + 1/(3G+5J)). T = .05, J = .1: 0.0009; star numbers show steps 0.00065 = d x (share home) as it should.
4 corners 8 seams (p4.py): ring sign of the 4-ring at half: y = .21, or d = .24; (.1,.1) .61, (.05,.15) .63, (.15,.05) .58 against y=.2: .54, d=.2: .57. They add.
Endless: balance on the four-port net y_c = weight of one wrong wall = 0.041 (that gauge net is its own dual); Kelvin 0.075 by equal levels. Light ends left out.

### Part 5 (k1,k2,k3)
Vacuum Kelvin -1.3303 per corner, all ring signs +. Square 0.2819 per wall (step a); hexagon 0.1015 per wall (step .866a). [001] by hexagons zigzag 0.177 per a, lighter than straight squares. One seam turned = 3 walls wrong 0.397.
Costly ends: x=4: .11/.04, x=6: .035/.0055, x=12: .005/.0002.

### Slips
Guessed the lower edge at G/10 = .034; ties bring it to ~.01. First Net() had a rounding slip for L=6, mended. First port scan stopped and restarted with fewer points. For a few minutes two of my programs ran side by side.
Not done: rotor bodies in a closed net (part 3), plain corner inside a net, K5, sky sums of my own.

### Side check for part 7 (p7.py, p7m.py; four corners, eight seams, up to 6 ends; the way to write a plain corner tested on the star: -2.19168, -2.1217, -2.48971 all come back)
all right -6.172; one plain among right -5.265 (other positron sign -5.149): the last corner gains 0.91 pairs. all plain -5.186; one right among plain -4.756: 0.43 pairs DEARER. All or none.
Caution: this small piece has double seams, so rings of two; ends not converged.
