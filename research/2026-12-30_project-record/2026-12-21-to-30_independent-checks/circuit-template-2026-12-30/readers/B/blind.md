# B, blind part (written before any file of the template was opened)
Method: three-by-three slip matrix, H = U diag(0, m21, m31) U+ / 2E + load on the electron line, solved exactly. Sun: slow (adiabatic) passage, incoherent at Earth, averaged over the place of making with the mean and spread of the load per kind from hep-ph/0404042 Table 1 (pp 4.68, pep 5.13, Be7 6.16, B8 6.81 in 1e-12 eV, that is 61.3, 67.2, 80.7, 89.3 mol of electrons per cubic cm). I took 2.509e-3 as the 3-1 difference. Scripts blind.py, blind2.py.

| Quantity | My sum | Measured | Source |
|---|---|---|---|
| sun pp 0.27 MeV | 0.547 | 0.57 +- 0.09 | Borexino, arXiv 2105.13858 |
| sun Be7 0.862 | 0.528 | 0.53 +- 0.05 | same |
| sun pep 1.44 | 0.518 | 0.43 +- 0.11 | same |
| sun B8 8.1 | 0.337 | 0.37 +- 0.08 | same |
| sun B8 10 | 0.321 | 0.317 +- 0.016 +- 0.009 | SNO, arXiv 1109.0763 |
| beat length 2-1 | 33,564 km per GeV | from 7.50 +- 0.12 e-5 (JUNO): 33,060 | arXiv 2511.14593 |
| beat length 3-1 | 988 km per GeV (3-2: 1,018) | from 2.466 +- 0.060 e-3 (3-2, Daya Bay): 1,006 | arXiv 2211.14988 |
| Daya Bay far hall | 0.930 kept; far over near 0.945 | far seen over near-based forecast 0.940 +- 0.011 +- 0.004 | arXiv 1203.1669 |
| JUNO 52.5 km | 0.318 over the spectrum, 0.15 at the deepest place, 3.1 MeV | depth sin^2 th12 = 0.3092 +- 0.0087 | arXiv 2511.14593 |
| KamLAND | 0.597 at a single 180 km; 0.65 with my rough spread of reactor distances | 0.658 +- 0.044 +- 0.047 | hep-ex/0406035 |
| T2K 295 km, 0.6 GeV | mu to e 0.052, anti 0.031; mu kept 0.009 | joint fit 3-2: 2.43 +0.04 -0.03 e-3, whole-fit P-value 0.75 | PMC12545204 |
| NOvA 810 km, 2.0 GeV | mu to e 0.048, anti 0.024; mu kept 0.10 (at 1.8 GeV 0.055, 0.025, 0.04) | same joint fit | same |
| sun's load cancels the detuning | 1.90 MeV at the center, 2.18 at the mean B8 place, 2.41 Be7, 3.17 pp | not measured directly | |
I didn't find a table with the beams' event counts within the web budget (it ran out).

Settings: three angles, one phase, two differences = 6, plus one sign (the order). The load's strength is not a setting: it is the weak constant (muon lifetime) times a solar electron density.
Headline readings, repeats of one kind of machine not counted: SNO share, SNO total, Super-K, Borexino four, day-night, KamLAND depth and place, JUNO depth and place, Daya Bay depth and place, T2K four (mu kept depth, place, e, anti-e), NOvA four, MINOS, atmosphere two or more, tau appearance. About 25 against 6 and one sign. The global fit (NuFIT 6.0, arXiv 2410.05380) lists about 1,000 data points.
"Six in, six out, nothing saved" is fair only for WHERE the six come from. It is not fair for the structure. Tests with no setting left:
 - free load strength from the five solar shares: 1.05, one sigma 0.82 to 1.62, of the computed one. No load: chi2 170 on 5. Other sign: 348. On another line: 282 or 324. As in the law: 0.9.
 - phase goes as energy to the power -n: Daya Bay (3.6 MeV) against the beams (0.6 to 2 GeV): n - 1 = -0.003 +- 0.006.
 - phase goes as length to the power m: KamLAND against JUNO: m - 1 = 0.01 +- 0.03.
 - depth from the sun 0.306 +- 0.013 (Super-K and others, arXiv 2312.12907) against JUNO 0.3092 +- 0.0087.
Strikes: a third independent beat; the three shares not summing to one; an order of the lines that JUNO and the beams disagree on; a day-night size off; a solar share between 2 and 5 MeV that doesn't fall; the same slip at two energies not going as one over energy. Standing against it already (from memory, not looked up): the gallium source tests keep about 0.8 where this gives 1.00.
