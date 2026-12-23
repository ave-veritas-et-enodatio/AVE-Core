# What could hold a pattern of the electron's size, with a store that gives way: the field alone at rest, the field alone in motion, and the field of a charge — PREREG

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Identities checked at random field
values, one-dimensional integrals, roots of fixed functions, the rank of a small table, and
published figures looked up. No engine code, nothing stepped in time, no relaxation by
repeated steps, no KB or manuscript edit, no claim minted, no matrix row, no status changed.

**What this is.** The frozen part of the step Grant chose. The model, the candidates and the
tests are committed before any of the tests is run and before anything is looked up outside
the corpus. The result goes in a separate note in a later commit. What was worked before
this commit is declared in §6: the design by head and pencil, and one arithmetic check of
the identities in item 8 there. The order of commits can show only that order.

**Grant's choice.** *Grant* (decision card, 2026-12-23 01:18Z): "Put it in as a measured
level", on the card "Choose how the electron's weight enters the model from here". The
card's text for that option: the electron's size becomes an input, as the speed of light
is; next a paper test is frozen of what could hold a pattern of that size with his slowing
sign; and this reopens a route the corpus closed in July. Spoken the same minute
(machine-transcribed; may be misheard): "I think we can treat the electron as a
calibration." and "Would it be analogous to the resonance frequency of a tuning fork?"

**What his choice covers, as I read it.** On this branch the electron's weight is an input.
It is no longer to be derived from the grain. The program's number, 206.768, is then a
ratio of two states of one object. The paper test below may reopen, on paper and on this
branch only, the question the corpus closed on 2026-07-08. It is not a ruling that any
holder exists, and it is not a GO for a run, the engine, an edit to an existing file, a PR
or a merge.

**Labels and tags.** *Grant*, *Mine*, *Standard*, *Exact*, *Corpus*: as in the other notes
on this branch. Names follow §9 of the equations note of 12-23: a store that **fills** and
a store that **gives way**. Kind: the law that ties the two field strengths to the two flux
densities at a point (local), and integrals of it over a whole pattern (global). Where: the
electron's scale, where the medium of this branch is a continuum and its bulk is Maxwell's
equations. How fast: static for candidates A and C; periodic at any rate for B; the law is
taken as instantaneous, which §9 flags. How strong: at the knee, by construction.

---

## 1. Claim

*Mine.* That in a medium whose stores give way at one measured level, something on the list
of §4 is held: it has a finite energy, a size fixed by the inputs, is not excluded by a
published measurement at the level it needs, and has a second state.

## 2. Model (frozen)

**Inputs.** The bulk's own (the speed of light $c$ and the impedance of free space, or
equally $\varepsilon_0$). One new input: a level $b$, a field strength in volts per metre,
at which the stores give way. Where a candidate needs them: the unit of charge $e$, which
the grain layer of this branch supplies as a whole-number count, and the unit of action
$\hbar$. The electron's length is $\ell = \hbar/m_ec$ and its rest energy $m_ec^2$. The
field at which a charge $e$ gains $m_ec^2$ over one length $\ell$ is $E_S = m_e^2c^3/e\hbar
= 1.3233\times10^{18}$ V/m; it is the corpus's snap voltage, 511 kV, over the electron's
length. The corpus puts the ceiling of its store that gives way at this level, and the
ceiling of its transverse store, which fills, at $\sqrt\alpha\,E_S$ (43.65 kV over the
same length). The companion note of today traces both, with the lines.

**The class of laws.** *Standard.* A law for the field that is lossless, local, holds no
length (it depends on the fields and not on their rates of change in space or time), and is
the same for every observer in uniform motion can depend on the fields only through

$$s = \tfrac12\varepsilon_0\,(E^2 - c^2B^2), \qquad p = \varepsilon_0\,c\;\mathbf E\cdot\mathbf B .$$

It is one function $L(s,p)$ with $L = s$ at weak field. Writing $L_s$, $L_p$ for its
slopes, and using units with $\varepsilon_0 = c = 1$ inside formulas:

