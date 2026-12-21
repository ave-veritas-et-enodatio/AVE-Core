# What the $\ell_{node}$ ruling touches — SITE MAP (list only, no edits)

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper sweep, walk-level. No driver, no engine run, no KB or manuscript edit, no
claim minted, no status changed. This file and its companion note are the only files on the
branch. Every line listed below is unchanged in the tree.

**Companion:** `research/2026-12-21_voxel-pitch-node-locked-matter-kill-tests_note.md` (the
fast-electron test and the other kill tests). Read that first.

**The ruling this list serves (Grant, 2026-12-21; the option he selected, text as offered):**
*$\ell_{node}$ stays the electron's own length and stops being the vacuum's grain; whether a finer
voxel exists stays open.* The same selection asked for this list **without** edits. Nothing here
is a proposal to change a line. Each entry says what the ruling does to the line and leaves the
wording to Grant.

**Provenance labels.** *Corpus*: a verbatim quote with path and line, read at `73e324b5ab`. Bold
markers are dropped from quotes and long lines are cut with "…"; nothing else is altered. *Mine*:
my reading of what the ruling does to the line. Mine is un-audited.

**How the sweep was done, and its limit.** Pattern search over `manuscript/ave-kb/` (outside
`session/`), the manuscript volumes, `manuscript/common*`, front and back matter, `src/ave/`,
`docs/`, `README.md` and `LIVING_REFERENCE.md`, for: lattice pitch, node pitch, spatial or UV
cutoff, minimum length, Nyquist, Brillouin, zone edge, node-locked, lattice-locked, hard-sphere,
Derrick, single node, sampling, band-limited, discrete, pixel, voxel, grain. Each hit below was
then read at its line. `research/`, `_orchestration/` and the archives were left out on purpose:
they are dated records, not canon. **The limit:** a line that leans on the grain without using any
of those words was not found by this sweep. Manuscript twins of KB leaves are listed where the
search found them, not exhaustively.

---

## 0. One screen

1. **About 30 places state the grain reading outright** (§1). The four that carry the rest are the
   Axiom 1 statement, the nomenclature entry, the "Input 1: spatial cutoff" label in the constants
   module, and the sampling-grid sentence that the vocabulary register locks the word *node* to.
2. **About 15 places predict the effect that fast electrons rule out** (§2). These are the
   "matter is node-locked and bends at the zone edge" lines. They are the Rule 10 conflicts:
   observation outranks them whatever wording is chosen for $\ell_{node}$.
3. **Twelve families of results lean on a grain at $\ell_{node}$** (§3). Some keep their numbers
   and need only a new reason (the electron's size instead of the lattice's spacing). Some lose
   their footing until the grain question is settled: the loop integrals that are finite "by mode
   count", the Landau-pole removal, the Navier–Stokes and Kolmogorov bounds, the thermal-noise
   coefficient, the cosmological-constant mode count and the lattice-floor answer to Derrick.
4. **A few lines are already on the ruling's side** (§4), including one I missed in the companion
   note: the corpus exempts the electron's *interior* from the Nyquist edge. It does not exempt
   the electron's motion through the lattice, by its own scope line, so the companion's verdict
   stands. The omission is corrected there in a dated addendum.
5. **Everything else is naming** (§5): $\ell_{node}$ used as a unit of length under the label
   "lattice pitch". 169 lines in 108 files carry the label. No number changes.
6. **No engine behaviour changes** (§6). The engines step on a grid whose spacing is
   $\ell_{node}$. The ruling changes what that grid is called, and makes the held grid-refinement
   run the direct test of whether results depend on it.

---

## 1. Lines that state the grain reading outright

*What the ruling does (mine):* each of these says, in words, that $\ell_{node}$ is the spacing of
the vacuum's nodes, its granularity, its sampling pitch or its shortest length. Under the ruling
that sentence is no longer asserted. Every formula on these lines that only uses $\ell_{node}$ as
a length keeps its value.

### 1.1 The Axiom 1 statement

- `manuscript/common_equations/eq_axiom_1.tex`:37: "a 3D crystallized substrate of nodes at pitch $\ell_{node}$"
- `manuscript/common_equations/eq_axiom_1.tex`:49: "$\ell_{node} = \hbar/(m_e c)$ (lattice pitch)"
- `manuscript/ave-kb/vol1/axioms-and-lattice/ch1-fundamental-axioms/axiom-definitions.md`:16: "a 3D crystallised substrate of micropolar nodes at pitch $\ell_{node}$"
- `manuscript/vol_1_foundations/chapters/01_fundamental_axioms.tex`:54: "a 3D crystallised substrate of micropolar nodes at pitch $\ell_{node}$"
- `manuscript/ave-kb/common/axiom-register.md`:145: "a 3D crystallized substrate of micropolar (Cosserat) nodes at pitch $\ell_{node}$"
- `manuscript/ave-kb/CLAUDE.md`:70 lists $\ell_{node}$ among Axiom 1's "Operational signatures" and does not use the word pitch.

