# WORK, blind second reader (hand), parts 1, 5, 6, 7 and fairness

## GUESS, written Sun Dec 27 16:07:40 UTC 2026, before any sum on disk
Read so far: QUESTION.md, FLIP_RULE_SETTING.md, FLIP_CHECK.md. Nothing else. No answer of the asker seen.

- Which pairs each way allows (from the signs): second sign minus = closed only; second sign plus = open only. So the
  flip rule (- - -) never feels O, and full sharers (+ + .) never feel C. (+ - .) and (- + .): the two orders cancel for two pairs on two seams.
- Part 1: costly electron, order 1/x^3. Guess: flip rule +7/x^3, full sharers (+ + +) about -7/x^3 at O = 0. Level at O about 7 to 8 times x for C = 0
  (a quadratic). C = O: sharers always lower, whatever the size. Number of kinds: no matter. Any number of seams, angles drop out.
  Four-sided walls enter at the same order 1/x^3 with a sign that can be tuned; I guess they shift the factor by 10 to 30 percent. Six-sided walls 1/x^5.
- Part 5: same statement both ways: flip for every direction <=> never two alike in any direction. Three axes not in a plane are enough.
  Does not say anything on two corners (first sign) or on an electron with a positron.
- Part 6: two inner states, number always even; one is not enough since numbers commute. Four alike ports: the box itself turns like a half unit (quaternions),
  mirror needs four states. Permutation tables: never minus on a definite state; with extra states (guess 4, or 8 with alike ports) only in an odd mixture.
- Part 7: a price is lent and given back, not a rule. Known magnetism has the wrong sign (open is cheaper for like charges at one place). Exchange energy presupposes the rule.
- Fairness: O alone fines only the sharers. Yes, it puts in half of the rule (one corner), not the other half (two corners).
  Rivals with second sign plus should have had open pairs: (+ + +), (+ + -), (- + +), (- + -). One open pair at a time drops two pairs on one seam (needs two open pairs at once).

## HAND WORK, part 1 (16:08Z on)
Which pairs a way allows: two ends of one charge at one corner are made by e_u, e_d with e_u e_d = b e_d e_u (b = second sign).
W_ac e_a e_c keeps only the part of W with W_ca = b W_ac. b = -1: one state (closed). b = +1: three states (open).
So O is never felt by b = -, C is never felt by b = +.
Pair on a seam: 2 orders of the ends, each |M|^2 = 2 -> 4 a seam; E2 = -2/x a seam.
Two pairs on two seams of one corner. 4 cases for who stands at the shared corner: ee, pp (alike), ep, pe (unlike). Two orders of time.
Sign between the two orders: alike ab, unlike c a' (a' = electron with positron at two corners, a'=a).
Size: alike, both orders add: 4*2 = 8 closed, 4*6 = 24 open (sum 32 = 2*16). Unlike: 16 if add, 0 if not.
Subtraction (size consistency): +4/x^3 a pair of seams. Same seam twice: +2/x^3 - 1/x^3 (ep on ep) - 2*N/(4x^2(4x+2u)), N = 4 closed, 12 open.
Four seams a corner (6 pairs of seams, 2 seams a corner):
  flip  E = 14/x^3 - [24/(4x+C) + 2/(2x+C)]/x^2      (C=0: 7/x^3, the number in FLIP_CHECK)
  share E = 14/x^3 - 3[24/(4x+O) + 2/(2x+O)]/x^2     (O=0: -7/x^3)
  steps: -8t^2/x^3 for both (+++ and ---), same with either sign of the positron's step.
