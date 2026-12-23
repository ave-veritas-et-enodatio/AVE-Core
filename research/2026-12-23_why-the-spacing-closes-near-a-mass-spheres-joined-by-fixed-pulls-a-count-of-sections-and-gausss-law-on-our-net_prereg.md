# Why the spacing closes near a mass: spheres joined by fixed pulls, a count of sections, and Gauss's law on our net

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Test note: the setting, the
tests and the rule for the verdict are fixed here before any of them is worked. The
result goes in a later commit. Hypothesis level. Nothing here is a ruling. Paper only:
static linear algebra on a fixed net (eigenvalues of fixed matrices and static linear
solves by sums over wave-vectors). No stepping in time and no relaxation.

**Tags.** Kind: static response of a fixed net, with bookkeeping. Where: bulk, round one
pattern, from 1 to 14 spacings away. How fast: static. How strong: small signal, first
order in the extra pull. Depends on our net: F1 yes (three contacts in one plane); the
numbers in F2, F3 and G1 yes; the one-over-distance law of G1 is any net's.

**Labels.** *Grant*: his words. *Standard*: textbook, from memory, not retrieved today.
*Exact*: a count or an identity. *Mine*: my argument, unaudited.

## 0. In plain words

The delay result of this morning needs each contact to pull with the same force however
close the spheres are, and it needs the spacing to close near a mass. This note asks the
second half: if spheres are joined by such pulls, do they close up round a pattern in
the way gravity needs, falling as one over distance?

Three things are fixed here before any is worked. First, whether a net of fixed pulls
holds its shape at all. Second, how its spheres shift round a pattern and how fast the
closing falls off. Third, what a one-over-distance law takes on our net and how large
its constant is. A review written an hour ago (Sources 1 to 4) already argues by head
that shifting alone cannot be the answer; that argument is declared in section 4 and is
not one of the tests.

## 1. What was asked

*Grant*, 2026-12-23, 16:47:14Z: chose "Why spacing closes near a mass" on the next-step
question. The option read: "I work on paper how spheres joined by fixed pulls respond
round a pattern, and whether the closing falls off with distance as gravity needs."

His three remarks of 16:50Z to 16:56Z, and the review they asked for, are in the review
note. A paper step only. Not a go-ahead for a run or for an edit to an existing file.

## 2. The question, restated as a count (*mine*; from the review note)

A *section* is one contact with its share of a ring. Gravity's measured effect on light
is that the delay on a section times the number of sections along a unit of far length
is higher by $2U$ near a mass, while clocks are slow by $U$. On a net three cases cover
it (Sources 1 to 3):

- **A.** the net is regular and each section has one scale: the spheres may shift, the
  count does not, and light slows by half the measured amount;
- **B.** the net is crowded: more sections near a mass than a regular net has;
- **C.** the net is regular and patterns carry a second scale.

The tests below work the mechanics of case A with fixed pulls (the F tests), and what
any one-over-distance law needs on our net (the G test). They do not test B or C.

## 3. The settings

**Fixed-pull net.** Spheres are points at the centres of the regular net, a spacing $d$
apart, three contacts to a sphere. Each contact is a link that pulls its two spheres
together with the same force $F_0$ whatever its length, so its energy is $F_0$ times its
length. For small shifts $u$ of the spheres, with $\Delta u$ the difference across a
contact and $\hat n$ its direction, the energy to second order is
$(F_0/2d)\,|\Delta u - \hat n(\hat n\cdot\Delta u)|^2$ on each contact (*standard*: a
link under a fixed pull resists being turned and does not resist being lengthened).
The repeating cell has four spheres, so at each wave-vector the energy is a 12 by 12
matrix. The net is taken from the stored builder (Sources 7).

**A pattern** is stood in for by an extra pull $f$ on one contact: equal and opposite
forces $f$ on its two spheres, along the contact. A pattern on this morning's passing
reading is a length of line under the same pull, so more pull on a contact is the
plainest stand-in. It is a stand-in and is declared as one.

**A Gauss variable.** Each sphere carries a number $s$ with energy $(B/2)(s_i - s_j)^2$
on each contact and nothing else. One sphere is a unit source.

Units: $F_0 = 1$, $d = 1$, $f = 1$, $B = 1$.

## 4. Worked by head before fixing (declared; not tests)

- A link under a fixed pull costs nothing, to second order, to lengthen. So a uniform
  closing of the fixed-pull net costs nothing to second order: its bulk stiffness is
  zero. To first order the total length does not change under any shift that leaves the
  far region alone, because the pulls at each sphere balance.
- If the spheres followed the average strain on a net the same in all directions, the
  energy would be $\tfrac15$ of the shear part squared plus $\tfrac13$ of the turning
  part squared, in units of $F_0$ times contact length per volume. Our net lets the four
  spheres of a cell move on their own, so this is a guide and not a result.
- An extra pull on one contact is a pair of opposite forces. In an elastic medium the
  shifts round such a pair fall as one over distance squared and the strains as one
  over distance cubed, with no part that falls as one over distance (*standard*). I
  expect F3 to hold for that reason.
- For G1 the constant was worked by head: 3/2 contacts to a sphere, $2\sqrt2\,d^3$ of
  volume to a sphere and contact directions that average evenly give
  $F = B/(4\sqrt2\,d)$.
- The counting argument (case A gives half) is by head and is in the review note. It is
  an identity about counts and is not tested here.
- Balance at a sphere of our net forces its three pulls to be equal (review note,
  section 2). F1 checks the stored net for that and can hardly fail.
