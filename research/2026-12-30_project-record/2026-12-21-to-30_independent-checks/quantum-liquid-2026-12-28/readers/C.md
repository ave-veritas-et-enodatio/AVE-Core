# Sheet C: the strength of helium's "light", and how fine the parts would have to be

Blind check. Read: setting.md and C-light.md only. Web: 10 fetches and 6 searches used (all of the budget).
Labels: [Q] quoted through the fetch tool; [S] summarized by the fetch tool, not seen word for word; [M] from memory; [own sum]; [own reasoning]. Percent = how sure I am.
Scripts and outputs: /home/user/audit53/run/C_work/sums.py, sums2.py, sums3.py (.out files beside them).
Caution: the fetch tool summarizes. No PDF was read in the raw. Units hbar = k_B = 1 where not written.

## 0. Short answers
1. Per unit of charge, 1/alpha_eff = (1/3pi) ln(D0^2/T^2) = (2/3pi) ln(D0/T). D0 = the largest gap. For T/D0 = 1/10, 1/100, 1/1000: alpha = 2.0, 1.0, 0.68. That is 280, 140, 93 times 1/137. Strong coupling, not weak.
2. Volovik's rule: the wrong terms are of relative size (E_Pl/E_LV)^2. With terms in Maxwell's law below 10^-18 (Klinkhamer and Risse 2008) this gives E_LV > 10^9 E_Pl.
3. Newest limits found on the same term: -6x10^-21 < kappa < 3x10^-20 (98% CL each; 2021 and 2023). Same rule: E_LV > 6x10^9 E_Pl (light slower than matter), > 1.3x10^10 E_Pl (light faster). Length about 1 to 3 x 10^-45 m. "Parts that small" is not a safe reading.
4. The argument holds for hardware with a state of rest, no protecting rule, and light and matter that do not share one cone by construction. It says nothing about hardware without a state of rest or with a protecting rule.

## 1. Strength of the emergent light in helium-3 A

### 1a. The coefficient
- [S, 90%] gr-qc/0112041 ("Analog Electromagnetism in a Symmetrized 3He-A"), Eq. 42, ordinary A phase. Action density for the direction l:
  p_F^2 ln(D0^2/T^2)/(24 pi^2 c_F) x { (d_t l)^2 - c_F^2 [l x curl l]^2 - c_perp^2 [l . curl l]^2 }.
  All three pieces carry the same logarithm. (The signs are mine; the tool listed the pieces only.) Eq. 53, symmetrized phase with c_F = c_perp: ln(D0^2/T^2)/(12 pi^2) x (-1/4 F^2).
- [S, 90%] physics/0203075 (Volovik, "Fundamental constants in effective theory"): S = (1/hbar) Int sqrt(-g)/(16 pi alpha) F^2, with 1/alpha ~ N_F ln(E_Planck/T), E_Planck = D0. No number in front there. N_F = number of chiral species.
- [own sum, 93%] Both together: 1/gamma^2 = ln(D0^2/T^2)/(12 pi^2), alpha = gamma^2/4pi, so
  **1/alpha_eff = (1/3pi) ln(D0^2/T^2) = (2/3pi) ln(D0/T) = 0.212 ln(D0/T).**
- [own sum, 93%] Independent check from plain weak-coupling BCS, with no relativistic language: I took the gradient energy of the l-texture (phase part and size part of the gap, Matsubara sums) and ran T down to D0/1000. The slope of the bend energy against ln(D0/T) goes to 0.6667 in my units, that is
  F_bend = (p_F^2 v_F/(12 pi^2 hbar)) ln(D0/T) (l x curl l)^2,
  exactly the relativistic value. It also gives the constant: ln(D0/T) becomes ln(D0/T) - 0.96. So at T = D0/10 the full weak-coupling bend term is only 60% of the pure logarithm, at D0/1000 86%.

