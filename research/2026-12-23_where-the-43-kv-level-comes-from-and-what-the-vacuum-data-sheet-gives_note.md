# Where the 43.65 kV level comes from, whether this branch uses it as the corpus does, and what the Volume 9 vacuum data sheet gives that applies here — NOTE

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** reading of the corpus, and arithmetic on its listed values. No engine code,
nothing stepped in time, no KB or manuscript edit, no claim minted, no status changed.
Everything marked *Mine* is a suggestion and not a ruling.

**Grant's questions.** Spoken, machine-transcribed, may be misheard:

- 2026-12-23 01:27Z: "Wouldn't 43.65 kV just be the maximum of the capacitance of the voxel?
  And mass just the maximum of the inductance of it?"
- 01:27Z: "Maybe that is just the saturation voltage, but look at where it's actually
  derived or formulated. Does that make sense from maybe E to here? That we're using it
  the same way, or did you just use that number because we have it?"
- 01:29Z: "What does the Volume 9 vacuum data sheet tell us, especially around any sort of
  equations that are in it that could be directly applied here to help us get forward?"

**Labels and tags.** *Grant*, *Mine*, *Standard*, *Exact*, *Corpus*: as in the other notes
on this branch. Names follow §9 of the equations note of 12-23: a store that **fills** and
a store that **gives way**. Kind: a level on the curve of one store (local), and the energy
one cell's stores hold (local, lumped). Where: one cell of length $\ell_{node}$, which by
his ruling of 12-21 is the electron's own length. How fast: static, except where a wave
speed is named. How strong: from small signal up to each store's ceiling.

---

## 0. The short answers

1. **It is not derived anywhere in the corpus.** 43.65 kV is written as $\sqrt\alpha$ times
   511 kV, and the corpus says in its own words that this is a calibration and that the
   $\sqrt\alpha$ is imported (§1).
2. **What the number is, exactly:** the electron's rest energy divided by the natural unit
   of charge built from $\hbar$, $c$ and $\varepsilon_0$. Written that way it holds neither
   $e$ nor $\alpha$. It is one number made from the electron's weight and constants the
   medium already has (§2).
3. **The corpus gives it three jobs that do not agree** (§3): the ceiling of the transverse
   store, a small-signal mark where nothing happens, and the wall of the electron's cage.
4. **This branch did not use it the way the corpus does, and yes, partly because it was
   there** (§4). The stock-take leaned on it as the level a held pattern would sit at. The
   corpus's store with his slowing sign has its ceiling at 511 kV; its 43.65 kV belongs to
   the store with the other sign.
5. **The data sheet has five things that apply directly** (§5). The most useful: it reads
   its $C_0/S$ law as charge over voltage, which settles a choice the frozen test had left
   open, and it puts that law's level at 511 kV. Applied to a point charge, that law at
   that level gives a field energy of 0.106 of the electron's rest energy (§5, §7).
6. **His picture of two maxima, in the data sheet's own numbers** (§6): the cell's
   capacitor at 43.65 kV holds exactly $m_ec^2/8\pi$, 4.0% of the electron. Its inductor
   at the ceiling current of 124.4 A holds $2\pi\alpha\,m_ec^2$, 4.6%, by the small-signal
   formula. With the data sheet's own law for a store that gives way, the stored energy has
   no maximum. A ceiling fixes a voltage or a current. It does not fix a weight.

## 1. Where the corpus gets 43.65 kV

*Corpus.* Step by step, with the lines in Sources:

1. $V_{snap} = m_ec^2/e = 511.0$ kV. This is the electron's rest energy written as a
   voltage. The corpus labels it definitional.
2. $V_{yield} = \sqrt\alpha\,V_{snap} = 43.65$ kV. In the code it is one line, the product.
3. The manuscript's statement of it (Volume 4, chapter 11) says it is "rigorously and
   geometrically derived" and then gives one sentence, that the step from one dimension to
   three requires "the exact dielectric saturation bound set by the Fine-Structure
   Constant", followed by the product. No steps are shown.
