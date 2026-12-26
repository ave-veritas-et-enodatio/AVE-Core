# Can one part at each corner of a foam keep electrons apart, while the charge stays in a voxel, and would the vacuum bear it? Definitions and tests

**Date:** 2026-12-26, 13:54Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, written before the scripts were run. Paper sums only. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

**Tags.** *Kind:* a rule put into hardware, and what follows from it. *Where:* one corner (Q1868), small pieces (Q1872 to Q1874), whole foams (the rest). *How fast:* states at rest, nothing driven. *How strong:* in full where it says so, else sums whose errors are named. *Depends on the net:* on a foam at rest, where four seams meet at every corner. On no particular foam.

## 1. What is asked

Question 155. *My pick, not Grant's and not the coordinator's, who can both redirect it.* Section 9CV leaves this: two electrons are kept apart if two crossings act on one thing that minds their order. One small part does that for four ways in and out and no more (section 9CG). A voxel has some 14 walls. **A foam has one kind of place with just four ways, its corners, where four seams and four voxels meet.** So:

1. Can one such part at each corner make the rule, on every foam, for two, three, four electrons and in a crowd, with the electron's half unit of turning kept?
2. Does the vacuum bear it? It has to stay full of footprints (sections 9PM and 9PN), else the electron hangs on a leash.
3. Is the electron still one light thing, if its charge sits in a voxel and its half unit at one of that voxel's corners? What holds the two together, and who pays?

## 2. Words, defined

- *Corner, seam, wall:* where four, three and two voxels meet. *Second line:* the line of section 9CM that every particle with half a unit ends. **Here it runs along seams, lit or dark, and ends at corners.** Light's line runs through walls and ends in voxels, as before (section 9PA, question 143).
- *Net of corners:* a corner is a place, a seam joins two places. Its rings are the walls. A wall with N corners is a ring of N. Every place has four neighbors on every foam at rest.
- *Footprint:* the tied pair of half units, one at each end of a lit seam, that a half leaves when it steps along the seam. On a second pass it is taken away. *A corner holds whole units only,* halves of lit seams and of ends counted together. That input moves from the voxel to the corner.
- *Part:* a small thing at each corner with two states, which every crossing turns. *Third of a turn:* 120 degrees about the seam that is crossed, forward on the way in and back on the way out.
- *Reading rule:* no part at all. A crossing counts minus if, of the seams that stand before its own in a fixed order at that corner, an odd number is lit (section 9CL, for four ways). A pointer among the four seams does the same (section 9CJ).
- *Ring move:* all seams round one wall switched at once, as a round trip of a pair along them does.
- *Firmness:* what it costs a corner to hold whole units that do not cancel, L(L+1) times A, against K, what the vacuum pays for one ring's sign.
- *Units:* a *pair,* the strength with which a pair is made on one seam. With light's speed put in it is 3/4 of h-bar c over a seam's length, some 1,770 J in the widest voxel (3.5e-29 m), nine times that of a wall.

**Put in:** Planck's constant; light's speed as the one top speed; half units at corners that step along seams; whole units only at a corner; that an end keeps its own half, and that a step and the making of a pair leave the same state on a seam (all of these stood in section 9PM, for walls); the rule or the part at each corner; 24 kinds of particle with half a unit; each particle's price; steps alike on every seam; that a charge is held to a half at one of its voxel's corners.

## 3. What is known, and which numbers I had seen

*Not mine, and not new:* a part whose states obey Dirac's rule of signs at places with four contacts makes ends exclude (Ryu 2009, section 9CG). **The rule itself is in print for space cut into tetrahedra** (Chen and Kapustin 2018, <https://arxiv.org/abs/1807.07081>, looked up at 13:58Z): electrons sit in the tetrahedra, switches on the faces, one condition stands on every edge, and a hop flips its own face and reads other faces of the same tetrahedron. A foam is the mirror image of that: corner for tetrahedron, seam for face, wall for edge, voxel for point. *So the signs are not mine.* Mine is what follows for a foam of voxels, half units of turning along the seams, and what the vacuum pays. That ordinary parts can have ends that exclude goes back to Levin and Wen (<https://arxiv.org/abs/cond-mat/0302460>). *From this branch:* 9CA, 9CG, 9CJ, 9CK, 9CL, 9CN, 9CU, 9CV, 9GN, 9PA, 9PF, 9PL, 9PM, 9PN. "Both or neither" on odd rings is sections 9CL and 9CU.

*I had seen,* since 13:00Z today, with no line fixed: the signs of a ring for 3 to 7 corners by hand; the product of signs round a tetrahedron, a cube, a six-sided prism and Kelvin's voxel; on Kelvin's foam, steps as strong as pairs, the full vacuum lower than the dark one by 1.9 pairs a corner at 24 kinds (3.6 at an inertia of 0.4, 0.9 at 2.5; level at some 5.5 kinds); that 24 kinds pay 1.4 to 1.5 pairs for one ring's sign and some 17 to 18 for a seam that is shut; that they put 8 to 9 ends on every corner at any time.

## 4. By hand, before the lines

