# A law for the contact's delay: what the number on a contact could be, and what each reading keeps fixed as the spheres close up

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Test note: the readings, the
formulas and the pass rule are fixed here before the table is worked and before any
measured figure is looked up. The result goes in a later commit. Hypothesis level.
Nothing here is a ruling. Paper only: arithmetic on exponents.

**Tags.** Kind: bookkeeping by counting dimensions, set against three measured facts.
Where: bulk, far from any pattern. How fast: static. How strong: small signal, first
order in the closing of the spacing. Depends on our net: no. Only pure numbers would
differ on another net, and no pure number is used.

**Labels.** *Grant*: his words. *Corpus*: printed in the repository, quoted in Sources.
*Standard*: textbook. *By head*: worked before this note was fixed, and declared. *Mine*:
my argument, unaudited.

## 1. What was asked

*Grant*, by choosing on a card, 2026-12-23 16:37Z: "A law for the contact's delay". The
card said of it: "I list what the number on a contact could physically be and work out,
for each, how its delay and impedance change as the spheres close up."

It follows the coupling note of the same day, which found what the measured facts need:
the impedance on a contact unchanged, and its delay lengthening by the same fraction as
the spacing closes (Sources 1, 2). Nothing on the branch gave that law.

## 2. Terms

- $d$: spacing of touching sphere centres. $s$: its fractional closing.
- $\kappa \propto d^{\,e_\kappa}$: the stiffness on a ring. $\rho \propto d^{\,e_\rho}$:
  the inertia on a contact. Both for the number on a contact read as an angle, so that a
  whole turn means the same thing at every spacing.
- Delay $\tau = \sqrt{\rho/\kappa}$. Impedance $1/\sqrt{\kappa\rho}$, which on the branch
  is the fine-structure constant up to a pure number (Sources 3).
- $U = GM/(rc^2)$, defined by weight: a pattern's rest energy seen from far off is lower
  by the fraction $U$.

**Assumptions carried from the coupling note** (*mine*): a pattern is a fixed count of
grains; its rates are fixed multiples of $1/\tau$; its rest energy goes as $\kappa$. One
more is needed here and has not been shown on the branch: a pattern's inertia is its rest
energy over $c^2$, so that its fall follows its rest energy.

## 3. The readings

Each says what the number on a contact is, and what stays fixed as the spheres close up.
The second part is the assumption that decides everything, and it is mine in every row.

| | The number on a contact is | Stiffness and inertia come from | Kept fixed as the spacing closes |
|---|---|---|---|
| 1 | The turning of two rigid balls against each other (the first medium) | A spring at the contact; the ball's turning inertia | Ball mass; spring constant |
| 2 | The same, with pressed elastic balls | The pressed contact, stiffer the harder it is pressed; the ball's turning inertia | Ball mass; ball size; the ball's own elastic stiffness |
| 3 | The step in phase, across the contact, of a wave on each sphere's surface | The wave's own energy and period on a sphere | An action; the wave's speed on the surface |
| 4 | A field in the gaps, summed along the contact (his "virtual lattice") | The gap's own two constants (Sources 4) | The gap's own speed and impedance; spheres and gaps shrink alike |
| 5 | The tilt of a link that carries a fixed force | Work against that force; a fixed action | An action; the force |
| 6 | The state of a contact with a fixed energy level | That energy; a fixed action | An action; the energy |
| 7 | As 5, in a medium under a fixed pressure | Work against the pressure; a fixed action | An action; the pressure |
| 8 | As 5, with a ball's mass in place of the action | Work against the force; the ball's inertia | The force; ball mass |

In 3 to 7 "an action" is the same thing each time: something of the kind of Planck's
constant that does not change with the spacing. Whether Planck's constant is an input of
the hardware is an open ruling.

## 4. Worked by head before fixing (declared)

All of it. With an action kept, $\kappa\rho$ is fixed, so $e_\rho = -e_\kappa$, and the
only freedom is how the energy on a ring goes with the spacing: as $1/d$ for a speed, as
$d$ for a force, not at all for an energy, as $d^3$ for a pressure. The measured facts
need $e_\kappa = 1$. So I know before working the table that reading 5 passes and that
it passes by construction: it is the answer to "what would have to be kept", not a
reading the branch had beforehand. I also expect every other row to fail. What is not
yet done: the exact figures for each row, reading 2's exponent, and the measured figures.