4. The vocabulary register's entry for the pair, adjudicated 2026-06-30, says both
   voltages are "CALIBRATION, not derived", with the $\sqrt\alpha$ "the imported
   $\alpha$-echo".
5. The strain-registers leaf (Ruling 12, 2026-07-15) gives the $\sqrt\alpha$ a reading: it
   is the mark on the curve where the strain squared equals $\alpha$. It says this is
   "RULED, not derived", and that "nothing yields" there; the name is legacy.
6. The data sheet's calibration chapter says the same: "The chord is the yield's
   existence; the echo is its placement at 43.65 kV", and gives as the reason that "the
   charge is $e = \sqrt\alpha$ in natural units".

So the trace ends in a statement and a ruled convention. There is no derivation to check.

## 2. What the number is

*Exact; standard constants; the reading is mine.* Step 6 above is the key. Write
$q_P = \sqrt{4\pi\varepsilon_0\hbar c} = e/\sqrt\alpha = 11.706\,e$ for the natural unit of
charge. Then

$$V_{yield} = \frac{m_ec^2}{q_P}, \qquad V_{snap} = \frac{m_ec^2}{e},$$

an exact identity. Three equal ways to say it:

- the electron's rest energy per natural unit of charge, with no $e$ and no $\alpha$ in it;
- the geometric mean of 511 kV and 3.729 kV, where 3.729 kV $= \alpha V_{snap}$ is the
  potential of one electron charge at a distance of one electron length;
- as a field over one length, $\sqrt\alpha$ times the field $E_S$ at which a charge $e$
  gains $m_ec^2$ over $\ell_{node}$. The Coulomb field of a charge $e$ reaches this at
  $0.292\,\ell_{node}$, and reaches $E_S$ itself at $0.0854\,\ell_{node}$.

With the electron's weight an input (his choice of 01:18Z), this number says nothing the
inputs do not already say. The flywheel note of 12-23 (§3.2) found the same thing from the
energy side: its energy density is $m_ec^2/8\pi\ell_{node}^3$ with no $\alpha$.

## 3. The three jobs the corpus gives it

*Corpus.*

| Job | What it says | Where |
|---|---|---|
| a. Ceiling of the transverse store | permittivity $\varepsilon_0S(V/V_{yield})$ falls to zero at 43.65 kV; the store **fills**; light's phase speed rises | data sheet ch. 5 :302, :340; `constants.py` :503 |
| b. A small-signal mark | the curve is normalised to 511 kV and 43.65 kV is the point where $S = \sqrt{1-\alpha} = 0.996$; below it the corrections are smaller than $\alpha$ | data sheet ch. 2 :34, :82; strain-registers :72 |
| c. The electron's cage | the transverse turning "self-traps" there and makes the mirror that holds the electron, with the mass store sitting inside at a strain of $\sqrt\alpha$ | data sheet ch. 7 :68; vocabulary register :751 |

Where they disagree, in the corpus's own lines:

- Job a puts $S = 0$ at 43.65 kV. Job b puts $S = 0.996$ there. Chapter 2 of the data
  sheet says at :18 that every rating in its table is where the curve "reaches zero", and
  at :34 that this one has $S = 0.996$.
- Job c's cage is on the transverse store in chapter 7 (:68) and on the longitudinal store
  in chapter 5 (:121). Chapter 7 marks the build "PENDING/open --- not asserted here".
- Chapter 10 (:58) writes the store that gives way, $C_0/S$, with its level at 43.65 kV.
  Chapter 5 (:311) says that form belongs at 511 kV, "never the reverse", and flags the
  other usage (:486). A KB leaf carries the same tangle as open for his ruling
  (node-up leaf :255).
- The lock arc closed on 2026-07-08 with "nothing holds itself by a reactive mechanism".
  Job c is a pattern held by a mirror of its own making.