### 1b. Charge and waves counted
- [own reasoning, 90%] Field A = p_F l. The quasiparticles at the two gap nodes p = +p_F l and -p_F l have charge +1 and -1. The node at -p_F l is the antiparticle of the one at +p_F l (Bogoliubov doubling), so it must not be counted twice. What is left: two chiral (Weyl) species, one per spin, = ONE Dirac fermion of unit charge.
- [own sum, 95%] Check: one unit Dirac fermion gives 1/alpha = (1/3pi) ln(L^2/mu^2). hep-ph/0505033 Eq. 3 has N_F/(3pi) ln(E_UV^2/E^2) for each group; turned into electric charge this is 8/3 per family, which is the sum of Q^2 in a family. Consistent. Counting both nodes of both spins as separate would halve alpha, and would clash with Eq. 53.
- alpha does not depend on how charge and field are scaled against each other, nor on the two speeds of light (they sit in the metric). [S for the metric, 90%]

### 1c. Numbers
| T/D0 | ln | 1/alpha | alpha (log only) | alpha / (1/137) | alpha from the full bend term, weak coupling |
|---|---|---|---|---|---|
| 1/10 | 2.30 | 0.489 | 2.05 | 280 | 3.4 |
| 1/30 | 3.40 | 0.722 | 1.39 | 190 | 1.9 |
| 1/100 | 4.61 | 0.977 | 1.02 | 140 | 1.3 |
| 1/300 | 5.70 | 1.21 | 0.83 | 113 | 1.0 |
| 1/1000 | 6.91 | 1.47 | 0.68 | 93 | 0.8 |

[own sum, 93% on the log column, 80% on the last.] D0 = 2.03 T_c [M, 90%], so these are T = 0.2 T_c, 0.02 T_c and 0.002 T_c. With T_c about 0.93 mK (zero pressure) to 2.5 mK (melting pressure) [M, 90%]: 190 to 510 uK, 19 to 51 uK, 2 to 5 uK. Bulk liquid has been cooled to roughly 0.1 mK [M, 75%]. So only the first row, or a bit beyond, belongs to real helium.

### 1d. Which part has the logarithm, and when
- Magnetic, field across l (bend of l): yes, static, at low T. Cut by the largest of T, wave energy, and field energy E_B = sqrt(2 hbar v_F D0/R) for bend radius R. [own reasoning, 90%] In real cells the field cut matters: at zero pressure, R = 1 mm gives E_B = 0.022 D0, so alpha cannot fall below about 1.2; the 1/1000 row would need R of order half a meter. [own sum, 80%]
- Electric, field across l (d_t l): the same logarithm on paper. But at T > 0 the heat bath gives a term of order T^2 A^2 as well. In relativistic plasma terms (w_p^2 = e^2 T^2/9 [M, 95%]) that term wins for hbar w below about 1.0 to 1.7 k_B T. [own sum, 75%] So the electric Maxwell term rules the motion only for hbar w well above k_B T, and then the log is ln(D0/hbar w). At lower frequency motion of l is set by thermal quasiparticles (orbital viscosity, flapping mode). [M, 75%]
- Magnetic, field along l (twist): the log piece is there but is (c_perp/v_F)^2 = 3x10^-7 to 5x10^-6 of the bend scale, and is swamped by ordinary non-Maxwell stiffness. [own sum, 80%]
- Electric, field along l (potential p_F v_s . l): swamped by the ordinary flow energy of the superfluid, which acts like a mass for the potential. [own reasoning, 75%]
- So in ordinary A phase Maxwell's law comes out for part of the components only. The 2001 paper says one needs "a right tuning of interactions... so that c_F = c_perp" to get all of it. [Q, 90%] In real helium the ratio is about 1/400 to 1/2000. [own sum, 85%]

### 1e. Measured or only calculated
- arXiv 2301.05558 (2023): bend coefficient K_b = K_b1 + K_b2 ln(T_c/T), "analogous to the running coupling constant in quantum electrodynamics". The work is a calculation; an NMR sign "could be observable through NMR experiments, although the required temperatures are very low"; the log dependence stands out only below 0.2 T_c. [Q/S, 90%]
- So: logarithm = calculated and well founded. I found no measurement of it. [75% that none existed in print by that paper; I did not search further.] alpha_eff itself is a number read out of theory, never a measured quantity. [85%]

