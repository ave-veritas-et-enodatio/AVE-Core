# Are $\{m_e, \alpha, G\}$ physically justified, and are they the minimum set? — AUDIT NOTE

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper audit, walk-level. No driver, no engine run, no KB or manuscript edit, no
claim minted, no status changed. Nothing here is frozen.

**Commissioned by:** Grant, 2026-12-21 (spoken, taken down by speech recognition): *"We need the
bare minimum set of characterizations that the vacuum is a material. There's no material we have
that was made that perfectly subsumes its intrinsic characteristics. You always have to
characterize why would the vacuum of space be any different if it was a material. Therefore, look
at what our calibration constants are. See for yourself if you agree that they're physically
justified. And if they're the minimum set of calibrations needed."*

And, typed the same day, on Planck's constant: *"What about energy transfer? Or minimum energy to
create a free strain pattern? That feels plank constant ish"*, then *"I e one full turn of the
gear"* (§5).

**Labels.** *Corpus*: a quote with path and line, read at `73e324b5ab`. *Measured*: an outside
measurement, source in §10. *Standard*: a textbook result of electrical or mechanical
engineering or of physics, stated without proof. *Mine*: arithmetic or argument made in this
note, un-audited.

---

## 0. Verdict, one screen

1. **Justified: yes, all three, as the measured numbers of a vacuum with electromagnetism and
   gravity.** Any physical model needs one measured scale, because pure numbers cannot produce a
   quantity with units. $m_e$ is that scale. $\alpha$ and $G$ are then two pure numbers,
   $\alpha = 1/137.036$ and $\alpha_G = Gm_e^2/\hbar c = 1.75\times10^{-45}$. Neither has an
   accepted derivation anywhere in physics, and the corpus's own ledger says its attempts at
   both did not close (§1). Calling them characterizations is the honest position.
2. **Minimum: yes for the count of measured continuous numbers, with four qualifications.**
   - **(a) Structure is characterized too.** A real material is specified by its measured
     numbers AND its measured structure (crystal type, which responses it has, the shape of its
     stress–strain law). The corpus fixes about a dozen such choices by posit or import (§6.3).
     Grant's own argument, that no material subsumes its own characteristics, applies to these
     as much as to the three numbers. They belong in the count as a second list.
   - **(b) The code uses more measured numbers than three.** The neutron mass is taken from
     measurement and fed into nuclear mass predictions; the corpus says in the code that it has
     no derivation for it. The measured proton mass and tabulated atomic masses are also used as
     inputs in places (§6.1).
   - **(c) A ratified coupling has no value yet.** The source law's coupling area
     $\mathcal{A}_g$ is in the framework, has units, and is unvalued. The corpus says the count
     stays at three "by RULING". In materials terms that is a fourth constant waiting to be
     measured (§4.4).
   - **(d) Today's ruling changes what $m_e$ characterizes.** With $\ell_{node}$ now the
     electron's own length and not the vacuum's grain, $m_e$ is a property of a pattern, not
     directly of the material. Calibrating a material by its lowest resonance is normal
     practice, but the material constant behind it (an intrinsic length or stiffness that makes
     the pattern that size) is now unnamed. And if a finer grain exists, its pitch is a fourth
     number unless it is derived (§4.3).
3. **$\hbar$ adds no number but is not free.** Because $e^2 Z_0 = 2\alpha h$ exactly, $h$ and
   $\alpha$ are one measured number, not two. Grant's "one full turn of the gear" is the standard
   meaning of $h$ (the action of one full cycle). What a classical material does not supply by
   itself is the fact that the same $h$ holds for every kind of excitation. The corpus uses
   $\hbar$ as given and does not derive it (§5).
4. **For the muon criterion:** the mass ratio can depend only on $\alpha$, $\alpha_G$, and pure
   numbers from the model's structure. Every structural choice is therefore part of the input
   and has to be frozen first (§7; charter T2 to T4).

