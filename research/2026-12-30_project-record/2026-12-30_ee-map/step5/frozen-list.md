# Step 5, one closed regime: the lepton board. Frozen before any sum of this step

Written 2026-12-30 (the exact time is in frozen-list.sha256), by the thread "Map known physics onto electrical engineering". The plan's words, approved by Grant at 15:38Z: "Light, electron, muon, tau, three neutrinos and the weak filter, without color or gravity. That's 14 of the 26 numbers, and the 'bulk with no clashes' you asked about. Every test in one run." It fails if "Any test fails". Rung: consistency.

## 0. What I already knew, so nobody takes this for blind
I gathered the readings together with their published sums, so with the outside's loads put in I KNEW THE OUTCOME OF EVERY ROW. For the strictly closed board I didn't know 24 of the 120 (column knew_closed). I knew these misses beforehand: cesium's 1/137 (3.9 uncertainties), positronium 2S to 2P0 (4.5), positronium's older split (3.9), the tau's electron door with a light (3.5), CDF's W (some 7), LSND (3.8), MiniBooNE (4.8), gallium (4 to 5). So BY THE PLAN'S LETTER STEP 5 WILL FAIL, and I know that before I start. The useful questions are which misses stand alone, where the board is closed and to how many digits, and what no test sees.
MY EXPECTATION, by hand: the board is closed only where no colored thing can be made, so under the pion's 135 MeV; there the outside enters as a small load only, in the 12th digit of the electron's magnet and the 8th of the muon's. The tau, W, Z and Higgs have doors to the outside and aren't closed at all, but what leaves through the lepton doors alone still fits.

## 1. The board and its 14 settings
On the board: light's line, the weak filter (W, Z, with the bias and its ripple, the Higgs), three charged tanks, three neutral lines tied to each other. Off the board: quarks and color (told as "the outside"), gravity.
| Setting | Set by |
|---|---|
| 1/137 | the electron's own magnet, 0.00115965218059(13) |
| bias | the muon's life, 2.1969811(22) microseconds |
| share of light in the filter | the Z's weight, 91.1879(20) GeV |
| the ripple's weight | the Higgs, 125.13(11) GeV |
| electron | 0.51099895069 MeV |
| muon | its own magnet, 3.18334513(39) of a proton's (then muonium is a test) |
| tau | 1776.93(9) MeV |
| two splits | JUNO, 7.388(78)e-5 and 2.509(+27 -25)e-3 eV2 |
| lightest neutral | read by nobody: run at 0, and at 0.1 eV as the opposite |
| first tie | JUNO, 0.3036(64) |
| third tie | Daya Bay, 0.0851(24) as sin2 of the double angle |
| second tie, twist | T2K with NOvA, 0.56(+3 -5); twist hardly read, -1.38 pi to 0.30 pi |

## 2. Two runs of the same table
A. CLOSED: nothing but the board. Every load from quarks is taken off. For the filter I take the published full sum and take the quarks' part off with my own one-loop sum.
B. LOADED: the outside comes in as a few named numbers, read elsewhere: color's load on light's line up to the Z 0.02760(10); the top's weight 172.60(27) GeV; color's strength 0.1177(9); color's parts of the three magnets and of muonium's split.
The difference between A and B says how well the board is isolated from the outside, row by row.

## 3. The rows: tests.tsv, 120 of them
IN: every reading I found with light, an electron, a muon, a tau, a neutrino, a W, a Z or a Higgs going in, and only leptons and light coming out or being compared. Nuclei may serve as target, clock or source, because without them there isn't one neutrino reading. The newest of its kind, AND EVERY READING I KNOW THAT MISSES. OUT: readings where the outcome itself is colored (jets, quarks' doors), Bell pairs (the pair's joint lines are told, see the project's page on that), and anything about gravity.
Columns: outside = none, load (the outside changes the sum but nothing leaves the board) or door (things really leave to the outside).
Rows aren't all independent: ta1 and ta2 share the tau's life; wz1 and wz2 the sum; nu18 and nu19 the source; li1, li2 and the like are plain noughts.

## 4. The lines
- A VALUE MISSES if it's more than 3 uncertainties off, reading and sum together. A LIMIT MISSES if the sum lies past it. (Three, as in the project's list of readings.)
- BY THE PLAN'S LETTER: one miss in run B and step 5 fails.
- THE SECOND LOOK, a line of my own, drawn with the known misses in view: for each miss I look for another reading of the same thing. If that one passes and the two readings disagree with each other, no law with one number for that thing can meet both, so the miss is a quarrel between readings. If there's no such second reading, the miss STANDS ALONE and the board isn't clean.
- By luck alone 120 rows would give a third of a miss.
- Total chi squared for all rows with a value, both runs, said to be rough (rows not independent, chosen by me).
- A nought and a limit count as rows, but I count them apart: a nought is easy to pass.

