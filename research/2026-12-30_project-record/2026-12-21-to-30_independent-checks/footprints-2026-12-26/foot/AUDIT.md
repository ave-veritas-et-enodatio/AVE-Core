# Check of the "footprint" (9PM sections 1, 3, 4 Q2125/Q2126, 11, 13, 14; 9PL sections 6, 7; the two living sections)

Own answer was written first (own_verdict.md), from QUESTION.md alone. Own scripts: own/c1 ... c13. Saved scripts were read; one copy was run in rerun/ with a changed price (price.py).
Everything is levels at rest. Nothing was changed outside this folder.

## Main question
**Given the table of moves: yes. From "whole units only": no.** The rule fixes one thing, a count: ends on a voxel + lit walls round it = even. That is the usual odd/even
constraint, and it is at the same time the definition of an end. It gives lines that stop only at ends, and an odd number of lit walls through a closed surface round one end.
It does not give: where the new half sits; that a wall holds only one half a side; that the two halves are tied; that they are half-turned; that the end keeps its own half; that a second crossing removes the pair.
All six are in the table (X), five of them under the word "plainly".

A counter-example that keeps both rules (whole units; loose halves that step): the end leaves its OWN half behind at the wall, and in the voxel that it enters the new half and the end cancel.
On a row of five voxels (own/c10) the half then stays 100 % at the far end of the row for A up to 7/3 and no tie, the electron arrives without it, and that lies 4.0 steps LOWER than the table's move at A = 7/3
(-12.12 against -8.08). With a tie of 7.5 steps a wall the table's move is lower again, by 0.9 (-7.65 against -6.77). But that tie exists only because all 24 kinds are given the table's move.
The two outcomes overlap by 1/2, so a general step is a mixture. Turning about the wall's line allows three independent ways, the table takes one.

What is really gained against 9PL: the count replaces "no line without an end", and rings need no sign put in by hand. The tie itself has moved from a rule about walls into the rule about steps.

## Exactness
On one uneven seam, whole table with untied pairs and turning cost, own code: with ONE end inside (the line leaves the piece) all levels come in pairs, split 1e-14 at A = 7/3. With TWO ends inside: no pairs, lowest split 0.70.
The film run backwards covers: an odd number of ends in the region, the partner far away. It does not say WHERE the half is: in the counter-example above the pairs of levels are there as well, and the half is elsewhere.
That the half is at the electron needs a price on untied pairs everywhere else.

