# B2, blind sums (reader 2): muon decay mu7 to mu20, tau, filter, Higgs

A = closed, B = loaded. Miss in uncertainties, sign is reading minus sum. "own" = my program or paper, "pub" = published sum taken over.
Programs in this folder: oblique.py (fermion loops), boson.py (boson loops), closed.py (filter, runs A and B), fit6.py (section 6), leptons.py (muon and tau), rest.py (W, Higgs, odds).

| Row | Sum A | Sum B | Reading | Miss A | Miss B | From |
|---|---|---|---|---|---|---|
| mu7 rho | 3/4 | same | 0.74979(26) | -0.8 | -0.8 | own, left halves only |
| mu8 delta | 3/4 | same | 0.75047(34) | +1.4 | +1.4 | own |
| mu9 xi | 1 | same | 1.0009(+16 -7) | +1.3 | +1.3 | own |
| mu10 eta | 0 | same | 0.057(34) | +1.7 | +1.7 | own |
| mu11 xi' | 1 | same | 1.00(4) | 0 | 0 | own |
| mu12 xi'' | 1 | same | 0.98(4) | -0.5 | -0.5 | own |
| mu13 | 5.85e-8 (one light only), 6.20e-8 tree | same | 6.03(55)e-8 | +0.3 | +0.3 | pub 1705.03782 |
| mu14 | 1.286e-2 | same | 1.4(4)e-2 | +0.3 | +0.3 | pub 1506.03416; tree 1.308e-2 redone from its formula |
| mu15 | 3.60e-5 | same | 3.4(4)e-5 | -0.5 | -0.5 | pub 1611.03617 |
| mu16, mu17, mu18 | 0 (some 1e-54) | same | limits | pass | pass | own |
| mu19 | 64.431 us | same | 64.368(29) | -2.2 | -2.2 | own; speed factor 29.327 as quoted in 1508.02339 |
| mu20 | 64.431 us | same | 64.419(58) | -0.2 | -0.2 | same |
| ta1 | 17.783(31) % | same | 17.85(4) | +1.3 | +1.3 | own; pub 17.785(31), 2610.10670 |
| ta2 | 17.295(31) % | same | 17.37(4) | +1.4 | +1.4 | own; pub 17.301(30) |
| ta3 | 0.9726 | same | 0.9675(37) | -1.4 | -1.4 | own; pub 0.97278 |
| ta4 | 3/4 | same | 0.745(8) | -0.6 | -0.6 | own |
| ta5 | 1 | same | 0.985(30) | -0.5 | -0.5 | own |
| ta6 | 0 | same | 0.013(20) | +0.7 | +0.7 | own |
| ta7 | 3/4 | same | 0.746(21) | -0.2 | -0.2 | own |
| ta8 | 1.645(19) % one light only; 1.728(10) at least one; 1.834 tree | same | 1.847(54) | **+3.5**; +2.2; +0.2 | same | pub 1506.03416, tree redone |
| ta9 | 3.572(7)e-3; 3.605(6)e-3 | same | 3.69(10)e-3 | +1.1; +0.8 | same | pub |
| ta10 | 0.001174 | 0.001177 | 0.0009(32) | -0.1 | -0.1 | first load own, rest pub |
| ta11 to ta14 | 0 | 0 | limits | pass | pass | own |
| ta15 | 827.6 fs | 293 to 296, give or take 2.5 (my guess) | 290.3(5) | **some 1000** | -1 to -2 | own: color's four published steps, strength 0.1177 run down |
| wz1 | 80.339(5) | 80.356(6) | 80.3625(77) | +2.4 | +0.7 | A own (below), B pub hep-ph/0311148 |
| wz2 | 80.339(5) | 80.356(6) | 80.4335(94) | **+8.5** | **+7.1** | same |
| wz3 | 226.5 MeV | 226.6 | 232.4(58) | +1.0 | +1.0 | own tree, small published load |
| wz4 | 33.3 % | 10.83 | 10.71(16) | **-141** | -0.8 | own |
| wz5 | 33.3 | 10.83 | 10.63(15) | **-151** | -1.3 | own |
| wz6 | 33.3 | 10.83 | 11.38(21) | **-105** | +2.6 | own |
| wz7 | 33.3 | 10.83 | 10.83(10) | **-225** | 0.0 | own |
| wz8 | 33.3 | 10.83 | 10.94(8) | **-280** | +1.4 | own |
| wz9 | 33.3 | 10.83 | 10.77(21) | **-107** | -0.3 | own |
| wz10 | 0.999 | same | 0.992(13) | -0.6 | -0.6 | own |
| wz11 | 1 | same | 0.9995(45) | -0.1 | -0.1 | own |
| wz12 | 83.17(5) MeV | 83.98 | 83.92(12) | **+6.3** | -0.5 | A own on B, B pub 1906.08815 |
| wz13 | 83.17(5) | 83.98 | 83.99(18) | **+4.6** | +0.1 | same |
| wz14 | 82.98(5) | 83.79 | 84.08(22) | **+5.0** | +1.3 | same |
| wz15 | 3 | 3 | 2.9963(74) | -0.5 | -0.5 | own count |
| wz16 | 0.744 GeV | 2.4942 | 2.4955(23) | **+760** | +0.5 | same as wz12 |
| wz17 | 0.1965 | 0.1471 | 0.15138(216) | **-20.9** | +2.0 | same |
| wz18 | 0.1965 | 0.1471 | 0.1544(60) | **-7.0** | +1.2 | |
| wz19 | 0.1965 | 0.1471 | 0.1498(49) | **-9.5** | +0.6 | |
| wz20 | 0.1965 | 0.1471 | 0.142(15) | **-3.6** | -0.3 | |
| wz21 | 0.1965 | 0.1471 | 0.1439(43) | **-12.2** | -0.8 | |
| wz22 | 0.1965 | 0.1471 | 0.136(15) | **-4.0** | -0.7 | |
| wz23 | 0.0290 | 0.01623 | 0.0145(25) | **-5.8** | -0.7 | |
| wz24 | 0.0290 | 0.01623 | 0.0169(13) | **-9.3** | +0.5 | |
| wz25 | 0.0290 | 0.01623 | 0.0188(17) | **-6.0** | +1.5 | |
| wz26 | 1 | 1 | 0.984(+18 -20) | -0.9 | -0.9 | own, tree |
| wz27 | 1 | 1 | 0.982(42) | -0.4 | -0.4 | own, tree |
| wz28 | 0 | 0 | -0.022(19) | -1.2 | -1.2 | own, tree |
| wz29 | 0.2251 | 0.2381(6) | 0.2397(13) | **+9.6** | +1.1 | B pub hep-ex/0504049, A own shift -0.0130 |
| wz30 | -0.066 | -0.0398 | -0.040(15) | +1.7 | 0.0 | B pub hep-ph/0404291, A own shift |
| wz31 | -0.502 | -0.5065 | -0.507(14) | -0.4 | 0.0 | same |
| wz32 | 0.944 | 1 | 0.9936(141) | **+3.5** | -0.5 | A own, 189 to 207 GeV |
| wz33 | 0.944 | 1 | 1.0005(203) | +2.8 | 0.0 | same |
| wz34 | 1.008 | 1 | 0.9925(212) | -0.7 | -0.4 | same |
| wz35 | 1.008 | 1 | 1.0246(274) | +0.6 | +0.9 | same |
| wz36 to wz38 | 0 | 0 | limits | pass | pass | own |
| hi1 | share 69 % | 6.2 % | 0.91(9) of B | **far off** (reading is 0.08 of A) | -1.0 | own tau door; W, Z, light doors borrowed |
| hi2 | share 0.24 % | 0.021 % | 1.31(29) of B | **far off** (reading is 0.12 of A) | +1.1 | same |
| hi3 | 5e-8 | 5e-9 | below 3.0e-4 | pass | pass | own |
| hi4 to hi6 | 0 | 0 | limits | pass | pass | own |