*Needs Grant:* this is the axiom itself. The ruling keeps the crystal and its symmetry and takes
$\ell_{node}$ out of the role of node spacing. What Axiom 1 says the node spacing *is* (open,
continuous, or a number to be calculated) is the question he left open.

### 1.2 $\ell_{node}$ named as the vacuum's cutoff or granularity

- `manuscript/frontmatter/00_nomenclature.tex`:11: "Fundamental lattice pitch (reduced Compton wavelength)"
- `src/ave/core/constants.py`:158: "# Input 1: The spatial cutoff (from which m_e is derived via the unknot)"
- `src/ave/core/constants.py`:291: "# Lattice pitch — the electromagnetic coherence length (reduced Compton wavelength)"
- `manuscript/vol_1_foundations/chapters/01_fundamental_axioms.tex`:18: "The effective spatial granularity of the vacuum is defined by anchoring its absolute high-frequency cutoff"
- `manuscript/vol_1_foundations/chapters/01_fundamental_axioms.tex`:324: "three hardware limits: the geometric node pitch ($\ell_{node}$)"
- `manuscript/ave-kb/common/full-derivation-chain.md`:27: "Bounding Limit 1 --- The Spatial Cutoff ($\ell_{node}$)"
- `manuscript/ave-kb/common/full-derivation-chain.md`:29: "The effective macroscopic granularity of the vacuum is anchored to the"
- `manuscript/backmatter/02_full_derivation_chain.tex`:60 and :62 (twin of the two lines above)
- `manuscript/ave-kb/common/mathematical-closure.md`:83: "Parameter 1 (The Spatial Cutoff):"
- `manuscript/backmatter/12_mathematical_closure.tex`:74 (twin)
- `manuscript/ave-kb/vol2/proofs-computation/ch09-computational-proof/precision-policy.md`:36: "(Input 1: spatial cutoff)"
- `manuscript/vol_2_subatomic/chapters/09_computational_proof.tex`:159 (twin)
- `manuscript/frontmatter/00_foreword.tex`:50: "The node size ($\ell_{node} \approx 3.86 \times 10^{-13}$ m in SI) becomes the unit of length"
- `manuscript/ave-kb/vol2/quantum-orbitals/ch07-quantum-mechanics/de-broglie-standing-wave.md`:155: "(the reduced Compton wavelength) is the lattice spatial cutoff."
- `manuscript/vol_2_subatomic/chapters/07_quantum_mechanics_and_orbitals.tex`:621 (twin)
- `manuscript/ave-kb/vol4/falsification/ch11-experimental-bench-falsification/zero-parameter-derivations.md`:12: "By locking the fundamental lattice pitch to the kinematic mass-gap of the fundamental fermion"
- `manuscript/vol_4_engineering/chapters/11_experimental_falsification.tex`:291 (twin)
- `README.md`:267 and `LIVING_REFERENCE.md`:231: "Lattice pitch (reduced Compton wavelength)"

### 1.3 Sampling grid, shortest length, "no response below the pitch"

- `manuscript/ave-kb/vol1/dynamics/ch3-quantum-signal-dynamics/paley-wiener-hilbert.md`:10: "Because the substrate lattice has a fundamental pitch $\ell_{node}$, it acts as a spatial Nyquist sampling grid."
- `manuscript/vol_1_foundations/chapters/03_quantum_and_signal_dynamics.tex`:65 (twin) and :507: "a discrete, Nyquist-limited sampling grid."
- `manuscript/ave-kb/common/vocabulary-register.md`:115: "the spatial-Nyquist sampling boundary of the substrate lattice — one Brillouin cell at the fundamental pitch $\ell_{node}$"
- `manuscript/ave-kb/common/trampoline-analogy-primer.md`:37: "There is no substrate response below the lattice pitch — the structure is genuinely discrete, not a continuous medium approximated by a lattice."
- `manuscript/ave-kb/common/trampoline-analogy-primer.md`:41: "discrete spatial cutoff at $\ell_{\text{node}}$ — sets the UV scale of all physics on the substrate."
- `manuscript/ave-kb/vol1/dynamics/ch3-quantum-signal-dynamics/gup-derivation.md`:48: "the minimum physical wavelength is Nyquist-bounded by the node pitch."
- `manuscript/ave-kb/vol1/dynamics/ch3-quantum-signal-dynamics/gup-derivation.md`:55: "a physical pressure wave cannot resolve structural details smaller than the spatial Nyquist limit of the underlying LC network."
- `manuscript/vol_1_foundations/chapters/03_quantum_and_signal_dynamics.tex`:112 and :115 (twins)
- `manuscript/ave-kb/vol1/claim-quality.md`:295: "pressure waves cannot be localized below the lattice pitch."
- `manuscript/ave-kb/vol2/appendices/app-e-dcve/dcve-specification.md`:36: "the discrete Hilbert state space spacing $a \equiv l_{node}$."
- `manuscript/vol_0_engineering_compendium/chapters/04_dcve.tex`:89, `manuscript/backmatter/01_appendices.tex`:301 and `manuscript/ave-kb/common/appendices-overview.md`:186 (twins)
- `manuscript/ave-kb/vol2/nuclear-field/ch12-millennium-prizes/navier-stokes-prize.md`:18: "It fundamentally lacks a structural pixel size and a universal speed limit."
- `manuscript/vol_2_subatomic/chapters/12_the_millennium_prizes.tex`:33 (twin)
- `docs/framing_and_presentation.md`:144: "The physical vacuum is not a continuum; it is a lattice with pitch $\ell_{\text{node}}$."
- `manuscript/frontmatter/00_foreword.tex`:113: "the finite-bandwidth constraint on waves approaching the $\ell_{node}$ Brillouin boundary"