### 1f. What 1/137 would need
- With one Dirac species: ln(D0/T) = 646, that is D0/T = 10^280. [own sum, 95%]
- Or at a normal range of energies, more charged species: 280, 140, 93 Dirac species for the three rows. Nature: sum of Q^2 = 8 for three families; the range from Planck energy to the electron mass gives ln = 51.5, and with 8 species-units 1/alpha up to 87 only. So even nature's own species do not reach 137 with zero start value at the Planck energy; one would need about 12.5. [own sum, 90%; W boson and thresholds left out]
- Klinkhamer and Volovik 2005 (hep-ph/0505033) see the same thing: with three families ln(E_UV^2/M_Z^2) is about 192, E_UV about 10^44 GeV, far above the Planck energy; with five families E_UV is 10^8 above it. [S, 90%]
- And the charged species must have mass, so that the running stops. In helium-3 A they are massless; alpha never freezes, it depends on temperature and creeps to zero as T goes to 0. [S for the vanishing (physics/0203075), 90%; rest own reasoning]
- Lesson: "light made only by polarization of charged waves" gives strong coupling unless there are many species and a huge range, or a stiffness of its own on top. [own reasoning, 85%]

## 2. Volovik's bound on E_LV
- Correction to the sheet: arXiv 0801.0724 is "Emergent physics: Fermi point scenario" by Volovik alone. The two-author paper is hep-ph/0505033. [S, 95%]
- "The Einstein equations emerge in the limit E_Lorentz >> E_P." "Accuracy of Einstein equations is determined by the small parameter E_P^2/E_Lorentz^2 << 1." If E_Lorentz < E_P "the metric field does not obey Einstein equations". [Q, 93%]
- Light: "according to conservative estimates, the relative value of the Lorentz violating terms in Maxwell equation is smaller than 10^-18 (Klinkhamer & Risse 2008). This suggests that E_Lorentz > 10^9 E_P." [Q, 93%]
- So the rule used is: relative size ~ (E_UV/E_LV)^2 with E_UV = E_P. The paper writes no formula for the Maxwell terms as such; the square is read off from 10^-18 -> 10^9 and from the Einstein case. It is an estimate by power counting, with number 1 in front, not a calculation. [own reasoning, 88%]
- He then takes E_LV ~ 10^20 E_P as an example and gets about 10^270 constituents in the visible universe. [S, 85%]
- Data: ultra-high-energy cosmic rays that reach us and so did not lose energy by vacuum Cherenkov light. Source paper: "Ultrahigh-energy cosmic-ray bounds on nonbirefringent modified-Maxwell theory", arXiv 0709.2502. [title Q] Events mainly from the Pierre Auger Observatory, around 10^20 eV; its first 10^-18 limits were for the direction-dependent terms, the isotropic one followed in an addendum. [M, 75%]
- Earlier, 2005: cosmic rays were said to give E_Lorentz > 10^21 GeV, if no small numbers enter; "Probably, E_Lorentz is even larger." [Q/S, 90%] That is a limit on terms growing with energy.
- Helium itself has the order the wrong way round: E_LV = m* c_perp^2 ~ 1 to 11 uK against D0 ~ 2 to 5 mK, a factor 500 to 2000 BELOW. [own sum with constants from memory, 80%] This is why helium-3 A gives no Einstein law. [M/own reasoning, 85%]

## 3. Newest limits

### 3a. The same term: isotropic, no birefringence (kappa; v_light = c sqrt((1-kappa)/(1+kappa)))
| Limit | CL | Paper | Label |
|---|---|---|---|
| kappa < 10^-18 level | | Klinkhamer, Risse 2008 | as cited by Volovik |
| kappa < 6x10^-20 | 98% | Klinkhamer, Risse addendum 2008; Klinkhamer, Schreck 2008 | S, 95% |
| kappa > -3x10^-19 | 98% | Klinkhamer, Niechciol, Risse 2017, arXiv 1710.02507 | M, 85% |
| **kappa > -6x10^-21** | 98% | Duenkel, Niechciol, Risse, PRD 104, 015010 (2021), arXiv 2106.01012 | title S, number M, 93% |
| **kappa < 3x10^-20** | 98% | same group, 2023, arXiv 2303.05849 | S, 95% |

