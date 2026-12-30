# The sources behind steps 3 and 5, as two readers found them (28 December 2026)

All read through a summarizing model, so compare with the paper before quoting. Some verdicts were softened or turned later by the skeptics (`readers/skeptics/`). Where this file and `CHECK.md` differ, `CHECK.md` holds.

## Step 3, an electron on flashes

**wrong** | arXiv 0808.2956 (Sverdlov, Spinor fields in Causal Set Theory), Sec. 2.2 to 2.4, Eq. 92, 93, 95, 97; arXiv 2306.04800, Section 3 (Concluding Remarks)
- Claim: Nobody has put half units on the steps between flashes, and nobody has light's force on an electron there.
- What it says: 0808.2956, read as summary with short quotations: directions at a flash come from numbers that live on PAIRS of flashes (holonomies). The time axis is taken from a chosen pair ('We will set time axis to go from p to q'), picked by making the scatter smallest. The spinor itself is attached to the event. Eq. 92 and 93 write the grip of a light-type field on it. The author calls part of it 'just a heuristic argument' and works out no wave. 2306.04800, quotation: Johnston's first proposal is 'a path sum involving paths that zig-zag in spacetime', so it runs along steps. Own check: questions.md names 0808.2956, but result.md and the page no longer mention it.

**wrong** | arXiv 1411.6513, Sec. 2 with Table 1, Sec. 5.1, 5.2, 6, Fig. 6; arXiv 1403.1622, Sec. 2.1, 2.2, 3.5, 4
- Claim: The averaged law for a wave without spin in four directions has parts with negative weight and an unstable pair, so print gives up good chances. In two directions the weights stay positive.
- What it says: The facts hold. 1411.6513, quotation: in four directions the weight 'is not positive definite, implying that some modes will have negative energy' (Sec. 5.2); in two 'all modes have positive weight, and hence positive energy' (Sec. 5.1). As summary: there is one unstable pair for the simplest law in four directions, found by computer; the authors quantize it so that it never shows up far away. They leave open 'whether the existence of such negative energy states end up spoiling the theory irrevocably, e.g. by breaking unitarity' (Sec. 6). 1403.1622, quotation: 'precisely two unstable zeros', 'only ... by numerical means'; they found no stable law in four directions, 'but there are an infinite number of such operators'. So the source names negative ENERGY as the price. That is the author's fourth thing (no energy out of nothing), not the third (good chances).

**too strong** | arXiv quant-ph/9902046, abstract, Sec. I.B, IV, V, VII, App. D (first 100,000 of 109,245 characters)
- Claim: Noise that favors no state of rest, felt point by point, makes particles out of the vacuum without end (Pearle). So the law has to listen to very many flashes at once.
- What it says: As summary with short quotations: earlier models with white noise (all beats and wavelengths alike) make particles from the vacuum, 'amounting to infinite energy/sec-vol'. The cause named is the part of the noise that swings in time. The paper's own result is the cure: noise that still has no state of rest, but only the space-like part (tachyonic, about 1 eV), makes no particles from the vacuum. The price is a tiny spread outside light's edge. 'Listen to very many flashes at once' is not the paper's cure.

**too strong** | arXiv 2612.35925, abstract, Sec. II, IV.A to IV.C, Eq. 25 and 26, conclusions
- Claim: A wave feels less than a hopper, because light and gravity's waves average the jolts out.
- What it says: As summary with short quotations: it is about gravity's waves: 'motional narrowing strongly suppresses the observable signatures across all gravitational-wave bands'. The tests are computer runs, mostly for a wave without spin and without weight, in small boxes, with one test for gravity's own kind. For light it only says that the limits from the oldest light 'should be reconsidered at the level of fields'. In two directions the scatter of the phase grew faster than in proportion to time, and the authors can't say whether that lasts. Electrons and waves with weight aren't treated.

