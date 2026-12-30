# WORK, skeptic on question 157q ("refute")
Started Sun Dec 27 17:49:37 UTC 2026. Opened: src/ (3 sheets), foams/, run/hand, run/sums (logs, programs, outputs). Nothing else.

## Guess before any sum of my own (17:49Z)
- Part 1: the two readers' formulas are the same thing in two notations (I turned one into the other on paper). By that formula (+ - +) lies exactly Q above the flip rule WITH THE SAME POSITRON SIGNS, corner by corner, and (+ - -) exactly Q above (- - +). So if both sides may choose their positron signs, (+ - +) and (+ - -) can never win at third order; only (- - +) can. Neither reader says that.
- Law 2: single corners go wrong (reader hand), the uniform vacuum does not (reader sums). Both can be right. The sign c is a sign at ONE corner, so a vacuum could mix. I guess a mixed vacuum beats "flip rule, positrons alike" with law 2, on whole foams with rings, by some 0.01 for each corner.
- Law 2 leads for the light electron: positive on 8 voxels; I expect the reader's error bars are too small, not the sign.
- Part 4: proof right. Part 5: right. Part 6: right in sign, the truncated numbers off by up to 0.02.
## 18:00Z First results
- ed.py/ed.c: my own exact program (any way, any positron sign per seam, any ring sign). Flip rule = free ends to 1e-9.
- part1.txt: general third-order formula with a positron sign on EVERY seam, checked exactly on 4 trees to 4 digits. (+ - +) = flip rule + Q and (+ - -) = (- - +) + Q, whatever the signs. So with free signs on both sides (+ - +) and (+ - -) never win at this order.
- part2.txt: whole foams, third order. Law 2, own price: uniform rivals above flip alike by .05 (+-+) and .07-.08 (--+). Mixed c, positrons alike: -.009 (over lambda^3). Signs free: flip -.036 to -.043, mixing c gains only .0001-.0003 more. So nearly all "wrong corners" are a wrong sign of the positron, not a wrong count.
  Law 2, SAME price everywhere: uniform rivals lie far below flip alike (that comparison is without sense, steps beyond the price), flip with free signs still lowest or level.
