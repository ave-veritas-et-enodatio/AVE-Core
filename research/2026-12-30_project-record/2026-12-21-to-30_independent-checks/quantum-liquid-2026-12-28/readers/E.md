# Sheet E: what is in print on liquids as a vacuum (up to December 2026)

How to read the tags. [Q] = quoted from a page I fetched (the fetch tool is a summarizer, so a quoted fragment is as good as that tool). [S] = summarized from a fetched page. [T] = I only saw the title in a search list. [M] = from memory, not looked up today. [OS] = own sum (E_work/sums.py, sums.out). [OR] = own reasoning. The percent is how sure I am.
Budget used: 12 of 12 searches, 14 of 14 fetches.
LAB = measured. CALC = calculated for the real material. MODEL = calculated for a model or for "such a liquid at best."

## Short answer
- No liquid in print, real or model, gives Einstein's gravity. The five wanted things (a metric, Einstein's law for it, two sideways patterns, Newton's pull, light bent in full) each exist somewhere, but never together in one liquid. [OR, 90%]
- Real helium-3 has the metric only. A has no Einstein action, B has all its spin-2 shaped waves gapped. [S + OR, 88%]
- The nearest LAW from a liquid is Nordstrom's (one scalar, relativistic condensate). It bends light by zero, so it fails today. [S for the law, OR for the light, 93%]
- The nearest WAVES with two patterns are in spin nematics, on paper, with nothing shown on sources. [Q, 88%]
- The nearest to Einstein's ACTION are tetrads made of fermion pairs, which are lattice or field models and not liquids that anyone has. [M, 80%]

## 1. Gravity, one line each

| System | Paper, year | What is shown | What is missing | Tag, sure |
|---|---|---|---|---|
| Helium-3 A | Volovik 1998 (cond-mat/9802091), book 2003; Jannes and Volovik 2011 (1108.5086) | CALC: near its two gapless points the waves obey a relativistic equation in an effective metric. Part of the metric's action comes from the fermions | "the terms in the action which describe gravity are not combined into a single Einstein action"; the equations of the metric are not covariant. Its "cosmological constant" is Planck-sized: Delta0^4 over (6 pi^2 hbar^3), and drops out in equilibrium | [Q] 88% |
| Helium-3 B | Volovik 1990 [M]; review 2023 (2307.14370) | CALC: order parameter = tetrad = pair of fermions; "The metric field is the bilinear combination of the tetrad fields" | Einstein's law; massless spin-2. Five plus five spin-2 waves exist, all gapped at 1.26 and 1.55 Delta [M 90%] | [Q]/[M] 85% |
| Planar phase | Volovik's book 2003 | MODEL: Dirac points and a metric with both hands at one point | Never found stable in the lab in bulk; no law | [M] 75% |
| Polar phase | Nissinen and Volovik 2017/18 | CALC: a wave whose effective metric can change signature; the tetrad is degenerate | No gravity law at all | [M] 75% |
| "Vestigial" gravity | Volovik 2024, JETP Lett. 119, 330 | MODEL: a metric out of FOUR fermions while the pair tetrad averages to zero | A symmetry pattern, not a derived law, no waves shown | [T]+[M] 82% |
| Ordinary Bose condensate | Barcelo, Liberati, Visser (gr-qc/0011026 and review); Girelli, Liberati, Sindoni 2008 | LAB: sound in an effective metric. MODEL: a Newton-like equation for one scalar, short range | Tensor part, light bending, one top speed for all | [T]+[M] 82% |
| Relativistic condensate | Belenchia, Liberati, Mohd 2014, PRD 90, 104015 (1407.7896) | MODEL: the emergent metric obeys an equation like Nordstrom's, sourced by the trace of the waves' stress-energy. The only full, Lorentz-invariant LAW from a condensate that I know | Scalar only. A conformally flat metric does not bend light: (1+gamma)/2 = 0 against 1 measured. No gravity waves with two patterns | [S] 92%; light [OR] 95% |
| Logarithmic liquid | Zloshchastiev 2011 to 2023 (2011.12565; Universe 9, 234) | MODEL: a metric and a multi-part potential, "defined in terms of the quantum information entropy of the background superfluid" | I found no massless spin-2 wave and no check of full bending. The page I read was cut before its linear-gravity part, so this is weakly checked | [S] 60% |
| Spin nematic, spin-1 cold atoms | Chojnacki, Pohle, Yan, Akagi, Shannon 2024, PRB 109, L220407 (2310.10078) | MODEL + simulation: "relativistically-dispersing massless spin-2 excitations, analogous to gravitational waves", two patterns, linear law | The pattern sits in SPIN space, not real space; no matter as source, no Newton pull; the wave has not been observed, only proposed for sodium-23 | [Q] 90% |
| Quantum Hall liquid | Liang et al. 2024, Nature 628, 78 | LAB: spin-2 "chiral gravitons" seen by polarized light | Gapped, one hand only, two dimensions, not a gravity | [M] 88% |
| Lattice Bose liquids and qubit models | Xu 2006; Gu and Wen 2009/2012; Xu and Horava 2010 | MODEL: gapless helicity-2 waves, i.e. the two patterns, by construction | Linear only, often the wrong speed law, no coupling to matter that treats all alike | [M] 78% |
| Cold atoms, curved space | Viermann et al. 2022, Nature 611, 260 | LAB: an expanding metric for sound | The metric is dialed by hand | [M] 88% |
| Helium-4 | Svancara et al. 2024, Nature 628, 66 | LAB: surface waves around a giant vortex as around a spinning mass | Metric only, set by the flow | [M] 88% |
| Weyl and p+ip superconductors | Golan and Stern 2018; Nissinen 2020 | CALC: pair field = vierbein; anomalies tied to torsion | The geometry is a background, no law | [M] 80% |

