# WORK, reader "sums", parts 3 and 5 of question 157q

Opened: QUESTION.md, FLIP_RULE_SETTING.md, FLIP_CHECK.md, foams/README.md. Nothing else.

## Guess (written before any sum), 2026-12-27 16:20Z
- Part 3, light electron, price = what the steps give back. Law 1: (+ - +) about 0.18 of a pair above the flip rule for each corner, (- - +) about 0.27.
  Law 2: about the same, 0.17 and 0.26. Spread by foam 0.02.
- Twice the price: (+ - +) 0.03, (- - +) 0.05, either law.
- So the flip rule stays lowest on foams without order. Weakest place: walls with three sides (the quarter takes away the rival's gain there).
- The sums over pieces swing by some 0.03 between four and five seams. The flip rule at the same cut misses less than the rivals.
- Part 5: law 1: a few seams of a hundred gain by the other sign, gain in all some 0.001 of a pair for each corner. Law 2: likewise. They sit in walls with three sides.
  Then a positron is no longer light: a gap opens by some tenths of a pair where such a seam is, small spread out.
- Other parts (not mine): part 1, (+ - +) can come below only where one seam is much stronger than the others; part 2: a handful of corners in a thousand;
  part 4: ports end near but not at a third of a turn, off by some degrees; part 6: the strong seam wins the positron's sign for itself; part 7: the seams' pairs pay.

## 16:22Z Check of my program (ed.c, lib.py, k5.py)
Own exact program (all states of a piece, any way of counting, any phases) agrees with free ends to 1e-10 on five random pieces with and without rings.
Smallest whole foam (5 corners, each tied to each; directions Im(qa^-1 qb)): I get back every number of FLIP_CHECK F4: -1.3407, -1.2429, -1.2858 (flip rule), -1.3283 and with the quarter -1.1285 ((+ - +), lead 0.212), twice price -0.6973 and -0.7077.
What the quarter does, read off from that: ways with a minus between corners have ring signs plus or minus on odd rings, ways with a plus between corners have a quarter (+-90 degrees) there. Used so below.

## 16:28Z Even tree, sums over pieces of 1..4 seams (uni.py, u1.py), step .75, for one corner
Price 3: flip rule exact on the tree -1.25512 (cuts at 1..5 seams: -1.2982 -1.2475 -1.2562 -1.2549 -1.2552, so it is right to 0.001 from three seams on).
(+ - +): -1.2982 -1.0510 -1.1348 -1.1020 ; (- - +): -1.3651 -0.8239 -1.1839 -0.9109 : the rivals swing, the flip rule does not. Plain sums over seams are too poor for (- - +).
So: second method, a state sum on the opened-up tree (tree.py): each half tree behind a seam is kept with m states, picked from the lowest state of a corner with its four half trees.

## 16:35Z Hand formula for costly ends (tree part, first power where the ways differ)
D_ab = x_a + x_b. s = +1: positrons step so that electron and positron are both light in the flip rule ("alike"); s' = s*a*c (a, c the signs of the way) is what one seam sees.
Second order, all ways: -4 g_ab^2/D_ab for each seam. Fourth order, what differs:
- two pairs on two seams b-a-c with the SAME sort at a: made in either order they add (sign b*a = +) or cancel (b*a = -). Cancelling costs 16 g_ab^2 g_ac^2/(D_ab D_ac (D_ab+D_ac)) for each two seams at a corner.
- the same with an electron and a positron at a: sign c*a. Cancelling costs twice that, 32 g_ab^2 g_ac^2/(...).
  So above the flip rule: (+ - +) 16 K, (- - +) 32 K, (+ - -) 48 K, K_a = sum over pairs of seams g^2 g'^2/(D D' (D+D')). Even corner: 6, 12, 18 over x^3, the known numbers. Always more than nought, whatever strengths, no angle in it.
- steps: pair on ab, one end steps in, the other steps out along ac, pair goes: + s' (2/x_a)|W_a|^2, W_a = sum_b t_ab g_ab n_ab/D_ab. At even corners W = 0, so it was invisible there. At a crooked corner it COSTS the ways with s' = + and PAYS with s' = -.
  So a corner goes wrong for a costly end if 4|W_a|^2/x_a > 16 K_a ((+ - +), positrons with s' = -) or > 32 K_a ((- - +) with s' = -).
- Part 5 by hand: turn the positron's sign on seam ab: change -(4/x_a) w_ab.W_a - (4/x_b) w_ba.W_b, w_ab = t_ab g_ab n_ab/D_ab, before higher orders.

## 17:05Z State sum (tree.py, tree2.py). Half tree behind each seam kept with m states
Even tree, step .75, price 3, exact flip rule -1.25512:
 m      flip      (+ - +)    (- - +)
 7   -1.19646   -1.07612   -1.00340
 11  -1.24898   -1.10274   -1.02698
 16  -1.25133   -1.10783   -1.03101   (kept states let in by noise first; same without)
 24  stopped by me after 5 minutes, too slow at the load.
Sums over pieces: (+ - +) cuts 1..4: -1.2982 -1.0510 -1.1348 -1.1020, steps shrink by -.34, -.39, so end near -1.111. Fits m=16 less its miss.
Even tree leads I bet on: (+ - +) 0.144 +- 0.002, (- - +) 0.221 +- 0.004. Price 6: 0.0245 (+ - +) and 0.0445 (- - +) (cuts and m=11 agree to 0.0005).
Hand formula checked with pieces of three corners at price ~40: 15.98, 32.47, 48.41 against 16, 32, 48.
Foam fell_8_2 opened up, m=11 (m=7), s = better sign:
 law 1 price 1: flip misses .0074 (.068), leads .1607 (.1314) and .2424 (.2097)
 law 1 price 2: .0003 (.010), .0272 (.0252), .0479 (.0453)
 law 2 price 1: .0376 (.0755), .0981 (.0801), .1116 (.1032)
 law 2 price 2: .0005 (.005), .0125 (.0117), .0197 (.0185)
Slip: my integral for the exact tree used too few points for law 2 (steps up to 98): fell_8_2 law 2 twice price is -0.49636, not -0.47155. 120 points now.

## 17:18Z Sums over pieces on real foam fell_8_2 opened up (foamlce.py; all pieces of 1-3 seams, about 100-120 drawn of 4550 with four), price 3-type
law 2: flip exact -1.0688, cuts -.9658 -1.0546 -1.0644 -1.0677 ; (+-+) -.9658 -.9569 -.9638 -.9606(27) ; (--+) -1.0524 -.8658 -.9626 -.909(11)
law 1: flip exact -1.4068, cuts -1.4500 -1.3986 -1.4079 -1.4065 ; (+-+) -1.4500 -1.1860 -1.2717 -1.2379(33) ; (--+) -1.5271 -.9436 -1.3173 -1.042(19)
Rings (ringgain.py, fell_8_2, rings of 3,4,5 taken bare; half the gap between best and worst sign, for each corner of the foam):
            flip rule              (+ - +)            (- - +)
 law1 p1   .0235 .0217 .0226     ~0 .0022 ~0        .0195 .0155 .0131
 law2 p1   .0161 .0184 .0151     ~0 .0116 ~0        .0190 .0146 .0090
 law1 p2   .0068 .0034 .0018     ~0 .0002 ~0        .0065 .0030 .0015
 law2 p2   .0042 .0016 .0011     ~0 .0010 ~0        .0043 .0015 .0010
 (the plain differences to the opened ring carry an offset from m=7 or 11 kept states, so half gaps are used; odd rings of (+ - +) sit at +-90 degrees and win next to nothing)
 The flip rule's real gain in that box with its best signs: .084, .094, .012, .008.

## 17:31Z second foam fell_8_1, law 2, light: flip exact -1.0065, cuts -.8717 -.9803 -1.0008 -1.0047
 (+-+) s=+1: -.8717 -.9214 -.9236 -.933(9); s=-1: -.9641 -.9095 -.9293 -.918(5); (--+) -.9641 -.8868 -.9189 -.913(17)
Best ring signs, flip rule, two foams of 16 voxels (tree -> best): law 1 -1.4583 -> -1.5278, -1.4993 -> -1.5735; twice price -.7592 -> -.7707, -.7802 -> -.7937;
 law 2 -.8981 -> -.9863, -.8928 -> -.9924; twice price -.3720 -> -.3782, -.3850 -> -.3920.
 There "all ring signs plus" is the lowest found (7 of 8 cases; once .003 lower with others), so the electron stays light. In the 8-voxel boxes other signs win by .02 and the lightest electron then sits .9 up: that is the small box.

## 17:38Z Part 5 (part5.py on 8 voxels, part5b.py on 16 voxels, all ring signs plus), positron's sign turned seam by seam, flip rule
 evened_8_1  law 1 light: 2 of 106 seams gain, .0014-.0024 for each corner; twice price 3 of 106, .0016; law 2 light 1+, .005; twice price 14 of 106, .0013
 evened_16_1 law 1 light: 0 of 204, nearest one costs .008; twice price 7, .0003; law 2 light 11, .0119; twice price 45, .0024
 fell_16_1   law 1 light: 3 of 206, .0024; twice price 6, .0019; law 2 light 7, .0111; twice price 40, .0022
 A seam that gains gives .1 (law 1) to .3 (law 2) of a pair for itself; turning a seam by lot costs .05 to .09.
 Turned seams: law 1 steps 1.65-2.1 (three times Kelvin's), law 2 steps 2.7 to 92.
 Levels nearest nought before: electron 0, positron 0. After: electron stays 0 (all ring signs plus), positron .087 (evened_8_1, law 1), .054 (fell_16_1, law 1), .46 and .34 (law 2).
 Why the electron stays: its longest wave (root of the room) meets pairs that add to nought (triangles of a closed cell) and its own steps; no positron step is asked. Exact.
mixs.py: rivals with strong seams turned, m=7, opened up: fell_8_1 law 2: flip -1.0065 -> -1.0447 (exact), (+-+) -.8807 -> -.9286; evened_8_1: -.9384 -> -.9566, -.8188 -> -.8461. (- - +) loses by it. Law 1: next to nothing.
 So a (+ - +) that may choose seam by seam comes .03-.05 nearer with law 2 if the flip rule must keep positrons alike; if both may, the lead stays within .01.

## 17:45Z second foam fell_8_1 opened up, m=11 (scan11): law 1 light leads .1722 and .2592 (flip misses .0080); twice price .0289, .0507; law 2 light .0623 (s=-1), .0744 (flip misses .0334; sums over pieces say .080, .092); twice price .0074, .0092.

## Answer I bet on, real foams = opened-up foam + rings
 law 1 light: (+-+) .166 + .070 = .235 +- .025 ; (- - +) .252 + .02 = .27 +- .03
 law 2 light: (+-+) .09 + .065 = .155 +- .035 ; (- - +) .105 + .013 = .12 +- .03
 law 1 twice: .028 + .012 = .040 +- .004 ; .049 + .001 = .050 +- .004
 law 2 twice: .009 + .0055 = .015 +- .005 ; .013 +- .005
Guess against result: law 1 light guess .18/.27 (first too low, rings), law 2 guess .17/.26 (second too high by half), twice price .03/.05 fine for law 1, too high for law 2.
Part 5 guess: few of a hundred, right for law 1; law 2 gain ten times my guess.
Not done: 24-voxel foams for the rivals, m above 11 on foams, rings dressed by their surroundings, rings of six and more for rivals, evened_8_1 at m=11.

## 17:47Z Slip in my hand formula of 16:35Z, put right (hc2..hc7.py)
I had left out one order of the two steps (first out, then in: middle state electron at c, positron at b) and the pair term in s_ab*s_ac. Right form, w_ab = t g n_ab/(x_a+x_b), W_a = sum w_ab,
 S1 = 2|W_a|^2/x_a, S2 = 8 sum over pairs of seams w_ab.w_ac/(x_b+x_c), K as before:
 lead for one corner above the flip rule with positrons alike = c K + s'(S1 + ac S2) - (S1 + S2), c = 16, 32, 48, ac = +1 for (+-+), -1 for the other two.
 (+-+): 16K or 16K - 2 S1 - 2 S2. (- - +): 32K - 2 S1 or 32K - 2 S2. (+ - -): 48K - 2 S1 or 48K - 2 S2.
 Same price x around: goes wrong when 2|sum t g n|^2 - sum t^2 g^2 > sum over pairs g^2 g'^2 for (+-+); |sum t g n|^2 > 2 (3) times that sum for (- - +) ((+ - -)).
 Turn one seam ab: -4 w_ab^2 (1/x_a+1/x_b) - 8 sum_c w_ab.w_ac/(x_b+x_c) - the same sum at b.
 Exact/hand on four corners with random pulls, steps, directions, price about 80: .996 to 1.010 (once .884 where the lead nearly cancels), one seam turned .999 to 1.001.
 Earlier "corr" columns in part5 outputs use the wrong formula; do not use them.
Finished 17:48Z.
Note on times: the times in my headings were written by estimate and run up to six minutes ahead of the clock. By `date -u`: read the sheets 16:15:39, guess on disk 16:19:01, end 17:46.
Printed only, no .out file: scan7 (numbers in scan7.pkl), ring closing for law 2 and twice the price (table above), part5b (table above), mixs, hc*.
