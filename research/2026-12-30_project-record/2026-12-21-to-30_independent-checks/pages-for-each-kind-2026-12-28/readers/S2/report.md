# Sheet S2: does each source say what the page says?

## Answers in brief

24 links, all opened (26 fetches, the whole budget; one was a failed try, repeated). 10 say it, 11 say it with a condition the page leaves out, 2 are half seen, 1 says something else.

What I would change on the page, worst first:

1. **Electron in a trap (2208.06519).** The paper is a search for dark photons. It has no 6.4 × 10⁻²⁸ J a second in it, and nothing on jolts or flashes. The number can be rebuilt from its limit (below), so it is the writer's own sum and should be marked so.
2. **Electron's magnet (2103.10106).** "12 percent at the third step" is right for the biggest grid. But on that same grid the *first* step comes out 0.43 instead of 0.5: 14 percent low, about 3 of its own error bars. The page leaves that out, and the first step is by far the largest part of the effect.
3. **Left halves only (1409.2568).** The force on left halves is there. "Its smallest size picks a state of rest" I did not find: nothing on a state of rest in the 84 percent of the text I got.
4. **Recipe of December 2026 (2612.33953).** The recipe is there. "Without the 174 GeV" rests on silence: the abstract page doesn't mention it, and I didn't open the paper itself (11 pages + 213 of supplement).
5. **Bent space as flaws (gr-qc/0307033).** In this model the crystal has gone through a transition to a "nematic", by a condensation of dislocations. So it is no longer the crystal in line that "Rows" means. Also, wedges stand for bending, missing rows for twist (torsion).
6. **"By a proof" (1409.2509).** It holds for parts with *local kinematics*. The page should say so, because that condition is the way out (Links first, for example).
7. **"Its sums stay finite" (gr-qc/9705019).** The paper says this of the Hamiltonian of the standard model coupled to gravity, not of sums in general.

The writer's own sums that I could redo come out right (section "By hand").

**Newer work:** five searches turned up later papers that look related to four of the five points (some came as bare addresses without a title). The fetch budget was used up, so I have **not** read them. I can't say whether any claim has been overtaken.

## How to read the table

- WebFetch passes a page through a small model, which caps quotes at about 125 characters. Quotes are as that tool gave them; I did not see the raw pages. Where there are no quote marks, it is the tool's paraphrase.
- "Abstract" = only the arXiv abstract page. "Whole" = the tool said it had the whole text. "Part" = cut off, with how much.

## Table, worst first

