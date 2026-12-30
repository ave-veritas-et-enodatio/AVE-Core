# WORK.md, reader 'hand' (parts 1, 6, fairness, by-hand side of 4)

## Guess, written before any machine sum. Sun Dec 27 03:26:10 UTC 2026
(Only thinking by hand so far, nothing run except version numbers of numpy.)

1. Places from rest: quaternions. U_n = 120 deg about a tetrahedral n is a Hurwitz unit (1 +- i +- j +- k)/2.
   Forward/back alternate, so even places are products U_a U_b^-1 = half turns: the 8 units +-1,+-i,+-j,+-k;
   odd places the 8 units U_a * those. 16 places in all, not 24. 
   |cos(theta/2)| = |1 - N/2|, N = lit seams at the corner (if the corner was at rest with all dark).
   The sign tau of it is one extra bit per corner that the seams do not know.
2. Sort operator R = body moved on by one full turn (g -> -g) = crossing word a b a b at the corner. 
   T = 0: kept for good at each corner. T > 0: the cost holds tau, R flips tau, so R is lost at first power of T.
3. Kept for good at T > 0: at one corner nothing. For a closed piece with an even number of seams everywhere:
   "flip ALL seams, leave all bodies as they are" (G). It says nothing about the sort of any corner.
4. Which sort is lower: guess the one that is home only after two turns (R = -1), from the word a b a b at 4th power (1/x^3).
   Guess for the size at x = 3: 0.05 to 0.3 of the pair strength per corner; at x = 6 about 10 times less.
5. At rest = even superposition of the two sorts, not a mixture; but as long as T = 0 nothing in the model can tell the two.
   Energy: guess the model itself has nothing light enough to carry it off, unless ring signs are cheap.
6. Smallest T: golden rule for age of universe ~ 1e-25 J; for swaps each few beats ~ 1e2 J (that is, as big as the 
   gain itself, so it fails). Slow entry: much smaller, ~1e-40 J if the entry itself were to last the age, but for an entry of few beats also ~1e2 J.
7. Trade through an empty corner: bare it counts R of that corner exactly, as an operator; so mean count = 1 - 2*(share), 
   weaker than one with T; slow and far apart exactly -1 or +1 until the vacuum itself changes.
