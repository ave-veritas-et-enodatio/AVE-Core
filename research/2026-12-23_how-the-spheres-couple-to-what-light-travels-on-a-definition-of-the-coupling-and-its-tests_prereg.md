# How the spheres couple to what light travels on: a definition of the coupling, with its tests fixed beforehand

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Test note: the claim, the
assumptions and the tests are fixed here before any test is worked. The result goes in a
later commit. Hypothesis level. Nothing here is a ruling. Paper only: frequencies of fixed
matrices and roots of fixed functions. Nothing is stepped in time and no engine code is used.

**Tags.** Kind: a definition, and tests of the part of it that can be tested now. Where:
bulk, far from any pattern. How fast: light of wavelength long against the grain, in a
medium that changes slowly or not at all in time. How strong: small signal, first order
in the closing of the spacing. Depends on our net: the counting in section 4 holds on any
net of contacts (the pure numbers differ); the tests in section 6 are on srs.

**Labels.** *Grant*: his words. *Corpus*: printed in the repository, quoted in Sources.
*Standard*: textbook. *By head*: worked without a machine before this note was fixed, and
declared. *Mine*: my argument, unaudited.

## 1. What was asked

*Grant*, spoken (machine-transcribed; may be misheard), 2026-12-23:

- 16:18Z: "Let's just take a step back and see if we're focused on the right fundamental
  next step. I'm wondering if the bulk to shear modulus isn't a actual bulk material
  property, of the virtual lattice itself, or the surfaces that light is able to
  propagate on. I'm wondering what your take on it is, and if we're approaching this from
  the right direction, or if there's something obvious we're doing wrong."
- 16:19Z: "Yeah, I think we're not clearly defining what we're talking about. I think the
  material has both of these things, and what we're talking about is the observed
  properties and the unobserved properties. And so what we need is a way to show that the
  spheres are coupled to the observed properties and how that's done, right? And are we
  approaching this from the most simple perspective?"
- 16:21Z: "Yes, that works." This answered an offer put to him: a one-page definition of
  the coupling between the spheres and the two constants of the pattern light travels on,
  with its test written first, the test being whether squeezing the spheres changes both
  constants equally.
- 16:21Z: "Also, just review network equations, or the coupled network equations in
  volume 9. And the different ports and their definitions, because I believe that's
  exactly what we're describing here."

This is item 9 of the program he approved on 2026-12-21, brought forward (Sources 2).

## 2. What he was answered, checked (*mine*)

- "Two media at once": **right**. Light, charge and the cage were worked on the pattern on
  the contacts, which has no sphere positions in it. The bulk-to-shear and push-pull
  steps were worked on spheres whose centres move. Nothing joins the two.
- "The ratio should belong to the medium light travels on": **not as a ratio of
  stiffnesses.** That medium has exactly two waves. Any medium whose bulk stiffness is
  twice its shear stiffness has a third, push-pull wave at 1.83 times the shear speed
  (*standard*). If the 2 has a home on light's side, it is the 2 in how gravity acts on
  light, which is a statement about the coupling.
- "Both constants change by the same factor, so impedance stays fixed, speed drops and
  light bends twice the Newtonian amount": the first two follow. **The third does not
  follow from equality alone** (section 4). Equal change comes free from the spacing; the
  factor of two is a second, separate condition.

## 3. The definition

**One material, two sets of variables.**

- *Unobserved*: where the spheres are and how they are turned. For this note only one of
  these is used: the spacing $d$ between touching centres, and its fractional closing
  $s$, with $d = d_0(1 - s)$. A shear of the arrangement and a turn of a sphere are left
  for later (section 8).
- *Observed*: the pattern on the contacts, as defined on 2026-12-21: one number on each
  contact, an inertia $\rho$ on each contact and a stiffness $\kappa$ on each ring of
  ten. Light is its wave. Sphere positions do not appear in it.

**What light sees on a contact** is two things made from $\rho$ and $\kappa$: a *delay*
$\tau = \sqrt{\rho/\kappa}$ and an *impedance* $Z = 1/\sqrt{\kappa\rho}$. Section 6 tests
that these two, and nothing else, fix what light does across a change in the constants.

**The coupling** is then three statements, each a number to first order:

1. how lab lengths follow the spacing (no free number: a row of $N$ contacts is
   $N$ times $d$ long, up to a fixed factor);
2. $a_\rho = d\ln\rho/ds$, how the inertia on a contact changes as the spacing closes;
3. $a_\kappa = d\ln\kappa/ds$, how the stiffness on a ring changes.

