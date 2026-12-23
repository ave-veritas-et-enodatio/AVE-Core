# Feynman diagrams on the net: what each part of a diagram is in circuit terms, and what the branch has of each

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. A record of a question by
Grant, a check of what he was answered, and where the answer sits in the effort. Nothing
is computed. A dictionary between two ways of drawing the same mathematics, not a
derivation. Hypothesis level. Nothing here is a ruling.

**Tags.** Kind: a map to known physics. Where: anywhere in the bulk. How fast: any; the
static limit is Gauss's law. How strong: small signal by construction, which is the
point of the note. Depends on our net: no, except where a result of the branch is quoted.

**Labels.** *Grant*: his words. *Standard*: textbook, from memory, not retrieved today.
*Mine*: my argument, unaudited.

## 0. In plain words

**A Feynman diagram is one term of the small-signal series of a weakly nonlinear
network.** A line is the linear network's transfer from one point to another. A vertex
is a place where the nonlinear part mixes signals. The order of a diagram is the order
of the mixing product. Circuit theory has the same series under the name of Volterra
(*standard*).

**Most of what he was answered stands; one part is sharpened.** A loop is not a round
trip. Round trips and repeated reflections are chains of lines and need no loop. A loop
is the sum over every mode of the medium that the outside does not fix. In circuit terms
it is the medium's own zero-point noise passed through the nonlinear part, and each loop
brings one factor of the action $\hbar$.

**The branch has one and a half of the three things diagrams need.** It has light's
line, tested. It has the strength of the vertex only as bookkeeping. It does not have
the electron's line.

**The muon's ratio is not in any diagram.** In the standard theory the particle weights
are inputs to the diagrams. The program's test is on the large-signal side, and diagrams
neither help reach it nor are contradicted by its being unmet.

## 1. His words

*Grant*, 2026-12-23, spoken (machine-transcribed; may be misheard):

- 17:17:55Z: "What would Feynman diagrams be here?"
- 17:19:09Z: "Okay, let's make sure this is properly documented. And contextualized within
  the rest of our effort. Do we have a one page we're keeping on this effort?"
- 17:19:20Z: "Or rather, single document doesn't have to be one page."

The single document he asks for was started the same hour. It lists this note.

## 2. What he was answered, checked

| Part of a diagram | He was answered | Check |
|---|---|---|
| A line | a wave's transfer between two points | **Right.** *Standard* name: the propagator, the linear medium's answer at one point to a unit source at another. |
| A vertex | a junction where a charge's pattern couples to light, with strength the square root of the fine-structure constant | **Right in form.** In the usual units the strength is the charge, $\sqrt{4\pi\alpha}$. On the branch the same number is bookkeeping (Sources 1): the fine-structure constant is a ratio of two impedances, free space's 376.73 ohms over twice the quantum of resistance, 25,812.8 ohms. It is put in, not derived. |
| A loop | a round trip: feedback, or repeated reflection | **Sharpened** (section 0). Repeated reflection is a chain. A loop sums over all the modes the outside leaves free and carries one factor of $\hbar$. |
| Adding up diagrams | adding every path, as in Mason's gain rule | **Right for chains.** Summing a repeated insertion gives the feedback formula (*standard*: Dyson's equation). |
| Virtual particles | the reactive near field, energy held round a source that never radiates | **Right as a picture.** The static one-over-distance field is the plainest case: a line at zero frequency. |
| Renormalised values | loaded values against unloaded ones | **Right as a picture**, and on a net there is a hard reason for it: the sum over modes stops at the grain, so the unloaded numbers on a contact are finite and the long-wave numbers that are measured differ from them by finite amounts. |
| The muon's ratio | a large-signal property that diagrams do not show | **Right.** *Standard*: weights are inputs to the diagrams. |

## 3. What diagrams need, and what the branch has of each (*mine*)

1. **A linear medium with a known answer: the lines.** Light's line is there. On the
   contact pattern light is exactly two waves at one speed, and today's coupling test
   showed a contact acts on it as a delay and an impedance and nothing else. The static
   line was worked today as well: one over distance from a source on our net, with its
   constant (Sources 6). That is the simplest diagram of all, one line between two
   sources, and it is Coulomb's law or Newton's according to what the sources are.
2. **Things for light to couple to, with lines of their own.** A charged particle's line
   needs a pattern that moves, whose inertia is its rest energy over $c^2$, with spin
   one-half and the exclusion sign. The branch does not have it. Everything found so far
   is one grain wide and weighs at the grain's level (Sources 2), the one unit that moves
   is too heavy and its inertia is not its rest energy (Sources 3), and the sign is put
   in by hand.
3. **A small coupling: the vertex.** It is small, 1/137, and enters as bookkeeping.
4. **For loops, the action.** The quantum rule is put on by hand, and whether $\hbar$ is
   hardware is an open ruling (Sources 4).

So of the usual diagrams the branch can draw the photon's line and nothing that ends on
an electron.

## 4. Where it sits in the effort

- **It is the small-signal half.** The split of this morning's review (Sources 5) puts
  light and gravity on the small-signal side and the pattern itself on the large-signal
  side. Diagrams are the whole of the small-signal side in the standard theory:
  scattering, near fields, and the small corrections to measured values.
- **The program's test is on the other half.** What a pattern is, what it weighs, and
  whether a second state of it is 206.768 times heavier are large-signal questions.
- **A use for later.** Once a pattern with a line of its own exists, the first loop is a
  ready test with no free number: the standard theory's first correction to the
  electron's magnetic strength is the fine-structure constant over $2\pi$ (*standard*).

## 5. Limits

- A dictionary. It derives nothing and nothing was computed.
- Every standard statement is from memory and not retrieved today.
- No figure is aimed at.

## Sources

- `research/2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md`:184: "$$g^2 = \frac{\hbar}{\sqrt{\kappa\rho}} = 4\pi\alpha, \qquad \kappa = \frac{\hbar c}{16\sqrt2\,\pi\alpha\,d}, \qquad \rho = \frac{\sqrt2\,\hbar\,d}{\pi\alpha\,c} .$$"
- `research/2026-12-23_stock-take-after-ten-steps-on-the-contact-pattern-medium_note.md`:34: "**One finding runs through all ten steps.** The medium has one length, the grain $d$."
- same file :46: "| 4 | One angle on each sphere | The count on the spheres moves, with light still free | It is too heavy, and its inertia is not its rest energy over $c^2$ |"
- same file :83: "2. Is $\hbar$ an input of the hardware, or must it emerge?"
- `research/2026-12-23_settling-the-far-boundary-and-four-circuit-basics-a-review-of-todays-steps-what-stands-and-what-is-redone_note.md`:104: "### 3.1 Bias and small signal"
- `research/2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md`:175: "So on our net $s = 1/(4\pi F r)$ from two spacings outward, within a few per cent."
