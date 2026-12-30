# WORK, skeptic on the list S1 to S9, points S1, S2, S3, S6, S8, fairness, print

## 0. By hand and guesses, before any program of mine. Sun Dec 27 14:32:12 UTC 2026
(Read first: list, author note, question, setting 9CU 9CX 9QB, sealed answer, the four WORK.md, refuter's programs, co_recut.py.)
- K1 (S2). Own minus on the ends (decree d) times the corner's minus a: trade at two corners = a*d. Up with down at ONE corner: hand-over with both inside needs the local sign c' = a, so the trade there is a*d as well. So hand-over with two at once forces (a b) = (- -) or (+ +), never mixed. But 9CX says by hand: b = + with "never two alike" favors a direction. So the setting plus the hand-over with two at once DOES forbid an own minus. Guess 85 %: S2 is true for one end, wrong as an extra item, and at odds with S3 of the same list.
- K2 (S3). "No other rule at one corner passes" is guessed too strong: a rule where electron and positron never stand at one corner (or one end only) keeps its form under short wires: two unlike lie 2T up at four corners, so stay banned, as they were. 85 %.
- K3 (S3). Under (- - +) the vacuum's level at the moment jumps by a finite amount, up, since the flicker simply leaves the double state out; no run-off. 80 %.
- K4 (S6). Ring signs kept: true by algebra on a net at rest. But a plainly dark birth is no level of the energy: it has 7/8 weight on wrong signs, which cost. So a birth that nobody pays can only be right. 75 % that this is the honest sense of "2.3 pairs is enough".
- K5 (fairness). "Nothing in the vacuum pushes towards it" clashes with 9CX (all flip lies lowest).

## 1. Programs and results. Sun Dec 27 14:42:55 UTC 2026
- level.py (exact, all states with as many e as p, no ring sectors mixed): small closed nets, old corner joined to the rest by 4 seams (voxel) or 3+3 (swap), random seam directions, step .75, price = what steps give back. out: level_first.out, swap.out, voxel.out, at.out.
  - (- - -): new voxel -6.23, -1.76, -0.21, -0.021 at T = 1, 10, 100, 1000; swap -0.25 .. -0.0001 at 1e4. Goes as 1/T.
  - (- - +): new voxel ends at some +0.4 (T=100: +0.21, the 1/T tail there is -0.2; old net with e and p forbidden together at that one corner: +0.441). Swap +0.190 at 1e4. FINITE, up, no run-off. K3 holds.
  - bans, all other signs minus: "one end only", "e with p never", "up with down never": new voxel -0.208, -0.209, -0.210 at T=100, swap -0.0001 at 1e4: they pass just as the flip rule does. K2 holds: S3's "no other rule at one corner passes" is wrong as worded.
- slip: first run of level.py was planned too long (T=1000 on 184,756 states for all rules) and let itself up to 3 GB of address space (it used 0.54 GB); I stopped it by its number and split it up.
- slip: a first own.py mixed up "who" and "sort"; thrown away before it ran.
- voxel.out, last lines: (- + +) T=100 +0.467 (the at-test says +0.692 with e and p forbidden there); (- + -) -0.2096 at T=100, hardly told from the flip rule's -0.2108: this small net has next to no up-with-down at that corner (forbidding it costs 0.0008), so it is NO test for b. b = + is out by direction anyway.
- own.py (exact, seams as bits, ends as modes; 60 ways one end, 924 ways up with down in every order, new voxel): corner minus everywhere.
  - no own minus, local minus = flip rule, (- -): 1 hand-over, 1 with two at once.
  - own minus, local minus, (a b) = (+ +): 1 and 1. PASSES, also with two at once. Two alike count +1: they share.
  - own minus, local plus, (+ -): 1 and 0. no own minus, local plus, (- +): 1 and 0.
  So two at once force a = b. The setting (9CX, by hand) has b = + ruled out, since "never two alike" then favors a direction.
- iso.py: turned all seam directions: levels of (+ + .) and (- + .) move (-0.019, -0.014, -0.015), those of (. - .) don't. Two electrons on four corners: up-up levels are not found among the up-down ones for b = +. So own minus, room for up and down, and no direction: no such rule passes. K1 holds.
- ban.py: BUT with room for only one electron (and one positron) at a corner, or one end, ends that share pass: no direction (0.000000), swap -0.0001 at T=1e4, new voxel -0.21, -0.21 at T=100 as with the flip rule. (With c against a: +0.20, +0.21, fails.) So the way out of S2 is there just where a corner has no room for up with down. 9CX names that rule as fair and not on the list (F8). It also is "sharing without a sign on footprints", so the fairness paragraph's sentence holds for levels, too.
- wall.py (flip rule, free ends, net of four ports, 64 and 216 corners): wrong walls with a short wire (T=1e4): new voxel two wrong 2.66, four 2.66; swap 2.39. T=1: 0.43, 0.84, 0.45. Mean over plain (lit or dark) births: new voxel 2.33 pairs (4,120 J), swap 1.19 (2,110 J), and that is a lower bound. Right birth: -0.002, -0.0005 going to nought. K4: a plain birth has to be paid for, a right one not.
- slip: wall.py's first run overlapped with voxel by a second or so.
- read in the remade output: onerule (--+) 4 corners: 4 states at -4.0000, (---) one at -6.0000; signs Q2489: 1 of 8 and 1 of 16.

## 2. By hand
- Ring signs: the product of the crossings round a wall of three. A crossing that touches the wall at one corner meets two of its seams: two minuses. A crossing of the wall meets the other two: two minuses. So all steps and pairs leave it as it is; a price L on lit seams does not. S6's first half stands (net at rest).
- What decides at the swap itself is not in the model: no move of the model changes the net. So "no move turns a sign" doesn't settle how a wall is born, in either direction. The energy does say something: see K4.
- Way by a pair (S8): in by step to corner i, a pair on an outer seam at j leaves a positron at j, the two go over seam ij. Matrix n_ij.sigma. One old corner has no such seam. Weight pull^2 / step: gone with the short wire (level.py had inner pull 1 all along, the jump goes as 1/T).
- K5: 9CX: "all flip lies lowest", by 285 to 375 J a corner. So "nothing in the vacuum pushes towards it" can't stand unqualified.
- Quotes: "The corner's sign is also what counts...", "every way through the place counts what it counted", "So there is no toss", "a reason and no must" are not word for word in the result note I was given (grep). Perhaps from 9MG, which I had not.
- Print: no web here. The three numbers fit titles I know by memory (superfast encodings; Chen and Kapustin in 3D; Wan, Wang, He). Not checked.
Sun Dec 27 14:50:20 UTC 2026
All my programs have ended.