Closed board, 25 misses among my rows: ta15, wz2, wz4 to wz9, wz12 to wz14, wz16, wz17 to wz25, wz29, wz32, hi1, hi2. Loaded board, 2 misses: ta8, wz2.

## The W's weight on the closed board
W^2 (1 - W^2/Z^2) = (pi alpha / root 2 G)(1 + D).
- Own fermion loops, one loop: leptons D = +0.03306, quarks D = -0.00808 (color on light's line +0.0276, top's pull and the rest -0.0357).
- Boson loops, own program with Denner's formulas (0709.1075): D = +0.00329 at a Higgs of 100 GeV, +0.00401 at 125 GeV. Doesn't depend on the scale put in. With the fermions 0.02827, against 0.02834 in table 1 of hep-ph/0311148. Agreed.
- Closed: 0.03306 + 0.0040 + square of the leptons' load 0.0010 + cross term 0.0001. W = 80.339(5) GeV. The uncertainty is my guess for the leptons' two-loop rest.
- Color alone taken off: W up by 0.52 GeV. Top alone taken off: W down by 0.56 GeV. They cancel by luck.
- "Published sum minus own one-loop quarks", section 2's recipe: 80.23 (linear), 80.24 (loops summed up, top 172.6), 80.31 (top's pull reduced by its color part). The published sum also holds 0.0044 of color loads of second and third order and the quarks' half of the two-loop part, and the recipe leaves them in. So the recipe's own scatter is 0.1 GeV, 13 of the reading's uncertainties.
- The angle and the doors don't cancel, so there the recipe is good enough: angle 0.2252 closed, 0.2315 loaded.

