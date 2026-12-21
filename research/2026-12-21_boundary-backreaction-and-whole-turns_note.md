# Boundary back-reaction, a minimum energy to reach the next voxel, and partial handoffs — HYPOTHESIS NOTE

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper analysis, hypothesis level. No driver, no engine run, no KB or manuscript
edit, no claim minted, no status changed. Nothing here is frozen.

**What this is.** Three more things Grant typed on 2026-12-21, each with the answer he was given
the same day and a check of that answer. **Nothing in this note is a ruling.** The answers are
suggestions put to him. They are recorded as hypotheses. Where the check found an answer too
strong, or found that the corpus has already tested it, that is said plainly.

**Labels.** *Grant*: his typed words. *Answer given*: the suggestion put to him, in summary.
*Checked*: my verdict on it. *Added*: something this note adds. *Corpus*: a quote with path and
line, read at `73e324b5ab`. *Standard*: textbook physics or engineering. *Measured*: an
experimental fact. *Mine*: my own arithmetic or argument, un-audited.

Companion: `research/2026-12-21_voxel-size-signal-regimes-planck-length_note.md`.

---

## 0. One screen

1. **Back reaction.** "Static and dynamic" and "large signal and small signal" are two separate
   axes, so there are four cases and not two (§1.1). In engineering terms the back reaction of
   the surroundings on a pattern is a **stress** in the static case and an **impedance** in the
   dynamic case. The answer given is right about the far field and about small signals. On two
   points it does not survive the check:
   - It says a scaling theorem forbids a static balance, so the balance must be a motion. The
     theorem does not say that. A static balance is allowed whenever some energy grows as the
     pattern shrinks. The corpus itself holds the electron to be static.
   - "A wave trapped against its own wall" is the dynamical lock the corpus already ran on its
     own engine and closed negative on 2026-07-08. "Saturation caps the core" is the static use
     of the saturation law, which the corpus already excluded with its own test against
     measured atoms.
2. **Minimum energy to reach another voxel.** The answer checks out. There is no such minimum:
   weak slow light and cold electrons both rule it out. The quantum is a fixed amount of
   action, not of energy. A cell does set an energy, and it is a maximum: the largest single
   quantum the grain can carry (§2.3). The corpus's own derivation of whole lumps fails on
   three counts (§2.4).
3. **Partial handoffs.** The split into a bound field and a travelling field is standard and
   checks out. Two corrections from measurement. The line does not fall between near and far.
   It falls between energy that is lent and returned, which can be any amount, and energy that
   is handed over for good, which always arrives in whole units, at any distance. And in flight
   one unit still divides and recombines like a wave.
4. **Open target entered:** "only whole turns detach", beside deriving $h$ and $\alpha$, with
   the measured facts it must reproduce (§4). No mechanism is offered.

---

## 1. "Think through the boundary strain/conditions as the back reaction to strain projection in both a static and dynamic case, or rather a large signal and small signal case"