I found no newer limit on kappa up to December 2026. [75%: two searches, titles only] The 2023 limit uses Auger shower data in the bin around 10^18.65 eV: protons are then ruled out by the Cherenkov loss, helium is the lightest nucleus possible, and shower depths do not fit. It leans on shower models. [S, 90%]
Cross-check by single thresholds [own sums, 90%]: a 3.7 PeV photon that does not decay gives kappa > -4x10^-20, six times weaker than the shower limit; the shower limit equals photons of 9 PeV.
A 2024 limit from LHC data ("New Constraint for Isotropic Lorentz Violation from LHC Data") exists; it is about quarks and far weaker. [title S; rest M, 65%]

### 3b. Terms growing with energy
| Term | Limit | Source | Label |
|---|---|---|---|
| Linear, light slower | E1 > 10 E_Pl (95%) | LHAASO, GRB 221009A (2024); listed as chi1 > -0.1 in arXiv 2612.39005 (review, 23 Dec 2026) | Q for chi, 88% |
| Quadratic, light slower | E2 > 6x10^-8 E_Pl = 7x10^11 GeV (95%) | same (chi2 > -2.7x10^14) | Q for chi, 88% |
| Quadratic, light slower, from showers | M_LIV >~ 6.5x10^18 GeV = 0.5 E_Pl (95%) | arXiv 2608.05106 (6 Aug 2026), Auger depth data; authors say it is not a detector-level experimental limit | S, 90% |
| same, with stronger assumptions on sources and make-up | >~ 10^20 and 10^22 GeV | cited in 2608.05106 | S, 85% |
| Linear, light faster | E1 > 1.8x10^3 E_Pl (95%) | HAWC decay, chi1 < 5.5x10^-4, in 2612.39005 | Q + own sum, 88% |
| Quadratic, light faster | E2 > 10^-4 E_Pl | HAWC splitting, chi2 < 1.0x10^8, same review | Q + own sum, 88% |
| **Quadratic, light faster, newest** | E2 > 10^-2 M_Pl | LHAASO, photons to 3.7 PeV from Cygnus X-3, arXiv 2611.14028 (11 Nov 2026) | Q, 93%; no CL in the abstract |

Own sums: 3.7 PeV with plain decay gives E1 > 4x10^6 E_Pl and E2 > 1.1x10^-3 E_Pl; photon splitting (formula from memory) gives E2 > 2x10^-2 E_Pl, which fits the LHAASO figure. [80%]

### 3c. What follows for E_LV
- Rule (E_UV/E_LV)^2 with E_UV = E_Pl and number 1 in front: E_LV > 5.8x10^9 E_Pl = 7x10^28 GeV (light slower), > 1.3x10^10 E_Pl = 1.6x10^29 GeV (light faster). Only six to thirteen times the 2008 figure, since the root is taken. [own sum, 95% on arithmetic]
- With a loop factor alpha/3pi in front: 1.6x10^8 to 3.6x10^8 E_Pl. [own sum]
- Length hbar c/E_LV: 2.8x10^-45 m and 1.3x10^-45 m (10^-43 m with the loop factor). Planck length 1.6x10^-35 m.
- Important: the terms growing with energy, taken directly, do NOT ask for this. The quadratic ones, natural for left-right symmetric parts, still allow E_LV near or below the Planck energy (0.01 to 0.5 E_Pl). The 10^10 comes wholly from the argument that loops up to E_UV feed the E_LV effect down into a term that does not die out at low energy. [own reasoning, 88%]
- What is really bounded is the RATIO E_LV/E_UV > about 10^10 (10^8 with loop factor). If the cutoff E_UV were 10^16 GeV, then E_LV > 10^26 GeV would do. [own reasoning, 85%]

