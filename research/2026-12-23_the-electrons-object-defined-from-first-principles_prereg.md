# The electron's object, defined from first principles: requirements, two candidates, and the tests

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Program step asked for in
Grant's words (§0). This note is committed before its tests are run and before anything is
looked up outside the corpus for it. The order of commits can show only that order; what
was worked or known beforehand is declared in §7. Hypothesis level. Nothing here is a
ruling. Paper only: products of fixed frames, counts on small sets of spheres, and the
least values of fixed tables. Nothing is stepped in time and no engine code is used.

**Tags.** Kind: a definition with its tests. Where: one closed chain of spheres or one
small cage (local, a few grains). How fast: static. How strong: whole turns, a large
signal.

**Labels.** *Grant*: his words. *Standard*: textbook. *Exact*: algebra or a count. *Mine*:
my argument, unaudited. *From memory*: not looked up today.

## 0. What was asked

*Grant* (typed, 2026-12-23 02:42Z): "Yeah that’s my read, now what are our calls and sims
treating an electron as? Tetrahedron shape or a ring?"

He was answered that no calculation so far uses one object throughout, and it was proposed
that the object be defined once, as the next paper step, before anything more is
calculated.

*Grant* (typed, 02:45Z): "Yes we need to understand the fundamentals first. Would you say
it’s reasonable to say the electron pattern must have a (2,3) phase space, and logically
is either the smallest way our vacuum model could do that with spheres as voxels, or the
smallest way it could lock a single voxel inside"

This note takes the first sentence as his choice of step and the second as the two
candidates to define and test. It is not a ruling that either candidate is the electron.

## 1. What the calculations so far have treated the electron as

| Where | The object used | Outcome |
|---|---|---|
| derivations 3 and 4, first medium | one re-seated contact; one sphere turning fast; a ring of ten rocking | no flux from a whole turn; the turning sphere tips; the rocking ring is lost with marked contacts |
| lock and mass | one unit of count in one cell | stands, cannot move, weighs at the grain's level; later ruled out as the charge |
| whole turns onward | one unit of count on one sphere, its field over the contacts round it | admitted as the charge; too heavy by about $10^{13}$ or more |
| sphere angle, spin, sign, ring signs, spin on each sphere | that unit moving over the net; its paired waves on the net's frame of four | moves with light free; half unit found in form; lowest state single |
| big ratio, ring alone | a ring of ten that slips; a ring with a half-turn bias | no leak at one ring; two states only by hardware put in by hand |
| holder | a field pattern in the continuum; a capped point charge | not found in a law with no length |
| toys beside the branch | a hedgehog on four touching nodes; a (2,3) on a free ring of 7 to 40 frames; a shapeless wave with a rest frequency | not on the branch's medium |

So: mostly a point (one unit on one sphere), twice a ring of ten, and the tetrahedron only
as the net's frame of four. None is the object of §0.

## 2. What the object has to satisfy

From measurement (figures *from memory*; to be looked up after this note is committed):

| | Requirement |
|---|---|
| R1 | one whole unit of charge, the same for every electron |
| R2 | two-valued under one full turn (spin one-half), with a moment close to twice the plain value |
| R3 | no structure seen in scattering down to about $10^{-18}$ m or less |
| R4 | its weight: an input, by his choice of 2026-12-23 01:18Z |
| R5 | its own length $\ell_{node}$, where its wave nature and its moment's arm show |
| R6 | stable |
| R7 | all alike, and no two in one state |
| R8 | no electric dipole, to about $4\times10^{-30}$ $e$ cm |
| R9 | heavier copies with the same charge and spin, at 206.768 and about 3477.2 times its weight |
| R10 | it scatters passing light with the Thomson figure |

His (not measurements): a pattern "which can only exists on surfaces of voxels"
(2026-12-21); it presents −1 to its own wave (2026-12-23 02:39Z); a (2,3) phase space (§0).

Only R2 and R3 are tested here, and R9 is touched by M1. The rest are listed so that later
steps use one list.

## 3. What "(2,3)" can mean on spheres, and whether it is forced

