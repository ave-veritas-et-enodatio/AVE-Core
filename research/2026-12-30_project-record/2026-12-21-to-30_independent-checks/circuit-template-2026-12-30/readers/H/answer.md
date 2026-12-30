# H. The papers, second half

I opened every source through a page reader that quotes short pieces; many only as the abstract (for Cassini, hep-ph/0012381 and 1108.3603 that is a gap). The shared web budget ran out twice, and CODATA 2022's section IX I saw by its headings only. Sums: `check.py`, `check2.py`. P = PLAN.txt line, K = TOOLBOX.txt line, T = unit test.

## What to mend, most important first

**1. The magnet row is a circle (P228-232, T3).** Said: "206.768 from weights, 6.26 millionths less from loads", "The same to all these digits". The muon's recommended weight is read from muonium's magnet splitting, and the recommended magnet ratio comes out of the same adjustment. Fingerprint: the two sides agree to 1e-10, some 200 times inside their 2.2e-8 error.
Counter-case tried: item 11's paper has a weight from recoil, 206.76838(17), and quotes 206.768277(24) from the magnet. That gives loads of 6.8 +- 0.8 ppm against 6.26.
BY LABEL as written; STANDS with the recoil weight. R (quantum electrodynamics). Quite sure; CODATA's route is partly from memory.
Mend: "loads read 6.8 +- 0.8 ppm, circuit 6.26 (weight from recoil)".

**2. The tick row is no circle, but it's the same check as row 1 (P208, P222, T2).** Said: "the weights alone give the atom's new tick to 1 part in 10 million". True: 0.89. The weight comes from another interval of the same atom. But the gap is 220 MHz, 22 times muonium's error; the paper's full sum, 2,455,528,935.4(1.4), closes it.
STANDS. M tick, R weight. Sure.
Mend: add "the 220 MHz left over is loads that don't follow the rate alone; T2 and T3 share one independent reading, good to 0.8 ppm".

**3. "0.2242 against 0.2243" compares two different things (P438).** Two coils, one without its own spring, give the tangent of the angle as sqrt(down/strange). The exact sine is 0.2188. That misses by 2.4 %, about 2.9 uncertainties (weight errors 0.07 and 0.8 MeV, from memory).
Counter-case: mixing among the up kinds could close the gap, at the price of a setting; the paper keeps them unmixed.
STANDS ONLY IF called first order. T the tangent (two coils, equal mutual terms), M the angle. Sure.
Mend: "0.219 +- 0.002 against 0.2243; 0.2242 at first order".

**4. The neutrino ring's fuller printed form already misses (P426-432).** "Not measured" is right for the lightest weight. But the cited paper also fixes the ring's angle, the charged one plus 15 degrees. The ratio of the two differences is then 0.03084; JUNO reads 0.02945 +- 0.00044, 3.2 uncertainties away (normal order).
The row STANDS for the sign flip alone. M against P. Sure.
Mend: add this to "What speaks against it".

**5. "The one real one-way effect: kaons, 53 dB down" (K44).** Not the only one: arXiv 1207.5832 is titled "Observation of Time Reversal Violation in the B0 Meson System" (title seen only). The cited abstract has no decibels; 53 dB is the project's own sum. Quite sure.
Mend: "One-way effects: kaons (53 dB down) and bottom mesons".

**6. Cassini's figure sits on the wrong quantity (T16).** gamma = 1 + (2.1 +- 2.3)e-5, but the whole pace drop goes as (1 + gamma)/2: 1.0000105 +- 0.0000115. No ohms were read. Sure.
Mend: use that number, or write "gamma". P499 is fine.

**7. "over 2.4 x 10^34 years" (P154)** is one door only, positron and pion; particles.tsv says so. PDG's proton life is "> 9 x 10^29 years". Sure.
Mend: give both, with the door named.

**8. "each within about 3 %" (P457)** holds for the middle values (worst 3.0 %). The sum's own errors run from 1.4 to 9 %, 3.5 % for the proton. Up and down are taken equal, and pions of 190 MeV and more are extrapolated to the real weight. "The rest is color's waves" isn't in the paper; the quarks' motion counts too (from memory).
Mend: "middle values within 3 %, own errors up to 9 %"; "the rest is color's waves and the quarks' motion".

**9. "It would take a strength near 1" (P457)** is the quenched case, four flat directions: 1.047 or 0.934. With one kind of loop the tables run mostly from 1.6 to 2.5 and shift with vertex and gauge. The plan's 1/110 includes loops, so its fair partner is about 2.
STANDS, and "too weak" gets stronger. B. Mend: "near 1, or about 2 with loops".

## Verdict for each source

| # | Verdict | In the source |
|---|---|---|
| 1 | SAYS SO, loosely | GW250114, main tone: 0.02 +- 0.02 (90 %) off Einstein's value for the weight and spin read from the same signal. So 4 % is the outer edge. Overtone and (4,4): "tens of percent" |
| 2 | SAYS SO | "more than two standard deviations away from the measured value, 1.7842 GeV/c2"; "The original prediction was right!" |
| 3 | SAYS SO | One root negative; lightest 3.94e-4 eV on 2006 data, 3.6e-4 today |
| 4 | SAYS LESS | Credits Weinberg and Gatto, Sartori, Tonin; no "0.2242" |
| 5 | SAYS LESS | The exact pattern only. The "relaxed" 0.3182 needs its own source |
| 6 | SAYS SO | All three numbers; 2.509e-3 is for normal order (inverted: -2.482e-3) |
| 7 | SAYS LESS | In: pion, kaon, and Xi or Omega. Out: nine |
| 8 | SAYS LESS | Point 9 |
| 9 | SAYS SO (plan), SOMETHING ELSE (T16) | Point 6 |
| 10 | SAYS SO | Weights and hyperon shares match the scripts; neutron 878.3 +- 0.4 s, so "878.319" has digits too many |
| 11 | SAYS SO | "2 455 528 941.0(9.8) MHz" |
| 12 | SAYS SO | "The most precisely determined property of an elementary particle". Clocks aren't in it; hydrogen's tick (4.2e-15) carries more digits |
| 13 | SAYS SO | 2 466 061 413 187 035 (10) Hz |
| 14 | Points 1, 2 | Section IX's headings name muonium |
| 15, 0905.2975 | SAYS LESS | Prints 0.3737 - 0.0890i; Q 2.10 follows, without spin only. Add that |
| 15, 1108.3603 | SAYS LESS | Resistors for Feynman diagrams, nothing on the electron's magnet |
| 15, hep-lat/0505012 | SAYS LESS | 1.248(13) fm with pions of 640 MeV; for light quarks 1.13 +- 0.10. Write 1.1 |
| 15, hep-ph/0012381 | SAYS LESS | Point 5 |
| 15, hep-ph/0404182 | SAYS SO | New physics below about 5.6e18 GeV |
| 15, physics/0610054 | SAYS SO | "the engineering attitude", from waveguides |
| 16, 2005.03799 | SAYS SO | But right-handed "is calculated from the unitarity constraint"; T6b lists it as measured |
| 16, 2504.15711 | SAYS SO | 90 % C.L. T10's "nought: the two neutrals are not tied" clashes with the template's coupled neutrals; write "far too small to see" |

## Energy and rung
For the proton, 9 of 938 MeV is told; the collision that makes the pair pays for all. All rows stay CONSISTENCY. Points 3 and 4 weaken two compression candidates; neither is struck.
