# C3. The numbers

**Verdict.** The numbers hold within their rounding, with three repairs: the page answers a 1 percent question with a 2 percent box, it leaves out lines of flux that wind round the box, and "simulations point to yes" is an inference, with no run of this box cited.

## Results
**1. "About 2 femtometers wide": STANDS ONLY IF the limit is 2 percent.** The open statement asks for 1 percent. The leak is about 16 p/T⁴ plus the winding lines. My totals (string tension (440 MeV)²):

| L (fm) | glueballs | winding lines | leak |
|---|---|---|---|
| 0.90 | 3.9% | 4.7% | 8.3% |
| 1.00 | 1.9% | 0.9% | 2.7% |
| 1.10 | 0.9% | 0.1% | 1.0% |

It falls below 2 percent at L = 1.03 fm (box 2.06 fm) and below 1 percent at L = 1.10 fm (box 2.2 fm). With the pressure table in place of my glueball sum, L is 1.05 and 1.14 fm. The choice of scale moves the boxes over 1.9 to 2.2 fm and 2.0 to 2.4 fm. Borrowed: glueball masses (2106.00364), a gas without interactions, and the Nambu-Goto string energy.

**2. "The leak number follows from the pressure of hot glue": FALLS as a full statement.** Published pressures come from wide boxes (1204.6184 uses at least 4 thermal lengths, this box has 2). Winding lines give about a quarter of the leak at 2 percent and more than half below 0.9 fm. They move the 2 percent box by only 3 to 4 percent.

**3. p/T⁴ = 0.0015 at 0.70: STANDS**, error 0.0001. The 2 percent point at 0.68 is a short extension of the table; the 1 percent point at 0.62 is a long one. 1801.03110 has 0.00086 at 0.70, but as an assumed glueball-gas start, not a measurement. My gas gives 0.00115. A factor of 2 in pressure moves L by about 7 percent, so the size is sturdy.

**4. "About 15 newtons" against "about 160,000": STANDS.** I get 14.5 N at 2.3 fm, 15.9 N at 2.2 fm, and 157,000 N for the measured pull. The floor starts at 32 widths, which is 74 fm, in a box 16 times wider still in two directions.

**5. Beta near 6 and near 30: STANDS.** 0.1 fm gives 5.93 to 5.96, 0.05 fm 6.38 to 6.42, 3.5e-29 m 30.0 to 30.4, 1e-31 m 35.0 to 35.3. Borrowed: the Necco and Sommer fit, which ends at 0.026 fm, then two-loop running.

**6. "About 700,000 numbers": STANDS ONLY IF** L = 6 at beta 5.7 (0.17 fm) and 2 percent: 12⁴ × 32 = 663,552. Even that is marginal, since 2 percent needs 6.1 steps. One percent needs 6.5, so L = 8 and 2.1 million.

**7. 6 × 10¹³ voxels: STANDS** (5.7e13 for 2 fm; 2e16 for a step of 1e-31 m). **"2 trillion kelvin": STANDS** (2.3).

**8. Beta up to 1/250,000: STANDS, and is about a million times too cautious.** My Monte Carlo of SU(3) on 4⁴ and 2×4³ gives these plaquette differences: 0.1(4)e-4 at beta 3.75, 0.9(3)e-4 at 4.0, 1.6(4)e-4 at 4.25, 3.9(5)e-4 at 4.5, 9.0(8)e-4 at 4.75. Below 4 the signal drowns in noise, so the crossings rest on a fit joined to the leading strong-coupling term, 960u⁸. The box L = 2, with 8,192 numbers, passes at 1 percent up to beta about 3.4 (3.2 to 3.6) and at 2 percent up to about 3.7 (3.5 to 3.9). This is a coarse grid and says nothing about beta 6 or 30.

**9. "Simulations point to yes": STANDS ONLY IF** the usual running of the coupling holds down to the voxel, 7e11 times below the end of the scale fit.

**10. "The same with numbers": BY LABEL.** SU3_explicit bounds `loneShare`, flux closed round a box of that length. It does not bound `pairCorr`, the two lone phases of the row above.

## Sentences to change
- "Simulations point to one about 2 femtometers wide, which is evidence and not proof." Replace: "Pressures simulated in wider boxes point to one about 2.2 femtometers wide, which is evidence and not proof."
- "The leak number follows from the pressure of hot glue." Replace: "The leak number follows from the pressure of hot glue and from lines of flux that wind round so small a box."
- "That is a box about 2 femtometers wide" Replace: "That is a box about 2.1 femtometers wide. The 1% asked for here needs about 0.62 and 2.2 to 2.3 femtometers"
- "The same with numbers: from 32 box widths on" Replace: "For flux closed round a box, with numbers: from 32 box widths on"
- "about 700,000 numbers" Replace: "about 700,000 numbers at 2%, or 2 million at 1%"

## Not checked
I did not do the 8⁴ with 4×8³ run, because its signal is far below my noise. I did not search for a published run of this box. In Lean, one test of mine compiled (`/home/user/audit72/tests/C3_first_distance.lean`): for L = 6 the first distance covered is 384 steps.