**too strong** | arXiv 2208.06519, main text and Table I
- Claim: One lone electron sat still for 7.4 days, so flashes give it at most 2.6 x 10^-9 eV a second.
- What it says: As summary with quotations: 'No such excitation is detected during the 7.4 days'; 638,870 s in five runs, with breaks for calibration; fewer than 4.33 x 10^-6 jumps a second at 90 percent confidence, 83 percent of jumps would be seen, 148 GHz, 0.61 meV a rung. But the electron did not sit still: it was driven along the field with a swing of 60 micrometers. Only its circling stayed on the lowest rung. The paper gives a limit on dark light at one frequency, not on jolts (the step is the author's, and he says so in result.md). Own sum: the step is right, but 2.6 x 10^-9 counts only the two directions across the field. With the third it's 4.0 x 10^-9 eV, or 6.4 x 10^-28 J, a second.

**too strong** | arXiv 0709.0539, Sec. II.A; arXiv astro-ph/0607485, Eq. 21 and Sec. IV
- Claim: A particle on flashes picks up some 0.1 eV at most since the beginning (0709.0539).
- What it says: 0709.0539, as summary with quotations: the 0.1 eV is for a NEUTRINO of 0.1 eV, 'no more than about the rest mass of the neutrino', other kinds far less, and all this if k is under 10^-61 GeV^3 for every kind. It says 'each particle species could have a different k'. astro-ph/0607485, quotation: with that same limit 'a free electron could only gain kinetic energy < 0.1 micro-eV throughout the age of the universe'. Own sum: the page's trap limit, 2.6 x 10^-9 eV a second, comes to 1.1 x 10^9 eV in 13.8 billion years. So the page gives two caps ten billion times apart and points from one to the other.

**too strong** | arXiv astro-ph/0607485, Eq. 11 (rubidium 10^-42), Sec. IV.A (hydrogen 10^-44), Eq. 20 and 21 (neutrinos 10^-61); the author's own formula in jolts.py
- Claim: Old neutrinos give 10^-61 GeV^3, if neutrinos feel the same k, so they are the best limit.
- What it says: The three numbers agree with the paper (quotations). The paper calls the neutrino limit 'somewhat imprecise'; it holds for a neutrino above 0.01 eV. Own reasoning: in the author's own formula k grows with the square of the weight at equal memory, so 'the same k' can't hold there. At equal memory the neutrino limit for 0.01 eV turns into 2.6 x 10^-46 GeV^3 for an electron, about the same as the trap's 4.4 x 10^-46 (shortest memory 4.0 against 3.5 x 10^-17 m). For heavier neutrinos (0.05 eV) the trap is even the sharper one.

**right** | arXiv gr-qc/0311055, description of the model with its figure, Eq. 1, 4, 7, 8, 9
- Claim: A particle picks the next flash that keeps its direction best, among those within its memory L; k by hand from that.
- What it says: The rule is right, as summary: the next flash lies in the future, within the forgetting time, and makes the change of momentum smallest; the new momentum is 'proportional to the vector between e_n and e_n+1'. The hydrogen limit is right: k at most 10^-56 kg^2 m^2 s^-3 (Eq. 8), which rests on 'a heating rate of a millionth of a degree per second would already have been detected'. The paper gives NO estimate of k from spacing, memory or weight; it only says that k 'will depend on ... the forgetting time'. So there is nothing in it to compare the formula with. Own check: I worked the formula again by hand and got the same 0.182 and both powers.

**too strong** | arXiv 2410.05549 (first 100,000 of 120,000 characters); highrung.py
- Claim: One electron watched on a high rung for the same time would sharpen the cap 200,000 times.
- What it says: As summary with short quotations: a proposal, not built: right. But a million rungs is for 0.1 meV (25 GHz) only; the highest rung goes as 10^6 x (0.1 meV / rung energy)^2. Own sum: at 148 GHz, which highrung.py uses, that is about 27,000, so rung 100,000 is out of its reach. Only jumps UP are counted there. On the million rung a state lasts 3.4 millionths of a second, it has to be made again after about 0.34 s, and about 37 percent of the jumps up would be seen. Own sum with those numbers and the same watching time: 12,000 times sharper at 148 GHz, but 2.7 million times at 25 GHz.

**right** | arXiv gr-qc/0605006, Theorem 1 and the numbered remarks after it, footnote 5, conclusion
- Claim: No rule can take a direction in time from a random throw, not even at one marked flash. The paper says nothing about spin.
- What it says: Quotation: 'In dimensions n>1 there exists no measurable equivariant map D: Omega -> H'. The proof holds one point O fixed, and 'In cases of interest, O will actually be a point of the sprinkling'. It goes further than the author says: 'No finite set of timelike and/or spacelike directions at a point' can be drawn from a throw either, but 'a countably infinite set of directions' can. It holds, strictly, for endless flat space only. No word on spin (as summary). Directions exactly along light's edge aren't named in what I got; the author's own argument covers them (own reasoning).

**too strong** | arXiv 1305.0443, abstract, Sec. 1 to 4
- Claim: The one full proposal in print has chances under zero.
- What it says: Quotations: 'mixed norm spaces appear in the construction allowing for negative norm particles and ghosts' (abstract); 'our theory contains positive and negative norm particles and anti-particles' (Sec. 3). So the negative norm is right. 'Full' isn't: 'too many expressions can fit these equations and ... the dimension is put in by hand' (Sec. 2). As summary: free waves only, weight only by a series of steps, no random throw mentioned, no check that the right wave comes out. The spin sits on the flashes. 'The one' isn't right either, because 0808.2956 is a second written proposal.

**right** | arXiv 2306.04800, Sec. 2.1.1 Eq. 15, Sec. 2.1.2 Eq. 22, Section 3
- Claim: Averages for a wave without spin, and what print has for half a unit of turning.
- What it says: Spinless part, quotation: in two directions the average 'for any sprinkling density, is equal to the continuum massive Green function' (Eq. 15); in four it is a limit of endless density (Eq. 22). Right. Spin one-half, quotations: only the closing remarks: 'two proposals', the checkerboard and a 'square root', where 'the square root of a matrix (if it exists) is not unique in general', and such studies 'still have a long way to go'. The review doesn't say whether either gives the right wave, in two directions or in four, on average or on each throw.

**could not open** | arXiv 1010.5514, chapter 6 'Spin-half Particles'
- Claim: The chapter on spin was out of reach, its content comes from 2306.04800.
- What it says: Not read. The page reader keeps only 120,000 characters of the PDF, and asking for a later part gave 'Nothing left to read'. Blind reader B got only to Sec. 3.8.1 in the HTML copy and saw chapter 6 in the table of contents: checkerboard on a causal set, square root of the propagator, mass scattering, general approach. Three searches (titles only) found no paper that quotes what the chapter shows. So the question 'right wave in two directions, on average or on each throw?' stays open. It is the longest known treatment and the one place that could change the author's sentence.

**right** | arXiv 1903.11544 (review of 2019), section on dynamics (first 100,000 characters)
- Claim: In a sum over all throws the rule for chances isn't found.
- What it says: Quotations: the theory 'still lacks a satisfactory quantum dynamics built from first principles'; 'a quantum version of microscopic causality is still missing'; in the model worked out furthest 'the quantum measure does not extend to the full algebra of observables'. As summary: candidates exist (growth step by step with a quantum measure, and a sum weighted by an action), none is finished.

**too strong** | arXiv hep-lat/9307011 (abstract, Fig. 7) and hep-lat/0602021 (abstract and text)
- Claim: With no force the doubles fade; with light's sort of force they come back (two directions); with the strong force in four directions quarks get an extra weight of one over the spacing. 'So both have to be trimmed by hand.'
- What it says: 9307011, quotation: 'the doublers are revived for random lattices in the continuum limit' and 'gauge invariance plays the critical role in this revival'. As summary: a fixed outside field in two directions, 64 to 1024 places, few throws, large scatter. 0602021, as summary with quotations: 'quenched QCD on random lattices in four dimensions', extra weight of the order of one over the spacing, caused by the net's own shape even without force; it concludes that at spacings one can run, the net is far from ordinary QCD. As far as the reader's summary goes, it describes no trimming by hand. Own reasoning: an extra weight can be trimmed with one number, doubles that come back can't.

**too strong** | arXiv 2111.05556, Sec. 1.3, 1.4, 1.5, 5.1 (first 100,000 of 120,000 characters)
- Claim: In Finster's version the smallest size picks a direction in time at every point; the paper calls it a preferred observer and says it breaks the sameness for all observers.
- What it says: Quotations: 'the regularization breaks Lorentz invariance', because 'the vector u distinguishes a time direction' (Sec. 1.3); 'the regularization vector field gives a preferred observer' (Sec. 1.5). So that part is right. But the form that gives this arrow is chosen: 'we use this form of the regularization as an auxiliary hypothesis' (Sec. 5.1), and how the arrow moves is 'an ad-hoc assumption' (Sec. 1.4). As summary: the paper doesn't claim that every version of the theory has it. 'So no version has both' is the author's step.

Not opened: Johnston's thesis 1010.5514, chapter 6: not read. The page reader stops at 120,000 characters, and three searches found no other paper that quotes what the chapter shows, so whether it gets the right wave in 1+1, on average or on each throw, is unknown. Only partly read: quant-ph/9902046 (last 9,000 characters missing), and 1903.11544, 2410.05549 and 2111.05556 (last 20,000 missing). Not looked up: the first papers on random nets from the 1980s, 1409.2568, 0807.2066, 1009.3058, 2307.08864, 0810.5591, and anything newer than 2019 on the rule for chances. All 18 page fetches are used, one of them on the thesis with nothing returned. More requests were refused because the shared page budget had run out; I waited and repeated those I still needed. Everything was read through a summarizing model: quotations are as that model returned them and were not compared with the original pages. From this session's scripts I only repeated the sums for k, the trap, the neutrinos and the high rungs, and did not run the author's dice again.

## Step 5, the closest sign

**wrong** | arXiv 2410.12089 (pdf up to character 100,000 of 120,000, and the abstract page)
- Claim: BICEP3's own data can already read the turn to 0.055 degrees, so 3.6 to 5 sigma alone
- What it says: Abstract (quotation): 'could be improved to sigma = 0.055 deg by adding all of the existing BICEP3 data'; 'we do not derive cosmic birefringence constraints from BICEP3 data in this work'; 'the absolute measurement is currently limited by a systematic uncertainty'. Sec. II E (quotation): 'Our systematic error budget is dominated by the azimuth-dependent angle uncertainty at the level of 0.3°.' Table I has 0.078 with +-0.3 systematic in parentheses (summary). So 0.055 and 0.078 are forecasts of sky noise only. With 0.3 added in squares, 0.28 degrees would be 0.9 sigma and 0.20 would be 0.7 (own reasoning).

**too strong** | settle.py against 2607.27410, 2503.14738 and 2604.18859, plus my own sum (/tmp/claude-0/-home-user/eeb4a542-4cba-5ef9-a6bb-236c5c67de47/scratchpad/step5src/f2.py and mc.py)
- Claim: The whole DESI map moves today's 3.2 sigma to about 4.0 if the drift is real, or to 2.6 if the level is steady
- What it says: The formula multiplies the whole 3.2 by the root of 47/30. But the 3.2 also rests on the oldest light and on supernovae, and DESI's new galaxies don't sharpen those. My sum shrinks only DESI's distance errors by the root of 1.57. Its inputs, DESI's published distances and a short form of the oldest light, are from memory. As a check it gives 2.4 sigma for those two sets, as I remember it from print. Result: DESI plus oldest light grows by 1.15, not 1.25, and with supernovae by 1.05 to 1.11. From 3.2 today a real drift lands at about 3.3 to 3.4 +- 0.3 to 0.4 (simple scaling gives 3.4 to 3.6), a steady level at about 2.9 to 3.0 +- 0.3, and passing 5 has practically no chance. Own reasoning with a toy set of supernovae, distances only, not checked.

**wrong** | arXiv 2604.18859, last sentence before Sec. 1.1
- Claim: The projection in print confirms the author's formula
- What it says: Quotation: 'Given that CMB and DESI BAO data alone are projected to only reach a 3.9 sigma confidence on dynamical dark energy'; the rest as summary: even with the extension of DESI, source Haruki Ebina, private communication, hence supernovae are still needed for 5 sigma. No DESI release is named. The extension means 63 million by 2028 (DESI news), not 47 million. The author's formula gives 4.5 from 3.1 for 63 million, so it does NOT agree. If only DESI's distances get better, my sum gives 3.1 x 1.27 = 3.9, which does fit the printed number (own reasoning; which starting value the projection used isn't stated).

**too strong** | arXiv 2604.18859, abstract, Sec. 2.2, 4, 5.1, 5.3, Fig. 15
- Claim: One year of Rubin's supernovae measured by DESI gives over 5 sigma
- What it says: Abstract (quotation): 'capable of measuring dynamical dark energy at the > 5 sigma level with just one year of data'. Sec. 2.2 (quotation): evaluated 'at the DESI+CMB+Union3 best-fit values of w0 = -0.667, wa = -1.09'. Summary of 5.1: from 3.8 today to 5.9 sigma with an extra set of nearby supernovae, 5.3 without; DESI's present program (without the new triggers) 5.1 and 4.5. Sec. 5.3: from just below 5 to 7, depending on calibration and scatter. Needs a new program: 320 days, 7,500 Rubin objects. The start is 3.8 sigma (Union3), not the 3.2 (DES) that the page quotes as today's. Scaled down to 3.2, 5.9 becomes about 5.0 and 5.3 about 4.5 (own reasoning, rough).

**right** | arXiv 2607.27410 (abstract; Sec. VI A; the pdf text was cut at 120,000 characters)
- Claim: 2.7 sigma with the oldest light, 3.2 with supernovae (July 2026)
- What it says: Abstract (quotation): 'at 2.7 sigma for the combination of DESI and CMB data, and at 3.2 sigma when also including supernovae'. Sec. VI A (quotation): 'we only present results for the DES-Dovekie sample, as it provides the tightest constraints'. Data: DESI's three-year distances plus the shape of the hydrogen forest, and Planck PR4, ACT DR6, SPT-3G D1 (summary). Submitted July 29, 2026.

**right** | DESI news, April 15, 2026 (desi.lbl.gov). I didn't open Berkeley Lab's own page.
- Claim: Whole map: 47 million, first results due in 2027
- What it says: Quotations: 'DESI has now successfully mapped more than 47 million galaxies and quasars, as well as 20 million stars'; 'with the first dark energy results from DESI's full five-year survey expected in 2027'; 'continue mapping the sky through 2028 ... aiming to gather 63 million total extragalactic redshifts'. The goal was 34 million.

**too strong** | arXiv 2503.14738, abstract and introduction
- Claim: 30 million in the three-year set, 14 million used
- What it says: Abstract (quotation): 'baryon acoustic oscillation (BAO) measurements from more than 14 million galaxies and quasars'. Introduction (quotation): 'with redshifts of more than 30 million galaxies and quasars'. Drift preferred at 3.1 sigma with the oldest light, 2.8 to 4.2 with supernovae (summary).

**right** | arXiv 2607.28918, abstract page (read as summary)
- Claim: Stricter statistic, one bin
- What it says: E-values, DESI distances only against a fixed Planck background, no supernovae. Three-year set alone: 33.97 (p at most 0.0295), ABOVE their threshold of 20. Averaged with the first-year set: 17.51, below it. Without the bin LRG2: 0.49. Corrected for looking at seven bins, no rejection is left. The authors call the signal fragile and dependent on the choices made.

**right** | arXiv 2608.06480, abstract page (summary)
- Claim: 0.277 +- 0.057 degrees, 4.8 sigma at face value
- What it says: One author (Eskilt), August 6, 2026, Planck PR4 plus ACT DR6: 0.277 +- 0.057 degrees, 4.8 sigma, taking the telescopes' stated angles 'at face value'. With the dust handled more carefully it's 3.5 sigma. No strong conclusion until the instrument errors are understood.

**right** | arXiv 2612.13768, 'Joint estimate' and 'Discussion'
- Claim: 0.20 degrees at 2.7 sigma
- What it says: 0.200 +- 0.036 (stat) +- 0.064 (calibration) degrees, 2.7 sigma, with ACT's optics model setting the zero for both telescopes. Planck alone with that zero: 0.048 +- 0.123, so no turn. Quotation: 'Thus the 4.8 sigma significance depends on adopting the dust calibration route for Planck and ACT optics model prior.' Date on the paper: December 10, 2026.

**too strong** | 2608.06480, 2612.13768, 2410.12089 together
- Claim: The turn is nearer to 5 sigma than the drift
- What it says: 1.03 holds only for 4.8 sigma at face value. With one common zero both signs stand at 2.7 sigma, and the missing factor is 1.85 for both (author's own output file). What's missing for the turn is a better angle in the lab (0.064 of the total 0.074 degrees), and BICEP3's was at 0.3 (own reasoning from these pages).

**too strong** | arXiv 2612.13768, 'Frequency dependence'; 2608.06480 abstract page
- Claim: The turn is alike at all colors
- What it says: With ACT's 90 GHz channels as reference (plus 220): -0.328 +- 0.176 +- 0.066 degrees; with 150 (plus 220): +0.130 +- 0.109 +- 0.069. Difference -0.458 +- 0.176, 2.6 sigma. The author read this paper but doesn't mention it. 2608.06480's abstract page says nothing on color; I didn't open its full text.

**right** | Two web searches, titles only; date question also put to 2410.12089
- Claim: No dated next reading for the turn (Simons Observatory, BICEP3, SPT-3G, CLASS)
- What it says: No title names a date for a result. 2410.12089 gives none. Hits I didn't open: 2611.31235 (Simons Observatory, methods to set the angle), 2610.03876 (forecast for patches), 2607.17500, 2603.06812.

**too strong** | arXiv 2307.13743, abstract, Sec. 4.1, 5.1, 5.2, 7 (summary, with short quotations)
- Claim: Everpresent Lambda does somewhat worse, and a small number rescues it; a steady reading in 2027 would squeeze flashes
- What it says: The best of 100,000 random histories is about 157 worse in chi-squared than the steady level (Sec. 7: 'more than 150.0 greater'); with the wobble switched down by hand around the time the light set out, still about 20 worse. The free number (alpha, tried from 0.001 to 0.02) isn't free there but follows from the amount of matter and today's expansion; the best fits have 0.0026 to 0.0041, and no rescue by a small one is claimed. Allowed variations are 'significantly smaller than what is typical for Everpresent Lambda'. Against supernovae 16 of 90,000 histories beat the steady level. A small number would also make it hard to reach today's 70 percent (own reasoning).

**too strong** | arXiv 2307.13743, introduction, Sec. 6.3.1 and 7 (summary)
- Claim: Size of the wobble
- What it says: The wobble is on average of the order of the dominant energy density at each epoch. Today that's about the level itself, but earlier it's as large as matter or light, far above today's level.

**right** | arXiv 2610.04909 (Vafa, review), Sec. 2, 7, 9, Appendix A (summary)
- Claim: A moving level helps strings; short-distance size 0.1 to 10 micrometers
- What it says: Yes: two conjectures say the level can't stay fixed. The hinted drift fits only with a second effect. The dark matter's mass changes along with the level, so the crossing of w = -1 is only apparent; that model fits about as well as the free curve, 2.5 to 4.0 sigma over a steady level depending on the supernovae. The fitted slope, 1 +- 0.2, is below the 1.4 that the conjecture asks for far out, so the field has to sit in the interior, near an unstable point. Size 0.1 to 10 micrometers, tests down to about 30: as claimed.

**too strong** | arXiv 2610.04909, Sec. 7 (summary) and own reasoning/memory
- Claim: One plain field with one or two numbers copies the hinted drift
- What it says: The best fit crosses w = -1. A single ordinary slowly moving field can't do that (memory, a known result). The source needs a link to dark matter to make it look that way, so a further number besides the field's slope.

**too strong** | arXiv 2211.06849, around Eq. 10 (short quotations). 2012.11576 not opened.
- Claim: Whole steps of 1/137, half the sky, mean 0.21 degrees, patches just allowed
- What it says: Quotations: 'the fine structure constant, alpha=1/137 rad ~ 0.42 deg'; 'beta ~ 0.21 c_gamma deg'; 'approximately equal to 1/2 when averaged over the entire sky'; 'the prediction shown in the figure barely satisfies the current limit', with 0.36 degrees assumed there. So both numbers carry a free factor c_gamma, which the author leaves out. For 0.20 to 0.28 degrees the patches would be only 0.3 to 0.6 times as strong (own reasoning), so the 2022 limit has some room. I didn't look for newer limits.

**could not open** | arXiv 1603.04317, not opened (page limit reached)
- Claim: Films turn light in whole steps of 1/137, to half a percent
- What it says: From memory only: light sent through films of a topological insulator turned in steps set by the fine structure constant, with a measured value near 1/137.9. That would be about half a percent off.

**too strong** | arXiv 2612.10143, a review of loop quantum cosmology, introduction, Sec. 4.2.1 and 4.3 (summary; Sec. 5 was cut off)
- Claim: The version has a free number and nothing could strike it out
- What it says: Marks appear below multipole 30 and are said to ease known oddities. The start is chosen with the help of the measured spectrum, about 16 e-folds before inflation. But it also names a second effect: the share of light scattered on its way (tau) comes out about 10 percent higher than in the standard model, today known to 13 percent, with planned missions aiming at 1 percent.

**right** | rubin.community/t/.../13143
- Claim: The supernova year has been asked for, no decision (Rubin community post, December 15, 2026)
- What it says: The supernova collaboration (DESC) writes to Rubin's survey committee. Quotation: such a program could end up 'distinguishing dynamical dark energy from a cosmological constant at 5sigma in the next two years' with DESI Run 1. The commitment to a spare-fiber program is asked of DESI Run 2, which starts in 2029. DESI spectra for the HOST galaxies of supernova candidates are already being taken. No decision date (all but the quotation as summary).

**too strong** | ESA, Euclid DR1 timeline (update of June 15, 2026)
- Claim: Euclid reads the drift in mid-2027
- What it says: Quotation: the complete release 'will then follow in mid-2027', with the higher-level products for clustering and weak lensing. A first part, raw data and images over about 1,900 square degrees, was set for November 2026. The page doesn't mention results on dark energy.

Not opened: Pages: 18 fetches used, which is the limit. The shared page budget refused two batches and part of a third; I waited each time and then went on.

Not opened: 2012.11576 (its claim is covered only through 2211.06849), 1603.04317 (memory only), Berkeley Lab's own news page (only DESI's), and the search hits 2611.31235, 2610.03876, 2607.17500 and 2603.06812 (titles only).

Read only in part: 2607.27410 (text cut at 120,000 characters, so I didn't see its table of drift values), 2604.18859, 2503.14738, 2410.12089, 2307.13743 and 2612.10143 (the last part of each is missing; Sec. 5 of 2612.10143 wasn't in it). Read as abstract page only: 2608.06480 and 2607.28918.

All pages went through a summarizing model. Where I write 'quotation', it's that model's quotation, not checked against the original.

Not checked, because not in the job: the proton, cosmic rays, noise in space, a lone magnetic pole and the energy table. No memory of the user was used.
