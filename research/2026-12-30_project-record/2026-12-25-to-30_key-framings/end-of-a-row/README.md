# The end of a row on neat foam: which contact leaves one light electron?

Quick check by the thread that keeps the framings doc, 2026-12-26, 04:31Z to 04:41Z. On paper, un-audited. For the foam swaps thread's question 258
(Grant's bond as one that turns the electron by half a turn at each wall, with its two states from a row of voxels, section 9CB).

**Put in:** Planck's constant; one whole unit of turning on each voxel along a line; the links between them; the price of an end; that two ends never share a place.
Grant's working assumption (no voxel has a state of its own) is used: the units of a row only have a state together.

## 1. What the count needs
Two yes-or-no choices at a wall with line n: the end itself crosses plainly (1) or with half a turn (i s.n), and a pair (end and opposite end) is made plainly
(the two halves cancel) or with that half turn. A contact without a hand allows no mix (section 9CB, by head).
Kelvin's foam, 14 neighbours, all walls of strength 1 (squares at 0.25, 0.5 and 2 do the same):

| End crosses | Pairs are made | What is light |
|---|---|---|
| plainly | plainly | nothing, unless an end costs nothing |
| **plainly** | **with a half turn** | **one electron, at rest, at a price of 14 steps. The next one wants 16 steps more** |
| with a half turn | plainly | whole lines of waves, at any price from 0 to 5.5 steps, none at rest |
| with a half turn | with a half turn | 18 alike, and only if an end costs nothing |

By hand: with C(k) = sum over walls of cos(k.n) and V(k) = sum of sin(k.n) times the unit line of the wall, the levels are the root of (E - C)^2 + p^2 V^2 for the second
case, (E - C)^2 + p^2 C^2 for the first, (E -+ |V|)^2 + p^2 C^2 for the third, (E -+ |V|)^2 + p^2 V^2 for the fourth. V is nought at 18 waves (16 if squares are twice as
strong), 9 of each hand. Scripts: `turned_or_plain.py` (4 s), `half_turn_bond_count.py`.
In terms of the electron's two halves (half an end and half a missing opposite end each) the second case is the known rule: each wall turns one half by half a turn one
way and the other half the other way, and the plain crossing ties the two.

## 2. Which hardware does that
A row's link across a wall is plain (voxels grown together) or half-turned (they roll on each other): r = 1 or s.n. Let the wall give a voxel that the line newly reaches
its unit BY ITSELF, lying straight across the wall (not turning about n). By hand for the ideal row: step = r (s.n), pair made from nothing = (s.n) r (s.n), row cut in
the middle = r.
- Rolling: step plain, pairs half-turned, both for a pair made and for a cut. **That is the one that works.**
- Grown together: step half-turned, pairs plain. Whole lines of light waves.
If the new unit follows the last voxel's turning instead (section 9CB's first column), step and pair are both half-turned (rolling) or both plain (grown together). Neither works.
Checked on exact rows of six voxels with random walls, links of evenness 1: shares 1.000 and 0.000 in all 72 cases. A step keeps 0.54 of its bare strength.
Script: `row_end_rules.py` (40 s).

## 3. Exclusion
The row doesn't bring it. But with half-turned pairs it isn't free: without it the levels are the root of (E - C)^2 - p^2 V^2, and the vacuum runs away before an end gets
light. So exclusion has to come from somewhere else, or this electron isn't there. (With plain pairs an end without exclusion can get light, with two states and no halves.)

## 4. Which line
The W ends one of light's lines like the electron and has a whole unit of spin. So the row can't run along light's own line. It has to run along the second one, which
electrons, neutrinos and quarks end (section 9CM).

## 5. Not shown
Foam without order (the second row's rule is the known one for a light wave of two halves on a net, Wilson's, so what was worked with it on uneven foam should carry over). Whether anything on a voxel can roll on its neighbour's: whole voxels jam at a
corner. Why a voxel on a line has a unit, and what the links cost and who pays. How strong the links have to be so that a fast end leaves no waves behind in its row.

**Energy** at 3.5e-29 m, per end at rest: in 14 steps, won back by its own moves 14 steps but for 8.2e-14 J. That match is the electron's weight, a measured number since 04:27Z.
The links of the row: not worked, not paid.
