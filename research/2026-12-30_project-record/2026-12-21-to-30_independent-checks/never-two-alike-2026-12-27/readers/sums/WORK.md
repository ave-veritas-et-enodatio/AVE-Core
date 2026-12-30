# WORK, blind reader "sums", parts 2, 3, 4 and "how far do sums over pieces reach"

## 0. GUESS, written before any sum (Sun Dec 27 16:06:14 UTC 2026)
(I had read only QUESTION.md, FLIP_RULE_SETTING.md, FLIP_CHECK.md. I had begun the hand formula in my head while reading, so the guesses lean on it.)
- Which pairs: b = minus -> closed only; b = plus -> open only (three ways, two of one sort come with strength root 2).
- Hand, costly end: O about 7.3 x for C = 0, i.e. 22 at price 3 and 44 at price 6; 13.5 x at C = 2x, i.e. about 40 at price 3, C = 6.
- Part 2, light: O about 15 (four ports), 14 (Kelvin) at price 3; about 40 on both at price 6; about 25 at price 3 with C = 6.
- Best sharing way there: (+ + +) with open pairs, not (+ - .) with closed ones.
- Part 3: C = O = 0.1: the sharing one, (+ + +), lies lower on both nets, both prices, by a lot at price 3 (0.3 or more), by some 0.05 at price 6.
- Part 4: minus for electron with positron, C = O = 0.1: sharing with open pairs (+ + -) still lower, but near: about 0.05 at price 3, 0.01 at price 6. Least sure of this one.
- Sums over pieces: good to about 1 % of the energy at price 3, far better at 6; worst for nearly free sharing ends at price 3 (they want to pile up).

## 1. Hand formula, costly end (16:20Z). ed.cpp + pieces.py + hand.py
Energy of a corner = -4/x + K/x^3. o = O/x, c = C/x, positron stepping "alike" (s = +1 in my signs).
K = 28 - 2 (seam used both ways round) - 8t^2 - [12 if a*c = +] - like pairs - doubled seam - rings of four
 like pairs, two seams: 24/(4+c) if b=- and ab=+ ; 72/(4+o) if b=+ and ab=+ ; nothing if ab=-
 doubled seam (two pairs on one seam, a like pair at BOTH corners): 4/(4+2c) if b=- ; 12/(4+2o) if b=+
 s = -1: 4t^2 in place of 8t^2 (I had 8t^2 in the head; the four ways to put an electron on a positron cancel, slip found by the pieces).
 rings of four, w4 per corner (Kelvin 1/2): gain 2+4t^2 for a=-, |2-4t^2| for a=+ (s=+1). (fitted to two numbers, agrees with "8t^2 or 4" in FLIP_CHECK F12)
All eight ways, both signs s, x=20 and 40 taken to endless x: agree with the hand formula to 0.001. PROVED+COMPUTED.
Level, O against x, C=0: 72/(4+o)+6/(2+o) = 24/(4+c)+2/(2+c) + w4*min(8t^2,4)
 no four-rings: C=0: o=7.33 (22.0 at x=3, 44.0 at x=6); C=2x: o=13.5 (40.5)
 Kelvin t=.75:  C=0: o=4.86 (14.6; 29.2);  C=2x: o=8.18 (24.5)
Early finds: one open pair at a time leaves out the doubled seam (two open pairs at once): 12/(4+2o)/x^3, 0.03 of a pair at x=3.