A (2,3) needs two angles that each go round a whole number of times along one closed path.
Four readings are on file:

| | Reading | Needs from the medium | Tested here |
|---|---|---|---|
| E | each sphere has a frame (a direction and a twist about it); round a closed chain the direction goes round 2 times and the twist 3 | a full frame on each sphere, and something that keeps the tilt away from its two ends | yes |
| K | the two-valued form of that frame is two complex numbers; their phases go round 2 and 3 times (the corpus's Clifford-torus reading, and the first toy's) | the same | yes |
| P | a line drawn on the joined surfaces of a ring of spheres, 2 times the long way and 3 times round the spheres | contacts of finite area; with point contacts only the long-way count is kept (the note of 2026-12-21 on the surface ruling, §3.2) | no |
| G | the relation of a half-turn and a third-turn, $r^2 = s^3 = -1$ | nothing: any two-valued wave obeys it (the note of 2026-12-22 on ten spheres) | no |

**Is it forced?** The answer first given to him: measurement forces spin one-half; the
(2,3) relation of reading G then follows for any such wave; so a (2,3) is a fair hypothesis
and not a forced one. *Mine, by head, tested by W1 and W2:* in reading E the two-valued sign
needs only an odd sum of the two counts, which $(0,1)$ and $(1,2)$ already give. What
(2,3) adds is that both counts are 2 or more, so the path is knotted. It is the first pair
of that kind. No measurement I know of asks for the knot. So "must" is too strong, and
"the first knotted pair with the two-valued sign" is exact if W1 and W2 hold.

## 4. Assumptions, frozen

- **A1.** Each sphere carries a full frame. This is the picture of the hardware note and of
  the first medium. It is not the medium of the last ten steps, which has one number on
  each contact and one angle on each sphere; its whole numbers are one per ring and one per
  cell, not two angles stepping round a chain (*mine*). Which medium the electron's object
  lives on is *Grant's* to rule.
- **A2.** The pattern is evenly spaced round a closed chain of $N$ spheres at one tilt
  $\theta$. With $x_j = 2\pi j/N$:
  reading E has frames $F_j = R_z(a x_j)\,R_y(\theta)\,R_z(b x_j)$;
  reading K has two-valued forms $u_j = (\cos\tfrac\theta2\,e^{i a x_j},\ \sin\tfrac\theta2\,e^{i b x_j})$,
  and its frame is the turn that $u_j$ stands for. $(a,b) = (2,3)$ unless said. The middle
  tilt is $\theta = 90°$.
- **A3.** Two laws for neighbours along the chain, both of the kind "neighbours prefer to
  agree", with one stiffness $J$. With $\Delta_j$ the turn that takes frame $j$ to frame
  $j+1$ and $c_j = \mathrm{Re}\langle u_j|u_{j+1}\rangle = \cos(\Delta_j/2)$, the form being
  followed continuously along the pattern, round the closing link too:
  the frame law $E = J\sum_j (1 - \cos\Delta_j) = 2J\sum_j (1 - c_j^2)$, which depends on
  the frames alone;
  the two-valued law $E = J\sum_j (1 - c_j)$, which in reading E on a pattern with an odd
  sum carries one sign round the ring (a built-in half turn of the form).
- **A4.** Candidate A, "the smallest way to carry a (2,3) with spheres": the shortest
  closed chain of touching equal spheres on which both angles step by less than a half
  turn from each sphere to the next. On the srs net the chains are the net's own.
- **A5.** Candidate B, "the smallest way to lock a single voxel inside": the fewest equal
  spheres touching one equal sphere that fix its place; and, for carrying a (2,3), the
  fewest that also form one closed chain long enough by A4. A place is fixed when no
  direction of motion has every contact behind it or level with it.
- **A6.** "Smallest" means fewest spheres. It does not mean smallest in metres: every
  object here is a few grains across.

## 5. The tests, frozen

W2 and C1 are arithmetic that follows from the definitions and can hardly fail; they are
listed so the chain of reasoning is whole. W1, C2, H1, B1, B2 and B3 can fail. H2, B4, M1
and R1 are reports with no pass mark.