**Answer given (summary).** The static far field of a conserved winding is the boundary
condition (Gauss's law, charge). It must be Coulomb-like, which the plain arrow hedgehog is
not. Saturation caps the core. Derrick's theorem forbids a purely static balance, so stability
has to be time-periodic: a trapped or rotating wave against a self-made wall with impedance
going to zero and reflection coefficient going to −1, with no radiation leak. Small signals see
a graded operating point, and their second-order shift of the bias gives light-by-light
scattering and, in common mode, gravity.

### 1.1 Two axes, four cases (*added*)

*Standard (circuit analysis).* Static against dynamic is DC against AC. Large against small is
whether the signal is strong enough to move the element's own parameters. They are independent.
A weak steady field is static and small. A strong wave is dynamic and large.

| | **Small signal** (parameters stay put) | **Large signal** (parameters move) |
|---|---|---|
| **Static** | The far field of a charge or a mass. Fixed by the count alone. Inverse-square law. | The strong field close to a charge: the operating point itself. *Measured:* the inverse-square law holds unbroken there (§1.3). |
| **Dynamic** | Light of any strength made so far: lossless, no dispersion, speed independent of strength. | Waves strong enough to shift the operating point (light scattering off light, pair creation), and the pattern itself if its balance is a motion. |

The back reaction takes a different form on each row (*standard*). In the static row the
surroundings answer the pattern with a **stress** on its boundary. In the dynamic row they
answer with an **impedance**: a push in step with the motion, which carries energy away for
good, and a push out of step with it, which lends energy and takes it back each cycle.

### 1.2 The far field is the boundary condition (*checked: right*)

- *Standard.* The count inside any closed surface fixes the total flux through it, whatever the
  inside looks like. That is the sense in which the pattern "projects" its strain: the far
  field is not free, it is set by the count.
- *Checked (mine).* A plain arrow hedgehog with slope stiffness $K$ has energy density $K/r^2$
  and energy $4\pi K R$ inside radius $R$. It grows without limit. The Coulomb field has energy
  $\alpha\hbar c/2R$ OUTSIDE radius $R$, which falls. So the hedgehog's far field is not
  Coulomb's. This is requirement B3 of the hardware note.

### 1.3 Static case: the back reaction is a stress, and it has to sum to zero

- *Standard.* In any static closed system the stress integrated over all space is zero (von
  Laue 1911, from memory). A charge's own field pushes outward: its energy falls if the pattern
  grows. So something must pull inward by exactly as much. That inward pull is the boundary
  stress Poincaré added in 1906. It is the standard-physics form of Grant's sentence.
- *Mine.* Numbers for a charged shell of radius $R$, field energy $U = \alpha\hbar c/2R$:
  - held by a constant inward pressure: cohesive energy $U/3$, total $4U/3$. Setting the total
    to $m_ec^2$ gives $R = \tfrac23\alpha\ell_{node} = 1.88\times10^{-15}$ m.
  - held by a surface tension: cohesive energy $U/2$, total $3U/2$,
    $R = \tfrac34\alpha\ell_{node} = 2.11\times10^{-15}$ m.
  Either size is about 300 times the $6\times10^{-18}$ m bound and about $10^5$ times the
  $1.6\times10^{-20}$ m bound banked on this branch. A static balance between the classical
  field and a cohesion, with the whole rest energy in those two, is excluded at its natural
  size. This is the Coulomb-energy problem of the companion note §1, reached from the other
  side.
- *Corpus.* It names this as an open hole:
  - `manuscript/ave-kb/common/the-abandoned-interior.md`:54: "Thread B — Poincaré's stress = the lock problem"

**"Saturation caps the core" (*checked: already excluded by the corpus's own test*).**

- *Mine.* If the saturation law put a ceiling on a static field, the field of one charge would
  reach it at $r = \sqrt\alpha\,\ell_{node} = 3.30\times10^{-14}$ m for a ceiling at the
  Schwinger field, and at $r = \alpha^{1/4}\ell_{node} = 1.13\times10^{-13}$ m for the corpus's
  yield field. The capped field outside would hold 4.3% or 1.2% of the electron's rest energy.
- *Measured, and already computed by the corpus.* Static fields well above the yield field
  exist inside heavy atoms, and the inverse-square law holds there. In one-electron uranium the
  innermost orbit has radius $5.75\times10^{-13}$ m, where the field is $4.0\times10^{17}$ V/m:
  3.5 times the corpus yield field and 0.30 of the Schwinger field. Its measured binding agrees
  with standard theory (from memory). The corpus ran this on itself:
  - `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:174: "The continuum static-E law does not merely violate windows at high Z — it has no solution at all."
  - `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:177: "It cannot be the vacuum's response to arbitrary static fields at atomic scales."
- So the corpus's standing position is that the saturation law does not act on static Coulomb
  fields. As a statement about the static field of a charge, "saturation caps the core" is
  excluded on the corpus's own evidence. If something limits the core, it is not that law, and
  it acts below about $10^{-19}$ m.
- *Standard, with one retrieved bound.* The one classical field law built to give a static
  charge a finite energy is Born and Infeld's (1934). It has the slowing sign Grant ruled on
  2026-12-21. To make the electron's whole mass it needs a field ceiling of
  $1.19\times10^{20}$ V/m (mine: 89.7 Schwinger fields) and a core of $3.5\times10^{-15}$ m.
  Measured light-by-light scattering puts that ceiling's scale above about 100 GeV (Ellis,
  Mavromatos and You, Phys. Rev. Lett. 118, 261802, 2017; retrieved today), which is more than
  a hundred million times higher in field. That route to a static finite core is excluded too.
  The corpus says the same of itself:
  - `manuscript/ave-kb/common/physics-lineage-map.md`:331: "B-I's original prize (finite STATIC self-energy) is exactly what SVE does NOT claim"

### 1.4 Does the balance have to be a motion? (*checked: the answer given is too strong*)

- *Standard.* Derrick's argument (1964): a field whose energy is only slope energy plus
  position energy has no static lump in three dimensions, because shrinking the lump always
  lowers its energy. The argument stops applying as soon as some energy GROWS when the lump
  shrinks. Known cases: a fourth-order slope term (Skyrme); the energy of a long-range field of
  the charge kind, which goes as $1/R$ (the magnetic monopole of gauge theory is the usual
  static example, from memory); a grain, which stops the shrinking at the cell size; and a
  steady turn in an internal angle, which is the motion route (arXiv:2602.12210, retrieved
  today, in paraphrase). The same paper reports that for one particular three-dimensional model
  the electromagnetic energy alone is not enough, so each case has to be computed.
- So motion is one way out of several. The theorem does not force it.
- *Corpus.* It holds the electron to be static, on three stated grounds:
  - `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/relativistic-inductor-newtonian-limit.md`:54: "The AVE electron is a static stable soliton in $d = 3$."
  - `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/relativistic-inductor-newtonian-limit.md`:68: "Any one of these three mechanisms is sufficient."
  The first of the three is a lattice floor at pitch $\ell_{node}$. After the 2026-12-21 ruling
  a grain stops the shrinking at the grain, not at $\ell_{node}$ (site-map note §3.7). The
  corpus's own ledger grades the whole item as not shown:
  - `manuscript/ave-kb/common/physics-lineage-map.md`:433: "Analytic balance exists; independent dynamical stabilization NOT demonstrated."
- *Corpus: the motion route has been tested and closed negative.*
  - `research/2026-07-08_electron-lock-arc_CLOSE.md`:50: "On a lossless (unitary / Axiom-3) substrate, nothing holds itself by a reactive mechanism."
  - `research/2026-07-08_electron-lock-arc_CLOSE.md`:83: "The electron, in AVE, is a static topological charge riding a dilatation mass, on a lossless medium that provides no additional binding."
  So "a trapped or rotating wave against a self-made wall" is not a new candidate. It is the
  one that failed on the engine, five ways, with the corpus's response law.
- *Standard (nonlinear waves, from memory).* A wave can trap itself only if the medium slows it
  where it is stronger. With the opposite sign a wave spreads. In three dimensions the trapping
  sign alone runs away to a point, and a response that saturates is what stops the run-away. A
  lossless medium with the right sign holds such patterns with no memory or hysteresis in the
  response (light pulses in glass fibre are the working example).
- *Mine: a question, not a claim.* The lock tests used the corpus kernel:
  - `research/2026-07-07_electron-lock-2bS1_RESULT.md`:78: "is anhysteretic — zero enclosed loop area — so reactive storage"
  and the corpus's electric-sector law has the sign Grant reversed on 2026-12-21:
  - `manuscript/ave-kb/common/two-engine-architecture-a027.md`:30: "Correct picture: wave speed RISES inside the saturated core"
  I have not checked whether any of the five negative results depends on that sign. Finding out
  needs an engine run, which needs Grant's GO. Nothing is proposed here.

### 1.5 Dynamic case: the back reaction is an impedance

- *Standard (antennas).* A source that shakes its surroundings feels them push back. The part
  of the push in step with its motion is a resistance: that energy leaves for good, as
  radiation. The part out of step is a reactance: that energy is lent to the nearby field and
  returned each cycle, and the source feels it as extra inertia or extra stiffness. For a short
  antenna of length $L$ the resistance is $789\,(L/\lambda)^2$ ohms. For a source of size $a$
  much smaller than its wavelength, the energy stored nearby exceeds the energy radiated per
  cycle by at least $(\lambda/2\pi a)^3$ (Chu 1948, from memory). A small source is almost all
  reactance.
- *Standard (history).* Lorentz worked out the force a moving charge feels from its own field.
  The first term is $-\tfrac43(U/c^2)$ times the acceleration: inertia, coming entirely from
  the reactive back reaction of the pattern's own field. The second term is the radiation
  drag. The factor $\tfrac43$ becomes 1 only when Poincaré's boundary stress is counted.
  This is Grant's sentence in the form physics already has it: inertia is the reactive back
  reaction of the surroundings on the pattern, and the books balance only with the boundary
  stress included.
- *What a permanent pattern needs.* Zero resistance at its own frequency. *Mine:* "small" is
  not enough. A charge wobbling with amplitude $a$ at the electron's own frequency radiates its
  whole rest energy in a time $3/[\alpha\,(a/\ell_{node})^2\,\omega_C]$. That is 2 nanoseconds
  for $a = 6\times10^{-18}$ m, 0.3 milliseconds for $1.6\times10^{-20}$ m, and $10^{19}$ years
  for a wobble of one Planck length. Unless the grain is near the Planck length, the motion
  must be of the kind that changes nothing outside: a steady turn in an internal angle, with
  the charge and current seen from outside constant in time (*standard:* the general condition
  for a moving charge distribution not to radiate, Goedecke 1964, from memory).
- Grant's spoken "reactance to reactance" is this requirement in three words.
- *Corpus.* It has the bias-then-small-signal picture of the electron, and an admitted gap on
  the dynamic back reaction:
  - `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/node-up-small-large-signal.md`:343: "The quiescent point: the electron as a SELF-BIASED multi-port LC circuit"
  - `manuscript/ave-kb/common/physics-lineage-map.md`:305: "HONEST GAP: no derived accelerated-soliton radiation-reaction ledger yet"

### 1.6 Small signals on the graded operating point (*checked: right, with two additions*)

- *Measured.* Near a mass, light sees an index $1 + 2GM/rc^2$: the delay and the bending are
  measured to a few parts in $10^5$ (from memory). Near a nucleus, light scatters off the
  static Coulomb field (from memory). Both are small waves on a graded background.
- *Wording.* "Second-order" means second order in the wave's amplitude, that is, in proportion
  to its energy density. *Standard (from memory):* empty space does no frequency doubling, so
  the response must be the same under reversal of the field. A single pre-loaded sphere contact
  is not: it is stiffer pushed than pulled. In a packing that odd part has to cancel between
  opposed contacts (hardware note §7).
- *Added (mine).* The two shifts differ in kind. The differential shift, light on light, is
  local: the index moves by $1.3\times10^{-29}$ or $2.3\times10^{-29}$ per J/m³ of field
  energy, on the spot. The common-mode shift, gravity, is not local: it adds up $1/r$
  contributions from everywhere, with coefficient $G/c^4 = 8.3\times10^{-45}$ m/J, so a region
  of size $L$ shifts the index by about $G u L^2/c^4$. The two are equal for a region about
  $4\times10^{7}$ m across. The hardware has to supply one channel that answers on the spot
  and one that spreads as $1/r$. Open, as in the hardware note's group C.

---

## 2. "There must be a minimum energy required to reach another voxel? Is that the quanta?"

**Answer given (summary).** There is no energy threshold, because low-frequency light
propagates without loss and electrons coast, so the barrier between cells must vanish or
average out. The quantum is action, $h$ per cycle. The candidate hardware reading is that only
a topologically complete turn can detach and travel. The open gap is that classical coupling
passes partial turns continuously, so the universality of $h$ is underived.

### 2.1 No threshold for waves (*checked: right*)

- *Measured (from memory).* Radio waves at 7.83 Hz travel round the Earth. Their quantum is
  $3.2\times10^{-14}$ eV. The speed of light does not depend on its strength or its frequency
  (hardware note A3).
- *Mine, in hardware terms.* A threshold to reach the next cell is a dead band: a gear train
  with backlash. Weak slow light says the backlash is zero, so the contacts are pressed
  together at rest. Open contacts would have to close first, which is a threshold: excluded.
  Contacts that just touch with no pre-load pass any push, but at a speed that rises with the
  strength of the push (as the sixth root of the force for spheres; Nesterenko, from memory):
  excluded. So a pre-load is required, and it is a new number unless derived (hardware note
  §7).

### 2.2 No threshold for patterns (*checked: right; the corpus's reason is not the standard one*)

- *Corpus.* It answers the cell-to-cell barrier by impedance matching:
  - `manuscript/ave-kb/vol2/appendices/app-b-paradoxes/peierls-nabarro-paradox.md`:12: "so there is no Peierls-Nabarro barrier and no dissipation"
- *Standard.* A lossless chain still has the barrier. What removes it is width. For a pattern
  of width $w$ on a grain of pitch $a$ the barrier falls as $e^{-\pi^2 w/a}$ (chain-model
  formula, from memory, as in hardware note B2). *Mine:* for $w/a = 64{,}000$ that is
  $10^{-274{,}000}$. For a pattern about one cell wide the same model gives a barrier near a
  thousandth of the pattern's rest energy (order of magnitude only: the formula is being pushed
  to its limit). For the electron that is of order a kilo-electron-volt, and electrons held in
  traps at a few kelvin, under a thousandth of an electron-volt, move freely (from memory).