On the answer given to Grant in conversation before this audit (one scale plus two pure numbers
given $\hbar$ and $c$; minimal unless geometry derives one; hidden extras are $\hbar$ and the
structural choices): I checked it independently and agree with it. Qualifications (b), (c) and
(d) are additions it did not have.

## 1. What the corpus says

The ruling on the set:

- `_orchestration/docket-entries/2026-08-14-electron-identity-calibration-inputs.md`:10: "calibration inputs, and the minimum set. This program will not derive them."
- `manuscript/ave-kb/common/interlock-register.md`:12: "expected-independent-count: 3"

The status of each value, from the corpus's own form-versus-value ledger:

- `manuscript/ave-kb/common/form-deriving-value-importing.md`:85: "every named lift-route closed-negative"
- `manuscript/ave-kb/common/form-deriving-value-importing.md`:86: "back-solved from CODATA G, circular not forward"
- `manuscript/ave-kb/common/form-deriving-value-importing.md`:89: "an input *by construction*, not a value the substrate is asked to select"
- `manuscript/common_equations/eq_calibration_constants.tex`:62: "NOT a first-principles derivation and NOT a zero-parameter closure"

So the corpus and this audit agree on the status of the three: $m_e$ is definitional, $\alpha$
is measured (its closed form is carried as an echo, not a derivation), and $G$ is measured (its
formula contains a number solved backwards from $G$ itself).

## 2. How engineering counts the constants of a material

*Standard.* A material is characterized by measuring its responses. The number of constants
equals the number of independent responses it has.

| Medium | Constants | What they give |
|---|---|---|
| Lossless transmission line | $L'$, $C'$ | one speed, one impedance |
| Lossless isotropic dielectric | $\varepsilon$, $\mu$ | one speed, one impedance |
| Isotropic elastic solid | density, bulk modulus, shear modulus | two speeds, impedances |
| Cubic crystal | density, $C_{11}$, $C_{12}$, $C_{44}$ | direction-dependent speeds |
| Isotropic Cosserat (micropolar) solid | density, micro-inertia, six elastic constants | four wave branches, an intrinsic length |

Two points follow.

First, the list of constants depends on which responses the material HAS. That list is itself
found by measurement: the crystal structure by diffraction, the form of the stress–strain law by
loading tests. Structure is characterized, not derived.

Second, the corpus's medium is a chiral Cosserat crystal with a saturation law. Left
unconstrained it would need the bottom row's eight numbers and more. The corpus brings that down
by fixing ratios:

- `src/ave/topological/cosserat_field_3d.py`:12: "Moduli pinning (natural units, ell_node = 1): G = G_c = gamma = rho_vac = 1."
- `manuscript/ave-kb/common/form-deriving-value-importing.md`:87: "the GR trace-reversal identity, not crystalline-forced nor constitutively-forced"

Each fixed ratio stands in for a measurement. That is legitimate when the ratio is derived, and
it is a posit when it is not. "Three" is therefore the count of measured numbers after about a
dozen ratios and choices have been fixed by other means (§6.3).

## 3. Is each of the three physically justified?

**$m_e$: yes, as the scale; with a footnote from today's ruling.** *Standard:* one quantity with
units must be measured. $m_e$ is a good choice: it is the lightest charged particle's mass,
known to 3 parts in $10^{10}$. Footnote (mine): the corpus calls it a hardware property through
$\ell_{node}$.

- `src/ave/core/constants.py`:158: "Input 1: The spatial cutoff (from which m_e is derived via the unknot)"

After the ruling, $\ell_{node}$ is the electron's size and not a spatial cutoff of the vacuum.
Calibrating a medium by its lowest resonance is ordinary practice (a quartz crystal is specified
by its resonant frequency). But then the medium must contain something that makes its lowest
charged pattern that size, and a scale-free continuum cannot: a continuum with only a stiffness
and a density has no length in it. The constant that $m_e$ actually measures is an intrinsic
length or frequency of the material (in a Cosserat solid, the ratio of rotation-gradient
stiffness to shear stiffness is such a length; *standard*). The corpus has not said which. This
is open, and it is the same open item as the third question in the site map's §7.

