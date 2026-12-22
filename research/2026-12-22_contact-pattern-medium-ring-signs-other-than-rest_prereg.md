# Ring signs other than rest: can a pattern of half-turn rings leave only two-part waves at the top of a filled sea — PREREG

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Counting of patterns by exact arithmetic
on whole numbers, eigenvalues of fixed matrices for one unit's levels on closed blocks of the
net, and arithmetic. No engine code, nothing stepped in time, no relaxation by repeated
steps, no KB or manuscript edit, no claim minted, no matrix row, no status changed.

**What this is.** The frozen part of the step Grant chose. The claim, the changed
assumption, the method and the pass tests are committed before anything is computed. The
result goes in a separate note in a later commit.

**Grant's choice.** *Grant* (decision card, 2026-12-22 20:30Z): "Ring signs other than
rest", on the card "Choose the next paper step now that exclusion works on our net". The
card described the step as: freeze and work the short list of half-turn ring patterns and
ask whether any makes the two-part waves the low states. The card covered this step on
paper. It is not a ruling that the medium has the exclusion sign, or any such pattern.

**This step changes an assumption, on top of the last one.** It keeps the sign of the last
step (hop and ring term together) and lets chosen rings rest at half a turn. Nothing found
here is carried into the other notes unless Grant rules on it.

**Labels and tags.** *Grant*, *Mine*, *Standard*, *Corpus*: as in the other notes on this
branch. Kind: levels of one unit, and which of them a sea of units fills. Where: a property
of the bulk medium, over the whole zone of wave vectors; the patterns repeat with the cube
of eight spheres at most. How fast: nothing moves; these are static levels. How strong:
whole units of the count, every ring at its rest value.

---

## 1. Where this comes from

- The last step
  (`research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md`)
  found that a sign can be laid that gives exclusion, and that exclusion alone is not
  enough: with every ring at rest a lone unit's lowest state is single, and a sea filled to
  the two-part level, or half filled, ends on a surface of other states.
- *Standard, retrieved earlier for the survey.* On the cubic lattice, Levin and Wen get
  charges that move as two-part waves by letting chosen squares rest at half a turn. Their
  later section was not read in full; nothing from it is used here beyond that statement.
- **A correction to the last result's §7, made here before computing.** It described this
  step as a list of 4-by-4 band problems. That is wrong. By the first test below, no pattern of hop
  signs that repeats with the net gives any ring a half turn, so the least problems are
  8-by-8.

## 2. The changed assumption (frozen)

Unchanged: M2, Q, the net, the constants, the one-angle step, and the sign rule of the last
step, by which the hop carried once round a ring is that ring's variable.

**The change.** On a chosen set of rings the ring energy is $-\kappa\cos$ of the ring sum
less half a turn, in place of $-\kappa\cos$ of the ring sum. Those rings rest at half a
turn. The set is the same in every repeat of the pattern.

