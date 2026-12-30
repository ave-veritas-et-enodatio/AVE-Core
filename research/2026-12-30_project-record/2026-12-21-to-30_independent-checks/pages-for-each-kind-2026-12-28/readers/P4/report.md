# Sheet P4: strings, smooth space and links

Tags say what each point rests on: **[opened]** a page I fetched. **[own]** my calculation (`calc.py`, `calc2.py`). **[memory]** not looked up today. **[title]** seen only as a search hit, not opened.
The fetch tool returns a reader's extract, not the page itself, so quotes marked [opened] are as the extract gave them. No paper was read whole.

## Answers in brief

1. **Couplings.** Right: in strings every coupling without a unit is the value of a field. The vacuum is not free of input, though: a choice of shape and fluxes replaces the numbers. Finding a fitting one is a worst-case intractable (NP-complete) problem in the standard toy model. Finding one that fits would also not show it is ours: if values spread evenly, 10^500 choices leave some 10^266 to 10^422 that fit all 26 numbers as measured.
2. **Counting.** 10^272,000 counts whole-number flux settings on **one** shape. My recount gives 10^272,430. It does not count worlds like ours. The 26 numbers as measured hold about 78 digits. The label is up to 500 or 272,000 digits long. The comparison is fair as a warning, not as a verdict.
3. **Weights from strings.** Two kinds of attempt. One fits 12 readings with 50 to 80 free settings. The other really computes from the shape, gets four quark weights within 1 to 16 percent (5 to 13 measured errors off), and leaves two quarks at exactly zero. Neither is a prediction.
4. **Partners.** Gluino about 2.3 TeV, light squarks 1.7 to 1.85, stop 1.3 to 1.45, wino 0.9 to 1, and much weaker for higgsino and stau, all under simplifying assumptions. Partners at 1 TeV still leave a vacuum energy 10^56 to 10^59 times too high.
5. **Positive dark energy in strings.** Candidates exist, no established case. The authors of the best ones say so themselves.
6. **Asymptotic safety.** Strong evidence without matter in imaginary time, promising with matter, first results in real time. Gravity brings very likely three free numbers, so **one** beyond Newton's constant and dark energy's level. One real advance prediction: the Higgs at 126 GeV.
7. **Links.** Gravity follows from links to first and second order, for spaces with an AdS edge, not for ours. "The books are exact" holds for the edge theory; that it equals the inside is a well-tested conjecture. The vacuum's **average** cancels exactly only in flat space with unbroken supersymmetry. On a ball a remainder stays, and the **jitter** never cancels.
8. **1/137** stands still to 1.8 ± 2.5 parts in 10^19 per year.

## 1. Are all couplings field values? Could the vacuum be found?

