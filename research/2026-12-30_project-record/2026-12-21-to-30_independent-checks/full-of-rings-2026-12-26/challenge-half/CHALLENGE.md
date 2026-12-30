# Challenge of the check "is the half there, and exact" (section 9PL)

All numbers here are from my own scripts in own/ unless said. 1 hop = 452 J, c = voxel's cost scale = 1 hop, K = hold, 16.9 to 18.25 hops.
Rerun: a copy of rg_corner.py, part `tied`, gives the filed text to the letter. Nothing was stepped in time.

## What I tried to break, and what stood
- One far-off end, cost on, uneven four-voxel piece, own code (one_end.py): each level twofold to 1e-13 at K = 1 and 16.9, standing and moving, step factor +1 or -1.
  Also with any other rotation in place of the half turn, with a ring switch 30 percent off, with a sign on each seam. It breaks for a quarter turn a step
  (1.2e-3 hop at K = 1, 4.4e-6 at 16.9) and for ties unfair to backward running (0.35 hop). With the cost nought all of these stay twofold.
- Side by side: c^2/(K n), n = seams of the wall between. Exact five-state wall: n = 2 0.0281 hop (the notes' piece 0.024 to 0.029), n = 4 0.0137, n = 6 0.0098.
  Kelvin's foam has n = 4 and 6: 4 to 6 J. The 11 to 13 J belong to a cut-out piece whose walls keep 2 of their 4 or 6 seams.
- Untied share on Kelvin, second order with the true seams: 3.7e-4 at K = 16.9, 3.2e-4 at 18.25. A one-voxel cluster counts one of a wall's two voxels and gets half.
- Own half of an end: 0.687 to 0.692 hop = 311 to 313 J; two on one voxel save 621 to 625 J (first order 339 and 678 J).
- Kind of step: second order can only shrink a step, by hand; the turn round a seam goes as 9 deg (c/K)^3 (kind.py), 0.002 deg at K = 17.
  Pair: second order acts through s_i.S_i S_j.s_j on the pair's own wall, of which the half-turned state is a level, so it stays half-turned.

## The signs (signs.py, explicit matrices)
- Literal rule (minus inside a voxel only): X on two walls of a voxel trade with a minus, XXX is minus its own mirror, iXXX is fine. One long row: X commute, XXX fine.
- Trade of two ends WITH a half: -1 in both. Trade of two ends WITHOUT a half: -1 under the literal rule, +1 in the long row.
  So "ends without a half do not exclude" (H2) holds in the script's bookkeeping only, and contradicts H5's own point. It is the hopping rule of Levin and Wen (cond-mat/0302460, eq. 4).
  The two bookkeepings agree only while every voxel keeps an even number of halves, so the whole-units rule is what makes the choice harmless.

## Mixed rings
Product trial at equal holds: ring value 1 a seam for either pure vacuum, 0.707 for the even mix. Inside a paired vacuum bare rings light 0.33 percent of walls at second order.
Both vacua stand by themselves and their energies cross: a jump. Estimate, not a proof for a large net.

## Blind rings
Best wave (0,1/2,1/2), -3.667 against -2.333: right. But mixing two such waves gives arrows of full length with the same energy for every mixing angle, so layers are one of a family.
Mean arrow nought: no overall "forward and backward".

## Ways not covered
1. K below J: the class of an end (two alike states or not) is discrete in a phase, so no "part". Published for flat nets (arXiv 1212.0593); for a foam by the same argument. Which vacuum wins there is open. The notes' K is 6 to 13 times J.
2. Lone half at price X: ends without halves are the cheaper kind if X < 0.69 hop = 311 J. One far-off electron cannot shed its half at any X > 0: that costs 2X + 0.75 - 0.69 hop.
3. Weaker or other ties: closed (one_end.py), if the tie is fair to backward running and the ring vacuum stands.
4. Vanishing wall: with line cost as 1/area and hold as 1/side the wall goes dark by itself: lit 0.05 at 1e-4 of the area, 0.0005 at 1e-6 (vanish.py). At rest only; the flow itself is open, and the note says so in section 12.
5. Threshold: jump, see above.

## Next step
- A hand on each seam alone takes nothing away (checked); only a quarter turn in the end's own step does.
- 4 J from place to place is small beside the uneven number of walls (10 to 22, spread about 2 walls of 194 J, some 390 J) if one price holds for all voxels.
  Published: weak disorder is harmless at a light point in the simple reckoning, but rare regions can spoil it (arXiv 2309.09857, read through a page reader; for disorder of the voltage kind, not of the price).

## AU-2, AU-5
- Inertia: the rings would still win with halves 42 to 46 times dearer (first-order cost). Exactness does not depend on it.
- Speed 4.309 pair units for steps of 0.5, 1 and 2; light at a price of 7, 14, 28 pair units. Light's speed fixes the pair (0.4286 hop = 194 J) and not the step.
