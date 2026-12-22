# The topo-kinematic isomorphism (Axiom 2) and scale on the contact-pattern medium: a check of two questions from Grant

Status: hypothesis note. Everything in it is my reading and my arithmetic, not a ruling of Grant's.
Branch `analysis/voxel-pitch-kill-tests`, written 2026-12-22. New note only; no file on main is edited.
Nothing was computed beyond arithmetic with the constants; nothing was stepped in time and no engine code was used.

Read with: `research/2026-12-22_grain-sized-locks-and-the-missing-second-length_note.md` (the scale question this follows),
`research/2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md` (which count is the charge) and
`research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md`.

## 0. One screen

- The TKI is Axiom 2: charge is a slip of the lattice, one charge e for a slip of one ℓ_node, with the conversion constant ξ = e/ℓ_node. From it comes the six-row table that turns mechanical quantities into electrical ones. The corpus ratified it as an identity by translation, not a derivation, and only for patterns that are wide compared with the grain.
- **It has no length of its own.** The length in ξ cancels out of every electrical number. An object of any size ℓ with charge e and rest energy ħc/ℓ translates to a length ℓ of line with 4,108.24 Ω (ħ/e²), inductance 1.370e-5 H/m and capacitance 8.119e-13 F/m. So the dictionary cannot tell the grain from the electron's length, and it cannot supply the missing second length.
- **What it does say about scale is a statement of level.** The electron and a grain-sized lock have the same impedance. At the grain bound of 5e-28 m the electron sits at 1.3e-15 of the grain's full scale in both voltage and current.
- **Its one pure number is 10.9**, the ratio of 4,108 Ω to the vacuum's 376.73 Ω, which is 1/(4πα). The whole-turns step found the same number on this branch as the medium's own unit of action, 10.9 ħ. The two agree. Both are α under another name.
- **Is it valid here? Yes, laid one way and not the other.** Laid on the contact angle (the angle is the displacement), the TKI makes the charge the count in the cells. That was this branch's first reading and the whole-turns step ruled it out. Laid on the whole number (the whole number is the slip, the angle is its partner), the TKI holds row for row on the reading that survived, with the charge the count on the spheres. It then also supplies what the whole-turns step said was required and left as a debt: a contact angle that reverses with time.
- The locks found so far are one grain wide, which is outside the range the TKI was ratified for. A wide pattern, if one is found, is inside it.
- Scale work worth doing, in order: what kind of law gives a ratio of 1e15; which α the medium's number means; the level table in §3.

## 1. The questions

Grant, in the project's main discussion, 2026-12-22 14:08Z:

> Anything we should analyze scale wise? And what does the TKI tell us? Is that valid to use here?

and, a moment later, to say which TKI he meant:

> TKI from Ave axioms

These are questions. Nothing here is a ruling and nothing here was approved by him.

## 2. What the corpus holds

At main `73e324b5ab`. Quotes checked against their lines.

