# B4, blind reader of the rules (sections 4, 7, 8 and the settings)

Hashes of frozen-list.md and tests.tsv agree with frozen-list.sha256. Scripts: luck.py, misses.py, faults.py, balance.py (all own, `python3 -I`). "Bar" = one uncertainty, reading and sum together. Six of eight web calls used.

## 0. Rows I summed (only the ones the rules lean on)
| Row | Sum A | Sum B | Reading | Miss A | Miss B | Own or source |
|---|---|---|---|---|---|---|
| el1 rubidium | ...8959(15) | ...9163(15) | ...9206(11) | +13.3 | +2.3 | B: 2505.21476 eq. 7.10; A: own, load 1.727e-12 (7.20 to 7.22) taken off moves 1/137 by 204e-9 |
| el2 cesium | ...8959(15) | ...9163(15) | ...9046(27) | +2.8 | -3.8 | same |
| ps1 | 1233607222.18(58) | same | 1233607218.1(2.8) | -1.4 | -1.4 | sum hep-ph/9901394 |
| ps2 old split, MHz | 203391.69(41) | same | 203388.65(67) | -3.9 | -3.9 | sum 1310.6923 (with 203392.01(46) of hep-ph/9901394: -4.1) |
| ps3 new split | 203391.69(41) | same | 203394.2(2.06) | +1.2 | +1.2 | 1310.6923 |
| ps4 2S to 2P0 | 18498.25(8) | same | 18501.02(61) | +4.5 | +4.5 | sum hep-ph/9901394 |
| ps5, ps6 2S to 2P2 | 8626.71(8) | same | 8627.94(95), 8626.39(1.42) | +1.3, -0.2 | same | same |
| mu4 | lower by 7157e-11 | 116592033(62)e-11 | 116592071.5(14.5) | some 110 with the sum's bar, 494 of the reading's own | +0.6 | 2505.21476 |
| ta1 | 17.78 to 17.8, bar 0.05 | same | 17.85(4) | +1.0 | +1.0 | own, fifth power rule and tau's life |
| ta8 | 1.645(19) | same | 1.847(54) | +3.5 | +3.5 | 1506.03416 (needs "exactly one light"; with "at least one", 1.728, it is 2.2) |
| ta10 | 0.001177 | same | 0.0009(31) | -0.1 | -0.1 | first load, own |
| wz1 | not done | 80.358(6) | 80.3625(77) | . | +0.5 | own evaluation of the fit in hep-ph/0311148 |
| wz2 CDF | not done | 80.358(6) | 80.4335(94) | . | +6.8 | same |
| nu4 Sun, fast ones | 0.319 | same | 0.317(18) | -0.1 | -0.1 | own matter sum at 10 MeV, density 93 |
| nu16 LSND | 0 | 0 | 87.9(23.2) | 3.8 | 3.8 | 2610.23474 |
| nu17 MiniBooNE | 0 | 0 | 638(132) | 4.8 | 4.8 | same |
| nu18, nu19 gallium | 1 (3 % bar assumed) | same | 0.79(5), 0.77(5) | -3.6, -3.9 | same | same |

## 1. Luck (own)
98 rows are values, 21 limits, 1 floor.
| | mean past 3 | at least one past 3 | two past 4 | one at 7 | seven past 3 |
|---|---|---|---|---|---|
| 120 honest rows | 0.32 | 28 % | 3 in 100,000 | 3 in 10 billion | 5 in 100 million |
| the same, 98 values | 0.26 | 23 % | 2 in 100,000 | 3 in 10 billion | 1 in 100 million |
| 120, one bar in 20 too small by 2 | 1.1 | 67 % | 3 % | 0.3 % | 0.014 % |
| 120, one in 20 too small by 3 | 2.2 | 89 % | 30 % | 11 % | 0.7 % |
| 120, one in 20 too small by 5 | 3.6 | 97 % | 73 % | 62 % | 7 % |
Line that lets a perfect board of 120 fail once in 20: 3.52; once in 100: 3.93.
None of these can be held against the table as it stands: section 3 takes in "every reading I know that misses", so the misses were picked from a far larger pool than 120.

