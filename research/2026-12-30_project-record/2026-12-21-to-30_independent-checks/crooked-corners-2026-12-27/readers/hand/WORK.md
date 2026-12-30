# WORK, blind second reader "hand", question 157q, parts 1, 2, 4, 6, 7 and fairness

## 0. Guesses, written before any program ran. Sun Dec 27 16:21:55 UTC 2026
(I read QUESTION.md, FLIP_RULE_SETTING.md, FLIP_CHECK.md, foams/README.md, nothing else. I had sketched the algebra of two crossings in my head while reading, so the part 1 guess is already half a derivation. No number has been computed.)

- **Part 1.** Swapping two crossings that share one corner counts a*b if the two ends there have one charge, a*c if not.
  Guess at third order, per corner, over x^3, above the flip rule with positrons alike, with Q = sum over pairs of seams g_e^2 g_f^2, S = sum g_e^2 t_e^2, W = |sum g_e t_e n_e|^2:
  (- - +): 2Q - S alike, 2Q + S - W other. (+ - -): 3Q - S, 3Q + S - W. (+ - +): Q, Q - W. Flip rule, other sign: -W.
  Even corner: Q=6, S=4t^2, W=0, so 12-+4t^2, 18-+4t^2, 6. Invisible at even corners: W, the lopsidedness.
  Goes wrong: S > 2Q (one seam much stronger) or W > Q. And the flip rule itself is cheaper with the other sign at every lopsided corner.
- **Part 2.** Guess: law 1, a few in a hundred corners wrong; law 2, ten to thirty in a hundred. Most by (+ - +) with W > Q, fewer by (- - +).
- **Part 4.** Guess: with very many kinds right angles is the lowest state whatever directions and strengths are, and I think it can be proved (energy is concave in the strengths, so lowest at full strength; full strength at all four ports needs right angles). A seam with no strength has a free angle. Held at a third of a turn about crooked seams: cost second power in (1/4+3/4 cos), guess 0.01 to 0.05 of a pair for each corner and kind.
  Doubt: from nearly no turn the ports may stick on the way.
- **Part 6.** Guess: reasoning by corners fails when the strong step is as big as the price, so for a light electron at 4 times already. The two corners become one corner with six ports. Alike everywhere: strong seam makes almost no pairs under the flip rule, so (- - +) wins there. Free sign: flip rule with the positron's sign turned over at that seam wins.
- **Part 7.** Guess: downhill all the way, the vacuum's own energy pays, some 0.5 to 1 pair for each corner and kind; nothing in the setting takes it.
- **Fairness.** Guess: over the rooms is right if the direction is the triangle's normal and the areas close (sum A n = 0). The step's law is a hole: whether corners go wrong hangs on t/g. One voxel closed on itself is not fair.

## 1. Part 1. First run of the star (star.py, output star_firsttry.txt) found a slip in my guess
Terms with both ends at the same corner c: the state "electron and positron both at c, all seams dark" is the SAME state whichever seam it came over. So the seams add as arrows before squaring, not one by one. My S (in the places where a pair is made on a seam and one end follows over the same seam) has to be W.
Right: flip rule other sign: S - 2W, not -W. (- - +) alike 2Q - W. etc. See below.
After the repair all 7 ways, stars of 1 to 4 seams, crooked directions, uneven prices, agree with the hand formula to about 1 in 1000 or better (star.txt).

### Part 1, the hand formula (proved for a net without rings; star check exact)
c a corner; seams e with pull g_e, step t_e, direction n_e outward, arrow u_e = g_e t_e n_e; all prices x equal; units of 1/x^3:
Q = sum over pairs g_e^2 g_f^2;  S = sum |u_e|^2;  W = |sum u_e|^2.
Above the flip rule with positrons alike: flip other sign S-2W; (- - +) 2Q-W alike, 2Q+S-W other; (+ - -) 3Q-W, 3Q+S-W; (+ - +) Q, Q+S-2W.
Orders: e f f e (nested) and f e e f never see the way. e f e f (crossed) does.
 - four ends, one charge at c: norm 4 g^2g^2, factor (1/De + s/Df)^2, s=ab. Gives Q/x^3 if s=-.
 - four ends, two charges at c: norm 8, s=ac. Gives 2Q/x^3 if s=-.
 - ends at the two far corners i, j: e then f or f then e: same for all ways, but +-2 u_e.u_f/... with the positron's sign. sum = (W-S)/2 alike, (S-W)/2 other.
 - both ends at c: arrow sum over seams times (1 - a c sigma): nought if a c sigma=+, -W/x^3 if a c sigma=-.
Own prices: De=xc+xe; Q=sum 16 g^2g^2/(DeDf(De+Df)); (W-S)/2 -> P=sum_{e<f} 8 u.u/(DeDf(xe+xf)); W -> 4|sum u_e/De|^2/xc.
sigma is the sign AS THE SETTING WRITES IT (pair matrix turns over with the direction, no quarter). In the author's words for ways with a plus between corners the two names may be swapped.

