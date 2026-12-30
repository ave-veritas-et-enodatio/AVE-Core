# A. Slow decays and one filter

**Verdict:** most of the arithmetic stands. "One filter runs through fourteen slow decays" is BY LABEL below the corner: those decays see one constant (G_F, the 174.1 GeV bias), and none sees the corner. Seven are independent checks, plus the top. One coefficient, one line of `corner_factor` and charm's reason are wrong.

**How checked.** `blind.md` came first. The package `particle` is missing here, so I reran `one_leak_filter.py` with a stand-in table; it matches the printed ratios to 0.004. `circuit_law.py` passes its own tests. I am very sure of each point unless it says otherwise.

**1. Nothing below the corner tests the corner (M, B weak law).** PLAN.txt:8: "One high-pass filter with its corner at the W runs through fourteen slow decays". I moved the corner and held G_F:

| Corner | tau rate | bottom rate | top width, lowest order |
|---|---|---|---|
| 60 GeV | +0.02 % | +0.17 % | 1,608 MeV |
| 80.4 GeV | 0 | 0 | 1,461 MeV |
| 100 GeV | -0.01 % | -0.08 % | 1,209 MeV |
| 200 GeV | -0.02 % | -0.18 % | 59 MeV |

The tau is measured to 0.3 %, bottom to 3 %. Even the top (1,420 +190 -150) can't tell 60 from 80. README:26 agrees: "The leak's strength: bias alone". `one_leak_filter.py` calls neither `weak_filter` nor `corner_factor`; only the top uses `corner_factor`, and `weak_filter` is only printed.
Mend: "One constant, set by the muon, runs through the slow decays. The corner's place comes from the W measured by itself; of these decays only the top feels it."

**2. The count is seven, or eight with the top (M, R through the weak law).** Of the fourteen rows:
- Muon: sets G_F, circular.
- B0, B+: one sum, and V_cb is read largely off this same rate. Circular.
- D0, D+: one sum, picked quark weight, one rough check.
- K+: V_us leans partly on this very decay (from memory). A check only if V_us comes from elsewhere.
- Real, better than 1 %: tau to e, tau to mu, neutron (V_ud from nuclei, g_A from the decay asymmetry), pion+.
- Real, 2 to 10 %: Lambda, Sigma-, Xi- (axial strengths from angles, not rates).
- Top: real but soft. Two of the three widths in PDG 2024's average are indirect, through single-top production; the direct one is 1.76 +0.86 -0.76 GeV.

**3. The span (M).** Measured rates cover 14.7 powers of ten without the top and 27.3 with it. "Over 26" is loose, and the top isn't slow. The script's "10^16.5" is rate over V^2.
Mend: "seven independent checks over 15 powers of ten, and the top 12.6 powers higher."

**4. "The line has no setting of its own left to turn" (PLAN.txt:319) STANDS ONLY IF "line" means G_F alone (M, P).** Only the tau rows need nothing else. The others take V_ud, g_A, V_us, three hyperon ratios, the kaon's form factor and slope, V_cs, V_cb and four quark weights. "Nothing in it is fitted" (README:5) holds for this thread's work, but the script says "Cabibbo 2003 fits".
Mend: "Nothing was fitted here. Besides G_F, ten borrowed numbers and four picked quark weights go in."

**5. Charm's reason is wrong (B color's law, P).** PLAN.txt:319: "because I used rough quark weights". Color's correction is left out for charm and bottom, kept for the top. With one loop (my picks: strength 0.35 and 0.22) charm falls from 1.53 and 1.56 to 1.12 and 1.14, bottom from 1.15 and 1.17 to 1.01 and 1.03. The weight matters too: 1.27 to 1.67 GeV moves charm's rate by a factor of 4, and 1.38 GeV hits it without any correction. Fairly sure.
Mend: "mostly because I left out color's correction; the quark weight is a pick, so charm tests little."

**6. Wrong hyperon coefficient (T, for massless light products).** `one_leak_filter.py:59` has `3*r**2*(1-1.5*beta+12/7*beta**2)`; it must be `4/7*beta**2`. Against the exact muon-type formula the total beta^2 term is 18/7; the code gives 42/7. Fixed: Lambda 0.917, Sigma- 0.891, Xi- 0.846. So T6's Lambda "within 7 %" becomes 8 %, and Xi- slips just past 15 %. With the further known corrections my blind sums give 0.987, 0.969, 0.906.

**7. "Clean ones within 7 %" STANDS, and undersells (M, B).** The misses are known corrections left out. The pion line has one switched off, `(1-D/2/m(211))**0`. E0 already carries the recoil to the fifth power where the third is right, so the exponent should be -2, not 0. With that and 3.3 % for loops the pion goes from 0.937 to 1.001; 3.9 % takes the neutron from 0.958 to 0.996. All four clean ones then land within about 0.5 %, inside the plan's own 1 % line (PLAN.txt:39).

**8. The code's filter isn't one high-pass (L).** (f0/corner)^4 is taken at the particle's own rate, the peak at each pair's weight. Feeding `weak_filter` at each pair weight, the literal reading, gives 13 % of the muon's rate and 5 % of the top's. So "Four powers of the rate come from the filter and one from the beat itself" is BY LABEL: the fifth power follows from a fixed contact strength and three light products, known in the 1930s without a W. Worth printing: tau against muon measures the exponent, 5.001 +- 0.001.
Mend: "Below the corner the W acts as a fixed coupling; written as a high-pass, that is four powers."

**9. `corner_factor` is 0.07 % off far below the corner (T).** It keeps the W's full width at zero pair weight: 0.99929 for the muon (should be 1.000001), 0.99959 for the tau (1.0003). `leak_rate_full` would miss the muon's life by 35 times the file's own test limit.
Mend: `(g*s*r)**2` for `g*g`. The top moves by 0.02 %.

**10. The Q formula STANDS (T from the weak law, M).** It gives 3.51e17 with a = 1/29.49; measured 3.53e17. "761 times slower" and "115 dB" are right. "And that gives a Q of 3.5 × 10¹⁷" is not: 115 dB alone gives 3.3e11. Only a/corner^2 shows.
Mend: "115 dB down, and another 60 dB from the weak coupling and the three-way split."

**11. T6b (M, B).** The fair number is the corrected one. No script I searched prints 1,310; `one_leak_filter.py` gives 1,343. 1,432 mixes the measured W width (2,137 MeV) with loads that sum to 2,095; made consistent it is 1,461, or 1,324 with color's correction. That is 7 % low, inside the error; 1,432 is close by luck. "570 times off" for one tone STANDS (574).
Mend: "1,320 MeV with color's correction, 1,461 without, against 1,420 +190 -150."

**Bare line, measured over G_F^2 E^5/192 pi^3** (E = weight or weight gap): tau 1.00 and 0.97, neutron 9.1, pion 5.6, Lambda 0.52, Sigma- 0.17, Xi- 0.27, kaon 0.020, charm 0.6 (1.50 GeV), bottom 0.0008 (4.78 GeV), top 406. Mixing, axial strength, daughter weight and channel count carry it.

**Energy:** in = weight lost, out = products, no gap.
**Rung:** CONSISTENCY. Electron-proton scattering at high momentum transfer would test the corner.
**Not checked:** PDG 2026's top width and V_cb (web budget ran out), the plan's chart.