The branch has no law for 2 and 3. What the number on a contact physically is has been an
open debt since 2026-12-21, and these two numbers are that debt put as a question.

**Two assumptions about patterns** (*mine*, his to overrule): a pattern's size is a fixed
count of grains, and its rates are fixed multiples of $1/\tau$. Both hold if nothing but
$\rho$, $\kappa$ and whole numbers enters a pattern. The electron's size is not derived
on the branch (it enters as a measured level, his ruling), so the first is an assumption.

## 4. What follows, by head (declared; bookkeeping, not tests)

From the stored light speed on this net (Sources 1), 3/2 contacts to a sphere and
$2\sqrt2\,d^3$ of volume to a sphere, light's two lab constants are
$\varepsilon = \rho/(4\sqrt2\,d)$ and $1/\mu = 4\sqrt2\,\kappa d$, so
$\sqrt{\mu/\varepsilon} = 1/\sqrt{\kappa\rho}$ with no $d$ in it. Writing
$a = (a_\rho - a_\kappa)/2$, a closing $s$ changes, to first order:

| Quantity | Change | Fixed elements ($a_\rho = a_\kappa = 0$) |
|---|---|---|
| $\varepsilon$ in lab units | $+(1 + a_\rho)\,s$ | $+s$ |
| $\mu$ in lab units | $+(1 - a_\kappa)\,s$ | $+s$ |
| Impedance | $-\tfrac12(a_\rho + a_\kappa)\,s$ | none |
| Delay on a contact | $+a\,s$ | none |
| Light's speed, seen from far off | $-(1 + a)\,s$ | $-s$ |
| Rate of any clock made of patterns | $-a\,s$ | none |
| Length of any ruler made of patterns | $-s$ | $-s$ |
| Rest energy of a pattern (goes as $\kappa$) | $+a_\kappa\,s$ | none |

*Standard* (from memory, not retrieved today): near a mass, with $U = GM/(rc^2)$, clocks
run slow by $U$, rulers are short by $\gamma U$, and light seen from far off is slow by
$(1+\gamma)U$; $\gamma = 1$ in general relativity and is measured to be 1 within about
2 parts in 100,000 (Cassini, 2003). A body's weight comes from the fall of its rest energy
with $U$. All clocks and all rest energies shift alike, and the fine-structure constant
does not shift with $U$.

Set against the table, that needs two things:

- **R1: $a_\rho + a_\kappa = 0$.** The impedance, and with it $\sqrt{\kappa\rho}$, does not
  change. Then rest energies and clock rates shift alike. The corpus prints the same
  requirement (Sources 3).
- **R2: $a = 1$.** The delay on a contact lengthens by the same fraction as the spacing
  closes. Then $\gamma = 1/a = 1$ and light bends twice the Newtonian amount. The corpus
  prints the same fact as a clock shift half the index shift (Sources 5).

Together: $\rho \propto 1/d$ and $\kappa \propto d$, and both lab constants go as $1/d^2$.

Four candidate laws, by head:

| Law | R1 | $a$ | What it gives |
|---|---|---|---|
| A. Elements fixed; only the spacing changes | holds | 0 | Equal change for free. Light slower where spheres are closer (his ruled sign). Half the slowing; clocks do not slow, so nothing has weight |
| B. Elements shrink with the contact as a shorter piece of line does ($\rho \propto d$, $\kappa \propto 1/d$) | holds | $-1$ | Clocks faster where closer; light's speed from far off unchanged. Nothing to observe |
| C. A pressed contact that stiffens, inertia unchanged ($a_\kappa > 0$, $a_\rho = 0$) | fails | $-a_\kappa/2$ | Impedance changes; clocks faster where closer; once $a_\kappa > 2$ (a lightly pressed elastic contact is far above 2) light is faster where closer, against his ruled sign |
| D. What is measured ($\rho \propto 1/d$, $\kappa \propto d$) | holds | 1 | No law on the branch gives it |

Law B is his spoken remark of 14:20Z today, recorded as data: "Wouldn't the frequency
increase as the box will gets compressed?"

So the answer to the test as offered, before any machine work: **squeezing changes both of
light's lab constants equally under A, B and D alike. Equality is cheap. It is R2 that
tells them apart.**

## 5. Volume 9's ports and network equations, mapped (*corpus*; fit judged by me)