## 2. Pieces, four ports (16:20-16:31Z)
- Flip rule, C=0 by pieces against the endless net (free.py): exact -1.2901 (four ports), -1.3303 (Kelvin) at x=3; -.65717, -.66525 at x=6. Trees alone give -1.2552 at x=3; rings of six bring -0.035.
- ed.cpp agrees with the sum over levels of one end to 1e-12.
- SLIP / FIND: a cap on the number of open pairs in a whole piece is not fair to size. Cap 1: sum over pieces jumps by -0.023 from 4 to 5 seams (O=18, x=3). Cap 2 is off by 0.003 at 4 seams. Cap 4 is right to 1e-7 at 5 corners. From here on cap 4 at 5 corners.
- (+++), s=+1, x=3, trees up to 1,2,3,4 seams (cap 4): O=18: -1.29094 -1.27740 -1.27828 -1.27925 ; O=14: -1.29584 -1.31635 -1.31334 -1.31458. s=-1 lies 0.04 to 0.05 higher.
- Said openly: at 16:41Z a list of running programs (ps) showed me part of a command line of another reader on another question (audit42, "rotor", "thirds"). Nothing about parts 2-4 in it, not used.
- 16:46Z numbers, four ports, (+++) s=+1, trees up to 4 seams (cap 4): O=20: -1.26552. Rings of six (half the difference of the ring signs): -0.0174 at O=18. Flip rule: trees -1.25515, bare rings of six -0.0384, all the rest +0.0034, exact -1.29014. Same factor 0.91 for the sharing way's rings: -0.016.
  Level at price 3, C=0: O = 18.7 +- 0.3 (hand 22.0).
- x=6: trees -0.66342 (30) -0.65945 (36) -0.65539 (44); ring -0.0008; flip rule -0.65717. Level O = 42 +- 0.5 (hand 44.0).

## 3. (17:02Z) More pieces
- Price 3, C=6, four ports. Flip rule: trees -1.28246 -1.1768 -1.19821 -1.19274 (then about -1.194), ring of six -0.0306 bare, times 0.92 -> -1.222. Sharing (+++) O=35: trees -1.28081 -1.18904 -1.20667 -1.20374, ring -0.0145 -> -1.2186; slope 0.0029. Level O = 34 +- 1.5 (hand 40.5).
- O and C without end (cap 0), x=3, trees to 5 seams: (---) -1.0999, (+++) -1.0941: almost level. So the whole lead of the flip rule there is its closed pair.
- Kelvin, flip rule C=0, x=3 by the same recipe: trees -1.2552, ring of four -0.0588, with one tail +0.0123, ring of six -0.0209: -1.3226, exact -1.3303. The recipe misses 0.008 for the flip rule (whose electron is nearly light) .
- Kelvin (+++) O=14, x=3: s=+1 trees -1.3146, ring of four -0.0016, tail +0.0006, ring of six -0.0063 -> -1.322. s=-1: trees about -1.255, ring of four -0.072, tail +0.041, six -0.008: about -1.31 +- 0.01, not lower as far as I can see, badly settled.

## 4. (17:13Z) Kelvin and part 4
- Kelvin x=3 C=0: sharing (+++) s=+1: O=12 -1.3457, O=14 -1.3218; flip rule exact -1.3303 -> level O = 13.2 +- 0.4 (hand 14.6).
- Kelvin x=6 C=0: O=24 -0.66917, O=28 -0.66565; exact -0.66525 -> level O = 28.5 +- 0.4 (hand 29.2). s=-1 only 0.0015 higher there.
- Kelvin x=3 C=6: flip rule about -1.251 +- 0.004, sharing O=20 -1.2717, O=24 -1.2505 -> level O = 24 +- 1.2 (hand 24.5).
- Part 4, C=O=0.1, x=6: four ports: sharing with open pairs (+ + -) -0.6609, flip rule -0.6571: SHARING lower by 0.004. Kelvin: flip rule -0.6650 to -0.6652, (+ + -) -0.6606: FLIP RULE lower by 0.004.
- Part 4, x=3: (+ + -) four ports trees to 1..4 seams -1.437 -1.132 -1.3155 -1.1934 (swings, no settled sum; smoothed about -1.243 +- 0.01), flip rule -1.2885. Kelvin same trees, flip rule -1.329.
- Part 3, C=O=0.1. Trees up to 3 seams plus rings: x=3 (+++) -1.80 (four ports), -1.82 (Kelvin) against -1.2885 / -1.329: sharing lower by about 0.5. x=6: -0.7235 / -0.7239 against -0.6571 / -0.6651: sharing lower by 0.066 / 0.059.
- Part 4, x=3, ring of six on four ports for (+ + -): 0.012 with cap 1, 0.019 with cap 2, not settled, perhaps 0.02 to 0.03. Endless tree by branches with D states kept: D=5,9,11,13: -1.1512 -1.1763 -1.1918 -1.2071 (flip rule at the same D: -1.1709 -1.2222 -1.2490 -1.2500, right value -1.2552). Swings of the pieces smoothed (Shanks): -1.2422. The same trick on the flip rule with s=-1 is right to 0.002.
  So (+ + -) about -1.26 +- 0.015 on four ports against -1.2885: flip rule lower by some 0.03, sign a bet of about nine in ten.