## Section 6 (own fit; published formulas hep-ph/0311148 and 1906.08815)
Let float along: color's strength 0.1177(9), Z 91.1879(20), sums' own 4 MeV (W) and 0.000045 (angle). Doors with their published correlations.
| Rows | top, GeV | color's load | chi squared | against the outside |
|---|---|---|---|---|
| W without CDF, 13 rows | 169.6(3.1) | 0.02626(80) | 8.4 | -1.0, -1.7; together 3.6 for 2, p 0.16 |
| CDF's W alone as W | 184.4(3.2) | 0.02745(81) | 10.1 | **+3.7**, -0.2; together 51 for 2 |
| CDF's W with the newer quark tables, 80.432(16) | 183.3(4.1) | 0.02736(83) | 10.0 | +2.6, -0.3; together 21 for 2 |
| no W at all | 170.7(11.2) | 0.0264(12) | 8.4 | -0.2, -1.1 |
The two unknowns lean on each other (0.88). At the outside's values the 13 rows give 12.7; with CDF 79.7. One at a time: top 174.1(1.5) or load 0.02695(38); with CDF 184.9(1.6) or 0.02492(41).

## ta8
| Reading | Value % | against one light only 1.645(19) | against at least one 1.728(10) |
|---|---|---|---|
| BaBar 1502.01784 | 1.847(54) | +3.5 | +2.2 |
| Belle 1709.08833 | 1.79(10) | +1.4 | +0.6 |
| CLEO hep-ex/9909050 | 1.75(18) | +0.6 | +0.1 |
| my mean of the three | 1.829(46) | +3.7 | +2.1 |
| BaBar with its cuts undone at next order (1705.03782) | 1.704(50) | +1.1 | |
Belle against BaBar 0.5, so no quarrel. BaBar asked for one light cluster on the signal side, so "one light only" is the right kind of sum. But BaBar and Belle both undid their cuts with a tree-level simulation. 2610.10670 (December 2026) repeats the 0.923 and says both of BaBar's doors then fit, and that a full redo of the analysis is still needed.

## Web and papers
Eight calls allowed, seven used (one page couldn't be had). PDG 2026 table read for wz1, wz3 to wz6, wz16, wz36 to wz38, hi1 to hi6: all quoted rightly.
