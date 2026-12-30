# Challenge of the footprint check (FOOT-1 to 7, ANSWER, NEXT, WAYS, FO-C1 to C5, the author's own spots)

Everything is levels at rest. Own code in own/, outputs in out/. The note's scripts were run only as a copy in rerun/footprints (fp_common, fp_dark, fp_full). Nothing outside this folder was changed.

## FOOT-1 and ANSWER: what "whole units only" gives
- Primary text. Title and sections 1, 3 say the pair follows from whole units and "ends with half a unit that step". Section 11, row 2 lists as put in: "ends with half a unit, that step *plainly* and are made in half-turned pairs"; row 3 says the pair "follows from the first two", so from the row that holds "plainly". The living text lists it under "Put in", and section 14 says "why a contact lets them step in this way" is open. So the input is named, but not where the claim is made.
- own/row.py (a): steps that keep turning about the wall and its mirrors, and a film run backwards: 3 independent real ways. If the end keeps its half, the new pair must be tied, and only its twist (none, or half a turn) is still free. So "plainly" + the count does give a tied pair, not which one.
- own/row.py (b), row of five: checker's numbers reproduced: -12.1244 against -8.0812 (no tie); with a tie of 7.5: -6.773 against -7.647.
- The 0.9 is not robust. The checker leaves the first voxel unpaid. If it is paid too, the move that loses the half is lower by 0.67 at a tie of 7.5 and by 0.16 at 9.2, and the table's move wins only from about 10 (own/row2.py). It is a trail in a dark row, not the vacuum full of rings. It shows that the rule does not decide, not which move wins.

## FOOT-2: the light price
- Code: price_there = ratio * sum(n t openness). The ends' halves pull (-1.48, -1.52) is in `best`, not in the price. The note does not say so. The test note fixed the price as "strengths times mean openness", so it did what it had announced.
- Sign cannot be refuted. The checker's exact seam: 0.24 A^2 for small A; my first-order sum gives 0.32 A^2 there (own/seamcheck.py), so my sum is if anything high for one kind.
- Size: the checker used walls that answer one by one (0.7 to 1.1). In one voxel with 14 walls in full the walls' halves already turn against each other and answer less. For a half that stands still: plain second order 2.1 to 3.1, exact 1.06, my first-order sum with the full voxel's own swings 0.93 (own/star.py). Same sum for a moving end on the body-centered net (own/bcc.py, own/price.py), solved for the price:

| | shift | margin, 24 kinds | level at |
|---|---|---|---|
| alike | 0.57 (0.63 with the 12 % that first order misses) | 2.83 -> 1.82 (1.71) | 15.6 -> 17.8 (18.1) kinds |
| by area | 0.59 (0.67) | 3.43 -> 2.33 (2.19) | 14.3 -> 16.3 (16.7) kinds |

- The note's own yardstick (difference of two ways of adding up) is 2.00 / 2.30 at its price and 2.25 / 2.56 at price 14.0. So by its own rule Q2128 becomes "not decided", clearly with walls alike, narrowly by area.
- In the note's favor and not in this table: ends of one kind that share a voxel (-0.20, -0.24), dark sums too low by 1 to 2 in 100 of the pairs' cost.
- With "a jump can hang on up to a fifth" 17.8 kinds become some 21, close to 22.5.
- For the area case my star uses one mean sort of wall.

## FOOT-3: the tie
own/tie.py: Kelvin alike 6.98 and 7.83 steps (3.0, 3.35 hops), by area 3.38 and 11.9. The note's own "shut" 8.85 and 9.82. So 1.35 to 1.9 kJ, against 30,000 to 50,000 J in 9PL. The 9PL bullet has no remark, and 9PM never states the tie. But the note's sums do count untied pairs at this cost, so no number of 9PM changes. That a contact of 1.4 to 3 hops would untie walls is not shown: a contact also acts on the pair itself.