8. Fairness: guess a new corner does take something along: total sign of a full turn of the region (product of R's), 
   and a swap edge -> three-sided wall makes 3 corners out of 2, so "all three right" out of "two right" is forbidden if that product is kept.

## By hand, before the machine (same sitting, after the guess)
Quaternions: U_n = exp(-i 60deg n.sigma) = (1 + s1 i + s2 j + s3 k)/2, (s1,s2,s3) = sign pattern of n, product +1 at one kind of corner, -1 at its mirror.
Scalar part of U_a U_b^-1 = cos^2(phi/2) + (n_a.n_b) sin^2(phi/2) = 1/4 - (1/3)(3/4) = 0. So half turn, and only at phi = 120 (or 240) for regular tetrahedra. 
(half turn)^2 = -1 => word a b a b = full turn = R. Crossing twice the same seam = 1. So C_a^2 = 1, C_a C_b = R C_b C_a, R central: group of order 32.
Trade by an empty corner v, legs a, b, d: word (b d a)(b d a) = three exchanges of unlike letters = R^3 = R. On-site factors all +1. => trade = R_v as an OPERATOR.
Two rings sharing a path with branch corners v, w: L_c L_c' = R_v R_w L_c' L_c. => all ring signs definite only if R_v = R_w for every two corners joined by three separate ways.
Two electrons trading along one ring: (one alone round it) times R of the corner where the second one stood.
Fourth power of the flicker, word a b a b at corner v (a, b different seams):
  two pairs: electron+electron at v: Tr(MaMa'..)=2 minus 4 = -2; positron+positron -2; one of each -4 -4; sum -12 per ordered pair, times R; energies 2x,4x,2x
  pair, step, step, gone: 2 * t_e t_p * (-2 n_a.n_b) = (4/3) t_e t_p per ordered pair, times R; energies 2x,2x,2x
  12 ordered pairs: E(R) = + 9 R/x^3 - 2 t_e t_p R/x^3.  => R = -1 lower by (18 - 4 t_e t_p)/x^3 as long as t_e t_p < 4.5
  t = 0.75: 15.75/x^3 (positron steps with the electron's sign) or 20.25/x^3 (the other sign): x=3: 0.583 / 0.750, x=6: 0.0729 / 0.0938 (lowest power only)
  The minus that decides is the -4-4 and the -2-2, i.e. the minus PUT IN for unlike ends at one corner.

## Machine so far (Sun Dec 27 03:35:17 UTC 2026)
places.out: hand part 1 confirmed exactly (32 states, 16 places, abab = R, trade word = R on all 32, only the identity and G keep the cost).
star.out: E(+1)-E(-1), one corner with four neighbours, x=3: 0.3445 (te tp>0) / 0.4151 (te tp<0); x=6: 0.0622 / 0.0779; x=20 times x^3: 15.51 / 19.88 against hand 15.75 / 20.25: hand sum right, but at x=3 the lowest power is 1.7-1.8 times too big.
 With a PLUS put in for unlike ends at one corner the other sort (R=+1) wins: -0.396 / -0.326 at x=3. So the winner copies the sign put in at the corner.
right_world: E(R=-1) on the star = free exclusion particles to 6 digits (-2.541212).
diamond.out (64 corners, one-particle sums): lowest electron+positron 2.17 / 2.89 at x=3, 7.63 / 7.75 at x=6; one seam's ring signs turned 0.053 / 0.253 at x=3, 0.0006 / 0.0105 at x=6.

## Results, written Sun Dec 27 03:46:23 UTC 2026
### Proved by hand (and checked exactly by places.py, extra.py, keepers.py)
- 16 places: 8 even = +-1, six half turns; 8 odd = four at 120, four at 240 deg. 32 (lit pattern, place) states. cos(theta/2) = tau (1 - N/2) = tau (sum Z_a)/4.
- R = full turn = crossings a b a b. T=0: [H,R_v]=0 for each v. Cost: odd part flips R at first power; <cos>=0, <cos^2>=1/4 in any state with definite sort and ring signs, so |V_odd|^2 = T^2/16 (linear).
- Kept for good at T>0 among everything acting on bodies and seams: only G = "all seams flipped, bodies left" (needs four, i.e. an even number, of seams at every corner). At one corner nothing.
  Reason: what commutes with every crossing is a right multiplication (32 of them per corner); keeping the cost needs place kept; that leaves none or all four seams at a corner, hence at every corner of a joined piece.
  keepers.out: gap ratio 0.59-0.61 in each half (0.600 = nothing hidden), 0.42 without splitting by G. At T=0 37.4% of gaps are nil = every mixed world doubled exactly (hand: 6/8*1/2 = 37.5%).
- Meaning of G: sign for running over all seams once; its two values differ by ONE seam's ring signs turned. So the number of turned seams, even or odd, stays (counting the one a cost-made wrong corner brings). Does not tell sorts.
- All ring signs definite => all corners joined by three separate ways have one and the same sort.
- Trade by an empty corner = R_v as operator; two along a ring = one alone times R(second's corner). Quick trade counts <R_v> = -(1-2 share). Any state with a sharp place has <R>=0: no count at all, the place keeps the record.
- Limit for linear cost if n wrong corners cost at least n D at T=0: share/(1-share) <= (T/D)^2. (that premise not proved)
- Sharp place => P(right)=1/2 exactly; four dark seams in a settled world: ring signs of 3 new passes right with 1/8; together 1/16.
- Two half-turn places superposed evenly is R=+1 or -1 already: "at rest" is not defined with two lit seams (6 of 8 even patterns).
- Product rule: strings tied only to other bodies => product of all R = +1, kept even at T>0; swap edge -> three-sided wall (2 -> 3 corners) then never gives three right out of two right; and the sheet's cost cannot even be written then (it is odd under the common full turn).
  Euler, four seams per corner: walls = corners + cells, so corners+walls+cells is even: the missing sign would fit on the new wall (suggestion only).
- Lowest power: price of wrong sort (18 - 4 te tp)/x^3.
### Computed
- star, tree, diamond, springy as above; tree.out: with one neighbour dressed the price at x=3 is 0.323 (at most 8 ends; still rising ~0.01) / 0.408; so 0.29-0.33 / 0.39-0.42 before rings; rings add by hand ~0.02 / ~0.11.
- springy.out: <R> on the star stays negative for all T 0.01..10, both costs, both signs, both x.
- settle.out, rings_age.out: numbers of part 6.
### Estimated
- z^2 (overlap of the flicker round the two sorts) 0.5..1; carriers spread over width D (best case); slow-entry power p = 4 (corner) or 2 (rings); that slow far trades stay exactly -1 is argued (gap + only +-1 possible), not proved.
### Slips and failures
- My first double star in right_world had seams listed with the wrong half of the net first; for te tp>0 (eta=-1) that gives wrong numbers (-4.4887 instead of -4.4166). Found by the x=20 comparison, put right in check_eta3.py. Diamond sums were not touched (all seams listed from one half).
- star.py header was first written with a wrong import, replaced before any run. tree.py with 8 ends: 3.6 million states, memory not measured, may have been near or above 4 GB. springy.py ran past two minutes and finished in the background.
- Diamond: 64 corners only, x=6 search for best ring signs did not end in the same place from each start; pair gaps there are of that size only.
- p=1 half-crossing formula from memory; checked at both ends (1/2 for a jump, 1/(4L^2) for slow).
- Quarter-cycle rule (1) plays no role in anything here (no odd rings in any energy sum); keepers.py used random matrices.
- Guess 5 "at each few beats T ~ 1e2 J": came out 390-570 J; guess for slow entry 1e-40 J: 3e-41 to 4e-34 J.