| Volume 9 | Here | Fit |
|---|---|---|
| A bond is a line with an impedance and a delay (Sources 14) | A contact has $Z$ and $\tau$ | Fits. Section 6 tests it on our net |
| Reflection at a step in impedance (Sources 8) | Reflection where $\kappa\rho$ changes | Fits. R1 is this, set to zero everywhere |
| The graded network's port to light is matched (Sources 13) | R1 | Fits: the same requirement, already printed |
| Seven motions of a cell: three shifts, three turns, one breathing (Sources 9) | What the spheres can do; the breathing one is $s$ | Fits as the list of unobserved variables |
| Mass sits on the breathing motion (Sources 10) | The other half of the law: a pattern closes the spacing round it | Fits in form. No law for it here (section 8) |
| Charge is a closed shear port (Sources 12) | Charge here is a whole-number count in the pattern on the contacts | Does not fit |
| A turning drive gives no volume response (Sources 11) | On srs with centres free the push-pull wave carries a turn (today's result) | Differs: another model of the spheres |
| Parts joined by a fixed transformer (Sources 15) | A line whose two constants depend on another variable | Does not fit: a fixed ratio cannot say it. The corpus's graded line is the nearer form |

How many ports a node has (four in print, three on srs) is unchanged and still his to rule.

One thing in the corpus's own lines (*mine*, as I read two lines; no file edited): light's
index near a mass is printed as $\nu$ times a strain, and that strain as $2/\nu$ times
$U$ (Sources 4, 6). The product is $2U$ for any $\nu$. On those two lines the figure 2/7
cancels out of light's index, and the corpus's own register lists 2/7 as imported from
general relativity (Sources 7).

## 6. The tests

**Definitions.**

- K1. The medium of 2026-12-21 on srs, small waves: $\tfrac12\rho\,\dot a^2$ on each
  contact, $\tfrac12\kappa\,(\text{sum of } a \text{ round the ring})^2$ on each ring of ten.
- K2. Waves along a cube edge $x$ with no change across. A layer is $\sqrt2\,d$ thick
  (half a cube side) and holds 6 contacts and 6 rings. A closed row has $M$ layers. A
  block of $M/4$ layers has $(\rho_1, \kappa_1)$ and the other $3M/4$ have
  $(\rho_2, \kappa_2)$. A contact takes the constants of the block that holds its
  midpoint; a ring, of the block that holds the mean of its ten midpoints.
- K3. The two-line formula (*standard*): levels are the $\omega > 0$ at which
  $\cos\theta_1\cos\theta_2 - \tfrac12(Z_1/Z_2 + Z_2/Z_1)\sin\theta_1\sin\theta_2 = 1$,
  with $\theta_i = \omega \times (\text{layers in block } i) \times \tfrac14\sqrt{\rho_i/\kappa_i}$
  and $Z_i = 1/\sqrt{\kappa_i\rho_i}$. By head this is the same as
  $\sin\tfrac{\theta_1}2\cos\tfrac{\theta_2}2 + r\cos\tfrac{\theta_1}2\sin\tfrac{\theta_2}2 = 0$
  for $r = Z_1/Z_2$ or $Z_2/Z_1$. The spacing $d$ is not in it.
- K4. Misfit: the eight lowest nonzero frequencies of the row, sorted and taken in
  pairs (two polarisations), give four levels; the misfit is the greatest relative
  difference between these and the four lowest levels of K3, a double root counted twice.

**Fixed lines.**

- Q1: "Control. With one rho and one kappa throughout and M = 400, the sorted nonzero squared frequencies of the row equal the sorted values of (kappa/rho)(26 - 24 cos X - 2 cos 2X) over X = 2 pi j/M, j = 1 to M - 1, each taken twice, to 1 part in 10^8."
- Q2: "Matched step. With rho2 = 2 rho1 and kappa2 = kappa1/2, the misfit against K3 is under 2 parts in 100 at M = 400, and at M = 800 it is under 0.6 of its value at M = 400 or under 1 part in 10,000; and the spread among the four lowest nonzero frequencies, over their mean, is under 1 part in 100 at M = 400 and smaller at M = 800 or under 1 part in 1,000,000."
- Q3: "Unmatched steps. For (rho2, kappa2) = (4 rho1, kappa1), (rho1, 4 kappa1) and (2 rho1, 2 kappa1), the misfit against K3 is under 2 parts in 100 at M = 400, and at M = 800 under 0.6 of its value at M = 400 or under 1 part in 10,000."
- Q4: "Teeth. For the same three cases at M = 800, the misfit against K3 with the impedance ratio put to 1 and the delays kept is over 2 parts in 100."
- Q5: "Reported, not a test: the misfits at both sizes, the greatest difference within a pair of polarisations, and the number of patterns of zero frequency."
- S1: "If Q1 fails: NOT CONCLUDED, THE ROW WAS BUILT WRONGLY. If Q4 fails: NOT CONCLUDED, THE TEST CANNOT TELL IMPEDANCES APART. If Q1 and Q4 hold and Q2 or Q3 fails: THE DELAY AND THE IMPEDANCE DO NOT FIX LIGHT ACROSS A STEP ON OUR NET, and section 4 is withdrawn. If all four hold: ON OUR NET LIGHT SEES A DELAY AND AN IMPEDANCE ON EACH CONTACT AND NOTHING ELSE; THE SPACING ALONE GIVES EQUAL CHANGE AND HALF THE SLOWING; THE OTHER HALF NEEDS A LAW THE BRANCH DOES NOT HAVE."

**How hard these are.** Q1 is a control on my own code. Q2 and Q3 are textbook in the
limit of long waves and can hardly fail; what they add is that the result holds on this
net with a sharp step, and how fast the misfit falls. Q4 guards against a test that
passes whatever the impedance. The second and third clauses of the last verdict are the
by-head lines of section 4, bookkeeping resting on Q2 and Q3; they are not tested here.

## 7. Known or noticed before fixing (declared)

- Everything in sections 2, 4 and 5 was worked by head first.
- With equal blocks and equal delays the formula of K3 shows no splitting at all, so the
  blocks are a quarter and three quarters.
- The stored dispersion and light speed (Sources 1).
- Not known: any number Q1 to Q4 will give.

## 8. Limits, and what is not attempted

- **The source half.** Nothing here says why the spacing near a mass should close as
  $U$, falling as $1/r$. *Standard* (from memory): outside a small centre of squeeze in
  an ordinary elastic solid the volume does not change at all and the strain falls as
  $1/r^3$. So an elastic packing of spheres does not give that profile, whatever its
  ratio of bulk to shear stiffness.
- A closing that is equal in all directions and differs from place to place is not a
  strain of a perfect net (*standard*: such a pattern of lengths is a curved space). It
  needs spheres added, or a packing that is not a perfect net.
- A shear of the arrangement, and a turn of a sphere, are not coupled here. By head, with
  fixed elements a shear of the arrangement looks to light as a gravitational wave
  does; the spheres' own shear wave would then have to travel at light's speed.
- One net, one closing, first order. No figure is aimed at. The muon's ratio is not
  touched.

## Sources

- `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`:152: "formula and from both eigenvalues). It gives $c^2 = 32\,\kappa d^2/\rho$, a highest frequency"
- `research/2026-12-21_spherical-voxel-derivation-program_note.md`:53: "> 9. **Gravity as common mode.** Light bending must come out at twice the Newtonian value, and"
- `manuscript/ave-kb/CLAUDE.md`:84: "$\mu(r)$ and $\varepsilon(r)$ scale together by the same factor so $Z_0$ stays invariant"
- `manuscript/ave-kb/vol3/claim-quality.md`:42: "- $n(r) = 1 + \nu_{vac}\,\varepsilon_{11} = 1 + (2/7)\,\varepsilon_{11}$ with $\varepsilon_{11}(r) = 7GM/(c^2 r)$"
- same file :44: "$z = GM/rc^2 = (n-1)/2$"
- same file :1111: "the factor 7 = $2/\nu_{\text{vac}}$ from the Poisson-ratio projection"
- `manuscript/ave-kb/common/form-deriving-value-importing.md`:87: "the *value* 2/7 — the GR trace-reversal identity, not crystalline-forced nor constitutively-forced"
- `manuscript/vol_9_vacuum_datasheet/chapters/03_pin_port_configuration.tex`:23: "\Gamma = \frac{Z_2 - Z_1}{Z_2 + Z_1}"
- same file :45: "seven kinematic modes in total"
- same file :113: "The $A_1$ volumetric/dilatation sector carries the soliton's mass"
- same file :144: "A pure microrotational ($\omega$) drive sources \emph{no} volumetric / port-voltage ($V_{inc}$) response"
- `manuscript/vol_9_vacuum_datasheet/chapters/03a_device_circuit_models.tex`:35: "The electron is one external EM carrier port plus two confined mechanical ports"
- same file :79: "(the matched radiative port, $\Gamma_{\mathrm{EM}}=0$)"
- same file :218: "$\mathrm{ABCD}_{\mathrm{line}}(\theta)=\bigl[\begin{smallmatrix}\cos\theta & jZ_0\sin\theta\\ j\sin\theta/Z_0 & \cos\theta\end{smallmatrix}\bigr]$"
- `manuscript/vol_9_vacuum_datasheet/chapters/13_application_examples.tex`:182: "realized as an ideal transformer (turns-ratio scaling), not a direct wire and not a gyrator"