*Needs Grant:* `vocabulary-register.md`:115 is the locked meaning of the word *node* (status
SOLID, verified against `paley-wiener-hilbert.md`:10). The ruling reopens a locked definition, so
that register entry is the one to rule on first; the rest of §1.3 follows from it.

### 1.4 The continuous-springs leaf (half on each side)

- `manuscript/ave-kb/vol1/axioms-and-lattice/ch2-macroscopic-moduli/continuous-springs-reframing.md`:10: "$\ell_{\text{node}}$ sets the Nyquist cutoff for the continuous-stress field's spatial bandwidth."
- same file, :26: "$\ell_{\text{node}}$ as the Nyquist sampling pitch for the continuous field"
- same file, :52: "$\ell_{\text{node}}$ is a sampling scale, not a fundamental graininess"
- same file, :56: "smoothed by the substrate's intrinsic bandwidth limit"
- `manuscript/ave-kb/common/q-g47-substrate-scale-cosserat-closure.md`:68: "with $\ell_{\text{node}}$ setting the Nyquist cutoff for the continuous-stress field's spatial bandwidth."
- `src/ave/topological/cosserat_field_3d.py`:39 to :40: "the K4 lattice is a" / "sampling structure, not the physics."

*What the ruling does (mine):* the heading at :52 already says what the ruling says. The sentences
at :10, :26 and :56 keep a bandwidth limit at $\ell_{node}$, and a bandwidth limit at $\ell_{node}$
fails the fast-electron test exactly as a grain does (companion note, §2.5, W1). So the ruling
keeps :52 and drops the bandwidth limit in the other three.

---

## 2. Lines that predict the effect fast electrons rule out

*What the ruling does (mine):* these are not wording questions. Each line says matter is locked to
nodes spaced $\ell_{node}$ apart and that its dispersion bends at the zone edge, or that momentum
is capped there. For an electron $k\,\ell_{node} = p/(m_ec)$, so the zone edge is a momentum of 3
to 4.4 $m_ec$ (kinetic energy 1.2 to 1.8 MeV). Electrons are observed at momenta 46,000 to 65,000
times past it, with no difference from the speed of light down to $10^{-11}$ (companion note,
§2.4; sources in its §7). Under Rule 10
the observation outranks the lines. The ruling removes their premise.

### 2.1 Node-locked matter with zone-edge bending

- `manuscript/ave-kb/vol1/dynamics/ch4-continuum-electrodynamics/preferred-frame-and-emergent-lorentz.md`:104: "governs matter carriers (which ARE lattice-locked, by the matter = saturation-locked-to-nodes identity), NOT the continuum photon. That prediction survives for matter, not for free light."
- same file, :76: "it applies to matter carriers (node-locked)"
- same file, :87: "it governs matter carriers (node-locked), not the continuum photon."
- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/k4-bloch-dispersion-quartic.md`:139: "A matter carrier IS lattice-locked, so it keeps the zone-edge $(q\ell_{node})^2$ term"
- same file, :149: "K4 matter (lattice-locked)"
- `manuscript/vol_4_engineering/chapters/12_falsifiable_predictions.tex`:178: "A \emph{lattice-locked matter} carrier instead keeps the zone-edge and is anisotropic at $(q\ell_{node})^2$"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/graded-network-response.md`:126: "The matter carrier is node-locked: group" (the sentence runs on to :127, "velocity $v_g=c_0\cos(q\ell_{node}/2)$")
- `manuscript/ave-kb/vol1/claim-quality.md`:1738: "breakdown applies to matter carriers (node-locked), NOT the free continuum photon"
- `manuscript/ave-kb/vol1/dynamics/ch4-continuum-electrodynamics/photon-identification.md`:40: "The discrete K4 lattice is the matter substrate (matter = saturation locked to nodes)"
- `manuscript/ave-kb/vol9/ch3-pin-port-configuration/per-dof-vacuum-node-circuit.md`:83: "MATTER (node-LOCKED)"
- same file, :86: "the lattice-locked matter carrier sees the $(q\ell)^2$ zone-edge dispersion"
- `src/ave/core/vacuum_node_circuit.py`:269: "a lattice-LOCKED MATTER carrier sees (binary-kill-switches.md:17"
- `src/ave/core/vacuum_node_circuit.py`:308: "differs from a lattice-LOCKED MATTER carrier:"
- `docs/framing_and_presentation.md`:146: "the \"lattice\" the paragraph above invokes is the matter substrate (saturation locked to nodes; the standing entrained structure, smallest = electron)."

`manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/binary-kill-switches.md`:17 is
the photon half of the same split ("It does not lock to nodes and carries no zone-edge
$(q\ell_{node})^2$ dispersion"). The ruling does not touch what it says about light. It is listed
because the matter lines above cite it as their source.

*Needs Grant:* these lines came in with the 2026-06-15 weak-C canonization, which moved the
zone-edge prediction from light to matter. The ruling takes it away from matter too. Whether the
$(q\ell_{node})^2$ zone-edge term then applies to anything at all is his call; I have not found a
carrier in the corpus that it could still apply to.

### 2.2 A hard cap on momentum at the zone edge

- `manuscript/ave-kb/vol1/dynamics/ch3-quantum-signal-dynamics/gup-derivation.md`:10: "The continuous canonical momentum $\hat{p}_c$ is strictly bounded by the Brillouin zone of the lattice:"
- `manuscript/vol_1_foundations/chapters/03_quantum_and_signal_dynamics.tex`:78 (twin)
- `manuscript/ave-kb/vol1/claim-quality.md`:293: "the canonical momentum is bounded to the Brillouin zone $[-\pi\hbar/\ell_{node}, +\pi\hbar/\ell_{node}]$"
- `manuscript/ave-kb/vol2/quantum-orbitals/ch07-quantum-mechanics/brillouin-zone-uv-cutoff.md`:40: "a physical momentum cutoff at the Brillouin edge"

*What the ruling does (mine):* $\pi\hbar/\ell_{node} = \pi\,m_ec = 1.6$ MeV/$c$. Read as a bound
on a particle's momentum, this is excluded by any electron beam above 1.2 MeV of kinetic energy;
LEP beams carried 104.5 GeV/$c$, 65,000 times the bound. The three leaves do not say which
carriers the bound applies to. With $\ell_{node}$ no longer the grain there is no Brillouin zone
of that size to bound anything.

---

## 3. Results that lean on a grain at $\ell_{node}$

*How to read this section (mine):* "keeps its number" means the arithmetic only needs a length
equal to $\ell_{node}$, which the electron's own size still supplies. "Loses its footing" means
the result needs the *vacuum* to have no modes shorter than $\ell_{node}$; with the grain left
open, the result is conditional on a grain that is not established, and any grain that survives
the fast-electron test is at least 60,000 times finer (companion note, §5), which moves the
cutoff by the same factor.

### 3.1 Loop integrals "finite by mode count" and the Landau pole — loses its footing

- `manuscript/ave-kb/vol2/quantum-orbitals/ch07-quantum-mechanics/brillouin-zone-uv-cutoff.md`:23: "$\ell_{\text{node}}$ supplies a PHYSICAL UV cutoff, so the self-energy loop is finite with no"
- same file, :95: "the divergence-removal is structural (Axiom 1), demonstrated finite-by-mode-count in §2."
- `manuscript/ave-kb/vol2/claim-quality.md`:1591: "the discrete lattice pitch $\ell_{node}$ supplies a PHYSICAL momentum cutoff at the Brillouin edge"
- `src/ave/qed/brillouin_cutoff.py`:17: "The FORM is derived (Axiom 1). The momentum cutoff is not imposed by"
- `src/ave/qed/brillouin_cutoff.py`:145: "The integration domain is bounded by the SPATIAL cutoff ``k_max = π/ℓ`` on"
- `manuscript/ave-kb/vol2/particle-physics/ch06-electroweak-higgs/q-g20f-vacuum-polarization.md`:62: "the Brillouin Zone (BZ) geometric cutoff at $|\vec{k}| = \pi/\ell_{\text{node}}$ — the substrate's natural UV boundary."
- same file, :75: "Ultra-high energy ($q \gg m_e c$, hypothetical)"
- `manuscript/ave-kb/vol2/claim-quality.md`:1474: "The lattice cutoff at $\pi/\ell_{node}$ removes the QED Landau pole structurally."

*Note (mine):* the regime `q-g20f-vacuum-polarization.md`:75 calls hypothetical is not. The stated
cutoff is 1.6 MeV/$c$, and collisions at LEP reached 209 GeV.

### 3.2 The Lamb-shift cutoff — keeps its number

- `manuscript/ave-kb/vol2/quantum-orbitals/ch07-quantum-mechanics/q-g20a-lamb-shift-structural-closure.md`:31: "the electron is a closed flux tube of finite size $\ell_{\text{node}}$"
- `manuscript/ave-kb/vol2/claim-quality.md`:1541: "INVARIANT-S2 / Axiom 1 (finite-size electron; geometric UV cutoff $1/\ell_{node}$)"

*What the ruling does (mine):* this is the one cutoff that already rests on the electron's size.
The words "lattice cutoff" on :31 change; the upper limit of the integral does not.

### 3.3 Mass gap, Navier–Stokes and the Kolmogorov cutoff — loses its footing

- `manuscript/ave-kb/vol2/nuclear-field/ch12-millennium-prizes/yang-mills-steps1-2.md`:30: "This imposes a hard ultraviolet cutoff at $\omega_\mathrm{max} = 2c/\ell_\mathrm{node}$. No mode can oscillate faster, eliminating UV divergence."
- `manuscript/vol_2_subatomic/chapters/12_the_millennium_prizes.tex`:110 (twin) and :130: "the dispersion saturates at $\omega_\mathrm{max} = 2c/\ell_\mathrm{node}$ --- the UV cutoff."
- `src/ave/axioms/spectral_gap.py`:121: "This is the UV cutoff — no mode can oscillate faster."
- `manuscript/ave-kb/vol2/claim-quality.md`:433: "On the AVE lattice with discrete pitch $\ell_{node}$ (Axiom 1) and saturation cap (Axiom 4), the lattice Hamiltonian is bounded below"
- `manuscript/ave-kb/vol2/claim-quality.md`:466: "requires either accepting Axiom 1's discrete pitch as physical or formalising a lattice-to-continuum limit theorem that preserves the bound."
- `manuscript/ave-kb/vol3/claim-quality.md`:541: "bounded on any finite discrete lattice, by virtue of the lattice cutoff itself."
- `manuscript/ave-kb/vol3/condensed-matter/ch11-thermodynamics/kolmogorov-spectral-cutoff.md`:65: "$k_{\max} = \pi / \ell_{node}$"
- `src/ave/regime_3_saturated/kolmogorov_cutoff.py`:15: "1. The Nyquist cutoff: No eddy can scale below the lattice pitch L_NODE."
- `manuscript/ave-kb/common/wall-taxonomy.md`:171: "The lattice band edge" (row 4 of the wall table, $\omega_{max} = 2c/\ell_{node}$)

*Note (corpus):* the corpus already scopes these as conditional on the discrete pitch being
physical (`vol2/claim-quality.md`:466, `vol3/claim-quality.md`:541), and row 4 of the wall table
already carries an unanswered question routed to Grant, "One lattice cutoff or four?"
(`manuscript/ave-kb/common/wall-taxonomy.md`:59). *Mine:* the ruling answers the condition in the
negative for $\ell_{node}$. That the lightest closed defect has rest energy $m_ec^2$ does not need
a grain; the upper bounds do.

### 3.4 Thermal noise of the translation field — loses its coefficient

- `manuscript/ave-kb/vol1/dynamics/ch3-quantum-signal-dynamics/thermal-lattice-noise.md`:112: "The $u$ field is massless; its noise requires UV cutoff at $k_{\max} = \pi / \ell_{\text{node}}$:"
- `manuscript/ave-kb/vol1/claim-quality.md`:1588: "its thermal noise requires a UV cutoff at the lattice-Nyquist wavenumber $k_{\max} = \pi/\ell_{\text{node}}$"

*What the ruling does (mine):* the stated variance is proportional to the cutoff
(`manuscript/ave-kb/vol1/claim-quality.md`:1604 gives it as $k_BT/(2\pi G\ell_{node})$), so the
coefficient moves with whatever replaces $\ell_{node}$ as the cutoff.

### 3.5 The cosmological-constant mode count — loses its footing

- `manuscript/ave-kb/vol3/cosmology/ch05-dark-sector/cosmological-constant-closure.md`:60: "AVE's lattice cutoff $\ell_{\text{node}}$ ($\approx 386$ fm vs Planck $\sim 10^{-35}$ m) eliminates 22 orders of magnitude of modes."

### 3.6 The tube floor: why the electron's tube is one $\ell_{node}$ thick — keeps its number, loses its reason

- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/electron-unknot.md`:57: "Because the substrate possesses a discrete minimum pitch (Axiom 1), a topological flux tube cannot be infinitely thin."
- same file, :59: "The minimum discrete diameter of the flux tube is normalised to one fundamental lattice pitch ($d \equiv 1 l_{node}$)."
- `manuscript/vol_2_subatomic/chapters/01_topological_matter.tex`:146 and :148 (twins)
- `manuscript/ave-kb/vol2/claim-quality.md`:17: "it is the unique minimum-non-self-intersecting closed loop length on a discrete lattice of pitch $\ell_{node}$ when the flux-tube diameter is bounded by Axiom 1's hard-sphere exclusion"
- `manuscript/ave-kb/vol1/ch8-alpha-golden-torus.md`:46: "discrete K4 substrate cannot resolve transverse-cross-section structure below the lattice pitch"
- `manuscript/vol_1_foundations/chapters/08_alpha_golden_torus.tex`:33: "because the substrate possesses a discrete minimum pitch"
- same file, :38: "The absolute minimum physical width of a propagating flux tube is exactly one fundamental lattice pitch."
- same file, :53: "modes of wavelength $< 2\ell_{node}$ are unresolvable"
- `docs/framing_and_presentation.md`:111: "Discrete grid core thickness $d = \ell_{\text{node}} = 1$ (Nyquist cutoff, Axiom 1)"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/theorem-3-1-q-factor.md`:100: "Nyquist cutoff $k_{\max} = \pi / \ell_{\text{node}}$"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/op21-multi-mode-mode-counting.md`:48: "Step 1: Ax 1 Nyquist cell size as substrate-native cardinality unit"
- `manuscript/ave-kb/vol2/particle-physics/ch05-electroweak-mechanics/weak-coupling.md`:18: "$r_0 = l_{node}/(2\pi)$ is the flux tube UV cutoff (Axiom 1)"
- `manuscript/vol_2_subatomic/chapters/05_electroweak_gauge_theory.tex`:99 (twin)
- `manuscript/ave-kb/vol2/particle-physics/ch05-electroweak-mechanics/gauge-boson-masses.md`:73: "Because Axiom 1 bounds the physical diameter of a fundamental flux tube to $d \equiv 1 l_{node}$ (the hard-sphere exclusion limit)"
- `manuscript/ave-kb/vol2/particle-physics/ch02-baryon-sector/thermal-softening.md`:72: "the hard-sphere exclusion principle dictates that orthogonal tubes cannot collide at a distance closer than $1.0 l_{node}$."
- `manuscript/vol_2_subatomic/chapters/02_baryon_sector.tex`:170 (twin)
- `manuscript/ave-kb/vol2/particle-physics/ch02-baryon-sector/neutron-identification.md`:36: "Ax1 (flux tubes cannot shrink below $\ell_{node}$"
- `manuscript/ave-kb/vol3/gravity/ch01-gravity-yield/leaky-cavity-decay.md`:16: "Because Axiom 1 bounds the physical tube diameter at $1 \ell_{node}$, the continuous closed loop must span $2\pi$ fundamental lattice nodes."
- `manuscript/ave-kb/vol3/gravity/ch01-gravity-yield/kinetic-yield-threshold.md`:26 and `manuscript/ave-kb/vol1/dynamics/ch4-continuum-electrodynamics/mond-hoop-stress.md`:85 (same sentence)

*What the ruling does (mine):* every number here ($d = \ell_{node}$, ropelength $2\pi$, the mode
counts built on them) can stand as a statement about the electron. What goes is the reason given
for it: "the lattice cannot make a thinner tube". Without that reason $d = \ell_{node}$ is a
property of the electron that is stated, not forced. This family is also where the open
tube-geometry fork lives (`manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/common-mode-twist-ledger.md`:334,
routed to Grant), so the two rulings should be taken together.

### 3.7 The lattice-floor answer to Derrick's theorem — loses its footing

- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/relativistic-inductor-newtonian-limit.md`:58: "the soliton cannot shrink to a point because the lattice provides a hard length-scale floor. Derrick's continuum-scaling argument does not apply."
- `manuscript/ave-kb/vol4/claim-quality.md`:1574: "Three independent Derrick-bypass mechanisms (lattice floor / Faddeev-Skyrme / bilateral chiral)."
- `manuscript/vol_2_subatomic/chapters/03_neutrino_sector.tex`:37: "Axiom 1 (the hard-sphere exclusion limit of $1 l_{node}$) provides a rigid physical geometric floor."

*What the ruling does (mine):* the first of the three listed mechanisms goes. The leaf lists two
others; whether they carry the stability on their own is not something this sweep checked.

### 3.8 Genesis packing — keeps its number

- `manuscript/ave-kb/vol2/appendices/app-d-computational-graph/graph-architecture.md`:14: "By enforcing an exclusion radius of $r_{min} = l_{node}$ during genesis, the lattice settles into a packing fraction of $\approx 0.17$--$0.18$"
- `manuscript/ave-kb/vol2/claim-quality.md`:1034: "Poisson-Disk hard-sphere sampling with exclusion radius $r_{min} = \ell_{node}$ converges to packing fraction $\approx 0.17$–$0.18$"
- `manuscript/ave-kb/common/appendices-overview.md`:117, `manuscript/vol_0_engineering_compendium/chapters/03_computational_graph.tex`:33 and `manuscript/backmatter/01_appendices.tex`:159 (twins)

*What the ruling does (mine):* a packing fraction does not depend on the size of the excluded
radius, so 0.17 to 0.18 holds for any pitch. Only the identification $r_{min} = \ell_{node}$
changes.

### 3.9 The proton and the nucleus "inside one node" or "spanning nodes" — both readings lose their grid

- `manuscript/vol_2_subatomic/chapters/02_baryon_sector.tex`:41: "The $6^3_2$ Borromean knot spans multiple fundamental nodes."
- `manuscript/ave-kb/vol2/particle-physics/ch02-baryon-sector/proton-identification.md`:154: "a sub-node vs multi-node framing mismatch underneath a shared numerical target."
- `manuscript/ave-kb/vol6/framework/computational-mass-defect/semiconductor-nuclear-analysis.md`:151: "the entire geometry exists deep inside a single macroscopic lattice node ($l_{node} \approx 386$ fm)."
- `manuscript/vol_6_periodic_table/chapters/01_computational.tex`:422 (twin)

*What the ruling does (mine):* the corpus already records these two readings as incompatible and
the question is already Grant's (`_orchestration/open-items/2026-06-08-proton-node-span.md`). With
no node grid at 386 fm there is nothing for the proton to span or to sit inside, so the open item
changes shape: the proton's charge radius is 1/459 of $\ell_{node}$, and that is a statement about
two particles.

### 3.10 Axiom 2: the Burgers vector "is the lattice pitch" — keeps its number

- `manuscript/common_equations/eq_axiom_2.tex`:13: "The Burgers vector of this dislocation IS the lattice pitch $\ell_{node}$"
- `manuscript/common_equations/eq_axiom_2.tex`:21: "dislocation Burgers vectors must respect the K4 lattice (Axiom 1), so charge is quantized in integer multiples of $e$."
- `manuscript/ave-kb/vol1/axioms-and-lattice/ch1-fundamental-axioms/axiom-definitions.md`:21 and `LIVING_REFERENCE.md`:73 (same sentence as :13)

*What the ruling does (mine):* $\xi_{topo} = e/\ell_{node}$ keeps its value. The argument on :21
is the one to look at: it gets charge quantization from the Burgers vector being a lattice
translation. If $\ell_{node}$ is the electron's length and not a lattice translation, that
argument needs a different length or a different reason. *Needs Grant.*

### 3.11 The "below one lattice pitch" regime boundary in the electrostatic result

- `README.md`:21: "whether the continuum law is the right accounting below one lattice pitch"
- `README.md`:288: "whether the continuum law is the right accounting below one lattice pitch (`ℓ_node = 386 fm`)."

*What the ruling does (mine):* the exclusion itself is stated to be robust to this boundary
(`README.md`:288, "The static exclusion is robust to this"). The open qualifier is framed on a
boundary at one lattice pitch; under the ruling that boundary is the electron's length, and the
qualifier needs restating in those terms or retiring.

### 3.12 Per-cell quantities

- `src/ave/core/constants.py`:321 and :322: `L_CELL` and `C_CELL`, commented "(= μ₀·ℓ_node)" and "(= ε₀·ℓ_node)"
- `src/ave/core/constants.py`:519: "# When B² / (2μ₀) = m_e c² / ℓ³ (energy density = rest energy per cell),"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/z0-derivation.md`:65: "This value represents the absolute force-per-velocity ratio of a single lattice node."

*What the ruling does (mine):* the values are unchanged. "Per cell" and "per node" stop meaning
"per vacuum voxel" and mean "per block one electron-length across". Any argument that then counts
such cells as independent units (the per-cell energy cap in the companion note, §2.2 strand 4, is
one) inherits the open grain question.

---

## 4. Lines already on the ruling's side

- `manuscript/ave-kb/vol1/axioms-and-lattice/ch2-macroscopic-moduli/continuous-springs-reframing.md`:52: "$\ell_{\text{node}}$ is a sampling scale, not a fundamental graininess" (Grant, 2026-05-15; see §1.4 for the half of the leaf that does not agree).
- `manuscript/ave-kb/common/boundary-observables-m-q-j.md`:100: "Interior eigenmodes are not lattice-Nyquist-constrained."
- `manuscript/ave-kb/common/claim-quality.md`:714: "Applies specifically to structure interior to a Γ=−1 boundary; modes that do propagate through the K4 lattice remain Nyquist-constrained."
- `manuscript/ave-kb/common/form-deriving-value-importing.md`:89: "`ℓ_node ≡ ℏ/(m_e c)` is an Axiom-1 calibration identity — an input by construction, not a value the substrate is asked to select"
- `manuscript/ave-kb/common/mathematical-closure.md`:166: "Layer 8 proposes that Nyquist resolution of \"the smallest stable soliton\" fixes ℓ_node independently of m_e." (This route is recorded as closed in a dated research record, `research/2026-08-14_electron-identity-checkpoint1-walk_RECORD.md`:37, which also says "$\ell_{\mathrm{node}}$ as spatial cutoff is a posit". Line :166 still shows the proposal as open.)

**A correction to the companion note.** Its §2.6 said no corpus rebuttal to the fast-electron
test was found, and did not cite the interior exemption above (claim `clm-sjjvhf`, Grant
2026-05-14, confidence 0.60). I missed it. It is the closest thing in the corpus to a defence, so
here is what it does and does not cover (mine):

- It covers structure *inside* a resting electron's wall. The corpus's own example is an interior
  wavenumber of $6.36/\ell_{node}$, past the measured edge of $4.44/\ell_{node}$. So the corpus
  already allows detail finer than $\ell_{node}$ inside the electron. That agrees with the ruling.
- It does not cover the electron moving. Its scope line (`manuscript/ave-kb/common/claim-quality.md`:714)
  keeps the Nyquist edge for anything that propagates through the lattice, and an electron
  crossing from cell to cell is that. The lines in §2.1 say the same thing from the other side.
- So the companion's verdict is unchanged, and its §2.6 now carries a dated addendum citing the
  exemption.

---

## 5. Naming only

These use $\ell_{node}$ as a length and call it the lattice pitch, node pitch or node size in
passing. No value changes under the ruling. Counts at `73e324b5ab`, same scope as the sweep:

| What | Count |
|---|---|
| Lines with "lattice pitch" or "node pitch" | 169 lines in 108 files |
| Lines with "Nyquist" | 540 lines in 135 files (75 of them in `src/`, mostly solver variable names) |
| Lines with "Brillouin", "zone edge" or $k_{max} = \pi/\ell$ | 290 lines in 84 files |
| `L_NODE` in `src/ave/` | 127 lines in 29 files |
| KB and manuscript files that use the symbol $\ell_{node}$ | 360 files |

Most of the Nyquist and Brillouin lines are either the families already listed in §1 to §3, or the
band-structure work on the srs net (`manuscript/ave-kb/vol1/operators-and-regimes/ch6-universal-operators/srs-band-structure.md`,
`manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/k4-bloch-dispersion-quartic.md`).
The band-structure mathematics is correct for a net of whatever pitch; what the ruling changes is
the claim that the pitch of the physical net is $\ell_{node}$.

---

## 6. Engines

The lattice engines step on a grid whose spacing is one $\ell_{node}$ in native units
(`src/ave/core/k4_tlm.py`:126, `dx=1.0`; `src/ave/topological/cosserat_field_3d.py`:12,
"ell_node = 1"). Nothing in the ruling changes a line of engine code or any engine output.

*Mine:* what changes is the status of the grid. Under the grain reading the grid *was* the vacuum,
so a result that depended on the grid spacing was physics. Under the ruling the grid is a
numerical mesh as wide as the object it is meant to resolve, so a result that depends on the grid
spacing is a mesh artefact until shown otherwise. The grid-refinement run in the companion note
(§4.4) is the direct check. It is held and was not run.

---

## 7. For Grant

In order of how much else depends on each:

1. **Axiom 1's wording** (§1.1) and the locked register meaning of *node*
   (`manuscript/ave-kb/common/vocabulary-register.md`:115). Everything in §1 follows from these
   two.
2. **The matter zone-edge prediction** (§2). Retire it, or name a carrier it still applies to.
   This one is a Rule 10 conflict independent of wording.
3. **Which results in §3 are re-stated as conditional on a grain that is not established** (3.1,
   3.3, 3.4, 3.5, 3.7) and which are re-footed on the electron's size (3.2, 3.6, 3.8, 3.12). 3.9,
   3.10 and 3.11 each need their own sentence from him.
4. Still open from the companion note and unchanged by this list: grain or no grain; the
   tube-geometry fork; GO or no-GO on the grid-refinement run.

No edit, PR or run follows from this list without his word.
