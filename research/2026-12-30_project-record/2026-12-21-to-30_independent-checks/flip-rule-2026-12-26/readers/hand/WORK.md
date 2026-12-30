# WORK, second reader "hand" (question 157). Units: pair strength = 1

## 0. Guess, written before any code was run (2026-12-26)
Honest note: the leading-order algebra was already done on paper (in my head) when this file was opened; no number
had been computed by machine. So there are two layers.
* First instinct, before the algebra: b must be -1; a and c free, so four ways left. Exclusion (- - -) lowest, at 1/x^3
  (pair, two more moves, pair gone = four moves, three denominators). I expected a term t^2 whose sign is
  (positron step sign) x (c): electron and positron change places along ONE seam. So I expected a function of t.
* After the algebra: that t^2 term dies because the four n add to nought; the difference on a net without rings of
  four is a pure number, 6/x^3 (next way), 12/x^3, 18/x^3 per corner, no t, no angles; t enters only by rings of four.
* Guess on fairness: the comparison is between laws, not states; I expect the outcome to depend on what is held equal.

## 1. Notation
s(m,k)=+-1: sign for ends m,k trading places. a = different corners, b = same charge same corner, c = e and p same corner,
d = e and p at different corners. eta = positron step sign relative to the electron's. w = ring sign (product of seam signs u).
A = a*b, C = c*d (with d=a this is c*a). S(n) = n.sigma i sigma_y. H = x*(ends) + sum over seams u*(t steps + pair terms).
Where the question is silent I take d = a. Then (a,b,c) -> (A,C).

## 2. Part 1 (proofs)
1. b. Turn the spin frame: e' = cos e_up + sin e_dn. (e')^2 = sin cos (1+b) e_up e_dn. Must be 0 -> b=-1. Same for positrons.
2. c and the sign at different corners must be the same for all four spin pairings, else the turned ends do not obey the
   same table (t4 (i): of 64 tables for two spin pairs only 2 survive a turn: b=-1 twice, cross sign uniform + or -).
   So c=+ and c=- are both allowed, a=+ and a=- too. Four ways: (+-,-,+-).
3. Two positrons as two electrons: pair-makers on two seams with no common corner trade with sign a_e*a_p*d^2 = a_e*a_p.
   They must commute (else far parts of the vacuum are not independent) -> a_p = a_e. Forced, not assumed.
4. d is no choice of its own: p -> p*(-1)^(number of electrons), and state -> (-1)^(N(N-1)/2), N = number of electrons,
   maps (c,d) -> (-c,-d) exactly at fixed charge. Only C=c*d counts. BUT the name "c" then needs d fixed; the question does not say.
5. Nothing else can be turned away. Closed tours of moves, all without a ring sign: three-seam swap of two electrons = a;
   make pair 1, make pair 2 at the same corner (e of one, p of other), undo 1, undo 2 = C; e0p1 -> p steps on -> e steps on -> gone
   = eta * 2 t^2 n.n' (not 0 for all pairs since the four n add to 0). So a, C, eta are three independent facts: 4 ways x 2.
   t4 (ii): full spectra (924 levels) of a 3-chain and 3-ring for 16 choices (a,c,d,eta): exactly 8 classes, pairs (c,d)~(-c,-d).
   On nets with only even rings: eta -> -eta is the same as "pair matrix does not turn over with the direction" (signs on every other corner).
6. Missing from the list: (i) phases instead of signs for e/p at one corner, (ii) c may differ from corner to corner, (iii) "at most one
   electron and one positron at a corner" / "one end only": isotropic, and b (or b and c) has no meaning, (iv) two alike allowed (true bosons, b=+).
   a may NOT differ from corner to corner if all ring signs are to be fixed together: two rings that part at corners i and j
   trade with sign a_i*a_j. t5 (C), K5 by Pauli algebra: uniform -> 0 non-commuting pairs, mixed -> 1 or 2.

## 3. Costly electron (hand, one state per ring-sign sector, plain 4th order)
E2 = -2/x per seam = -4/x per corner, same for all. No rings of 3 -> no 1/x^2 term (with rings of 3 it is there, but the same for all ways: one pair only).
E4 = -|step.up|^2/(2x)^3 - (|up.up|^2 - 2|up|^4)/(16x^3).
* two pairs on seams that share a corner: made in either order; amplitudes add if the makers commute, cancel if not.
  ee or pp at the corner: sign A. ep: sign C. Per pair of seams (6 at a corner) cost (4 - [A=+] - 2[C=+])/x^3 : 1,2,3,4.
