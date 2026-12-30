# WORK, blind reader "onekind"
Started (date -u): Sun Dec 27 03:26:18 UTC 2026

## 0. Model as I read it (by hand, before any sum)
- Directions regular tetrahedron, turns 120 deg: u_a = exp(-i pi/3 n_a.sigma) are Hurwitz unit quaternions. Even corner -> u_a g, odd corner -> u_a^-1 g.
  All four u_a lie in one coset w Q8 of 2T, so even corners sit in Q8 (8 places: angle 0, 360, and 180 six times),
  odd corners in w Q8 (8 places: 120 four times, 240 four times). 16 places in all. For a given lit pattern p only +-g(p) are reached.
- cost law A T(1-cos)/2 : 0,1/4,1/2,3/4,1 of T ; law B T(th/360)^2 : 0,1/9,1/4,4/9,1 of T, at th=0,120,180,240,360.
- centre flip C_v: g_v -> -g_v. C=+1 home after one turn = "wrong" sort (crossings at the corner commute); C=-1 home after two = "right" (they anticommute).
- T=0 conserved: C_v at each corner, and one sign per independent ring (lit ring toggled + right multiplication of bodies). T>0: only the
  toggle of ALL seams with bodies untouched stays.
- Convention (1) [+i with the charge flow one way, -i the other] + n.sigma i sigma_y n from e to p makes the all-right T=0 net = ordinary free fermions
  with real hops in a Z2 background of ring signs, so its energy is a Dirac-sea sum. Good check for the program.
- "sp" = relative sign of positron step in that fermion language (+1 same, -1 opposite). Both to be computed.