## 2. The second look
The sentence "no law with one number can meet both" needs the two readings apart by more than 3(s1 + s2), up to 4.24 joint bars for equal bars, not by 3 joint bars. The list doesn't give a number for "disagree".
| Thing | Apart, joint bars | Apart needed | One number within 3 bars of both? | Mean of all, bar stretched by S, against the sum | My name |
|---|---|---|---|---|---|
| 1/137 (rubidium, cesium) | 5.5 | 3.9 | no | S 5.5, 0.35 | disputed |
| W's weight (mean, CDF) | 5.8 | 4.2 | no | S 5.8, 0.9 | disputed |
| positronium split | 2.6 | 3.8 | YES (2.0 bars from each) | S 2.6, 1.5 | strained, no clash and no quarrel |
| 2S to 2P0 | 0.3 (1993 reading, from memory) | 3.4 | yes | S 1, 4.5 | open miss |
| tau, electron door with light (BaBar, Belle 1.79(10), CLEO 1.75(18)) | 0.5 | 4.1 | yes | S 1, 3.7 | open miss, with a named suspicion (1709.08833: simulation at lowest order, double light left out) |
| gallium, two rows | 0.3 | 4.2 | yes | S 1, some 4.7 with older ones from memory | open miss, one thing |
| LSND (KARMEN 15 for 15.8(5), other distance) | 2.7 if distance doesn't matter | 4.2 | yes | not one thing, no mean | open miss |
| MiniBooNE | second bench on the same beam reads another thing | . | . | . | open miss |
Rule I'd have written without knowing any miss: (1) name the things first, not the rows; (2) all readings of a thing in, passes and misses alike; (3) weighted mean, bar stretched by S = root of (chi squared over n - 1) when above 1, as the PDG does; (4) mean past 3: open miss; mean inside 3 but readings apart by more than 3(s1 + s2): "disputed", never "passed"; else pass; (5) same operating point only (distance, energy), else no mean; (6) table line 3.5 for a single row to fail the step, 3 to be listed; (7) rows picked because they miss don't enter any luck sum.
How blind is the author's rule to a real new thing? Own dice: both readings honest, real shift of 4 to 7 bars: excused in about 1 of 1,000. If the passing reading carries an unspoken fault, flat within 10 bars: excused in 19 to 25 of 100. And it can't see a law that gives the two setups different numbers. Example from memory: the air's muon neutrinos about 1990, two benches with 0.6 of the sum, two with 1.0; the miss was the real part.
One-sided: a pass gets no second look. mu4 passes with the 2025 sum; with the 2020 sum, 116591810(43), it's 5.8 off.