**Tetrads out of pairs of fermions (not liquids, but the same idea)**
- Akama 1978: Einstein's action comes out of the loops of the fermions, with a cutoff. Missing: control of the cutoff and of the cosmological constant. [M, 80%]
- Diakonov 2011 (1109.0091), Vladimirov and Diakonov 2012 (1208.1254): a finite lattice model, phases found in mean field. That Einstein's action rules at long range is argued from symmetry, not computed. [M, 78%]
- Wetterich 2003 to 2022: spinor gravity on a lattice, later "pregeometry" with the vierbein and gauge fields put in as fields of their own, so the later and stronger version is no longer pairs of fermions. [M, 75%]
- 2411.17238 (2024, follow-up of 2309.16230): "As the gravitational degrees of freedom, we introduce a vierbein", so it is put in and fermion loops give it a value; Planck mass from a scalar; cosmological constant: "we leave this issue open for future investigation." It does not analyze the graviton. [Q, 82%]
- 2307.14370 itself says that with tetrads as pairs "the gravity is not described by Einstein metric theory and requires the extended theory." So even the hoped-for version is not plain Einstein. [Q, 80%]

**A general bar.** The Weinberg-Witten theorem (1980) forbids a massless spin-2 composite in a theory that already has a Lorentz-covariant conserved energy-momentum. Liquids can pass it only since they lack exact Lorentz symmetry, and then have to earn line 3 of the 13 demands on their own. [M + OR, 85%]

**A temperature caveat for the metric in real A.** The straight-line law sideways holds only well under about m* c_perp^2, i.e. about a microkelvin, about a thousand times below the gap; the coldest helium-3 runs at about 100 microkelvin. So the cleanest "relativistic" corner of A has never been entered, though much of the relativistic counting works up to the gap. [OR from remembered numbers, 75%]

## 2. Weak force and families

- **Closest: helium-3 A itself, CALC only.** 1998 paper: "the system transforms to the SU(2) gauge theory"; collective spin waves "behave as SU(2) gauge bosons" [Q, 85%]. A 2025 lecture (Bass, 2606.19403) repeats: "the A-phase exhibits emergent Weyl chiral fermions together with emergent U(1) and SU(2) gauge symmetries" [Q, 85%].
- **More than one kind of charge: yes.** Plus or minus at the two nodes (the "electric" one, times Fermi momentum) and the spin doublet (the "weak" one). [M + OR, 82%]
- **Grips one hand only: no, not shown.** At one node all waves are right, at the other all are left. The quoted count is "N_F = N_FR + N_FL = 2": BOTH hands are doublets, so the SU(2) wave takes hold of both. The "electric" field grips them with opposite sign (axial). Neither is "left only." The low-energy handedness is real, but sorted by direction in the liquid. [OR on a quote, 80%]
- **Rest value and massive W and Z: not shown** for these SU(2) waves in a form that matches 174 GeV physics. [M, 78%]
- **Higgs-like waves: yes, this is the strongest point.** Helium-3 B: 18 modes = 4 massless + 14 gapped. Heavy ones obey the Nambu rule 8/5 + 12/5 = 4 (in units of Delta squared). Volovik and Zubkov (1302.2360, 1305.7219) carried the rule over to particles: a partner near 325 GeV if the top quark did the pairing. Own sum with today's masses: 322 GeV, or about 227 GeV each for a pair. Nothing of the sort has been found at the LHC. [papers T+M 85%, sum OS 99%, LHC M 88%]
- **Families: not derived.** The review speaks of "four generations of the Standard Model with 16 Weyl fermions in one generation" [Q, 78%], so where a number comes out it is four, not three. The A phase has the pair count 2, nothing three-fold. Separately, interacting helium-3 B type matter sorts in steps of 16, the size of one family (Fidkowski and others 2013; You and Xu 2015): a striking number, not a mechanism for three. [M, 78%]
- **Color:** nothing shown in a liquid; the wish for SU(4) is stated as an extension, not derived. [S, 80%]