$$\mathbf D = L_s\mathbf E + L_p\mathbf B,\qquad \mathbf H = L_s\mathbf B - L_p\mathbf E,\qquad u = \mathbf E\cdot\mathbf D - L,$$

with $u$ the energy density. The stress is $T_{ij} = -(E_iD_j + H_iB_j) + \delta_{ij}(\mathbf B\cdot\mathbf H + L)$,
the sum of the three pressures is $\Pi = -\mathbf E\cdot\mathbf D + 2\,\mathbf B\cdot\mathbf H + 3L$, and the momentum
density is $\mathbf D\times\mathbf B$.

**Why this class.** *Mine; his to overrule.* The bulk is Maxwell's and is the same for
every observer. A law at the electron's scale that was not would give the electron a rest
frame in the medium, and the electron's behaviour at speed is measured closely. The
corpus's own nonlinear wave equation is not of this class (it is one scalar equation); the
tests here are about the class and say so where the corpus is compared.

**Five laws.** $\beta^2 = \varepsilon_0b^2$ is the level as an energy density.

| | Law | $L$ | Kind |
|---|---|---|---|
| M | Maxwell | $s$ | control |
| F | fills | $\tfrac13\beta^2\,[1 - (1 - 2s/\beta^2)^{3/2}]$, so $L_s = \sqrt{1 - 2s/\beta^2}$ | the corpus's transverse form $\varepsilon_0S$ carried into the class; control for the sign |
| G1 | gives way, chord reading | $\beta^2\,[1 - \sqrt{1 - 2s/\beta^2 - p^2/\beta^4}\,]$ | at rest $D = \varepsilon_0E/\sqrt{1 - E^2/b^2}$: the corpus's $C_0/S$ law, which its data sheet reads as charge over voltage. It is Born and Infeld's law of 1934 |
| G2 | gives way, slope reading | $L_s = \arcsin(x)/x$ with $x = \sqrt{2s}/\beta$ for $s > 0$, and $\operatorname{arcsinh}(y)/y$ with $y = \sqrt{-2s}/\beta$ for $s < 0$; no $p$ | at rest $dD/dE = \varepsilon_0/\sqrt{1 - E^2/b^2}$: the same $C_0/S$ read as the slope. Not the corpus's reading; a control that shows the reading matters |
| Q | quartic, 4 to 7 | $s + (4s^2 + 7p^2)/8\beta^2$ | the first bend that quantum electrodynamics gives the vacuum (*Standard*, from memory; to be looked up); outside its range at strong field |

The corpus's data sheet says which reading it means: $Q = C_0V/S$, so $C_0/S$ is charge
over voltage, and the slope is $C_0/S^3$ (Sources). G1 is therefore the corpus's own
longitudinal law in field form, and its static case does not depend on how the law is
completed for moving observers. G2 is kept as a control.

**Three exact statements used.** *Standard; the algebra is mine and is checked by T1, T2
and A1.*

1. $u - \Pi = 4\,(sL_s + pL_p - L)$. Name it the trace, $\Theta$.
2. For a static pattern with no charge and no current anywhere, $\int\mathbf E\cdot\mathbf D\,d^3x = 0$
   (write $\mathbf E = -\nabla\varphi$ and use $\nabla\cdot\mathbf D = 0$) and
   $\int\mathbf B\cdot\mathbf H\,d^3x = 0$ (write $\mathbf B = \nabla\times\mathbf A$ and use
   $\nabla\times\mathbf H = 0$). Their sum is $\int L_s(E^2 + B^2)\,d^3x = 0$.
3. For a pattern with no charge that stays bounded and repeats in time, the average over a
   period of $\int\Pi\,d^3x$ is zero (the rate of change of $\int\mathbf x\cdot(\mathbf D\times\mathbf B)\,d^3x$
   is $\int\Pi\,d^3x$). So its energy is $W = \langle\int\Theta\,d^3x\rangle$.