**$\alpha$: yes.** It is a pure number, so in principle geometry could supply it, and the corpus
tried; its own record is that every route closed negative (§1). In engineering terms $\alpha$ is
an impedance ratio (mine, exact):

$$\alpha = \frac{Z_0}{2R_K}, \qquad R_K = \frac{h}{e^2} = 25\,812.807\ \Omega,$$

the vacuum's wave impedance over twice the quantum of resistance. Since 2019 the SI fixes $h$ and
$e$ exactly, so a measurement of $Z_0$ (or $\mu_0$, or $\varepsilon_0$) IS a measurement of
$\alpha$. "$Z_0 = 376.73\ \Omega$" and "$\alpha = 1/137.036$" are one characterization stated
twice. One caution (measured, from memory): the value 1/137.036 is the long-distance value; at
short distances the measured coupling is larger. A hardware model owes that change too.

**$G$: yes, when gravity is in scope.** As a pure number it is $\alpha_G = 1.75\times10^{-45}$.
No accepted relation ties it to $\alpha$ and $m_e$. The corpus formula
$G = \hbar c/(7\xi m_e^2)$ is $\alpha_G = 1/(7\xi)$ with $\xi$ solved from $G$, so it restates
the measurement. In mechanical terms (mine): $c^4/G = 1.21\times10^{44}$ N is a force, and its
ratio to the corpus's string tension $T_{EM} = m_ec^2/\ell_{node} = 0.212$ N is exactly
$1/\alpha_G$. Gravity is weak because the medium's response to mass is stiffer than one
electron's own tension by 45 orders of magnitude. That is a restatement, not an explanation.

## 4. Is three the minimum?

### 4.1 It depends on the scope

*Standard.* For one charged particle with electromagnetism and gravity, known physics needs
exactly $m_e$, $\alpha$ and $G$, with $\hbar$ and $c$ as conversion factors. Nothing smaller is
possible unless $\alpha$ or $\alpha_G$ is derived. On that scope three is the minimum, and I
agree with the ruling.

For the scope the corpus claims (leptons, baryons, the weak bosons, nuclei, cosmology), the
Standard Model needs about nineteen measured numbers, more with neutrino masses (from memory).
The corpus's claim is that structure supplies the rest. Whether that is true is not a counting
question. It is the research program. Its present status, row by row, is in the corpus's own
ledger, and for the leptons it is "asserted" and "identified rather than derived" (charter §3).
So "minimum set" is true of the inputs and unproven of the outputs.

### 4.2 The pure-number content (mine)

Fix units with $\hbar$, $c$ and $m_e$. What is left of the three is two pure numbers:

| Number | Value | Meaning |
|---|---|---|
| $\alpha$ | $7.297\times10^{-3}$ | vacuum impedance over twice the resistance quantum |
| $\alpha_G$ | $1.752\times10^{-45}$ | gravitational coupling of two electrons over $\hbar c$ |

Every dimensionless prediction of the framework is then a function of these two and of numbers
fixed by structure. One consequence: the Planck length is $\ell_{node}\sqrt{\alpha_G} =
1.6\times10^{-35}$ m and costs no new input.

### 4.3 What the 2026-12-21 ruling does to the count

The ruling: $\ell_{node}$ is the electron's own length, not the vacuum's grain; whether a finer
grain exists is open. Three cases (mine):

| Case | Effect on the count |
|---|---|
| No grain (a continuum) | Count unchanged. Everything that leaned on a grain loses its footing (site map, tier 3) |
| A grain with a pitch derived from the three, for example the Planck length | Count unchanged. The pitch passes every bound on this branch |
| A grain with a pitch that is measured or chosen | Count becomes four |

The sphere program sits in this table. A sphere has a size. Either the model derives that size,
or it is a fourth characterization, or the size never enters any prediction (in which case the
spheres are not doing anything; charter T7).