- **The angle.** Turn by 120 degrees forward about seam a and 120 back about seam b. How far that is in all depends on the angle between them: cos of half the turn = 1/4 + 3/4 cos(angle). At a foam's angle, cos = −1/3, it is nought. **So every way through a corner is exactly half a turn, and at no other angle.** The six ways have three axes at right angles. Two ways that share one seam have different axes, so one after the other in the two orders ends one full turn apart. Two that share none, or both, have the same axis. A thing with half a unit counts a full turn as minus.
- **Why it can not go wrong on a whole foam.** The four crossings of a corner count as four signs that trade places with minus. Then a ring move trades places plainly with every step and every other ring move, whatever the net. Round each voxel the ring signs multiply to one number that no setting can change. It is +1 for a tetrahedron. Cutting off a corner adds a wall and one odd corner and leaves it alone, and so does every other cut. *So the first three lines below could hardly fail. They test my scripts.*
- **Both or neither.** Closing a ring forward against backward: the part gives a minus for each corner, the footprints give a minus for each seam. On a wall with an odd number of corners either alone cancels itself. Together they add.
- **A swap** of neighbors turns two corners and a seam into three corners and a three-sided wall. With the reading rule there is one vacuum before and one after. With a part of two states there are 4 states before and 8 after, and a half unit can not come alone. So the part needs a foam that stands still, the reading rule does not.
- **What could spoil it.** Halves at a corner also like to cancel among themselves. If a corner is firm, that makes ties inside the corner, and ties plus a minus can turn exclusion into sharing (section 9CV). A corner's turning gets softer with the crowd on it: with 9 ends and 2 lit halves on it at any time, a rim that is a light ring asks for some 0.45 pairs times L(L+1), so A/K is about 0.3. In my small pieces a seam is held some four times less firmly than in the sea, so they are the harder case.
- **The vacuum.** A corner has four ways, half of them lit: two halves cost 1.5 A. A voxel has 14, half of them lit. The drive is the same count of kinds. So seams should ask for some third as many kinds as walls.
- **One price for the whole foam.** Every corner has four seams, on every foam. So with steps alike the wave that is the same everywhere is a state by itself, and one price serves. A charge in a voxel with its half at a corner has three seams and three walls to go by, again everywhere. *On voxels the number of walls goes from place to place,* and that throws an electron off its way (section 9CR) unless each price is the voxel's own steps added up (section 9CS).
- **The two ends.** The charge need not move for a round trip along a wall's rim, since all corners of the wall belong to that voxel. Pairs are made with both charges in one voxel. What holds the charge to its half is a contact at the corner, worth some 11 of a wall's steps and one of a seam's if W, neutrino and electron are all light by their own match. *Nobody pays for a contact, it is hardware, and the match is set by hand, one for each particle, as before.*

## 5. The lines, fixed before the run

*Which decide:* **Q1873, Q1875 and Q1876.** *Which could hardly fail:* Q1868 to Q1872 and Q1879 (they test scripts and pictures).

**The rule**
- **Q1868.** A third of a turn forward and back makes all six ways through a corner half a turn, to 1e-12, at the foam's angle. Off by one degree in the angle it misses.
- **Q1869.** On Kelvin's foam and three foams without order, some 50 voxels each or more, with part and footprints: all ring moves agree with each other and with every step, each squares to +1, the product round every voxel is +1. Over is one two-state part a corner. With the reading rule and footprints the same, and nothing is over.
- **Q1870.** With the part alone, and with footprints alone, every wall with an odd number of corners closes with opposite signs forward and backward. In foams without order that is over 40 of 100 walls.
- **Q1871.** On a real swap in a foam without order, the reading rule takes one vacuum to one vacuum, on every place where I try it, and all signs of the new foam agree again.

**Many electrons, in full**
- **Q1872.** On one four-cornered voxel with steps, rings and pairs of any number, nothing turning: the lowest 20 levels for charges 2, 3 and 4 are those of halves that exclude, to 1e-8. With a minus put in for each trade all spins alike lie lowest, for 2, 3 and 4 electrons, in every draw.
- **Q1873, it decides.** With turning at the vacuum's own firmness, A/K = 0.3, and steps of 0.6 K, on a four-cornered and a six-cornered piece: with an extra minus all spins alike lie lowest for 2, 3 and 4 electrons in at least 9 of 10 draws. And two electrons that trade places have the sign of ends that exclude, with at least half of the size.
- **Q1874.** How firm a corner may get before that sign is lost: at an A/K between 1 and 10 on both pieces, so at least three times what the vacuum has.

**The vacuum**
- **Q1875, it decides.** Kelvin's foam, 24 kinds, steps at light's cap, a corner's turning that of a ring with a rim (root of m squared plus 4 L(L+1), less m, in h-bar c over a seam) with m = 0, 1, 2, 4, 8: the vacuum full of footprints lies under the dark one by more than 1 pair a corner at every m.
- **Q1876, it decides.** The same on three foams without order, with five-sided walls, at m = 0 and 4.
- **Q1877.** The two are level at fewer than 10 kinds at every m on Kelvin's foam. *(Walls take 16 to 18, give or take 3.)*
- **Q1878.** No electron wave outruns light on Kelvin's net of corners as long as steps are under some 0.7 to 0.95 of a pair.

**The electron**
- **Q1879.** On Kelvin's foam and on three without order: one lowest state (two with its spin) for the bare half, and one for a charge in a voxel with its half at a corner, alike at every place to 1e-10. The next level lies up by what the box's longest wave asks.
- **Q1880.** Its speed is the same in all directions, to 1 in 100 on Kelvin's foam and to 5 in 100 on foams without order, and the longest waves of those foams keep their momentum, to 9 in 10, with one price for the whole foam.

## 6. What this can not show

- That our vacuum is built so. Everything here is a rule that is put in at a corner and what follows from it. *If it all holds, exclusion is still set by hand, but as one small local part and no longer as a law for the whole vacuum.*
- Why halves would run along seams while charge goes through walls.
- The balance beyond sums and trial states. A second lane has to work it on its own.
- The weak force, weights, thirds of a charge.
