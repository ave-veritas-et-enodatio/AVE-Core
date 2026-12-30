# Trying to refute the faults F1 to F11, LN-C1 to LN-C4 and the warnings (lines in place of the pointer, section 9CL)

All code of my own, in own/ (st.py, run.py, sym.py, six.py, fr.py, fr2.py, stat.py, near.py, net5.py, net.py, jit.py, cage.py, cage2.py, cage3.py, room.py, blk.py, cube.py; cov.py uses copies in rerun/). Nothing outside this folder written. The saved scripts were rerun by another helper (98 of 98 identical), not by me. Exclusion on the star: -44.184169 hop.

## F1, LN-C1: upheld, high
Text. Title, section 1, 9CL heading: "by itself, on one condition". The family is described ("one free phase for each port and each way in which the lines ... can stand"), so "stated nowhere" is too strong. What is stated nowhere is that the outcome hangs on it.
Redone, star, ten charges, level against exclusion:
| a crossing may | mine | checker |
|---|---|---|
| count a phase by the lines | 0 (1 start) | 0 |
| + place on the middle voxel | -0.1704, -0.1693 | -0.152, -0.151 (not run to the end) |
| + place on the neighbor | -0.0176 | -0.0176 |
| + both places | -0.7480 | -0.747 |
| move the charge among its four places, by the lines | -1.1686, -1.1689 | -1.166 |
| the same, odd or even only | -1.0222 | |
| the same, light's 1/137 in the lines' own energy | -1.1645 (rule gains 0.7463) | |
| move it without reading the lines | +0.6536 | +0.654 |
Ways out that I tried for the note:
1. "A phase that knows the place singles out an axis, which a voxel alike under its twelve turns cannot do." Half right. A phase that knows only the pattern (which every turn leaves alone) gains nothing (-1e-6) if read on the middle voxel, -0.1785 if read on both. But MOVES by the lines that are kept alike under all twelve turns (checked to 1e-12) still go to -1.1673 and -1.1642. So symmetry does not save it.
2. "The gain is only a better contact, which exclusion would have as well." For the middle voxel no: with any move or phase there that does not read lines, charges that exclude stay at -44.184169 (fr.py, fr2.py). For BOTH places yes in part: charges that exclude, with phases by both places, reach -44.627510, 0.443 lower. So of the 0.748 only 0.305 comes from leaving exclusion, and the checker's sentence "best excluding charges with place phases stay at -44.184169" holds for one voxel only.
3. "It is still exclusion." The note's own six-step swap: mean -1.0000 for phases by lines, +0.37 with the place on the middle voxel (95 per cent of the weight more than 45 degrees off), +0.32 with both.
4. "Exclusion is at least a resting place." No. Start on the rule and let the moves turn the charge by 0.01 radian: 0.033 hop lower already, first-order. From next to the rule the search runs to -1.169.
Filling: 4 and 10 yes. 8 only if a crossing reads odd or even; see NEW1.
The independent check of 9CJ (folders audit7/run/pointer and .../challenge-pointer) found the same fault there, and it was upheld there. So the second half of LN-C1 is right too, by reading.

## F2, LN-C2: partly, low
The counting is right: 381 spreads of ten charges, 1,056 hops into the middle between two of them, 1,056 phases. The result note does not say it; the test note does say that the lines "say how many charges the neighbor has". But a line does carry that number to the port, by Kirchhoff's law, so the sentence "a voxel that can read the lines takes up this rule" is true on the star.
The checker's closed block does not tell much: section 9CJ says phases by port and own count reach exclusion there too. So I took a net that tells: two voxels each joined to the same three, two closed rings, ten charges, lines odd or even, 739,024 states (net5.py). There a line is not the neighbor's count. Exclusion: -46.412733 with best signs, -46.467329 with best phases.
- each voxel reads its own lines: seeds 2, 3, 4, 5 end 0.000002 above exclusion with the best phases, seed 1 stops 0.037 above, none lower;
- each voxel reads its own number of charges: 0.175 above (one start; the earlier check has 0.117 to 0.122).
So reading its own lines is what does it. This speaks for the note, within the family of phases.

## F3: upheld, medium
fl_run.py descend/best: Lanczos steps for the state, then each phase set to its best value. The phases have no energy and no motion. The texts do say "start from random phases and go downhill", "going downhill ... can miss something", and 9CI says "Lowest is not the same as reached". Neither the note nor 9CL says that nothing in the model lets a voxel change its phases, while section 10 speaks of a vacuum that "went over from one to the other". Picture: "Left to itself".