### 4.4 The unvalued coupling

- `manuscript/ave-kb/common/axiom-register.md`:369: "(the BIAS-COUPLING AREA, [m²]; R50's re-read of R46's \"grade-coupling area\"), enters the framework"
- `manuscript/ave-kb/CLAUDE.md`:374: "The calibration count STAYS 3 — by RULING"
- `manuscript/ave-kb/CLAUDE.md`:372: "came back NOT SUPPORTED"

A coupling with units that has been ratified and has no value is, in any materials laboratory,
a property that has not been measured yet. The corpus is open about this. For the minimality
claim it means: three today by ruling, four if $\mathcal{A}_g$ turns out not to be derivable.

## 5. $\hbar$ and $c$: conversion factors, or characterizations?

### 5.1 The corpus's position

The corpus uses $\hbar$ as a given constant, sets it to 1 in its natural units, and names it once.
It has no row in the form-versus-value ledger.

- `src/ave/core/constants.py`:114: "HBAR: float = 1.054571817e-34"
- `src/ave/core/constants.py`:370: "ℏ = 1 (action unit = reduced Planck constant)"
- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/electron-identification.md`:95: "$\hbar$ (Ax1 action quantum)"
- `manuscript/ave-kb/common/translation-tables/translation-phase-space.md`:141: "(its `:95` — the only corpus site)" / "LABELING of it is un-bridged"

So the corpus does not claim to derive $\hbar$, and its own translation table records that the
step from its phasor area to the action cell is not bridged. This note does not supply a
derivation either.

### 5.2 Grant's "one full turn of the gear", in standard terms

*Standard.* Action has the units of energy times time, which are also the units of angular
momentum.

- $E = hf$ says: for one quantum, energy times the period of one cycle is $h$, at every
  frequency. $h$ is action per full cycle.
- For anything that turns, the action of one full turn at angular momentum $L$ is $2\pi L$.
  Setting that equal to $h$ gives $L = \hbar$. That is the old quantum rule $\oint p\,dq = nh$
  applied to a rotor.

So "one full turn of the gear" is the standard reading of $h$: $h$ belongs to one full turn, and
$\hbar$ is the angular momentum that goes with it. The electron's spin is $\hbar/2$, so one full
turn carries $h/2$ and it takes two full turns to make $h$. Measured (from memory): a spin-half
particle's state returns to itself after 720 degrees of rotation, not 360. That is a 2 to 1
ratio of the same kind as the "gear ratio" in the upload that started this work.

*Standard.* Classical mechanics already singles out the ratio $E/f$: for any oscillator whose
parameters change slowly, $E/f$ stays fixed (adiabatic invariance). So a classical medium gives
the FORM "energy stays proportional to frequency under slow change" for free. It does not give
a universal VALUE.

### 5.3 Minimum energy to create a free pattern

*Standard and measured.*

| Pattern | Minimum energy | Set by |
|---|---|---|
| A free wave at frequency $f$ | $hf$, with no floor, since $f$ can be as low as you like | $h$ |
| A free charged pattern | $2m_ec^2 = 1.022$ MeV, because charge is conserved and they are made in opposite pairs | $m_e$ |
| A free neutral pattern | below about 1 eV for a neutrino pair (from memory) | the neutrino masses |

So there is no universal minimum energy. What is universal is the action per cycle. The
intuition "Planck-constant-ish" is right about the wave row and about the form of the quantity,
and the charged-pattern threshold is a separate fact set by the electron mass.

### 5.4 Exact identities (mine; arithmetic in §10)

1. $e^2 Z_0 = 2\alpha h$. The vacuum's impedance times the square of one charge quantum is an
   action, and it is $2\alpha$ times $h$.
2. $R_K = h/e^2$ is the flux quantum $h/e$ divided by the charge quantum $e$. So
   $Z_0/R_K = 2\alpha$ reads: a vacuum wave that displaces one charge quantum carries flux
   $Z_0 e = 6.04\times10^{-17}$ Wb, which is $2\alpha = 1.46\%$ of a flux quantum.
3. A charge $e$ carried once around a flux $h/e$ turns its phase by one full turn (*standard*;
   the Aharonov–Bohm effect, measured, from memory). Combining with 2: one charge quantum
   against the vacuum's own wave turns the phase by $4\pi\alpha$ radians, which is 5.25 degrees.
   In gear language, and still only an identity: the wave gear and the charge gear are in the
   ratio $2\alpha$ to 1.
4. In the corpus's mechanical units, $\hbar = (T_{EM}/c)\,\ell_{node}^2$ exactly, where
   $T_{EM}/c = 7.07\times10^{-10}$ kg/s is the wave impedance of a string with tension $T_{EM}$
   and wave speed $c$. And $\xi_{topo}^2 Z_0 = 4\pi\alpha\,(T_{EM}/c)$ exactly. Both follow from
   the definitions of $\ell_{node}$, $T_{EM}$ and $\xi_{topo}$. $\hbar$ went into those
   definitions, so these are not derivations of it.
5. The corpus's packing fraction is
   - `src/ave/core/constants.py`:588: "p_c = V_node / ℓ_node³ = 2e²/(ε₀ℏc) ≡ 8πα"

   and $8\pi\alpha = (e/q_{zp})^2$ exactly, where $q_{zp} = \sqrt{\hbar/2Z_0} = 2.335\,e$ is the
   zero-point charge of any oscillator whose impedance is $Z_0$ (*standard* for the oscillator;
   the identification is mine). No mechanism is claimed.

### 5.5 Is $h$ an extra characterization of the vacuum?

Two different questions hide in this one.

**The number: no.** A medium with a wave impedance and a charge quantum has its own unit of
action, $e^2 Z_0$. The ratio of $h$ to it is $1/2\alpha$. Whichever of $h$ and $\alpha$ is taken
as measured, the other follows. So $h$ adds nothing to the count beyond $\alpha$.

The same holds in mechanical form (mine). A chain of rotors with torsional stiffness $\kappa$
and moment of inertia $I$ has a wave impedance $\sqrt{\kappa I}$ whose units are those of
action. The action that belongs to one full turn is $(2\pi)^2\sqrt{\kappa I}$ times a number of
order one. Note that it takes the inertia as well as the stiffness: stiffness times one turn
squared is an energy, and dividing by the natural frequency $\sqrt{\kappa/I}$ is what makes it
an action. "Derive $h$ as rotational stiffness times one topologically complete turn" then
becomes: is $h$ divided by that hardware action a pure number fixed by geometry? That is the
problem of deriving $\alpha$ under another name. The corpus's record on that problem is in §1:
every route closed negative.

**The fact: yes, it is an import, and a large one.** That action comes in units at all, and in
the SAME unit for every kind of excitation, is not a property of any classical medium
(*standard*). Measured physics has, for every particle, rest energy times Compton length over
$c$ equal to the same $\hbar$, and for light, energy times wavelength over $2\pi c$ equal to the
same $\hbar$. In a classical nonlinear medium a wave can carry any energy at a given frequency,
and different kinds of localized pattern have different products of energy and size. So
universality of $h$ is a structural requirement on the hardware, of the same weight as an axiom.
It is listed as open in the hardware note (group D). No mechanism is proposed here.

Stated as a count (mine): a classical hardware model has three constants with units, a speed, an
energy scale and a length scale. The quantum description has $c$, $m_e$ and $\hbar$. Same three.
$\hbar/c$ is the product of the energy scale and the length scale. What quantum mechanics adds is
the statement that this product is the same for everything.

**Kill test for any future derivation of $h$ from hardware.** The derived action must come out
equal for a free wave at two widely different frequencies, for the electron, and for the muon.
If it depends on the pattern, the derivation fails.

**$c$.** Its value is a choice of units. Its content is structural: one limiting speed, the same
for light and for every pattern. That is requirement B1 of the hardware note.

*Added 2026-12-21, later the same day.* An open target is entered beside "derive $h$" and
"derive $\alpha$": **"only whole turns detach"** (a suggestion put to Grant, not a ruling).
Checked in `research/2026-12-21_boundary-backreaction-and-whole-turns_note.md` §4. Two things
are separated there. That exchange comes in units at all, the same for everything, is one
target. The size of the unit against $e^2Z_0$ is another, and that one is $\alpha$. "Whole
turns" speaks to the first only. The corpus's own derivation of whole units
(`manuscript/vol_3_macroscopic/chapters/11_thermodynamics_and_entropy.tex`:196–204) does not
hold as written (same note, §2.4).

## 6. Everything else the corpus uses as an input

### 6.1 Measured numbers in the engine code, beyond the three

Read from `src/ave/core/constants.py` and traced to their uses.

| Constant | What it is | Where it acts as an input | Verdict (mine) |
|---|---|---|---|
| `M_N_MEV_TARGET` | measured neutron mass | nuclear mass predictions | **A fourth measured input for the nuclear sector** |
| `M_PROTON` | measured proton mass | condensed-matter binding, stellar and planetary modules | Replaceable by the framework's own value (they differ by 0.002%); as written it is an import |
| `M_P_MEV_CODATA` | measured proton mass | used as the working proton mass in the periodic-table scripts | Same; one script's header says so itself |
| `M_U` with tabulated atomic weights | measured atomic masses | fluid and condensed-matter modules | Object data, legitimate, but measured |
| `M_MUON` | measured muon mass | one script (muonic hydrogen) | A probe mass, flagged as such. Must never enter the muon criterion |
| `M_SUN` | mass of an object | gravity modules | Object data, not a vacuum property. Legitimate |
| `K_B`, `N_A` | unit definitions | thermal modules | Exact by definition. Not characterizations |

The lines:

- `src/ave/core/constants.py`:1134: "M_N_MEV_TARGET remains a CODATA anchor; no" / "framework derivation has yet been adopted for the neutron mass."
- `src/ave/solvers/coupled_resonator.py`:200: "raw_mass = Z * M_P_MEV_AVE + N_n * M_N_MEV_TARGET"
- `src/ave/regime_3_saturated/condensed_matter.py`:98: "m_defect_per_nucleon = ALPHA * M_PROTON"
- `src/scripts/vol_6_periodic_table/simulations/alpha_cascade_engine.py`:79: "M_P = M_P_MEV_CODATA"
- `src/scripts/vol_6_periodic_table/simulations/alpha_cascade_engine.py`:10: "HOWEVER: M_P_MEV_CODATA and M_N_MEV_TARGET imports at lines 41-42 are"
- `src/ave/regime_1_linear/fluids_factory.py`:127: "m_center: float = 15.999 * M_U"
- `src/ave/core/constants.py`:131: "M_MUON: float = 1.883531627e-28"

One bare coefficient with no stated origin turned up on the way and is listed for completeness:

- `src/ave/regime_3_saturated/condensed_matter.py`:84: "coulomb_penalty = 1.2 * ALPHA"

This inventory covers the constants module and the uses of its measured values. It is not a
sweep of every numeric literal in `src/`.

### 6.2 Numbers solved backwards from a measurement

These are not extra inputs, but they are not predictions either, and a reader counting
predictions should not count them.

- `src/ave/core/constants.py`:650: "XI_MACHIAN: float = HBAR * C_0 / (7.0 * G * M_E**2)"
- `src/ave/core/constants.py`:281: "DELTA_STRAIN: float = 1.0 - (1.0 / ALPHA) / ALPHA_COLD_INV"

The first is $1/(7\alpha_G)$. The second is the gap between the measured $\alpha$ and the closed
form, given a name.

### 6.3 Structural choices that stand in for characterization

Each is a discrete choice or a fixed pure number. None is measured and, by the corpus's own
labels, none is forced. In a materials laboratory each would be found by experiment.

| Choice | Corpus status | Cite |
|---|---|---|
| Lattice type (chiral srs / K4) | posit (Axiom 1) | `manuscript/common_equations/eq_axiom_1.tex`:37 |
| Elastic ratio $K = 2G$, $\nu = 2/7$ | imported from general relativity | `form-deriving-value-importing.md`:87 |
| All Cosserat moduli and the density equal to 1 | pinned | `cosserat_field_3d.py`:12 |
| The identification $R\cdot r = 1/4$ behind $\alpha$'s closed form | named identification, not selected by the substrate | `form-deriving-value-importing.md`:85 |
| The electron is the (2,3) winding | selection imported | `form-deriving-value-importing.md`:221 |
| Spin one-half | structure derived, selection posited | `form-deriving-value-importing.md`:219 |
| The proton is the (2,5) winding | assigned | `src/ave/core/constants.py`:862 |
| The saturation law $\sqrt{1 - A^2}$ and its yield anchor | form derived, anchor imported | `form-deriving-value-importing.md`:88 |
| The "/7" in gravity | form derived, value fitted | `form-deriving-value-importing.md`:86 |
| For spheres: packing, contact rule, degrees of freedom per sphere | not yet chosen | hardware note §6 |

Short file names in the table are the files quoted with full paths in §1, §2 and just below.
Quotes for the rows that carry the weight:

- `manuscript/ave-kb/common/form-deriving-value-importing.md`:219: "ADMITS both, forces neither"
- `manuscript/ave-kb/common/form-deriving-value-importing.md`:221: "imported / PEER"
- `src/ave/core/constants.py`:862: "CROSSING_NUMBER_PROTON: int = 5"
- `manuscript/common_equations/eq_axiom_1.tex`:37: "The physical vacuum IS a \textbf{chiral Laves K4 Cosserat crystal}"

### 6.4 The constants module carries $\alpha$ twice

*Mine; arithmetic in §10.* The module hard-codes $c$, $\hbar$, $e$, the pre-2019 exact
$\mu_0 = 4\pi\times10^{-7}$, AND $\alpha$:

- `src/ave/core/constants.py`:111: "MU_0: float = 4.0 * pi * 1e-7"
- `src/ave/core/constants.py`:163: "ALPHA: float = 7.2973525693e-3"

Since $\alpha = \mu_0 c e^2/2h$, those five cannot all be independent. The $\alpha$ implied by
the first four differs from the stored one by 6.5 parts in $10^{11}$, and the stored $\mu_0$
differs from the measured one by 1.3 parts in $10^{10}$. Neither matters at any precision the
framework claims. It is listed because the question was about the minimum set, and at the level
of the code the set is over-specified by one. The module's values are CODATA 2018; the charter's
target uses CODATA 2022; the two $\alpha$ values differ by 7 parts in $10^{10}$.

## 7. What this means for the muon criterion

1. $m_\mu/m_e = F(\alpha, \alpha_G;\ \text{structure})$, and nothing else (mine; §4.2).
2. Since $\alpha_G$ is $10^{-45}$, either $G$ does not enter or it enters through a logarithm.
   The charter's §3 shows how easily a logarithm of $\alpha_G$ lands near the target with no
   physics in it. Any use of $G$ in a muon derivation needs a mechanism stated first.
3. The structure is where the freedom is. With the measured numbers fixed, every choice in §6.3
   and every sphere choice is a dial. The charter's order-of-work rule (freeze the choices, then
   compute) is what turns a dial into a test.
4. A leading-order result should be expected to be good to about $\alpha/\pi = 0.23\%$ and no
   better (charter T5).

## 8. Wording found inconsistent, listed and not edited

1. One file gives three different counts.
   - `manuscript/common_equations/eq_calibration_constants.tex`:1: "Three Initial Hardware Boundaries (Calibration Constants)"
   - `manuscript/common_equations/eq_calibration_constants.tex`:20: "Newton's constant G is a fourth derived calibration parameter, emerging from"

   Its box then lists six named constants ($\ell_{node}$, $Z_0$, $\xi_{topo}$, $\alpha$,
   $V_{snap}$, $V_{yield}$). By its own text four of the six are echoes of $m_e$ and $\alpha$
   through the exact constants $e$, $\hbar$, $c$. The measured content of the box is two
   numbers; with $G$, three. The file is consistent with the docket once that is said, but a
   reader meets "three", "six" and "fourth" on one page.
2. The same file says the constants are derived and that they are inputs.
   - `manuscript/common_equations/eq_calibration_constants.tex`:8: "boundaries below are DERIVED from those axioms; they set the empirical scale"
   - `manuscript/common_equations/eq_calibration_constants.tex`:29: "calibration inputs the substrate does not independently"

   The box text resolves it ("Derived" means form-attributed), so this is a header that
   lagged, not a physics conflict.
3. $G$ is "derived … emerging from Machian thermodynamic equilibrium" in that header and a
   calibration input in the docket (§1). The ledger's "MIXED" is the accurate word.
4. `Input 1: The spatial cutoff` in `constants.py` (§3) predates today's ruling.

## 9. For Grant

1. **Second list.** Do you accept that the structural choices in §6.3 are characterizations
   too, to be kept as a named register next to the three numbers?
2. **Neutron mass.** Is it a fourth measured input for the nuclear sector, or a target the
   program owes a derivation for?
3. **What $m_e$ measures now.** After the ruling, which property of the material sets the
   electron's size? (Same as site-map question 3.)
4. **$\mathcal{A}_g$.** If it cannot be derived, does it become the fourth calibration?
5. **$\hbar$.** Is its universality to be listed as an axiom-level import, or as a target the
   sphere program should try to derive? This note recommends listing it as an import until a
   derivation passes the test in §5.5.

## 10. Sources and arithmetic

Retrieved 2026-12-21: CODATA 2022 (NIST wall chart; arXiv:2409.03787):
$\alpha^{-1} = 137.035\,999\,177(21)$; $\mu_0 = 1.256\,637\,061\,27(20)\times10^{-6}$ N A⁻²;
$G = 6.674\,30(15)\times10^{-11}$; $m_e = 9.109\,383\,7139(28)\times10^{-31}$ kg;
$\hbar/m_ec = 3.861\,592\,6744(12)\times10^{-13}$ m. $h$ and $e$ are exact in the SI since 2019.

From memory, not retrieved today: the Standard Model parameter count; the running of the
electromagnetic coupling; the 720-degree return of spin-half states (neutron interferometry,
1975); the Aharonov–Bohm effect; the neutrino mass limits; Eringen's constants for a micropolar
solid.

My arithmetic (plain evaluation, double precision):
$\alpha_G = 1.7518\times10^{-45}$; $\ell_{node}\sqrt{\alpha_G} = 1.616\times10^{-35}$ m;
$Z_0 = 376.7303$ Ω; $R_K = 25\,812.807$ Ω; $Z_0/R_K = 0.014\,594\,705 = 2\alpha$;
$e^2Z_0/\hbar = 0.091\,701 = 4\pi\alpha$ rad $= 5.254°$; $Z_0e = 6.036\times10^{-17}$ Wb;
$h/e = 4.1357\times10^{-15}$ Wb; $T_{EM} = 0.212\,01$ N; $T_{EM}/c = 7.072\times10^{-10}$ kg/s;
$(T_{EM}/c)\ell_{node}^2/\hbar = 1$; $\xi_{topo}^2Z_0 = 6.485\times10^{-11}$ kg/s, ratio to
$T_{EM}/c$ $= 0.091\,701$; $\sqrt{\hbar/2Z_0}/e = 2.3351$, $(e/q_{zp})^2 = 0.183\,402 = 8\pi\alpha$;
$c^4/G = 1.21\times10^{44}$ N, over $T_{EM}$ $= 5.708\times10^{44} = 1/\alpha_G$;
$2m_ec^2 = 1.022$ MeV.