- other ways with a minus for electron with positron at x=3 (trees smoothed by hand): (- + -) about -1.17 to -1.2, (+ - -) about -1.0.

## 5. (17:31Z) Kelvin again, rings of four with two tails
- Flip rule C=0 x=3, half difference of ring sign: bare -0.0598, one tail +0.0123, two tails -0.0046, ring of six -0.0209, trees -1.2552, even part +0.001: -1.327, exact -1.3303.
- Flip rule C=6 x=3: -0.0526 +0.0172 -0.0066, ring of six -0.0165, trees -1.194: -1.253 +- 0.003. Level with (+++): O = 23.5 +- 1 (hand 24.5).
- (+++) s=-1, O=14, x=3: for its best sign -0.072 +0.041 -0.005, six -0.0085, trees -1.255 +- 0.004: -1.300 +- 0.008. s=+1 is lower (-1.3218).
- SLIP: first run of tails.py mixed caps at 4, 5 and 6 corners and gave -0.34 for two tails (nonsense). With the same cap everywhere +-0.005. tails2.py.
- (+++) C=O=0.1 x=3 on the endless tree with few states kept: D=5 -1.4656, D=9 -1.5973, ends 0.63 a corner, still falling. Pieces: -1.80. Either way far below the flip rule.
- (+ + -) tree D=15: -1.2222 (still falling by 0.015 for two states more).

## 6. (17:36Z) End
- (+ + -) endless tree D=17: -1.2240 (D=15 -1.2222): settles; smoothed pieces -1.242; so -1.23 to -1.242. Flip rule on the tree -1.2535.
- flipx.py: part 4 on four ports turns over near price 4.0. sharing minus flip rule (rings in): x=3.5 +0.008, 4.0 0.000, 4.5 -0.003, 5 -0.004, 6 -0.004. x=3 about +0.025 +- 0.015.
- Hand, part 4: no four-rings: sharing lower while C=O < 0.59 x. Kelvin (t>=0.71): dead tie at C=O=0, flip rule lower for any C=O above nought.
- How part 2 changes with size (four ports, x=3, C=0; ring of six in): sharing side to 2,3,4 seams gives O = 18.5, 18.6, 18.75. Rings left out on the sharing side: 16.6. Rings left out on both sides (endless tree): about 21.6. One open pair per piece in place of all: about 12.
RESULTS part 2: four ports 18.7+-0.4 (x=3), 42.1+-0.5 (x=6), 34+-1.5 (x=3, C=6). Kelvin 13.2+-0.4, 28.5+-0.5, 23.5+-1.2.
AGAINST MY GUESS: part 2 guessed 15/14, 40/40, 25: order right, C=6 guessed too low, nets differ more than I thought. Part 3 right. Part 4 wrong at price 3 on both nets and at price 6 on Kelvin.
NOT DONE: whole small closed nets with every state (only open pieces and single rings); trees of 5 seams with all pairs; rings of six with all 36 states a corner; nothing on parts 1, 5, 6, 7 beyond the hand formula.