- defect.py: c=+ at chosen corners in the flip rule's sea, whole foam with rings; active room, so every level is a true upper limit. Checked against exact on trees and a ring (0.001).
- one.txt: law 2, LIGHT: 0 of 156 corners of the 8-voxel foams gain by turning c; cheapest +0.11, mean +0.24 to +0.35. By hand 39 of 156, so third order cries wolf. Law 2, TWICE the price: 12 of 53 and 6 of 50 gain (strict, since upper limit), .00075 and .00026 for each corner.
- star_vs_foam.txt: the corners where reader hand's star of five corners has (- - +) lower: with a second shell the sign turns round. 206 of fell_96_2: -.028 (star) +.106 +.118 +.127 (2,3,4 shells) +.266 (whole foam).
Slip: chk_tree2.py ran for two minutes while star_vs_foam.py was still running (two programs at once, one thread each).
## 18:11Z
- star_vs_foam.txt complete: at all 7 corners tried, star of five says -.02 to -.07 (6 of them), the whole foam says +.09 to +.28. Only 536 of evened_96_1 stays below nought when opened up (4 shells -.015), +.089 on the foam.
- ringfree.txt: letting that corner choose the ring signs through it does not help; a bigger active room lowers the cost by .01 to .025 only (.1875 -> .1625). So the sign is safe.
- free2.txt: light, law 2, after the flip rule has taken the positron signs it likes: turning c gains at 0 of 53 (least +.066). Twice the price: 2 of 53, 6 of 50, 8 of 53 corners still gain, .00015 to .0004 for each corner.
- chk_tree2.txt (printed): reader sums' state sum against my exact program on trees of 5 corners with a strong seam (steps 5 to 15): rivals miss LESS than the flip rule at 7 and 11 states. So their "lower end" holds. On such small trees with a light electron the rival often lies lower (-.02 to -1.2): seams there do not balance. Foam corners do.
## 18:25Z
- pairs_strong.txt (evened_8_1, law 2, light, whole foam): c=+ at both ends of a seam gains at 1 of the 12 strongest seams (seam 66: -.026), flip rule with that seam's positron sign turned -.426 there.
- eventree.txt: even tree, c=+ at one corner costs .332, coupling of two neighbours -.035. Fits a uniform lead near .22 (reader sums).
- p4.txt: my own mean field for very many kinds: ports end at right angles on 4 cases (|cos| 1e-5), 5 to 10 ring signs frozen, cost .005 to .041; held at a third of a turn .294 (law 1), .229 and .171 (law 2), .091 (law 1 twice). Agrees with reader hand.
- free2b.txt: flip rule with free signs, light, law 2: gain .009 to .013 for each corner; electron stays at 0, positron up to .32 to .55 of a pair. Law 1 evened_16_1: none. One common other sign costs .10 to .13.
- lead.txt: evened_8_1 opened up, law 2 light, 11 states (reader's program): leads above exact flip .1015 (+-+), .1066 (--+): upper ends; less flip's own miss .0347: .067, .072 lower ends. (+-+) with free signs against flip ALIKE: .048 to .083, against flip with the same free signs: .071.
## 18:35Z
- lead.txt, fell_8_1 opened up, law 2 light, 11 states: (+-+) other +.0957 upper, .0623 lower; (--+) .1078 / .0744; (+-+) free signs .0904 / .057 against flip alike, .079 against flip with the same signs.
- Slip in reader sums' program: tree_flip (120 points) gives -7.11 for fell_24_2 (steps up to 5949); whole foam exact is -.964. They did not use it there (8 voxels only). treeflip.py redoes it on a log scale.
- p4one.py: idea. Two ports of one corner lean by cosine d, all others at right angles. u_e=i k_e h_e, u_f=i k_f h_f, k_f=d k_e+sqrt(1-d^2)k'. A=i k_e h_e, B=i k_e h_f, C=i k' h_f: B anticommutes with A and C, A and C commute, AC commutes with all three, so in AC=1: A=C=Z, B=X. So one extra two-state thing is enough: u_e=Z, u_f=sqrt(1-d^2)Z+dX.
- lead24.py evened_24_1 stopped by me after 6 minutes (still in reader's integral).
- p4one.py first run was wrong (Lanczos lost its footing on a big constant); put right, p4one.txt is overwritten. Slip: it ran beside lead24.py for some minutes (two of mine at once).
## 18:50Z
- p6.txt: the strong seam between two corners with six even ones. (- - +) alike above the flip rule .63 .39 .20 .079 at 1, 4, 13, 130 times (all pair numbers, reader hand has .58 .37 .19 .07 with at most three pairs); twice the price .116 .044 -.0004 -.0030. Flip rule with that seam's sign turned +.007 -.061 -.179 -.296 (exact). Agrees.
- p4one.txt: ONE kind on the whole foam fell_24_1, law 2. Reader hand's third order says two ports gain by leaning at 29 of 158 corners. At the three worst pairs, light: leaning costs +.39, +.33, +.32 d^2, parallel ports +.61 to +.69 of a pair. Twice the price, the worst pair: +.035 d^2, parallel +.09. So right angles stand there for one kind too.
- treeflip.txt: opened up, flip exact, law 2 light: -1.0688, -1.0065, -.9384 (agrees with reader sums on 8 voxels), evened_24_1 -.9408, fell_24_2 -.8479 (theirs: -1.476, -7.11, wrong for want of points; not used in their answer).
  (My first run of treeflip.py forgot the tail above the top; put right.)
- lead24.txt with these: evened_24_1 (+-+) between .020 and .105; fell_24_2 (+-+) .040 to .088, (--+) .044 to .092. Lower end = same number of kept states on both sides, upper end = against the exact flip rule.
## 19:06Z
- pairs_24.txt: whole 24-voxel foams, law 2 light, c=+ at both ends of the 12 strongest seams: costs +.13 to +.39 at all 12. Flip rule with that seam's sign turned gains at 6 of 12.
- p2c_foam.txt (stopped by me after 5 or 6 of the 10): reader hand's own ten corners. On the whole foam (- - +) at both ends costs +.21 to +.47 where the tree of 8 gave -.065 to +.086; the flip rule with the seam turned costs at 4 of the first 5 (up to +.67) where the tree said it always wins.
- lead16.txt: 16 states for fell_8_1 give -.9741 for the flip rule (11: -.9731, exact -1.0065). So more states of this pattern do not close the gap; the kept pattern does. Rivals not run (too slow).
## 19:12Z End
- one24.txt: fell_24_1 law 2: twice the price 5 of 30 corners gain by c=+ (best -.0037); light 0 of 30 (cheapest +.10). evened_24_1 law 1 light 0 of 20. one_l1x2.txt: fell_8_1 law 1 twice.
- ringplus.txt (stopped after 1 to 2 foams): all plus is lowest found; other ends .004 for each corner higher with an electron that costs .51.
## What I would say
The flip rule is lowest for a light electron with either law, as one way for the whole foam and corner by corner (one pair of corners in evened_8_1 is the only gain I found, .026, and turning the positron's sign there gains .43). Reader hand's "a third of the corners go wrong with law 2" is third order plus stars whose outer corners have no seams of their own; both leave out what makes the electron light. At twice the price about one corner in six does gain by c=+, by less than .008 of a pair.
Not done: (+-+) on whole foams with rings; law 2 above 24 voxels for uniform rivals; 16 states for the rivals.
