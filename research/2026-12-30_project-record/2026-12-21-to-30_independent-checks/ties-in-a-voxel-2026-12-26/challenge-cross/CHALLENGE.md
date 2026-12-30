# Challenge of the check of 9CV (main question), 2026-12-26, 12:50 to about 13:25 by the clock

All files named are in /home/user/audit24/run/challenge-cross. Own code unless said. Copies that were rerun: rerun/halfties (the note's), rerun/chk (the checker's).
Nothing was changed outside this folder. No engine, nothing stepped in time. Two of my own early runs were stopped by a name pattern (pkill on this folder's name, then kill on `python3 vac.py|routes.py`);
the process lists just before showed only my own runs under those names. From then on I stopped by process number.

## What I ran
| file | what it settles |
|---|---|
| one.py | own one-voxel trade; gives the note's row A (-1, 0, +0.20) for starts with b lit; a or c lit +1 (0.8 by mean size), a fourth wall +0.5 |
| vac.py (vac.txt, vacB) | mean over a vacuum by which start is counted, also with the second electron's own odd count |
| routes.py (routesB.txt) | pair way against step way with other lines passing, A and B, with weights |
| net4.py, net4s.py, net4t.py | four voxels, one line each: signs of rings, steps, pairs against ends set up as operators (net4t is the right one; the first two put the reading sign on the wrong side of a removal) |
| means.py | swap identity against the table's trade; make B's spread over all choices of ports |
| marks.py | wall marks 2 to 5 walls; a two-state part with a pull that knows the lit walls |
| turned.py, pulls.py, pulls2.py, brute.py | is there ANY pull with a minus in every trade: yes for 3, 4, 5 walls, if two lone halves need not cancel plainly |
| ringread.py | rings whose sign reads the lit walls, with blind steps |
| rerun/chk/q1863.py, ref.py | make A, two electrons, 4 and 5 voxels, by sectors of the whole spin (checker's Net code, my driver), and the yardstick for sharing and excluding bare ends |
| rerun/chk/worm | checker's program, other settings, also without the limit of two lit walls |

## ANSWER: narrower than stated
1. The proof needs one more assumption that neither the note nor the checker states: two halves alone on a voxel cancel PLAINLY (same axes as the walls' ties). Only then are the three amplitudes u, v, w parts of one vector with sum nought.
   A pull that leaves two lone halves in another common state escapes. Found by search, any one state for each even set, any two for each odd set, walls plain:
   three walls: every trade from every start <= -0.62 (floor-normalised; -0.81 plain) ; with the pull unchanged when time is turned round -0.46 (-0.50) ; four walls: -0.23 (-0.25), -0.11 (-0.13) ; five walls: all 630 at most -0.16 (one run, not checked by a second code).
   brute.py keeps every half explicitly and confirms 3 and 4 walls. With "two cancel plainly" the same search never gets below nought. So the identity is right and its reach is overstated ("for any pull", "No other pull does better", "Turned ties do not get round it").
   The trades are then minus but not -1, and overlaps are small (0.01 to 0.13). It is no maker, only the end of a proof.
2. "Practical verdict survives" is not shown for make A. The note's own table.txt says for Q1866: make A, 2 more lit walls at each voxel: both in 10 of 10. The result note prints only make B's 7, 8 and 4 of 20 and says "misses".
   Q1863 for make A: stored spin is 0 as it is and 1 with the extra minus in 60 of 60 and 8 of 8; a spin-one level has three copies, so the count of 2 is the solver's. My sectors: 4 and 5 voxels, steps ten times the rings, both signs: one state in 48 of 48 as it is, three with the extra minus in 48 of 48.
   The yardstick is sound there: bare ends that share would give three in all these draws (ref.py: symmetric places lower in 96 of 96).
   Against it: one-voxel mean +0.5, and the hidden label. So for make A pieces say "exclude" and one-voxel averages say "not cleanly". Open in the large.

## F1, TW-C2, AU-1
Section 3 names the dark voxel and "as long as one lit wall leaves the voxel nothing to choose". Title, section 1 and lines 246, 1450, 2573 do not.
New: for make A the two ways are EXACTLY alike in any crowd (+1.000, 0 to 6 other lines, p and q dark or lit). Reason: a half added to a cancelled set is already in the lowest level, so the pull does nothing between the crossings.
For make B minus in 11 to 32 of 100 choices, which carry 4 to 20 of 100 of the weight; mean +0.56 to +0.86. So the short reason survives for A and on the average for B, and is no theorem for B.

## F2, AU-5, AU-6, F7
- Table: only starts with b lit and a, c dark. Every start, parity of the first voxel only: +0.50 (A), about +0.3 (B). With the second electron's own odd number too: A -0.60 at 0.1 in 100, -0.20 at 0.3, +0.21 at 1, +0.36 at 2, +0.49 at 10. So the checker's flat +0.50 leaves out that neighbors in a nearly dark vacuum sit on one line; below some 0.5 in 100 the rule is there.
- Make B, one other line, all choices: mean -0.114 (note: -0.11), but 33 of 100 choices below -0.9 (42 by weight), 25 above +0.9.
- Swap identity to 1e-16; trade of the table -0.30 to +0.35 for 40 pulls whose even sets all cancel. 24 of 64 random positive pulls did not even give spin nought for four halves (star patterns).

## F3, WH-C1, AU-3
Title against sections 1 and 8: plain. Third maker already in the project's own document: a line's end beside its partner line's end (9CN: excludes, nothing put in; 9PK: no light electron). Wall marks: right signs, smallest .576 .508 .439 .394 for 2 to 5 walls; one may call it "reading by way of the pull".
Rings that read, steps blind: overlap of a blind step with the lowest ring states is exactly 0 without a cost per wall; with cost mixed signs. Reading steps: -1 everywhere. So reading rings are no third kind by themselves: steps must read as well.

## F4, TW-C1, F5, AU-2
Pair part M with dark->lit +, lit->dark -: hermitian, real; pair way/step way -1, +1, +1, -1. Mean sign dark - lit = 0.26 at 37 in 100 lit.
Rank count: the four-row columns (v, w) must be at right angles, so four walls at most. True for the same pair part in both directions; with M there is no limit.
F5: charge 2, up to 4 ends, 4 voxels: excluding ends with a reading pair, 0 clashes (own code). But the same rule clashes in the neutral piece of 4 voxels, and on 5 voxels with charge 2 nothing fits (own code for 4, checker's scripts for 4 and 5). The checker did not say so.

## F6
Checker's program: far/near 0.50 at 1.8 in 100 lit, 1.0 at 3.5 (at most two lit walls); no such limit: 0.76 at 2.8. The note names its source (check of 9PL) but not the condition.

## F8, AU-7, WH-C2
64 is the least for fixed full-strength crossings: take out one crossing, the other 13 must all clash, 2^6. 128 if all 14 clash. With a pull that knows the lit walls and two states: 4 walls .664, 5 walls .288, 6 walls .06 (rings' two-wall changes in); steps alone 8 walls .40, 10 walls .24.

## F9, F10, rest
halves(Hp,Hq,Hp,Hq,K): same three factors; the script's own remark says "the same sum, in the other order". arXiv 1503.07271: "due only to the rearrangement of dimers" is there (page reader), the model is one of electrons (Hubbard) in a limit.

## Not done
No vacuum in the large. Five-wall pull not checked twice. Sections 6 (price) and 9, make C not looked at. 27 in 100 not recomputed.
