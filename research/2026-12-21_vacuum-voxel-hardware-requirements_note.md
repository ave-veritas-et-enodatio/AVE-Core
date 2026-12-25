# What must a vacuum voxel do? Hardware requirements for a sphere-like cell — REQUIREMENTS NOTE

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper requirements analysis, hypothesis level. No driver, no engine run, no KB or
manuscript edit, no claim minted, no status changed. Nothing here is frozen.

**Commissioned by:** Grant, 2026-12-21 (spoken, taken down by speech recognition): *"if modern
physics is the software layer, we're looking for the hardware layer... what hardware properties
would have to be true for it to be able to subsume all of the software level of modern
physics?"* With his instruction for the branch: *"academically honest, scientifically rigorous,
and based on hard fundamental principles of proper electrical and mechanical engineering."*

**What this is.** A requirements document. It does not propose a model. It lists what any
sphere-like cell would have to do, each requirement traced to the measurement that forces it,
stated in transmission-line and elasticity terms, compared with what the corpus says, and given
a test that could kill it.

**What this is NOT.** Not a derivation of any particle property. Not a claim that hardware
meeting all of this exists. Where a requirement has no known hardware, the note says so and
stops. No mechanism is invented to fill a gap.

**Labels on every statement.** *Measured*: an outside measurement (sources in §12, each marked
retrieved today or from memory). *Standard*: a textbook result, stated without proof. *Mine*:
arithmetic or argument made here, un-audited. *Corpus*: a quote with path and line, read at
`73e324b5ab`. *Posit*: something a model would have to assume. *Open*: no known hardware does it.

---

## 0. One screen

1. **About half the list can be met by hardware that already exists.** A linear, lossless,
   single-speed medium in which localized patterns move without friction and obey the same
   relativity as the medium's waves is ordinary: pendulum chains, long Josephson junctions and
   crystal dislocations all do it, and the last two have been measured doing it (§9).
2. **Three requirements decide the design, and each can be checked on paper.**
   - Light has no longitudinal partner. The standard hardware for that is a medium that resists
     relative ROTATION of its cells and not relative displacement (A5). For spheres: torque
     passes through the contacts, and that is what carries light.
   - The first nonlinearity must make waves SLOWER where they are stronger (A1). The measured
     sign in quantum electrodynamics, causality, and self-trapping all need this sign. The
     corpus's master equation has the opposite sign. This is a Rule 10 conflict (§8, row 1).
   - Charge must be a whole-number count that cannot leak, carried by a cell property with a
     direction (an axis with a head), and the only long-range energy around a charge may be the
     Coulomb field's (B3).
3. **Grant's three ideas from the same day each have a standard translation (§6).** The
   broken-bond wall is a free surface, and a free surface is a perfect lossless reflector; that
   part is right. It does not by itself choose a size. The "relative impedance offset" is the
   known polarizable-vacuum picture of gravity, which the corpus already has; it works for the
   static tests and is known not to be the whole of gravity.
4. **Four requirements have no known hardware of any kind:** one quantum of action shared by
   every excitation (D1), correlations stronger than any local medium allows (D2), gravity
   waves that are tensor waves at exactly light's speed (C4), and a vacuum whose own energy does
   not gravitate (C5). They are listed as open.
5. **Spheres specifically (§7).** Elastic spheres in contact give the right sign of nonlinearity
   and a natural broken-bond wall. With fixed sphere mass they cannot give gravity's
   common-mode scaling, and they need a pre-compression, which is a new number.

## 1. The cell, in standard terms

*Standard.* Three dictionaries describe the same mathematics.

| Electrical | Mechanical, translation | Mechanical, rotation |
|---|---|---|
| voltage | force | torque |
| current | velocity | angular velocity |
| charge | displacement | angle |
| flux | momentum | angular momentum |
| inductance $L$ | mass $m$ | moment of inertia $I$ |
| capacitance $C$ | compliance $1/k$ | torsional compliance $1/\kappa$ |
| impedance $\sqrt{L/C}$, ohms | $\sqrt{km}$, kg/s | $\sqrt{\kappa I}$, joule-seconds |
| charge × flux | displacement × momentum | angle × angular momentum |

The bottom row is an action in all three columns. In the rotation column the impedance itself
already has the units of action (audit note §5.5).

A chain of identical cells of pitch $a$, each with series impedance $Z_s$ and shunt admittance
$Y_p$, carries waves with $\cos ka = 1 + Z_sY_p/2$. Three cases matter here.

1. **Plain LC ladder** ($Z_s = j\omega L$, $Y_p = j\omega C$): $\omega = \omega_c\sin(ka/2)$
   with $\omega_c = 2/\sqrt{LC}$. Long waves travel at $a/\sqrt{LC}$ with impedance
   $\sqrt{L/C}$. Short waves slow down and stop at $\omega_c$. Two numbers per cell give one
   speed and one impedance.
2. **LC ladder with a shunt resonance** (add an inductor $L_g$ across each capacitor, or a
   pinning spring on each mass): long waves obey $\omega^2 = \omega_0^2 + c^2k^2$ with
   $\omega_0^2 = 1/L_gC$. This is the dispersion of a waveguide above cutoff and of a
   relativistic particle of mass $\hbar\omega_0/c^2$. A gap frequency in the hardware is what a
   rest mass looks like in circuit terms.