## The tie
Cost of a wall without a tied pair, 24 kinds: 7.0 to 7.9 steps settled (own), 8.9 to 9.8 in the note's own response sums = 3 to 4 hops = 1.4 to 1.9 kJ. 9PL had 30,000 to 50,000 J. So 16 to 37 times weaker.
9PL's contact pull of 1.4 to 3 hops (630 to 1,360 J) is now of the same size. "It does not matter how firmly walls hold twisting" was based on the strands and falls with them.
By area on foam without order 28 to 38 % of the walls have a tie under one hop, the smallest next to none.
Share of walls with an untied pair: about 1 % from one voxel in full (2.8 % of the lit ones), so some 2 %; 3 % in second order. An end keeps 0.89 of its own half in its lowest pair of states.
Turns: none in second order, but in third order a step turns the half about the normal of the triangle: 0.045 against 0.86 on one uneven triangle with both walls lit; with lit shares of a third some 0.01 rad a step. Kelvin: none, by mirror.
It does not split the two states at rest.
Magnet of 2: argued only (corrections go as the electron's mass over a step).

## The price at which the electron is light: a slip that moves the title's number
fp_full.py, price_there = strengths times openness. The pull between an end's half and the halves at the walls is booked in the vacuum's energy (-1.48 and -1.52) but not in the price. The same term lowers a lone end.
Exact check on one seam: with that pull a lone end lies lower than without, over and above what the vacuum gains (0.0077 step at A = 0.2, one kind). On Kelvin, 24 kinds, second order: 0.7 (lit share 0.34) to 1.1 step (lit share 0.5).
So the light price is about 14.3 to 14.7 and not 13.55. With the note's own sums at that price (copy, rerun/price.out; at +0 it gives back 2.83 and 3.43):

| price raised by | alike, 24 | alike, 18 | area, 24 | area, 18 |
|---|---|---|---|---|
| 0 | 2.83 | 0.77 | 3.43 | 1.24 |
| 0.7 | 1.61 | -0.14 | 2.13 | 0.29 |
| 1.1 | 1.02 | -0.56 | 1.51 | -0.16 |

So about 18 to 20 kinds (alike) and 17 to 19 (by area) and not 15.6 and 14.3; and the margin falls under the note's own yardstick for "not decided" (2.00 and 2.30).
The size of the shift is second order, mine; the sign is exact on one seam.

## Halves that share places
Reproduced to all digits given (-0.7893914983, -0.4353639665; ring signs 0.0909, 0.0303). True: walls alike from both sides, ring over an ODD number of walls: nothing, for any number of kinds.
Not true without these words: a ring over FOUR walls gives 0.0272 step at price 8 and 0.0046 at 14 (own/c12). So round trips do make rings, some 15 times weaker on Kelvin's foam and in conflict with each other, and the vacuum has to pick a hand.
And with an arrow on each wall (the sign in the name of T) commuting ends hold a seam as firmly as the others: 0.0310 against 0.0303 at 14. That arrow can not be seen: turning it over changes no level.
In the note's own table the two halves of a wall ARE two plain spins with T = sigma.n, which changes sign when the wall is read from the other side; the minus is only between ends.
Converse: with the minus every wall turned over costs on 5 foams, alike and by area, and no lower pattern with a wrong ring was found (36 searches from random signs on 3 foams; every pattern with a wrong ring ended above the plain one). Lowest order: sum of the cosines of a triangle, 1 to 1.5, always plus.

## The strands
9CM: the same particles end the strands' line. So an electron is surrounded by an odd number of footprints AND an odd number of strand lines, and light's own line. No leash as long as both odd/even vacua are loose, no clash.
But there are then two sorts of wrong ring. The electron counts a minus round either, and plus round both together. The footprints' one is the light one: smallest 7 to 9 steps (some 1.4 to 1.7 kJ, about 1e13 GeV) against 95 hops for the strands'.
A long one costs 9.5 steps for each voxel distance: G mu/c^4 = 4e-13 at 3.5e-29 m and 5e-8 at 1e-31 m, which 9CM's own pulsar limit (1e-10) forbids if the vacuum was ever hot enough. The limit is met only above some 2.3e-30 m.
9PM says nothing about this, and it has dropped the test note's own remark that it is not known why one particle should end both lines.
Going round a wrong ring costs the electron a sign and never its half (by hand).

## Faults
F1 high: "follows from the first two" / "No rules of their own" / title's first sentence. The tie is in "plainly", not in "whole units only".
F2 high: light price leaves out the pull that the vacuum's sum has; 15.6/14.3 kinds and the margins move, Q2128 falls to "not decided" by its own rule.
F3 medium: 9PL's tie of 30,000 to 50,000 J and "it does not matter how firmly walls hold twisting" stand uncorrected in the living document, though 9PM takes away what they rest on.
F4 medium: "Halves that share places plainly will not do ... no ring is made" (living: without "alike from both sides" and without "round one seam").
F5 medium: two sorts of wrong ring, strings and the shared end not named in "What is not shown".
F6 low: exact count is of lit walls, not of TIED pairs; some 3 to 10 % of the lit ones are untied, and there "step over it again and the pair is gone" fails (X = 0).
F7 low: Q2125 could not have failed; the code flips the wall at each move, which is the rule.

## Verified directly / only inferred
Directly: count and levels on one seam, doublets, tie and turned wall on Kelvin and five foams, one voxel with 14 walls, rings of 3 to 6 walls, row with the other move, line energy, note's margins at its own and at a higher price.
Inferred: untied share on a whole foam (from one voxel), size of the price shift (second order), size of turns on a foam, magnet, what heat or cosmic rays do, two lines together (argument, no table). Pulsar limit taken from 9CM, not looked up.
Not checked: whether 24 kinds win on a whole foam; levels bound to a wrong ring; dark sums; foams that flow; the published sources.