- So after the ruling the barrier is gone IF the electron's pattern is spread over its own
  length, and is not gone if the pattern is a few cells across. This bears directly on
  question 1 of the companion note. Grant answered that question later the same day
  ("Pattern, which can only exists on surfaces of voxels"; recorded in
  `research/2026-12-21_surface-pattern-ruling-and-twist-question_note.md`), which puts the
  electron on the gliding side.

### 2.3 The quantum is action. What a cell sets is a maximum (*checked, with an addition*)

- *Standard.* The energy of a quantum is $hf$ and $f$ has no lowest value. The fixed thing is
  the product of energy and period.
- *Standard; arithmetic mine.* The energy that goes with a length $L$ is $\hbar c/L$: one
  radian of turn across $L$. Across $\ell_{node}$ that is 0.511 MeV, the electron's rest
  energy, by definition of $\ell_{node}$. Across ONE cell of size $d$ it is 33 GeV for
  $d = 6\times10^{-18}$ m, 12 TeV for $1.6\times10^{-20}$ m, and $1.2\times10^{19}$ GeV for the
  Planck length. That is the largest single quantum such a grain can carry.
- So if "reaching the next voxel" means a whole turn fitted inside one voxel, its energy is the
  top of the scale and not the bottom.
- *Measured.* The minimum energies that do exist are for making a new pattern that carries a
  count: 1.022 MeV for the lightest charged pair (audit note §5.3). The corpus has this figure:
  - `manuscript/ave-kb/vol1/dynamics/ch4-continuum-electrodynamics/photon-identification.md`:180: "is the minimum energy to saturate the lattice at two points"