* same pair of seam twice: 1/x^3 per corner for b=-1 (for b=+: 2 - sum_4(2 n_z^2-1)^2/4, depends on the axis: the anisotropy).
* one pair and one step, ends two seams apart: -(t^2/2) sum(1 - eta m.m') over ordered seam pairs = -(6+2 eta) t^2/x^3, uses only sum n = 0.
* e and p step onto one corner: amplitude t(-1+eta C) S(sum n) = 0. (Free piece with sum n != 0: -(t^2/4)|sum n|^2 (1-eta C)^2.)
* ring of four, sides m0..m3: -w (t^2 G1 + a T)/x^3, G1 = -1/2 sum_r (m_{r+1}+eta m_r).(m_{r+2}+eta m_{r+3}), T = tr(N0 N3 N2 N1), N=m.sigma.
  Square: G1 = 4 eta, T = -2. Ring sign settles: -|4 eta t^2 - 2a|/x^3 per square.
Result, x^3*(E + 4/x) per corner, q squares per corner (no-ring net q=0, Kelvin q=1/2, square net q=1):
  (- - -)  7  - (6+2eta)t^2 - q|4 eta t^2 + 2|
  (+ - +) 13  - (6+2eta)t^2 - q|4 eta t^2 - 2|
  (- - +) 19  - (6+2eta)t^2 - q|4 eta t^2 + 2|
  (+ - -) 25  - (6+2eta)t^2 - q|4 eta t^2 - 2|
Next way above (- - -): 6 + eta*q*min(8t^2,4). Kelvin: 6 + eta*min(4t^2,2); at t=.75: 8 (eta=+), 4 (eta=-).
Order holds on every net with sum n=0, no rings of 2,3, each pair of seams in at most one ring of four: the ring gain differs by
<= 2|T| <= 4 per ring, the pair cost by 1 per seam pair = 4 per ring. So (- - -) is lowest or level (exact statement at order 1/x^3).
b=+ ways (diamond): (+ + +) 7.30..7.89 by frame, still above 7.

## 4. Codes (python3 file.py, OPENBLAS_NUM_THREADS=2; each < 5 min) and what they gave
lib.py algebra for any sign table, nets. t1 nets: diamond, Kelvin (6 corners/cell, straight seams, 90 and 120 degrees), square.
t2 4th-order sum on closed nets, all ways, both eta, w=+-: equals section 3 to 3e-9. Free fermions, exact: 2.49979 vs 2.5, 0.37496 vs 0.375 ...
t6 same formula, 8 corners, random directions, up to 36 rings of 4, 128 cases: 4e-12.
t4 (iii) exact lowest level (12870 states) of a crooked 4-ring, all eight ways: agrees to 0.005 in E4 (table t4.out).
t3 6th order on diamond by linked clusters (fermion check: -18.132 vs -18.128 extrapolated). x^5 coefficient, eta=+:
  (---) -29+64t^2-36t^4, (+-+) -98+136.5t^2-36t^4, (--+) -215+185.5t^2-36t^4, (+--) -368+235t^2-36t^4,
  hexagons: -|5/9 +a*(56/3) t^2 - 12 t^4| ; eta=-: t3.out. There t enters the difference on a net without rings of four.
  At x=3 the 6th order is as big as the 4th for (- - +): the series says nothing safe about x=3.
t5 (A) cost of ONE electron: M = x - 4t + m1/x on diamond and on Kelvin with w=+ : m1 = 0 for a=-, 4 for a=+ (band bottom). t8: exact check on a 4-ring (0.7783/0.7782, 1.2222/1.2218).
t5 (B) c turned at single corners: +12 per turned corner and +1 per seam between unlike corners (a magnet in a field).
t7 range of the b=+ anisotropy. t9 one end per corner: 28 -(6+2eta)t^2 - q|4 eta t^2 - 2a|, so a tie without rings of four.

## 5. Is the comparison fair?
* The ways are different laws (or sectors that no move joins). "Lowest" is a statement in mathematics with the empty state as common zero.
  A constant per corner that depends on the way is allowed and cannot be seen from inside.
* "Everything else alike" is not innocent. At equal bare price x (- - -) wins by 6/x^3 (needs x*t >> 1 for what follows). At equal REAL cost of an electron (bottom of its band,
  the thing one can measure) E = -4/M' + (K-4 m1)/M'^3 : (- - -) 7, (+ - +) 13-16 = -3. The order turns round, by 10/M'^3 (diamond, any t>0, eta either).
  At equal cost averaged over the band m1 = 2 for all and nothing changes. So the winner depends on what is held equal, at the very order where the ways differ.
* C (e with p at one corner) is a corner's own matter, so a law with a switch per corner makes that comparison fair: all C=+ is lowest, 12 per wrong corner.
* a belongs to the net as a whole. Fair only if corners are born and die, or if one larger law holds both with equal bare numbers. That is an assumption.

## 6. How the guess did
b, the power, 6/12/18 and "no t, no angles" right. First instinct (a t^2 term from e and p changing places on one seam) wrong: sum n = 0 kills it.
Fairness guess right and stronger than expected: the order really turns.