For a law without $p$, $\Theta = 4\int_0^s t\,L_{ss}(t)\,dt$. So $\Theta \ge 0$ everywhere
when $L_s$ rises with $s$ (permittivity rising with the electric field: the store gives
way), and $\Theta \le 0$ everywhere when $L_s$ falls (the store fills).

**A small wave crossing a static electric field** $E_0$ at right angles. *Standard; the
algebra is mine.* Polarised along the field its speed squared is $c^2L_s/(L_s + E_0^2L_{ss})$.
Polarised across it, $c^2(L_s - E_0^2L_{pp})/L_s$.

**The field of a point charge** $Q$ at rest: $D = Q/4\pi r^2$ at every radius, by the
divergence law, and $E$ follows from $D = L_sE$.

## 3. Numbers held against

The electron's rest energy and length; the ratio 206.768; published lower limits on the
level of a law of the G1 form; the first bend of the vacuum in quantum electrodynamics.

## 4. The candidates (frozen)

| | Candidate | What would hold it |
|---|---|---|
| A | the field alone, at rest | its own bend |
| B | the field alone, oscillating or turning (the route closed in July; the flywheel) | its own bend |
| C | the field of a point charge, capped where the store gives way | the charge, which the grain layer supplies; the level caps the energy |
| E | the measured vacuum | what the level is, if the vacuum's own bend is the store |

## 5. Tests (frozen)

A line that can hold or fail:

- T1: "T1 one identity: for each of the five laws and 1,000 random pairs of field vectors inside the law's range, the energy density less the sum of the three pressures equals 4 (s L_s + p L_p - L) to a relative 1e-6, with the slopes of L taken by finite differences"
- T2: "T2 the same for every observer: for each of the five laws and the same field values, the energy flux E x H equals the momentum density D x B to a relative 1e-6"
- A1: "A1 nothing static without a charge: for each of the five laws and the same field values, E.D + B.H equals L_s (E^2 + B^2) to a relative 1e-6 and L_s is positive; with statement 2 of the model this leaves no static pattern of finite energy without a charge"
- B1: "B1 the sign decides: the trace 4 (s L_s + p L_p - L) is at or below zero at every sampled field value for the law that fills (F), and at or above zero at every sampled field value for the three laws that give way (G1, G2 and Q)"
- B2: "B2 where the pull is: under G1 the sum of the three pressures is negative for a pure electric field exactly when E exceeds (sqrt 3 / 2) b, and for a pure magnetic field exactly when cB exceeds (sqrt 3) b, each root found to 1e-9"
- B3: "B3 no size from the level alone: from the level, the speed of light and eps0 no length can be formed, shown by the rank of the table of unit exponents; with the unit of action added exactly one can, and with the unit of charge added exactly one can"
- W1: "W1 the sign of the speed: a small wave crossing a static electric field at right angles, polarised along the field, has speed squared L_s / (L_s + E0^2 L_ss) of c squared; it is below c at every sampled field for G1, G2 and Q; for F it is above c at every sampled field below b / sqrt 2, and at every sampled field above b / sqrt 2 the speed squared is negative, so that wave has no real speed"
- C1: "C1 the capped charge: under G1 the field energy of a point charge Q is N1 Q^2 / (4 pi eps0 r0) with r0^2 = Q / (4 pi eps0 b) and N1 = Gamma(1/4)^2 / (6 sqrt pi); the integral done numerically agrees with the closed form to 1e-10"
- C2: "C2 which laws can carry a point charge: the flux density a law can hold is unbounded for G1 and Q, and bounded for G2 at (pi/2) eps0 b and for F at eps0 b / 2, each bound found numerically to 1e-9; so a point charge has no static field inside sqrt(2/pi) r0 under G2 and none inside (sqrt 2) r0 under F"
- C3: "C3 one state only: under G1 and under Q the flux density rises with the field at every field value sampled, so the round static field of a given charge is unique and has no second state"
- C4: "C4 against measurement: the level that makes the capped charge of G1 weigh the electron's rest energy, b = E_S / (N1^2 alpha), lies at or above the published lower limit on the level of a law of the G1 form"

