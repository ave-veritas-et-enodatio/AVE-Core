# P2 answer
Read through WebFetch, which hands back quotes; I never saw raw text (the shell can't reach arxiv). "..." is as the tool gave it; (par.) marks a paraphrase. All 28 fetches used.

**1. Slagle & Preskill, 2207.09465**
- (a) SAYS SO, nearly. A local classical model with an extra dimension gives Schrödinger dynamics of n qubits at its boundary, to arbitrary precision (abstract, par.).
- (b) SAYS SOMETHING ELSE, close. Intro: "exponentially large in n, i.e. if S ≫ 2^n". Sec. IV D: "the dynamics of Ψ are only local to the extent that Sn ≫ N", N = 2^n, n = number of qubits, S = length of the extra direction. So S ≫ 2^n/n follows, but is not printed so; the nearest is "this nonlocality only occurs for circuit depths S between n ≪ S ≪ N/n". It's an estimated condition for this model, not a proven lower limit. One error estimate assumes "generically-random wavefunctions"; nothing smaller is given for weakly entangled states.
- (c) SAYS SO. Sec. VI B: v_fast ~ (l0/t0)·N²·ε0^-6 (factors of n dropped), with v_fast ≫ v_QM ≥ c.
- (d) SAYS SO, about this model only: "it seems implausible that the particular EmQM model studied in this work accurately describes" ... "a possible EmQM for our universe" (VI A). They speculate that changed models could ease the demand (par.).
- (e) SAYS SOMETHING ELSE. Neither cat states nor random circuits are named as the test. It's "by executing deep quantum circuits using quantum computers", raising ñ, "the number of highly entangled qubits that are measured with high fidelity"; a Loschmidt echo proposal is cited. The intro also wants tests of large superpositions (par.). Fidelity below one: NOT FOUND, only "high fidelity".
  Unsettled: three readings gave VI A as deviations "might only be detectable if Sn ≫ 2^ñ". The intro says S ≫ 2^ñ is where the model AGREES with experiment, so the sign should be the other way. Check by eye.
- (f) Dice: SAYS SO. "The time evolution is allowed to be stochastic and either continuous or discrete." Energy cost or conservation: NOT FOUND.
- (g) They cite 't Hooft, Adler, Vanchurin, Nelson and others; what those lacked: NOT FOUND.

**2. 2510.09520: SAYS SO.** GHZ (cat) state, 120 qubits: "We measure a GHZ fidelity of 0.56(3) with a post-selection rate of 28%." 28% is KEPT ("retention rate of 0.28"), 72% thrown away. 8 extra check qubits. Measured by parity oscillations and direct fidelity estimation, readout errors corrected. Threshold for all-qubit entanglement: 0.5, so about 2 sigma above (my sum).

**3. Random circuits**
| Qubits | Depth | Fidelity | Source |
|---|---|---|---|
| 67 | 32 cycles | 1.5e-3, estimated (table: 1e-3) | Google, Nature 634, 328 (2304.11119) |
| 70 | 24 | 2e-3 (1.7e-3 in 2412.11924) | same |
| 103 | 40 | 0.001, estimated | Google, 2506.10191 |
| 83 | 32 | 0.025%, estimated | Zuchongzhi 3.0, 2412.11924 |
| 56 | 20 (mirror test); 24 | about 0.1 at 24 | Quantinuum H2, 2406.02501 |
| 98 | about 4 to 26 layers | error per gate 2.00(6)e-3; no single fidelity found | Quantinuum Helios, 2511.05465 |

105 is Willow's chip; two qubits were inoperable, so the run used 103. Larger later runs aren't ruled out.

**4. 1802.00423: SAYS SO, with conditions.** "the corresponding lower bound is β_t,max ≈ 5×10^6" (units of c). It holds if signals run evenly in one preferred frame, moving at about 1e-3 c, like the cosmic background's. Under 5% of directions aren't covered. "The locality, the freedom-of-choice and the detection loopholes are not addressed here." No confidence level for the speed was found (the 7 sigma is for the Bell violation).

**5. 1110.3795: SAYS SO (theorem, not measurement).** For any finite v > c, such models allow signalling faster than light (abstract, par.). Assumes a preferred frame and that the model matches quantum predictions; needs four parties, two aren't enough. The ban on finite speeds follows only "assuming the impossibility of using nonlocal correlations for superluminal communication".

**6. cond-mat/0207128: SAYS SOMETHING ELSE.** An electron crystal in an ionic host. "two acoustical transverse modes" and "one optical longitudinal mode", at ω_p/√ε∞ for k = 0. The transverse pair is sound, not light; light's delay isn't included. The far force is put in: electrons "interact directly through the long-range Coulomb forces".

**7. MacCullagh**
- Medium "resists rotations but not translations" (Bain's lecture notes). "Exactly light's two waves": NOT FOUND in those words. Nearest: Christov (0804.4253), whose linearized incompressible elastic equations "yield Maxwell's equations as corollaries".
- Lone charge: not on the plain medium. Unzicker (gr-qc/0011064): "the serious shortcut of MacCullagh's theory, the impossibility of electrical charges" (div curl = 0).
- Larmor ("Dynamical Theory", part III): electrons are "point-singularities, or centres of intrinsic strain", "unitary", "equal". Equal size is assumed; no derivation found.
- Steps: Unzicker's nonlinear version only: a closed surface "may contain only integer values of these defects".
- What goes wrong: Christov: for solids "no stationary magnetic fields can exist"; covariance "has by no means been solved". Beekman, Zaanen and others (1603.04254): phonons act as "stress photons", but their charges (dislocations) carry a direction label that electric charge lacks (par.).
- Not opened: "Aether and Matter", Kelvin, Kleinert's own papers, Padovani.

**8. 1105.3456: SAYS SO.** "a frame-dragging drift rate of -37.2 +/- 7.2 mas/yr", against -39.2 predicted by general relativity.