### 2.4 The corpus's own derivation of whole lumps (Rule 10 row)

- `manuscript/vol_3_macroscopic/chapters/11_thermodynamics_and_entropy.tex`:196: "creating a hard amplitude ceiling"
- `manuscript/vol_3_macroscopic/chapters/11_thermodynamics_and_entropy.tex`:198: "U_{max}(\omega) = \frac{1}{2} C \, V_{snap}^2 \cdot \frac{\omega}{\omega_{max}} = \hbar\omega"
- `manuscript/vol_3_macroscopic/chapters/11_thermodynamics_and_entropy.tex`:201: "is not an axiom; it emerges from the saturation ceiling of the LC lattice."
- `manuscript/vol_3_macroscopic/chapters/11_thermodynamics_and_entropy.tex`:204: "Because the mode cannot hold a fractional quantum of energy"

Three checks (*mine*):

1. **Arithmetic.** With the stated $C = \varepsilon_0\ell$, $V_{snap} = m_ec^2/e$ and
   $\omega_{max} = 2c/\ell$, the left side is $\hbar\omega/16\pi\alpha = 2.73\,\hbar\omega$. The
   stated equality holds only if $16\pi\alpha = 1$. It is 0.367.
2. **The ceiling contradicts the sum.** Step 1 caps each mode at one $\hbar\omega$. Step 2 then
   sums over any number of quanta in the mode. With a cap of one, the average count comes out
   as $1/(e^{x}+1)$, which is not the measured black-body law $1/(e^{x}-1)$. And measured
   radio and laser modes hold enormous numbers of quanta.