- `manuscript/ave-kb/vol1/axioms-and-lattice/ch1-fundamental-axioms/axiom-definitions.md`:21: "The Burgers vector of the dislocation is the lattice pitch $\ell_{node}$"
- `manuscript/common_equations/eq_axiom_2.tex`:13: "The Burgers vector of this dislocation IS the lattice pitch $\ell_{node}$"
- `src/ave/core/constants.py`:356: "XI_TOPO: float = e_charge / L_NODE"
- `manuscript/ave-kb/common/translation-tables/translation-circuit.md`:19: "| Charge $Q$ | Displacement $x$ | $Q = \xi\, x$ |"
- same file:22: "| Inductance $L$ | Mass $m$ | $L = \xi^{-2} m$ |"
- same file:23: "| Capacitance $C$ | Compliance $\kappa$ | $C = \xi^{2} \kappa$ |"
- `manuscript/ave-kb/vol1/axioms-and-lattice/ch2-macroscopic-moduli/topo-kinematic-isomorphism.md`:20: "| $\mu_0$ | H/m | Linear density $\rho_L$ | $\xi_{topo}^{-2}$ kg/m |"
- `manuscript/ave-kb/vol1/axioms-and-lattice/ch1-fundamental-axioms/axiom-definitions.md`:16: "three **translational** (capacitive coupling $\varepsilon_0$, identified with the electric field) and three **microrotational** (inductive coupling $\mu_0$, identified with the magnetic field)"
- `manuscript/ave-kb/common/vocabulary-register.md`:441: "co-equality of the mechanical and electrical descriptions BELOW the band edge" / "identity-by-translation, NOT emerges-from / NOT a derivation"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/z0-derivation.md`:40: "The lattice pitch cancels identically."
- `_orchestration/2026-06-23_engine-derived-vs-constrained-ledger.md`:77: "**VALUE imported**: ξ_topo = e·m_e·c/ℏ via ℓ_node = ℏ/(m_e c)"

In words. Axiom 2 is postulated, not derived. Its table pairs displacement with charge, velocity with current, force with voltage, mass with inductance and compliance with capacitance. So strain energy is on the electric side and energy of motion is on the magnetic side, which is also how Axiom 1 sorts a node's six freedoms. The register entry that Grant ratified on 2026-07-21 holds the table to be exact below the band edge, that is for long waves, and keeps a ceiling on it: it is a translation and derives no mechanism. The corpus's own ledger records that the value of ξ is put in through e and m_e. The corpus's own derivation of the vacuum's impedance says the pitch cancels.

## 3. What the dictionary says about scale

### 3.1 The length cancels

Take any object of size ℓ with charge e, and give it the rest energy ħc/ℓ and the frequency c/ℓ that go with that size. Use the dictionary with ξ = e/ℓ:

- inductance L = m/ξ² = ħℓ/(c e²),
- capacitance C = 1/(Lω²) = e²ℓ/(ħc),
- impedance √(L/C) = ħ/e² = 4,108.24 Ω,
- per unit length: L/ℓ = ħ/(e²c) = 1.370e-5 H/m and C/ℓ = e²/(ħc) = 8.119e-13 F/m, and 1/√(L′C′) = c.

The size ℓ appears only as the length of the line. The impedance and the constants per metre do not know it. For the electron, ℓ = ℓ_node gives L = 5.292e-18 H and C = 3.135e-25 F. For any other size the same line is simply cut to another length.

Against the vacuum's own line (μ₀ = 1.257e-6 H/m, ε₀ = 8.854e-12 F/m, 376.73 Ω): the inductance per metre is higher by 10.905 and the capacitance per metre lower by the same factor. That factor is 1/(4πα). The corpus's row for μ₀ gives the same number from the other side: the vacuum's linear density is μ₀ξ² = 2.163e-19 kg/m, which is 4πα = 0.0917 of m_e/ℓ_node.

So the TKI is free of scale. It holds for a pattern of any size, and for that reason it cannot say what the size is. The length ℓ_node enters the corpus through ξ, and ξ is put in.

### 3.2 The same impedance, a different level

With the same rule applied at the grain (one charge for a slip of one grain d, rest energy ħc/d), at the grain bound d = 5e-28 m:

| Quantity | Electron, ℓ_node = 3.862e-13 m | Grain-sized lock, d = 5e-28 m | Electron over grain |
|---|---|---|---|
| Voltage, rest energy over e | 5.110e5 V | 3.95e20 V | 1.3e-15 |
| Current, e·c over the length | 124.4 A | 9.6e16 A | 1.3e-15 |
| Impedance, voltage over current | 4,108 Ω | 4,108 Ω | 1 |
| Power, voltage times current | 6.36e7 W | 3.8e37 W | 1.7e-30 |
| Rest energy | 0.511 MeV | 3.9e11 GeV | 1.3e-15 |

In the language of circuits there is no mismatch of impedance between the electron and the grain. There is a mismatch of level, of fifteen orders in voltage and in current. This is the same finding as in the grain-sized-locks note, now in the dictionary's own units: the electron is a small signal on the grain's scale, and every lock found so far is a full-scale one.

Applying the rule at the grain is my reading. The axiom as written has one length only.

### 3.3 The one pure number, and the same number on this branch

On this branch a contact carries an angle a with energy of motion (ρ/2)ȧ² and ring energy with stiffness κ. With the angle read as flux, Φ = (ħ/e)·a, a contact is a capacitance ρ(e/ħ)² and an inductance (ħ/e)²/κ, so its impedance is

(ħ/e²) · ħ/√(κρ) = (ħ/e²) · g².

The whole-turns step found g² = 4πα when the count on the spheres is the electron's charge. So the contact's impedance is the vacuum's 376.73 Ω, and the ratio of ħ/e² to it is √(κρ)/ħ = 10.905, the medium's own unit of action in units of ħ. The TKI's 10.9 and the branch's 10.9 are one number. Neither derives it. Item 7 of the program (α as a ratio) is still a relabelling.

### 3.4 Where the length comes in

The axiom says the slip that makes one charge is one lattice pitch. Grant ruled on 2026-12-21 that ℓ_node is the electron's own length and not the grain. With a grain of 5e-28 m or less, a slip of one ℓ_node is at least 7.7e14 grains long. So in the axiom's own terms the electron is not a one-grain defect. That restates the missing second length; it does not fill it. And by §3.1, no electrical number changes if the slip is taken as one grain instead. The axiom's line on the slip is already on the list of lines the ℓ_node ruling touches (`research/2026-12-21_voxel-pitch-ruling-site-map_note.md`, among those that need Grant's own sentence).

## 4. Is it valid on this branch's medium?

### 4.1 As a translation

Yes. Any linear mechanical system can be read as a circuit, in two ways that are mirror images of each other (force as voltage, or velocity as voltage). A translation adds no physics, which is the ceiling the corpus itself keeps on the TKI.

### 4.2 Its ratified range

The TKI was ratified for long waves, below the band edge. The locks found on this branch are one grain wide and full scale, which is at the band edge and outside that range. A wide pattern, 7.7e14 grains or more across, would be deep inside it. So the TKI can be used for the electron if the electron is a wide pattern, and it should not be leaned on for the grain-sized locks.

### 4.3 Which quantity is the displacement

This is the part that matters. The medium has two partner quantities on each contact: the angle a and the whole number p/ħ that the quantum rule (assumption Q, mine) gives its partner. The TKI's first row says charge is a displacement. It can be laid on either.

| | Laid on the angle | Laid on the whole number |
|---|---|---|
| The displacement is | the contact angle a | the whole number: a slip in whole steps |
| Strain energy (electric side) | the ring energy, κ | (ħ²/2ρ) times the slip squared |
| Energy of motion (magnetic side) | (ρ/2)ȧ² | the ring energy, κ |
| The charge is | the count in the cells | the count on the spheres |
| Capacitance of a contact, C = ξ² × compliance | e²/(4π²κ) | ρ(e/ħ)², as in §3.3 |
| Inductance of a contact, L = mass/ξ² | 4π²ρ/e² | (ħ/e)²/κ, as in §3.3 |
| For the contact to show the vacuum's 376.73 Ω, g² = ħ/√(κρ) must be | π/α = 430.5 | 4πα = 0.0917 |
| Free light at that value | no (whole-turns step, test H3) | yes (test H4) |
| Under time reversal the charge is | unchanged, as it should be | unchanged only if the angle reverses with time |

Laid on the angle, this is the first reading tried on this branch ("charge passes only with the angle": whole turns per cell, Coulomb's law). Once the quantum rule went in, the whole-turns step ruled it out as the electron's charge: at 1/137 the ring sum swings by 3.13 turns at rest and no light is free.

Laid on the whole number, the six rows hold exactly on the reading that survived. With a step of any length s and ξ = e/s, the slip is x = s·p/ħ, its spring has stiffness ħ²/(ρs²), and the dictionary gives C = ξ²/k = ρ(e/ħ)². The partner of the slip has "mass" ħ²/(κs²), and the dictionary gives L = (ħ/e)²/κ. Both are the values of §3.3, and the step s cancels, as in §3.1.

For the first column the displacement is x = s·a/2π, one charge for one whole turn, which gives the two entries shown. The two columns are the same medium described from its two sides, and the two values of g² multiply to 4π². The dictionary does not choose between them. The test of free light at 1/137 does.

It also closes a gap. The whole-turns result (its §7) found that the count on the spheres is electric in character only if the contact angle reverses with time, and left "what the contact number is" as a debt, with two examples of an angle that reverses with time. The TKI names a third, in the axiom's own terms: **the partner of a slip that comes in whole steps.** A slip is a displacement and does not reverse with time. Its partner does. And the partner of a quantity that takes whole values is an angle. So "the whole number is the slip" gives both properties the debt asked for.

This is a relabelling. It changes no number on this branch. What it changes is what the contact carries: a slip in whole steps, with the angle as its partner, instead of a turn angle with a whole-number partner. It fits the requirement found in derivation 3, that a contact has to re-seat by fixed steps, and it is close to Grant's "I e one full turn of the gear". It still rests on the quantum rule: without it a slip has no whole steps and its partner is not an angle.

It is my reading and Grant's to rule on. It does not touch Axiom 2; it says which of the medium's two quantities Axiom 2's displacement is.

## 5. Scale work worth doing, in order

1. **What kind of law gives 1e15.** The electron's length is at least 7.7e14 grains and its rest energy at most 1.3e-15 of the grain's. Numbers near one do not give that. The standard ways are an exponential of the inverse of a coupling, as in tunnelling, in superconductors and in the strong force, or a high power of a small number. The exponent needed is at least 34.3 (51.5 if the grain is the Planck length). The first power of α that is small enough is the seventh (1.10e-15). The medium's own exponents found so far are far from that: 7.03 for a cell unit passing between cells and 0.0015 in the hop. The paper step would be to list every exponent this medium has and, for each, the grain size it would imply for the electron's mass, and test that against the bounds. A caution on number hunting: 1/(4α) is 34.26 and the exponent needed at the bound is 34.28, and that agreement carries no weight, because 5e-28 m is a rounded upper limit on the grain and not a measurement of it.
2. **Which α the medium's number means.** The measured α is 1/137.036 at the electron's length and 1/127.955 at the Z mass (2.2e-18 m), and it keeps rising towards the grain. The medium's g² is set at the grain, so it is not 4π/137 there, and the numbers of the whole-turns step shift by seven per cent or more. The sphere-angle step already holds the medium's own share of this: with the spheres' angles spread, virtual hops raise ρ, which screens the charge. Worth doing before item 7 is tried again.
3. **The level table** of §3.2 for every quantity on the branch, in the dictionary's units, so that each result can be read as a fraction of full scale.

## 6. What is asked of Grant

1. On this medium, is the whole number the slip, with the angle as its partner (§4.3)? That would lay Axiom 2 on the surviving reading and settle the time-reversal debt by an assumption about the slip.
2. Whether to do item 1 of §5 as a paper step after the spin step.

## 7. Checks

- Arithmetic with CODATA 2022 constants: ξ = 4.1490e-7 C/m; ħ/e² = 4,108.236 Ω; the vacuum's impedance 376.730 Ω; ratio 10.90498 = 1/(4πα); V = 510,998.95 V; I = 124.384 A; μ₀ξ² = 2.1632e-19 kg/m; m_e/ℓ_node = 2.3590e-18 kg/m; ℓ_node over 5e-28 m = 7.723e14, natural logarithm 34.280; ℓ_node over the Planck length = 2.389e22, natural logarithm 51.528; α⁷ = 1.10e-15.
- The value of α at the Z mass, 1/127.955 ± 0.010, is from the Particle Data Group's 2019 review of the electroweak model, retrieved 2026-12-22.
- The branch numbers used (g² = 4πα, √(κρ) = ħ/4πα, the swing of 3.13 turns, the exponent 7.03, the hop factor) are from the two result notes named at the top.
- An earlier short answer of mine said only that the TKI's first row is the reading this branch tried and lost. §4.3 corrects that: it is so when the dictionary is laid on the angle, and not when it is laid on the whole number.
