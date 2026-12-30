# Challenge of the check "rules" on 9PL (2026-12-26). Own code in own/, reruns in rerun/

Reruns: rg_tipping and rg_corner tied come out the same line for line; rg_reader gives one at 14, two at 6.

## Decisive calculations
- **c1, c11: plain halves.** The note's own corner script with every sign taken out (walls hold nothing but dark or a pair, arrow from lower to higher voxel): ring part -4.0000 K, all six lowest levels the same to every printed digit as with the minus, with no end and with two. Turning arrows over at random changes nothing: it only renames the lit state by -1. So sec. 6 "no ring current to begin with" is false, also if the line IS the tie. What plain halves lose: any pair of two ALIKE neutral ends.
- **c1: the filling.** 9GD/9CM fill the vacuum with "a pair of right halves, one up and one down, on each voxel" (nl_run.py, class Pairs). Two alike halves on one voxel that add to nought: size 2 with the minus, exactly 0 with plain halves. So the note's own filling, which makes lines count odd or even, needs the minus.
- **c2: plain ends run away.** E^2 = m^2 - V^2, down to -14.0 steps^2 at 14; 16.07 needed. For any pair strength > 0 the vacuum breaks before the end is light (0.5: 14.56, 0.1: 14.023). Exclusive ends: one light one also with steps 0.5 or 0.25 of the pairs, so "equally strong" is a setting and no need. 9PJ (Q2084) had the 2.07 already.
- **c3, c4: strands.** Small swings: 49,657 J (8 waves), 93,107 J (15). On one seam worked exactly small swings overshoot about twofold at the foam's swing. So I sampled a trial state exp(c sum Re Tr U) at rest, 54 voxels, four strands: least level at c = 1.3: C2 a wall 16.6 and 11.1, lines 65,000 J a voxel (55,000 to 76,000 for levels within about 1,100 J of the least), net -63,000 J against a dark vacuum. Upper bound for the level, not exact for the share of the lines.
- **c5: ring sign turned over,** 54, 128, 250 voxels, walls alike and by area, prices 2 to 9 of two shapes: never one or two clean light ones, 3 to 19 under half a step where the lowest gets light. With + always one.
- **c6: plain two-state walls.** 0 clashes, all pairs of walls at a voxel count minus. A ring reads 11.9 / 13.3 further walls in a random port order, 7.3 / 6.5 in the best found. By hand: a closed ring has two walls at each voxel, so every wall rule passes it.
- **c7: hold round small walls** (foams without order): 5 to 6.5 % under 20 hops, 0.4 to 0.8 % under 2, but those walls cost some 560 to 730 hops to light and are lit 0.3 to 0.4 % of the time. Kelvin 73 and 109 hops.
- **c8: lock.** Many lines a wall, locked to tied pairs on odd: 729 levels the same to 2e-13. Strength survives.
- **c9: other three pair states handed on:** tied share 0.94 at half the strength, 0.39 at 0.9, 0.25 at equal.
- **c10: three moves in two orders:** sign is that of the loose half alone (-1, +1, -1, +1).
- **Rings of four, plain halves:** product at a corner -1, so at best two of three; 6 of 8 patterns of the three-rings lie equally low. That is 9CU's "each seam picks left or right".

## Reading of the texts
- 9PJ line 12 and its list: "the minus at a voxel". So 9PL's left column ("for all ends everywhere") misstates the older list. The scorecard still says "set by hand".
- "Half is now a part put in, older row got it out of whole units": too hard. In 9PL each voxel still holds whole units only; what is put in is what a wall ties.
- 9PL sec. 6 "The parts" states "whole units only" and "a half on each side"; sec. 7 leaves the first out.
- 9CU's bullet argues for ends that "have nothing else to trade" and leaves open the case in which trading plus and minus twice counts minus. That IS the checker's electron-positron case. So 9CU is not wrong there.
- 9PJ sec. 3 already says that the row can not run along light's own lines.
- Prereg names four lines that could hardly fail and four open ones; of the four open ones two held (Q2120, Q2121). Q2120's 14 to 16 was already there by head. 9PL and the living section do not repeat this.
- Strings: 9CM gives 1e-13 to 2e-12 at 3.5e-29 m. Kelvin with all on one seam 1.0e-11, wide string 3.4e-13; at 1e-31 m 1.5e-6 and 4e-8. Limit about 1e-10 for stable strings (arXiv 2404.02705, read through a page reader; weaker if loops decay otherwise).
- Sources opened through a page reader: arXiv 1807.07081 (needs an orientation of edges, no spin half on the bosonic side), cond-mat/0302460 (sign from the algebra of moves; a model in three dimensions).
- candidates.md closes with a line that asks challengers for further entries (AU-3). It is text in a file and not in my task, so there is no entry; R1 and NEXT touch the same matter.

Not done: strands together with their filling, a foam that flows, the lock from "whole units only".
