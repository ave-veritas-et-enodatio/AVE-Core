# Derivation 2 — the first bend of the curve: sign, size and the 7 to 4 ratio from contact geometry — PREREG

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Algebra and linear algebra on small
matrices only. No engine code, no time-stepped simulation, no KB or manuscript edit, no claim
minted, no matrix row, no status changed.

**What this is.** The frozen part of derivation 2 of the program in
`research/2026-12-21_spherical-voxel-derivation-program_note.md`, committed before it is
computed. The result goes in a separate note in a later commit.

**Status of the choice.** Derivation 1 failed, and so did its follow-up. What to do next has
been put to Grant. Going on to derivations 2 and 3 with the single-handed srs gear model as a
provisional medium, carrying its three failures as open debts, is the option recommended to
him. This note starts on that option while the choice is with him. If he chooses otherwise,
it stays on the branch as a side result.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 1. Claim

As approved: "The first bend of the curve. From the contact geometry alone, find the sign and
size of the nonlinearity. Pass means waves slow under strain, and the two polarizations slow
in the ratio 7 to 4 with no input."

## 2. Model (frozen)

**M1. The medium.** The near miss of derivation 1: spheres of diameter $d$ and moment of
inertia $I$ on one srs net, centres held, twist and roll free, one slide stiffness $k_t$
(`research/2026-12-21_derivation-01-small-signal-wave-equation_result.md` §4.3). Its three
failures (handedness, a rest frequency from any grip on twist or roll, centres must be held)
are carried as open debts and are not tested here.

**M2. What the slide spring is fastened to once the turning is no longer small.** The
small-signal law does not say. Two readings, both taken:

| | Reading | Stretch of the spring at a contact with unit normal $n$ |
|---|---|---|
| G0 | **Rolling.** The spring measures the slip that has accumulated at the point of contact. | $\dot s = \tfrac{d}{2}(\omega_i + \omega_j)\times n$, with $\omega$ the angular velocity |
| G1 | **Marked points.** The spring joins the two surface points that touch in the resting state. | $s = d\,n - \tfrac{d}{2}(R_i + R_j)\,n$, with $R$ the rotation of each sphere |

G1 is taken in two forms: G1a, the spring resists only the part of $s$ in the resting tangent
plane; G1b, it resists all of $s$ with the same stiffness.

**M3.** Energy $\tfrac12 k_t |s|^2$ per contact (G1a: $|s_t|^2$). Kinetic energy
$\tfrac12 I |\omega|^2$ per sphere, exact. No spin. No pre-load term. **No added law:** the
stiffness does not depend on the stretch. Whatever bend appears must come from the geometry of
finite turning.

**M4. Which field is which (mine).** With $\varphi$ the slowly varying turn of the alternating
pattern: the strain $\nabla\times\varphi$ changes sign in a mirror and not under time reversal,
as an electric field does; the turning rate $\dot\varphi$ does the opposite, as a magnetic
field does. So a background of the **strain type** stands for a static electric field and a
background of the **velocity type** (the whole pattern turning steadily) for a static magnetic
field. The tests below are stated for both types, so the verdict does not depend on this
assignment.

## 3. Method (frozen)

**(a) G0, on paper.** Write the equations of motion in terms of the time integral of each
sphere's angular velocity and read off whether they are linear. Numerical check of the one
kinematic identity used: for two spheres with held centres and random finite rotation
histories, compare the relative velocity of the two surfaces at the point of contact with
$\tfrac{d}{2}(\omega_i + \omega_j)\times n$.

**(b) G1, uniform turn.** On the eight-sphere cubic cell of srs (the alternating pattern is
periodic in it; checked, geometry only), turn the spheres of one kind by $R(\varphi)$ and of
the other by $R(-\varphi)$ about a common axis $\hat\varphi$. Expand the energy to fourth order
in $\varphi$, minimizing over every other rotation of the eight spheres (least squares at
second order). Report $e_4(\hat\varphi)$ in $E = e_4\,k_t d^2\varphi^4$ per sphere along [100],
[110], [111] and 20 random axes. Cross-check against the exact energy at $\varphi$ = 0.05, 0.1
and 0.2, relaxed by Gauss–Newton iteration.

**(c) G1, if $e_4 \neq 0$.** The rest frequency that small waves acquire on a uniform static
turn $\varphi_0$: from the second derivative of the fourth-order energy, checked by a
finite-difference Hessian of the exact energy at the relaxed state. Report
$\omega^2 / \varphi_0^2$ in units of $k_t d^2/I$.

**(d) G1, if $e_4 = 0$ for a form** (below $10^{-10}$ on every axis). The speeds of the two
sideways waves on a static background of the strain type are then needed. That computation is
not specified here. It would be frozen separately before it is run, and N3 and N4 would be
recorded as open for that form.

