# P3 answer
Read through WebFetch, whose small model returns extracts; I never saw raw pages, so check quotes before reprinting. **The shared fetch budget ran out before 3, 5, 8 and 9 were finished.** "Not opened" means title seen in a search only.

**1. PARTLY**
- 9806203: one direction ("A 2-dimensional model suffices"), smooth. Runs away for faster short waves and bosons; fermions are suppressed. Norm per bounce, eq. 5.15: 1 + [1-cos(θ+ - θ-)]/[2 sinh²(πω/κ)]. Bounce time "of order a". No rate against the shortest wave; the phases depend on k0 (Appendix).
- 9709166: one direction, falling grid, no runaway. Footnote 5: with superluminal waves and an inner horizon the ergoregion "is unstable to self-amplifying Hawking radiation".
- gr-qc/0111055: three directions (spherical), smooth, fermions. No runaway or rate; argues for a stable vacuum, back reaction left out.
- 1805.08229: three directions, smooth, assumes general relativity. Spinning horizonless bodies run away, τ = 1/ω_I. No shortest wave; only logarithmic dependence on the surface offset ε.
- 1809.08238: three directions, smooth. "inner horizons are unstable"; no rate in the first 100,000 of 120,000 characters.
- 1412.2172: **not a hole paper.** Random-matrix time delays of chaotic cavities; no runaway.
- 2604.16927: abstract only. Wave packets in tilted Weyl semimetals; no runaway mentioned.
- gr-qc/0603093: surface waves, two directions, smooth. Runs away with "increment proportional to Γ" (friction). No dependence on the shortest wave stated.
- cond-mat/9712187: two directions, smooth. Static instability (saddle point); no rate.

**2. NOT FOUND** (a runaway with grid, chaos or disorder). Nearest:
- 1905.02447: two directions, smooth condensate vortex, superluminal. Unstable only for 2 ≤ m ≤ 2ℓ-2; Im ω ≈ 0.00242 μ/ħ at ℓ = m = 2, falling with m. No grid or disorder.
- 2610.39369: two directions, fixed square grid (lattice Boltzmann), with an inner white-hole and an outer black-hole crossing. "the lattice analogue black hole, too, is classically stable": rotating modes damped. Closest case; it does not run away.
- 2611.10539: same method, two directions; no growth rates.
- 2206.04138: static hopping grid, one horizon, tilt along x only; no instability discussed.
Searches on disorder, chaos, umklapp and random lasers gave nothing on point; not proof of absence.

**3. SAYS SOMETHING ELSE.** The formula is in nothing I opened. Eq. 5.15 at slow beats, equal κ, with x = (κ/πω)²: best phase 1 + x, phase average 1 + x/2, worst phase no gain. The sheet at R1 = R2 gives 1 + 2x: twice the best-phase excess, four times the average (checked numerically, gain.py). With n = κ/(2πω), x = 4n². So the sheet fits only as a phase average, 1 + 2·n1·n2·Γ, with gray-body factor Γ = 4(R1/R2)² and R1 << R2. My reading, not print. From memory, unchecked: Γ = 4R1²R2²/(R1²+R2²)² for l = 0 between two horizons around a *static* region (Schwarzschild-de Sitter). Fast flow is another case. 1501.01953 and 1304.0467 treat this; not opened.

**4. SAYS SOMETHING ELSE.** 9601073 has **no lattice**: a smooth model, ω² = k² - k⁴/k0². Its packets "reach a minimum distance of approach, then reverse direction": outside, not from inside. In 9709166 the points *fall*; ingoing short waves "bounce off the horizon"; a static grid is called pathological. 9908099: "On a static lattice, however, the Killing frequency is conserved", "and there is no Hawking radiation"; the vacuum "evolves to a singular state at the horizon". Short waves inside turning and coming out on a static grid: not found. In 2206.04138 one model's packets bounce at the horizon, another's go through.

**5. COULDN'T OPEN.** Candidates located, not read: Nielsen-Ninomiya texts, Kitaev cond-mat/0506438. My reasoning: with short-reach links in one direction the energy is a continuous periodic function of k, so up and down crossings balance, mirror symmetry or not. An edge of a wider net, or a jump in the band (SLAC), escapes this.

**6. PARTLY.** 1201.3840, abstract: diffeomorphism symmetry "is generically broken under discretization". Section 1: "For interacting theories we have rather to expect non-local terms." (Not "the full law".) It does not say links of any distance: footnote 1 defines non-local as beyond nearest neighbours and adds "One can however expect an exponential decay with the lattice distance." Section 4 leaves the need open.

**7. SAYS SO,** for free fields. hep-lat/9911015, abstract: "The spectrum is identical to the continuum spectrum, while thermodynamic quantities have tiny lattice artifacts." This holds for *free scalars* with the full perfect action; couplings "decay exponentially". 0907.4323: perfect Regge actions restore the gauge freedom in 3D with a cosmological constant; in 4D only for the constantly curved sector.

**8. PARTLY.** Lattice gases: Frisch-Hasslacher-Pomeau and Zanetti (PRA 40, 1539) not opened. 1606.08857: vector charges move "only along the direction of their charge vector", so not as matter does; the gauge mode has "quadratic dispersion", unlike gravity's waves. 1702.07613: "An isolated fracton is completely immobile"; it is a scalar-charge model with no "emergent momentum quantum number"; gaplessness "is protected by the gauge symmetry". "Always" is not supported; 1802.10099 (Higgs mechanism in these theories) not opened.

**9. PARTLY.** 2109.11325 ("Crystal gravity"): from "frame fixing", "gravitons acquire a mass"; eq. 1, λ_G = c²/√(16πGμ). So 1/λ² = 16πGμ/c⁴, or beat² = 16πGμ/c². **16, not 32.** The authors say it follows from "dimensional analysis"; mainly static cases. 1301.5042: -2m₂² = μ + P, so pressure enters too. 32πGμ: not found. Zero-point noise of lattice light resisting stretch: not found. Solid inflation and holographic papers (1601.03384, 1510.09089): not opened.
