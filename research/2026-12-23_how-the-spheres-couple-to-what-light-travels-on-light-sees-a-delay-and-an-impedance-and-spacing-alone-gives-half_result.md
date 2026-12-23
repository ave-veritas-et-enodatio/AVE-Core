# How the spheres couple to what light travels on: light sees a delay and an impedance on each contact, and the spacing alone gives half

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`.
Prereg-file: `research/2026-12-23_how-the-spheres-couple-to-what-light-travels-on-a-definition-of-the-coupling-and-its-tests_prereg.md`
Prereg-commit: `4eb4d6876703d2533a39d948953922ac70ffc6d2`

The definition, its by-head consequences and the tests were fixed in that commit before
any test was worked. Hypothesis level. Nothing here is a ruling. Paper only: frequencies
of fixed matrices and roots of fixed functions. Nothing was stepped in time and no engine
code was used.

**Tags.** Kind: tests of a definition. Where: bulk, far from any pattern. How fast: light
of wavelength long against the grain, medium not changing in time. How strong: small
signal. Depends on our net: the tests are on srs; the counting they support holds on any
net of contacts.

## 0. The result in plain words

**His framing, as a definition.** One material. The spheres' positions are the unobserved
part. The pattern on the contacts, which light travels on, is the observed part. The
coupling is how the second depends on the first.

**What light sees.** On our net light sees two things on each contact and nothing else: a
delay and an impedance. That is Volume 9's bond, a line with a delay and an impedance,
and Volume 9's reflection formula holds across a step on our net to a few parts in
10,000. The spacing of the spheres is not seen by light at all. It enters only when a
count of contacts is turned into a length.

**Equal change is free.** Close the spacing and leave everything on the contacts alone:
both of light's constants, in lab units, rise by the same fraction, the impedance does
not change, and light seen from far off is slower where the spheres are closer. That is
his ruled sign, with no law added.

**But it is half.** It gives half the slowing that is measured near a mass, no slowing of
clocks, and so no weight. The other half needs the delay on each contact to lengthen by
the same fraction as the spacing closes, with the impedance unchanged. The factor of two
in the bending of light is the statement that those two fractions are equal. Nothing on
the branch gives that law: it is the old open debt of what the number on a contact
physically is.

**On his question.** The figure 2 does not have to be a ratio of bulk to shear stiffness
of the spheres. On this definition it is a ratio in the coupling: how much a contact
slows over how much the spacing closes. What looks wrong in the route taken today is
that the unobserved part was asked for an observed figure before anything said how it
shows.

## 1. The lines fixed beforehand, and what each gave

- Frozen (Q1): "Control. With one rho and one kappa throughout and M = 400, the sorted nonzero squared frequencies of the row equal the sorted values of (kappa/rho)(26 - 24 cos X - 2 cos 2X) over X = 2 pi j/M, j = 1 to M - 1, each taken twice, to 1 part in 10^8."

**Holds.** 798 nonzero frequencies, all on the stored formula; worst misfit 1.7e-11.

- Frozen (Q2): "Matched step. With rho2 = 2 rho1 and kappa2 = kappa1/2, the misfit against K3 is under 2 parts in 100 at M = 400, and at M = 800 it is under 0.6 of its value at M = 400 or under 1 part in 10,000; and the spread among the four lowest nonzero frequencies, over their mean, is under 1 part in 100 at M = 400 and smaller at M = 800 or under 1 part in 1,000,000."

**Holds.** Misfit 3.9e-4 at 400 layers and 2.1e-4 at 800; spread 5.4e-4 and 2.7e-4.

- Frozen (Q3): "Unmatched steps. For (rho2, kappa2) = (4 rho1, kappa1), (rho1, 4 kappa1) and (2 rho1, 2 kappa1), the misfit against K3 is under 2 parts in 100 at M = 400, and at M = 800 under 0.6 of its value at M = 400 or under 1 part in 10,000."

**Holds.** Section 2.

- Frozen (Q4): "Teeth. For the same three cases at M = 800, the misfit against K3 with the impedance ratio put to 1 and the delays kept is over 2 parts in 100."

**Holds.** With the impedance ratio put to 1 the misfit is 7 to 11 parts in 100.

- Frozen (Q5): "Reported, not a test: the misfits at both sizes, the greatest difference within a pair of polarisations, and the number of patterns of zero frequency."

Section 2.

- Frozen (S1): "If Q1 fails: NOT CONCLUDED, THE ROW WAS BUILT WRONGLY. If Q4 fails: NOT CONCLUDED, THE TEST CANNOT TELL IMPEDANCES APART. If Q1 and Q4 hold and Q2 or Q3 fails: THE DELAY AND THE IMPEDANCE DO NOT FIX LIGHT ACROSS A STEP ON OUR NET, and section 4 is withdrawn. If all four hold: ON OUR NET LIGHT SEES A DELAY AND AN IMPEDANCE ON EACH CONTACT AND NOTHING ELSE; THE SPACING ALONE GIVES EQUAL CHANGE AND HALF THE SLOWING; THE OTHER HALF NEEDS A LAW THE BRANCH DOES NOT HAVE."

**Verdict: ON OUR NET LIGHT SEES A DELAY AND AN IMPEDANCE ON EACH CONTACT AND NOTHING ELSE; THE SPACING ALONE GIVES EQUAL CHANGE AND HALF THE SLOWING; THE OTHER HALF NEEDS A LAW THE BRANCH DOES NOT HAVE.**

## 2. Results

A closed row of layers along a cube edge; a quarter of the layers with one pair of
constants and three quarters with another. Misfit is against the two-line formula of the
test note, in which only the delay and the impedance of each block appear.

| Step | Impedance ratio | Delay ratio | Misfit, 400 layers | Misfit, 800 layers | Ratio of the two | Misfit at 800 if the impedance ratio is put to 1 | Greatest difference between polarisations, 800 |
|---|---|---|---|---|---|---|---|
| Matched: inertia doubled, stiffness halved | 1 | 2 | 3.9e-4 | 2.1e-4 | 0.54 | 2.1e-4 | 1.1e-11 |
| Inertia times 4 | 2 | 2 | 4.0e-4 | 2.0e-4 | 0.51 | 9.7e-2 | 4.2e-4 |
| Stiffness times 4 | 2 | 0.5 | 7.2e-4 | 3.7e-4 | 0.51 | 6.7e-2 | 7.5e-4 |
| Both doubled | 2 | 1 | 2.7e-4 | 1.5e-4 | 0.57 | 1.1e-1 | 5.7e-5 |

The four lowest levels at 800 layers (units $\sqrt{\kappa_1/\rho_1}$):

| Step | On the net | Two-line formula |
|---|---|---|
| Matched: inertia doubled, stiffness halved | 0.017951, 0.017956, 0.035900, 0.035912 | 0.017952, 0.017952, 0.035904, 0.035904 |
| Inertia times 4 | 0.016217, 0.019246, 0.034161, 0.037850 | 0.016215, 0.019242, 0.034156, 0.037846 |
| Stiffness times 4 | 0.047278, 0.053621, 0.095499, 0.105819 | 0.047277, 0.053602, 0.095490, 0.105795 |
| Both doubled | 0.028069, 0.034768, 0.062831, 0.062841 | 0.028067, 0.034765, 0.062832, 0.062832 |

The misfit halves when the row is doubled. That is what a sharp step whose place is
known only to a fraction of a layer gives, and it goes to nothing for long rows. In the
matched case nothing is reflected beyond that: the levels stay those of one uniform
line. Patterns of zero frequency: 1602 at 400 layers and 3202 at 800 in every case.

## 3. Verdict

By the rule fixed beforehand: **ON OUR NET LIGHT SEES A DELAY AND AN IMPEDANCE ON EACH CONTACT AND NOTHING ELSE; THE SPACING ALONE GIVES EQUAL CHANGE AND HALF THE SLOWING; THE OTHER HALF NEEDS A LAW THE BRANCH DOES NOT HAVE.**

Only the first clause was tested, and it was expected: Q2 and Q3 are textbook for long
waves and could hardly fail. The second and third clauses are the by-head lines of the
test note's section 4 (Sources 1 to 3), bookkeeping that rests on the first.

## 4. What it means for his question (*mine; his to rule*)

- **One material with two sets of properties** is now a definition on the branch, and the
  coupling between them is three numbers. One is fixed by counting. The other two, how
  the inertia on a contact and the stiffness on a ring change as the spacing closes, are
  not known.
- **What the measured facts ask of those two numbers** is stated: the impedance must not
  change, and the delay must lengthen as the spacing closes, fraction for fraction. The
  corpus prints the first already, for the graded line and for gravity (Sources 5, 6).
- **Where Volume 9 fits and does not**: its bond, its reflection formula, its matched
  port to light, its breathing motion and its placing of mass on that motion all fit.
  Its charge as a shear port, its fixed transformer, and its line that a turning drive
  gives no volume response do not fit what the branch has. The table is in the test note.
- **The bulk-to-shear work is not wasted but is on the other side.** It says what the
  spheres do among themselves. It does not by itself reach anything observed.

## 5. Not there

- **Why the spacing should close near a mass, and as one over distance.** An elastic
  packing does not do that round a small source (Sources 4). This is the other half of
  the law and nothing on the branch supplies it.
- A law for the delay. Of the four candidates in the test note, the one the measured
  facts need has no mechanism here.
- Shear of the arrangement, gravity's waves, and turning.
- The muon's ratio is not touched by this step.

## 6. For Grant

1. May a pattern be taken as a fixed count of grains, so that rulers follow the spacing?
   The half that comes free rests on it.
2. What is the number on a contact, physically? That is what would say how its delay
   changes when the spheres close up.
3. Is the closing near a mass to be looked for as spheres added or made smaller, since an
   elastic squeeze does not give it?

## 7. Files

In `research/2026-12-23_spherical-voxel-working-scripts/coupling/`: couple_tests.py with
couple_tests.json and run_log.txt (the tests fixed beforehand; it loads cp_bloch.py from
the contact-pattern folder, given as its first argument); couple_mknote.py (writes this
note from the stored output).

## Sources

- `research/2026-12-23_how-the-spheres-couple-to-what-light-travels-on-a-definition-of-the-coupling-and-its-tests_prereg.md`:116: "- **R1: $a_\rho + a_\kappa = 0$.** The impedance, and with it $\sqrt{\kappa\rho}$, does not"
- same file :119: "- **R2: $a = 1$.** The delay on a contact lengthens by the same fraction as the spacing"
- same file :129: "| A. Elements fixed; only the spacing changes | holds | 0 | Equal change for free. Light slower where spheres are closer (his ruled sign). Half the slowing; clocks do not slow, so nothing has weight |"
- same file :208: "- **The source half.** Nothing here says why the spacing near a mass should close as"
- `manuscript/ave-kb/CLAUDE.md`:84: "$\mu(r)$ and $\varepsilon(r)$ scale together by the same factor so $Z_0$ stays invariant"
- `manuscript/vol_9_vacuum_datasheet/chapters/03a_device_circuit_models.tex`:79: "(the matched radiative port, $\Gamma_{\mathrm{EM}}=0$)"
