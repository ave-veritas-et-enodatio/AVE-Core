# B1: light, electron, positronium, muon mu1 to mu6. Own sums before the page exists

Scripts, all in this folder: s1_alpha.py (magnet to 1/137), s2_ps.py (positronium), s3_mu.py (muonium, muon weight), s4_light.py (light), s5_amu.py (muon magnet), s6_parts.py (which part). Miss = (reading minus sum) over both uncertainties together. A = no quarks, B = with quark loads.
OWN = worked out here. EVAL = published closed formula, evaluated here with setting 1 and the electron's MeV. TAKEN = number taken over.

| row | sum A | sum B | reading | miss A | miss B | own or source |
|---|---|---|---|---|---|---|
| li1 | 0 | 0 | below 1e-18 eV | in | in | nought |
| li2 | 0 | 0 | below 1e-35 e | in | in | nought |
| li3 | 38 to 39 nb | 78 to 80(8) nb | 120(21.8) | +3.65 to +3.70 | +1.7 to +1.8 | B TAKEN 2008.05355; A = B times 0.489, OWN (loops with weights, lead flux) |
| li4 | 2.48 | 2.48 | 12(17) | +0.56 | +0.56 | EVAL, first-loop formula |
| li5, cos under 0.90 | 1 | 1 | mean ratio 0.987(10 to 13) | -1.1 to -1.3 | same | OWN mean of 1302.3415 table 2.4; chi2 10.7 for 8 |
| li5, cos under 0.9613 | 1 | 1 | mean ratio 0.970(10 to 13) | -2.3 to -3.0 | same | OWN; chi2 9 to 12.5 for 8. Spread: systematic errors shared or not |
| li6 | 202.3e-5 | 460(8)e-5 | 440(78.2)e-5 | +3.04 | -0.25 | A OWN; B TAKEN hep-ex/0505072 |
| el1 | 137.035998959(15) | 137.035999160(15) | ...206(11) | +13.1 | +2.45 | EVAL; fifth load 5.891(61) TAKEN 2404.00649 (with the older 6.737 B gives +2.1) |
| el2 | same | same | ...046(27) | +2.80 | -3.65 | same (with the older 6.737 B gives -3.9) |
| el3 | 0 | 0 | -0.5(2.1)e-12 | -0.24 | same | nought |
| el4, el5, el7 | 0 | 0 | limits | in | in | nought |
| el6 | 0 | 0 | -1.3(2.1)e-30 | -0.62 | same | nought |
| ps1 | 1233607226.0(6) | 1233607222.4(6) | ...218.1(2.8) | -2.78 | -1.51 | EVAL hep-ph/9901394. If the Rydberg is the setting instead of MeV: 222.1 in both, -1.4 |
| ps2 | 203391.91(22) MHz | same | 203388.65(67) | -4.62 | same | EVAL plus two seventh-order pieces TAKEN (hep-ph/0010131, 1402.0876). With the older sum 203391.69(41): -3.9 |
| ps3 | same | same | 203394.2(2.06) | +1.11 | same | same |
| ps4 | 18498.25(8) | same | 18501.02(61) | +4.51 | same | EVAL. With the group's own later error 0.66: +4.20 |
| ps5 | 8626.71(8) | same | 8627.94(95) | +1.29 | same | EVAL |
| ps6 | 8626.71(8) | same | 8626.39(1.42) | -0.22 | same | EVAL |
| ps7 | 7.03996 | same | 7.0401(7) | +0.2 | same | EVAL, one small log left out |
| ps8 | 7989.62 | same | 7990.9(1.7) | +0.76 | same | EVAL |
| mu1 | 4463302548(543) Hz | 4463302758(543) Hz | ...776(51) | +0.42 | +0.03 | EVAL, CODATA 2022 formula; Eides 873(515) |
| mu2 | 2455528943.5(1.5) MHz | 2455528936.3(1.5) | ...941.0(9.8) | -0.25 | +0.48 | EVAL (published 935.4(1.4)). Rydberg as setting: 935.7 in both |
| mu3 | 1047.48 | 1047.48 | 1047.2(2.5) | -0.11 | same | EVAL; two published sums differ, 1047.28 and 1047.50, harmless |
| mu4 | 116584873 | 116592033(62) | 116592071.5(14.5) | +492 | +0.59 | A EVAL; B TAKEN 2505.21476 |
| mu5 | 0 | 0 | -0.11(12)e-8 | -0.9 | same | nought |
| mu6 | 1 | 1 | 1.00002(8) | +0.25 | same | nought |

