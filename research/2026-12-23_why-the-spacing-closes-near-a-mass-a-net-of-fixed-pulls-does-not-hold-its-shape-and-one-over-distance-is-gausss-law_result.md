# Why the spacing closes near a mass: a net of fixed pulls does not hold its shape, and one over distance is Gauss's law on the net

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Result of the test note
below. Hypothesis level. Nothing here is a ruling. Paper only: static linear algebra on
the regular net (eigenvalues of fixed matrices and static linear solves by sums over
wave-vectors). No stepping in time and no relaxation.

Prereg-file: `research/2026-12-23_why-the-spacing-closes-near-a-mass-spheres-joined-by-fixed-pulls-a-count-of-sections-and-gausss-law-on-our-net_prereg.md`
Prereg-commit: `29e49ddcc5e55f2f6b1f5a349383088af92b0a98`

**Tags.** Kind: static response of a fixed net, with bookkeeping. Where: bulk, round one
pattern, from 1 to 14 spacings away. How fast: static, plus the speeds of long waves as
a reported figure. How strong: small signal. Depends on our net: yes for every number
and for where the free motions lie; the one-over-distance law of G1 is any net's.

**Labels.** *Grant*: his words. *Standard*: textbook, from memory, not retrieved today.
*Exact*: a count or an identity. *Mine*: my argument, unaudited. Anything marked "added
after" was worked after the tests and is not covered by the test note.

## 0. The result in plain words

**Verdict, by the rule fixed beforehand:** A NET OF FIXED PULLS DOES NOT HOLD ITS SHAPE; ONE OVER DISTANCE IS GAUSS'S LAW ON THE NET, WITH A PERMITTIVITY THAT IS A FORCE.

**Fixed pulls do not close the spacing near a mass.** Points joined by links that pull
with the same force at every length resist being turned and do not resist a change of
length. The net has motions that cost nothing at all, and its long push-pull wave has no
speed. Round a pattern the contact lengths change by amounts that swing from one sign to
the other from shell to shell and die away. There is no steady closing that falls as one
over distance.

**Two of the four tests failed, one of them against what I wrote beforehand.** I had
written that F3 would hold with a ratio of about 1/36, as for an ordinary elastic solid;
the ratio found is 0.31. I had also taken it for granted, without writing it, that
the net would hold its shape (F2). The net is softer than an elastic solid in one
respect and I had not seen that by head.

**What the net does resist is turning, and only turning** (added after). With the sphere
centres free it carries exactly two sideways long waves, at one speed in every
direction, and no push-pull long wave. A medium whose energy depends only on local
turning is the one MacCullagh wrote down for light in 1839 (*standard*). On our net it
is handed at the first order in grain over wavelength, with the same figures as the
near miss of the first derivation, so the same bound rules it out as light's medium as
it stands (Sources 5 and 6).

**One over distance is Gauss's law.** A variable whose energy opposes only differences
between neighbours falls as one over distance from a source on our net, with the
constant worked by head beforehand, $B/(4\sqrt2\,d)$, confirmed to
0.5 per cent.

**What follows for the question** (*mine*, by head, added after). Fixed pulls leave the
length of every contact free, so they cannot be what sets the spacing in the first place.
If the spheres are hard and touching, the spacing is the sphere's size, and a closing
near a mass means smaller spheres. Smaller spheres on the same regular net is case A of
the review (Sources 1): it gives half the measured slowing of light. The full amount
needs more spheres as well as smaller ones, a graded net like a mesh refined round a
point, which cannot be regular (case B, Sources 2), or a second scale in a pattern
(case C, Sources 3).

## 1. The tests

- Frozen (F1): "At each of the four spheres of the cell the three unit vectors along its contacts sum to zero within 1e-12, and the 3 by 3 matrix whose columns are those three vectors has exactly one singular value below 1e-12, with a null vector whose three entries are equal within 1e-12. (Balance at a sphere then forces its three pulls to be equal. A check of the stored net; it can hardly fail.)"
  **Holds.** Sums below 3.8e-16; singular values 1.2247, 1.2247 and 0 at each sphere; the
  null vector's entries equal within 4.4e-16. A check of the stored net, as said.
