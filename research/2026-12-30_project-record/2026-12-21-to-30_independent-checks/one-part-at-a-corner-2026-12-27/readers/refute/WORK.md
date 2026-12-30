# WORK, skeptic (refute), question 157v
Started Sun Dec 27 18:06:36 UTC 2026. Read: QUESTION.md, FLIP_RULE_SETTING.md, both WORK.md and programs. Not opened: mine, other audit folders, repos, memory.

## Suspicions written before my own sums, 18:06Z
- Part 1, whole gears: both proofs ask the rule on the WHOLE gear. A body may sit in a part of a gear. Need a proof for parts.
- Part 1, half-odd "only if perpendicular" (hand): I doubt it for 3/2 and up. sums saw gear 3/2 at 94 degrees with the exact rule: not a perpendicular set!
  By hand: gear 3/2, part m = +-3/2: one turn of 60 deg about z, two half turns about axes 30 deg apart. Sum of cosines 2.732, port angle 93.8 deg, price 1.27k < 2k.
- Lower edge: hand walked one symmetric path (all ports alike about own seams); sums went downhill in all 12 directions. Trust neither; do true steepest descent.
- sums' "quarter turns on five corners need a ruling": I think the body itself forces them (three g's round a ring of three square to -1). Test with a body on every corner.

## Log
- 18:12Z core.py (own solver) checked: star levels thirds/rest -2.489705/-2.191684 (4 ends), -2.539264/-2.196642 (6 ends). Same as both readers. Slope against differences: fine.
- SLIP: t2.py ran without the one-thread setting for about 4 minutes (up to 2-3 threads). Stopped by its own process id (12724). From here OMP_NUM_THREADS=1 in every call.
- t2: gear 3/2 does the exact rule (-2.489705) with arrows that are NOT perpendicular (cosine .866 twice), ports 93.8 deg, price 1.268k. 5/2: 91.4 deg, 1.206k. 7/2: 90.7, 1.189k.
  So "only if perpendicular" (hand, proved) is wrong for 3/2 and up, and "cheapest exact corner is 2k" holds for gear 1/2 only.
- 18:15Z kel.py (own Kelvin foam): vacuum -1.33035 a corner (same as hand). Wrong square .2810/.2790 (L 4/6), wrong hexagon .1005/.1014 (L 3/4), zigzag .1769 per a. Hand's weights hold.
- 18:30Z star, 4 ends, T .05 k .005, straight down in 12 directions from 3 deg (low1,t3a,up1): J .02 .03 .04 (2 seeds each) -> gear 1, 52 deg, .051 above exact. J .05: seed 1 gear 1, seed 2 gear 1/2. J .07 .1 -> gear 1/2, 118 deg. So lower edge about .05, as sums, not .01 as hand.
  Hand's own symmetric path with .01 deg of noise (sym1): J .02 .03 -> gear 1. J .04 -> gear 1/2. The symmetric path is a ridge.
  In every case "thirds" lies far below the gear-1 end (by .075 at J .02). So gear 1 is a trap, not the lowest state.
  J .106-.12 from 3 deg: my stop rule stood still after 3-4 steps (slope too small). Not a result. Curvature at the start instead: h0.py.
  Further starts: 60 deg J .15 -> right; .2 .25 -> back to rest. 110 deg J .2 -> right (2 seeds). So the end hangs on the start above the edge.
- 18:36Z h0.py: the start loses its footing at J = .1086 (T .05 k .005), .211 (T .1), .0532 (k .02), .0555 (T .025). Rule (T/2)sqrt(D/3k): .111 .223 .056 .056. Upper edge of both holds.
- t4.py closed nets, 4 ends: four corners right -5.70150, rest among right -5.03053, all plain -5.01514, one right among plain -4.64765. Same as sums. Five corners all plain -6.29385, one right among plain -5.48636. Same as sums.
- FIVE CORNERS, OTHERS RIGHT: NOT the same. sums -7.7129. Mine -5.54975, and rest among right -5.6321, LOWER.
  t6.py: a half unit on EVERY corner and seams only lit/dark, no trick, up to 2 ends: -4.08111. "Exclusion with quarter turns on the steps" gives -4.08111, "plain signs" -5.26769.
  So the bodies themselves force the higher words. sums' -7.713 (their "best phases") cannot be reached by these bodies with lit/dark seams. My suspicion above had the right mechanism and the wrong outcome.
  Reason by hand: a turn-over at a corner squares to -1; round a ring of three: (-1)^3 = -1, so the ring sign is +i or -i, never +1 or -1. Same for rings of five.
  net8.py, all numbers of ends (free fermions): five right corners -6.107 (or -6.617 with the other positron sign), against -8.826 in the words that bodies cannot make. Five plain: already -6.294 with 4 ends only.
