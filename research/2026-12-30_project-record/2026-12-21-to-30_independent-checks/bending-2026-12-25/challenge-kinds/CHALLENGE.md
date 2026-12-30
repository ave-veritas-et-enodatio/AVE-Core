# Trying to refute the check on "the other kinds of waves" (bend.md, 9UD)
Own code: smooth_own.py (sympy + explicit wave pairs), own_foam.py (rooms by a simplex integral, own transport, own hop and two ties; bent walls from a copy of bd_lib), own_bend.py, own_slide.py,
row_right.py, own_row.py, own_cube.py, strength2.py / strength3.py (copies of bd_bend.alone and of the checker's slide_l.full with the strength changed), proper.py, sums2.py. Outputs beside them.
(strength.py and the first part of strength2.py ran on two threads by mistake: the one-thread setting came after numpy. Stopped, rest rerun on one.)

## What came out the same
- Smooth space, unit K^2/(480 pi^2): bending 20, -5, -5+30 xi (by rate) or -5-30 xi (by wave number); sliding 12, 3, 1; count held -20, +5, 5-30 xi. All as the checker has it.
- Foams (0.8): bending of the tied electron +0.0587(13) at tie 1, +0.0154(10) at 0.5, sliding 0.0160 and 0.0653. Checker 0.061, 0.017, 0.0160, 0.065. Light re-fitted from its files 2.17(7); sliding 3.51 and 3.40.
- The level follows wall over room: correlation over foams at one bend -0.99, with contacts -0.5.
- Cubic net, own sum by layers: 0.0663 for bending (note 0.0667), right sign, and a standing stiffness of 0.36 h^2 a voxel.

## What did not hold
1. **The row is another operator.** With a wave number k along the row the levels are +- sqrt(sin^2 k + sv(D+i(W-M+1-cos k))^2). The checker takes sv(D+i(W-M+1-e^{ik})), which adds sin k to D (check on one foam at k=0.98: 319.861 direct,
   319.861 by the identity, 315.074 checker). It has false levels at nought (0.01 at k=0.98), and the sliding sum then jumps to 23 on a finer grid of k. Put right: bending 0.056 to 0.057, sliding 0.0181 (checker 0.061, 0.0207). Harmless for the tables at tie 1.
2. **The tie.** The electron's bending share turns sign at a tie of about 0.3 (-0.015 at 0.1, -0.001 at 0.3, +0.059 at 1 in kappa). Sliding: 0.84, 0.32, 0.16, 0.065, 0.016 at ties 0.1, 0.2, 0.3, 0.5, 1. Same with area over gap.
   A row (reach 0.9) at tie 0.5: 0.080 a place, so 24 rows of 14 or 28 slide 27 or 54. Under a tie of some 0.37 such a row is not clean (the project's own rule: odd waves from three times the tie), so weaker ties are left out for rows.
   So "electrons do not outweigh light in sliding" and "adds little" are true for ties near 1 only. The project uses 0.1 to 1.
3. **"Twelve kinds like light" at 1/137.** 80 to 90 per cent of light's sliding share sits on walls about to close, where whole lines decide, and that goes with the charge squared. At 5.6e12 GeV (3.5e-29 m) the known strengths are 1/36 (8 kinds),
   1/42 (3), 1/71 (1) by one loop (they give 1/113 for charge; the project says 1/104 to 1/113). Sliding 1.55, 1.72, 2.40 in place of 3.33, bending 1.32, 1.37, 1.50 in place of 1.63 (+-0.1).
   Twelve kinds: bending 16, sliding 20, mismatch about 4 (+-1), and not 20. That is about 2 times light alone and not 12. With plain springs in bending and whole lines in sliding the sign would even turn (26.5 against 20), which shows that the mixed count is not usable here.
   Assumption: a line of the strong or weak push counts like one of light with its own strength. Not checked: the group factor (4/3 or 3/4), walls that act on each other.
   With 24 tied electrons, one place: 3 times. With rows of 14 or 28: 17 to 21 or 32 to 40 times (ties 1 and 0.5).
4. **96 against 384** is the rule 8 light = 8 halves + 6 plain (uncoupled). The rule "as many boson waves as fermion waves" gives 28 against 90. Both miss.
5. **Bent laws of rates.** A wave whose rate is not in proportion to its wave number also feels the change of its length; with that term 1.02, 0.32 and 7.2, not 1.08, 0.35 and 7.9.

## Fault by fault
- K1. Text is there, in three places. 15 = 15 stands for smooth space with one shortest wave. But 9KD, which the row cites, defines partners on a net as having the same hop and grip, so the same rates. Then bending goes to nought, sliding adds, and the sentence is right for voxels, which the note is about. Partly, low.
- K2. Text is there. Section 5 of the note says itself that a match for light alone is not enough, and section 11 that other kinds are not worked on foams; the lag and 2e-27 m carry no such mark. The checker's factor 12 falls (point 3). Partly, medium.
- K3. -0.42 needs 45 halves and no coupling. "By rate" is no condition for it: without coupling both cuts give -5. A given count is excluded by the text ("cut at one shortest length"). "Nearly cancel" stands: at most 3.3 against 22 to 26. bd_smooth.py names 45 halves, the text does not. Partly, low.
- K4. For smooth light (rate = wave number) and any weight the ratio is 5/3 exactly, and the line is about that. The note says in sections 1 and 4 that without a state of rest the ratio is one. Only the sentence is too wide. Partly, low.
- K5. True of a coupled Higgs. But the coupling moves both shares by the same amount (30 xi u in smooth space, 0.0193 on foams), so the mismatch does not move at all, and the size is 0.08 against 20 to 40. Partly, low.
- K6. The tag names light's rates and is right for them. Section 5 uses smooth seas, no net. The saved -5.8 and -78.5 are there (each in its own cube). Partly, low. But see NEW-SPACING.
- BE-C6. Sums right. Not a covariant cut (that gives ratio 1): a cut in space. "Every kind gives the same half" is nowhere in the note, which says each kind has two numbers of its own. Halves outweigh light in bending, in sliding only for weak ties. Partly, low.
- BE-C10. Cube right along an axis: confirmed. Body-centered wrong: only from the earlier check, for one direction, not redone here. The standing stiffness is named in the note's table (section 7) without its price: 0.71 (cube, own), 4.3 to 8.5 (earlier check) give a lowest rate of 2 to 8e31 a second at 3.5e-29 m, so no wave of 100 Hz runs at all. Upheld as a price that the note leaves out, low.
- NEXT. 1 and 2 hold for ties near 1 only; 3 holds with whole lines, with plain springs rows of 14 leave a plus; 4: sums right for the proper-time cut, other such cuts can give other signs; 5: right, but any smooth set with as many boson as fermion waves does it (coupled plain waves), not only the pair.
- NEW-SPACING. s is the cube of a bubble's room (15 neighbors). 3.5e-29 m is the most that four ports allow, from one four-port voxel to the next, a cube of 4.04e-29 (9UB). A bubble's room holds 6.54 four-port voxels, so on the same corners its cube is 7.6e-29 m. The lag there is 4.7 times less: 430 to 630 times the limit. So the figure in metres does depend on the net, and Q1451's "over 1,000" holds for bubbles of 3.5e-29 m only.