- Frozen (F2): "For the fixed-pull net, the 12 by 12 matrix of second-order energy has, at every wave-vector of a 12 by 12 by 12 grid of the zone other than zero and at 2,000 further wave-vectors drawn at random (seed 1), its smallest eigenvalue above 1e-6 in units of F0/d; at zero wave-vector it has exactly three eigenvalues below 1e-9. (No shift of the spheres is free except moving the whole net.)"
  **Fails.** At zero wave-vector there are exactly three free motions, as there should
  be. But 506 of the 1727 other grid points carry one free motion each (smallest
  eigenvalue -3.6e-15, zero to rounding), and 38 of the 2,000 random wave-vectors have
  a smallest eigenvalue under 1e-6 (the least is 7.5e-10).
- Frozen (F3): "With an extra pull f on one contact, the shifts are solved on a periodic block of 24 by 24 by 24 repeating cells by a sum over wave-vectors, leaving out only the motions of the whole net at zero wave-vector. For each shell of contacts whose mid-points lie between r - 0.5d and r + 0.5d from the mid-point of the pulled contact, take the root-mean-square of the fractional change of length of its contacts. Then r times that root-mean-square at r = 12d is less than one tenth of its value at r = 2d. (Gravity needs it level, a ratio of 1. By head beforehand: about 1/36.)"
  **Fails.** The ratio is 0.315. Between 4 and 12 spacings the root-mean-square falls as
  distance to the power -1.97, not the power -3 of an elastic solid. The solve had to leave
  out 2,165 free motions of 165,888, so these figures describe only the part of the answer
  that the net resists.
- Frozen (G1): "With one sphere a unit source, the Gauss variable is solved on a periodic block of 32 by 32 by 32 repeating cells by a sum over wave-vectors, leaving out only the uniform part at zero wave-vector. The mean of s over the spheres between 5.5d and 6.5d from the source, minus the mean over those between 11.5d and 12.5d, lies within 5 per cent of (1/(4 pi F)) times the difference of the two shells' mean values of one over distance, with F = B/(4 sqrt2 d)."
  **Holds.** Found 0.03720, wanted 0.03738, ratio 0.9952.
- Frozen (S1): "The verdict has two clauses. First clause: if F2 and F3 hold, SPHERES THAT ONLY SHIFT UNDER FIXED PULLS GIVE NO CLOSING THAT FALLS AS ONE OVER DISTANCE; if F2 fails, A NET OF FIXED PULLS DOES NOT HOLD ITS SHAPE; if F2 holds and F3 fails, THE CLOSING ROUND A PATTERN DOES NOT FALL OFF FAST AND THE BY-HEAD ARGUMENT IS WRONG. Second clause: if G1 holds, ONE OVER DISTANCE IS GAUSS'S LAW ON THE NET, WITH A PERMITTIVITY THAT IS A FORCE; if G1 fails, THE BY-HEAD PERMITTIVITY IS WRONG. F1 and the counting argument enter no clause."
  Applied: F2 fails, so the first clause is the second of its three; G1 holds.

## 2. Where the free motions are and what they are (added after)

All 506 grid points with a free motion, and no others, have a wave-vector lying across
one of the cube's four body diagonals (at right angles to it, up to the net's own
repeats). At 300 random wave-vectors on each of the four planes the lowest eigenvalue is
zero to rounding (largest 1.9e-15), and the second is not.

Each sphere's three contacts lie in a plane at right angles to one body diagonal. Six
contact directions in all: three lie across any one diagonal. In the free motion for
that diagonal the spheres move only across it, the three contacts lying across it change
length (by 0.26, 0.37 and 0.64 in the sample), the other three do not change, and
no contact turns. So the net can be redrawn freely, sheet by sheet, in ways that only
lengthen and shorten contacts. Because the pulls balance at every sphere the total
length does not change, so the motion costs nothing at any size, not only to second
order (*exact*).