Level at C=0: 7 = 72/(4+y) + 6/(2+y), y=O/x: 7y^2-36y-112=0, y=(18+sqrt(1108))/7=7.3266.
z seams: 4(z-1)/(4x+C)+1/(2x+C) = 3[4(z-1)/(4x+O)+1/(2x+O)].
C=O: right side is three times the left, so sharers lower for every finite C=O; both -> 14/x^3 without end.
(+ + -): 26 - 72/(4+y) - 6/(2+y). (- + -): 14 + 12 - ... no: like blocked, only same seam: 14 - 6/(2+y): 11 at O=0. (- + +): +12.
PROGRAM pt.py (any small net, any way, Rayleigh-Schroedinger to any order): t1.py: 1,2,3 seams, all eight ways, C=.7,O=2.3: hand formula = program to 6 digits, 24 of 24.
t3.py: step terms same for flip and +++; independent of C, O.  (+ + -): other: 12t^2 or 4t^2 per corner of four.
t2.py: four-ring: size |2+4t^2| or |2-4t^2| by the positron's step sign, for all ways; independent of O and C. 
SLIP (handling): I stopped my own slow program t4.py by its process id, but looked the id up with a name pattern. One match only, and it was mine
(its own end notice came, code 143). Ids noted at the start from here on.
ring.py: leading term of a ring (every seam used once). By hand: each corner of the ring is touched twice, first an end comes, then the same end goes.
So no corner ever holds two ends: leading ring term knows neither C, O, nor the 2nd and 3rd sign. Only the first sign and the positron's step sign.
Agrees with pt.py for 3, 4, 5 sides. Hexagon t=.75: flip 11.23, sharers 4.27 (best positron sign each), over x^5.

## HAND WORK, part 5
c_u, c_d make an end at one corner, half unit up or down. Another direction: c_n = a c_u + b c_d, c_-n = -b* c_u + a* c_d.
{c_n,c_-n} = (|a|^2-|b|^2){c_u,c_d} - 2 a b* c_u^2 + 2 a* b c_d^2.
Flip rule along up: {c_u,c_d}=0. Along x (a=b): c_u^2 = c_d^2. Along y (b = i a): c_u^2 = -c_d^2. Both: c_u^2 = c_d^2 = 0. So c_n^2 = 0 for all n. PROVED.
Other way: c_n^2 = 0 for all n: up, down, and one more direction give {c_u,c_d}=0; then flip in every direction. PROVED.
In words: the open pairs are a three-part arrow. The flip rule along n wipes out the part of the arrow along n. Three axes not in one plane wipe out all.
One axis only, or two: leaves an open pair. (Flip along one axis only allows two alike.)
Assumes: a turned end is a sum of up and down; and the two ends carry no other mark (which seam, which kind).
Does not say: two corners (first sign): hard-core sharers with + at two corners obey "never two alike" too. Nor electron with positron. Nor what a closed pair costs.
And "O without end" gives never two alike, but in a (+ + .) vacuum it leaves NO pair at all at a corner (closed is shut out by its sign): not the flip rule.

