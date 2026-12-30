# Challenge of the answer to Q2 (which vacuum lies lower on Kelvin's net of corners, 24 kinds)

Own code from scratch, nothing of run/vacuum run or copied (its nets, prices and tables were read). Opened: QUESTION.md, prereg.md, sections 9PL, 9PM, 9PN, scripts/fp_corner.py, fp_dark.py, run/vacuum.
Energies in p a corner, seam = 1, hbar c = 4/3. all.sh repeats everything.

## Verdict
Upheld with corrections. The full vacuum, the cap, the price, the levels, the 1.8 and the "no third state" all come out again by other ways. Wrong or too bold:
1. **Seams held to {dark, tied} spoil every number that rests on firm corners or few kinds.** That sampler forbids the halves of a lit seam to turn against each other between steps.
   At 24 kinds and the note's own F it costs nothing to speak of (0.1), at 6 to 30 times F it robs the dark vacuum of 5 to 6.5 p a corner.
   - "Corners held firmly at L = 0: only -3.2(1) in all" -> some -6.9 at P0 = 2.79 and -7.7 at 2.30. Still 20 p too high to matter.
   - "Turning may cost 7(1) times F" -> level at 6(1.5); at 8 times the dark one is lower by 3 to 6, not 2; at 6 times about level, not full lower by 1 to 1.6. Rim radius over 0.08 (0.07 to 0.11) of a seam. Full is safely lower at 4 times (by 3 or more).
   - Kinds needed at m = 0: 6(1), not 4.5(5), so "5 to 7" and not "4 to 6". Still far under the note's 10.
2. **"If the halves simply cancelled, these numbers would not change"** holds for the full vacuum at 24 kinds only. The dark one loses 0.3 p at 4 to 6 kinds and 4.5 to 5.5 p at 6 to 30 times F.
3. **The nearest other ring pattern is not 0.59 up.** That is the next one that repeats with 12 corners. On 48 corners cooling stops at patterns 0.18 up; in the endless net the cheapest wrong rings (a loop through 4 hexagons) cost 8.0 to 8.4 p in ALL, so there is no gap a corner.
4. **Ring order is lost some 0.04 p over the full vacuum, not 0.1.** So the lowest state without ring order lies 0.04 up, and 1.8 is the height of the plain average over ring signs, a choice of words.
5. Small: strict full column is 0.005 too low (coarse mesh): -27.432, -28.495, -29.262, -30.202, -31.002. Wrong square 5.3, wrong hexagon 2.0 (they: 6.0, 1.5). At r = 1 the group speed is 13 in 100 over light, not 12.
6. The floor -34.8 leans on "the plain pattern is lowest" (not proved). A floor that is proved for every ring pattern: -36.67, -36.57, -36.40, -36.02, -35.38.