- Mapping: on nets without odd rings, bodies + equal steps (t'=t) = fermion words with t' = -t. sums saw this too. Hand's Kelvin sums used t' = +t in fermion words, so the OTHER positron sign.
- kel2.py: on Kelvin's foam the sign matters. t'=+t: -1.33035, all ring signs +, walls cost. t'=-t: best uniform is (-,-) at -1.21578; on the all-plus ground a wrong square weighs -.052. So hand's line weights hold for one positron sign only.
- 18:46Z t5: gear-1 end (J .03) is a true minimum: all 12 curvatures at or above nought (three about 2e-5, soft). Right end (J .07) too: three are nought (all ports turned together over a small set), rest .0013-.054.
- c4a,c4b, four corners, others right: J .02 -> gear 1, .1645 above exact. J .05 .15 .18 -> gear 1/2, exact. From 60 deg J .25 still -> gear 1/2 exact; J .35 -> rest. So window as sums; the upper edge hangs on the start.
- kinds: two kinds (say electron and neutrino) share one body: D .298 -> .874 (4 ends). By the rules the window moves to about .15-.19.
- 18:52Z k2a: TWO kinds through one body, star, T .05 k .005: J .10 and J .15 both end in gear 1, 52-54 deg, exact rule missed by .14 pairs. With one kind J .10 was right. So the J window depends on how many kinds share the body.
- kel3: positrons stepping with the other sign (fermion words t'=-t): ground is ring signs (-,-) -1.21578; lines weigh .0296 (squares) and .0104 (zigzag) per a, 10 to 17 times less than hand's.
- sec5rm: five corners, others right, other positron sign: right -5.88823, rest -5.52753, gain .361. Same-sign: right -5.54975, rest -5.6321, LOSS .082.
- 18:56Z c5a: five corners, others right, equal positron steps, bodies + lit/dark seams: J .02 -> gears .65/.33/.02, ports in pairs, 46 deg, NOT exact. J .05 .1 -> rest. The window of sums on five corners is gone.
- p5m: five corners, other positron sign, 4 ends: all plain -4.69543, all right -5.88823 (right wins by .24 a corner). Equal sign: plain -6.29385, right -5.54975 (plain wins by .15). sums set -6.294 against -5.889: two different positrons.
- p8: eight corners (one cube of the net of four ports, no double seams), equal sign, 4 ends: right -8.686, plain -7.482 (best of 15 ring patterns): right wins by about .15 a corner.
- 19:01Z t6.py with 4 ends, 4.35 million states, half units on all five corners, seams lit/dark only: -5.54976. "Quarter-turn words" -5.54975. So -7.713 is out of reach. Settled without any trick.
- w.py: one body: two ends through one port turn it by nothing; W against electron +, W against W +; e in, nu out leaves the corner clean. Two bodies: a mark of 120 deg stays, no definite sign. Twice a turn is 1.41 away from +-1.
- 19:01Z other positron sign, 4 ends: four corners: right -5.70150, rest among right -4.92980 (gain .772, as sums); plain -5.01514, one right among plain -4.55825 (loses .457). Five corners: plain -4.69543, one right among plain -4.87239: GAINS .177. So "a lone right corner is not wanted on both nets" holds for one positron sign only.
- 19:05Z c5m: five corners, others right, other positron sign (right gains .361): J .02 .05 -> gear 1, 45 deg, ports in pairs, .02-.03 above exact. J .1 -> gear 1/2 but ports 143 145 86 86 deg, cosines -.42 and .46: NOT exact, and .029 LOWER than exact. So on five corners (rings of three) the exact corner is not the end point for either positron sign.
- 19:17Z eight corners (no double seams, no odd rings), equal sign, 4 ends: others right: gain .368, J .05 -> gear 1/2, 118 deg, exact to .0005. All plain -7.75913 (best pattern found), all right -8.68614: .116 a corner. One right among plain loses .115. So the small net of four (.67) is too kind by its double seams, its pattern stands.
- kD3: three kinds D 1.421: rule for upper edge .243, D/6 = .237: window about shut. k2b: J .18 my stop rule was too lax (0 steps), no result.
- 19:24Z h8: eight corners, others right: the start loses its footing at J = .093 (T .05 k .005), same kind of edge as the star. The hand rule with D .368 would say .124, a third too high. No first-order gain there. So the wide window .03-.2 of the net of four comes from its double seams.
- c5pm: five corners, others PLAIN, other positron sign: J .05 -> gear 1/2, 111 deg, .001 from exact, and .12 below rest. J .02 -> gear 1. J .1 -> rest. So a lone body can wind up among plain corners with that positron.
- k2c: two kinds, J .15, start 110 deg -> right. From 3 deg -> gear 1. 
- sky, other positron sign: G mu/c2 2e-15 to 1.2e-14 (3.5e-29 m), 2.7e-10 to 1.5e-9 (1e-31 m).
- 19:38Z k2d: two kinds, J .175, start 8 deg: see k2d.log. If only its first line is there, the time ran out: no result, and whether two kinds leave any window from a small start is open.
Closed Sun Dec 27 19:38:23 UTC 2026. Not done: endless net all plain, more than 4 ends in the descents, part 4 by my own sums, net of four ports with the other positron sign, section 9MG unread.