## F4: partly, medium
Exact equality checked by own code on the cube (8 voxels) and on 3+3 voxels, random orders: rule = charges that exclude to 4e-14, without the rule off by 0.64 to 1.0. So the lines do supply the sign between voxels, and where it "sits" is a way of writing. Not disclosed at the sentence, but the head of the note, bullet 4, sections 9 and 13 and 9CL ("Put in", "What stands against it besides") list the own rule and that no two share a place, and section 13 says "that it reproduces them exactly is algebra".

## F5, LN-C4: partly, low
Disclosed: section 6 and 9CL say it is the cage of ten voxels. Not at section 4. Own cage: 0.941 at room 3, 0.988 at room 5; ten places of the balancing charge 0.945 to 1.006 (so that part of LN-C4 is harmless); random orders of the ports 0.82 to 1.40.
Endless net, stiff light (net.py): with one order everywhere a crossing by the first or the last port disturbs no ring, by the two middle ones 12 rings. By hand for ANY orders: a crossing is free only if its port is first at both voxels or last at both, so a voxel has at most two free contacts, the free contacts form single files, and the level cannot be under -2 against -4. So at least 2 hops, and 2 with one order everywhere. Pieces of 41 to 525 voxels: 1.32, 1.52, 1.66, 1.74, 1.80, 1.84.
2 hops are 5.6e12 GeV: still "some 10^12". The conclusion (electrons and W's could not both be) gets stronger, not weaker.

## F6: upheld, medium
Worse than stated: "half a unit of turning on each charge" is in the note's own list of what is put in, so the minus of a full turn goes in at the start and cannot come out. Section 11 names the link Q405 and the own rule, not the half unit; 9CL names none of them.

## F7: upheld, low
Own code: 192 levels, misfit 8.9e-15 with the rule, 8.9e-15 without, and charges that count plain have the same levels over the 32 patterns. The run with four charges (room for one) is empty: no charge can move, 32 levels at nought. What the 192 do support is the count, each pattern once. A piece that does tell: the cube, two charges, off by 0.68 without the rule.

## F8, LN-C3: partly, low
Q1802 has three parts. Rule = exclusion could not fail (I get it to 2e-14 at room 1, 2, 3 and 5 alike). The jitter and the 15 per cent could. So the line as a whole could fail; the split made for Q1803 is missing for Q1802. Section 13 says "algebra". LN-C3: wholly algebra are three lines, as the note says, and half of two more.

## F9: partly, low
Section 14 of the note does name it: "a ring with half a turn through it cannot end (by head: strings, which one can look for by gravity's waves)". Missing in section 4 and all of 9CL, and nowhere that neutrons and neutrinos would feel them. Wen 2003, introduction, has the quoted phrase (read by WebFetch in the paper; it is not in the abstract).

## F10: upheld, low
Mode sum on the endless net: 3.0505. The cage table comes back (0.088, 0.740, 0.913, 0.969). Made as restless as the endless net on the same cage in three ways, what is left at room 3 is 0.92 (lines cost less), 0.77 (weaker light), 0.36 (rings held harder, which is nearest to the endless net, where six rings share a contact and not two); 0.9 is then reached at 3, 4 and between 5 and 6 lines. So "from about three" is the cage's; four to six is a guess from this, not a result.

## F11: upheld, low
two_voxels() has no sign that depends on lines; its first line says that they cancel on this piece. The statement itself is true: with the rule's sign and the numbers at the line ends really in the matrix, one voxel keeps its crossing rule under a third, a half turn and the mirror to 2e-15 (cov.py).

## NEXT: partly
Right: do not build on "by itself"; expect something lower if crossings may move the charge among its places by the lines (1.169 against 0.754); a reason why a crossing may only count a phase is missing; 1/137 drops out (the note says so itself). To be changed: "on five voxels" - phases by own lines also end at exclusion on a second net of five with closed rings; "2 hops" is the least for any order of the ports, in stiff light.

## New
NEW1 (low). Table of section 7, "reads the number of lines", 8 charges: 0. Saved: -1.314e-5 hop in both starts, mine the same; swap factor there -0.98, not -1. So something else lies lower at 8 charges as well, by a hair. "With 5, 6, 7 and 9" should read "and, by 0.00001, with 8".

## Not checked
Whether the wider moves also win on a net with closed rings or in the endless vacuum. Pictures other than lines_are_the_pointer.png. The 1975 neutron paper, Yao and Kivelson, Levin and Wen.