### 3d. Is "parts that small" a fair reading?
Not as it stands. [85%] E_LV is where the wave law bends. That is not the spacing of parts.
- Helium shows it: E_LV ~ 1 uK stands for hbar c_perp/E_LV ~ 0.24 um or hbar v_F/E_LV ~ 0.5 mm, while atoms are 0.4 nm apart (zero pressure). The E_LV length is 600 to a million times LARGER than the spacing. So E_LV gives there an upper limit on spacing at best. [own sum, 80%]
- In the simplest case (parts on a grid, wave law changed by (k a)^2), the reading is fair: a < 10^-10 of the cutoff length. [80%]
- Other things that could make E_LV high, or the effect small, with coarser parts: a protecting symmetry (supersymmetry down to a lower energy); light and matter being waves of one and the same medium with one cone; strong coupling that pulls all speeds together (needs the difference to shrink at least as fast as about the first power of energy over 19 decades; weak coupling as in electrodynamics does nearly nothing); a low E_UV (light no longer pointlike above it); parts that pick no state of rest (random sprinkling). [own reasoning, partly M, 80%]

## 4. For which hardware it holds
Holds (all of these needed): (a) a state of rest, seen by waves near E_LV; (b) light and matter are different waves, each with its own correction; (c) loops, or the making of light and gravity, reach up to E_UV near the Planck energy; (d) no protecting rule.
- Grids, networks and cellular automata with a global clock; crystals; liquids and condensates of the helium kind; a preferred time slicing with ordinary weakly coupled matter. [85%]
- For gravity made by polarization, Volovik needs E_LV >> E_UV already for Einstein's law, without any cosmic ray. That is a second, independent argument, valid only where gravity is made that way. [85%]
Does not hold, or only weakly:
- Hardware with no state of rest: smooth fields with exact Lorentz symmetry, strings, random sprinkling of events. kappa = 0 by construction; no limit on size of parts follows. [85%]
- Hardware with a protecting rule, or strong pulling-together of speeds: only a weaker bound. [80%]
- Hardware where all known waves share one cone exactly (light and matter alike): kappa = 0; only terms growing with energy can show it, and there E_LV of 0.01 to 1 E_Pl is still open. [80%]
- Perfectly hidden hardware (a machine that computes the known laws exactly): nothing shows, whatever its parts. [90%]
- Hardware whose parts are not in space: "length" of E_LV has no direct meaning. [75%]
Fair sentence: "If the vacuum is a helium-like medium with a state of rest and no protection, its Lorentz symmetry must hold about ten powers of ten beyond the energy where light and gravity are made." Not fair: "the parts of the vacuum are smaller than 10^-45 m."

## 5. Weak points
- Eq. 42 and Eq. 53 came through a summarizer; my BCS sum confirms the bend part, not the electric part.
- The thermal-gap estimate (1d) carries relativistic plasma results over to helium.
- The -6x10^-21 figure is from memory (it fits the "factor 50" gain over -3x10^-19, also from memory).
- Helium constants (T_c, p_F, v_F, m*) from memory.
- The review of 23 Dec 2026 was cut before its section on kappa; a newer kappa limit could be named there.

## Sources
https://arxiv.org/pdf/0801.0724 ; https://arxiv.org/pdf/physics/0203075 ; https://arxiv.org/pdf/gr-qc/0112041 ; https://arxiv.org/pdf/gr-qc/0005091 (cut before the needed section) ; https://arxiv.org/pdf/2303.05849 ; https://arxiv.org/html/2608.05106 ; https://arxiv.org/abs/2611.14028 ; https://arxiv.org/html/2612.39005 ; https://arxiv.org/pdf/hep-ph/0505033v2 ; https://ar5iv.labs.arxiv.org/html/2301.05558 . Found by title only, not opened: https://arxiv.org/pdf/2106.01012 ; https://arxiv.org/pdf/1710.02507 ; https://arxiv.org/pdf/0709.2502
