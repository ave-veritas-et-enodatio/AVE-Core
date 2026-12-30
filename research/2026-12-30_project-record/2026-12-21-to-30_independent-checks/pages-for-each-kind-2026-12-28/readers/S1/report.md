# Report S1: does each source say what the page says?

## Answers in brief

- All 23 different links opened (three of them are used twice on the page). **None is dead or on the wrong subject.** 13 say it, 9 say it with a condition the page leaves out, 1 says something else on part of the point.
- **The one to repair: the Higgs line.** "Gives about 130" is in the source. "Three times its own error too high" isn't true of "the same sum":
  - The 2009 paper's own error is 2.2 GeV, so 130 against 125.2 is about twice its error.
  - "Three times" only comes out with ±1.5 GeV, which the 2019 paper quotes for a different number: a lower bound of 129.6 from other papers.
  - With a top quark of 172.57 GeV, the 2009 paper's own formula gives **128.7**, not 130. That is 3.5 GeV too high, 1.6 times its error (own computation).
- **Same line, "one sign by hand":** the 2009 paper takes the sign it needs for the Higgs from earlier calculations in a simpler theory. What it "simply assumes" is the size of a different term, the top quark's.
- **Dark energy from "only readings":** the page names one thing put in by hand. The source has two: the fitted number, and a starting level set to zero. The page does mention the zero for Flashes, so the two lines aren't treated alike. The extract also names no loop gravity, only "quantum gravity" in general.
- **Partners up to 2.3 TeV:** true only for the gluon's partner, with a very light lightest partner. Others are lower: 1.3 TeV for the top's, 0.7 TeV for the electron's and muon's.
- **"Comes out by itself" (gravity for small ripples, whole charge):** both are shown only for a universe unlike ours. The page says so two bullets later, about something else.
- **The instrument for noise in space:** being built, yes. But the article, as extracted, never mentions holography, and says the start date is uncertain.
- **Sums by hand:** 1.3 mPa, 2 x 10^49 J/m3, 59 powers of ten and both temperatures are right. "Fewer than 100 digits" depends on how you count: about 78 as information, about 107 as figures written down.

## How far this can be trusted

- **I saw extracts only, never a whole text.** The fetch tool has a small model read the page and answer. Quotes below are as that tool gave them; I couldn't compare them with the raw text. "Abstract" means only the abstract page was opened.
- For the long papers the tool read the first 100,000 characters. The end was not read for 1508.07161, 1711.05183, 0710.1675, 2606.21522, 2401.01939, 2612.12480, 0708.4231, 2207.00606 and the particle-data review.
- Used: 26 fetches (one came back empty and was repeated, two were second looks) and 5 searches.

## Table, worst first

