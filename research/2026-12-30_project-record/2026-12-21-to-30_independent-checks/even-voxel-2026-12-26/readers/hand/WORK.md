# Part 1 of the sheet, by hand and by small exact sums. Second reader, blind. 2026-12-26

Read before starting: src/QUESTION.md and src/sections/9PL.md. Nothing else of the project was opened.

## 0. Guesses and reasons, written before the first sum

Notation. V voxels, W walls. X_w = switch of wall w = |tied><dark| + |dark><tied|, nought on the three untied
states. Z_w = +1 if wall w is dark, -1 if it holds two halves (tied or not). n_v = number of ends on voxel v.
Everything that happens: H = E*(number of ends) + sum over w of X_w K_w, K_w = steps and pairs of ends over w.
Rule on voxel v: P_v = (-1)^(n_v) * product of Z_w over the walls of v = +1.

(a) GUESS: X_w commutes with H (yes, exactly), but NOT with the rule: X_w alone changes the number of halves on
    two voxels by one, X_w P_v = -P_v X_w. So one wall's sign is no fact about the vacuum; what is left are
    1. for each wall whether it is shut (X_w^2), 2. the product of signs round every closed way of open walls.
    Levels: those of free ends in a sign pattern, patterns that differ by turning over all walls of a voxel being
    ONE state (not copies), and only an even number of ends on a closed foam. Lost: the odd half. Doubled: nothing.
    Count of patterns: 2^(W-V+1), not 2^W. Shut wall: 3 copies each, counts as one half on both its voxels.
(b) GUESS: never lower. Reason: the lowest level as a function of the numbers s_w is a lowest value of straight
    lines, so it is bowed downward (concave); at s=0 it is at least the mean of s=+1 and s=-1. Have to look at whether the
    parity rule spoils this when the shut wall cuts the net in two. I expect not.
(c) GUESS: yes, the end itself carries it; the tied pairs have nought in every direction on each half.
(d) GUESS: exact agreement to rounding.
(e) GUESS: 3A/4 per wall, the same for all patterns without shut walls; shut ones 3A/4 higher again; ring-shaped
    wrong seams start to move, copies of shut walls split only if they can step or meet. The right vacuum stays lowest as
    long as A is small against the cost of one turned wall. Numbers I would bet on for Kelvin's foam (unit: strength of
    a pair): shutting one wall costs about 0.3 (level per voxel about -1.9 over 7 walls = 0.27 each, to second order the
    level goes as -s^2), turning one over costs of the same size or less.

(How the guess did: (a), (b), (c), (d) and the 3A/4 as guessed. Off: level a voxel is -1.495, not -1.9; a wall of six seams costs MORE turned over
than shut, one of four seams slightly less; I had not thought of the 17.8/L from whole sheets, of the dark foam in (e), nor that a shut wall can step.)

## 1. The sheet against section 9PL

Same: tied pair (two halves, half-turned about the wall's line: together one whole unit with nought along the line; checked, total
S(S+1) = 2, S along the line = 0), the word end, "a voxel holds whole units only" = an even number of halves.
Different, and it matters:
1. 9PL has a ring current that changes three walls round a seam at once and holds everything (30,000 to 50,000 J a wall). The sheet has none.
   Here only the ends' own steps and pairs hold the signs, with about 0.3 of a pair's strength (60 J) a wall.