3. **It leans on the pitch.** The mode count uses $\ell$ as the grain, which the 2026-12-21
   ruling removed.

So the corpus has no standing derivation of why energy comes in whole units. Listed, not
edited.

---

## 3. "Are those partial handoffs just the types of waves?"

**Answer given (summary).** Partial handoffs are the reactive near field, bound to the source:
static and induction fields, forces, the "virtual" exchanges. Whole detached turns are
far-field radiation quanta. Frequency is the turn rate, polarization is the turn axis, and a
strong classical wave is many whole turns in step. The standard part is the split into near
field and far field. The unproven part is that the far field comes only in whole turns.

### 3.1 The standard part (*checked: right*)

*Standard.* The field of an oscillating source has three terms.

| Term | Falls with distance as | What it does with energy |
|---|---|---|
| static | $1/r^3$ | lends and takes back each cycle; carries forces |
| induction | $1/r^2$ | lends and takes back each cycle |
| radiation | $1/r$ | carries it away for good |

They cross over at $r = \lambda/2\pi$. The same split appears on a line as standing wave
against travelling wave: a reflection coefficient of $+1$ or $-1$ makes the wave all standing,
which is pure reactance and no net power.

So in standard terms there are two types of wave here, bound and travelling. The direct answer
to Grant's question: in a classical medium, yes, a partial handoff is just an ordinary wave of
smaller amplitude, and that is exactly the difficulty, because a classical travelling wave can
deliver any amount.