| # | Link, and what the page says | Verdict | Deciding words | Numbers and remarks |
|---|---|---|---|---|
| 1 | [1907.12521](https://arxiv.org/html/1907.12521): the same sum gives about 130, three times its own error too high | **Says something else** on "three times its own error". Says it on "about 130" | "Taking into account the current top quark mass measurements this value is m_H ≈ 130 GeV"; "lower stability bound is m_H > (129.6 ± 1.5) GeV [44, 45]" | Uses top = 173.0 ± 0.4 GeV; two-loop value 130.5. The ±1.5 belongs to the bound, not to this sum: (129.6 − 125.18)/1.5 = 2.9. The extract gives no count of errors. With the 2009 sum's ±2.2 it's about 2. See "The Higgs line" below |
| 2 | [0912.0208](https://arxiv.org/html/0912.0208): 126 GeV, give or take 2.2, December 2009; one sign by hand, no new particle in between | **With a condition left out** | "the evidence that this is indeed the case ... comes from computations of [11, 12], giving a_λ ≈ 3.1, A_λ ≈ 2.6"; on the top's term: "we will simply assume that a_h < a_h^crit" | 126 and 2.2 are right. Left out: 2.2 is the "theoretical uncertainty" only; 126 holds for a top of about 171 GeV, and each 2.1 GeV of top moves it by 4.1. With the opposite sign for the Higgs term there is only a range, about 126 to 174. "No intermediate scale" is confirmed (tool's paraphrase) |
| 3 | [1711.05183](https://ar5iv.arxiv.org/html/1711.05183): matter loses a little energy to the grain of space, and that adds up to dark energy (2017); one number by hand | **With a condition left out** | "'friction-like' force encoding the noisy interaction with the underlying spacetime granularity"; "agreeing in order of magnitude with its observed value" | Result: Λ ≈ 4α Λ_obs, with α "that fits the observed value", of order 1. Left out: a protective symmetry is assumed to set the starting level to zero (paraphrase). No loop gravity named in the extract, so the place under "Only readings" is the page's own reading |
| 4 | [Particle Data Group 2026](https://pdgweb.lbl.gov/2026/reviews/rpp2026-rev-susy-2-experiment.pdf): no partner seen, up to some 2.3 TeV in the simplest cases | **With a condition left out** | "none of the searches performed so far have shown significant excess"; "For gluino masses rather similar limits of about 2.3−2.4 TeV are obtained" | Gluon's partner only, with a nearly massless lightest partner. Light quarks' partners 1.75 TeV (1.3 for a single one), top's about 1.3, electron's and muon's 0.7. With a heavy lightest partner, often no limit. Revised August 2025, searches up to August 2023 |
| 5 | [Physics 19, 18](https://physics.aps.org/articles/v19/18): noise in space, in one version; an instrument is being built | **With a condition left out** | "being built"; "the experiment's start date is uncertain"; theory "still a work in progress" | GQuEST at Caltech, arms of about 7 m. By the extract the article never mentions holography, so it doesn't tie the noise to "Links first". That tie needs its own source |
| 6 | [1312.7856](https://arxiv.org/abs/1312.7856): gravity for small ripples comes out by itself | **With a condition left out** | Paraphrase of the abstract: the linearized equations, around pure anti-de Sitter space | "Small ripples" is right. Left out: a universe unlike ours, and an edge theory that already has a gravity twin. Abstract |
| 7 | [1810.05337](https://arxiv.org/abs/1810.05337): whole charge comes out by itself | **With a condition left out** | "internal gauge groups must be compact"; "nontrivial consequences of the non-perturbative consistency of the correspondence" | "Compact" means charge in whole steps (that step is my knowledge, not the abstract's wording). Shown within holography only. Abstract |
| 8 | [2612.12480](https://arxiv.org/pdf/2612.12480): 29 settings for 13 readings, misses by some 20 percent, electron 1.5 times too heavy | **With a condition left out** | "Across the 29 physically independent continuous real parameters ... we fit 13 observables"; "RMS log-mass error of 0.195" | Electron 0.744 ± 0.032 against 0.511 MeV = 1.46 times. The 20 percent is a typical miss over the **nine masses only**; I get 0.194 from its table. Worst after the electron: charm +28, bottom −21 percent. Settings are chosen to fit, "phenomenologically"; what holds them is left for later. December 2026 is from the arXiv number |
| 9 | [2307.13743v1](https://arxiv.org/abs/2307.13743v1): a wobble fits the oldest light far worse than a steady level | **With a condition left out** | χ² still "much larger than that of ΛCDM" | Right for the models tested. Left out: for a small fraction of random runs the wobble fits the supernovae better. The abstract gives no number. The link is to v1; a v2 exists (seen in the search list, not opened) |
| 10 | [2301.03433](https://arxiv.org/pdf/2301.03433): 1/137 stands still to 2 parts in 10^19 a year | **With a condition left out** (small) | "(1/α)(dα/dt) = 1.8(2.5) × 10⁻¹⁹ per year", "compatible with zero" | The error is 2.5, so "2 to 3 parts" is fairer. If it's one standard error (not stated), 95 percent reaches about 7 parts. 2016 to 2022, one ytterbium ion |
| 11 | [1808.09440](https://arxiv.org/abs/1808.09440): whether empty space can push apart at all is disputed | Says it | "consider these conjectures problematic and not well motivated" | It is **one side** of the dispute: it argues against the claim that such space is impossible. A link to the other side would help. Abstract, 2018 |
| 12 | [0708.4231](https://arxiv.org/pdf/0708.4231): partners of 1 TeV leave some 59 powers of ten | Says it | "giving at least (1 TeV)^4 ≈ 10^−64"; observed "1.5 × 10^−123" | That's 58.8 powers. The abstract rounds to "at least 60". "At least" is missing on the page. 2007 lectures |
| 13 | [Scientific American](https://www.scientificamerican.com/article/found-a-quadrillion-ways-for-string-theory-to-make-our-universe/): at least a quadrillion versions with the right one-sided particles; the 174 GeV not shown | Says it | "there are at least a quadrillion such solutions"; "still have to work out the couplings or interactions" | The Higgs isn't mentioned in the extract, so "hasn't been shown" is the page's inference. Two outside experts: "far from matching perfectly with the standard model". A magazine, not the paper |
| 14 | [1511.03209v1](https://arxiv.org/abs/1511.03209v1): one shape, a number with some 272,000 digits | Says it | "gives rise to O(10^272,000) F-theory flux vacua" | Right number, one shape. Abstract, 2015, link is to v1 |
| 15 | [2401.01939v2](https://arxiv.org/html/2401.01939v2) (twice): all numbers are settings of its fields; a review | Says it | "all dimensionless couplings are dynamical"; "determined by vacuum expectation values of scalar fields" | An invited review. It says "couplings", not "the 26 numbers". Discrete choices of the shape come on top, as the page says |
| 16 | [0710.1675](https://ar5iv.labs.arxiv.org/html/0710.1675): it wobbles, as large as whatever weighs most; said before it was measured; middle put at zero by hand | Says it | "always comparable to the Hubble scale"; "possibly the earliest theoretical prediction of a non-zero Λ"; "let us assume that, for reasons still to be discovered, the value about which Λ fluctuates is strictly zero" | This text is from 2007, after the measurement. It reports the earlier prediction, and "possibly" is the author's word about his own work |
| 17 | [2207.00606](https://arxiv.org/pdf/2207.00606): an atom inside fits the books at the edge, for a whole class of edges | Says it | "For E<0 we have bound states"; "the spectrum of the hydrogen atom for E<0" | Class: edge theories with a large gap whose parts nearly ignore each other. Two generic slow particles, no electron in the extract. "No edge that we found" is the page's own claim |
| 18 | [1608.05687](https://arxiv.org/abs/1608.05687): couple two edges and a bridge opens, held by negative energy | Says it | "couples the two boundaries of an eternal BTZ black hole"; "negative average null energy"; "renders the Einstein-Rosen bridge traversable" | The bridge is already there; the coupling makes it passable. "Becomes passable" is closer than "opens". Abstract |
| 19 | [2302.07897](https://arxiv.org/abs/2302.07897): the 2022 claim is disputed | Says it | "the learned Hamiltonian does not exhibit thermalization" | The original authors answered in [2303.15423](https://arxiv.org/abs/2303.15423v1) (seen in the search list, not opened). Abstract |
| 20 | [1005.3035](https://arxiv.org/pdf/1005.3035) (twice): take links away and space pulls apart until it tears; a short essay | Says it | "pull apart and pinch off from each other" | About 7 pages, 2010. An argument, for a universe unlike ours (the page says so). The picture may fail before the links reach zero |
| 21 | [2606.21522](https://arxiv.org/pdf/2606.21522) (twice): strong evidence in imaginary time, first results in real time, very likely one number more; a review of June 2026 | Says it | "beyond reasonable doubt"; "promising first results"; "very likely" for three free directions | Three directions: dark energy's level, gravity's strength, and one mix of squared-curvature terms. So one more than now. Dated 19 June 2026 |
| 22 | [1812.08235](https://arxiv.org/abs/1812.08235): color's vacuum melts at 1.8 trillion degrees | Says it | "T_c(0) = (156.5 ± 1.5) MeV" | = 1.816 ± 0.017 trillion K. It is a gradual change, not a sharp melting. Abstract |
| 23 | [1508.07161](https://ar5iv.labs.arxiv.org/html/1508.07161): the 174 GeV fades near 1.9 × 10^15 degrees | Says it | "T_c = 159.5 ± 1.5 GeV"; "a smooth cross-over" | = 1.85 × 10^15 K. "Fade out" fits a smooth change |

## The Higgs line, worked out

The 2009 paper's formula (its Eq. 12, from the extract): 126.3 + 4.1 × (top − 171.2)/2.1 − 1.5 × (α_s − 0.1176)/0.002, in GeV. I put in α_s = 0.1180 (from memory).

| Top quark, GeV | Where from | Formula gives | Above 125.2 by | In units of its own 2.2 |
|---|---|---|---|---|
| 171.3 | 2009 paper | 126.2 | 1.0 | 0.5 |
| 173.0 | 2019 paper | 129.5 | 4.3 | 2.0 |
| 172.57 | Particle Data Group value as listed in 2612.12480 | 128.7 | 3.5 | 1.6 |

A wording that the sources carry: "With the top quark's weight as measured since, the same sum gives 129 to 130, some 4 GeV too high; its own error is 2.2. It assumes how gravity acts on the top quark, and no new particle in between."

The later stability work has smaller errors, so a stronger statement may be possible. It would need its own source; I didn't open one.

## The sums by hand

| Statement | My result | Verdict |
|---|---|---|
| Plates a thousandth of a millimeter apart, 1.3 mPa | 1.30 mPa (ideal metal plates, no heat) | right |
| 1 TeV gives 2 × 10^49 J/m3 | 2.09 × 10^49 | right |
| 59 powers of ten above what's measured | 58.6, with 5.3 × 10^−10 J/m3 | right |
| 26 numbers have fewer than 100 digits together | 78 as information (value over error); 107 as figures written down to the first uncertain one. Values from memory, 2024 tables | true for information; say so on the page |

## Overtaken by something newer?

One search each. I read only the lists of hits, so "nothing newer" means "not in that list".

| Claim | Found |
|---|---|
| Higgs weight against the top quark | No newer version of the prediction in the list. The top quark's value has moved since 2019, see above |
| The wobble against the oldest light | No newer test in the list; v2 of the linked paper exists |
| 1/137 standing still | Nothing newer than the linked paper in the list |
| The wormhole on a quantum processor | The authors' reply, 2303.15423. "Disputed" still fits |
| Whether empty space can push apart, in strings | Later papers exist (among them 2505.00149 and 2603.25797), not opened. So a 2018 paper alone is dated support for "disputed" |

## Not done

- No whole text read, and no quote compared with the original PDF.
- Unlinked claims not checked: that colliders melt color's vacuum, that nobody has reached 10^15 degrees, "9 of the 13 lines", "no edge that we found holds our electron", "links between things far apart".
- "The newest try" (December 2026) not checked for anything newer.
- Later versions of the two links to v1 (2307.13743, 1511.03209) not compared.

**How sure:** high for the numbers in rows 1, 2, 8, 10, 22 and 23; good for the rest. Weakest are the statements that something is *not* in a source (rows 3, 5, 13, 17), because they rest on extracts.
