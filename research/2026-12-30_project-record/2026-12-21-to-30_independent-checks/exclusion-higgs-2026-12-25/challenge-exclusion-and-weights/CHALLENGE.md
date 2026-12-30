# Challenge of the faults for notch, onekind, ripple, byitself (and one from reruns)

Rule used: go to the primary text, redo the decisive number with own code (own/), look for a reading under which the note is right.
Severity: high = a conclusion is wrong; medium = a headline or an error bar has to be corrected; low = a clause is missing, or it is said close by.
Own code shares nothing with the notes' scripts except where rerun/ is named (copies, other random start). Nothing was stepped in time, no engine was run.

Result: 9 upheld, 8 partly, 1 refuted, 0 unclear. None is high in my judgment.

## notch
**F1 partly, medium.** f1.py, f1b.py, f1c.py, every placement on 6, 8 and 10 voxels. All figures of the checker come out (+0.637 -0.232; +0.526 +0.163; +0.323 -0.148; all turnless -0.588, -1.381, -1.926).
New: 12 voxels, one +0.456, touching pairs +0.285 and +0.230; the other block of 8: +0.842, +0.128. So a pair costs on 8, 8 and 12 and pays on 6 and 10. (6 and 10 hold an odd number of charges at half filling,
and there the all-turning block may not take its best ring pattern: it sits 0.168 and 0.055 above it.) If each newcomer comes alone and takes its lowest level, the first turnless one never gets in and the next is again a first one:
under that reading the sentence is right. It fails for pairs on some blocks and for larger patches on all. The section says in the same list that the medium would rather not turn.
**F2 upheld, medium.** f2.py: 4 voxels, 3 and 4 charges -7.583 and -11.314 (excluding -4 and 0), falling on to -22.6 at 8 charges; 6 voxels, 6 charges -14.645 (0); 8 voxels, 5 charges -10.299 (-6.828). The limit stands in the
note's "Put in by hand", but section 5 says that it does not do the work, quotes only the block of 8 at 2 and 4 charges, and leaves out its own saved block of 4. The part on two ports is right.
**F3 upheld, medium.** f3.py: with the minus on the pair all levels agree to 3e-14. Without it the half that counts is off by 1.94, 1.21, 1.78 (the other half by 1.06, 2.18, 1.36) for 2, 3, 4 charges. Not in either notch text. Row "The exclusion
sign", section 9CH and question 123 of the living document say it. The main claim (at most one on a voxel) does not need it.
**F4 partly, low.** f4.py, f4c.py: the block of 8 that the checker means comes out (0.509 at 88, 0.494 at 158 degrees). Three more blocks of 8 pass one half at about 162, near 154 to 158 and near 158 at the upper end, and are above it at 85.
From 90 to 150 degrees, the range of the fixed line, all five blocks of 8 stay above one half.
Block of 10: 0.450 at 90, 0.826 at 100, 0.437 at 150. Of the six lowest patterns on the note's block 4 have no and 2 have all six-rings half turned (f4b.py). Against the fault: the share of a whole state must
fall with size whatever happens (0.61 on 8 and 0.45 on 10 are 0.940 and 0.923 a voxel), so a fall under one half on 10 does not show that exclusion fades. The note says "on the block of eight" and "The endless net may have other limits". A window of
some 100 to 140 degrees stands on all blocks tried. So no fine trim is needed, but the edges 85 and 165 belong to one block.
**F5 upheld, low.** f5.py: on the note's block of four plain charges with the same signs have the same levels to 2e-15 for 1, 2, 3 charges; on the block (3,1) too, with the halves exchanged for 2 charges; on the six-voxel block used they are off by 0.55 to 1.0.
f5b.py: mixed hands on that six-voxel block, three choices, 1 to 4 charges: 5e-14. So the claims are right and only the evidence given for them is blind.

## reruns
**F2 partly, low.** True: no output of the second runs is saved and bi_mknote.py reads the paragraph from a file. But they can be repeated, since BI_SEED sets the start. With BI_SEED=2 on copies: closed nets of four for all four vacuums,
the first voxel on both systems, and one sum with four contacts: largest difference 2.4e-8, all within the 1e-7 stated. The openings (stopped at 520 s), the patch, the sums with five contacts and the nets of six I did not repeat. My own b6.py gives the block at 60 degrees as -38.967 against the saved -38.971.