## 1. GUESS before any machine sum (Sun Dec 27 03:26:18 UTC 2026)
- P2: at T=0 all-right is lowest (degenerate with all-wrong on the two-corner piece, since K_e commute there in both).
  one wrong corner costs D ~ 0.1-0.3 at x=3, ~ 0.02-0.05 at x=6. Share of wrong sort grows like (T/D)^2, a quarter near T ~ 1-2 D, one half as T->infinity.
  Rings give way first (their sign costs less than a corner's sort). No jump, a smooth going over on small pieces. Law B about the same, a bit later/earlier < factor 1.5.
  Number of ends let in: changes D by tens of percent at x=3, few percent at x=6.
- P4: trade bare at a corner = <C_v> = -(1-2 share): from -1 to 0, never plus. Round a wall: trade = - (one alone) at T=0, both shrink; no plus while one alone definite.
  Electrons make a wrong corner cheaper? guess: yes a little, two more than one.
- P5 leading order: ring of L needs L crossings, order 1/x^(L-1). Rings of two: one odd corner makes the two crossings anticommute -> loses at 1/x: UP.
  Rings of four only: order 1/x^3, rings through the corner lose all (W=+-i) but local e,f,e,f term gains or loses; guess UP.
  Walls of three with convention (1): all wrong gets nothing from triangles, one right corner makes them count: DOWN at 1/x^2. Without (1): reversed, UP.

## 2. Checks and slips
- 16 places confirmed by program for all pieces (0:1, 360:1, 180:6, 120:4, 240:4).
- All-right T=0 sector energies (D2, R4 all ring sectors, K5 four sectors, every number of ends) = Dirac-sea sums to 1e-13. Signs/conventions of program right.
- SLIP 1 (Sun Dec 27 03:31:52 UTC 2026): first T=0 program (t3.py) took every ring sign as a number also with MIXED sorts. Wrong: two rings that part at a corner
  anticommute there if the corner is right, and the two ends of the shared stretch cancel only if both corners are of one sort. With mixed sorts
  the odd-sort corner carries a two-fold thing (ring signs through it do not commute: ab, ac, ad pairs act as three Pauli matrices). Caught by hand
  check of D2 at order 1/x (8/(3x) expected, program gave half). o3_*.txt numbers for mixed sorts are void; all-right/all-wrong ones stand.
- SLIP 2: asked for one electron alone (Q=1) on a closed piece: impossible, every closed piece has an even number of ends (sum of lit seams at corners is even).
  Repair: a still end (as of another kind) stands at one corner and counts there in "lit + ends even"; it never moves.
- Red (t5.py, proper reduction) agrees with the full space slice at T=0 for every mix of sorts on D2, R4 (N<=4), K5 (N<=2).

## 3. Part 5 by hand, leading order in 1/x (written Sun Dec 27 03:36:44 UTC 2026, BEFORE looking at the large-x program numbers except K5 x<=24, sp=+1)
Notation: crossing over seam e = K_e x (end part). K_e^2=1. K_e K_f = c_v K_f K_e at a shared corner v, c=-1 right, +1 wrong. sp = relative sign of the positron step.
Order 1/x : each seam -2/x, no sort. Rings of two (seams e,f between the same corners): 4 n_e.n_f = -4/3 -> E = +(4/(3x)) w_ef if the two corners are ALIKE, nought if unlike.
   D2: best signs ++--, sum of w over 6 pairs = -2 -> -8/(3x). One odd corner loses all: UP by 8/(3x).
Order 1/x^2 : walls of three. create, step, destroy. Sum = (i t (1+sp)/(2x^2)) sum_{orders}(+-) n_i.n_k K_kK_jK_i, with n.n=1/3:
   right corners on the wall 0:0, 1: 2t/(3x^2), 2: 0, 3: 2t/x^2 (gain, best ring sign) for sp=+1 ; all nought for sp=-1.
   K5: one right corner among wrong: 6 walls through it, their signs are Pauli matrices on 3 axes, 2 walls each -> gain (2t/3x^2)*2*sqrt3 = 4t/(sqrt3 x^2)=1.732/x^2 DOWN.
   K5: one wrong among right: loses 6 walls -> cost 12 t/x^2 = 9/x^2 ; all wrong - all right = 20 t/x^2 = 15/x^2.
   Without the quarter of a cycle (conv 0) an all-wrong wall gains and a wall with one right corner does not: reversed, UP.
Order 1/x^3, same corner, two seams crossed e,f,e,f : c_v*(9 + 2 sp t^2)/x^3 per corner (six pairs of seams: 3/2 from two pairs standing at once, sp t^2/3 from one pair whose ends pass
   through the corner one after the other). So a corner turned right gains 2(9+2 sp t^2)/x^3 = 20.25/x^3 (sp=+1) or 15.75/x^3 (sp=-1) on ANY net.
Order 1/x^3, rings of four, K44: two kinds of ring, abab (12 of them) and abcd (24). Energy = w * coefficient/x^3:
   all wrong: abab 0.0556 (sp+), 4.556 (sp-) ; abcd 1.278 (sp+), -0.222 (sp-)
   all right: abab 1.444 (sp+), -3.056 (sp-) ; abcd 0.222 (sp+), 1.722 (sp-)
   exactly one corner of the odd sort on the ring: ring sign +-i, amplitude real -> nothing.
   One right among wrong on K44, if every ring sign could be had: -20.25+15.67=-4.6 (sp+) DOWN ; -15.75+30.0=+14.3 (sp-) UP. Ring signs may be frustrated -> less ring energy to lose.
   Endless net of four ports (diamond, smallest rings six, 1/x^5): only the same-corner term: DOWN, by 20.25/x^3 or 15.75/x^3.
- SLIP 3: first version of the trade count looked only at two electrons with LIKE spins; the lowest state of two is nearly a singlet, like spins have weight 0 -> noise.
  Repair: count for all spin pairs, spins carried along by the movers and then read as labels only (so an ordinary fermion pair counts -1 for every spin state).
- SLIP 4: picking the best ring signs from a scan with few ends and refining only the top 2-3 classes can miss the best class (K5 x=3 sp=+1 N<=6: -6.433 with 2 classes, -6.500 with 3).
  o9_K5 N<=6 lines, o10_R4_2 (scan N<=2) are therefore not safe; redone with the scan at N<=6 / at the same N (o11, o12).

## 4. Results so far (Sun Dec 27 03:56:14 UTC 2026)
Checks of hand sums (o6_K5.txt): K5, sp=+1, x->192: one right in all wrong x^2*dE = -1.803 (-> -1.73 hand), one wrong in right 8.96 (hand 9), all wrong - all right 15.3 (hand 15). D2: 8/(3x) at x=48 ok.
D2 (two corners, four seams): crossings commute for BOTH both-right and both-wrong; the same spectrum; a diagonal sign (all bodies' signs x a function of the lit
  pattern) commutes with H for ALL T and swaps both-right with both-wrong. So from rest the share is 1/2 for every T. This piece cannot decide. (t8.py: places fall in 2 components; R4, K5, H6: one.)
R4 full space (all ends, 6.6M states), x=3 sp=+1 law A: o7_R4_x3_sp1_law0.txt . K5 N<=4: o7_K5_*.
K5 T=0 sp=+1 x=3: which ring signs win hangs on the ends let in: N<=4 all ten walls plus, all ends: five plus, five minus (6 equal classes) (dir.py).
Number of ends: with ONE pair at most the sorts are equal on R4 (exactly) and on K5 sp=-1 the wrong sort even lies lower by 0.058 (x=3); from two pairs on right lies lowest.
  By hand: the term (3/2)c/x^3 per pair of seams comes from two pairs standing at once.
- SLIP 5: two K44 T=0 runs stood 30 minutes on the clock (about 6 minutes of processor each, machine shared): over the 20 minute rule; stopped and cut into pieces, every later program under "timeout 1200".

By hand, T>0 (Sun Dec 27 04:06:48 UTC 2026): cost A = T/2 - (T/2) cos(th/2), and cos(th/2) (= +-1 with 0 or 4 seams lit, +-1/2 with 1 or 3, 0 with 2) is odd under g->-g, so it only ever
turns one sort into the other; inside a definite sort law A is the bare number T/2 per corner. So energy starts as E0 + V T/2 (seen: D2, R4, K5) and the share of the
wrong sort starts as T^2. Law B = even part (1/2 with 0/4 lit, 5/18 with 1/3, 1/4 with 2) + odd part (1/2, 1/6, 0): its even part stirs the ring signs already at first order.
Two-place picture of one corner: rest and full turn (cost T) joined by M ~ half of what a wrong corner costs, D: share = (1 - D/sqrt(D^2+T^2))/2 -> a quarter at T = sqrt3 D, 1/2 - D/(2T) for large T.
K44 x=24 (N<=4), x^3 times: one right in wrong +11.4 (sp-, hand +14.3), one wrong in right 53.2 (hand 54.8), all wrong - all right 143.7 (hand 144); sp+ x=12: one right in wrong -4.05 (hand -4.6). Hand sums hold.

## 5. T>0 (Sun Dec 27 04:49:44 UTC 2026), files o7*, o7b*, o13*, o15*, interp.py, t9.py
Independent check t9.py: a second program that walks from rest with the quaternions themselves (no sign tables) gives the same energies to 6 digits (D2 all ends, R4 one pair, both laws, T=0.3, 1.5).
  On D2 the walk reaches 1120 of 2240 states: the two halves of section 4.
T where the share of the wrong sort is a quarter / the ring signs have halved:
  R4 x=3 sp+ A all ends 1.26 / wall of four 0.96, ring of two 1.29 ; N<=6 1.20 ; B 1.87 / 1.63, 2.04 ; sp- A 1.08 / 0.83, 1.11 ; B 1.75 / 1.49, 1.90
  R4 x=6 sp+ A 0.52 / 0.35, 0.60 ; B 0.82 / 0.69, 0.99 ; sp- A 0.49 / 0.33, 0.58 ; B 0.79 / 0.65, 0.97
  K5 x=3 sp+ N<=4 A 0.49 / wall of three 0.34, of four 0.30 ; B 0.81 / 0.71, 0.67 ; sp- N<=4 A 0.30 (ring signs 12 equal classes at T=0, no definite wall)
  K5 x=6 sp+ N<=4 A 0.18 / 0.15, 0.15
Wrong corner at T=0 costs: R4 1.113 (sp+), 0.995 (sp-) at x=3 ; 0.498, 0.469 at x=6. K5 all ends 0.580, 0.464 at x=3 ; 0.170, 0.093 at x=6. K44 N<=6 0.481, 0.675 at x=3 ; N<=4 0.073, 0.149 at x=6.
  N<=2/4/6/all: K5 x=3 sp+ .194/.317/.441/.580 ; sp- .005/.227/.392/.464 ; R4 x=3 sp+ .353/.772/1.023/1.113.
First gap: R4 (N<=6) 0.452, 0.428, 0.137, 0.027, 0.009, 0.0023 at T=0.01, .5, 1, 1.5, 2, 3 ; K5 (N<=4) .135, .022, .0011, .0005, .0001 at .01, .3, .5, 1, 2.
  The pair that closes = even and odd under "all seams turned over, bodies untouched" (+1, -1): all dark at rest and all lit at rest. That is the one thing left conserved.
Part 4: o13*, o12*. Slip in the K5 all-pairs table: none known.

## 6. Last numbers and closing (Sun Dec 27 05:14:16 UTC 2026)
K5 with up to 6 ends (33.8M states, bigground.py), x=3 law A: quarter at T=0.71 (sp+), 0.51 (sp-); with up to 4 ends 0.49, 0.30. All ends by scaling with the price of a wrong corner: about 0.9 and 0.6 (ESTIMATE).
Even nets: dropping the quarter of a cycle = turning over the sign of the positron's step (checked on R4). Odd rings: K5 without the quarter, sp+: all wrong lies below all right at x=6 (by 0.016), x=12 (0.053); at x=3 right still lowest (0.59, N<=6).
Part 4 T=0 (o12, up to two pairs beside the electrons), one wrong corner costs beside 0 / 1 / 2 electrons:
  R4 x=3 sp+ .772/.215/1.271, sp- .671/.237/1.207 ; x=6 .462/.221/1.203, .434/.247/1.166 (sp- from o9/o10/o12)
  K5 x=3 sp+ .317/.090/1.070, sp- .227/.468/1.418 ; x=6 sp+ .165/.293/1.122, sp- .074/.489/1.273
Part 4 T>0 (o13): trade bare = <C_v> stays below nought everywhere (-0.05 to -1) with convention (1); trade round a wall has always the other sign than one alone; one alone fades first.
  A body at a corner with two lit seams stands at 180 degrees whichever sign: a full turn costs nothing there, so at such a corner the trade stays near -1/2 on R4 even at T=5.
Failed / not done: K44 at T>0 (too big beyond one pair, and one pair cannot tell sorts apart); no run on an endless net; no octahedron; sharpness of the change on big nets not decided.
GUESS against outcome: right on order and on UP for rings of two, DOWN for walls of three, no plus, rings first. Wrong: rings of four only is DOWN for sp+ (guess UP); two electrons make a wrong corner dearer, not cheaper;
  number of ends matters far more than "tens of percent" at x=3 (0.32 -> 0.58).
- K5 x=3 law B with 6 ends and K5 x=6 sp- law B: stopped unfinished. End Sun Dec 27 05:14:24 UTC 2026