### 3.2 Four corrections from measurement

1. **Polarization is the sense of the turn, not its axis.** The axis is always the direction of
   travel. There are two senses, and straight-line polarization is an equal mix of the two.
   *Measured:* each unit of light carries angular momentum $\hbar$ whatever its frequency (Beth
   1936, from memory). *Standard:* for a circular wave, energy divided by angular momentum is
   exactly $\omega$. So "energy in whole units of $hf$" and "angular momentum in whole units of
   $\hbar$" are one statement. That is the mechanical content of "one full turn".
2. **The line is not between near and far.** *Measured (from memory):* energy passed through
   the near field, with no travelling wave in between, still arrives in whole units. Two
   molecules a few nanometres apart pass one whole excitation between them (Förster 1948).
   Electrons hitting mercury atoms lose 4.9 eV at a time and nothing in between (Franck and
   Hertz 1914). The measured line is: energy lent and returned can be any amount; energy handed
   over for good is a whole unit, at any distance.
3. **A strong steady wave has no fixed count.** *Measured:* the count in a steady beam
   fluctuates by about its square root (shot noise). "Many whole turns in step" cannot mean a
   definite number marching together.
4. **In flight, one unit divides.** *Measured:* at a beam splitter one unit is never counted on
   both sides, and yet when the two paths are brought back together it interferes with itself
   (Grangier, Roger and Aspect, Europhys. Lett. 1, 173, 1986; citation retrieved today). So a
   whole turn cannot be an indivisible lump while it travels, and cannot be a divisible
   classical wave when it is counted.