Away from those planes nothing is exactly free, but the lowest motion is very soft:
over 200,000 random wave-vectors its eigenvalue has median 0.0047 and is under 0.01
for 62 per cent of them, against 0.25 times wave-number squared for the sideways waves.

## 3. The answer round a pattern (F3 in full)

An extra pull $f$ on one contact shortens that contact by 76 times $f/F_0$ of its
length, which says how soft the net is. Lengths are in units of $d$ and of $f/F_0$.

| Distance | Contacts in shell | Root-mean-square change of length | Mean closing | Distance times root-mean-square |
|---|---|---|---|---|
| 1 | 4 | 7.6 | -22.8 | 7.6 |
| 2 | 28 | 23.7 | +17.2 | 47.5 |
| 3 | 62 | 11.1 | -6.03 | 33.2 |
| 4 | 96 | 9.15 | -2 | 36.6 |
| 5 | 172 | 9.05 | +1.69 | 45.2 |
| 6 | 250 | 5.9 | -1.41 | 35.4 |
| 7 | 316 | 4.72 | +1.42 | 33 |
| 8 | 466 | 3.31 | -0.922 | 26.5 |
| 9 | 512 | 2.2 | +0.37 | 19.8 |
| 10 | 624 | 2.18 | -0.588 | 21.8 |
| 11 | 822 | 1.48 | +0.262 | 16.3 |
| 12 | 992 | 1.24 | -0.112 | 14.9 |
| 13 | 1120 | 0.873 | +0.122 | 11.4 |
| 14 | 1274 | 1.08 | +0.0582 | 15.1 |

The mean closing swings between signs from shell to shell. The sum of all changes of
length over the block is 7.1e-14, zero as balance requires.

## 4. What the net resists: turning only (added after)

For spheres of mass $m$, in units of $F_0 d/m$:

- Over 200 random directions the two sideways long waves have speed squared between
  0.24993 and 0.25007 at a wave-number of 0.001; their mean is 0.2500000.
- The value 0.25 is exactly what the turning part of the energy alone gives if the
  spheres follow the average strain: $F_0/(8\sqrt2\,d^2)$ per volume over a mass density
  of $m/(2\sqrt2\,d^3)$. The shear part of that estimate, which I had written down
  beforehand as one fifth, is gone entirely once the four spheres of a cell move on
  their own. So the net's long-wave energy is the turning part and nothing else.
- The third long wave has no speed: its frequency squared goes as wave-number to the
  power 4.00 (coefficient 0.03125 along a cube edge, 0.003472 along a body diagonal,
  zero along a face diagonal).
- The two sideways waves differ in speed by sense of turning, at first order: relative
  split 0.177 times wave-number times $d$ along a cube edge and 0.295 along a body
  diagonal. These are the figures of the first derivation's near miss (Sources 5 and 6).

*Standard*: a medium that resists only local turning has two sideways waves and no
push-pull wave, and its equations are those of light (MacCullagh, 1839; FitzGerald,
1880). *Mine*: the first derivation found that sphere contacts with free centres always
give a third, push-pull long wave (Sources 4), and the note on whether the spheres move
listed that as the cost of freeing the centres (Sources 7). Links that pull equally at
every length are a way round it that neither note had: the centres are free and there
is still no push-pull long wave. The price is the free motions of section 2 and the
handedness.

For these waves to travel at light's speed the spheres' mass would have to be
$F_0 d/(4c^2)$. Reported; nothing was aimed at.

## 5. Gauss's law on our net (G1 in full)

Unit source at one sphere, $B = 1$, $d = 1$. The last column is the found difference
from the shell at 12 over the difference wanted from $F = B/(4\sqrt2\,d)$.