## 3. The 32 parts
Shift in bars of the best row, own estimates.
| Verdict | Parts |
|---|---|
| Surely caught, shift over 6 (17) | 1; 2; 4 (32, wz1); 5 (17 in el1 and in wz1); 6 (8.9, only through wz1 and the angle; muon's magnet 0.7); 7 (412); 9; 10 (143); 12 (7.0); 13 (68); 14 (135); 18 (11); 21 (14.5); 22 (12); 23 (35); 28 (67 times the limit); 29 |
| Caught by today's scatter only, shift 2 to 5 (5) | 8 (2.1: a 90 % limit; ps1 catches it only if the positron is the heavier); 11 (3.3 in ta5, not caught; 3.6 in ta7, caught); 15 (4.8 if g goes from 2 to 1.8; 2.4 if kappa goes from 1 to 0.9, not caught); 16 (2.4, lands on 3.03); 19 (3.4) |
| Not caught (10) | 3 (0.4); 17 (0.2); 20 (5e-9 against 3e-4); 24 (0.65; only the setting's own reading sees it); 25; 26 (own-mirror weight at most 0.100 against 0.122); 27; 30 (1e-6 against 1e-6 of a setting; 0.1 bar at the tau); 31; 32 |
Better measure than "goes from hit to miss": the shift itself. Over 6 is surely seen, under 3 is not, whatever today's scatter.
Known parts missing from the 32 that no row sees: the Higgs's ties to W and Z and its loop to two lights (readings exist and only leptons and light come out: two lights 1.10(6), ZZ 1.02(8), Z and light 2.2(7), PDG 2026, so by section 3 they belong in); the sign of the second split; where the neutrinos' weights come from; the triangle that is out of balance in run A; the Higgs's evenness under the mirror; the filter's joint process that changes the lepton count.

## 4. Balance (own, fractions)
| Content per family | charge of left halves | pair-pair-Y | YYY | left pairs, 3 families |
|---|---|---|---|---|
| leptons alone | -1 | -1/2 | +3/4 | 3, odd |
| quarks alone | +1 | +1/2 | -3/4 | 9, odd |
| both | 0 | 0 | 0 | 12, even |
| leptons and one plain pair, charges +1 and 0 | 0 | 0 | 0 | 6, even |
| leptons and mirror leptons | 0 | 0 | 0 | 6, even |
| leptons and N copies, charges (1/N + 1)/2 and (1/N - 1)/2 | 0 | 0 | 0 | even for odd N only |
A neutral right-handed partner changes nothing. Y alone sums to 0 in each part by itself. Light with the charged tanks alone is balanced (left and right alike), so the trouble starts with the filter.
Formula in 1705.06726: cutoff = (4 pi mX/gX) / (3 g^2/16 pi^2), for quark number, A = 3/2; the paper takes it from Preskill 1991. The YYY form in 1912.10054, 64 pi^3 m/g^3, has the same build. For leptons alone A = 3/4 (own), m/g = v/2: 380 TeV; YYY 850 TeV; the formula with its 3 left as printed, 190 TeV. That holds if the balancing parts get their weight elsewhere. If from the same bias, as quarks do: at most 2 to 3 TeV (strongest tie), 0.55 to 1.2 TeV by the usual tree-level bound. Real quarks: pions from 0.135 GeV.
In run A the leptons' triangles in the muon's magnet stay unbalanced: some -30e-11 plus 5e-11 per factor e of the cut (own, leading logarithms), hidden under the 64e-11 bar.

## 5. Settings
14 is right for the board itself (2 strengths, bias, Higgs, 3 + 3 weights, 4 ties). Not in it: the sign of the second split (a switch), two more twists if the neutrino is its own mirror (16).
Run B by the list's own words: 14 + 0.02760, top, color's strength, color's parts of three magnets and of muonium = 21 (22 if the muon's two color parts are kept apart). Used but not named: color's load at low energy (li6, wz29, wz30), weights of the b and c quarks (Z's, Higgs's doors), quark ties (tau's, W's doors): some 26.
Rulers in both runs: Rydberg's number, proton's magnet, atoms' weights, the Sun's output (nu5 to nu7), gallium's capture chance.
Circular?
- muon's weight and mu1: same two Los Alamos experiments (2510.07281, eqs. 1 and 2), sum and difference of the same two lines. Not circular, not independent.
- mu4's reading is made with muon over electron 206.7682827(46) (2506.03069), which leans on muonium's split and its sum. With the setting's own 206.768277(24) the reading moves by -3e-11 and its bar grows from 14.5 to 20. Passes anyway.
- ta1 and ta15 are one equation used twice if the life is worked out from the shares.
- wz3 is built from wz4 to wz6.
- nu9 shares its fit with the third tie, nu10 with the second tie.
- electron's 0.51099895069 leans on a mean of 1/137 that has el1 and el2 in it (from memory), 3 parts in 10 billion: harmless.

## 6. Web sources
[PRA 112, 062801, forbidden positronium line](https://journals.aps.org/pra/pdf/10.1103/trnb-hgr6): 18.6(6.5) and 37.2(13.4) MHz, read through a page summary, not in full; its authors name an unresolved line component as the main limit. [PDG 2026 table, W, Z, Higgs](https://pdg.lbl.gov/2026/tables/rpp2026-sum-gauge-higgs-bosons.pdf). [PADME, 2505.24797](https://arxiv.org/abs/2505.24797): global some 2.
From memory and not looked up: the 1987 and 1993 positronium readings, the four older gallium readings, the air's muon neutrinos about 1990, the 2020 sum for the muon's magnet, the tree-level weight bounds, the lepton triangles' formula.