3. **A load at the end of a line:** reflection coefficient
   $\Gamma = (Z_L - Z_0)/(Z_L + Z_0)$. For any purely reactive load $|\Gamma| = 1$: everything
   comes back, nothing is lost, and only the phase depends on the load.

## 2. Group A — the quiet medium, far from any particle

**A1. Linear, with a first nonlinearity that slows the wave.**
- *Measured and standard.* Light beams pass through each other in vacuum. Quantum
  electrodynamics predicts the first departure: in a strong magnetic field $B$ the vacuum's
  refractive index is $1 + 4\,(\alpha/90\pi)(B/B_c)^2$ for one polarization and
  $1 + 7\,(\alpha/90\pi)(B/B_c)^2$ for the other, with $B_c = 4.4\times10^9$ T. Both are above
  1: light is slower in the strained vacuum. The effect has not yet been measured directly in
  the laboratory; photon-photon scattering, which comes from the same term, has been observed
  (all from memory, §12).
- *Standard.* A wave traps itself only if it travels slower where it is stronger. That is
  self-focusing in nonlinear optics and the condition for an optical fibre to guide. With the
  opposite sign a strong wave spreads itself out.
- *Hardware.* A softening restoring force: stiffness falls, or inertia rises, with amplitude. A
  pendulum is the standard case.
- *Corpus.* The master equation has the opposite sign, and a second leaf has the speed going to
  zero:
  - `manuscript/ave-kb/vol1/dynamics/ch4-continuum-electrodynamics/master-equation.md`:90: "the wave speed *increases* as permittivity drops"
  - `manuscript/vol_1_foundations/chapters/04_continuum_electrodynamics.tex`:82: "c_{eff}(V) = c_0 \left(1 - \left(\frac{V}{V_{yield}}\right)^2\right)^{-1/4}"
  - `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/resonant-lc-solitons.md`:52: "strictly collapses to zero, creating a hyper-rigid, localized envelope"
- *Kill test (paper).* For a candidate contact law, compute the sign of the change of wave speed
  with amplitude. Faster-when-stronger fails three ways at once: against the predicted vacuum
  index, against causality (a signal faster than $c$), and against self-trapping.

**A2. Lossless.**
- *Measured; arithmetic mine.* Light arrives from sources billions of years away. A loss tangent
  $\tan\delta$ would attenuate a wave as $e^{-\omega t\tan\delta}$. Survival over 13.8 billion
  years needs $\tan\delta$ below about $10^{-30}$ at microwave frequencies and $10^{-33}$ in the
  visible. The best optical fibre is near $5\times10^{-12}$ (from memory). The vacuum is at
  least twenty orders better than any material ever made.
- *Hardware.* Series resistance and shunt conductance exactly zero. In mechanical terms the cell
  has no internal motion that wave energy can leak into, or any such motion is gapped far above
  every frequency ever probed.
- *Kill test.* Any model whose cells have internal modes must show those modes cannot be
  excited by a passing wave.

**A3. No dispersion.**
- *Measured.* Photons of very different energies from one burst arrive together; the bound on a
  quadratic dependence of speed on energy is in the companion note's §7. For an LC ladder, case
  1 above, that bound puts the pitch below about $10^{-27}$ m if light rides the ladder.
- *Hardware.* No grain for light, or a grain below $10^{-27}$ m.

**A4. Isotropic to parts in $10^{18}$.**
- *Measured.* The speed of light is the same in all directions to
  $\Delta\nu/\nu = (9.2 \pm 10.7)\times10^{-19}$ (retrieved today).
- *Standard.* In a crystal of cubic symmetry, properties described by a second-rank tensor
  (permittivity, conductivity) are the same in every direction. Elastic stiffness is a
  fourth-rank tensor and is NOT: a cubic crystal has three elastic constants and its shear wave
  speed depends on direction unless the combination $2C_{44}/(C_{11} - C_{12})$ equals 1.
- *Hardware (mine).* If light is an elastic shear wave of a regular sphere packing, that
  packing must have its anisotropy ratio equal to 1 to eighteen decimal places, or light must
  obey an equation of the second-rank kind, where isotropy at long wavelength comes free and
  the grain only shows at order $(ka)^2$.
- *Corpus.* The engine's elastic ratio is an average over orientations, which is the value for a
  polycrystal, not for a single crystal:
  - `src/ave/core/constants.py`:626: "ν_Hill (isotropic Voigt-Reuss-Hill average at K=2G)"
- *Kill test (paper, linear algebra).* Compute the three cubic elastic constants of the
  candidate packing with its contact law and form the anisotropy ratio. If it is not 1, the
  single-crystal reading conflicts with the measurement.

**A5. Transverse waves only.**
- *Measured.* Light has two polarizations and no longitudinal wave.
- *Standard.* An ordinary elastic solid always has a longitudinal wave, and it is always faster
  than the shear wave. The known mechanical medium with transverse waves and nothing else is
  MacCullagh's (1839): its energy depends only on the ROTATION of each element relative to its
  neighbours, not on stretch or shear. Its equations of motion are Maxwell's equations in free
  space. Kelvin built a model of it from gyrostats (from memory).