| Distance | Spheres in shell | Mean of $s$ | Found over wanted |
|---|---|---|---|
| 2 | 20 | 0.20219 | 1.046 |
| 3 | 33 | 0.13602 | 0.978 |
| 4 | 72 | 0.09541 | 0.997 |
| 5 | 107 | 0.07347 | 0.990 |
| 6 | 168 | 0.05709 | 0.995 |
| 7 | 233 | 0.04619 | 0.990 |
| 8 | 288 | 0.03776 | 0.991 |
| 9 | 351 | 0.03204 | 0.986 |
| 10 | 404 | 0.02720 | 0.985 |
| 11 | 519 | 0.02346 | 0.981 |
| 12 | 674 | 0.01990 | (reference) |
| 13 | 789 | 0.01697 | 0.979 |
| 14 | 852 | 0.01449 | 0.975 |

So on our net $s = 1/(4\pi F r)$ from two spacings outward, within a few per cent.

**By counting dimensions only** (reported, not a test): matching Newton's law needs
$F = c^4/(4\pi G) = 9.63e42$ newtons. If the variable's stiffness is $B = b\,F_0 d$,
the pull is $F_0 = 5.45e43/b$ newtons, and with this morning's passing reading
written $\kappa = n_5 F_0 d$ the grain is $2.07\sqrt{b/n_5}$ Planck lengths. Neither pure
number is known. This reaches nothing.

## 6. What this does to this morning's passing reading

The delay table's one pass (Sources 8) needs two things: a fixed pull on each contact,
and a spacing that closes near a mass. This step shows that the first does not supply
the second, and does not even hold the spacing: with fixed pulls alone every contact's
length is free. Something else has to set the spacing. The plainest candidate is that
the spheres are hard and touch, so that the spacing is the sphere's own size. That is
an assumption and is his to rule on.

## 7. For Grant

1. Are the spheres hard, so that a contact's length is the sphere's size and a closing
   means smaller spheres?
2. May the net be graded near a mass, with more and smaller spheres as in a mesh refined
   round a point (case B), or is it to stay regular with a second scale in a pattern
   (case C)?
3. Is a medium that resists only turning wanted for anything? It appeared here without
   being looked for, with the centres free, and it is handed.

## 8. Limits

- Spheres are points here. Hard, touching spheres would block the free motions of
  section 2, since those only change lengths; that case is not worked.
- A pattern as an extra pull on one contact is a stand-in.
- F3's figures leave out the free motions and are for a block with images 59 spacings
  away.
- Section 0's last paragraph and sections 2, 4 and 6 were added after the tests.
- The Gauss variable is put in by hand. Nothing here says what it is.
- Cases B and C are not tested. A graded net cannot be built here without a run, which
  needs his word.
- No figure is aimed at. The muon's ratio is not touched.

## Sources

- `research/2026-12-23_settling-the-far-boundary-and-four-circuit-basics-a-review-of-todays-steps-what-stands-and-what-is-redone_note.md`:141: "**A. A regular net with one scale on each section.** One scale means every rate at a"
- same file :149: "**B. A crowded net.** $g$ is up by $U$ and $\tau$ is up by $U$, with $N$ fixed. This"
- same file :155: "**C. A regular net with a second scale.** $g$ is fixed, $\tau$ is up by $2U$, and $E$"
- `research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`:26: "**If the sphere centres can move, there are always three long waves, not two.**"
- same file :279: "| rotation only on srs, [100] | 0.177 | $1.8\times10^{-50}$ m |"
- same file :280: "| rotation only on srs, [111] | 0.295 | $1.1\times10^{-50}$ m |"
- `research/2026-12-23_do-the-spheres-move-where-each-step-holds-the-sphere-centres-and-where-it-frees-them_note.md`:113: "- **B. The centres move freely.** The medium then has a bulk and a shear stiffness and"
- `research/2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md`:78: "| 5 | Link carrying a fixed force, fixed action | an action; a force | 1 | -1 | 1 | 0 | 1 | 1 | **Passes** (by construction) |"