## Quark load per row
| row | B minus A | share of reading | digits closed | in the reading's own uncertainties |
|---|---|---|---|---|
| li3 | 40 nb | 0.33 | 0.5 | 1.8 |
| li6 | 258e-5 | 0.59 | 0.2 | 3.3 |
| el1, el2 | 2.0e-7 in 1/137 (1.69e-12 in the magnet) | 1.5e-9 | 8.8 | 18 and 7 (13 for the magnet itself) |
| ps1 | 3.6 MHz, by way of setting 1 only | 2.9e-9 | 8.5 | 1.3 |
| ps2, ps3 | 1.2 kHz, same way | 6e-9 | 8.2 | 0.002 |
| ps4 to ps6 | under 0.2 kHz | 1e-8 or less | 8 | 0 |
| ps7, ps8 | under 1e-8 | | 8 | 0 |
| mu1 | 237 Hz direct, minus 26 Hz by way of setting 1 | 5e-8 | 7.3 | 4 of the reading, 0.4 of the sum |
| mu2 | 7.2 MHz, by way of setting 1 | 2.9e-9 | 8.5 | 0.7 |
| mu3 | under 0.01 MHz | | 5 or more | 0 |
| mu4 | 7160e-11 | 6.1e-5 | 4.2 | 494 |

## The misses
- Cesium. Rubidium 2020 passes and the two differ by 5.49. Rubidium 2011, 137.035998996(85), lies 1.9 under the magnet, 0.6 from cesium, 2.45 from rubidium 2020. One free part in the electron's magnet: chi2 31.8 drops to 30.1; best equal split leaves both at 3.20. A part pulling on the atoms: both inside 3 only if rubidium is pulled less than 0.51 as hard as cesium. Charge 0.67, weight 0.65, neutrons 0.64: too even. Squares of these (0.43, 0.45) just get in, chi2 27 to 28. Perfect match needs opposite pulls (ratio -0.41). Size: 2.3e-9 in the recoil.
- Older split. Two readings 2.56 apart. Their mean 203389.18(64) still misses by 4.0 (1.7 if the bar is stretched by 2.56). The 2014 paper finds a 10(2) ppm shift from gas that isn't yet cool, in its own time window; added to the older mean (my step, not theirs) the miss is 1.5.
- 2S to 2P0. Other reading: 18499.65(1.20)(4.00), 1993, passes at 0.3 and lies 0.3 from 2020: no quarrel. Same group, same campaign (PRA 103, 042805): 2S to 2P1 13008.41(57), -7.0 with an even line shape, 13014.13(62), +2.7 with a skewed one; 2S to 2P2 8628.28(38), +4.0, or 8624.68(38), -5.2. Three even fits minus sum: +2.77, -4.00, +1.57 MHz.
- A shift of 2S itself by 2.77: newer 2P2 readings alone say 0.75(79), 2.0 away; with the 1993 lines 0.07(65), 2.9 away; if it's a touch part (8 times bigger in 1S) 1S to 2S denies it at 5.2.
- Moving 3P0 only: uniform, spin-orbit and tensor parts locked at -0.8 to 1.2 to 1. One natural channel: the pair turning into a single spinless even particle. Shift 1.19 MHz times g2/(1 - M2/4m2). The electron's magnet holds g2 under about 3e-10, so the particle would sit within 0.06 meV of twice the electron's weight. Size against the known series: 2.77 MHz is 20 times m alpha^7.
- Moving the 18.5 GHz line only, in the lab: each line has its own guide. A power tilt of 0.8 dB across the 60 MHz line moves a fitted center by 2.77 MHz (own fit to a tilted Lorentz curve; saturation left out).

## Muon's weight: circular?
Redone from the 1999 line difference 668223166(57) Hz at 72.32 MHz with the level formula in a field: 3.18334514(40). The split enters only as the measured one. Wrong by 51 Hz, it moves the magnet by -3.3e-8, a twelfth of its bar, and the summed split by -46 Hz, against the reading's +51: that widens a mismatch, doesn't hide it. Correlation 0.195 (CODATA). Not circular. 206.7682827(46) would be: it comes from the split. The published muon magnet uses that one (2506.03069). With the setting instead: 116592072.1(20.4), of which 14.3 from the weight.