**Which sets are allowed.** A cell has three rings and the product of their three variables
is the identity (the last step's X4). So a cell cannot have one or all three of its rings
at half a turn without a ring being forced off its rest value. The list is every set that
leaves each cell with none or two.

**The same change read another way (mine; exact if test L3 holds).** If the chosen rings are
exactly those crossed an odd number of times by a set of marked contacts, then moving the
angle of every marked contact by half a turn turns the changed ring energy back into the
plain one and puts a fixed minus sign on the hop along each marked contact. The change is
then the plain medium, with its light untouched, and a fixed pattern of plus and minus
signs on the hops.

**What is put in and not explained.** Which rings are chosen. Nothing in the medium picks a
pattern; with the ring energy as it stood, each half-turn ring would cost $2\kappa$.

**The sea (mine).** Units obey exclusion by the last step, and $U$ keeps two off one sphere.
To the order shown there, a sea of units is then a filling of one unit's levels from the
bottom. Two things are left out and named: the push energy between the units of the sea,
and a background. A sea carries charge, and with M2 as it stands the push out of every
sphere equals its count, so a filled sea needs a fixed background count on the spheres for
its field to stay finite. Whole-number pushes allow only whole-number backgrounds on chosen
spheres. That is a further thing that would have to be true. It is not examined here, no
test below depends on it, and it applies equally to the two sea tests of the last step,
where it was not stated.

## 3. Claim (frozen)

**Claim.** Among the ring patterns that repeat with the cube of eight spheres and force no
cell off rest, at least one, at some filling, leaves a sea of units with only isolated
points at its top, at which two-part waves leave at one speed in every direction.

The claim is put this way so that it can fail. My expectation, written in §6 before
computing, is that it does.

## 4. Method (frozen)

**The list, by pencil, to be checked by count.**

- *Standard, from memory.* The net is the widest unwrapping of the four-sphere frame of its
  repeat. A closed ring of the net is therefore a closed path on the frame that crosses each
  of the frame's six contacts as often one way as the other (L1).
- *Mine.* On a block that closes on itself, the allowed ring patterns are those given by hop
  signs on the block, and three more that are not: a half turn threading the block along
  each of its three directions. On a block of one repeat the signs give nothing (L1), so
  the patterns number $2^3 = 8$. On the cube there are twelve kinds of contact; sign
  patterns that change no ring number $2^{7+3}$ (seven from flipping the three contacts of
  one sphere, three from flipping across a sheet), which leaves $2^2$ ring patterns from
  signs; with the three threadings, $2^5 = 32$ (L2).
- *Mine.* A threading that repeats with the net is named by a direction of the body-centred
  lattice taken up to doubling. Besides none there are seven: three along the cube's edges
  and four along its body diagonals. The net's turns carry edges to edges and diagonals to
  diagonals. So the eight are of three kinds: rest, three alike, four alike (L4). None but
  rest keeps all the net's turns.

**The count.** On the closed block of 256 spheres (four repeats a side; 384 contacts, 384
rings, 256 cells): the patterns that are the same in every cube and leave each cell with
none or two half-turn rings are found by exact arithmetic on whole numbers modulo two. For
each, hop signs on the block that give exactly that pattern are found the same way.

**The levels.** One unit hopping with $-t$ times the sign on each contact. For each of the
thirty-two patterns, the 256 levels at each wave vector of a grid of 6 points a side in the
block's zone. These are the same wave vectors as 24 a side for the net's own repeat. Two
patterns are of one kind if their levels over the grid, sorted, agree to $10^{-9}\,t$.

**The sea.** For each pattern and each whole number $n$ of filled levels from 1 to 255 in a
block of 256 spheres, take the $n$-th and the $(n+1)$-th level at every wave vector.

- *Surface.* If on the grid the highest $n$-th level is above the lowest $(n+1)$-th by more
  than $10^{-6}\,t$, the sea has a surface at its top.
- *Otherwise,* for one pattern of each kind: the least difference between the two levels is
  sought by local search from the twenty grid points where it is least, and the highest
  $n$-th and lowest $(n+1)$-th levels are sought the same way. If the least difference is
  above $10^{-6}\,t$ the sea has a gap. If it is below, the two meet.
- *Isolated points.* About each meeting point take spheres of radius $0.01/d$ and $0.02/d$
  in wave vector, 400 directions each, with a local search for the least. The point is
  isolated if the difference between the two levels divided by the radius is nowhere below
  $0.02\,td/\hbar$.
- *Straight lines.* In every direction sampled, the difference at the larger radius is
  between 1.9 and 2.1 times that at the smaller.
- *One speed.* At radius $0.01/d$, the distance of each of the two levels from the meeting
  level, divided by the radius, over all directions and both levels: the largest is at most
  1.01 times the smallest.

**Reported for every kind, not as tests.** How many patterns it holds; what share of the
rings is at half a turn; a lone unit's lowest level and how many states share it; every
filling at which the sea has a gap, with the gap; every filling at which the two levels
meet, and how.

## 5. Pass tests (frozen)

The list:

- L1: "L1 signs that repeat with the net do nothing: every ring crosses each of the six kinds of contact an even number of times, so hop signs that repeat with the net leave every ring at rest"
- L2: "L2 the list: the ring patterns that leave every cell with none or two of its three rings at half a turn number eight when they repeat with the net and thirty-two when they repeat with the cube of eight spheres"
- L3: "L3 every pattern is a pattern of hop signs: each of the thirty-two is given by hop signs that repeat with the block of 256 spheres, and each of the eight by hop signs that repeat with the block of 32"
- L4: "L4 kinds: by their levels the eight fall into three kinds, the pattern of rest alone, three alike and four alike"

Checks on the levels:

- C1: "C1 rest gives the plain bands: for the pattern of rest the lowest level is -3t and the levels over the grid are those of the plain hop to 1e-10 t"
- C2: "C2 the choice of signs does not matter: for one pattern of every kind, a second set of hop signs giving the same rings gives the same levels over the grid to 1e-10 t"
- C3: "C3 sums: for every pattern the levels over the grid add to zero and their squares add to 3 t^2 for each sphere, to one part in 1e10"

The claim:

- F1: "F1 a sea with points only at its top: for at least one pattern on the list and one filling, the filled levels are nowhere above the empty ones and the two meet at isolated points only"
- F2: "F2 two-part waves at those points: at every such point two levels or four meet, and they leave it in straight lines in every direction"
- F3: "F3 one speed: at every such point the levels leave at a speed that is the same in every direction and for both levels to within one part in a hundred"

**Summary lines, fixed now.**

- "A PATTERN OF HALF-TURN RINGS PUTS TWO-PART WAVES AT ONE SPEED AT THE TOP OF A FILLED SEA"
  if F1, F2 and F3 hold for one pattern and filling.
- "A PATTERN OF HALF-TURN RINGS LEAVES ONLY POINTS AT THE TOP OF A FILLED SEA, BUT NOT
  TWO-PART WAVES AT ONE SPEED" if F1 holds and, for every pattern and filling that meets it,
  F2 or F3 fails.
- "NO PATTERN ON THE LIST LEAVES ONLY POINTS AT THE TOP OF A FILLED SEA" if F1 fails. F2 and
  F3 are then not reached.
- If any of L1 to L4 or C1 to C3 fails it is named, and the three tests of the claim are
  not relied on.

## 6. What I expect, written before computing (mine)

- L1 to L4 and C1 to C3 hold. They are pencil results and checks.
- **F1: I do not know, and lean to its failing.** Two pencil reasons. At half filling the
  plain net ends on a surface because its two colours of sphere (every contact joins the two)
  do not fit its repeat. A pattern whose signs need a doubled repeat can make them fit; the
  levels at zero are then where one complex number vanishes, which in three dimensions is in
  general a line, not a point. Away from half filling nothing I know of ties a meeting
  point to being at once the highest filled and the lowest empty level over the whole zone.
- **If F1 holds** I expect F2 to hold, since levels that meet at a point generally leave it
  in straight lines, and F3 to fail for the eight: each of them picks an axis. For the other
  twenty-four I have no view.
- Confidence: low. This is the first time these levels are worked on this branch, and I
  know of no published list of them for charged units on this net.

## 7. What this does not attempt

- Patterns that repeat only with something longer than the cube. The list is cut there.
- Rings resting at fractions of a turn other than a half. Those would tell forward from
  backward in time.
- The background that a charged sea needs, and the push energy between its units (§2).
- A speed equal to light's. If points are found, their speed is set by $t$, which is free.
- A rest energy. Two-part waves that meet at a point have none; something further would
  have to join the two hands.
- Why the medium would have a pattern, or the sign of the last step. Both are put in.
- Weight, the moment, a spin on each sphere, the free cage, a second net.

Sources. No new retrieval was made for this note. The statement about the cubic lattice is
from the survey's reading of M. Levin and X.-G. Wen, arXiv:hep-th/0507118. From memory, not
retrieved today: that the net is the widest unwrapping of the four-sphere frame (Sunada's
account of this net), and that half a turn through every square of the cubic lattice gives
two-part charges at half filling.