- *Hardware.* Cells that resist relative rotation and do not resist relative displacement. For
  spheres: torque is transmitted through the contacts, and that is the stiffness light runs on.
- *Corpus.* It has held three positions: a longitudinal mode at $\sqrt2\,c$, a pressure wave at
  $\sqrt{10/3}\,c$, and, under the source law, no longitudinal wave at all. The last matches
  MacCullagh's medium.
  - `manuscript/ave-kb/vol1/claim-quality.md`:1472: "mode propagates at $c\sqrt{2} = \sqrt{K_{\text{bulk}}/\rho}$, governed by the bulk modulus"
  - `manuscript/ave-kb/vol1/claim-quality.md`:1913: "propagating branch, no port and zero longitudinal characteristic speed"
- *Kill test.* Any second wave speed that matter can feel breaks B1 below.

**A6. The impedance: only the ratio to the resistance quantum is observable.**
- *Standard; identity mine.* $Z_0/R_K = 2\alpha$ exactly, with $R_K = h/e^2$. A medium that
  fills everything has no absolute impedance that an observer made of the same medium could
  read. What is read is $\alpha$. See audit note §3 and §5.4.

## 3. Group B — patterns (matter)

**B1. One limiting speed, the same for every pattern and for light.**
- *Measured.* Electrons, light and gravity waves share one limiting speed to the precision in
  §12 and in the companion note's §7.
- *Standard.* If a localized pattern is a solution of the SAME wave equation that carries the
  medium's waves, and that equation has one speed, then the pattern contracts by
  $\sqrt{1 - v^2/c^2}$ when it moves, its internal clock slows by the same factor, and its
  energy is $E_0/\sqrt{1 - v^2/c^2}$. These are theorems, not extra assumptions. Screw
  dislocations in a crystal do exactly this with the shear-wave speed in place of $c$ (retrieved
  today), and magnetic flux quanta in a long Josephson junction have been observed to contract
  (located, not read).
- *Hardware.* Every restoring force the pattern feels must belong to that one wave equation.
  This is why A5 matters: an edge dislocation, which feels both sound speeds, does not transform
  simply (*standard*, from memory).
- *Corpus.* The corpus gets a speed limit from a saturating inductor:
  - `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/relativistic-inductor.md`:32: "SPICE engines natively enforce Special Relativity without any code modification."

  That puts the relativistic factor into the inductor's law by hand. The requirement here is
  stronger: the factor must come out, for every pattern, from one wave equation.
- *Kill test.* Any model with two speeds that a pattern couples to fails.

**B2. Free glide at every speed ever observed.**
- *Standard.* A pattern of width $w$ on a grain of pitch $a$ feels a periodic barrier that falls
  off as $e^{-\pi^2 w/a}$. Wide patterns glide; patterns near one pitch wide stick and radiate.
- *Measured; arithmetic mine.* A moving pattern is contracted by $\gamma$. Electrons are seen at
  40 TeV ($\gamma = 7.8\times10^7$), where $\ell_{node}/\gamma = 4.9\times10^{-21}$ m. If the
  highest-energy cosmic ray ($3.2\times10^{20}$ eV, from memory) was a proton, its radius was
  contracted to $2.5\times10^{-27}$ m.
- *Hardware.* No grain, or a grain far below $10^{-27}$ m. This agrees with A3 from the other
  side. The Planck length passes.

**B3. Charge: exact, whole-number, signed, conserved, with a Coulomb field and nothing else.**
- *Measured.* The electron's and proton's charges cancel to better than $10^{-21}$ (from
  memory). No continuous quantity matches across different particles to 21 places. It has to be
  a count.
- *Standard (classification of defects in ordered media).* A count that cannot leak is a
  winding number, and which winding numbers exist depends on what each cell's state looks like:

  | State of each cell | Point defects in three dimensions |
  |---|---|
  | one number (a pressure, an amplitude) | none |
  | an axis with a head (a direction) | whole-number, signed: the "hedgehog" |
  | an axis with no head | whole-number, but the sign cannot be defined |
  | a full orientation with nothing else (a featureless rigid body) | none; only line defects, which cancel in pairs |

- *Hardware.* Each cell needs a direction. A sphere with a marked axis has one.
- *Standard; consequence mine.* A hedgehog in a medium that charges energy for every gradient of
  the direction has an energy that grows with the size of the system, and two of them attract
  with a force that does not fall with distance. That is not Coulomb's law. For a $1/r^2$ force
  the field of a charge must be the winding density itself, with energy quadratic in that and
  no other long-range term. So the medium must NOT resist a smooth turning of the axes from
  cell to cell in the ordinary way. MacCullagh's medium has this property: only the curl
  costs energy.
- *Kill test (paper).* For a candidate charge, integrate the energy outside radius $R$. It must
  fall as $1/R$ and equal $\alpha\hbar c/2R$. If it grows with $R$, the model confines charges
  instead of giving Coulomb's law.

**B4. Spin one-half.**
- *Measured.* A spin-half state returns to itself after two full turns, and the magnetic moment
  is twice the orbital value to a part in a thousand, with the remainder computed and measured
  to 13 digits (retrieved today).