- W1: "W1 sign under one turn: for a closed loop of frames of reading E at fixed tilt in which the direction goes a whole turns and the twist goes b whole turns, the two-valued form followed step by step round the loop comes back multiplied by (-1)^(a+b), for every a and b from -5 to 5 at tilts of 30, 90 and 150 degrees, to 1e-9; in reading K the form comes back unchanged, and the frame it stands for goes |b - a| times round in direction and |a + b| times in twist, so that reading K's (2,3) is reading E's (1,5)"
- W2: "W2 the first pair: listing the pairs of whole numbers with no common factor and an odd sum, in order of the sum and then of the smaller number, the first pair with both numbers 2 or more is (2,3)"
- C1: "C1 shortest chain: in both readings the shortest evenly spaced closed chain on which both angles of a (2,3) step by less than a half turn has 7 members"
- C2: "C2 on the net: a ring of ten carries a (2,3) with steps of 72 and 108 degrees, both under a half turn, and the srs net, searched on blocks of 216 and 512 spheres, has no closed chain shorter than ten, so on the srs net candidate A is a ring of ten"
- H1: "H1 not held with the tilt free: for the evenly spaced (2,3) on a ring of ten at the middle tilt, under each of the two laws and in each of the two readings, the state is not a minimum of the energy: either the largest first difference of the energy in small turns of the frames exceeds 1e-6 J (it is pushed), or the least second difference, the motions that cost nothing taken out, is below -1e-6 J"
- H2: "H2 report, tilt held: the least second difference of the energy in the two angles alone at the middle tilt, the two shifts that cost nothing taken out, for rings of 7 to 14, both laws, both readings, and the smallest such ring on which it is above 1e-6 J"
- B1: "B1 smallest lock: four equal spheres touching one equal sphere at the corners of a regular tetrahedron fix its place, no three contacts can, and the four do not touch one another (centres 1.633 diameters apart), so the smallest lock contains no closed chain of touching spheres and cannot carry a (2,3) round a chain"
- B2: "B2 twelve round one: in the shell of twelve equal spheres round one in cubic close packing the twelve touch one another at 24 contacts, and closed chains of exactly 7, 8, 9, 10, 11 and 12 of them exist; reported beside it, the longest closed chain whose members touch only their two neighbours in the chain"
- B3: "B3 eight round one: eight equal spheres can touch one equal sphere and each touch two neighbours in one closed zigzag chain, no two centres nearer than a diameter less 1e-9, and their contacts fix the inner sphere's place"
- B4: "B4 report, seven round one: whether a search from 2000 random starts finds seven equal spheres touching one equal sphere in one closed chain, each touching its two neighbours to 1e-9 and no two centres nearer than a diameter less 1e-6, and whether the best such arrangement fixes the inner sphere's place; a search that finds nothing proves nothing"
- M1: "M1 report, ratios: for every pair with no common factor, an odd sum up to 9 and both numbers 2 or more, on every ring of 7 to 14 where both of its angles step by less than a half turn, the energy of the evenly spaced state at the middle tilt divided by that of (2,3) on the same ring, under both laws and in both readings; the largest such ratio, and whether any is within 0.1 per cent of 206.768 or of 3477.2"
- R1: "R1 report, size: the widest object in A or B, in grains and in metres at the largest grain the waves allow (5e-28 m), against the scattering figure of R3 and against the electron's own length"
- S1: "S1 verdict: if W1, W2, C1 and C2 hold and H1 fails in some case, the verdict is DEFINED AND HELD, with the case named; if W1, W2, C1 and C2 hold and H1 holds, the verdict is A COUNT WITHOUT A HOLD, meaning a (2,3) on the smallest chain is defined and countable but neither law holds it there once the tilt is free; if any of W1, W2, C1, C2 fails, the verdict is NOT DEFINED AS STATED; B1 to B4 are reported for candidate B; a largest ratio in M1 below 10 means the definition by itself gives no heavier copy"

## 6. Method