2. In 9PL a voxel that turns pays: 340 J for one half, that is A = 453 J in A*L(L+1). The sheet sets this to nought. See (e).
3. 9PL: steps as strong as pairs. Sheet: 0.85 (this step's choice, no contradiction, but the joules of 9PL are for r = 1).
4. 9PL takes the minus between ends from a minus between any two halves on one voxel. The sheet puts it in for the ends only. A tied pair
   has two halves, so the switch keeps its sign rules either way; nothing below changes.
Unclear or wrong in the sheet:
- "every wall's switch commutes with all that happens": with all that happens yes, with the voxel's rule no (see 2).
- "whole sheets of walls turned over round the box change none": no seam, right. The LEVEL changes. On Kelvin's foam, at the
  price E = 14r, three sheets lower the box by 17.81(1)/L pair strengths (L cubes a side; one sheet 13.84/L, two 16.32/L; sheets.out), because the plain box
  holds an end at rest that costs nothing. At L = 4 this is 5.2, against 0.3 for a turned wall. Patterns may be compared only at the same sheets,
  best at the lowest choice (three sheets).
- In the plain box two singular values are nought, so its lowest level is 16 free states, 8 of them allowed.
- Not said: with these rules NOTHING ever changes a seam or opens a shut wall. "Which pattern lies lowest" is then not the same as "where the vacuum goes".

## 2. (a) By hand

Take the wall's five states as dark, tied, u1, u2, u3. X = |tied><dark| + |dark><tied|: values +1, -1 and three times 0.
H = sum_v E_v n_v + sum_w X_w K_w. All X_w act on different walls, and every K holds ends only. So [X_w, H] = 0. PROVED, for any net, any strengths,
any number of kinds, and also if ends push on each other, as long as nothing else touches the walls' states and lit walls cost nothing.
The rule P_v = (-1)^(n_v) prod_{w at v} Z_w. X_w Z_w = -Z_w X_w (on the untied states both sides are 0), so X_w turns the rule of its two
voxels over: X_w P_v = -P_v X_w. One switch alone makes both voxels odd, which is not allowed. H itself keeps each P_v (an end and a half
change together). So the true constants are: shut or not, X_w^2; and prod X round every closed way (it meets each voxel twice).
Turning over all walls of one voxel together with (-1)^(n_v) is the rule itself: it changes the picture, not the state.
COUNT. W walls, V voxels, K kinds (each 4 one-end states a voxel). Tr of any product of P_v's with at least one factor is 0
(an end's evenness has trace 0), so the allowed states are 5^W * 2^(4KV) / 2^V. For a set F of shut walls (3^|F| ways), let the open walls join
the voxels to c pieces. The signs give 2^(W-|F|) patterns, in families of 2^(V-c) that are one and the same: 2^(W-|F|-V+c) true patterns.
Inside a piece C all voxels' rules multiplied give: number of ends in C (all kinds together) = number of shut walls that lead out of C (even or odd).
Each piece keeps half its states: 2^(4KV-c). Product: 3^|F| 2^(W-|F|) 2^(4KV-V), summed over F: 5^W 2^(4KV-V). It fits, so the list is complete. PROVED.
So, closed connected foam, nothing shut:
- each true pattern (which seams are wrong, and which sheets round the box) holds each free level with an EVEN number of ends exactly ONCE;
- lost: all free levels with an odd number of ends (one electron alone in a closed foam);
- doubled: nothing. The list "every wall + or -" names each pattern 2^(V-1) times over;
- vacuum: once for a right pattern on a foam without rings round it; 8 near copies on a box closed in three directions;
- one electron with its positron far off: vacuum + 2 rest costs, 2 x 2 = 4 times (the two states of each), no more. No leash: the way of lit walls between
  them does not show in the level;
- several kinds: all use the SAME signs. The level of a pattern is the sum over kinds; kinds cannot choose signs one by one. Only the number of all
  ends together has to be even: one electron with one other half-unit particle may exist without a positron. A kind that carries no half does not see the walls.
Shut walls: 3 exact copies each. Each puts one half on both its voxels for ever. If the open walls still join everything, the evenness of the whole is
unchanged (two halves), the levels are those of the net without that wall. If shut walls cut off a piece with an odd number of them, that piece must hold an odd number of ends
and pays for one.

## 3. (b) By hand

PROOF. Let f be the ends' state in any allowed state with wall w shut, with level e. Open the wall with sign s: the same f is allowed (if w cuts the net in two, both
pieces had one half from w; joined, the evenness of the sum is the same). Its mean cost is e + s*k, k = <f|K_w|f>. One of s = +1, -1 gives e or less. The lowest level
with that sign is not above it. So for every net, any number of kinds, any strengths and prices, any charge, any other shut walls: a shut wall is never lower than
the better of open and turned over. Walls can be opened one by one, so the lowest of all 5^W wall states has no shut wall. PROVED.
(In the sheet's formula: the sum of singular values is a length, so it is convex in s.)
Equal only if K_w does nothing to f. That happens with pairs off (two voxels, steps only, price above the steps: 0, 0, 0). With pairs on: never exactly in 41,674 chance nets.
Not claimed: that a shut wall is never lower than a wall with the WRONG sign (it can be: 0.3508 against 0.3835), nor anything on each higher level by itself.
With heat T: levels bend the same way, so F(shut) >= F(open or turned) - T ln(3/2). Three copies win only for T > cost/ln(3/2) = 0.77 pair strengths.
SIZE, Kelvin's foam, r = 0.85, E = 14r, boxes of 54 to 432 voxels, three sheets, unit = strength of a pair (error = last change with box size):
                                   shut          turned over
  wall of six seams (1,1,1)      0.3508(2)       0.3835(2)
  wall of four seams (0,0,2)     0.3117(3)       0.3054(6)
Level a voxel -1.49465(1). (Bowed: turned over costs at most twice as much as shut.)

## 4. (c) By hand

Yes. What carries the half is the END itself, its two states.
- Tied pair: every half in it has nought mean turning in every direction, <tied|s|tied> = 0, dark has none, and s cannot lead from dark to tied. So on all states without shut
  walls the turning of the walls' halves is nought to first order, and the turning seen is the ends' alone: an electron at rest on a foam with order, all signs right, shows exactly half a unit
  along any axis one picks (at rest the pair term is nought). PROVED. A moving or a held one shows less, as any fast electron does; the rest is its going round. A push on the walls' halves leads only to shut states, 0.31 to 0.35 higher, so it shows in second order only.
- The two states stay exactly alike on any foam, signs, prices: sigma_y q is antisymmetric, so singular values come in pairs (film run backwards, together with Z on every
  wall, since the tied pair changes its sign under it). PROVED, and seen in 300 chance nets to 4e-14. Whatever is even under a film run backwards cannot split them.
- "A voxel holds whole units only" does not take the half away. A full turn of ALL halves in a region gives +1 always. But the number of lit walls through any closed
  surface round the electron is odd, however far out. That is the other half's mark, and it can be read from outside in principle.
- That nothing on a voxel minds which way halves point HELPS here: nothing ties the end's half to the walls' halves. In 9PL's second row the units
  stayed behind and took the half up; here nothing can.
- Not shown: how strongly a magnet grips it. The step keeps the end's half as it is while the wall takes up or gives a whole unit. That is put in, and the wall's line (the foam) takes the difference.
Copies: (1) patterns that differ by a voxel's flip are one state, no copies. (2) 8 sheet patterns on a box closed on itself: no single place can tell them, no problem, but watch the 17.8/L.
(3) shut walls: 3 copies each, but each costs 0.31 to 0.35, so none in the lowest state. (4) The real problem is not copies but that wrong seams and shut walls, once there, stay for ever:
nothing in the sheet's rules heals them. If the vacuum starts at random it stays random.

## 5. (d) Small closed pieces, exactly
All with steps and pairs on, r = 0.85, price = r x number of neighbors ("alike"), or chance strengths, directions and prices ("uneven").
- foam.py builds the allowed states (ends as bit strings, walls as five digits, every rule P_v checked) and lets H act (mv.c). `predicted` makes the free list
  of section 2 with nothing taken from the exact side.
- Three voxels (k3_all.py): ALL 64,000 allowed levels in all five wall states, all charges, alike and uneven: same number of levels and same values, largest difference 1.2e-13.
- Three voxels from real halves (e_k3.py; walls as dark, uu, ud, du, dd in one frame): [X,H] = 6e-17, [P,H] = 0, XP+PX = 0 for the wall's own voxels, [X,P] not 0;
  X1X2X3 round the seam and X^2 keep the rule. 64,000 of 512,000 states allowed = one in 2^3.
- Four voxels: count of allowed states 64,000,000 = 5^6 x 2^16/2^4. Nine sorts of shut sets, charges 0, 2, 6: 26 blocks, 3,497 levels with copies, largest difference
  1.4e-13 (k4_alike.out); uneven piece, 15 blocks, 1,895 levels, 1.0e-13 (k4_uneven.out). All 5^6 wall states thrown together, 24,855,750 states of charge 0, lowest level: exact -5.12644121, free -5.12644121 (full4.out), so the lowest of all has no shut wall. Average powers 0 to 6 of the whole charge-0 list
  (102,960 levels, no shut wall) agree to the chance error of 1e-3 (k4_moments.out).
  Eight true patterns = 2^(6-4+1): -5.126441 once (all right), -4.191661 six times (two wrong seams), -3.161861 once (four wrong).
  Electron and positron: -5.126441 + 2 x 1.281610 = -2.563221: four copies. States with odd charge: none.
  Lowest by number of shut walls 0 to 6: -5.126, -4.060, -3.148, -2.178, 2.738, 4.344, 10.2.
- Five voxels: 64 true patterns; the one without wrong seams is lowest, -6.634291. Exact, 11,824,384 states: -6.634291 (4e-7 above, still settling). With shut sets, exact minus free: one wall -5.821256 (7e-8),
  two walls on one voxel -5.083608 (5e-7), two apart -4.960558 (2e-6), a voxel cut off -3.887132 (5e-13), cut off and one more -3.095122 (1e-14), all ten 0 (k5.out, k5_rest.out).
  The full list of five voxels in all five states (3.2e11 states) was NOT done, only lowest levels of these sets.
- Two kinds on the same walls (kinds.py, three voxels, 1.7 million states): exact and free agree to 1e-8 for charges (0,0) and (1,1); (1,0) has no state. When the kinds want different
  signs (steps 0.85 and -0.6) the lowest is -7.138473, not the -8.175523 of kinds that choose by themselves.
A trap met on the way: a search with one start vector finds each level once, whatever its copies. My first k4.py therefore came up short. Now found levels are lifted away and the search repeated.

## 6. (e) A small cost A x L(L+1) on each voxel, all halves on it counted

What stays exact: the rule, the charges, the two states of an end. What breaks: [X, H1] is not 0. Signs and shut walls are no longer for ever.
First order, no shut wall. A single half of a tied/dark wall has no mean turning, so all cross terms fall away and what is left is
   A x [ 3/2 x (number of lit walls) + sum over voxels of S(S+1) of its ends ].
Lit = (1 - Z)/2 and Z turns the sign of its wall over. A wall that sits in a seam is lit half the time in every pattern: 3A/4 a wall, THE SAME for all patterns. PROVED.
(Not so for a wall in no closed way, a chain: there the ends say whether it is lit.)
- The vacuum with right seams appears once, so nothing splits. The 8 sheet patterns are joined only by a whole sheet of Z's, so at order (box side)^2 in A: not split.
- Wrong patterns of equal level that differ by ONE wall are mixed, by -3A/4 x overlap: wrong seams begin to move. Four voxels: the six copies split to slopes 3.059, 5.411 (3x), 6.587 (2x);
  right vacuum 5.651, four wrong 5.039 (k4_first.out).
- A shut wall: +3A/4 more than an open one (always lit). Alone on its place its three copies stay equal; but its untied state can step to another wall of the same voxel, by up to A/4 a way,
  and that splits them. Three voxels: 9 copies to 3.772, 4.159 (4x), 4.932 (2x), 5.319 (2x), exact runs at A = 0.001 agree (e_k3.out) and my step formula gives the same nine (hop.out).
  Kelvin (computed with that formula, overlap 0.994): from -0.50 A to +2.8 A (six seams) or +2.5 A (four seams) about the middle. Net the lowest shut copy still rises by 0.22 A against the vacuum.
  Two shut walls on one voxel can now also heal each other.
- Kelvin: right vacuum rises by 5.367 A a voxel (3/4 x 7 + 0.1174 for the ends). One turned wall: gap 0.3835 - 0.055 A (six seams), 0.3054 - 0.045 A (four seams).
So for small A the right vacuum stays lowest IF it is lowest at A = 0 (that is part 2; on three, four and five voxels it is, also on 420 chance pieces of four and five, small_nets.out). PROVED for a fixed box and small enough A. For how long: ESTIMATED.
First order alone would have the six moving copies on four voxels pass the vacuum at A = 0.36; on Kelvin the second order is at least 11 A^2 a voxel, a tenth of the first at A = 0.05.
Exact on three voxels: the right vacuum stays lowest and the gap stays open (1.13 at A = 2).
THE POINT THAT BITES: a foam with all walls dark and no ends has level 0 whatever A is. (Pairs lower it to about -0.6 a voxel, second order.) First order puts the right vacuum above 0 at A = 0.278 and above
the dark foam at about 0.17; with second order I would guess the change at 0.2 to 0.4 pair strengths, 40 to 80 J. 9PL's own turning cost is A = 340 J/0.75 = 453 J = 2.3 pair strengths.
With that number put back the sheet's vacuum would probably go dark, and electron and positron would be on a leash again. "Turning costs nothing" is therefore not a detail, it is what the picture stands on.

## 7. How to run it again
gcc -O3 -march=native -fopenmp -shared -fPIC mv.c -o mv.so -lm ; then with OMP_NUM_THREADS=1, python3 (numpy 2.5, scipy 1.18):
k3_all.py 20 s; k4.py alike | uneven | moments 6 min, 3 min, 1 s; full4.py 4 min, 1.6 GB; k5.py 11 min; k5.py rest 2 min; kinds.py 2 min; shut_search.py 100 s; e_k3.py 4 min; k4_first.py 1 min;
kelvin.py 2 min; hop.py 1 min; small_checks.py, small_nets.py seconds. (The time limits of the first k4.py run cut its uneven half off; it was run again by itself.)
Not opened: the test note named by the sheet, the repositories, other workers' folders. No web used.