## HAND WORK, part 6
Inside: crossing i->j acts by U(ij). Lone electron round i->j->k->i: U(ki)U(jk)U(ij) = r. Trade, same three crossings, other order: U(jk)U(ki)U(ij) = -r.
Hence U(jk)U(ki) = - U(ki)U(jk). One state inside: numbers, r = -r, impossible. det: (-1)^d = 1, d even. Two is enough: U(ij)=g_j g_i, the three half turns.
(A box of one state that counts -1 per crossing gives -1 for the trade AND for the lone round: that's a ring sign, no exchange.)
Four ports, two states: g1g2g3g4 = G = +-1. U(13) = G U(24) etc: crossing 1->3 and 2->4 is the same turn. G = handedness.
Alike ports (12 turns of the corner): two half turns of the corner, (12)(34) and (13)(24), commute as swaps; inside they anticommute. So a full turn counts -1: the box is a half unit.
With minus signs put on the ports the box may stay idle, then the four port states of the electron carry it. One of the two must.
Mirror (24 swaps): G changes sign under a swap; no choice of port signs that keeps the group law; two boxes of either hand, four states.
Table of noughts and ones, one-to-one: a definite state goes to a definite state: weight 0 or 1, never -1. Minus only on a mixture with weights of both signs.
Least size: commutator must have -1 as a value: 2 states commute, 3 states: commutators are 3-cycles, no; 4 states yes (turns and flips of a square); if all crossings alike without outside phases: eight (quaternion units).

## RESULTS (Sun Dec 27 16:25:24 UTC 2026)
HONEST NOTE ON THE GUESS: before writing it I had already gone through the leading sum of part 1 in my head (7.33 at C=0). So "7 to 8" there is no real guess. The rest was guessed.
Part 1: level.py, star_ed.out, cube.py. Exact stars (step .75, C=0): 2 seams 5.772 by hand; 5.772, 5.773, 5.777, 5.787 at price 40, 20, 10, 6 (positron sign +),
 6.013 at price 3 (sign -). 3 seams 6.472 by hand; 6.474, 6.479, 6.501, 6.555, 6.847 at 40, 20, 10, 6, 3. C = x at 40: 9.015 / 9.0155 and 9.690 / 9.688.
 (stars: at most 2 alike at a corner, at most 4 / 3 pairs at once)
 Cube (8 corners, 6 squares), fourth order: hand = program, 14 of 14 that ran (stopped at 110 s, two of 16 missing).
 Four seams O/x at C=0: 7.3266; C/x = 1/3, 1, 2, 5: 8.377, 10.445, 13.505, 22.585. About 7.3x + 3C.
 Walls of four: flip -(2+4t^2)w4, sharers -(2+4t^2)w4 with their own best positron sign, -|2-4t^2| w4 with the flip rule's sign. Tied: Kelvin w4=1/2, t=.75: 4.861.
 Same seam twice needs TWO open pairs at once: left out: 6.286 in place of 7.327.
 Ring of five (t=.75, regular): flip 6.78, sharers 2.32, over x^4 (positron sign +; nothing with -). Six: 11.23 and 4.27 over x^5.
 Kinds: for fixed ring signs H = sum of the kinds, so the level point is the same at any price, if C and O act within a kind. If between kinds too: same extra in both at order 1/x^3.
Free check (freeb.py, bound.py), net of four ports: flip C=0: -1.2901 (price 3; the number known from FLIP_CHECK), -0.6572 (price 6).
 Sharers C=O=0: no floor below price 3.78 (ring signs plus). Price 6: -0.7313.
 Strict bound for sharers (trial state, mean of O by hand 6 O nu^2, cost O for each pair, any number at a corner): C=O=0.1: <= -2.351 at 3, <= -0.7304 at 6.
 Level at C=0 not below O = 6.8 (price 3), 14.0 (price 6). By the formula 22 and 44; price 3, C=6: 40.5.
Part 6: p56.py: two states do all 24 trades, both hands; follows 12 even swaps, none of the 12 odd; table: 2, 3 states nothing, 4 states part of size 2; 48 ways for four ports, none with all crossings alike.
Leftover-turning price J S(S+1): O = J/2, C = -3J/2; mean over the four states nought. C=0 with O>0 needs P=3J/2 on top. Level near J=1.15x (rough, 4x+2C small).

## PRINT
quant-ph/0612116: Ramberg and Snow beta^2/2 < 1.7e-26, VIP 4.5e-28. arts.units.it/handle/11368/3054519: 4.7e-29.
physics/0304067: "there is no real force due to Fermi/Bose symmetries". gja/qp/qp9.pdf (Edinburgh): "Hence there is no triplet for the ground state."
amowiki Energy_Levels_of_Helium: "it can be written in the same form as a ferromagnetic spin-spin interaction"; "is much larger than a magnetic effect such as the fine structure splitting"
cond-mat/0302460 (Levin, Wen): t_il t_ki t_ij = e^{i theta} t_ij t_ki t_il, any three neighbours of a corner.
cond-mat/0209676: "Since the orbital wave function is symmetric, the spin wave function has to be symmetric." and 1/2 U2 [S(S+1)-2n].
cond-mat/0207042: "in the absence of explicit spin-dependent forces one of the ground states" is fully polarized. cond-mat/0209529 the same for two sorts.
en.wikipedia.org/wiki/Stability_of_matter: "stability of matter is a consequence of the Pauli exclusion principle."
NOT found in print: the sign of the magnetic contact term (pages lost their formulas); from what I know only.
NOT DONE: Kelvin's foam for the light electron, five-sided foams, a proof beyond the leading order that C=O always favours sharers.