## FOOT-4: halves that share places
own/hands.py reproduces three walls 0 and four walls -0.0272 / -0.0046 (the sign says: a turned ring is lower). Section 3 of the note has both conditions ("If a wall treats its two sides alike", "round one seam") and says of longer trips that "the vacuum then picks left or right". Four walls are two seams side by side, so this is what the note says. The living 9PM bullet drops both; the living table keeps the first.
own/hands2.py: on Kelvin's foam picking hands brings 8 to 14 times less a kind than with the minus: some 150 to 250 kinds. So with 24 kinds it stays "no".
Arrow: X -> -X on a wall is undone by a sign for "lit", which changes no cost. So walls that name T with an arrow are exactly as good, and rings do not need the minus. This reopens V18, which the note says it closes.

## FOOT-5: strings and two sorts of wrong ring
own/wrongline.py: 9.2 to 9.5 steps for each d, G mu/c^4 4.2e-13 to 4.3e-13, 5e-8 at 1e-31 m, limit reached at 2.3e-30 m. But 9CM section 7 already has 1e-13 to 2e-12 for the strands' strings and "2 to 6e-30 m ... ruled out already". So no new limit. The limit of 1e-10 (arXiv 2404.02705, abstract) is for the case where all loops only send out gravity's waves; with fewer such loops the range reaches near 1e-7. The note does not call its list complete. The test note's open point (why the same particles end both lines) is missing from the result: true.

## FOOT-6, FOOT-7
Untied: 2.3 to 3.2 % of the lit walls from one voxel, some 5 to 6 % with both. Count exact for lit walls. Q2125: `lit[w] ^= 1` at each move, so it cannot fail; the second half is one table in two forms (X squares to one on dark/tied) and tests the script's signs. The test note says "could hardly fail" for four lines, the result does not.

## Second reader and author
- FO-C1: right in where and which twist; the tie itself follows once the end keeps its half.
- FO-C2: right that it cannot fail; the support is the argument by hand, not Q2125.
- FO-C3: tie is 3 to 4 hops a wall, not 1. Turn of a step: own/turn.py 0.046 to 0.10 rad with both walls lit, on average some 0.006 to 0.014 rad (under a degree). Two states at rest stay alike.
- FO-C4: two sorts, yes. The light one costs 7.2 to 8.9 steps, 1.4 to 1.7 kJ. The strongest cosmic ray carries some 50 J, so it makes none. Heat of the early sky could.
- FO-C5, AU-C6: see FOOT-4. AU-C8: disclosed; the other half of the work is done by "plainly".
- AU-C1, C2, C7: true by the text and disclosed there. AU-C3 is FOOT-2. AU-C4: corner output, dark sum 1 to 2 in 100 too low; four voxels. AU-C5: charges between neighbors 2 alpha = 0.015 hop on a pair that costs 28 steps, so nothing; strands' half step stays by head.

## WAYS
- Own half left behind / untied pair left behind: the same family, the three ways of a step. Open as an input.
- Footprint on the two other walls of the seam: differs by one ring move, which reads plus everywhere in that vacuum. Closed.
- End with a companion half and no footprint: the count forbids it for one end while halves sit only at walls. It needs a half loose inside a voxel, so it is the same way as the last one, and what moves then carries a whole unit. Closed for an electron.
- Two halves inside a voxel: open, the table leaves it out by hand.
- Four-walled rings: closed for 24 kinds. Arrow on a wall: open, and it works for rings; exclusion is still lacking.

## NEW-1
Section 11 counts "the second line with its strands, and what makes it count odd or even" among five things that leave. In 9CM every electron ends a line on a strand too. If strands are kept, that trail must also cost nothing, so the filling is still needed for the electron to run free. The row says "for the electron's half", which is right; the count of five is not. The pair has moved into "plainly". What really leaves: "no line without its pair", the strands' ring current taking pairs along, and its sign.

## NEW-2
Small walls by area: a wall with next to no strength stays dark, and lighting it costs 1.5 hops, some 680 J. So there is no cheap excitation there, and 28 to 33 % of such walls carry only 5 % of all strength.