A line that is reported, with no pass or fail:

- W2: "W2 report: the power n in speed = c (1 - E0^2/b^2)^n for a small wave crossing a static electric field, for each polarisation under G1, G2 and F, fitted at small field and checked at half the level; beside the corpus data sheet's 1/4 for its shear speed and the 3/4 that the slope C_0/S^3 gives with the inductance unchanged"
- B4: "B4 report: the length (hbar c / (eps0 b^2))^(1/4) and the energy (hbar c)^(3/4) (eps0 b^2)^(1/4) that the level and the unit of action define, in units of the electron's length and rest energy, at b = E_S, at b = sqrt(alpha) E_S and at the level of C4"
- B5: "B5 report: along a family of one shape the energy goes as the turning momentum to the power 3/4, and the capped charge's energy as the charge to the power 3/2; the ratio of turning momenta and the ratio of charges that 206.768 would need"
- C5: "C5 report: the capped charge's energy over the electron's rest energy under G1 at b = E_S and at b = sqrt(alpha) E_S, and its radius r0 over the electron's length at those two levels and at the level of C4"
- C6: "C6 report: the number N_Q that stands for N1 under the quartic law Q; the energy N_Q (45 pi alpha / 4)^(1/4) of a point charge e, in units of the electron's rest energy, when Q's level is the one quantum electrodynamics gives its first bend; and the published figure for the same quantity if one is found"
- E1: "E1 report: the level of a G1 law whose first bend equals that of quantum electrodynamics, sqrt(45 pi / (4 alpha)) E_S for the first invariant and sqrt(45 pi / (7 alpha)) E_S for the second, beside the level of C4; and the ratio of the slowing of the two polarisations under G1 and under Q"
- E2: "E2 report: the published limits found on the level of a law of the G1 form, from the spectrum of hydrogen and from light scattering off light, with their sources; and the state of direct measurement of the vacuum's own bend"

The rule for the whole step:

- S1: "S1 HOLDER FOUND IN FORM if some candidate, with a law that gives way and the inputs b, e and hbar only, has all four: a finite energy, a size fixed by the inputs, no exclusion by a published measurement at the level it needs, and a second state of the same object; otherwise NOT FOUND, with what each candidate lacks"

**Fixed details.** Field values for T1, T2, A1 and B1: components drawn evenly from $-0.6$
to $0.6$ of the level, kept when inside the law's range (for F and G2, $2s < 0.98\,\beta^2$;
for G1, $1 - 2s/\beta^2 - p^2/\beta^4 > 0.02$). W1 and C3: fields from 0.01 to 0.99 of the
level for F, G1 and G2 and from 0.01 to 100 times the level for Q, two hundred values each.
The three levels named in B4 and C5 are: $E_S$, the corpus's level for its store that gives
way; $\sqrt\alpha\,E_S$, the corpus's level for its other store, reported because it was
asked about and used by no test; and the level of C4.
A limit quoted as a mass $M$, with the level equal to $M^2$ in the natural units of
particle physics, converts as $b = \sqrt{4\pi\alpha}\,(M/m_e)^2\,E_S$; the source's own
convention is to be checked against this before C4 is decided.

## 6. What I already know or have noticed (declared before freezing)

*Worked by head and pencil while designing this step. The script and the look-ups are
there to check them.*

1. The trace is positive for a store that gives way and negative for one that fills. My
   first pass had the sign reversed (I wrote $L - sL_s$ for $sL_s - L$) and I corrected it
   from the energy density of Maxwell's law. So B1's outcome is expected, and T1 is the
   guard on the algebra.
2. Statement 2 kills candidate A for every law with $L_s > 0$. So A1's outcome is expected.
3. For G1: the thresholds of B2; the wave speed $c^2(1 - E_0^2/b^2)$ for both
   polarisations; the energy of the capped charge with $N_1 = 1.2360$ and the level
   $b = 89.69\,E_S = 1.187\times10^{20}$ V/m that makes it $m_ec^2$ (Born's own figure,
   from memory); the energies $N_1\sqrt\alpha = 0.1056$ and $N_1\alpha^{3/4} = 0.0309$ of
   $m_ec^2$ at the corpus's two levels.
