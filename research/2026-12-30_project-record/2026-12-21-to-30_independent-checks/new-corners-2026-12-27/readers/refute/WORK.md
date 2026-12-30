# Refuter's log, audit33 (question 157i). Read only outside this folder.
Start: 2026-12-27 05:15Z. Read: QUESTION.md, FLIP_RULE_SETTING.md, the pack. Not opened: the forbidden places.

## Guess, written Sun Dec 27 05:19:30 UTC 2026 BEFORE any machine sum of my own
1. T = 0: R (one full turn of one body) is kept at each corner. T > 0: nothing local; on a closed piece only F = "flip all seams, bodies left alone".
   The claim "only F" must fail on the two-corner piece (all pairs of seams share both corners): there sigma_a sigma_b f(seams) is kept too. I expect it to hold for K5, R4 and up.
2. By hand: at large T the lowest worlds are "all dark" and "all lit" with bodies at rest, i.e. F is broken on an endless net; at small T F is not broken
   (Z_l Z_l' has mean 0 at T = 0 since it changes ring signs, gap finite). So on an endless net there MUST be at least one true change of the vacuum in T. Pieces with
   4 or 5 corners round it off. Guess: rings go first, at T* of the order sqrt(16 D g/3) (law A), g = cost of one turned seam, D = price of a wrong corner,
   since a turned seam hops with T^2/(32 D). For the diamond: x=3 about 0.3 (g=.053) or 0.75 (g=.253); x=6 about 0.014 or 0.07. That is far BELOW the
   "share = 1/4" temperatures of R4/K5. So "holds up to about 0.5 to 1.3" would be an artefact of small pieces.
3. Many-kinds limit: I expect the one-free-corner limit and the all-free limit to be right (I rederived both in my head: wrong-block eigenvalue equation; |s| phi_s <= c sum phi).
   It limits the SHARE only, not whether the rings / the vacuum stay.
4. Bare trade = 2 p - 1, so a plus needs p > 1/2. With law A nothing forbids p > 1/2 in general: K5 without the quarter cycle and x = 6 has all wrong lowest at T = 0, so there the trade counts +1.
   Guess: with quarter cycle never plus on the pieces; without it yes on K5 (rings of three), sp = +1.
5. One right among wrong: signs by net will be confirmed for K5, R4; for K44 at x=3 the cut at 6 ends moves the number but not the sign.
6. Smallest T: 1e-25 J order right as arithmetic, but it rests on a carrier with levels at 100 J that the model has not got. With slow entry no carrier is needed but then the rate is not a golden rule.

## Engine (written Sun Dec 27 05:26:25 UTC 2026)
eng.cpp + main.inc: my own program (sorts fixed or free, rings divided out by a commuting set of ring products, N kinds, laws A and B, Lanczos). Nothing copied from the readers except the choice of pieces.
SLIPS: (1) mode count M was nought when the step list was made: first numbers void. (2) ring products with square -1 were given signs +-1 instead of +-i: K5 and mixed sorts gave nonsense (-2446), found at once, repaired. (3) my sp at first was the opposite of the readers' (positron step carried the conjugate quarter); now "sp=+1, conv=1" = theirs. The quarter rule itself does not say which: a point for the report.
Checks: D2 rr/ww -3.1437556, rw 0.930/0.637; star 0.4151/0.3445 ; K5 (6 ends) all right -6.5001786, one wrong 0.4407 (sp+), 0.3917 (sp-): same as readers.

## Hand, Sun Dec 27 05:32:15 UTC 2026: what the readers left open, "smooth or a true change on an endless net"
- cos(theta_a/2) = sigma_a (Z1+Z2+Z3+Z4)/4, Z = +1 dark, -1 lit. Second order in T inside the all-right vacuum (law A): 
  H_eff = E_rings(s) + T/2 per corner - (T^2/(64 D)) sum_a (Z1+..+Z4)_a^2. Z_l Z_l' turns the signs of seams l and l'. So this is a Z2 ring theory with a magnetic price
  (rings) against an electric one (seams all alike), with the global "flip all seams" F kept.
- Rings definite: <(sum Z)^2> = 4. All seams alike: 16. So the state "all seams alike, ring signs random" wins when dE_ring(per corner) < 12 T^2/(64 D):
  T1 = 2.31 sqrt(dE_ring D), dE_ring = mean over random ring signs minus best, per corner.
- F is unbroken below (Z_l Z_l' has mean 0 at T=0), broken above (all dark / all lit). A symmetry cannot break smoothly: on an endless net there is at least one TRUE change in T.
  Above it a lit string costs per length, so a lone electron does not exist there; "trade of two free electrons" ends there.
- Law B has an even part that acts already at first power of T: in T/32 per pair of seams at a corner (+ sign: favours two lit, two dark).

## Results so far, Sun Dec 27 05:44:17 UTC 2026
- (i) cons.py, exact count: on R4, K5, K44 going round reaches every pattern of full turns (one orbit), so what commutes with all crossings = right moves of the group; keeping |cos| at every corner allows only "no seam" or "all seams". So only F stays at T>0. PROVED (law A and B, any cost that differs between home and one full turn). On D2 only half the patterns are reached, and one more thing is kept: the pack's word "only F" fails there.
- Endless four-port net, momentum sums (band.py, dia2.py, checked against 64/128 corners): best uniform ring signs for sp=+1 are "all six-rings plus", E/corner -1.29014 (x=3), -0.657168 (x=6). Lowest electron + positron there = 2(x-4t) = 0 at x=3 and 6.000 at x=6. The reader's 2.89 and 7.75 come from the small closed net (64 corners) whose best winding signs push the electrons off rest. So "too small to make a pair (2.2 to 2.9)" is WRONG on the endless net at x=3 for sp=+1; it stands at x=6.
- ring energy per corner, random minus best (128 corners): x=3 0.0354 (sp+), 0.0027 (sp-, best found) ; x=6 0.0015 (sp+), sp- of the order 1e-5..1e-4.
- K5 without the quarter cycle, sp=+1: trade bare = +0.998 at T=0.02 (x=6), +0.999 / +0.980 at T=0.005 / 0.02 (x=12), ring signs definite there (ZZ=0.001..0.02). So a PLUS does occur. Then a sharp turn to "seams alike" (ZZ 0.95) between T=0.02 and 0.05 (x=12), 0.02 and 0.1 (x=6).
- wrong corner beside two electrons: R4 1.271/1.206, K5 1.070/1.418 confirmed.
- all-corners limit recomputed from pattern costs: 0.0021, 0.0093, 0.062 (x=3, T/N=.1,.2,.4), 0.0121 (x=6, .1): readers 0.0021, 0.0090, 0.054, 0.0117. Same within how one closes the sum.

## More results, Sun Dec 27 05:56:20 UTC 2026
- star with a plus for unlike ends at one corner: the other sort wins by 0.326 (sp+) / 0.396 (sp-): confirmed.
- between kinds: star, x=24: D_1 x^3 = 19.96, (D_2 - 2 D_1) x^3 = 46.4 (hand 20.25 and 48): confirmed. d_inf two corners 2.2856, 1.2760: confirmed (own small program).
- K5, N = 1, 2 kinds, one free corner, at most 2 ends per kind (new piece for the limit): share 0.00058, 0.0036, 0.0148 (N=1, T/N=.02,.05,.1) and 0.00025, 0.0015, 0.0063 (N=2) against limit 0.0026, 0.0163, 0.062: kept. Right world adds up: -8.9257216 = 2 x -4.4628608.
- unlike kinds commuting, K5, N=2 (2 ends per kind): wrong everywhere -8.1606 below right everywhere -7.6582: role turned over, confirmed.
- K44, x=6, sp=+1: one right among wrong is -0.0103 with 4 ends (reader's -0.010) but -0.0227 with 6 ends: the reader's x=6 number is a cut, sign stands.
- 128 corners, ring cost of one turned seam sp=-1: 0.024 at x=3, 1e-5..1e-4 at x=6 (reader, 64 corners: 0.053, 0.0006): the smaller net has short winding rings.
- Rest vacuum by cluster sums (nlce.py), x=3 sp=+1, E/corner at T=.1,.2,.3,.4: 3 seams -1.2537 -1.2195 -1.1864 -1.1600 ; 4 seams -1.2035 -1.1382 -1.1014 -1.0801; mean of both -1.229 -1.179 -1.144 -1.120.
  Right vacuum: -1.2901 + T/2 - T^2/4 x (1/4)/D: -1.242 -1.196 -1.154 -1.112. They cross at T about 0.35 (between 0.3 and 0.45). ESTIMATE.

## Sun Dec 27 06:02:59 UTC 2026
- Beside one electron (still partner end, place of the still end makes no difference to 7 digits): R4 0.2153 / 0.2374, K5 0.0903 / 0.4679: readers confirmed.
- R4 x=3 sp+ law A, 6 ends: share 0.278 at T=1.2 -> a quarter near 1.17; all ends 1.21-1.22 (manykinds' 1.21 fits, onekind's 1.26 is a coarse interpolation). Law B 0.232 at T=1.8. x=6: 0.261 at 0.52.
- k5_nk3 stopped by its clock after 9 steps: VOID.
- Rest vacuum x=6 sp=+1 (nlce_x6_p.txt), 4 seams: T=.02 -0.6460, .03 -0.6416, .05 -0.6357, .1 -0.6279. Right vacuum: -0.6572+T/2-0.8 T^2: -0.6475 -0.6429 -0.6342 -0.615. With the hand value for rest at small T (-0.6556 + T/2 - 3.2 T^2) the two cross at T about 0.025. ESTIMATE; hand formula gives 0.025.

## Sun Dec 27 06:07:54 UTC 2026
- A sharp turn on a piece: K5, no quarter cycle, sp=+1, x=12, law A: share of the wrong sort .990 .979 .905 .524 .448 at T=.02 .025 .03 .035 .04; seams alike ZZ .02 .04 .18 .79 .91; next level only .007 away at .03-.035. That is a crossing, not a smooth fading.
- K5 x=3 sp+ law B, 4 ends: my share is 0.280 at T=0.70 and 0.317 at 0.81. The reader's "a quarter at 0.81" is a straight line between T=0.5 (.073) and T=1 (.357); the true place is near 0.66. B/A = 1.35 there, not 1.65. The ring numbers .71/.67 come from the same line.
- Hand formula T1 = 2.31 sqrt(dE_ring D) on closed pieces: K5 x=6 .195 (rings half at .15), K5 x=3 .52 (rings gone by .4 with 6 ends), R4 x=6 .74 (.35/.60), R4 x=3 1.40 (.96/1.29), K5 x=12 .068 (ZZ half near .025). Right within a factor 1.3 to 2.7, always too high.

## Sun Dec 27 06:21:36 UTC 2026
- K44 x=3 sp+: one right among wrong: 4 ends -0.024, 6 ends -0.106 (-7.84338 against -7.73750); 8 ends, one right: -7.8991 (18 steps, good to about 1e-3). x=6: -0.0103, -0.0227; 8 ends, one right -4.79776.
- K44 beside two electrons (one pair more at most), x=3 sp+: one wrong corner 0.690 against 0.204 beside none: dearer, as on R4 and K5.
- SLIP: K44 all right with 6 ends, first scan with 2 ends picked the wrong ring signs (-9.5369); with the reader's D = 0.481 the right level is -9.7687; my redo did not finish in its time.
- Time to settle against the T the rings stand (law A, best case of the golden rule, t = 32 D hbar/(2 pi T1^2 z^2)): x=3 sp+ (T1 .3) about 70 to 140 beats, x=3 sp- (T1 .07) about 1000 to 2000, x=6 sp+ (T1 .025, unit 147.5 J) some 4000. ESTIMATE.

## Closing, Sun Dec 27 06:25:02 UTC 2026
- K44 x=6 sp+, 8 ends: one right -4.79776, all wrong -4.77431: down by 0.0234 (6 ends 0.0227): settled. The reader's 0.010 is a cut at 4 ends.
- Not done: K44 with all corners free at T>0 (too large); no exact sum on an endless net at T>0, T1 there rests on the hand formula and on cluster sums that swing by 0.05 between 3 and 4 seams at x=3.
- Any program of mine still standing ends by its own clock (timeout).