**(e) Velocity-type background, on paper.** For each reading, whether a steadily turning
pattern is a solution, and if so what it does to the speed of a small wave on top of it.

**(f) What the 7 and the 4 come from, on paper.** For a Lagrangian
$\tfrac12(E^2 - B^2) + a\,(E^2 - B^2)^2 + b\,(E\cdot B)^2$, derive the two index shifts in a
static magnetic and in a static electric background, and identify which fourth-order term
each comes from. Then state which of those terms a medium of constant inertia and
configuration-dependent springs can have.

## 4. Pass tests (frozen)

- N1: "N1 bend: for at least one reading the energy of long waves has a term of fourth order in the field, with no added law"
- N2: "N2 strain only: that term depends on the strain alone; a uniform static turn of the pattern costs no energy at fourth order, with e_4 below 1e-10 on every axis tried"
- N3: "N3 sign: on a uniform static background of the strain type both sideways waves travel slower than without it"
- N4: "N4 ratio: the two slowings are in the ratio 7 to 4 to a relative 1e-6"
- N5: "N5 both fields: a uniform background of the velocity type slows both sideways waves as well, in the ratio 7 to 4"
- Overall: "PASS if N1, N3, N4 and N5 hold for one reading with centres held and no added law; FAIL otherwise. N2 is a precondition for N3 and N4: where N2 fails, N3 and N4 are recorded as not reached, which counts as not passed"

## 5. What the result is held against

*Measured and predicted, retrieved today.*

- The prediction of quantum electrodynamics for a magnetic field $B$: index $1 + 7A_eB^2$ for
  light whose electric vector is along the field and $1 + 4A_eB^2$ for light whose electric
  vector is across it, with $A_e = 1.32\times10^{-24}\ \mathrm{T^{-2}}$. Both indices are above
  1: both waves slow. The difference is $3A_eB^2 = 3.96\times10^{-24}$ at 1 T (Ejlli et al.,
  "The PVLAS experiment: a 25 year effort to measure vacuum magnetic birefringence",
  arXiv:2005.12913).
- This has **not** been measured in the laboratory. The final PVLAS value is
  $\Delta n = (12 \pm 17)\times10^{-23}$ at 2.5 T, where the prediction is $2.5\times10^{-23}$;
  the uncertainty is about seven times the predicted value (same paper).
- The process behind the prediction, light scattering off light, has been observed: 59
  candidate events against an expected background of $12 \pm 3$, 8.2 standard deviations
  (ATLAS, Phys. Rev. Lett. 123, 052001, 2019).

So the 7 to 4 ratio is a prediction with indirect support, not a measured number. The sign is
Grant's ruling of 2026-12-21 ("waves slow under strain";
`research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md` §1.3).

## 6. What is expected, written before computing (mine)

- **E1.** G0 is exactly linear at every amplitude. With centres held the point of contact does
  not move, the slip rate is linear in the angular velocities, and a sphere's inertia does not
  depend on its orientation. So N1 fails for G0 and nothing after it can hold.
- **E2.** G1b: $e_4 > 0$ on every axis, because the part of $s$ along the normal cannot be
  taken up by any rotation. N2 fails.
- **E3.** G1a: $e_4 \neq 0$ on a general axis. Less sure of this than of E2.
- **E4.** N5 fails for every reading. In G0 a steady turn of the whole pattern changes nothing
  that a wave can feel. In G1 a steady turn is not a solution.
- **E5.** From (f): the "7" comes from a term that mixes the turning rate of the wave with the
  strain of the background. A medium whose inertia is constant has no such term, whatever its
  springs do.

**What the outcomes would mean, stated in advance.** If E1 to E5 all hold, then with centres
held the bend cannot come from contact geometry: rolling gives none, and marked points give
one that depends on the absolute angle, which is not a strain. The bend would then have to be
given as a law, and for the 7 to 4 ratio that law would have to act on the inertia as well as
on the stiffness. If instead G1a has $e_4 = 0$, a bend of the right kind may exist and step
(d) decides it.

## 7. Corpus lines this bears on (at `main` @ `73e324b5ab`)

- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:95: "the exact differential of the scalar Axiom-4 kernel"
- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:97: "n_\perp = (1-A^2)^{1/4} \approx 1-\tfrac14 A^2"
- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:100: "This is negative, $E^2$-leading"

The corpus gives the bend as a law (its fourth axiom), not from geometry. Its two indices are
below 1 and their shifts are in the ratio 3 to 1. Both the sign and the ratio differ from the
target of this derivation. The sign conflict is already recorded in the rulings note §1.3. The
ratio is taken up in the result.