4. For E1: the levels $69.6\,E_S$ and $52.6\,E_S$. They are within a factor of 1.3 to 1.7
   of the level in item 3. The two scale differently with $\alpha$ and would be equal at
   $\alpha = 1/82.5$, so the nearness is a fact about the value of $\alpha$. **Reach is not
   a test.**
5. For C6: the energy is $N_Q\times0.7126$ of $m_ec^2$ with $N_Q$ of order one and not yet
   computed. So it will land within a factor of a few of the electron's rest energy. From
   memory, not retrieved: Costa, Gitman and Shabad computed this energy and found it about
   twice the electron's rest energy. By the rule above this is arithmetic. The quartic law
   is far outside its range at the fields involved.
6. Published limits, from memory, not retrieved: Soff, Rafelski and Greiner (1973), from
   hydrogen-like spectra, $b > 1.7\times10^{22}$ V/m; Ellis, Mavromatos and You (2017),
   from light scattering off light at the LHC, $M \gtrsim 100$ GeV, which by the conversion
   above is about $1.5\times10^{28}$ V/m. Either is far above $1.187\times10^{20}$ V/m, so
   I expect C4 to fail.
7. For B5: $3^{3/4} = 2.28$; the ratio of turning momenta needed is $206.768^{4/3}$, about
   1,220; the ratio of charges needed is $206.768^{2/3}$, about 35.
8. From reading the corpus's vacuum data sheet today, before freezing (the companion note
   has the lines): its $C_0/S$ is charge over voltage, with level 511 kV; its transverse
   law $\varepsilon_0S$ has level 43.65 kV, and that level is stated and not derived;
   $V_{yield} = m_ec^2/\sqrt{4\pi\varepsilon_0\hbar c}$ exactly. Under F at the level
   $\sqrt\alpha\,E_S$ a charge $e$ has no static field inside $\sqrt2\,\alpha^{1/4} =
   0.413$ of the electron's length. The data sheet's shear speed falls as the power 1/4;
   G1 gives 1/2 for both polarisations by my algebra; the slope $C_0/S^3$ with the
   inductance unchanged gives 3/4. So W2's outcome for G1 is expected. For one cell with
   $C = \varepsilon_0\ell$ and $L = \mu_0\ell$: the capacitor at 43.65 kV holds $m_ec^2/8\pi$,
   the inductor at the data sheet's 124.4 A holds $2\pi\alpha\,m_ec^2$, and a store that
   gives way holds $E_0(1/S - 1)$ with no largest value. None of these is a test here.
9. Two slips found while reading and corrected before freezing. C2's bound for F is
   $\varepsilon_0b/2$; my draft had $2\varepsilon_0b/3\sqrt3$. And W1 as first drafted said
   the wave along the field is faster than light under F at every field; by my algebra its
   speed squared is $c^2(1-A^2)/(1-2A^2)$, which has no real value past $A = 1/\sqrt2$, the
   same point at which F's flux is largest. The data sheet says the same of its own
   transverse law (chapter 5, the eigenmode note).
10. *Corpus.* It closed "nothing holds itself by a reactive mechanism" on 2026-07-08, and
   its own test of its wave equation, which has the sign that speeds waves, dispersed. It
   excluded its kernel used statically as a claim down to atomic scales. Lines in Sources.

## 7. What I expect, written before computing (*Mine*)