## 2. Part 2 (part2.py -> part2.txt), 24- and 96-voxel foams, 3151 corners
Same price at every end: law 1 14 corners wrong (0.44 %): (- - +) alike 9, (+ - +) other sign 14. Law 2 38 %.
Own price at each corner: law 1 none; law 2 36 % ((- - +) alike 34.5, (+ - -) alike 29, (+ - +) other 29; flip rule itself better with other sign 47 %).
Caution: at a light electron's own price the third order is outside its range (step/price up to 1).

## 3. Part 4, the model I use (very many kinds, N to infinity)
Port e of corner c has a unit arrow q in four dimensions; crossing = Q_e at both corners, {Q_e,Q_f}=2 q_e.q_f. Exact rewriting: four Majorana switches k_0..k_3 at each corner, port e uses sum q^m k_m, seam factor u_e = i k_e(i) k_e(j), u_e^2=1, u_e commutes with every kind's crossing B_e (kinds are then ordinary fermions, exclusion).
H = sum_kinds [price] + sum_e u_e sum_kinds B_e. N to infinity: energy per kind = min over switch states of eps(w), w_e=<u_e>, eps = lowest level of ONE kind under exclusion with all parts on seam e scaled by w_e.
PROOF: |w_e|<=1. eps is concave in w (lowest level of something linear in w). So eps(w) >= the least of eps over the corners of the box, w_e=+-1, that is exclusion with some ring signs. Right angles make all u_e commute, so all w_e=+-1 are reached together. So right angles is a lowest state for any directions, strengths, prices, any net with four ports.
Conversely: u_e=+-1 and u_f=+-1 both sharp needs [u_e,u_f]=2(q_e.q_f) k k' to vanish, so q_e.q_f=0, whenever both seams' strengths matter.
Near right angles the cost for each corner and kind is sum_{e<f} d_ef^2 b_e b_f/(2(b_e+b_f)), d=q_e.q_f, b_e = energy that seam e holds (one kind).
Slip against the rules: for about two minutes two programs of mine ran at once (p4b.py and onekind.py). Stopped onekind.py by its id once it had said enough.
### one kind (onekind.py, star of three crooked seams, exact): ports at right angles = flip rule to all 8 digits. A third of a turn about crooked seams costs sum d^2[3 g_e^2 g_f^2 - 2 s u_e.u_f]/x^3 (s=+ alike): hand 1.0237 / exact to 1.019 at x=30; 0.6808/0.6809; 1.919/1.910.
So one costly kind: right angles is lowest iff 3 g_e g_f >= 2 s t_e t_f cos(angle) for all six pairs. Law 1: t/g=0.75, 2*0.5625=1.125<3, always true (proved, same price at both ends). Law 2: can break on short seams.

## 4. Part 6, by hand first
Strong seam alone, two corners, exclusion, positrons alike: levels e(sum) with p(difference), cost 2x together whatever the step: energy 4(x-root(x^2+g^2)), NO step in it. The pair stays dear, the strong step does not help the vacuum at all.
Sign turned at that seam: e(sum) with p(turned sum), cost x-t each: 2[(x-t)-root((x-t)^2+g^2)]+2[(x+t)-root((x+t)^2+g^2)].
Difference -(2g^2/x) y^2/(1-y^2), y=t/x (small g). Corner by corner (third order) keeps only y^2. So it is short by 1/(1-y^2): price 3 parts others 2.25: y=.25,.57,.81,.98 for 1,4,13,130 times: factor 1.07,1.48,2.9,23. At twice the price y=.13,.29,.41,.49: 1.02,1.09,1.2,1.3.
### Part 4 numbers (p4b.txt): mean field on whole foams (8 and 24 voxels), from nearly no turn (0.02), every step lowers the energy
All 28 runs end with every port at right angles to its three neighbours (worst |cos| below 2e-4 and still falling), both laws, both prices, both signs. But 3 to 25 of the ring signs freeze in as they fall, so the end lies 0.0009 to 0.034 of a pair for each corner and kind above right angles with all ring signs plus.
Held at a third of a turn about crooked seams, per corner and kind, all corners held: law 1 0.18-0.29 (light), 0.09-0.15 (twice); law 2 0.20-0.23, 0.07-0.08.
### How many kinds are very many (hand)
Order 1/x^3: one kind 3 g^4 d^2 for a pair of ports; two different kinds have no exclusion between them, 4 g^4 for each ordered couple. So for each kind (4N-1) d^2 g^4/x^3, against d^2 g^2/x for N to infinity (b=4g^2/x). They meet at N about x^2/(4 g^2): 2 at x=3, 9 at x=6.
### Longest wave (hand, proved)
Wave root(room) at rest: step gives exactly the price; pair gives sum over seams (A/2) n / root(room) = 0 since the triangles round a corner close (checked: 1e-16) and stand square to their seams. So level nought at rest, exact, for any law of the step. First order in k: only the mean over the box counts, sum A L n n = volume*1 (checked 0.500,0.500,0.500 of the volume). So the same speed in every direction and in every such foam, whatever the step's law.
The step only comes in at k^2. Law 2 is A/L over the rooms: that is exactly the finite-volume Laplacian (sum A L n n again), the same in all directions on every foam. Law 1 is A, sum A L^2 n n, even only on average.

