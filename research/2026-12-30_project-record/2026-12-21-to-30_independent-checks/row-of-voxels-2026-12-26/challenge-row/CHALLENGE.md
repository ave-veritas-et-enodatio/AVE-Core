# Challenge of the row check. Reasoning, in plain words

Own code in WORK/own (outputs beside it): a_rotor (rotor rows, crossing), b_store, b2_cross (storing contacts), c_tree, c_tree_store (end walking over 14-wall net, units in full,
one memory index for every arrow), e_seam (how strongly the ends hold the seams' signs, Kelvin), f_flat (straight rows, rings with one reversed contact), g_misc (stars, whole foams, strengths), h_short.
Rerun with other seeds and more states kept: rerun/second.py, second72.py (checker's two-apart walls). No engine, nothing followed in time.

## Checks of my own code against known numbers
- Rolling-free straight rows lose the half unit at twist/slide 0.4301, 0.4241, 0.4212 (6, 8, 10 voxels): the same numbers as note 9CB (0.430, 0.424, 0.421).
- S=2 chain -4.761248(1), free whole unit at the ends: Schollwoeck and Jolicoeur, cond-mat/9501115 (opened). Not White, as AUDIT.md says.
- The second-order balance gives exactly 1 on the cubic net, the known self-dual value (2g a wall; arXiv 1902.03908 has the first-order point at field 0.5 = coupling 0.5).

## F1
Text: the ledger's 194 J is "at light's speed", so it is what the end shows, not what a wall supplies. No joule in the ledger is taken from lowest-row overlaps.
Net with 14 walls all round, units in full, 4, 5, 6 voxels deep: at a wall's own move of 367 J the row is in its lowest state with share 0.81, 0.80, 0.80. 70 to 82 % of the moment on the end's half.
Because the excited rows help, 270 J a wall wins what 367 J wins with lowest rows only (1.96 J against 1.99 J contact units). So: wall's own move some 270 to 370 J.
"Not in its lowest state" is right for a fifth of it. New voxel with its arrow lies 904 J above, not 265 J. The kind stands. Medium.

## F2 and NEW-RUNAWAY
Both the note and the checker stop at two units. With U L(L+1)/2 and J L1.T L2 the standing up-and-down pattern alone gives U L/2 + L^2 (U/2 - J): no floor for J > U/2.
At 0.7135 U: 1: 0; 2: -0.40; 3: -1.17 to -1.22; 4: -2.4; 6: -6.0 U a voxel. So the row does not settle at two; it takes on units without end (until another price law stops it).
The crossing voxel in Q2086 was offered 0, 1, 2 only: at 0.7135 U three lies lower (-6.435 against -6.367), at 1 U four.
A price law that saves the ones: two > 3.40 U, three > 7.2 U, four > 12.4 U (rotor 3, 6, 10); and "none" forbidden: a row of ones with two free ends costs 740 J more than the same line with empty voxels.
Defence of the note: section 3 lists "one whole unit ... put in". True, so it is a hidden price of a put-in, not a false number. One voxel alone does not flip (453 J dearer), two neighbours do (-114 J).

## F3
By hand on Kelvin's net: lines on the six square walls only, units up and down by layers: every one of the 3 square walls a voxel gives -J, so 903 - 3 x 644.5 = -1030 J a voxel. Upper bound, one unit a voxel.
By search, all walls: at most -1460 (Kelvin, 16 voxels), -1420 to -1690 (no order). Stops at J <= 0.27 U. The checker's figures are safe but not tight.
Note says "that is not worked" (living) and lists it under "What is not shown", so disclosed as open, but its size and its kind (rings, 4 in 100) mislead.

## F4, F5, NEXT 4
Cost a wall 219.8, 70.7, 10.6, 3.2 J (12 voxels closed), as in the note's own saved files. Prereg section 4 says "can lower what a row costs, but never below nought"; the result's "nothing" contradicts it.
The branch's own section 9CM gives this same line a cost of 0.29 to 0.39 hop on a contact and says that lone electrons run free. So the demand of nought contradicts the branch.
Strength with which the ends that come and go hold a seam's sign on Kelvin (steps = pairs = 194 J, price 14 steps, exclusion put in): 5.0 to 6.5 J a seam (128, 250 voxels; 54: 2.8 to 3.8).
Limit 3.9 x that = 20 to 25 J a wall. Contact inertia 15 costs 20 J, 30: 10.6 J, 100: 3.2 J. So nobody has to pay down to nought. Rough: second order, costless-row bands.

## NEXT 5, NEW-CROSS
Middle voxel with one / two units above none: inertia 1: 67 / 218 J; 10: 2.2 to 2.9 / 6.6 to 8.6; 15: 1.1 to 1.4 / 3.2 to 4.3; 30: 0.28 / 0.85 J. Falls with the square of the inertia, the row's cost only in proportion.
Where a line is cheap enough to run free the crossing hardly cares, against moves of 194 J. And with none in the middle the four arms leave two equal lowest states (exact on a cross with equal arms).
So the reopened route is weak where lines are free. Q2085's sign there is -0.64, not -1.

## WAYS 1
Hand-over from lowest to lowest row falls with length: 0.22 (inertia 30), 0.19 (100) at 10 voxels, still falling. Next level 4 to 26 J. Net with 14 walls, inertia 15, 194 J a wall, 5 deep: share in lowest rows 0.58, the moment lags the end by two voxels or so.
Open, but no longer because of cost.
## WAYS 2
Left over at a voxel with k lines and L units is |L - k/2| (all 14 cases worked). L = k/2 leaves nothing at EVERY voxel, the end too. The half unit is gone. What works is the whole number next to k/2. Closed as stated.
## WAYS 3
With one unit held fast F3 still holds (it was worked with one unit). Closed as a cure by itself.
## WAYS 4
Three more rows (5, 6, 7), 32 states kept: moment on the free half 0.83, 0.34, 0.52. See second72.out for more states. Harmful, open.
## WAYS 5
Published: the random spin-one chain keeps its hidden order up to about a box from nought (transition put at W = 1.8 to 2, cond-mat/0206092; 0509646). Foam walls (1 % under 0.2) are far inside. Kind survives, no gap of its own. Closed for the kind.

## F6
Exact under "one unit on each voxel". Q2086 lets the crossing take two, and then nothing is left over at four lines. So the note uses two rules. Disclosed as open (prereg section 6, result section 8).
## F7
Loose halves beside a weak wall hold each other (singlet, about 1.1 times that wall), so they are not left over; only a very weak wall within some six voxels of the end shifts the half inward. Box-from-nought test is outside the foam's range. Low.
## F8
Prereg: contact = "what holds two neighbors of a row at their wall". So said for neighbours, silent on the others. Effect worse than the checker's three rows.
## F9 right. F10
7 % of eight-wall closed paths are strong-weak by turns past the known limit 0.6; three of ten failing had some 3 % chance. So it could fail, barely.
## RO-C4
Flat walls (roll = half the twist) have own-part 1 and evenness x/(1 - x/2): straight rows lose the half unit below twist/slide 0.69. So a straight flat row fails too: the weak twist does it, not the bends. "Any twisting above nought" leaves out the contact's own squares.
## F7, worked after the above (own/i_weak)
Even row of 11 voxels closed at the far end, one weak wall. With an EVEN number of voxels between it and the free end the loose half sits past the weak wall: wall of 0.06 after voxel 6: first six voxels carry 0.01 of 0.5;
after voxel 4: the sum is on voxel 5 and behind; after voxel 2: voxel 3 and behind. With an odd number it stays on the end (0.44 to 0.46 of 0.5). So it is one weak wall in the last six or so that matters
(1 % of walls under 0.2, so some 6 % of ends meet one, about half of them shift).
## F8, worked after the above
second72 (72 states kept) ran out of time with no output, so the three added rows of 30 (0.83, 0.34, 0.52 at 32 states) are not checked against more states. Rows of 10 in full (own/j_two, 21 rows): 0.03 to 0.84 on the free half with
line walls only, 0.14 to 0.91 with all touching walls, means alike: rows of 10 with foam's strengths are too short to decide. So: smearing on long rows seen in six of six at 32 states, not settled in size.
## What I did not check
The checker's flat-row runs on long rows (thr, theirs) beyond reading; Q2081, Q2085, Q2089; the light-electron lines.