## 5. Fixed lines

- L1: "Formulas. Closing s = U/e_kappa. Shift of the fine-structure constant per U: (e_kappa + e_rho)/(2 e_kappa). Slowing of clocks per U: (e_kappa - e_rho)/(2 e_kappa). Slowing of light seen from far off, per 2U: [1 + (e_kappa - e_rho)/2]/(2 e_kappa). If e_kappa = 0 a pattern's rest energy does not change with the spacing, nothing has weight, and the reading fails."
- L2: "Exponents. Reading 1: e_kappa = 2, e_rho = 2. Reading 2: e_rho = 0 and e_kappa = 2 - 1/(2 f), with f the standing overlap over the spacing, taken as 1 part in 100 of the ball's size; the contact's stiffness goes as the square root of the overlap. Readings 3 and 4: e_kappa = -1, e_rho = 1. Reading 5: 1, -1. Reading 6: 0, 0. Reading 7: 3, -3. Reading 8: e_kappa = 1, e_rho = 2."
- L3: "Pass rule. A reading passes only if all three hold: the shift of the fine-structure constant per U is under 1 part in 1,000; clocks slow by U within 1 part in 1,000; and light seen from far off is slowed by 2U within 1 part in 1,000."
- L4: "Measured figures for the three are looked up only after this note is fixed and are reported beside the table. They do not change the pass rule."
- L5: "Reported, not a test: for reading 5, the force each contact would carry at the largest grain the branch allows (5e-28 m) and at the Planck length, and the spacing that the corpus's own tension of 0.212 N would give."
- S1: "If reading 5 passes and no other does: ONLY A FIXED FORCE ON EACH CONTACT, WITH A FIXED ACTION, GIVES THE MEASURED SLOWING; EVERY OTHER READING ON THE LIST FAILS. If none passes: NO READING ON THE LIST GIVES THE MEASURED SLOWING. If any other passes: it is named and the list is looked at again."

**How hard this is.** It is bookkeeping. The formulas are the coupling note's, and the
exponents follow from counting dimensions. It cannot surprise except by an error of
mine. Where it could be wrong is section 3: the list may miss a reading, and what each
reading keeps fixed is assumed.

## 6. The corpus's own tension (*corpus*; no file edited)

The corpus has a fixed force by name, its string tension, defined as the electron's rest
energy over its length (Sources 6). The same corpus prints it as depending on how far
the lattice is stretched (Sources 7), which is a spring and not a fixed force. Whether
that tension is kept as the spacing closes is not something I can read off the corpus.

## 7. Limits

- Dimension counting gives exponents and no pure numbers. A reading that passes is a
  statement of what must stay fixed, with no mechanism for why it does.
- Readings 1, 2 and 8 have no fixed action, so on them the impedance is not protected
  and nothing ties energy to rate.
- Readings 1 and 2 are on the medium whose centres are held; with centres free it has
  three waves (Sources 5).
- Why the spacing closes near a mass is still not attempted.
- No figure is aimed at. The muon's ratio is not touched.

## Sources

- `research/2026-12-23_how-the-spheres-couple-to-what-light-travels-on-a-definition-of-the-coupling-and-its-tests_prereg.md`:116: "- **R1: $a_\rho + a_\kappa = 0$.** The impedance, and with it $\sqrt{\kappa\rho}$, does not"
- same file :119: "- **R2: $a = 1$.** The delay on a contact lengthens by the same fraction as the spacing"
- `research/2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md`:184: "$$g^2 = \frac{\hbar}{\sqrt{\kappa\rho}} = 4\pi\alpha, \qquad \kappa = \frac{\hbar c}{16\sqrt2\,\pi\alpha\,d}, \qquad \rho = \frac{\sqrt2\,\hbar\,d}{\pi\alpha\,c} .$$"
- same file :140: "$\sqrt{32}$, and $\alpha$ has dropped out of both. The medium is free space cut into pieces"
- `research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`:26: "**If the sphere centres can move, there are always three long waves, not two.**"
- `manuscript/ave-kb/common/mathematical-closure.md`:114: "$T_{EM} = m_e c^2/\ell_{node}$"
- `manuscript/ave-kb/common/trampoline-framework.md`:574: "**Machian** — depends on $u_0$ via $T_{EM} = n_{\text{bonds}} \cdot k_0 \cdot d \cdot u_0 \cdot$ geometric"
