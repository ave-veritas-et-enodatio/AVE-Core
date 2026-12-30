# Check of 9CV, main question (can ordinary tied halves make two electrons exclude?)

Written after own_verdict.md (own answer first) and only then the test note, scripts, result note and living document.
All files named are in /home/user/audit24/run/cross. Times: 12:15 to about 12:50 by the clock.

## The short of it
- As a maker of the rule the idea is out: that conclusion survives. With one two-state half on each lit wall and with voxels that admit three or more lit walls,
  no pull and no tie gives a minus for every trade. Own proof, same identity as the note's section 5.
- The REASON in the title is not the reason. "One wall does not notice what crosses another" is true for a voxel with no lit wall. As soon as other lines pass, the pull ties the
  halves together and the order of two crossings matters. In make B the two ways of section 3 then count with OPPOSITE signs in about 1 of 10 choices of walls (two others lit) and 1 of 4 (four or six others lit).
  A voxel without any lit wall is 1 in 200 to 1 in 600 when 35 to 40 in 100 walls are lit. So the short reason speaks about a voxel that is hardly ever there.
- The number table "over a whole vacuum" is about two electrons that sit at the two ends of ONE line (the line runs through the very wall b by which the second one comes in).
  Over all starts the mean of make A is +0.50 at every density from 2 to 20 in 100. It is never -0.98.
- The second sentence of the title ("needs a part of the voxel that every crossing turns") is contradicted by the note's own section 8, which has a second way, and there are more.

## What I ran (own code unless said)
| file | what it settles |
|---|---|
| a_routes.py | two routes: +1 share, -1 exclude; fixed signs reach 2 of 3, 4 of 6, 49 of 91 pairs of walls; a pair part that reads only its own wall gives -1 for EVERY two walls of a dark voxel |
| b_routes_crowd.py, b_cross.py | the same two routes with other lines passing; b_cross uses the notes' own voxel states |
| c_trade.py, vac_all.py, c_means.py | one-voxel trade for every kind of start |
| net.py, cap2.py, cap2b.py, four.py | whole pieces of 4, 5, 6 voxels, at most two lit walls per voxel: do the signs of ALL moves fit share or exclude |
| kmaker.py, c_kstates.py | the same with halves of k states, and with pairs; second code for cap2 |
| c_rays.py, e_small.py, e_small14.py, e_ring.py, e_register.py | least makers |
| worm.c | how far two ends sit apart in lines at rest with equal weight per lit wall |
| rerun/halfties | copies of ht_dark.py and ht_arrows.py 5 2 like, rerun, came out as saved |

## Main question, my answer
Assumptions of the "no": (1) a half has two states and there is one on each side of a lit wall; (2) ties across walls cancel (or are the same with other axes at each port); (3) voxels with three lit walls take part;
(4) lines have no direction. Then with u+v+w=0 the three trades are -uv,-vw,-wu and can not all be minus, for one state, several, firm or soft. That says "not every trade", not "ends share", and not "no such vacuum could exclude".
Where an assumption is dropped:
- (3) dropped: at most two lit walls a voxel, plain ties. Every ring move and step on 4, 5, 6 voxels has exactly the signs of ends that exclude (30, 117, 610 states with 2 like electrons, 300 with 4 on six voxels) and not of ends that share.
  Two electrons: one lowest state in 58 of 58 draws. Reason: on such a voxel a half behaves as c+_s of one genuine excluding pair of places. But I checked the note's objection and it is right: no ring move of three walls and no step
  changes which two ends are joined by a line (0 changes), so only the two ends of one line ever trade. If lines may join and part (round four voxels, or by pairs), neither rule fits all signs any more on 5 and 6 voxels. So it is no maker either.
- (1) dropped, halves with k states: all one-voxel trades are exactly -1 up to k lit walls, all steps fit exclusion on 4 and 5 voxels, but the bare ring moves then do not fit. So a minus in every one-voxel trade is not enough for a vacuum.
- half unit given up (each half pinned by the pull) and a product state at the walls: one kept state for every set of lit walls gives all crossings the fixed-order sign, checked for 2 to 7 walls (smallest crossing .575 to .343).
So: ordinary parts can do it in principle, ordinary halves with cancelling ties do not do it as a rule that always holds. Whether a crowded vacuum with some clever pull has ends that exclude in the large is NOT settled by the note or by me.

## Faults
See the list handed over (F1 to F10); the same ids here.
F1 title/section 1/section 3: reason stretched from a dark voxel to all voxels.
F2 section 3: hidden condition. The pair's wall part is taken alike for dark->lit and lit->dark. If its sign turns with its OWN wall, the second way counts minus for every two of 14 walls: ordinary, local, hermitian, real. "Anything else that is ordinary and sits at a wall" is false.
   It does not make ends exclude, and its pair term cancels where dark and lit weigh alike.
F3 section 4 table, picture, section 1: only starts with wall b lit and a, c dark.
F4 "An electron runs free only from some 27 in 100": one table with a jump. Lines at rest with equal weight per lit wall let ends run free from some 3 to 5 in 100.
F5 title second sentence; "two such things", "what is left is of two kinds" (question 154): not complete, and the title names only one of the note's own two.
F6 "the mean is fixed whatever the ties": it is an identity for a swap of two halves in one cancelled state, not for the trade of the table. Own means for random firm pulls -0.06 to +0.35 where it should be 0; the note's own row B has -0.11.
F7 "four ports at the most", "the least is 64 states": holds if the crossing operators are fixed, of full strength and simply commute or clash. With a pull that knows which walls are lit a two-state part serves five walls (steps and ring moves, smallest .28) and ten for steps alone (.27).
   64 itself is right under those conditions (13+1 or 7+7; 128 if all 14 clash).
F8 ht_dark.py "checked with 500 ties": both ways are the same sum of the same three factors in another order. It could not have failed.
F9 "if ends exclude, the second way counts minus": true for pairs with one sign at each wall. On four voxels, one line each, steps and rings fit exclusion only while plain pairs count plus there. So plus at a dark voxel does not prove sharing.
F10 literature: a three-dimensional medium of ordinary spin-1/2 pairs with ends that exclude has been claimed (arXiv 1503.07271, read through a page reader only); section 12 does not mention it, and "whatever sits at the walls and however tied" can not stand beside it unqualified.

## A warning for the next step
A minus by hand and plain ties can cancel each other. On nearly empty voxels the ties already give a minus for the two ends of one line; a fixed-order minus on top turns that into plus (three lowest states in 17 of 58 draws). Whoever puts a part at a corner has to say what the halves' own sign does there.

## Directly verified / only inferred / not checked
Direct: everything with a file above. Inferred: that a pull with one kept state per set of lit walls works for 14 walls (found to 7 for wall marks, 10 for a two-state part with steps only; 14 not found in one short try); that a dyon or a framed line is a further maker (textbook);
the size of the coherent part of a reading pair. The price of one electron on 4 and 5 voxels (price.py, a_vac.py) does not tell the rules apart and I use it for nothing.
Not checked: sections 6 and 9, make C, exact choices of ports for B with one to three other lines (my samples agree: -0.12, +0.22, +0.34 with errors of some 0.05 to 0.1).
Slip of my own, corrected: my first six-voxel piece lacked two seams; all numbers here are from the full one (13 walls, 12 seams).
