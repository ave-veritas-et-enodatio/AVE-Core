# F. Five relations and the luck test

Both scripts rerun to the same output. The ring's arithmetic stands. The luck figures need rewording, one row doesn't follow from the circuit it names, and "none with a known reason" is wrong in print. `blind.md` missed JUNO's 2026 reading, looked up afterwards.

**1. Quark angle: the named circuit doesn't give 0.2242. STANDS ONLY IF the up kinds add a turn of their own.**
Said (PLAN.txt 434 to 440): "Two coils, one with no spring of its own", "0.2242 against 0.2243".
Find: that matrix gives a TANGENT of sqrt(md/ms) = 0.2242, so a sine of 0.2188 +- 0.0018. Measured: sine 0.2243 +- 0.0009, tangent 0.2302. That is 2.8 uncertainties off. The script prints "tan = 0.2304"; the page is silent. The up kinds can add about 0.04 with a free phase, which repairs it but costs the setting saved. In coils the zero self term also makes one eigenvalue negative (-4.7). For a pitch squared that is a runaway, not a tone.
Sure: high on the sum; the 2.8 trusts the listed quark errors. Rests on M (angle), R (quark weights, through color's law), B (the matrix).
Mend: "tangent 0.2242 +- 0.002 against 0.2302 +- 0.001, unless the up kinds add a turn".

**2. "One time in three" is off by about 27 as worded.**
Said (424): "If a thousand such formulas were tried, one would hit this well by luck about one time in three."
Find: the script's 0.367 lets each formula pick any of 32 fractions, so it is 32,000 tries. A thousand rules with one number each give 1.3 %. One rule gives 1.35e-5 (mine: 1.2e-5 to 1.5e-5).
Sure: high. Rests on P (family, fractions, spread, independent tries).
Mend: "If a thousand formulas were each held against 32 simple fractions, the chance of at least one hit this close is about one in three. Nobody knows how many were tried."

**3. The better luck test is survival. Its 0.011 STANDS as an order of magnitude.**
Said (script): "chance that a wrong rule tuned to the old reading ... some 0.011".
Find: it is 0.18/16, flat over a typed-in +-8 MeV. A bell curve gives 0.002, and 0.022 at most. With 10 rival rules in 1982, one survives by luck 2 to 20 % of the time; with 100, 16 to 90 %. Survival removes the freedom of picking a formula, not the number of rivals, which I didn't find counted. The 1982 fit alone was no evidence: at that miss, 40 to 216 simple rules hit in 3 to 14 % of random triples.
Sure: high on the sums, low on the rivals. Rests on P.
Mend: put "0.002 to 0.02, times the number of rival rules of that day" in the table.

**4. The 8.5 % is an edge effect. The page rightly doesn't use it.**
Find: power 2 gives 8.2 % and power 3/2 gives 1.4 %, nearly all at the "fraction" 1. There the heaviest weight drowns the others, so any formula gives 1. Without the target 1 the seven powers give 0.31 %, which is seven times 4.6e-4; with each power's own error, 0.21 %. The shared window is 7 times too wide at power 2. The spread matters here: 0.5 to 2,000 MeV gives 1.2 %, 0.001 to 100,000 gives 28 %. The one-rule chance hardly moves with it, unless weights are spread flat (1e-7).
Sure: high.
Mend: drop 1 from `fr` and use each power's own `e`.

**5. "The reading moved" STANDS, with its error missing.**
Said (497): "the tau read 1784 MeV and the ring said 1777, and the reading moved."
Find: it read 1784.2 +- 3.2 and the rule asked 1776.97 (arXiv 1809.00425), 2.3 uncertainties off. It moved in 1992 (BES 1776.9, ARGUS 1776.3). Today it is 0.43 uncertainties off. Rests on M.
Mend: write "1784.2 +- 3.2" and "in 1992".

**6. The strongest objection to the ring isn't on the page.**
Find: it holds only for weights read from far off. With all three at the Z's scale it is 0.19 % off, about 250 of today's uncertainties (same paper: "a serious theoretical problem").
Sure: high. Rests on R (light's known self-loading).
Mend: add it to "What speaks against it".

**7. "None with a known reason" (408) DOESN'T HOLD as worded.**
Find: ring: Sumino's family gauge symmetry (arXiv 0812.2103, 0903.3640) cancels light's correction if two strengths stand at 1 to 4 within 1 %, which he assumes. Quark angle: a zero in the weight matrix (Weinberg, Fritzsch, 1977; from memory). Neutrino angle: leftover S4 symmetry (arXiv 1312.4401). Three copies: a theorem.
Mend: "reasons have been proposed, none is confirmed".

**8. The coil ring is the relation in other words. BY LABEL.**
Find: any three positive weights fit A, B, d; 1, 2, 3 and the quarks came back exactly. A plain ring of alike coils gives two equal modes, so electron and muon would weigh the same. Three things are put in: the mode read as the ROOT of the weight, a one-way twist of 0.2222 rad (a gyrator), and B/A = 1/sqrt2. The ratio is (1 + 2(B/A)^2)/3, so "half power" is 2/3 renamed. Counter-case: a ring's natural limits give 1/3 (no coupling), 1/2 (no common mode) and 1 (perfect), not 2/3. If true it saves one setting, so "compression candidate" stands.
Energy: 941.55 MeV sits in the common mode and 941.55 in the difference modes. Nothing says who pays if it slips.
Code: `ring_of_three(1,1,1)` divides by zero, and it takes no negative root, so it can't do row two.
Mend: "a ring with a one-way twist, its power split set to half by hand".

**9. Neutrino ring: 0.0004 and 0.059 eV STAND ONLY IF the order is normal and the lightest root is the negative one.**
Find: the other order also solves it (0.0029 and 0.102 eV); the page leaves that out. The sum can hardly test it: a massless lightest one gives 0.0587 against 0.0591.
Mend: say both.

**10. Neutrino angle: 0.3182 and "2.3 uncertainties" STAND.**
JUNO 2026 reads 0.3036 +- 0.0064 (arXiv 2609.37895, M). The locked mode also asks equal mu and tau shares (0.167 each); the script's own matrix has 0.110 and 0.209. T15 cites only JUNO, not the relation's source.
Mend: say both.

**11. Three copies: "Exact" holds only as a floor.**
It is the 1973 counting: (N-1)(N-2)/2 twists, so 0, 0, 1, 3 for one to four copies. Four pass too. If neutrinos are their own opposites, two copies already hold a twist. It saves no setting. Rests on T (unitary mixing, free phases).
Mend: "needs at least three", off the compression list.

**12. Quarks "10 and 27 %" STAND** for the listed weights, each at its own scale. All at the Z's scale: 11 and 33 %.

**13. Tried and not listed.** The script prints a phase of 0.2222220 against 2/9 (in print, arXiv 1210.4125). It would save a second setting, but with 2/3 and 2/9 both exact the muon comes out 1 part in 100,000 off, some 450 uncertainties. The other locked neutrino mode is 5.8 off.
Mend: one line naming both.