---

## 4. Open target: "only whole turns detach"

**Status.** A suggestion put to Grant on 2026-12-21. Not a ruling. No mechanism is on record.
Entered beside "derive $h$" and "derive $\alpha$" in the hardware note (D1) and the audit note
(§5.5).

**Statement, as suggested.** Energy leaves a pattern for good only in whole turns. Partial
turns are lent to the surroundings and returned.

**Two targets, not one (*mine*).** That exchange comes in units at all, and in the same unit
for everything, is one target. How big the unit is against the medium's own unit of action
$e^2Z_0$ is another, and that one is $\alpha$ (audit note §5.4). "Whole turns" speaks to the
first only.

**What standard physics supplies.**
- In a chain of rotors with a periodic coupling, a whole turn is conserved, travels as a lump,
  and cannot split. A working example is a superconducting transmission line, where one whole
  turn of the phase travels as a pulse carrying exactly $h/2e$ of magnetic flux (from memory).
  There $h$ comes in through the superconductor. It is not derived from the line.
- The same chain also passes small waves of any energy. So whole turns give a whole-number
  count of lumps. They do not by themselves make ordinary waves exchange energy in units.

**Measured facts it must reproduce (acceptance tests).**

| | Fact | Source |
|---|---|---|
| W1 | The same unit $h$ from radio waves to gamma rays | standard |
| W2 | The black-body law, with no cap on the count in a mode | §2.4 |
| W3 | Angular momentum $\hbar$ per unit at every frequency | §3.2, item 1 |
| W4 | Whole units for handovers through the near field too | §3.2, item 2 |
| W5 | Square-root fluctuation of the count in a steady beam | §3.2, item 3 |
| W6 | One unit never counted twice, and one unit interfering with itself | §3.2, item 4 |

W6 is the same wall as requirement D2 of the hardware note. No hardware is known that passes
it, and none is offered here.

---

## 5. Conflicts with the corpus found in this check (Rule 10; listed, not edited)

| Corpus position | Where | What conflicts |
|---|---|---|
| Whole units of energy follow from the saturation ceiling | `11_thermodynamics_and_entropy.tex`:196–204 | Arithmetic off by $1/16\pi\alpha$; a cap of one per mode contradicts the sum and the black-body law; uses the pitch (§2.4) |
| No cell-to-cell barrier because the pattern is impedance-matched | `peierls-nabarro-paradox.md`:12 | Lossless chains keep the barrier; width over pitch is what removes it (§2.2) |
| The electron is static, held by any of three mechanisms | `relativistic-inductor-newtonian-limit.md`:54–68 | Mechanism 1 leans on pitch $=\ell_{node}$; the corpus ledger itself says stabilization is not shown (§1.4) |

Two items are the reverse: places where the corpus has ALREADY settled something the answer
given to Grant re-opened. The dynamical lock is closed negative (§1.4). The saturation law on
static fields is excluded (§1.3).

## 6. What this adds to the other notes on this branch

- **Hardware note.** D1 gets the open target of §4. B2's free-glide requirement gets the
  width condition of §2.2. Group C gets the local-against-$1/r$ distinction of §1.6.
- **Audit note.** §5.5 gets the open target, and the split into two targets.
- **Companion note.** It should have cited the corpus's own small-and-large-signal leaf and
  the corpus's exclusion of the saturation law for static fields. The second bears on its §2
  item 4: the knee cannot be a ceiling on a static field. A dated line is added there.

## 7. For Grant

1. Static or a motion? The corpus says static, and it closed the motion-lock negative, with
   the old sign of the response. Do you want the motion-lock looked at again on paper under
   your sign ruling? A re-run on the engine would need your GO.
