# Challenge to run/law (26 December 2026)

Units as on the sheet: hop = 2.3333 p (alike), beat = 2 hop = 903.3 J, rim r = d/2, so hbar c/r = 4 hop.
Own work: q3.py/.out (by-hand part), mine.py + go.py/.out (one voxel, true F as an operator, no straight line), halves.py/.out (same with
the ends as true halves, so L is whole or half), plain.py/.out (holder made on the spot), halves_a.py/.out (by area, one mean sort of wall),
gap.py/.out (two ways of adding up at the new slopes). Not my own: the sea's answers and the straight-line start come from the old
checker's run(), the dark side from the colleague's dark(). I checked the dark side only by hand at m=0. The other .py files are copies.

## Errors found
1. PRICE COLUMN WRONG AT m=0. The outputs say bare 10.63 and shift -0.19, so 10.44. The table says 10.82 (shift added with the wrong sign).
   All eight m=0 rows are wrong this way (F x 2 alike: 7.55, not 10.39). Energies and leads were made with the right price. m=2 rows are fine.
2. REST ENERGY FLOOR OF THE STIFFEST RING IS TWICE WHAT IS STATED. J <= m/2 means m >= 2J beats = J x 1807 J, not J x 903 J.
3. A LEAST COST DOES EXIST AT GIVEN m. The colleague's own bound E >= J c/r gives F >= 4J - 2m hop (plain J). At m=0 least and most meet
   at 4J hop. "No least cost" is true only if m may be chosen freely.
4. "THE LAW IS A LOWER EDGE" FAILS IF THE BODY IS UNDER PUSH AT REST. Inertia is (rest energy + push) r^2, so up to 2 M r^2. A ring with
   push = rest energy costs x 0.50 (slow), 0.60 (J=M r c), 0.77 (J=1.8 M r c) of the beads. Push of half the rest energy: x 0.67.
   Pull of half: x 2. A voxel pressed by its neighbors is just this case. At given m the factor on F therefore runs below 1 too.
5. TWO COUNTS OF J MIXED. "m >= 2.2 J" uses J^2 in the law, but the law has J(J+1). With the law as written and the plain-J bound:
   J=1/2 any m (also 0), J=1 m >= 0.95, J=2 m >= 3.41. "m=0 costs x 1.5 to 2" is against plain J; against the law's F it is
   x 1.05 to 1.41 for one unit, x 0.87 to 1.15 for a half, x 1.22 to 1.63 for two units. The lower edge "x 0.71" is against the law.
   The two were put side by side.
6. THE CAP IS CLASSICAL ONLY. The colleague's own light particle in a ball costs 5.41 hop for one unit, over 4. With free walls it is 8.33, so
   "within 5 percent of the law" rests on the choice of wall.
7. ERROR BAR TOO SMALL AT LARGE F. The gap of the two ways grows as slope^2.8, not squared: 1.9 (m=0 x 1), 7.7 (x 1.5; stated 5.2),
   21.9 (x 2; stated 11.4). It is also one-sided: the other two ways put the rings LOWER (by 1.5 and 3.4 at x 1).
8. PUSH 8.9 hop at m=0 is F at a mean of 5. Over the states found (<L(L+1)> 4.1 to 4.3) it is 7.0 to 7.2 hop; m=2: 6.7, not 8.2.
   With m and the price fixed in p, every energy goes as 1/d, so the whole push of the two vacua differs only by the lead.

## Q1 numbers again, alike walls (true F as operator, ends as true halves; in brackets the swinging-end version)
| case | bare price | rings | dark | lead | colleague |
|---|---|---|---|---|---|
| old law | 10.61 | -27.57 | -24.74 | 2.83 | 2.83 |
| m=0 x 0.5 | 11.22 | -27.50 | -22.78 | 4.7 | 4.57 |
| m=0 x 1 | 10.35 | -21.10 | -19.70 | 1.4 (1.5) | 0.94 |
| m=0 x 1.5 | 9.12 | -16.42 | -18.35 | -1.9 (-1.2) | -2.77 |
| m=0 x 2 | 7.01 | -14.85 | -19.19 | -4.4 (-2.6) | -5.48 |
| m=2 x 0.5 | 11.37 | -30.25 | -25.01 | 5.3 | 5.17 |
| m=2 x 1 | 10.83 | -25.76 | -22.82 | 2.9 (2.8) | 2.78 |
| m=2 x 1.5 | 10.25 | -21.84 | -21.23 | 0.6 (0.5) | 0.42 |
| m=2 x 2 | 9.48 | -18.72 | -20.31 | -1.6 (-1.7) | -1.77 |
Swinging ends only: m=1 2.1, m=4 3.9, m=8 5.2.
<L(L+1)> at x 1: 4.23 (m=0), 4.59 (m=2). Level at m=0 near x 1.2 to 1.3, not 1.1. m=2 near x 1.6 to 1.7, as the colleague has it.
By area (one mean sort of wall, looser): m=0 x 1 3.8 (colleague 2.7), m=2 x 1 4.0 (3.8). At x 1.5 and x 2 I do not trust my one-sort walls.
Holder made on the spot at m=0, plain J: bound 1.49 lead -0.4, spokes or hoop (2) lead -2.8; cap 4J hop itself +2.3. Off by 2 at the cap, 7 or more above.

## Looked for and not found
Terms counted twice between voxels: none seen (straight-line part agrees, a voxel's turning is counted once, far halves at half a wall).
Zero: both sides against the empty foam at the same bare price. Dark by hand at m=0: second order -18.7, two units on a voxel cost
7.33 hop against 11.31 apart, about 1 p gain, as in the colleague's sum (-0.9). F on means: the colleague averages F over a spread of
L(L+1) that is not cut to whole L, and only in first order; both together shift the lead by 0.1 to 0.6 at x 1.

## Upheld
Beads and stiffest ring at fixed radius, x 1 to 1.25 (most 1.250). Self-held hoop E r/J = (1+b^2)/b >= 2. Spokes, bag, skin.
1.492 bound: own linear programme in another form gives 1.5188, 1.5056, 1.4989, 1.4954 for 25 to 200 rings, carried on 1.492.
Shell x 1.17, 1.28, 1.40, 1.47 and ball x 1.29, 1.59, 2.03, 2.33 (beads drawn by chance). m = 3.5, 3.66, 3.79. Nine states for one unit,
x 1.5, x 2, x 1.67 for a ring with a free axis.