## 5. How well is the board isolated?
For each row with an outside load: (B - A) as a share of the reading, in digits and in decibels, against the reading's own uncertainty. Closed "to n digits" = that share is 10^-n.
For each door: the share of the loss that goes to the outside (tau, W, Z, Higgs), and the lowest energy at which the outside can take real power (the pion's weight).

## 6. The outside as an equivalent source
Thevenin's way: whatever sits behind a port can be replaced by a few numbers read at the port. Take color's load on light's line and the top's uneven pull as UNKNOWN, and read them from the board's own rows only (W's weight without CDF, the Z's three doors, the nine lopsidedness rows). Two unknowns, 13 readings. Then hold them against what the outside itself says (0.02760(10) and 172.60(27) GeV). PASSES if both agree within 3 uncertainties and the 13 rows fit. And once more with CDF's W in place of the mean.

## 7. Which parts are watched? (fault coverage)
For each part: pull it out, or alter it as said, and count the rows of run B that go from hit to miss (or whose miss grows by more than 3). CAUGHT = at least one does. For own sums by script, for borrowed sums by the published size of that part, said so.
Parts: 1 first load of light on the electron's magnet; 2 the same, muon; 3 the same, tau; 4 electron pairs on light's line; 5 muon pairs; 6 tau pairs; 7 light bounces off light (loop of electrons in the muon's magnet); 8 the positron as the electron's mirror (weights apart by 1e-8); 9 even and odd counts of light; 10 W takes left halves only, at the muon (xi from 1 to 0.9); 11 the same, tau; 12 the W pulls all three families alike (tau's pull 1 % off); 13 the Z pulls left and right unlike (equal pulls); 14 a fourth light neutral behind the Z; 15 the W's grip on light (g off by 10 %); 16 the weak part of the muon's magnet; 17 the weak part of the electron's magnet; 18 the Higgs's tie to the tau (gone); 19 to the muon (gone); 20 to the electron (gone); 21 the ripple's load on the W's weight (Higgs at 1,000 GeV instead of 125); 22 matter's load on the electron neutrino in the Sun (gone); 23 the ties between the neutral lines (gone); 24 the third tie (gone); 25 the twist (nought instead of T2K with NOvA's best); 26 the lightest neutral's weight (0.1 eV instead of 0); 27 a neutrino is its own mirror or isn't; 28 no direct tie between families (1 in 10^11 muons ends in electron and light); 29 a fast tank beats slower (gone); 30 the corner of the filter in the muon's own decay (W's weight infinite); 31 the ripple's pull on itself (gone); 32 the W's four-way ties (gone).
And for each of the 14 settings: how many rows would move by more than 3 if it were wrong by ten of its own uncertainties, and which reading is the second best.

## 8. Is the board balanced by itself?
Two sums: the charges of the left halves of a family (has to be nought), and the count of left pairs (has to be even). Leptons alone against leptons with quarks. If the board isn't balanced alone: up to which energy can it be used? (An estimate, formula from arXiv 1705.06726.) The opposite: is there something other than quarks that would balance it?

## 9. The neutral splits: Alikhanov's root of 2 (arXiv 2601.18781)
The rule: with x = root of (first split over second split), (1 + x)/(1 - x) = root of 2. No setting typed in, choosing it is charged to luck.
Test with JUNO's two splits (the author used others). Dice, fixed now: x drawn evenly in its logarithm between 0.01 and 1, 200,000 times. FAMILY OF RULES as simple as this one: x, x^2, 1/x, (1+x)/(1-x), (1+x^2)/(1-x^2), 1+x, 1-x, each equal to a, root a, a/b or root of (a/b) with whole a, b from 1 to 5. LUCK = share of the throws for which at least one rule lies as close to the throw, counted in the reading's uncertainties, as the real rule does to the real reading, and at least within one uncertainty. A saving would need luck under 1 in 100 AND a reason; I expect neither.
When could it sink? JUNO's planned full uncertainties, looked up.

## 10. Opposites I'll try before any "can't"
a. "Cesium's miss is a quarrel": is there any single extra part that brings both rubidium and cesium in line?
b. "Positronium's miss is a quarrel": which part of the circuit would move 2S to 2P0 and nothing else, and what does the newer 2S to 2P2 say about it?
c. "Three neutral lines are enough": does a fourth line meet LSND, MiniBooNE and gallium together? What else would it do?
d. "CDF's W is the odd one": what would have to change on the board if it's right and the others wrong, and does the leptons-only angle lean the same way?
e. "The board isn't closed above the pion": is there a way to cut the readings so that it is (partial losses, ratios)?
f. "The muon's magnet passes": what if color's load is taken from the older readings instead of the computed one?

## 11. Energy
For each group: energy in, stored, out, who pays; and one check by script that the books of the run close (muon, tau, positronium, Z).

## 12. What this can't show
A pass is known physics passing its own tests: CONSISTENCY, nothing about any medium. 14 settings go in and 14 readings set them. Mapping spends no try; nothing is changed in AVE-Core.