- W1. Frames are built at 720 evenly spaced points round the loop. The turn from each
  frame to the next is small; its two-valued form near the identity is unique; the
  product of these round the loop is compared with $\pm1$. In reading K the direction and
  the twist of the frame are read off and their turns counted.
- C1, M1. Closed formulas for the evenly spaced state.
- C2. Shortest closed chain by search from every sphere of the block, the net built by the
  corpus's own loader as in the earlier steps.
- H1, H2. First and second differences of the energy by central differences in small turns
  of each frame about its own three axes (H1) or in the two angles (H2), then the least
  value of the table. The motions that cost nothing are found from the laws' symmetries
  (one turn of the whole pattern in space; one and the same turn of every frame about its
  own axes) and projected out.
- B1, B3, B4. Whether a set of contacts fixes a place is decided by a linear program for
  each side of a box of directions. B4 minimises the sum of squared misfits by a standard
  routine from random starts.
- B2. Every closed chain of the shell's contact graph is listed by search.

## 7. Declared: worked or known before this note was committed

1. The sign rule of W1 was worked by head from the standard two-valued form of a frame:
   its two phases are half the sum and half the difference of the two angles. From the
   same formula, by head: reading K's $(a,b)$ is reading E's $(b-a,\,a+b)$ in size.
2. With free frames only odd or even is kept (*standard*; the note of 2026-12-21, §3.2).
   So in reading E a (2,3) is in the same class as one whole turn, and in reading K in the
   same class as no turn.
3. The count of 7, and the first toy's figures (7 by the phase rule; 8 and 11 by its own
   rules; held on a torus from 13 with a cosine law and 11 with a linear one; free frames
   lost the (2,3) in 390 runs of 390). The toy is not on this branch's medium.
4. By head, while writing the tests: for a smooth pattern the tilt is pushed toward one
   end whenever the two phase rates of the two-valued form differ in size, so the middle
   tilt is not a resting point of the two-valued law. Under the frame law the pattern of
   reading K on ten has neighbouring frames exactly a half turn apart, the top of that
   law's hill. In reading E on ten the larger phase of the two-valued form steps by
   exactly a quarter turn, where a cosine law has no stiffness. The last two come from
   $10 = 2\times(2+3)$. Reach is not a test, and nothing is built on it here.
5. By head: with the tilt held, the two-valued law splits into two plain chains of phases,
   each stiff only when its step is under a quarter turn. That gives the expectations for
   H2 below.
6. By head: on a ring of fourteen the ratios of M1 come to between 1 and about 2.5.
7. The net's shortest closed chain is ten (the corpus's own line, in Sources).
8. Four contacts are the fewest that can fix a place (*standard*). The zigzag of eight was
   worked by head: it closes at a latitude of about 20 degrees, with members on one level
   about 83 degrees apart. The shell of twelve has the 24 edges of a cuboctahedron
   (*standard*, from memory).
9. From this night's note on three questions: the smallest closed loop of flux on the net
   is the ten rings round one contact. It is not used here.

## 8. Expected

W1, W2, C1, C2 hold. H1 holds in all four cases. H2: with the two-valued law, above the
mark from 11 in reading E and from 13 in reading K; with the frame law I do not know.
B1, B2, B3 hold. B4: I do not know. M1: every ratio below 3. R1: a few grains, about
$10^{-27}$ m, far inside the scattering figure and far short of the electron's own length.
Verdict expected: A COUNT WITHOUT A HOLD.

## 9. Not attempted here

Readings P and G. Whether the −1 for the pattern's own wave, the surface ruling, or a
toroid can be joined to this object. The weight. Any law other than the two of A3. Chains
that are not evenly spaced. Motion in time.

## Sources

- `src/ave/topological/srs_dec.py`:132: "SRS_GIRTH: int = 10"
- `research/2026-12-21_surface-pattern-ruling-and-twist-question_note.md`:46: "2. Pattern, which can only exists on surfaces of voxels"
- same file :190: "kept it."
- `research/2026-12-22_ten-spheres-trapped-sphere-tetrahedron-and-23_note.md`:38: "any two-valued wave obeys it"