## Checks, one by one
- **Table** (ed.py, own Jordan-Wigner): one seam, 1 and 2 kinds, all pair states or held, both tied states: -0.77136, -0.55364, -0.58570, -1.52991, -1.18392, -1.24409; chain of 2 seams -1.49378, -1.09846. The same to all digits as run/vacuum. Signs, tied state, whole units, F: read as in the sheet.
- **Cap** (cap.py): fourth order in k in closed perturbation sums: 0.751191962 along 100, 0.943578 (110), 0.984107 (111), 0.891233 (210). Third order nought. Fastest wave by 60 climbs over the zone: at 0.7512 none over light, at 0.76 phase 1.00016, at 1.0 phase 1.069, group 1.130.
- **Price** (turn.py: counting halves, no angles; third.py: mean over SU(2); agree to 1e-10): 2.7555, 2.7635, 2.7762, 2.8070, 2.8597. One more end at rest, own sampler, m = 0: -0.023(5) less the step's own +0.009 = -0.032(6). They: -0.037(7). Price 2.79 stands.
- **Full, product:** -27.4319, -28.4952, -29.2621, -30.2016, -31.0024 (mesh 8).
- **Full, own sampler** (dq.cpp, in step 0.05): box 12 -28.855(16) (they -28.849(27)); box 24 -28.906(16) (they -28.876(19)).
- **Full, a third way** (lean.cpp: exp(-lam F) on the product state, ALL pair states, no minus signs, strict for the box of 12): -27.94(4), -30.45(2), -31.14(1) at m = 0, 4, 8. They (held seams, sampled) -27.90(3), -30.49(2), -31.16(1).
- **All pair states sampled** (dq untied=1, mean sign 0.44): full -29.08(18) against held -28.88(1): gain 0.21(18). With one random ring pattern of 12 corners -28.05(14) against -28.02(1): gain 0.04(14). Their second order 0.094 fits, and "alike in both" holds to 0.2, no better.
- **Average over ring signs:** own draws, lead 1.846(50) (60 patterns of 24), 1.813(48) (40 of 48), full count of 8,192: 1.816 (m = 0), 1.837 (m = 8). Pattern by pattern, 5 own patterns, sampling adds 0.04(1) to the product's lead (they 0.02 to 0.06).
- **Started dark, 24 kinds:** -26.5(1) after depth 0.8, -27.4 after 1.6, frozen ring signs, half the seams lit: as they say. A lone seam at m = 0 gives -11.2; no dip near dark.
- **Third states** (third.py, hess.py): sea's own price from -6 to 9: one dip only, at 4r. Kinds split in groups, particle tied to its opposite on a corner (both ways, in turns, in groups), spins pointing: all cost more, stiffly. ALL second differences for uneven seams and prices in the cube cell: lowest 127.5 (seams), 0.80 (prices), all > 0 (they drew 24 directions). Firm corners: see 1.
- **Stiff turning** (seam1.py, chain.py, lean.cpp, dq): one seam, 24 kinds, all states / held: -5.56/-3.01 at 6 times (P0 2.19), -5.27/-2.27 at 8 (2.00), -3.84/-0.57 at 30 (2.30). Two seams at one corner hardly feel each other (+0.01 to +0.02 at 2 and 4 kinds; at 24 kinds +1.5, +0.63, +0.25 with 2, 3, 4 pairs let in, falling to nought). So dark = -11.1 at 6, -10.5 at 8. Full: strict -9.9(4) at 6, -3.9(6) at 8, -15.5(2) at 4 (dark -12.7).
- **Kinds, m = 0** (in p a corner; full = held, own runs, step to nought, less 0.16 to 0.17 for free halves by their second order; dark = lone seams with all pair states):
  5 kinds (P0 2.40) full -4.52(10), dark -4.56; 6 kinds (2.50) full -5.44(10), dark -5.36; 8 kinds (2.56) full -8.0(1), dark -7.13. Ring moves lower the dark one by up to some 0.4 more
  (held runs from a dark start: 5 kinds -4.76(14) against -4.59(5) from a full start, 6 kinds -5.66(12) against -5.61(4), all at step 0.05). So level at 6(1). With the halves held the same runs are level at 5 to 6.
  Free halves are worth 0.36 to 0.50 p a corner to the dark one at 4 to 8 kinds, 0.17 to the full one. m = 4: 0.06 and 0.05, m = 8: 0.02 and 0.02, so their numbers there stand.
- **Loss of ring order** (melt.cpp): one Ising spin a voxel on the dual net, own costs: change at wrong hexagons 0.02 to 0.04, wrong squares under 0.003, 0.03 to 0.06 p a corner.

## What is proved, computed, estimated
Proved: floor (floor.py): tr sqrt(q+q) <= tr of a cubic that lies over the root (margin tested on 2e6 points); it is linear in the ring signs. Computed: everything with a file named. Estimated: dark levels at 6 and 8 times F and at 5 to 8 kinds (sum over seams and their pairs, rings left out), so the level points.
Not done: price for stiff turning with free halves (their prices used); m = 1 and 2 beyond product states; boxes over 24 corners by sampling.

## Slips on the way
A first version of the strict sum in Python gave +2.6 (its count of the steps was wrong); thrown away, lean.cpp took its place and gives the product level at lam -> 0. The eight-kinds runs at the half step and with free halves were stopped for want of time.