### Part 6, exact (p6b.py: two centre corners with four ports each, six outer corners, at most 3 pairs at a time; flip rule checked against all pairs: 1 % of the level off)
strong step 1,4,13,130 times (its pull 1), price what the steps give back. Above the flip rule with positrons alike:
 (- - +) alike +0.58 +0.37 +0.19 +0.07;  (+ - -) alike +0.76 +0.50 +0.28 +0.14;  (+ - +) alike +0.28 +0.20 +0.17 +0.17; (+ - +) strong seam turned +0.28 +0.15 +0.02 -0.06; flip rule, strong seam turned +0.006 -0.061 -0.179 -0.296.
 twice the price: (- - +) alike +0.115 +0.043 -0.0004 -0.0030; flip turned +0.0004 -0.009 -0.013 -0.003.
By hand, third order, the light price: (- - +) alike +0.89 +0.23 -0.04 -0.02: WRONG SIGN at 13 and 130. So third order cries wolf at strong seams of a light electron.
### Part 2 again, exact star of a corner and its four neighbours (p2b.py)
Only the corner's own way changed, neighbours neutral. 40 corners by lot from the four 96-voxel foams, law 2. Lower than the flip rule alike:
 light price: (- - +) alike 12 exact / 15 by hand; (+ - -) alike 8/14; (+ - +) other 10/14; flip rule other 12/18. Twice the price: 14/15, 13/14, 14/14, 14/18.
Law 1, light price, the 12 most lopsided corners: none, exact or by hand. Even the flip rule with the other sign is dearer there.
The wins are small: 0.003 to 0.03 of a pair.
(Slip: in this star the strong seam's far corner has no ports of its own. p2c.py puts them back.)
### Correction to section 3: frozen ring signs cost 0.0009 to 0.039; third of a turn law 2 light 0.14 to 0.23, twice 0.05 to 0.08.
### Part 7 ledger (p4b.txt), per corner and kind, positrons alike, 8 and 24 voxels
law 1, light: start -0.42..-0.47, end -1.43..-1.59. Pair part gives 1.59..1.79, step part 0.32..0.43; ends that now stand there keep 0.90..1.06; let go 1.01..1.14 (1790-2020 J).
law 1, twice: let go 0.53..0.59. law 2, light: let go 0.76..0.84, kept in ends 1.4..1.9. law 2, twice: 0.30..0.36.
### p2c.py (stopped by me after 10 corners, no summary line): corners wrong by hand, law 2, light price, exact on two corners and six outer ones, at most 3 pairs
(- - +) alike at this corner only: lower at 6 of 10 (-0.003..-0.020). At both ends of its strongest seam: lower at 8 of 10 (-0.015..-0.074). (+ - +), positrons turned at the strong seam: lower at 10 of 10 (-0.02..-0.17). FLIP RULE with the strong seam turned: lower at 10 of 10 (-0.03..-0.33), and the lowest of these four at 9 of 10 (not at evened_96_1 corner 243: -0.058 against (- - +) -0.065).
### one costly kind and right angles, uneven prices: law 1 7 of 626 corners have a pair of ports that would gain by leaving right angles (third order, own prices), law 2 114 of 626. My proof for law 1 was for equal prices only.
Slip: queue2..4 (p2c.py, extra.py) were started without OMP_NUM_THREADS=1, so some BLAS calls used more threads for about 15 minutes. Stopped, extra.py restarted with one thread.
### Whole foams, flip rule exact, light price, law 2, ring signs plus: turn the positron's sign at ONE seam (extra_d.py)
seams 8 or more times as strong as their neighbours: gains at 15 of 32; 20 times or more: 8 of 12, best -0.40. Seams 2 to 4 times: 3 of 102. So the trees of p6b and p2c (always a gain) overstate it: they have no closed rings. The electron at rest stays at cost nought exactly (proved: the wave root(room) feels neither pair nor the positron's sign); the positron's least cost goes to 0.016-0.043 of a pair.
### Ring signs frozen in on the way (section 3): fell_8_2, least cost of an end 0.71 (law 1), 0.62 (law 2) in place of 0. So no light electron there.
### Held about own seams but each port free to pick its angle (small-angle formula, fell_24_1): 0.211 (law 1), 0.177 (law 2) against 0.280, 0.275 at a third. No corner of 158 gets to right angles that way (six conditions, four angles).
### Rings of three 0.10-0.14 for each corner, of four 0.18-0.30: left out of every "per corner" number here.
## Not done
Part 3 and 5 as such. Rivals on whole foams with closed rings (only trees). At most 3 pairs at a time in p6b/p2c. p2c at twice the price. One-voxel foams (none given). Proof that ports never stick short of right angles (28 runs only).
Sun Dec 27 17:29:13 UTC 2026