## 3. What a LAB has seen in helium-3

| Item | Seen? | Detail | Tag, sure |
|---|---|---|---|
| Anomaly (momentum creation) | Yes, 1997 | Bevan et al., Nature 386, 689 (cond-mat/9611164). A phase, 29.3 bar, T above 0.82 Tc: abs(1 - d_perp) < 0.005. "consistent with this within experimental uncertainty" | [Q] 88% |
| Same in B | Yes | "The agreement is excellent in view of the approximations in the theory", but the fit wants a gap of 0.6 of the bulk value, so B tests the shape and not the coefficient | [Q] 85% |
| Light-like waves (the "photon" of A) | Not as a free wave | Sideways waves of the axis are overdamped at the temperatures reached; what is seen is slow relaxation of the axis and texture effects. The "running charge" logarithm is calculated | [M] 75% |
| Magnetic-field-making analog | Yes, 1997 | Flow in A makes the axis texture unstable, as a chemical excess of right over left hands would make a magnetic field (Ruutu et al.) | [M] 80% |
| Heavy Higgs-like modes | Yes, since the 1970s to 80s | Seen by sound at about 1.26 and 1.55 Delta in B | [M] 90% |
| Light Higgs-like mode | Yes, 2016 and 2021 | Zavjalov et al., Nat. Commun. 7, 10294 (1411.3983); 2102.00419: gap = Leggett frequency, about 100 kHz; vortex-driven decay fits with C = 7.4 R0 against theory 5.9 to 6.6. Own sum: 430 to 1,100 times lighter than the heavy one. It is light since spin-orbit pull is weak | [Q]/[OS] 88% |
| Cosmic strings | Analogs, yes | Vortex tangle after fast cooling (two groups, 1996) [M 90%]; half-quantum vortices 2016 [M 88%]; 2019 "composite defects -- walls bounded by strings hypothesized decades ago in cosmology" (1807.04328, Nat. Commun.) | [Q] 92% |
| Event horizon for the quasiparticles | No | Only proposals (Jacobson and Volovik 1998). Shear instability at the moving A-B boundary (Blaauwgeers et al. 2002) is read as an ergoregion effect | [M] 82% |
| Horizon for spin waves | Claimed, 2019 | Clovecko, Gazo, Kupka, Skyba, PRL 123, 161302: white-hole horizon and amplification for spin-precession waves in B; Hawking heat about four powers of ten below the liquid's own temperature, so not seen | [M] 85% |
| Newest | | Quasiparticle camera images of vortices; superfluid-3 bolometers and studies of the A to B change for dark matter and early-universe questions (QUEST-DMC, about 2024 to 2026). I found NO 2025 or 2026 lab claim of a horizon, a free "photon" wave, a W-like wave or a graviton in helium-3 | [T] 70% |

**How sharp is the anomaly test, really?** [OS, OR]
1. I put the textbook anomaly (1 over 4 pi squared per hand, momentum p_F per particle) into a smooth two-quantum vortex and integrated on a grid. The texture integral gives 4.1883 against 4 pi/3 = 4.1888. That makes the force coefficient C0 = 0.9999 times k_F^3/(3 pi^2). So the lab number does test the particle-physics coefficient, with the right factor. 95%
2. d_perp = (C0 - n_n)/n_s. So abs(1 - d_perp) < 0.005 means C0 equals the total density n to 0.005 times n_s/n. With a rough n_s/n = 0.085 at 0.82 Tc that is about 0.04 percent. This second step leans on the formula and on a crude normal density. 70%
3. Against what was it checked? Against k_F^3/(3 pi^2), and that is just the number density of helium atoms. The result is a NULL: the sideways force on the vortex vanishes. Without the anomaly d_perp would be about -11 at 0.82 Tc, so the test has real bite. But the same null comes out of Kopnin's kinetic theory without the word anomaly. It confirms the bookkeeping, and is not an independent measurement of 1/(4 pi^2). 80%
4. What is created is momentum of waves, taken from the liquid as a whole. Total momentum is kept. In the vacuum reading this is a charge that is whole but not kept in number by the waves alone. 90%

