# Sheet E, own work
I have not seen the checked answers. Limits come from public papers. Unit: hbar c/s per part.

**E1 (sure).** Nothing. The lean adds -v.sin k to the beat, odd in k, so it cancels between k and -k. Noise stays 2.38760 per part (two waves).
Conditions: equal lean on all links along each axis, rows endless or closed in a ring, and the length of the vector v below 1. (0.6,0.6,0.6) already fails: length 1.04. Past 1 the sum is formally unchanged, but some beats are negative and there is no lowest state; summing |w| gives more. Walls add only a fixed end amount. An uneven lean lowers the noise slightly (order v^2). Checked with matrices.

**E2 (sure of numbers, given the convention).** h is the metric stretch: w^2 = c^2 g^ij k_i k_j, lengths change by h/2 (the detectors' h). Exactly equal volume means
- along rows: a = (e^h, e^-h, 1): **dE = +0.3559 h^2**
- slantwise: a1 = a2 = cosh h, plus 2 sinh h sin k1 sin k2 in (ws/c)^2: **dE = +0.3862 h^2**

With a = (1+h, 1-h, 1), or only the off-diagonal h, volume is not kept at order h^2: **-0.0421 h^2** and **-0.0118 h^2**. The gap is E0/6 = 0.3979. First order is zero. If h is the length strain instead, multiply by 4. Checked two ways.
"A small amount h" alone does not fix even the sign.

**E3 (sure).** Energy per volume u = K h^2/2, same h. Gravity's wave has u = (c^2/32 pi G)[(dh/dt)^2 + c^2 (grad h)^2 + (mc^2/hbar)^2 h^2], so
**(mc^2/hbar)^2 = 16 pi G K/c^2.**
1.92e-23 eV is 2.917e-8 per second, so **K <= 2.28e10 Pa** (1.14e10 if u = K h^2; 9.1e10 against length strain). E2 gives K = 0.71 hbar c/s^4 (slant 0.77). Same h throughout. A negative K is not a weight but a runaway.

**E4 (sure, given E2).** Powers of ten too much:

| s (m) | exact volume | 1+-h form (size only, wrong sign) |
|---|---|---|
| 1.6e-35 | 103.2 | 102.3, slant 101.7 |
| 1e-31 | 88.0 | 87.1, slant 86.5 |
| 3.5e-29 | 77.8 | 76.9, slant 76.3 |

**E5.** Top beat is 2c/s along a row, 2 sqrt3 c/s along the body diagonal. Slowness (group) is (ks)^2/8 times sum n_i^4, which is 1 along a row and 1/3 on the diagonal.

| condition | widest s, row / diagonal (m) | powers left |
|---|---|---|
| carries 1.4e15 eV at all | 2.8e-22 / 4.9e-22 | 50.2 / 49.2 |
| carries 2.5e15 eV at all | 1.6e-22 / 2.7e-22 | 51.2 / 50.2 |
| share 1e-15 at 1.4e15 eV | 1.3e-29 / 2.2e-29 | 79.6 / 78.6 |
| share 1e-15 at 2.5e15 eV | 7.1e-30 / 1.2e-29 | 80.6 / 79.6 |
| burst timing (GRB 221009A, quadratic scale 7.3e11 GeV) | 9.3e-28 / 1.6e-27 | 72.1 / 71.2 |
| air showers seen (scale 6.8e12 GeV) | 1.0e-28 / 1.7e-28 | 76.0 / 75.0 |

At the top beat the wave stands still, so the first two lines are far too kind. I know no timing giving 1e-15 at 1e15 eV: those sources are steady. Burst timing, carried up by the rows' square law, allows about 5e-12 there. The shower limit assumes electrons keep ordinary rules. Scaled to 1.4e15 eV it gives about 1e-29 m (guess).
**Honest "at least": 49 from carrying alone (48 allowing for E8's choice), 71 from timing.** 78 needs the 1e-15 assumption.

**E6 (sure; one partner per wave, same links).** What is left is hbar c/s^4 times (Mcs/hbar)^2 times 0.0222 h^2 (slant 0.0321 h^2), so it falls as 1/s^2. For 1 TeV: **69.8, 62.2, 57.1 powers** at the three E4 widths, and about 43 at the carrying edge. If the M^2 part is made to cancel too, about 37 remain at any width (likely). Heavier partners do worse.

**E7 (sure for long waves).** No. A shift u gives light h_ij proportional to q_i u_j + q_j u_i, plus a breathing part. That is three patterns: one along the way, two sideways shears. The stretch-and-squeeze part across the way is zero: the shift is a relabeling. If links respond in a cubic, not round, way, some leaks in for slanted directions, but always tied to the wrong patterns and at sound's speed. The two patterns need links with their own state.

**E8 (sure of the logic).** No. An ordinary crystal keeps momentum exactly at every point and still resists stretch: its sound takes the recoil, and sound cannot undo the across-the-way pattern (E7). Needed as well: no remembered rest shape. The energy must be unchanged under any part-by-part relabeling of place and time, with the cutoff following the stretch and no sound left to carry the recoil. Being direction-free is not enough: a fixed round cutoff still gives (2/15) E0 h^2.
Yes, E2 hangs on the cancelling:
- cancel per part or per volume: +0.356, +0.386
- cancel each link's first-order pull: -0.042, -0.012
- cancel as -E0 (sum a_i)/3: -0.440, -0.410

A round cancel shifts both alike, so it cannot null both: they differ by 0.0303. It saves at most 1.4 powers. Zero needs separate tuning of both.

**Would change this:** other waves' noise, rows that rearrange, or a cancel sharing the links' a_i exactly.

Sources: arXiv 2603.19020, 2402.06009, 2106.06393, 2310.10100.