The equations note of 12-23 (§9) already listed the stores and their signs. What is new
here is that the level itself has no derivation, and that job b exists.

## 4. Did this branch use it the same way

*Mine.* No, and his suspicion is partly right.

- The flywheel note of 12-23 (§3.2) balanced a pattern against it and found the electron's
  size and weight come back exactly. That note said this "is an identity and not a result".
- The stock-take (route R2) then spoke of "an equation that is valid near the yield level"
  as what a held pattern needs. That took the level as the place a pattern is held. The
  reason was that it is the corpus's named knee and equals the electron's weight by
  identity. That is "because we have it".
- In the corpus, the store with the sign he ruled on 12-21 (waves slow; the store gives
  way) has its ceiling at 511 kV for voltage and 124.4 A for current. The 43.65 kV level
  belongs to the store that fills, which speeds waves, and which an exact identity says
  cannot hold a pattern (the frozen test of today, line B1, checks this).

What the frozen test does about it: the level $b$ of the store that gives way is left
free, and the test asks what it must be and whether measurement allows it. Figures are
reported at three named levels: $E_S$ (the corpus's level for that store), $\sqrt\alpha\,E_S$
(the corpus's level for the other store, kept only because it was asked about), and the
level the capped charge needs. No test depends on 43.65 kV.

## 5. What the Volume 9 vacuum data sheet gives

*Corpus for the first three columns; the last column is mine.* The data sheet is nineteen
chapters at `manuscript/vol_9_vacuum_datasheet/chapters/`. It says of itself that it
re-derives nothing and points to canonical leaves. Lines are in Sources.

| | The data sheet says | Sign and level | Against this branch |
|---|---|---|---|
| 1 | One cell: $L_{cell} = \mu_0\ell_{node}$, $C_{cell} = \varepsilon_0\ell_{node}$ (ch. 10 :36) | small signal | Maxwell's two constants times one length. Agrees with the branch's bulk. The length is the electron's, not the grain (his ruling of 12-21) |
| 2 | Longitudinal store, large-signal reading: $Q = C_0V/S(V/V_{snap})$, so $C = Q/V = C_0/S$; small-signal reading $dQ/dV = C_0/S^3$ (ch. 3a :41, :42; ch. 5 :338, :339) | **gives way**; ceiling on the voltage at 511 kV; slower | **Applies directly.** It is law G1 of the frozen test, and it settles that $C_0/S$ is charge over voltage and not the slope. Level: $E_S$, not 43.65 kV |
| 3 | Transverse store: $\varepsilon = \varepsilon_0S(V/V_{yield})$ (ch. 5 :340) | **fills**; ceiling on the flux; 43.65 kV; faster | It is law F of the frozen test, the control with the sign he ruled against |
| 4 | Inductor: $L = L_0/S(I/I_{max})$, $I_{max} = ec/\ell_{node} = 124.4$ A (ch. 10 :58) | **gives way**; ceiling on the current; slower | Right sign. The magnetic half of the same kind of law as row 2 |
| 5 | Three speeds under load: the phase speed of light $c_0(1-A^2)^{-1/2}$ rises; the "shear" speed, which it names the matter clock, $c_0(1-A^2)^{+1/4}$ falls to zero (ch. 5 :551, :552) | both signs at once, in two sectors | **Applies directly.** The falling one is his ruled sign. Its power is 1/4. Law G1 made the same for every moving observer gives 1/2. Row 2's small-signal reading with the inductance unchanged gives 3/4. Three different powers for one slowing: a number that can be checked |
| 6 | The electron as a tank: resonance $\omega_C\,S(A_0)$, quality $1/\alpha$, mirror reflecting $1-\alpha$ of the power (ch. 5 :128, :165) | calibrated | Cannot be a test. The data sheet says the $1-\alpha$ "is a re-expression of that calibration identity" |
| 7 | The electron's operating point: cage at 43.65 kV, mass store inside at strain $\sqrt\alpha$, "PENDING/open" (ch. 7 :68) | see §3 | The corpus's picture of the holder, without the build. The frozen test asks the same question where exact identities can answer |
| 8 | "Characteristic not specified": whether row 2's law near 511 kV depends on how fast it is driven (ch. 5 :460) | open | **Applies directly.** The same limit as §9 of the frozen test. A stepped calculation would settle it and needs his GO |
| 9 | Calibration: $m_e$, equally $\ell_{node}$, "is an input by construction"; live count of inputs three, $\{m_e, \alpha, G\}$ (ch. 19 :72 and its closing section) | | Agrees with his choice of 01:18Z. The data sheet already treats the electron's weight as a calibration |
| 10 | Light in a static electric field, from row 3: index change $-\tfrac14A_V^2$ across the field and $-\tfrac34A_V^2$ along it, both faster (ch. 5 :409) | fills; 43.65 kV | Opposite in sign to the standard result for the vacuum (both slower, in the ratio 4 to 7; from memory, to be looked up after the frozen test is committed). Line E1 of the frozen test reports the ratio for the laws that give way |

**What could move the work forward** (*Mine*):

- Row 2 turns the frozen test's main candidate from an outside law into the corpus's own
  longitudinal law at the corpus's own level. Its static field for a point charge $e$ is
  finite at the centre, with a core of radius $\sqrt\alpha\,\ell_{node} = 0.0854\,\ell_{node}$
  and a field energy of $N_1\sqrt\alpha\,m_ec^2 = 0.1056\,m_ec^2$ (54.0 keV), with
  $N_1 = \Gamma(\tfrac14)^2/6\sqrt\pi = 1.2360$. That is a tenth of the electron. For the
  field energy to be the whole rest energy the level must be $89.69\,E_S$, which is 45.8 MV
  across one length. Whether measurement allows a level that low is line C4 of the frozen
  test. *These figures were worked before the frozen test was committed and are declared
  in it.*
- Row 3 at its own level cannot carry the flux of a charge $e$ inside
  $\sqrt2\,\alpha^{1/4}\ell_{node} = 0.413\,\ell_{node}$: a store that fills has a largest
  flux. The corpus's own leaf already excludes that law used statically down to atomic
  scales (the stock-take's Sources).
- Row 5 gives a sharp difference between the data sheet and any law that looks the same to
  every moving observer: the power of the slowing.
- Rows 6, 7 and 9 cannot supply a test. They are calibrated, pending, or inputs.

## 6. His two maxima, in the data sheet's numbers

*Exact arithmetic on row 1's cell; the reading is mine.* One cell, taken alone.

| Quantity | Value | In units of $m_ec^2$ |
|---|---|---|
| capacitor at 43.65 kV, $\tfrac12C_{cell}V_{yield}^2$ | 20.3 keV | $1/8\pi = 0.0398$, no $\alpha$ |
| capacitor at 511 kV, by the small-signal formula | 2.79 MeV | $1/8\pi\alpha = 5.45$ |
| inductor at 124.4 A, by the small-signal formula | 23.4 keV | $2\pi\alpha = 0.0459$ |
| ceiling voltage over ceiling current, $V_{snap}/I_{max}$ | 4,108 Ω | $\hbar/e^2 = Z_0/4\pi\alpha$, not $Z_0$ |
| one charge $e$ on the cell's capacitor, $e/C_{cell} = Z_0I_{max}$ | 46.86 kV | $4\pi\alpha\,V_{snap}$ |
| a cell holding $m_ec^2$ in equal shares, small-signal | 154.7 kV and 410.7 A | 3.30 times the ceiling current |

Reading:

- **43.65 kV as the capacitor's maximum.** At that voltage the cell's capacitor holds 4.0%
  of the electron's rest energy. One electron charge on the cell's capacitor makes
  46.86 kV, which is 7% above 43.65 kV. The two are different formulas ($4\pi\alpha$ and
  $\sqrt\alpha$ of 511 kV) and would be equal only if $1/\alpha$ were $16\pi^2 = 157.9$.
  **Reach is not a test**; this is recorded as a near miss and nothing is built on it.
- **Mass as the inductor's maximum.** The two ceilings are not a matched pair: their ratio
  is 4,108 Ω and not 377 Ω, so by the small-signal formulas the capacitor at its ceiling
  holds 119 times what the inductor holds at its own.
- **A store that gives way has no largest energy.** With row 2's or row 4's law the stored
  energy is $E_0\,(1/S - 1)$ and grows without limit as the ceiling is approached. For the
  inductor $E_0 = L_{cell}I_{max}^2 = 4\pi\alpha\,m_ec^2$, and the energy passes $m_ec^2$ at
  99.65% of the ceiling current. For the capacitor $E_0 = m_ec^2/4\pi\alpha$, and it passes
  $m_ec^2$ at 205 kV, 40% of the ceiling. The inductor's law is the law of a body nearing
  the speed of light: the ceiling is on the current, and the energy is free.
- So his picture is right in form for a store that gives way, **mass as energy held
  against a ceiling on the current**, and it is the row with his ruled sign. What it does
  not supply is the weight. Something else must fix how close to the ceiling the pattern
  sits. In the corpus that something is the strain $\sqrt\alpha$ of job c, which is the
  imported number of §1.

## 7. What changes in the frozen test

*Mine.* The frozen test of today had not been committed when this was read, so these went
into it before freezing:

1. The corpus's $C_0/S$ is charge over voltage (row 2). Law G1 is therefore the corpus's
   own reading and G2 is kept as a control for the other reading.
2. The corpus's level for the store that gives way is $E_S$ (511 kV across one length).
   The level $\sqrt\alpha\,E_S$ is labelled as the other store's.
3. One report line added: the power of the slowing under each law, beside the data sheet's
   1/4.
4. A slip corrected: the largest flux the store that fills can hold is $\varepsilon_0b/2$.
   The draft had $2\varepsilon_0b/3\sqrt3$.
5. The identities of §2 and §6 are declared there as known before freezing.

## 8. His to rule

- Which of the three jobs 43.65 kV has, if any. The corpus's own flag on this is open.
- Whether the level of the store that gives way is to be taken as $E_S$, as the data sheet
  has it, or left for measurement to bound, as the frozen test does.
- Whether "mass as energy held against a ceiling on the current" (§6) is the reading he
  means. If so the question for the next step is what fixes the operating point, since the
  ceiling does not.

## Sources

Corpus lines (none edited), checked against `main` @ `73e324b5ab`:

- `src/ave/core/constants.py`:505: "V_YIELD: float = np.sqrt(ALPHA) * V_SNAP"
- same file :503: "When a localized topological voltage exceeds V_yield, the vacuum LC"
- `manuscript/vol_4_engineering/chapters/11_experimental_falsification.tex`:298: "To transition from the 1D soliton yield into the 3D macroscopic kinetic yield threshold, the exact dielectric saturation bound set by the Fine-Structure Constant is required"
- same file :296: "In AVE, it is rigorously and geometrically derived."
- `manuscript/ave-kb/common/vocabulary-register.md`:753: "BOTH are **CALIBRATION, not derived**"
- same file :751: "the **transverse Cosserat ($T_2$) self-trap wall** (Grant 2026-06-30 ruling)"
- `manuscript/ave-kb/common/strain-registers.md`:16: "RULED, not derived"
- same file :72: "nothing yields at $A=\sqrt\alpha$"
- `manuscript/vol_9_vacuum_datasheet/chapters/19_calibration_parameter_justification.tex`:87: "The chord is the yield's existence; the echo is its placement at" / "since the charge is $e = \sqrt{\alpha}$ in natural units"
- same file :72: "It is an input \emph{by construction}"
- `manuscript/vol_9_vacuum_datasheet/chapters/02_absolute_maximum_ratings.tex`:18: "reaches zero"
- same file :34: "$S(V_{yield}) = \sqrt{1 - \alpha} \approx 0.996$"
- same file :82: "corrections are sub-coupling and physically unresolvable"
- `manuscript/vol_9_vacuum_datasheet/chapters/05_ac_electrical_characteristics.tex`:302: "$T_2$ transverse dielectric ($\varepsilon_{eff}\to0$)"
- same file :311: "the divergent $C_0/S$ form is A1's, keyed on"
- same file :338: "A1 ($V_{snap}$) & chord (secant)"
- same file :339: "A1 ($V_{snap}$) & \textbf{tangent (crowned)}"
- same file :340: "$T_2$ ($V_{yield}$) & chord (secant)"
- same file :121: "wall on the \textbf{A1 longitudinal dilatation}"
- same file :128: "\omega_0 = \omega_C\,S(A_0)"
- same file :165: "it is a re-expression of that calibration identity"
- same file :551: "$c_{EM} = c_0\,(1-A^2)^{-1/2}$"
- same file :552: "$c_{shear} = c_0\,(1-A^2)^{+1/4}$"
- same file :460: "It is a properly-posed open question"
- same file :409: "\delta n_{bir} = n_\parallel - n_\perp"
- same file :486: "A1's \emph{form} on $T_2$'s \emph{key}"
- `manuscript/vol_9_vacuum_datasheet/chapters/03a_device_circuit_models.tex`:41: "the constitutive metric-varactor law (A1 divergent, keyed $V_{snap}$)"
- same file :42: "since $Q = C_0 V/S(V)$"
- `manuscript/vol_9_vacuum_datasheet/chapters/07_saturation_characteristics.tex`:68: "self-traps at $V_{yield} = \sqrt{\alpha}\,V_{snap}" / "are PENDING/open --- not asserted here"
- `manuscript/vol_9_vacuum_datasheet/chapters/10_magnetic_microrotational_characteristics.tex`:36: "L_{cell} = \mu_0\, \ell_{node}, \qquad C_{cell} = \varepsilon_0\, \ell_{node},"
- same file :58: "$C_{\mathrm{eff}}(V) = C_0/S(V/V_{\mathrm{yield}})$" / "$I_{\mathrm{max}} = \xi_{\mathrm{topo}}\, c \approx \qty{124.4}{\ampere}$"
- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/pair-production-axiom-derivation.md`:100: "the two thresholds belong to **two orthogonal sectors**"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/nonlinear-vacuum-capacitance.md`:16: "reaches $A^2=1$ ($C_{eff}\to\infty$) at $V_{snap}"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/node-up-small-large-signal.md`:255: "the three-way varactor-convention tangle"
- `research/2026-07-08_electron-lock-arc_CLOSE.md`:51: "nothing holds itself by a reactive mechanism"

Read in full for this note: chapters 2, 7 and 19 of the data sheet; of chapter 5, the
circuit-analysis sweep, the capacitance-voltage section and the sector speeds; of chapter
3a, the electron device; of chapter 10, the flywheel inductance and the node response.
Not read: chapters 1, 6, 9 and 11 to 18, and the remaining sections of chapters 3, 4, 5, 8 and 10.

Branch notes: `research/2026-12-23_what-could-hold-a-pattern-of-the-electrons-size_prereg.md`
(the frozen test); `research/2026-12-23_flywheel-saturation-network-equations-and-mapping-to-known-physics_note.md`
(§3.2); `research/2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md`
(§9); `research/2026-12-23_stock-take-after-ten-steps-on-the-contact-pattern-medium_note.md`
(route R2).

Constants: $\alpha^{-1}$ = 137.035999177, $\hbar/m_ec$ = 3.8615926744e-13 m and $m_ec^2$ =
0.51099895069 MeV (CODATA 2022, retrieved 2026-12-22). The arithmetic of §2 and §6 was
done in thirty-digit arithmetic and agrees with the closed forms to eleven digits or more.