- *Standard.* The space of orientations of a rigid body has exactly the two-to-one property
  needed: a full turn is not the same as no turn, two full turns are. A sphere's orientation
  (a unit quaternion) carries it. Whether a pattern actually uses the two-turn sector is not
  forced by the classical medium.
- *Corpus.* Same position:
  - `src/scripts/vol_2_subatomic/electron_pi1_spinhalf_topology.py`:38: "VERDICT: [SPIN-HALF-POSITED]"
  - `src/ave/topological/k4_quaternion.py`:9: "Convention: q=(q0,q1,q2,q3), vacuum rest=(1,0,0,0)."
- *Hardware.* Three rotational degrees of freedom per cell. Note the tension with B3: charge
  wants a direction (two numbers), spin wants a full orientation (three). A direction plus a
  twist angle about it is a full orientation, so one sphere can carry both, and the open
  question is what the twist costs (§7, S4).

**B5. Permanent and identical.**
- *Measured; arithmetic mine.* The electron lives longer than $6.6\times10^{28}$ years
  (retrieved today). As a resonator at its own frequency, that is a quality factor above
  $10^{57}$. No resonator leaks that little. The stability has to be exact.
- *Standard.* The lightest carrier of a conserved count cannot decay: there is nothing lighter
  to hand the count to. That is the definition of the electron in these terms: the lightest
  pattern with one unit of charge.