2. Is "any amount can be lent and returned; only whole units are handed over for good" the
   right wording of the target, in place of "only whole turns detach"?
3. Answered while this note was being written: the electron is a pattern, not four cells
   (see §2.2). One thing then has to be said by the model: the pattern may be spread over
   $\ell_{node}$, but its charge is measured to sit inside about $10^{-19}$ m. What part of a
   spread pattern is the charge?

## 8. Arithmetic and sources

My arithmetic (plain evaluation, CODATA values): $\tfrac23\alpha\ell_{node} =
1.879\times10^{-15}$ m; $\tfrac34\alpha\ell_{node} = 2.113\times10^{-15}$ m;
$\sqrt\alpha\,\ell_{node} = 3.299\times10^{-14}$ m, field energy outside $\sqrt\alpha/2 =
0.0427$ of $m_ec^2$; $\alpha^{1/4}\ell_{node} = 1.129\times10^{-13}$ m, $\alpha^{3/4}/2 =
0.0125$; one-electron uranium: $a_0/92 = 5.752\times10^{-13}$ m, field $4.004\times10^{17}$ V/m
$= 3.542$ yield fields ($A^2 = 12.55$) $= 0.3026$ Schwinger fields; Born and Infeld:
$\Gamma(1/4)^2/6\sqrt\pi = 1.2360$, $r_0 = 1.2360\,\alpha\ell_{node} = 3.483\times10^{-15}$ m,
ceiling $e/4\pi\varepsilon_0r_0^2 = 1.187\times10^{20}$ V/m $= 89.7$ Schwinger fields; a
100 GeV scale is $(100\ \mathrm{GeV}/0.511\ \mathrm{MeV})^2 = 3.8\times10^{10}$ Schwinger
fields up to a convention factor of order one; whole-lump step:
$\tfrac12\varepsilon_0\ell\,(m_ec^2/e)^2 = m_ec^2/8\pi\alpha = 5.452\,m_ec^2$, times
$\omega\ell/2c$ gives $\hbar\omega/16\pi\alpha = 2.726\,\hbar\omega$; radiative drain rate
$(\alpha/3)(a/\ell_{node})^2\omega_C$ with $\omega_C = 7.763\times10^{20}$ s⁻¹:
$4.56\times10^{8}$ s⁻¹, $3.24\times10^{3}$ s⁻¹, $3.31\times10^{-27}$ s⁻¹ for $a =
6\times10^{-18}$ m, $1.6\times10^{-20}$ m, Planck length; $\pi^2\times64{,}000/\ln10 =
274{,}324$; $\hbar c/d = 32.9$ GeV, 12.3 TeV, $1.22\times10^{19}$ GeV; $h\times7.83$ Hz $=
3.24\times10^{-14}$ eV; index shift per unit energy density $(4\ \mathrm{or}\ 7)(\alpha/90\pi)
/u_c$ with $u_c = B_c^2/2\mu_0 = 7.75\times10^{24}$ J/m³; $G/c^4 = 8.26\times10^{-45}$ m/J;
$(2\pi/3)Z_0 = 789\ \Omega$.

Retrieved today: Ellis, Mavromatos and You, arXiv:1703.08450 (bound of about 100 GeV);
Grangier, Roger and Aspect, Europhys. Lett. 1 (4), 173–179 (1986), citation only;
arXiv:2602.12210, introduction, in paraphrase.

From memory, not retrieved today: von Laue's theorem; Poincaré's stress and Lorentz's
self-force; Derrick's argument and the ways round it other than the one retrieved; the
self-trapping sign and the role of saturation; Chu's limit; Goedecke's condition; the measured
binding in one-electron uranium; the delay and bending of light near the Sun; scattering of
light off a nuclear field; the absence of frequency doubling in empty space; Schumann
resonances; the sixth-root speed law for unloaded sphere chains; the chain-model barrier
formula; cold trapped electrons; Beth; Förster; Franck and Hertz; shot noise; the flux
quantum on a superconducting line.
