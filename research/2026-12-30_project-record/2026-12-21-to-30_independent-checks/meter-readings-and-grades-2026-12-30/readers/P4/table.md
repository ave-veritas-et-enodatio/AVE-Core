# P4. Lines 9 to 16, id by id

The file holds 33 readings on lines 9 to 16 (and 26 on lines 1 to 8), not 31 and 28. "Full" means I searched the paper's full text and read the passage that carries the number. "PDG" means the page reader quoted the 2026 table to me. Errors are one error unless it says otherwise.

| id | opened | verdict | the source's words | what to change |
|---|---|---|---|---|
| fall_alike | full, 2209.15487 | RIGHT | "η(Ti, Pt) = [−1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10−15" | nothing (2.75 put together) |
| clocks_up | full, 1812.09161 | number RIGHT, range WRONG | "decide to take our final result from this clock only"; then "(4.5 ± 3.1) × 10−5" for the part from gravity alone | one clock on one satellite; or swap to 1812.03711, "(0.19 ± 2.48) × 10−5 at 1 sigma", two satellites |
| light_late | through 1403.7377 | number RIGHT, wording off by a factor of two | "γ − 1 = (2.1 ± 2.3) × 10−5" | the lateness goes as 1 + γ, so the miss of the whole is 1.05(1.15)e-5 (my sum) |
| dragged_gyro | full, 1105.3456 | RIGHT | "−37.2 ± 7.2 mas/yr ... GR predictions of ... −39.2" | add satellites' orbits, 1910.09908: "(0.9910±0.0006)±0.02 to ±0.04", where 1 is the law. A 2026 result (Nature 655, 332) exists, and I couldn't open it |
| pulsar_loss | full, 2112.06795 | RIGHT | "0.999963(63)"; "at a level of 1.3 × 10−4 with 95% confidence" | nothing |
| gravity_pace | full, 1710.05834 | number RIGHT, range WRONG | "we conservatively use here D = 26 Mpc"; "we assume the SGRB signal was emitted 10 s after the GW signal" | 85 million light years; light set out 0 to 10 s after |
| gravity_two_waves | full, 1811.00364 | RIGHT | "(base ten) logarithm ... +20.81 ± 0.08 and +23.09 ± 0.08"; "We leave the analysis of mixed-mode content to future work" | say that mixes are tested by now and stay open, 2603.19019: "their results remain uninformative" |
| bell_electrons | full, 1508.05949 | RIGHT | "S = 2.42 ± 0.20", 245 trials, 1.3 km | second run 2.35 ± 0.18, both "S = 2.38 ± 0.14" (1603.05705) |
| bell_chips | page reader, PMC10172133 | RIGHT | "2.0747 ± 0.0033"; "d = 32.824 m" | nothing |
| bell_light | full, 1707.01339 | RIGHT | "2.37±0.09 under strict Einstein locality conditions" | nothing. The paper claims locality, and no closed detection gap |
| muon_life | PDG | RIGHT | "(2.1969811 ± 0.0000022) × 10−6 s" | nothing |
| one_sided | full, 1104.3632 | RIGHT | "1.000 84 ± 0.000 29 (stat.) +0.001 65 −0.000 63 (syst.)" | nothing |
| no_second_w | full, 2112.03949 | number RIGHT, condition missing | "For N masses m_N equal to half the W_R mass m_WR (m_N = 0.2 TeV), m_WR is excluded at 95% confidence level up to 4.7 (4.8) and 5.0 (5.4) TeV for the electron and muon channels" | needs a heavy partner neutrino lighter than this W. Newer: "extends to about m(W_R) = 6.4 TeV ... at m(N_R) < 1 TeV" (2304.09553) |
| no_twin | full, 2411.07143 | RIGHT for the electron only | "1220 GeV (1270 GeV) and 320 GeV (400 GeV) for vector-like electrons (muons) in the doublet and singlet scenarios" | name the kinds. The tau's twin: "below 1045 GeV and in the mass range 125–150 GeV" (2202.08676) |
| w_weight | PDG | RIGHT | "80.3625 ± 0.0077 GeV"; "does not include the AALTONEN 22 measurement by CDF" | say that 80.4335 ± 0.0094 is left out. It lies 5.8 errors away (my sum) |
| z_weight | PDG | RIGHT | "91.1879 ± 0.0020 GeV" | nothing |
| ripple_weight | PDG | RIGHT | "125.13 ± 0.11 GeV (S = 1.5)" | say that the error was stretched by 1.5 because the readings disagree |
| ripple_rate | PDG review; full, 2602.18611 | RIGHT | ATLAS 1.023 (+0.056 −0.053); CMS "1.014 +0.055 −0.053" | the note: see answer.md, point 5 |
| proton_weight | full, 2409.03787 | RIGHT | "1.672 621 925 95(52) × 10−27 kg" | nothing |
| proton_reach | full, 2409.03787, 2602.14980 | RIGHT, range mixed | "8.4075(64) × 10−16 m" is the adjusted value of all; the muon alone has "0.84060(39) fm" | pick one. PDG's own entry not opened. New from plain hydrogen: "0.8406(15) fm" |
| bursts_low | full, 0903.0900 | number RIGHT, but not the sharpest, and the newer one MISSES | "2.14 ± 0.01 ± 0.07 at 3.65 GeV" | see answer.md, point 1 |
| bursts_high | full, 0706.2813 | RIGHT | "3.591 ± 0.003 ± 0.067 ± 0.049" at 10.538 | nothing. The six other energies give 3.49 to 3.60 |
| pion_flashes | source not opened; sum redone | number not confirmed by me, target one-sided | 0.98823 times hbar over 7.802 eV gives 8.337e-17 s (my sum; 98.823 percent from memory) | see answer.md, point 6 |
| color_waves_push | full, hep-ex/0603011 | RIGHT | "CA = 2.89 ± 0.03 (stat.) ± 0.21 (syst.)" | range: the event-shape fit that goes into it used "14 to 189 GeV". I didn't see 209 in the color part |
| muon_electron | full, 2409.03787 | RIGHT | "206.768 2827(46)" | nothing |
| tau_electron | PDG, sum redone | RIGHT | "1776.93 ± 0.09 MeV" | 3477.37 ± 0.18 before rounding |
| light_neutrinos | PDG | RIGHT | "2.996 ± 0.007 (Standard Model fits to LEP-SLC data)"; "2.92 ± 0.05 (S = 1.2)" | nothing |
| swap_short | PDG, sum redone | RIGHT for one order | "(2.445 ± 0.023) × 10−3 eV2 (Normal order)" | the other order gives 984 ± 16 km. It sets a difference of squares, not a weight |
| swap_long | PDG, sum redone | RIGHT | "(7.60 ± 0.17) × 10−5 eV2" | sharper: "(7.50 ± 0.12) × 10−5 eV2" (2511.14593), so 33,060 ± 530 km |
| directions_far | full, 1801.08160 | RIGHT for one growth rate | "D = 4.02 +0.07 −0.10 (SHoES) and D = 3.98 +0.07 −0.09 (Planck)" | name the growth rate |
| directions_near | full, 2002.11761 | RIGHT | "excellent fit"; "limiting with 95% confidence any gravitational-strength Yukawa interactions to ranges < 38.6 µm" | nothing |
| galaxies_pull | full, 1609.05917 | RIGHT | "1.20 ± 0.02 (random) ± 0.24 (systematic) × 10−10 m s−2" | say galaxies only |
| matter_left | PDG | RIGHT | "6.04(12) × 10−10" | "protons and neutrons for each grain of light" counts what's left. The oldest light gives 6.123(41)e-10 (my sum from 2.515(17)e-7 over 410.73) |

Sums, all redone: 2.75e-15; 1.74 s over 26 and 40 Mpc give 6.5e-16 and 4.2e-16; 8.26 s over 26 Mpc gives 3.1e-15; +0.00168 and -0.00069; 0.071; 0.083; 0.24; 3477.37(18); 1,014(10) km; 32,630(730) km. All agree with the file.