| Line | Expectation |
|---|---|
| T1, T2, A1 | hold; if one fails the algebra of §2 is wrong and nothing is reported from it until it is right |
| B1 | holds |
| B2, B3, W1 | hold |
| W2 | G1: 1/2 for both polarisations. G2 and F: along the field a power that is not a single number away from small field; across the field no change, since neither holds the second invariant |
| C1, C2, C3 | hold |
| C4 | **fails**, by about eight orders of magnitude in the level |
| C6 | $N_Q$ between 1 and 3; the energy between 0.7 and 2 of $m_ec^2$ |
| S1 | NOT FOUND. A does not exist. B is allowed by its sign only for a store that gives way, has no size from the level alone, and its existence is not shown on paper. C exists under G1 and Q with one state only, and under G1 the level it needs is excluded |

## 8. Method (frozen)

- A short script: random field values with a fixed seed; slopes of $L$ by central
  differences; the integrals by a high-precision quadrature; roots by bisection; the unit
  table's rank by exact arithmetic.
- Look-ups after this note is committed: the sources of §6 items 5 and 6, the standard form
  of the vacuum's first bend, and the state of its direct measurement. Short quotations
  only, with the source named.
- Every figure in the result note is filled from stored output by script.

## 9. What this does not attempt, and its limits

- **Whether a held oscillating or turning pattern exists** under a law that gives way.
  That needs the field equations solved in three dimensions, by relaxation or by stepping
  in time, and either needs his GO. This step settles only what the exact identities
  settle.
- A pattern with both a charge and a turning part. Quantum corrections. The link from the
  grain layer's count to the unit $e$.
- **The law is taken as instantaneous.** The vacuum's measured-theory bend is a
  low-frequency one, made by the electron itself. A level set by it is the same input as
  the electron's weight and explains nothing by being put in; that is what "measured
  level" means in his choice.
- The corpus's scalar wave equation is not in the class of §2. Where a result here agrees
  with a corpus result, that is agreement between two different models.

## Sources

Corpus lines (none edited), checked against `main` @ `73e324b5ab`:

- `manuscript/ave-kb/vol1/dynamics/ch4-continuum-electrodynamics/master-equation.md`:90: "the **longitudinal-A1 bond compliance** $C_{eff} = C_0/S \to \infty$ (the stretch-reactance softening at yield)"
- same file :90: "Note: the wave speed *increases* as permittivity drops (thinner dielectric $\to$ faster propagation)"
- same file :108: "a seeded sech does NOT self-focus into a persistent bound core on the native K4 stencil (WITH c_eff(V))"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/biquaternion-complex-coupled-network-equations.md`:99: "C_{eff}(V)=\frac{C_0}{S(A_V)}"
- same file :101: "L_{eff}(I)=\frac{L_0}{S(A_I)}"
- `manuscript/vol_9_vacuum_datasheet/chapters/03a_device_circuit_models.tex`:42: "since $Q = C_0 V/S(V)$"
- same file :41: "the constitutive metric-varactor law (A1 divergent, keyed $V_{snap}$)"
- `manuscript/vol_9_vacuum_datasheet/chapters/05_ac_electrical_characteristics.tex`:311: "the divergent $C_0/S$ form is A1's, keyed on"
- same file :552: "$c_{shear} = c_0\,(1-A^2)^{+1/4}$"
- same file :460: "It is a properly-posed open question"
- `research/2026-07-08_electron-lock-arc_CLOSE.md`:51: "nothing holds itself by a reactive mechanism"
- same file :34: "a lossless tank beats, it does not bind"
- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:177: "as a UNIVERSAL claim down to atomic scales"

Branch notes: `research/2026-12-23_where-the-43-kv-level-comes-from-and-what-the-vacuum-data-sheet-gives_note.md`
(the companion note: where the corpus's levels come from and what its data sheet gives);
`research/2026-12-23_stock-take-after-ten-steps-on-the-contact-pattern-medium_note.md`
(route R2); `research/2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md`
(§9, names); `research/2026-12-23_flywheel-saturation-network-equations-and-mapping-to-known-physics_note.md`
(the corpus's two signs; the yield level as an identity).

Constants: $\alpha^{-1}$ = 137.035999177, $\hbar/m_ec$ = 3.8615926744e-13 m and $m_ec^2$ =
0.51099895069 MeV (CODATA 2022, retrieved 2026-12-22).