- Nothing has been computed for any test below.

## 5. The tests

- F1: "At each of the four spheres of the cell the three unit vectors along its contacts sum to zero within 1e-12, and the 3 by 3 matrix whose columns are those three vectors has exactly one singular value below 1e-12, with a null vector whose three entries are equal within 1e-12. (Balance at a sphere then forces its three pulls to be equal. A check of the stored net; it can hardly fail.)"
- F2: "For the fixed-pull net, the 12 by 12 matrix of second-order energy has, at every wave-vector of a 12 by 12 by 12 grid of the zone other than zero and at 2,000 further wave-vectors drawn at random (seed 1), its smallest eigenvalue above 1e-6 in units of F0/d; at zero wave-vector it has exactly three eigenvalues below 1e-9. (No shift of the spheres is free except moving the whole net.)"
- F3: "With an extra pull f on one contact, the shifts are solved on a periodic block of 24 by 24 by 24 repeating cells by a sum over wave-vectors, leaving out only the motions of the whole net at zero wave-vector. For each shell of contacts whose mid-points lie between r - 0.5d and r + 0.5d from the mid-point of the pulled contact, take the root-mean-square of the fractional change of length of its contacts. Then r times that root-mean-square at r = 12d is less than one tenth of its value at r = 2d. (Gravity needs it level, a ratio of 1. By head beforehand: about 1/36.)"
- G1: "With one sphere a unit source, the Gauss variable is solved on a periodic block of 32 by 32 by 32 repeating cells by a sum over wave-vectors, leaving out only the uniform part at zero wave-vector. The mean of s over the spheres between 5.5d and 6.5d from the source, minus the mean over those between 11.5d and 12.5d, lies within 5 per cent of (1/(4 pi F)) times the difference of the two shells' mean values of one over distance, with F = B/(4 sqrt2 d)."
- S1: "The verdict has two clauses. First clause: if F2 and F3 hold, SPHERES THAT ONLY SHIFT UNDER FIXED PULLS GIVE NO CLOSING THAT FALLS AS ONE OVER DISTANCE; if F2 fails, A NET OF FIXED PULLS DOES NOT HOLD ITS SHAPE; if F2 holds and F3 fails, THE CLOSING ROUND A PATTERN DOES NOT FALL OFF FAST AND THE BY-HEAD ARGUMENT IS WRONG. Second clause: if G1 holds, ONE OVER DISTANCE IS GAUSS'S LAW ON THE NET, WITH A PERMITTIVITY THAT IS A FORCE; if G1 fails, THE BY-HEAD PERMITTIVITY IS WRONG. F1 and the counting argument enter no clause."

## 6. Reported, not tests

- The signed mean closing in each shell from 1 to 14 spacings (minus three times the
  mean fractional change of length), and its sum.
- The smallest eigenvalue found in F2 and where.
- The speeds of the fixed-pull net's three long waves along three directions, for
  spheres of mass $m$, in units of $F_0 d/m$. Reported because his remark on settling
  asks what carries a change; no speed is aimed at.
- By counting dimensions only: if the Gauss variable's stiffness is $B = b\,F_0 d$ with
  $b$ a pure number, matching Newton's law gives $F_0 = (\sqrt2/\pi b)\,c^4/G$; with the
  ring stiffness of this morning's passing reading written $\kappa = n_5 F_0 d$, the
  grain is then $2.07\sqrt{b/n_5}$ Planck lengths. Neither $b$ nor $n_5$ is known, so
  this reaches nothing and is not a test.

## 7. Limits

- The fixed-pull net has spheres as points. What keeps touching spheres apart is left
  out, and with it anything that pushes back where spheres crowd.
- A pattern as an extra pull on one contact is a stand-in. A different stand-in (a
  change of a sphere's size, say) is a different attempt.
- The Gauss variable is put in by hand. G1 says what a one-over-distance law costs on
  our net; it says nothing about what the variable is or why it would exist.
- Cases B and C are not tested. A net that is not regular cannot be built here without
  a run, which needs his word.
- Periodic blocks: the nearest images of the source sit 59 spacings away in F3 and 78 in
  G1. The block is uniformly charged against the source in G1, which shifts the tested
  difference by under 1 per cent (by head).
- No figure is aimed at. The muon's ratio is not touched.

## Sources

- `research/2026-12-23_settling-the-far-boundary-and-four-circuit-basics-a-review-of-todays-steps-what-stands-and-what-is-redone_note.md`:141: "**A. A regular net with one scale on each section.** One scale means every rate at a"
- same file :149: "**B. A crowded net.** $g$ is up by $U$ and $\tau$ is up by $U$, with $N$ fixed. This"
- same file :155: "**C. A regular net with a second scale.** $g$ is fixed, $\tau$ is up by $2U$, and $E$"
- same file :188: "$$F\,\nabla^2 s = -(\text{rest energy per volume}), \qquad s = \frac{E}{4\pi F\,r} .$$"
- `research/2026-12-23_how-the-spheres-couple-to-what-light-travels-on-light-sees-a-delay-and-an-impedance-and-spacing-alone-gives-half_result.md`:126: "- **Why the spacing should close near a mass, and as one over distance.** An elastic"
- `research/2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md`:78: "| 5 | Link carrying a fixed force, fixed action | an action; a force | 1 | -1 | 1 | 0 | 1 | 1 | **Passes** (by construction) |"
- `research/2026-12-23_spherical-voxel-working-scripts/contact-pattern/cp_bloch.py`:10: "PRIM = 0.5 * A_CUBE * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]], float)   # body-centred translations"