- *Standard.* Every electron is identical. A classical pattern with any continuous freedom (a
  size or an amplitude that could be a little more or less) would make electrons differ. So
  the pattern must sit at an isolated minimum of energy for its count. A medium with no built-in
  length has no such minimum (Derrick's scaling argument, from memory): a static pattern in a
  scale-free medium either shrinks or spreads. The medium needs an intrinsic length that is
  not a grain. This is the unnamed constant of audit note §3.
- *Kill test (paper).* Scale the candidate pattern by a factor $\lambda$ and compute the energy.
  A minimum at $\lambda = 1$ must exist, and the length that sets it must be named.

**B6. The muon: a heavier state of the same thing, long-lived, and silent.**
- *Measured; arithmetic mine.* The muon has the electron's charge and spin, 206.768 times the
  mass, and lives $3.5\times10^{17}$ of its own cycles. It has never been seen to drop to an
  electron by emitting light (branching below about $4\times10^{-13}$, from memory). An excited
  state of a charged object 105 MeV above its ground state, with nothing forbidding the
  transition, would radiate in about $10^{-21}$ s. The measured upper bound on that radiative
  rate is about 28 orders of magnitude lower.
- *Hardware.* If the muon is an excited or unstable harmonic of the electron's pattern, the
  hardware needs a second conserved label that forbids the radiative drop almost exactly.
- *Corpus.* It reads the muon as the same object with one added excitation, and records the
  lifetime as an open problem:
  - `manuscript/ave-kb/vol2/particle-physics/ch06-electroweak-higgs/lepton-spectrum.md`:13: "Each charged lepton maps to one sector of the Cosserat micropolar Lagrangian applied to the unknot ground state."
  - `manuscript/ave-kb/vol4/simulation/ch14-leaky-cavity-particle-decay/theory.md`:14: "muon lifetime is $Q_\mu\approx3.5\times10^{17}$ cycles"
- *Kill test (paper).* For any candidate muon state, compute its rate of radiating to the
  electron state. This test is independent of the mass ratio and should be run on any model
  that passes the charter's criterion.

**B7. Point-like when struck hard.**
- *Measured.* Electron scattering shows no structure down to about $2\times10^{-20}$ m.
- *Hardware.* The charge-bearing core is smaller than that, even though the pattern's own
  length is $3.9\times10^{-13}$ m. The larger length has to be a property of the pattern's
  phase or motion, not the radius of a charged ball.
- *Corpus.* Already recorded as an open gap:
  - `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/electron-bound-resonator-coverage.md`:92: "yet LEP contact-interaction limits find the electron point-like to $\Lambda \gtrsim 10$ TeV"

## 4. Group C — the common mode, and gravity

**C1. Scaling inductance and capacitance together.**
- *Standard.* Multiply $L'$ and $C'$ per unit length by the same factor $n$. The impedance
  $\sqrt{L'/C'}$ does not change, so nothing reflects. The speed falls to $c/n$. A region with
  larger $n$ bends and delays light like a lens. With $n = 1 + 2GM/rc^2$ this reproduces the
  measured deflection and delay of light by the Sun (the delay is confirmed to
  $2\times10^{-5}$, retrieved today). In mechanical terms each cell becomes heavier and softer
  by the same factor: $m \to nm$, $k \to k/n$.
- *Corpus.* Already there:
  - `manuscript/common_equations/eq_gravity_derived.tex`:29: "with Symmetric Gravity (Axiom 4 dielectric saturation applied to both inductive and capacitive constituents):"
  - `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/resonant-lc-solitons.md`:29: "which keeps $Z_{0}$ perfectly invariant, preventing scattering"
- *Corpus, engine.* The engine's inertia is fixed, so the engine as built cannot do this
  scaling:
  - `src/ave/topological/cosserat_field_3d.py`:1052: "Defaults rho = I_omega = 1 in natural units (phase-I placeholder;"
  - `manuscript/ave-kb/common/relative-offset-principle.md`:50: "no mass-energy equivalence: uniform fixed node mass"

**C2. Everything rescales together.**
- *Measured.* Bodies of different composition fall alike to $10^{-15}$ (retrieved today).
- *Standard (from memory of the polarizable-vacuum literature).* For the common-mode level to
  be invisible locally, every pattern must respond to $n$ in a fixed way: lengths as
  $n^{-1/2}$, clock rates as $n^{-1/2}$, masses as $n^{3/2}$. These are consistent with
  $\ell = \hbar/mc$ when $c$ goes as $1/n$ and $\hbar$ does not change.
- *Hardware.* The particle model must produce exactly those powers from the same change in the
  cells. A grain of fixed pitch would break this, because patterns would shrink relative to
  it; so a fixed grain must be far too small to matter, or must scale too.
- *Kill test (paper).* Rescale the cell constants by $n$ in the candidate model and read off how
  the pattern's size and energy change.

**C3. How stiff the common mode is.** *Mine.* $c^4/G = 1.2\times10^{44}$ N, which is
$1/\alpha_G$ times the corpus's string tension (audit note §3). A restatement of how weak
gravity is.

**C4. Gravity waves. Open.**
- *Measured.* They travel at light's speed to between $-3\times10^{-15}$ and $+7\times10^{-16}$
  (retrieved today), their polarization is of the tensor kind, and a spinning mass drags frames
  (both from memory).
- *Standard.* A single common-mode number $n$ cannot do either of the last two. The published
  assessment of the polarizable-vacuum picture is that it reproduces the static tests and does
  not reproduce frame dragging or the measured energy loss of binary pulsars (retrieved today,
  secondary source).
- *Hardware.* The common mode needs a tensor wave at the same speed as the rotation wave. No
  standard hardware is known to me that has both. The corpus's own treatment of gravity waves
  was not read for this note.

**C5. The vacuum's own energy. Open.** *Arithmetic mine; measured value from memory.* Any medium
with quantum zero-point motion and a shortest length $\ell$ has an energy density of order
$\hbar c/\ell^4$. At $\ell_{node}$ that is $1.4\times10^{24}$ J/m³, about 33 orders above the
measured energy density of empty space, and the gap grows as $\ell$ shrinks. The hardware must
say why its common mode does not respond to this.

## 5. Group D — quantum behaviour. All open.

**D1. One quantum of action for everything.** Treated in the audit note §5. A classical medium
gives the form $E \propto f$ under slow change and gives no universal value. Corpus: used as
given, not derived.

*Added 2026-12-21, later the same day.* Open target entered beside deriving $h$ and $\alpha$:
**"only whole turns detach."** It is a suggestion put to Grant, not a ruling, and no mechanism
is on record. Its statement, what standard physics does and does not supply, and the six
measured facts it must reproduce are in
`research/2026-12-21_boundary-backreaction-and-whole-turns_note.md` §4. The same note adds to
B2 (a pattern glides only if it is many cells wide, §2.2) and to group C (one shift is local,
the other spreads as $1/r$, §1.6).

**D2. Correlations no local medium can make.**
- *Measured.* Entangled pairs violate Bell's inequality with all loopholes closed (from memory).
- *Standard.* No medium in which influences travel cell to cell at finite speed can reproduce
  this. The hardware needs a connection that is not local, and that still cannot be used to
  send a signal.
- *Corpus.* It accepts this:
  - `manuscript/frontmatter/00_foreword.tex`:113: "nonlocal deterministic hidden-variable theory"
- No electrical or mechanical hardware is known that does it. Listed as open, and no mechanism
  is offered.
- *Corrected 2026-12-25 (section 9HH of the living document).* Two sentences above say too much. That
  no medium can do it whose influences travel from cell to cell holds only if each cell has a state of
  its own. Cells that have none, with Planck's constant on each and rules between neighbors only, do it.
  And hardware that does it is known: superconducting circuits (coils, junctions and capacitors, at
  about 0.015 K) 30 m apart, read before light could cross, with $S=2.0747\pm0.0033$ where 2 is the
  most for cells with a state of their own (Storz and others, 2023), and vibrating silicon beams
  (Marinković and others, 2018). Which of the two kinds a voxel's parts may be is question 137.

**D3. The existing theory must run unmodified.** *Measured.* The electron's magnetic moment
agrees with the quantum-electrodynamics calculation to 13 digits (retrieved today). Whatever
the hardware is, at every scale so far probed it must behave exactly as that theory does. This
is the sharpest form of "subsume the software": 13 digits of it are already fixed.

## 6. Grant's three ideas from the same day, in standard terms

### (a) "locally bonds breaking down, causing a −1 coefficient of reflection... reactance to reactance"

*Standard.* In the force–voltage dictionary, a broken bond is a spring whose stiffness has gone
to zero. Nothing can push across it. That is a free surface, the mechanical short circuit, and
its reflection coefficient for the force wave is exactly $-1$. A wall that stores energy and
gives it all back (a mass, a spring, a flywheel) has $|\Gamma| = 1$ with some other phase. In
every such case the reflection is total and nothing is dissipated. So the picture is correct as
far as it goes: a wall of broken bonds is a perfect, frictionless mirror, and energy inside
passes between the field and the wall as reactive energy.

What the picture needs, and does not yet have:

1. **A sharp wall.** *Standard.* An impedance change spread over many wavelengths reflects
   almost nothing. The change must happen within about a quarter wavelength.
2. **Softening.** Bonds that break under strain are a softening nonlinearity, the sign A1 needs.
3. **A finite arrival time.** *Standard (from memory).* If the wave speed falls smoothly to zero
   on the way to the wall, the wave never arrives. It slows and piles up, which is how an
   acoustic absorber is made, the opposite of a mirror.
4. **Something that chooses the size.** A box with perfect walls resonates at any size. B5 needs
   one isolated size.
5. **A wall that travels.** The wall is made by the pattern's own strain, so as the pattern
   moves, bonds must break ahead of it and heal behind it with nothing lost (B2).

*Corpus.* One leaf describes the wall both ways, as infinitely soft and as jammed rigid. Both
reflect totally, with opposite sign, and they are physically opposite surfaces. Grant's picture
picks the first.

- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/resonant-lc-solitons.md`:29: "the effective geometric capacitance (compliance) of the boundary nodes diverges to infinity"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/resonant-lc-solitons.md`:52: "geometrically jammed at the absolute hard-sphere exclusion limit"

The axiom's own statement of the wall carries a re-derivation stamp:

- `manuscript/common_equations/eq_axiom_4.tex`:55: "[DEMOTED 2026-08-11 --- R40-B2a: NEEDS RE-DERIVATION, not dead; dated note at the end of this file]"

### (b) "The voxel stays, it's just the boundary conditions that are transferring the strain"

*Standard.* This is how every wave and every dislocation moves: the material stays put and the
state is handed on. Requirements B1 and B2 are the conditions for that hand-off to be free of
friction and to obey relativity. The corpus's relative-offset leaf says the same thing from the
other side.

### (c) "a relative impedance offset between voxels... the total absolute magnitude might differ... you would never see it"

*Standard.* This is C1 and C2. The common level of $L'$ and $C'$ is invisible to anything built
from the same medium; the ratio is what local experiments return; differences in the common
level from place to place are gravity. The corpus has the same statement in two places:

- `manuscript/ave-kb/common/relative-offset-principle.md`:35: "a *uniform* offset is shared by the rulers and clocks"
- `manuscript/ave-kb/common/form-deriving-value-importing.md`:292: "all measurement is AC. A uniform DC bias"

Two cautions. "You would never see it" holds only if every pattern rescales by the fixed powers
in C2, which is a test of the particle model and not a given. And a single number per place is
known not to be all of gravity (C4).

On "that is where quaternions come in longitudinal scalars": a quaternion has four numbers. A
unit quaternion uses three for an orientation (B4). The fourth, the magnitude, is a scalar, and
one reading of the sentence is that the magnitude carries the common-mode level. That is my
reading of a spoken sentence. The engine stores unit quaternions, so in the engine the magnitude
is not free. Grant to say whether that reading is what he meant.

### "one full turn of the gear" and Planck's constant

In the audit note, §5. Short form: one full turn is the standard meaning of $h$; a medium of
rotors has a natural unit of action, its rotational impedance; whether $h$ is that unit times a
geometric number is the same question as deriving $\alpha$; and that $h$ is the same for every
excitation is an import no classical medium supplies.

## 7. What a sphere gives, and what it does not

**S1. Degrees of freedom.** *Standard.* A rigid sphere has three translations and three
rotations. The rotations are what B3 and B4 need. A perfectly featureless sphere's orientation
has no effect unless the contacts pass torque. So the contact law must grip.

**S2. Elastic contact.** *Standard (Hertz).* Two elastic spheres pressed together by a distance
$\delta$ push back with a force proportional to $\delta^{3/2}$. Consequences:
1. At zero pre-compression the linear stiffness is zero. There is no ordinary sound at all. So a
   pre-compression $\delta_0$ is required, and its ratio to the sphere size is a new number
   that must be derived or counted (audit note §4.3; charter T3.4).
2. About the pre-compressed state, the oscillation frequency falls with amplitude $A$ (in
   units of $\delta_0$): by $A^2/24$ for one contact and $A^2/64$ for an opposed pair (mine;
   standard perturbation theory). That is softening, the sign A1 needs.
3. A contact cannot pull. When the swing reaches the pre-compression the contact opens. An open
   contact is a broken bond, which is idea (a). Spheres get that wall for free.
4. With central forces only, the longitudinal wave is $\sqrt3$ times faster than the shear wave.
   That violates A5 unless the central stiffness is absent or irrelevant to light.
5. Stiffness goes as $\delta_0^{1/2}$ and the sphere's mass does not change. Speed and impedance
   then rise and fall together. C1 needs the speed to fall with the impedance fixed. Hertz
   contact with fixed mass cannot do that. Either the effective inertia changes too, by a
   mechanism not yet stated, or gravity is not a change of contact pressure.

**S3. Regular packing and isotropy.** *Standard.* A periodic packing has cubic symmetry at
best, so A4 applies in full. Its kill test is the first paper calculation a specific packing
should face. Two known ways out exist and both have a cost: a packing with no long-range order
is isotropic on average but scatters waves, which A2 limits; and a quasicrystal of icosahedral
symmetry is elastically isotropic but is not periodic.

**S4. The twist about the contact.** Whether two touching spheres may twist freely about the
line joining them was already put to Grant as an open choice. It matters here for a reason from
standard condensed-matter physics (from memory, and offered as an observation to test, not as a
mechanism): when a direction field carries a twist angle that costs nothing locally, the winding
density of the direction behaves as the flux of an emergent electromagnetic field, and
hedgehogs are that field's charges. That is the structure B3 asks for. Real magnets called spin
ice, built from corner-sharing tetrahedra, show such emergent charges (§9). Whether a sphere
packing with free twist has this structure has not been checked.

**S5. The gaps.** If the spheres only touch at points, the gaps carry nothing in the model.
They matter only if some prediction depends on the fill fraction. None has been derived.

## 8. Where the corpus conflicts with measurement or with itself (Rule 10)

| # | Corpus says | Measured or standard says | Cite |
|---|---|---|---|
| 1 | Light is faster in strained vacuum | Slower (predicted index above 1); a faster signal breaks causality; self-trapping needs slower | `master-equation.md`:90; `04_continuum_electrodynamics.tex`:82 |
| 2 | In the saturated wall the speed rises (master equation); the speed is zero and the wall is rigid (soliton leaf); the wall is infinitely soft (same leaf) | These are three different surfaces | `resonant-lc-solitons.md`:29, :52 |
| 3 | Leptons are patterns on nodes fixed at $\ell_{node}$ spacing | Excluded by the fast-electron test; superseded by the 2026-12-21 ruling | `lepton-spectrum.md`:17 |
| 4 | Gravity scales inductance and capacitance together | The engine's inertia is fixed at 1 | `eq_gravity_derived.tex`:29; `cosserat_field_3d.py`:1052 |
| 5 | Pauli exclusion is a collision of hard reflecting bubbles | Exclusion acts between electrons spread over a whole atom, hundreds of times larger than $\ell_{node}$, and two electrons of opposite spin share one orbital (*standard*) | `resonant-lc-solitons.md`:70 |
| 6 | The muon is the electron plus one excitation | Then it must be forbidden from radiating, by about 28 orders of magnitude; no rule is stated | `lepton-spectrum.md`:13 |

Short file names in the table are the files quoted with full paths in §2 to §6; the row 3 line
is quoted in the charter's §3. The quote for row 5:

- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/resonant-lc-solitons.md`:70: "The Pauli Exclusion Principle is therefore physically identical to the hard-sphere collision of perfectly impedance-mismatched dielectric bubbles."

Rows 1 and 3 were already put to Grant. Rows 2, 4, 5 and 6 are new in this note. Nothing was
edited.

## 9. Real hardware that already meets part of the list

| System | Meets | Does not meet |
|---|---|---|
| Chain of pendulums on a torsion wire (Scott 1969; located, not read) | A1 sign, B1, B2 for wide kinks, whole-number count in one dimension | Three dimensions, charge field, everything else |
| Long Josephson junction (flux quanta; contraction observed, Laub et al. 1995; located, not read) | B1 measured, B5 for the count, lossless to high order | Its quantum is put in by the superconductor |
| Screw dislocation in a crystal (Frank 1949, Eshelby 1949; via a retrieved review) | B1 exactly, B2 for wide cores | Two sound speeds for other defects; a real grain |
| MacCullagh's rotational medium; Kelvin's gyrostat model (from memory) | A5, Maxwell's equations in empty space | No charges without added defects |
| Spin ice (Castelnovo, Moessner, Sondhi 2008; retrieved: abstract only) | B3: emergent point charges of both signs on a lattice of tetrahedra; Coulomb law between them (from memory) | Not relativistic; a real grain |
| Quantum spin ice (theory) | An emergent light-like wave and an emergent fine-structure constant computed from the lattice | That constant comes out more than ten times larger than 1/137 and depends on the lattice's couplings (Pace et al. 2021; retrieved) |
| Superfluid helium-3 (Volovik; from memory) | Particles with a limiting speed, emergent fields and an effective geometry from one medium | Anisotropic; not Einstein's equations |

Two lessons (mine). No single system meets groups A and B together with isotropy. And in the
one family of lattice models where a fine-structure constant has been calculated from the
hardware, it is a tunable property of the couplings, not a fixed geometric number. That is
evidence about how hard it is to get 1/137 from structure alone.

## 10. Tests

Paper tests, no GO needed, in order of how much they decide:

1. **Sign of the nonlinearity** for the candidate contact law (A1).
2. **Far-field energy of the candidate charge** (B3).
3. **Anisotropy ratio of the candidate packing** (A4).
4. **Common-mode test:** do stiffness and inertia scale so that impedance stays fixed, and do
   patterns rescale by the powers in C2 (C1, C2).
5. **Size minimum:** does the pattern have one isolated size, and what length sets it (B5).
6. **Radiative rate of the candidate muon state** (B6).
7. **The mass ratio** (charter).

Tests 1 to 5 can each end a candidate before the mass ratio is attempted. That ordering is
deliberate: the charter's criterion is the last gate, not the first.

Simulation tests (grid refinement, pinning scan) stay on hold. They need Grant's GO.

## 11. For Grant

1. **The wall.** Broken bonds (soft, free surface) or jammed contacts (rigid)? Your spoken words
   say the first. The corpus leaf says both.
2. **What carries light.** Is light the wave of relative rotation between cells, with no
   stiffness against relative displacement (A5)? This fixes the contact law.
3. **The sign.** Slower in strained vacuum, or faster? Asked before; A1 now gives three
   independent reasons for slower.
   *Answered 2026-12-21, later the same day.* Grant: *"Yes, but uniformly?"* to "do all waves
   slow under strain". Slower is ruled. Record and the answer to "uniformly?":
   `research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md` §1.3 and §2.1.
4. **Twist.** Free or gripped (S4)? Asked before.
5. **Quaternion magnitude.** Did you mean the scalar part carries the common-mode level (§6c)?

## 12. Sources

Retrieved 2026-12-21 (page read, number or statement confirmed):

- Nagel et al., arXiv:1412.6954: $\Delta\nu/\nu = (9.2 \pm 10.7)\times10^{-19}$.
- MICROSCOPE, Phys. Rev. Lett. 129, 121102 (2022): Eötvös parameter
  $[-1.5 \pm 2.3 \pm 1.5]\times10^{-15}$.
- GW170817 and GRB 170817A, arXiv:1710.05834: speed difference between $-3\times10^{-15}$ and
  $+7\times10^{-16}$.
- Cassini, Nature 425, 374 (2003): $\gamma - 1 = (2.1 \pm 2.3)\times10^{-5}$.
- Borexino, Phys. Rev. Lett. 115, 231802: electron lifetime above $6.6\times10^{28}$ yr.
- Fan, Myers, Sukra, Gabrielse, Phys. Rev. Lett. 130, 071801 (2023):
  $g/2 = 1.001\,159\,652\,180\,59(13)$.
- Unzicker, arXiv:gr-qc/0011064, for the contraction and energy law of screw dislocations and
  the references to Frank (1949) and Eshelby (1949).
- Polarizable vacuum (encyclopedia summary; Wilson 1921, Dicke 1957, Puthoff 2002, and the
  criticisms by Ibison 2003 and by Watt and Misner 1999).
- Pace, Morampudi, Moessner, Laumann, arXiv:2009.04499, Phys. Rev. Lett. 127, 117205: emergent
  fine-structure constant of quantum spin ice more than an order of magnitude above 1/137, and
  tunable.
- Castelnovo, Moessner, Sondhi, arXiv:0710.5515 (abstract): magnetic monopoles emerge in spin
  ice.
- CODATA 2022 values as listed in the charter's §6.

Located, not read: Laub et al., Phys. Rev. Lett. 75, 1372 (1995); A. C. Scott, Am. J. Phys. 37,
52 (1969).

From memory, not retrieved today, to be retrieved before anything here is frozen: the QED
vacuum index coefficients and $B_c$; the observation of photon-photon scattering; optical fibre
loss; the highest-energy cosmic ray; the neutrality of matter; the classification of defects
(Mermin 1979); Derrick's argument (1964); MacCullagh (1839) and Kelvin's gyrostat model; the
barrier law $e^{-\pi^2w/a}$; the muon lifetime and the limit on its photon decay; the scattering
limit on electron size; Gravity Probe B; the tensor polarization of gravity waves; the
loophole-free Bell tests (2015); the measured energy density of empty space; the acoustic
absorber with vanishing wave speed (Mironov 1988); the powers of $n$ in C2 (Puthoff 2002); the
Coulomb law between spin-ice charges and their lattice; Volovik's helium-3 programme; Hertz
contact and the absence of linear sound at zero pre-compression (Nesterenko).

My arithmetic: $1/\omega t = 2.3\times10^{-30}$ at 160 GHz and $7.3\times10^{-34}$ at
$5\times10^{14}$ Hz for $t = 13.8$ Gyr; fibre $\tan\delta = 5.5\times10^{-12}$ from 0.14 dB/km at
1550 nm; $\ell_{node}/\gamma = 4.9\times10^{-21}$ m at 40 TeV; proton radius over $\gamma$
$= 2.5\times10^{-27}$ m at $3.2\times10^{20}$ eV; electron quality factor $\omega_C\tau =
1.6\times10^{57}$; muon $3.5\times10^{17}$ cycles; allowed radiative time $\hbar/(\alpha\cdot105\ \mathrm{MeV}) =
8.6\times10^{-22}$ s against a measured bound of $1.9\times10^{-7}$ per second, ratio
$1.6\times10^{-28}$; $\hbar c/(10\ \mathrm{TeV}) = 2.0\times10^{-20}$ m;
$\hbar c/\ell_{node}^4 = 1.42\times10^{24}$ J/m³; Hertz frequency shifts $-A^2/24$ and
$-A^2/64$ from the expansion of $(1 + x/\delta_0)^{3/2}$ to third order.
