# Skeptic 1: points 1 to 6 (slow decays)

`one_leak_filter.py` rerun with the real `particle` package (run/E/pkgs): output equals the saved file. Sums in S1/w. The hyperon paper's formula was cut off on the web; 4/7 rests on my own exact integral.

**Biggest miss, against S3 and point 1.** I raised the weak constant 1 % and let each mixing number be read again from its own source. Muon, tau and charm rows move 2.0 %, the top 1.0 %. Neutron, pion, hyperons, kaon and bottom move 0.000 %. The muon's constant cancels there, because Vud, Vus and Vcb were read with it (gA never held it). So neutron and pion check nuclei, not the muon. What ties quarks to the muon is the first-row sum: 0.9983 +- 0.0007 (Particle Data Group), 2.4 uncertainties short of 1. Neither page nor list has it.
Seven checks survive another way: set the constant (muon) and one turn (Vus, kaon). Vud = 0.9745 follows; tau twice, neutron, pion and three hyperons are checks.

**1. HOLDS IF "at lowest order" is added.** Constant held:

| Corner | tau | bottom | top, lowest order |
|---|---|---|---|
| 60 GeV | +0.023 % | +0.16 % | 1,608 MeV |
| 80.4 | 0 | 0 | 1,461 |
| 200 | -0.025 % | -0.17 % | 62 |

The direct term is 3/5 (m/M_W)^2: tau 2.9e-4, ten times under its error; muon 1.0e-6, as large as the error on its life, but swallowed because the muon sets the constant.
"None feels the corner" is still too strong:
- Light's line riding on a quark decay adds (2 alpha/pi) ln(M_Z/m_p) = 2.1 %, cut off at the W and Z. A corner at 200 GeV moves quark decays against the muon by 0.37 to 0.42 %, five to six errors of the first-row sum. It cancels between neutron and nuclei.
- The muon's life plus the W's own electron door (2.14 +- 0.05 GeV times 10.86 %) puts the corner at 81.0 +- 0.7 GeV. It's found at 80.36. That is the honest test of "one filter"; it passes.

With the line's strength held instead, a corner at 60 GeV makes every slow decay 3.2 times faster: they read strength over corner squared.
"Never calls the filter" is unfair: the tau rows carry the 3/5 term, the top row the W's weight. README:26 already says "The leak's strength: bias alone".
Petty? No: the headline names the wrong identity. But say first what scales: Q per electron door times f0^4 is the same for muon and tau to 0.3 %, over a factor of 17 in beat (rate exponent 5.001 +- 0.001).
Sentence: "At lowest order the slow decays read one constant, strength over corner squared. The muon sets it, the tau confirms it to 0.5 %; neutron, pion and hyperons test one shared turns ratio on top. The corner shows in the top, in a 2 % log between quark decays and the muon, and in the W's own door, which with the muon's life gives 81.0 +- 0.7 GeV."

**2. HOLDS, but milder.** The page says "the turns ratios go in as measured" (plan.txt:496).
Sentence: "Once the muon has set it, the weak line has nothing left to turn. The quark decays bring ten borrowed numbers and four picked weights."

**3. HOLDS IF named as one loop.** At strength 0.35 one loop gives charm 1.12 and 1.14; the second (coefficient 21.3, bottom's, from memory) is about as large again: 0.71. And 1.38 GeV fixes charm without color, so the page's reason is half right.
Sentence: "Charm's 55 % has two causes, each about that size: the picked weight (1.27 to 1.67 GeV is a factor of 4) and color's correction, left out for charm and bottom but used for the top. Charm tests nothing better than a factor of two."

**4. HOLDS.** Exact axial part: 3 - 4.5 beta + 12/7 beta^2. The 3 stands outside, so inside it's 4/7. Lambda 0.938 becomes 0.917, Sigma- 0.891, Xi- 0.845: "Lambda within 7 %" and "hyperons within 15 %" both slip. Pion: exact over script 1.0346; exponent -2 gives 1.0337. `corner_factor` gives the tau -0.04 % where the truth is +0.03 %: wrong sign.
Sentence: as on the list, plus these numbers.

**5. HOLDS, small.** README law line 3 has it right.
Sentence: "115 dB from the filter and 60 dB from the weak strength and the three-way split give a Q of 3.5e17."

**6. HOLDS.** "Within 6 %" becomes 7 %. No saved output prints 1,310.
Sentence: "1,461 MeV at lowest order, 1,324 with color's one loop, against 1,420 +190 -150."

**S3 FALLS as worded.** Sentence: "The muon's constant gives both tau rates to 0.5 %. The nuclei's constant gives neutron and pion to 0.5 %. The first-row sum ties the two to 0.2 %, 2.4 uncertainties off."

**One sentence for an engineer:** "Far below the W's corner the weak line is one fixed element: a decay that frees the energy E runs at 3.47e-5 per second times E in MeV to the fifth power, times the turns ratio squared, times a number worked out from the loads (1 for muon and tau to an electron, 9.6 for the neutron)."

**Nobody has it:** the first-row sum and the W-door corner belong on the page. They could have sunk "one filter".