## 4. Dark energy from a relaxing liquid

- **q-theory basics (Klinkhamer and Volovik 2008 on).** The vacuum variable adjusts until the weight of the vacuum at rest is zero. This cancels a huge term by itself, in equilibrium. [M, 90%]
- **Time dependence, version 1:** the variable rings at about the Planck frequency and its mean energy falls as 1/t^2, the same as 1/a^3, "corresponds to what is expected for a cold-dark-matter component" (1612.04235). So this leftover acts as dark MATTER, not as dark energy. [Q for a^-3, 88%; 1/t^2 M, 88%]
- **Version 2, with friction** (Klinkhamer, Savelainen, Volovik 2017, 1601.04676): ends in a de Sitter vacuum or in collapse; reaching an empty flat vacuum still needs a fine-tuned start. The authors conclude that a decay of the de Sitter vacuum is needed and is thus not yet given. [S, 88%]
- **Version 3, a frozen remainder:** a kick at the electroweak change leaves about E^8/M_P^4 (2009 to 2011 papers). Own sum: today's 5.25e-10 J/m^3 = (2.24 meV)^4 needs E = 2.3 TeV with the reduced Planck mass, 5.2 TeV with the plain one. So the size is reachable, but E is chosen; the new TeV particles assumed there have not been seen. A version by the color force, Lambda^3 times H, comes out about 460 times too big without a small factor put in. [formula M 78%, sums OS 97%]
- **Version 4, two-fluid de Sitter** (Volovik, 2410.04392, version of August 2025): "both components experience the power law decay due to the energy exchange between these components"; the dark-matter part behaves "as Zel'dovich stiff matter"; both about H^2 M_P^2, about 1e-120 M_P^4, "of the same order of magnitude"; "a possible route to solution of the coincidence problem." [Q, 85%]
- **The size "today" is not a hit by itself.** Anything that goes as H^2 M_P^2 has the right size at ANY time. Own sum: H0^2 M^2 = 3.5e-121 M^4 (reduced mass), measured vacuum part 7.2e-121; the factor 2.05 = 3 times 0.685 is the thing to be explained. [OS, 97%]
- **Ratio to matter:** nobody derives 69 to 31. 1612.04235 gives no ratio, leaves ordinary matter out, and says: "The main challenge is to derive the correct nonzero value" of its offset. 2410.04392 gives about 1 to 1 as an order of magnitude. [Q/S, 85%]
- **A locked ratio conflicts with the sky.** If both fall as 1/t^2 at a fixed ratio R with pressureless matter, a goes as t^(2(1+R)/3) at all times. R = 2.17 gives today's speeding-up (q = -0.53) but also for the whole past, with no slowing-down era; R = 1 gives q = -0.25; with stiff matter and R = 1 there is no speeding-up at all (q = +0.5). In the measured history the ratio was about 0.27 at redshift 1 and 1.6e-9 at 1,100. So a strict 1/t^2 lock-step fails, and the liquid has to leave it at a chosen time. [OR + OS, 90%]
- Whether the DESI hints of a changing dark energy (2024, 2025) fit any q-theory version: I found nothing and cannot say. [open]

## What I would tell a reader to believe
1. Shown in the lab in helium-3: momentum creation with the anomaly's number, heavy and light Higgs-like modes, string and wall analogs.
2. Calculated for real helium-3: metric, "electric" field, an SU(2) field, a zero-weight vacuum in equilibrium.
3. Not shown by any liquid: Einstein's law with full light bending, massless two-pattern waves in real space that couple to everything alike, a force on the left hand only, three families, the 69 to 31.

## Weak spots of this report
- Many table lines are from memory [M]; the budget was spent before I could check Clovecko 2019, Liang 2024, Gu and Wen, Akama, Diakonov, Ruutu 1997, and the orbital-wave damping.
- The logarithmic-liquid line is the least sure.
- The fetch tool turned several abstracts into summaries, so do not reuse quotes in print without opening the paper.
- My search on 2025 to 2026 lab results was thin (two searches). "I found none" is not "there is none."

## Addresses used
arxiv.org: 2307.14370, 1407.7896, cond-mat/9611164, 2310.10078, 1601.04676, 1108.5086, 2410.04392, cond-mat/9802091, 2411.17238, 1612.04235, 1807.04328, 2102.00419, 2606.19403; mdpi.com/2218-1997/9/5/234. Seen in search lists only: 1302.2360, 1305.7219, 1411.3983, 2011.12565, 2309.16230, gr-qc/0011026, JETP Lett. 119, 330.