**Right to say.** Strings have one length and no adjustable number without a unit. Couplings are "dynamical in the sense that they are determined by vacuum expectation values" of scalar fields [opened: Marchesano, Shiu, Weigand, [2401.01939](https://arxiv.org/html/2401.01939v2), sec. 3.3]. They become definite numbers only once every such field is held in place. The same review calls finding vacua with all of them held "still a challenge" (paraphrase), and says that why our world has the standard model is "to date not clear from a string theoretic point of view".

**Can it be found?** That review does not discuss a search. Denef and Douglas do [opened: [hep-th/0602072](https://arxiv.org/pdf/hep-th/0602072)]:
- Matching even dark energy's level in the Bousso-Polchinski toy model: "We prove that this problem is NP-complete".
- "we might never be able to find that vacuum explicitly".
- Their own limit on this: "NP-hardness is strictly speaking a worst case notion", and "This does not necessarily imply that string theory is not testable".
- Shortcuts that work on structured cases are known [memory].

**What would follow if one were found?**
- In principle, all 26 numbers to any number of digits, plus everything not yet measured. In practice, only as far as the corrections can be computed.
- A fit would not identify it. If values spread evenly (nobody has shown that), 10^500 choices leave about 10^422 fitting all 26 numbers as measured. That falls to 10^266 if the two very small numbers are counted on a plain scale from the Planck level (see 2) [own]. The test would be the next digits and new particles.

**Too much.** "Strings have no free numbers, so they predict 1/137." Nobody has computed 1/137 from a string vacuum with everything held [memory; not searched separately].

## 2. How many ways, and what was counted?

**10^500.** An order-of-magnitude figure from the early 2000s: a handful of whole flux values on each of a few hundred cycles [memory]. It is not an exact count of anything.

**10^272,000.** Taylor and Wang estimate about 10^272,000 flux vacua on a single fourfold, M_max. All other F-theory shapes together are suppressed by about 10^-3000 [opened, abstract only: [1511.03209](https://arxiv.org/abs/1511.03209v1)].
- **My recount [own].** M_max has 1,819,942 independent places for flux and a limit of 75,852 units on the total. (The three shape numbers 252, 303,148 and 0 are from memory.) Counting whole-number points inside that limit gives 10^272,430, which matches. The simpler volume formula would give only 10^139,600. So what was counted is whole-number flux settings allowed by one limit.
- **What was not checked:** that each setting is a separate, stable world, with supersymmetry broken, dark energy positive and our particles. The abstract says an SU(5) group can't be tuned there on further divisors, so the standard model would seem to arise only from a partly broken E8.
- **A further doubt.** The tadpole conjecture [memory; papers seen by title] says holding all shape fields needs more than a third of their number in flux. Here that is 101,049 units, against 75,852 available [own]. If it holds, fluxes alone cannot hold M_max still at a generic point.

**Length of the label against the digits of the 26 numbers [own; measured errors from memory]**

| | Digits |
|---|---|
| 26 numbers as measured | about 78 (260 bits) |
| Same, with dark energy and (174 GeV)² counted on a plain scale from the Planck level | about 234 |
| Label, 10^500 | up to 500 |
| Label, 10^272,000 | up to 272,000 |

The largest single entries are 1/137 (9.8 digits), the electron (9.5) and the muon (7.7). If gravity sets the unit, the electron's entry falls to about 5, because gravity's strength is known only to about 2 parts in 100,000.

**Is it fair?** Partly.
- **Fair** as a warning: if the label needed is longer than the data, fitting the data proves little.
- **Unfair to strings:** the label also fixes the forces, the families, all unseen particles and all further digits. And the logarithm of the total is the length of a *typical* label. A particular one can be short. For the shapes behind the candidates in section 5, it takes 24 to 36 small whole numbers plus one entry from a list of 473,800,776, or roughly 40 to 56 digits (flux values from -10 to 10 assumed, choice of triangulation left out). Those are not our world, however.
- **Unfair to the others:** the count assumes the settings are real vacua, which is not shown.

**Too much.** "Strings have 10^500 universes", or "strings need 272,000 digits where the standard model needs 78".

## 3. Newest attempts at the measured weights

| Work | Settings | Readings | Fit |
|---|---|---|---|
| Heterotic line bundles, July 2025 [opened: [2507.03076](https://arxiv.org/html/2507.03076v1)] | "approximately 50–80 additional parameters" | 9 quark and charged-lepton weights plus quark mixing; without the CP phase that is 12 (my count, the paper gives none) | Weights reproduced; mixing enforced to within 10 percent on average. Two models work, out of 202 scanned |
| "From Top to Bottom", November 2026 [opened: [2611.21751](https://arxiv.org/pdf/2611.21751)] | No total given. A point on a 14-dimensional locus, the size ratio, tan β, partner scale 3 TeV, unified coupling, Higgs directions; the benchmark points were chosen by hand | 4 quark weights plus the third-family mixings | Below |
| Crossing branes with Dirac neutrinos, 2024 ([2407.19458](https://arxiv.org/html/2407.19458v4)) | Not opened | Weights and mixings, neutrinos included | Not opened [title] |

- **First work:** the order-one factors are picked, not computed, within 0.1 to 9. The authors call the result "a proof of principle". Neutrinos, supersymmetry breaking and holding the fields in place are left out.
- **Second work:** the shape is solved numerically with neural networks, so these are real computations. In benchmark 4 (its first column, unified coupling 1/24.30):

| Quark | Computed | Measured | Off by [own] |
|---|---|---|---|
| Top | 170.85 GeV | 172.57 ± 0.29 | -1.0 % (5.9 measured errors) |
| Charm | 1.300 GeV | 1.273 ± 0.005 | +2.1 % (5.4) |
| Up | 2.51 MeV | 2.16 ± 0.07 | +16 % (5.0) |
| Bottom | 4.56 GeV | 4.18 ± 0.03 | +9 % (12.7) |

Down and strange come out at exactly zero. The errors counted are the measured ones only. The authors put omitted corrections at "a few percent", so top and charm are fine within that and bottom and up are not.

**Right to say:** strings can produce the right pattern, and since 2024 the weights can be computed from a given shape.
**Too much:** "strings give the measured weights". I found no work with fewer settings than readings (two searches; about 90 percent sure).

## 4. Partners: limits and vacuum energy

From the CMS review of the 13 TeV run [opened: [2510.17971](https://arxiv.org/pdf/2510.17971)]:

| Partner | Excluded up to |
|---|---|
| Gluino | 2.35 TeV (long-lived about 2.46) |
| Light squarks | 1.71 to 1.85 TeV (the top value assumes a special "stealth" decay) |
| Stop | 1.31 TeV made directly, 1.45 TeV best |
| Sbottom | 1.6 TeV |
| Wino | 870 to 960 GeV (1.1 TeV in a favorable chain) |
| Higgsino | 300 to 650 GeV excluded in one model; only about 145 to 185 GeV when the weights lie close together |
| Sleptons | 700 GeV; 270 GeV when close together |
| Stau | 115 to 340 GeV (left-handed) |

**Assumptions:** simplified models, one decay chain at 100 percent, other partners out of reach, mostly R-parity kept, and usually a light lightest partner. The best values fall when any of these is dropped.

**Not covered:** the combined 13 and 13.6 TeV results. The search showed a [PDG 2026 review](http://pdg.lbl.gov/2026/reviews/rpp2026-rev-susy-2-experiment.pdf) and [ATLAS slides from 2026](https://cds.cern.ch/record/2958293/files/ATL-PHYS-SLIDE-2026-063.pdf) that I did not open. So the table is the state of the 13 TeV data, not of December 2026, and the strongest limits may stand somewhat higher.

**Vacuum energy left [own].** The measured level, 5.25 × 10^-10 J/m³, is (2.24 meV)⁴.

| | Times the measured level |
|---|---|
| Partners at 1 TeV, plain fourth power | 4 × 10^58 |
| Same, with the usual loop factor 1/(64π²) | 6 × 10^55 |
| Partners at 2.4 TeV, plain | 1.3 × 10^60 |
| No partners, cut at the Planck level | 9 × 10^122 |

These are sizes, not exact results. If the breaking is passed on only by gravity (scale about 10^11 GeV), the energy is about 10^90 times too high even with partners at 1 TeV. Supergravity has a negative term that can cancel all this, but only if it is set to that many digits [memory].

**Right to say:** partners would remove about half of the 123 digits. **Too much:** "supersymmetry is ruled out" (light higgsinos and staus are still allowed) or "supersymmetry solves the vacuum energy".

## 5. Positive dark energy in strings, and where strings would show

**State of the dispute.**
- **For.** McAllister, Moritz, Nally and Schachner went through 33,371 set-ups and found five candidates on two shapes [opened: [2406.13751](https://arxiv.org/html/2406.13751v2)]. In their words: "our work does not definitively establish the existence of KKLT de Sitter vacua as solutions of string theory", and "It remains unclear if the particular leading-order vacua presented in this work persist as de Sitter solutions to all orders".
- Lectures of December 2025 by two of them say of vacua in general that "none can ever be parametrically controlled, by a strict definition of the term" [opened: [2512.17095](https://arxiv.org/pdf/2512.17095v1)].
- **This month:** ["A Landscape from a Polytope: One Million Candidate de Sitter Vacua"](https://arxiv.org/pdf/2612.06295) [title]. Its title still says "candidate". **Open this one first.**
- **Against.** The swampland conjecture (2018) says strings allow no resting place with positive energy, only a slope [memory]. It is a conjecture too. On that view dark energy must change with time, which is why hints of changing dark energy from galaxy surveys matter here. Those hints are not settled [memory].

**Right to say:** explicit candidates exist to leading order, none is established, and none of the five was presented as containing our particles. **Too much:** "strings can't have positive dark energy", or "the problem is solved".

**Where would strings show? [memory]** No signal is *required* within reach. Possible places: many light axions, forces from leftover shape fields, gravity changing below tens of micrometers if one extra direction is large, cosmic strings, partners, and towers of heavier copies if the string scale is low. Findings that would count against strings: an exact global symmetry, or a force weaker than gravity on all its charges.

## 6. Smooth space: asymptotic safety

Main source: Eichhorn's review of June 2026 [opened, cut off before its section on predictions: [2606.21522](https://arxiv.org/pdf/2606.21522)].

| Question | State |
|---|---|
| Gravity alone, imaginary time | The fixed point is "considered as established", evidence "beyond reasonable doubt". That is a physicist's judgment from approximations that agree, not a proof |
| With the standard model's matter | "promising evidence"; "The evidence is less robust than in the case of pure gravity" |
| Real time | "more work is needed to robustly establish a Lorentzian fixed point" |
| Free numbers, gravity alone | "very likely 3 relevant directions" |
| Free numbers, with matter | Not found in the part I could read |

- **Free numbers.** Three includes Newton's constant and dark energy's level, so one more: roughly the strength of a curvature-squared term. The review calls the found directions "an upper bound", so it could be fewer. At reachable energies this number has no visible effect; it could matter for the universe's first growth [memory].
- **Do the chances always add up to one (unitarity)?** Open [memory; the review has a section on it that I could not read].

**Predictions for standard model numbers [memory; papers seen by title]**
- **Higgs:** Shaposhnikov and Wetterich predicted about 126 GeV in 2009, within a few GeV ([0912.0208](https://arxiv.org/pdf/0912.0208)), before it was found at 125.2. It assumes nothing new up to the Planck level and a certain sign of gravity's effect, and takes the top's weight as input. With today's top weight the value comes out a few GeV higher, about 129 to 130.
- **Top:** about 171 GeV ([1707.01107](https://arxiv.org/pdf/1707.01107)), after it was measured.
- **Bottom, and 1/137:** worked out afterwards in simplified set-ups. The size of gravity's effect is uncertain enough that these are consistency checks, not predictions.

**Right to say:** the best-worked smooth candidate, one extra number, one successful advance prediction with conditions. **Too much:** "proven", "no free numbers", or "derives 1/137". Most of the 26 numbers stay input.

## 7. Links first

| Claim | Right to say | Too much |
|---|---|---|
| Gravity from links | Around empty AdS space, Einstein's equation follows from the link count to first order (Faulkner et al., [1312.7856](https://www.arxiv.org/abs/1312.7856)) and to second order (2017). It takes the area rule for links as given, and many strongly coupled parts [memory] | "Einstein's gravity has been derived from links." Our space has no such edge. Jacobson's 2015 argument reaches other spaces only with an extra assumption |
| Whole and complete charges | Within AdS/CFT, Harlow and Ooguri argue there are no global symmetries, every allowed whole charge occurs, and charge comes in whole units ([1810.05338](https://arxiv.org/pdf/1810.05338)) [memory] | "Links explain thirds, or the electron's charge" |
| Tearing space | In the two-sided black hole, removing links shrinks the joining area to zero and pulls the sides apart (Van Raamsdonk, 2010) [memory] | "It has been seen", or "it is shown for our space" |
| Bridges | A coupling between the two edges can hold a bridge open (Gao, Jafferis, Wall 2016; Maldacena, Qi 2018). It is no shortcut: nothing beats the way outside [memory] | "Links alone let something through" |
| 2022 quantum processor | A small circuit showed teleportation with a signal like the one expected from a bridge | "A wormhole was made" |
| Noise in space | GQuEST is designed to look for it | "Holography predicts it": it is one group's model |

**The critics of the 2022 claim** [opened, abstract: Kobrin, Schuster, Yao, [2302.07897](https://arxiv.org/abs/2302.07897)]: the learned system does not settle into heat, contrary to the claim. Its signal "only resembles the SYK model for operators that were used in the machine-learning training". The perfect winding "is in fact a generic feature of small-size, fully-commuting models". The original authors replied ([2303.15423](https://arxiv.org/pdf/2303.15423)) [title]. In 2026 others ran a [chaotic version](https://arxiv.org/abs/2604.10090), and one paper is headed ["No chaos required"](https://arxiv.org/pdf/2605.13241) [titles]. The debate goes on.

**GQuEST** [opened, abstract: [2404.07524](https://www.arxiv.org/abs/2404.07524v2)]: a tabletop light-splitting instrument that counts single photons, "at least 100 times shorter" in measuring time than ordinary instruments of the kind. I found no result from it (one search), and can't say how far the building is.

**"The books are exact."** Partly right.
- **Exact:** the edge theory is an ordinary quantum theory. It loses nothing, and its energy is the energy of the inside.
- **Conjecture:** that edge and inside are the same. It passes every test made in the best-worked case, but has no proof [memory].
- **Approximate:** places inside, and "links = area / 4G", which is the first term of a series.

**Does the vacuum's noise cancel in the best-worked case (N=4 on the edge, strings in AdS5 × S5 inside)?**

| | Cancels? | Rests on |
|---|---|---|
| Average energy, flat edge | **Exactly**, at every coupling, because supersymmetry is unbroken. At zero coupling: 8 bosonic against 8 fermionic waves for each momentum | exact; count [own] |
| Average energy, edge is a ball's surface of radius R | **No.** 3(N²-1)/(16R) remains | [own], from standard mode sums |
| Same, seen from inside | The N² part is Einstein's gravity. The sum of all supergravity waves does not vanish either: it gives "minus one Maxwell multiplet", which is the -1, "in agreement with the standard adjoint AdS/CFT duality". The sum needs a "natural regularization" | [opened: Beccaria, Tseytlin, [JHEP11(2014)114](https://link.springer.com/article/10.1007/JHEP11(2014)114)] |
| Jitter (spread around the average) | **Never.** It grows like N²-1, on a flat edge too | [memory] |

So "the noise of the vacuum cancels" is wrong as worded. Say: "the average energy of the vacuum's noise cancels exactly in flat space, as long as supersymmetry is unbroken". In our world it is broken at about 1 TeV or more, if it is there at all, and section 4 gives what is left.

## 8. How still is 1/137?

- **(1/α)(dα/dt) = 1.8 (2.5) × 10^-19 per year**, from two transitions in one ytterbium ion [opened, abstract of a 2026 PTB thesis: [10.7795/110.20260227](https://oar.ptb.de/resources/show/10.7795/110.20260227?from=list)]. The value fits zero. At two errors: between -3.2 and +6.8 × 10^-19 per year [own].
- It also doesn't follow the Sun's gravity over the year: coupling -2.4 (3.0) × 10^-9 (same source).
- I found nothing tighter in two searches. A 2026 paper reports a [sub-ppm limit](https://www.aanda.org/2026-highlights/3157) over cosmic times [title].

**Right to say:** still to a few parts in 10^19 per year, today, near Earth. **Too much:** "it has never changed". Clocks see only today's rate; the past rests on spectra at about a part in a million.

## What I did not do

- **No paper read whole.** Several long pages were cut off at the reader's limit. The missing parts matter for 2606.21522 (predictions, unitarity) and 2512.17095 (the de Sitter chapter).
- **Fetches:** 16, against a budget of about 14 (two of them second parts of the same papers). I stopped there, so these stayed closed: 2612.06295, the PDG 2026 partner review, the ATLAS 2026 slides, 2407.19458, and every paper marked [title].
- **From memory:** most of section 7's upper table, the swampland side of section 5, the numbers in section 6's predictions, and the measured errors behind the 78 digits.
- **"I found no..." claims** rest on one or two searches each.
- No marks for the 13 lines: this sheet does not ask for them.

**How sure:** sections 1, 2, 5 and 8 about 95 percent. Sections 3 and 7 about 90. Section 6 about 85, because the predictions are from memory. Section 4's limits about 90 for the 13 TeV data, not for today's best.
