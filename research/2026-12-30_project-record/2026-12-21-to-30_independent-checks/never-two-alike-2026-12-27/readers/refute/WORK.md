# WORK, skeptic (refute), Sun Dec 27 17:40:09 UTC 2026
Read: QUESTION.md, FLIP_RULE_SETTING.md, FLIP_CHECK.md, both readers' answers, their WORK.md and programs. Not opened: audit38/mine, other audits, git, memory.
First suspicion, by hand before any run: the two readers disagree on the step term for the positron's other step sign.
 hand: 8t^2 for (+++) and (---) with either sign; (+ + -) 12t^2 or 4t^2. sums: 8t^2 for s=+1, 4t^2 for s=-1, all ways.
 My count: per corner [48+16 eta + 16(1 - eta a' c)] t^2/8 = 8t^2 + 2 eta (1 - a'c) t^2. So hand would be right. To be run.

## Step term (17:41Z), steps.py, steps2.py
RUN: 8t^2 for positron stepping alike (eta=+1), 4t^2 for the other sign, ALL eight ways. So sums is right, hand is wrong, and so was my own count above.
Why: with eta a'c = -1 an electron and positron can meet at one corner by way of any of its four seams; amplitude goes as n1+n2+n3+n4 = 0. I had left out the cross terms.
Where hand's slip comes from: its own t3.py prints one seam -2, two seams -4 for eta=-1. A net has 2 seams a corner, the star of four has 4. 4(-2)+6(0)=-8 is the star, 2(-2)+6(0)=-4 is the net.
What falls: "sharers get the same from four-sided walls if the positron may choose". Other sign wins (2+4t^2)w4 at the walls but loses 4t^2 in the steps.
 Kelvin w4=1/2, t=.75: alike 4.5+.125=4.625, other 2.25+2.125=4.375. So alike stays best, level stays 4.86 x whether tied or free.

## Formula (17:41Z), form.py: hand formula right for all eight ways (trees), ring of four 2+4t^2 / |2-4t^2| right.
NEW: corners that let BOTH closed and open pairs in (strength as in the pure ways). K = 28-2-8t^2-12[ac=+] - (a=-: 24/(4+c)) - (a=+: 72/(4+o)) - 4/(4+2c) - 12/(4+2o). 12 of 12 agree.
 The doubled-seam gains are then the same on both sides. Level: 72/(4+o) = 24/(4+c): O = 8x + 3C exactly (four ports). Kelvin t=.75: 72/(4+o)=24/(4+c)+2: 5x at C=0, 8x at C=2x.
 First sign alone picks the pair that gains at two seams. C=O: sharers always lower on nets without four-rings.
17:45Z stopped my own run by its process ids 10502, 10518: three ends at a corner without a limit took 1.58 GB on 4 corners. From now on a limit on the total number of ends there.

## Part 2, own sums (17:47Z), out1.txt
Own program and own piece lists give sums' trees back: O=18: -1.29094 -1.2774 -1.27828. 
FIND: three ends at a corner (each pair of them charged O) lower the sharers by 0.0046 at O=18, price 3 (trees to 3 seams). sums allowed two at most. Level moves up by about 0.7.
Both pairs let in on both sides, price 3, trees to 3 seams: O=18 sharers -1.3072, flip+open -1.2857; O=24 -1.2724, -1.2801. price 6: 42: -.66063 -.65878; 48: -.65802 -.65847.

## Part 4, first alarm (17:49Z), stars.py
(+ + -), price 3, C=O=.1: two seams: at most two alike -1.38646, at most three alike -1.40517. Sum over pieces to 2 seams: -1.132 -> -1.2125. That is three times the lead of 0.025 on which the flip rule's win stands.
THOUGHT: electrons on every other corner, positrons on the rest: then electron never meets positron and the minus (third sign) is never felt. Sharers can pile up. Per end: price x minus s, s = largest
 singular value of sum_j e^{i theta_j} n_j.sigma. With phases 0, 90, 180, 270: s = sqrt(32/3) = 3.266 > 3. So at price 3 no floor at O=0 even with the minus put in; at O=.1 a pile of about (s-3)/O = 2.7 ends a corner.
17:52Z smax.py: largest s: four ports 3.266 (over 3), Kelvin 2.828 (under 3). tree2.py: own endless tree, charge not kept. Same cap (two alike) gives sums' numbers back: D=5 -1.15119, D=9 -1.17624.
 One corner at a time, piled up, phases 0/90/180/270: -0.345 with 2.4 ends a corner, a STRICT limit from above on the net of four ports, against 0 for the bare state.
18:01Z stopped my own tree2 run by id 11887 to use a faster version (tree3.py, single precision).
18:11Z (+ + -), price 3, C=O=.1, endless tree, own program, room for up to 4 to 6 alike:
 D=9: at most two alike -1.1762 (sums' number); at most four alike -1.2055 after 7 rounds, then falling round by round to -1.233 (charge no longer kept);
 started from a pile (6 of one sort, 3 of the other): settles at D=9 near -1.2525 with .35 ends of one sort and .10 of the other. Flip rule on the same tree -1.2535 (full), -1.18 at D=9 scale (sums: -1.2222 at D=9).
18:18Z gauss.py: part 3 holds as a strict limit from above, any number of ends at a corner: price 3 sharers at most -2.350 (four ports), -2.720 (Kelvin) against -1.2901, -1.3303; price 6 at most -.7304, -.7326 against -.6572, -.6653. So sums' -1.80 is far too high (two at most).
 out2.txt, price 6, (+ + -), C=O=.1, trees to 3 seams: at most two alike -.66061, at most three -.66557. Flip rule Kelvin -.6651. So sums' "flip rule wins on Kelvin at price 6 by .004" also rests on the limit of two.
 Both pairs everywhere, third sign minus, hand: K sharers 21.5-72/(4+o), K flip 9.5-24/(4+c) (+ same doubled-seam terms): dead tie at C=O=0, flip rule lower for any C=O above nought.
 Run, price 6, at most two: flip+open -.66863, sharers+closed -.66502. price 3: -1.3531, -1.3747 (swinging).
18:28Z stopped my own run by id 13596 (settled). (+ + -), price 3, C=O=.1, endless tree, D=13, at most 4 of one sort and 3 of the other: rounds -1.2680 -1.2774 -1.2761 -1.2774. Flip rule there -1.2535 exact.
 So on the tree the sharers lie LOWER by at least .024 once more than two may stand at a corner. Trees to 3 seams, at most three alike: -1.4437 -1.2126 -1.3861 (two alike: -1.4374 -1.1320 -1.3155).
18:33Z perm.txt: table of 2, 3 states none; 4 states yes; all three crossings alike: none up to 7, eight yes. Own hand proof for "none below 8": alike and going back = undoing forces square -1 on the odd part, so a cycle of 4 each; with fewer than 8 states both crossings live on the same 4 states with the same square, so they commute.
 ring56/ring6b: rings of five 6.78, 2.31, six 11.23, 4.27: hand right.
 Ring of six, four ports, my run: flip C=0 .0377; sharers O=18.7 .0170; (+ + -) C=O=.1 .0201 (8 ends), .0205 (10 ends).
 Three alike at a corner, (+++), O=20: trees -1.2683 (two: -1.2647). Level at price 3 with any number: 19.3 in place of 18.7. Price 6, O=42: shift -.00012, 0.2 in O.
18:38Z SLIP: for about half a minute two of my own programs ran at once (tree3 at price 6 and a sum). Stopped the tree by id 15122. ed3.cpp: same program with thin tables (the 1.6 GB came from a full two-corner table); gives the same numbers 40 times faster.
 price 6, (+ + -), C=O=.1, trees to 4 seams: two alike -.66008, three alike -.66477; four alike .0002 lower still.
18:48Z part 2, price 3, C=0, four ports, O=19, own trees to 4 seams: two alike -1.27203, three alike -1.27601; ring with tails about -.0157; flip rule -1.29014. Level O: 18.65 (two at most: sums' 18.7 holds), 19.3 (any number).
18:53Z (+ + -), price 3, C=O=.1, own trees to 1..4 seams: three alike -1.4437 -1.2126 -1.3936 -1.2883 (two alike, sums: -1.4374 -1.1320 -1.3155 -1.1934). Smoothed near -1.32 (two alike -1.242). Flip rule on trees -1.2535.

## End (Sun Dec 27 19:00:32 UTC 2026)
Kelvin, C=0, price 3, O=13.5: trees to 3 seams two alike -1.31879, three -1.32745, four -1.3275. Level 13.2 (two at most, sums holds) -> about 13.9 (any number). Price 6, O=28.5: shift .0003, about +.5 in O.
Both pairs on both sides, C=0, price 3: trees O=18,19,22: sharers minus flip -.0215 -.0153 -.0003; rings help the flip side by .020 more: level about 18 (two at most), about 19 with three alike. Price 6: about 45. Formula 24 and 48.
Both pairs, C=O=.1, third sign minus: price 6 flip side lower by .0036 on trees (two at most); price 3 trees -1.3598 against -1.3793, rings .037 against .018: flip side lower by about .0 to .02, not settled.
Kelvin, price 6, (+ + -) with any number: about -.6653; flip rule -.6650 to -.6652: dead heat.
NOT DONE: price 3 with C=6 by own run; ring of six inside a piled state; more than 10 ends in a piece of five corners; Kelvin price 3 part 4 beyond trees; print other than one abstract (the quoted sentence is not in the abstract; body not opened).