| # | Link | Page says | Verdict | Deciding words, and what differs | Seen |
|---|---|---|---|---|---|
| 1 | [2208.06519](https://arxiv.org/pdf/2208.06519) | Jolts bring at most 6.4 × 10⁻²⁸ J/s to an electron alone in a trap | **Says something else** | "One-Electron Quantum Cyclotron as a Milli-eV Dark-Photon Detector". It gives a limit on the rate of jumps, Γ < 4.33 × 10⁻⁶ per second, 90% confidence, 148 GHz, 7.4 days. No heating rate, no flashes, no jolts from space. My rebuild: 148 GHz quantum × Γ = 4.25 × 10⁻²⁸ J/s; times 3/2 (three directions instead of the two the trap reads) = 6.37 × 10⁻²⁸. That assumes jolts equally strong at all frequencies | Whole |
| 2 | [1409.2568](https://arxiv.org/pdf/1409.2568) | Force on left halves only, for plain fields; its smallest size picks a state of rest | First half: **says it**. State of rest: **couldn't see it** | "The potential in (3.3) only couples to the left-handed component of the spinors." Fields are classical: "an effective interaction described by classical gravity". Smallest size: "We introduce an ultraviolet regularization on the length scale". Nothing on Lorentz symmetry or a preferred frame. (Finster, 2014, causal fermion systems, not a grid) | Part, 100,000 of 118,466 characters |
| 3 | [2612.33953](https://arxiv.org/abs/2612.33953) | A recipe for the weak force, December 2026, without the 174 GeV | Recipe: **says it**. "Without the 174 GeV": **couldn't see it** | "We present a Hamiltonian lattice formulation of chiral gauge theories in $3+1$ dimensions."; the matter interaction "admits the Standard Model gauge group." No word on the Higgs or the electroweak scale, either way. (Craig, 21 Dec 2026, v1) | Abstract |
| 4 | [2103.10106](https://arxiv.org/abs/2103.10106) | Electron's magnet to some 12 percent at the third step | **With a condition left out** | Biggest grid (24³×48), third step: 1.26(10)(10) against 1.18. Errors together 0.14 = 12% of 1.18: matches. **Left out:** first step 0.43(2)(1) against 0.5 (14% low, about 3 errors); second −0.28(5)(3) against −0.328. No extrapolation to an endless grid. "A simulation with larger T will be necessary to perform a more reliable estimate." It works order by order in 1/137 (2021) | Abstract, then whole PDF |
| 5 | [gr-qc/0307033](https://ar5iv.arxiv.org/html/gr-qc/0307033) | Bent space is nothing but flaws, some pieces by hand | **With a condition left out** | The world is a crystal "which has undergone a quantum phase transition to a nematic phase by a condensation of dislocations." "dislocations and disclinations represent curvature and torsion in the geometry of spacetime" (order as the tool gave it; which is which is from memory: wedge = bending, missing row = twist). "Nothing but" is not said in those words. By hand is right: "requires a modification by an additional rotational energy"; Newton's law comes "if the core energy is" set to a chosen value | Whole, equations garbled |
| 6 | [1409.2509](https://arxiv.org/abs/1409.2509) | All of Einstein's law can't come out exactly, by a proof | **With a condition left out** | Title: "Emergent Gravity requires (kinematic) non-locality". Condition: the theory underneath has *local kinematics*, and gravity couples to all energy. Then all bulk dynamics must be frozen. Holds on a grid and in the continuum, and "requires neither Lorentz-invariance nor translation-invariance". For Rows the condition is met. "Exactly" and "proof" are the page's words; the abstract page says nothing on exact against approximate. (Marolf, 2014) | Abstract |
| 7 | [gr-qc/9705019](https://arxiv.org/abs/gr-qc/9705019) | Its sums stay finite with nothing trimmed | **With a condition left out** | "does not suffer from any singularities, it is completely finite without renormalization." Said of "the Hamiltonian of the standard model" coupled to gravity, in "a particular phase". Not said of sums over histories (spin foams) (Thiemann, 1997) | Abstract |
| 8 | [2112.03992](https://arxiv.org/pdf/2112.03992) | That waves get from cell to cell is shown only in a simplified version | **With a condition left out** (weaker than the page says) | Simplified: U(1)³ instead of SU(2), Euclidean, one small graph with five corners. Solutions "generically display *propagation*", but for "generically" the authors "will not be able to give a strict proof". For the real SU(2) case only "extremely likely". Better: "made plausible only in a simplified version" (Thiemann, Varadarajan, 2021) | Part, 100,000 of 120,000+ characters; conclusions not seen |
| 9 | [2612.10143](https://arxiv.org/html/2612.10143) | Would show at the widest angles of the oldest light, in one version | **With a condition left out** | "for larger angular scales, with ℓ < 30". "a number of groups have shown that LQC effects alleviate several anomalies." Left out: the amount of stretching before the usual inflation (about 16 e-folds) is chosen to match what is seen. No sigma in the part I saw. Review by Ashtekar and others | Part; section 5, the comparison with data, not seen |
| 10 | [1711.05183](https://ar5iv.arxiv.org/html/1711.05183) | Matter loses to the grain; adds up to dark energy, order of magnitude, one number near 1/4; light not read | **With a condition left out** | "minute violations of energy-momentum conservation". Λ ≈ 4α·Λ_obs *if the electroweak transition is at about 100 GeV*, so α ≈ 1/4 (inferred from eq. 15, not stated there). Figure 1: α moves with that temperature. "massless (scale-invariant) fields are ruled out as leading probes"; light isn't named. The paper's Λ, 1.19 × 10⁻⁵² m⁻², is 5.73 × 10⁻¹⁰ J/m³; the page's 5.25 × 10⁻¹⁰ is from newer sky data. Harmless at this accuracy | Part, 100,000 of 105,191 characters |
| 11 | [gr-qc/0605006](https://ar5iv.labs.arxiv.org/html/gr-qc/0605006) | A random throw shows no state of rest | **With a condition left out** | A theorem ("Discreteness without symmetry breaking: a theorem"), for *flat, endless* space. Large but finite regions could have a preferred direction from their edges. The throw itself is put in, so "comes out" means "comes out of the random throw" | Whole |
| 12 | [2405.14059v3](https://arxiv.org/html/2405.14059v3) | That flashes look like space by themselves is shown in part | **With a condition left out** | Shown: layered sets are suppressed, for a chosen action and, in four dimensions, a grain of at least about 1.136 Planck lengths. Open: what the remaining sets are, and how to tell whether one looks like space. "In part" is fair; it could say "the worst wrong ones are ruled out" (Carlip, 2024) | Whole |
| 13 | [1812.02110](https://arxiv.org/abs/1812.02110) | Einstein's law comes back for long waves, in one model, weak fields | **With a condition left out** | "Emergent 4-dimensional linearized gravity from spin foam model." All smooth solutions of the linearized law, on a flat background. Left out: the model is deformed with an extra parameter δ to get there (Han, Huang, Zipfel, 2018/19) | Abstract |
| 14 | [2206.00458](https://arxiv.org/pdf/2206.00458) | The size of the smallest step is a number of its own | **With a condition left out** | "a free parameter as well as an enigmatic parameter of LQG." Left out: many fix it from black holes' entropy (0.2375 or 0.2739, among others). Whoever accepts that has one number fewer. "Which version of the rule" is a separate count, not in this source | Whole |
| 15 | [0907.1203v3](https://arxiv.org/html/0907.1203v3) | One model may have waves of the right kind | **Says it** ("may" is needed) | The reliable model has the wrong kind (energy ∝ k³). The other "may contain" them "with a linear dispersion", but "may not be reliable and need to be confirmed through other more reliable methods." | Part, 100,000 of 120,000 characters |
| 16 | [2011.10658](https://arxiv.org/abs/2011.10658) | Start reading: light and electrons on a grid | **Says it**, but a poor first read | A research paper (tensor networks, crowded charges), not an introduction | Abstract |
| 17 | [gr-qc/0205108](https://arxiv.org/abs/gr-qc/0205108) | On paper everybody reads the same steps | **Says it** | "The boosted observer can see the same observable spectrum, with the same minimal area." An argument, not a proof; "several difficulties" are discussed (Rovelli, Speziale, 2002) | Abstract |
| 18 | [gr-qc/0604040](https://ar5iv.labs.arxiv.org/html/gr-qc/0604040) | That's disputed | **Says it** | Names that argument and answers: "there is an important difference in the case of Lorentz symmetry." The ground is everyday-size measurements, not the steps themselves (Henson, 2006) | Whole |
| 19 | [gr-qc/0703099](https://arxiv.org/pdf/gr-qc/0703099) | How far back a wave listens is a number of its own | **Says it** | "nothing in the definition of B per se forces us to this identification"; "I don't know how to answer this question theoretically." He adds that a full sum over sets might make it unnecessary (Sorkin, 2007) | Whole |
| 20 | [hep-th/9703177](https://arxiv.org/abs/hep-th/9703177) | Loops, so whole steps of charge; how big stays free | **Says it** | Charge comes in units of ħ/(4πe) for any given e; e is arbitrary and set from outside (Corichi, Krasnov, 1997) | Abstract |
| 21 | [1406.4088](https://arxiv.org/abs/1406.4088) | Neutron's lead over the proton comes out | **Says it** | Accuracy 300 keV, above zero by 5 standard deviations; measured lead 0.14% of the mass (about 1.3 MeV). Color, light and four quark weights put in (2014/15) | Abstract |
| 22 | [cond-mat/0407140](https://arxiv.org/abs/cond-mat/0407140) | Made out of plain switches that follow one rule | **Says it** | "These new phases of matter have the unusual property that their collective excitations are gauge bosons and fermions." From spin models. "One rule" is the page's wording (Levin, Wen, 2004/05) | Abstract |
| 23 | [1903.11544v2](https://arxiv.org/pdf/1903.11544v2) | Start reading: a review | **Says it** | Living Reviews article, for beginning students and researchers. It also backs "nobody has that rule yet": no satisfactory quantum dynamics from first principles, as of 2019 | Part |
| 24 | [1607.05129](https://arxiv.org/pdf/1607.05129) | Start reading: an introduction | **Says it** | "to provide non-experts with an elementary understanding of loop quantum gravity" | Part |

## By hand (own computation)

| Page | Check | Result |
|---|---|---|
| 316,000 J to reach one part | ħc / 10⁻³¹ m = 316,153 J | Right, if the step is 10⁻³¹ m (I guessed that; the lines I got don't say). One full wave per step (hc/a) would be 6.3 times more |
| 85,000 J at 3.7 × 10⁻³¹ m | ħc / a = 85,447 J | Right, same convention |
| 1,700 times the hardest ray | 85,447 J / 51.3 J (3.2 × 10²⁰ eV, from memory) = 1,667 | Right |
| 5.25 × 10⁻¹⁰ J/m³ | 0.685 of the critical density at 67.4 km/s/Mpc (from memory) = 5.253 × 10⁻¹⁰ | Right |
| 6.4 × 10⁻²⁸ J/s | see row 1: 6.37 × 10⁻²⁸ | Reproduced, with my guess at the 3/2 |
| at least 28 numbers | 26 + 2 | Right; 27 if black holes fix the step |
| at least 29 numbers | 26 + 3 | Right as a sum. But the page says dark energy's wobble takes the place of its level, so that one is swapped, not added |

Not checkable from my sheet: "3 of the 13 lines", "1 of the 13 lines".

## Overtaken by something newer?

One search each on five claims. The search tool returned only titles or bare addresses. **None of the newer papers below was opened.**

| Claim | Found, unread |
|---|---|
| Recipe for the weak force | [2601.04304](https://www.arxiv.org/abs/2601.04304), [2603.26104](https://arxiv.org/abs/2603.26104), [preskill-2026-chiral](https://www.preskill.caltech.edu/pubs/preskill-2026-chiral.pdf). By their numbers all are from 2026 and the first two are earlier than December, so the December recipe may not be the only one. Worth opening first |
| Left halves only, state of rest | [2605.30199](https://arxiv.org/abs/2605.30199); [2607.13871](https://arxiv.org/pdf/2607.13871), "A Geometric Derivation of the Einstein Equations from the Causal Action Principle"; [2411.06450](https://arxiv.org/pdf/2411.06450), an introduction, a likely place for the state of rest |
| Waves from cell to cell | [2412.20257](https://arxiv.org/html/2412.20257v3), "Computing the graph-changing dynamics of loop quantum gravity"; [2412.20272](https://arxiv.org/abs/2412.20272) |
| Flashes that look like space by themselves | Nothing later than the page's own source came up |
| Payer for dark energy | [2607.03272](https://arxiv.org/abs/2607.03272), title not shown |

## Not done, and how sure

- Not read: the newer papers above; the body of the nine sources seen only as an abstract (rows 3, 6, 7, 13, 16, 17, 20, 21, 22); the cut-off ends of rows 2, 8, 9, 10, 15, 23, 24.
- No search on whether Marolf's result (row 6) or the qubit gravitons (row 15) have been overtaken.
- Sure: rows 1 and 4 (numbers from the whole text). Fairly sure: 5, 11, 12, 14, 18, 19. Abstract-only rows: sure of what the abstract says, not of conditions deeper in the paper. Row 2: the state of rest may be in the unread end, or in other papers of the same group.