## onekind
**F1 partly, medium.** k1.py, own tiles, own response: tiles of one 1.125, 1.25, 1.633, 2.449 at 1.25, 1.5, 2, 3; tiles of two 0.978 to 0.665 for 0.5 to 10; tiles of four 0.946, 0.799, 0.821, 0.832, 0.917, 0.965, 0.985, 0.976, 0.944, 0.854, 0.777,
0.650 at 0.5, 1, 1.25, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 10. Never above 1. The same code gives the author's 1.064 and 0.9845 for plain charges. And by energy (k5.py): the in-step product state lies at -8.05, -8.25, -8.86 at 1.5, 2, 3, a plain product of tiles of four with
nothing in step at -8.73, -9.19, -10.32. So the state from which the sentence is read is not even close to the lowest. Narrower: section 9 of the note and the table row of the living document do call it an estimate, and the note already calls light the weaker reason.
The correction strengthens that. At a swap of 3 the margin is thin (0.985), so "as far as tiles of four can tell" has to stay.
**F2 partly, low.** k2.py: fall 6 to 24 cells 11,246, 3,571 and at the balance 16 (-2.34e-2, -5.79e-3, -1.44e-3, -6.4e-4 at 6, 12, 24, 36: as 1/L^2, to nought). So no rest rate there either. The note says "Light's own field: only how the charges answer it", "on both sides of
the balance", "not joined yet" and "put in for itself". Only the title and "do it all" go further.
**F3 upheld, medium.** `degrees` is a number handed to the class and nothing in H moves it. An energy curve over the angle is a fair reading if the turn can give way, and "if its voxels can turn" stands in one bullet. But "the rule spreads by itself" and "takes the rule over
because it gains by it" need the angle to be free, and neither list of what counts against it says that this is assumed.
**F4 upheld, medium.** b1.py: excluding, all double contacts alike and the long ring at rest -37.1660; lowest -42.3320, with half a turn through all four double contacts; no turning -36.8390. Gain 0.082 a voxel at rest against 1.373. k4.py: chain of four 0.139 then 0.170. Star 0.754 stands.
"Small blocks" says that the figures come from a block of four, not where they come from.
**F5 upheld, low.** Levin and Wen, hep-th/0507118 (2005), page opened: massless gauge bosons and massless Dirac fermions from rotors. Earlier still: Wen, hep-th/0302201 (February 2003), "Quantum order from string-net condensations and origin of light and massless fermions".
The notch note cites that very paper. So 2003, not 2005 or 2011.

## ripple
**RIP-F1 partly, low.** Own arithmetic (r1.py) gives the same gains and windows. The bullet "The coat cannot do both jobs" itself ends with the one way round and points to section 6; section 9 says "but for the way round in section 6"; the last headline says that any medium that takes
no notice of the coat passes. Missing: the title and section 12 ("The measurements say that they are two things") carry no condition, and nobody says that the 783 GeV is no hurdle for a layer at the voxel's scale (3.9e11 GeV, 5e8 times), so that only the balance speaks against it.
**RIP-F2 partly, medium.** Own scan: common fit 1.96: -0.0325..0.0357; five: -0.085..0.089, electron -0.13..2.09; next place worse by 25.8, with the bottom quark at 2.8 GeV by 17.9, and then 0.364..0.454 opens at five; each kind alone at five: -0.121..0.141 and 0.367..0.458.
At five the line itself (within 0.04, electron 0.5 to 1.5) would fail. Narrower: section 5 does print the 26 and the 18, section 4 of the test note sets five for ruling out a way and no level for the window, and with 4.18 GeV the common fit has one window even at five.
**RIP-F3 partly, low.** 239.7 comes out, and -12, -26 and 14 lie inside. But the title, the third bullet ("what follows for the electron is a conclusion from likeness, and not a measurement") and the bold lead of section 9 say it. Two later sentences lack the clause.
**RIP-F4 upheld, medium.** ATLAS 2608.07332, opened: "is sensitive to the absolute values of the modifiers but has almost no sensitivity to their signs" for b, tau, mu; the top quark's sign is taken as known. CMS page opened: -1.11 to -0.89 also inside for b. A gain of -1 lies 0.38, 0.25 and
0.58 uncertainties from the sizes. "Heavier" for tau, muon and b is therefore not measured. Section 3 of the note says "up to its sign"; the first headline and 9HE do not. The three pictures stay out, since both signs were tried there.

## byitself
**BI-F1 upheld, medium.** b1.py, b2.py on the note's own block: plain, signs alike -37.573393; best signs -42.332021 if up and down are read along the cube axis x, which is exactly the level with both rules; -41.7285 along z (the axis the note used) and -42.0674 along a port.
With the ring pattern of the endless vacuum the excluding block lies at -37.166, that is 0.41 ABOVE plain. From the plain best signs the first voxel costs 1.596 (x), 1.17 (z), 1.40 (port), and at 60 degrees the block lies at -40.777, a climb of 1.55.
One number of the checker does not stand: the hill of 0.25 for each voxel on phase-averaged nets. He used two phases a way and a loose stop. With four phases a way (32 points, 12 classes, stop 2e-4; b6.py, b7.py) it is -9.891 against -9.985, 0.09 a voxel. With two phases 0.07 to 0.10 on three cases.
The sign stands: all voxels opening together climb a hill that grows with their number.
**BI-F2 upheld, medium.** Saved files and own linked sum (b4.py) agree to all digits: 0.0122, 0.0331, 0.0548, 0.1326 at swaps 0.5, 1, 1.5, 2; 0.0868, 0.0348, 0.0226 at stores 3.5, 4.5, 5. The cause: bi_mknote.py takes the range over swaps 0.5, 1 and 1.5 only and the sentence does not say so.
**BI-F3 refuted, low.** Title: "as far as two ways of weighing can tell: a vacuum whose charges exclude each other lies lower". First bullet of 9CI: "It is how the vacuum lies lowest, if its voxels can turn and no two charges share a place. Both of these are still put in." Same section: the hill, the patch,
"Lowest is not the same as reached", the half unit as open as before, one voxel built to carry it. Question 124 asks Grant whether lowest is enough. The words say what is shown. The store at the balance is named in section 8.

## For the record
Not repeated: the notch blocks beyond 12, the patch table, sums for plain charges with five contacts, tiles larger than four. Two pages (hep-th/0507118, hep-th/0302201) and the ATLAS and CMS pages were seen through a page reader.
