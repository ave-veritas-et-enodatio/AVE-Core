# V5: the other switches, the real materials, the electron on a foam

**1. Real materials that "have to miss" don't guard the program: FALLS.** T4 asks argon only for at least one miss. I broke it on purpose, and all tests stayed clean: argon with 7/5 for 5/3, its heat conduction times three, sodium's spacing times 1.5, its stiffness times ten or with the wrong sign, copper's ratio times four. Only a wrong stickiness was caught (T6).
Repair, tried in `fix.py`: name each miss and box it on both sides, within one point of today's: argon's heat +2.1, stickiness at 500 K -13.4, the 0.661 -2.1; sodium's stiffness -76.4; copper +7.5 and +9.6; magnesium oxide -38.9 percent. The rest has to hit. Then all six are caught.
Change "Four have a miss, as they should" to: "Four have a miss, but the test passes with any miss at all, so these four don't check the program yet."

**2. The electron on the uneven foam: STANDS ONLY IF the whole charge sits on one voxel.** The copy holds no derivation. This is mine.
- The voltage at a charge's own place differs from voxel to voxel: by 10 percent on the sweep's random foam, 5 after evening out. On the random foam it doesn't fade toward long waves (up to 6 voxels).
- So the electron's energy jumps, and it's thrown off its way. The length goes as one over voxel width, energy squared and spread squared. At 2.3e15 eV I get 0.4 to 1.3 mm at Planck's length, but 0.06 to 0.2 millionths of a meter at 1e-31 m. "A third of a millimeter" fits Planck's length, not the sweep's 1e-31 m.
- Counter-case: in known physics pairs spread the charge, and the 1/size growth becomes a logarithm ([arXiv 1310.5533](https://arxiv.org/pdf/1310.5533)). If that holds on a foam, only the electron's pace varies. I roughly get 3e11 to 1e12 m at 1e-31 m, still too short, and over 1e22 m at Planck's length, which passes.
- A static foam turns the electron and takes no energy by itself. Light shaken off its field matters far less: 9e7 m at 1e-31 m for differences of order one. That was my blind answer, and it missed the jump.
- Shown: spread and scaling. Guessed: a charge on one voxel, and the pace estimate. "Light gets by" holds for a bare wave only.

Replace "An electron's own field does, because ... (tests 6 and 9)" with: "An electron's own field does if its charge sits on one voxel: the Crab's fastest electrons would be thrown off within about a millimeter on voxels of Planck's length, and far sooner at 1e-31 m, where 7e14 m are seen. If pairs spread the charge, Planck-size voxels may pass. Nobody has worked that out on a foam."

**3. "No pure number moves by more than 4e-7 of the depth's effect": FALLS as a finding.** It's rounding. On our voxels it reads 1.2e-6, 4.1e-7 or 4.4e-6 as I change the program's step. By algebra it's nought whenever settings turn as their units say. Replace with: "If every setting turns the way its units say, no pure number can move. That's algebra, and doesn't show that a material does it. Near a mass our table has a reading for 1/137 only: -2.4 ± 3.0 parts in 10^9."

**4. T14 to T17.** T14 mostly repeats typed marks. T15 failed only when I broke the units, which T2 catches already, and its pass or "by hand" is a typed word. T16 passes with an invented entry of words only. T17 can fail (five wrong forms did), but a misspelt form slips through.

**5. One sort of part: STANDS, wording to mend.** Ten tied, nine tested, none hits: reproduced. "Mean distance 0.31" is a root mean square. The plain mean is 0.26, dice 0.25. Luck alone gives no hit 46 percent of the time. The ladder's part is 5.9e-31 m wide, above the sweep's own 3.7e-31 m limit for rows that stand still.
"67 yes-or-no answers": STANDS ONLY IF each count is drawn evenly from the 49 seen. Splitting off the neutrinos gives 47.

**6. A4, "It decided most of the answers": FALLS by count.** Replace with: "It decided 38 of the 108. Another 52 are known physics itself, which this switch can't turn."

**7. A1, A2, A9.**
- 46: STANDS as "at least 46". The paper names a comparable number of another sort.
- 2.2e-16: STANDS for light seen from afar. A clock alone gives half.
- A2, no reading for the other 16: FALLS for the strange quark (astro-ph/0209409, 2 parts in 10^9 since Oklo, jointly with light quarks).
- A9: STANDS ONLY IF the level is steady. The coil's nought in T17 is typed in.

**Standing section.** Borrowed: Maxwell's and Dirac's laws, first-order scattering, running strengths, Einstein's growth. "None hits": opposite tried with 59 to 65 stages, one hit from 63 on.

**Not checked.** Tests 6 and 9 themselves, sources of the material readings, the Crab's 7e14 m, the 70 and 80 boxes, sodium's sum.
