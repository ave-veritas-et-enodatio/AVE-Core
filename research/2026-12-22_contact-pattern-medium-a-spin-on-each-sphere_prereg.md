# A spin on each sphere, in two readings: as the source of the sign, and as two states carried by the unit — PREREG

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Exact algebra of signs and spins on
blocks of the net, eigenvalues of fixed matrices for one small cluster and for one unit's
eight bands, and arithmetic. No engine code, nothing stepped in time, no relaxation by
repeated steps, no KB or manuscript edit, no claim minted, no matrix row, no status changed.

**What this is.** The frozen part of the step Grant chose. The claims, the changed
assumptions, the method and the pass tests are committed before anything is computed. The
result goes in a separate note in a later commit.

**Grant's choice.** *Grant* (decision card, 2026-12-22 21:06Z): "A spin on each sphere", on
the card "Choose the next paper step now that half-turn rings are ruled out". The card
described the step as: work out on paper what two states on every sphere give on our net,
the sign, two-part waves, and whether light and charge survive; and said that this changes
the medium. The card covered this step on paper. It is not a ruling that the medium has a
spin on each sphere.

**This step changes the medium.** Two readings of "two states on every sphere" are stated
and both are worked, since the choice between them is open. Nothing found here is carried
into the other notes unless Grant rules on it.

**Labels and tags.** *Grant*, *Mine*, *Standard*, *Corpus*: as in the other notes on this
branch. Kind: exact relations between operators, and levels of one unit. Where: reading A
is a rule at each contact that reaches its two end spheres; reading B is a property of the
unit wherever it sits; both are tested over the bulk medium. How fast: static relations and
levels; nothing moves. How strong: whole units of the count, every ring at rest.

---

## 1. Where this comes from

- The sign step found that exclusion can be laid on the net as a rule of hardware. The
  ring-sign step found that half-turn rings do not make the two-part waves the low states.
- *Standard, retrieved for the survey.* On this same net a spin model is in print (Hermanns
  and Trebst) whose contact terms change sign under reordering exactly when they share a
  sphere. It has two-valued variables, no light and no charge.
- *Standard, retrieved today.* In crystals that differ from their mirror image, a particle
  with two states whose label is turned as it moves has two-part crossings fixed at special
  wave vectors. Chang and others name them "Kramers-Weyl" fermions, "a universal
  topological electronic property of all nonmagnetic chiral crystals with spin-orbit
  coupling", which "appear at time-reversal-invariant momenta". The net of this branch
  differs from its mirror image.
- *Corpus.* Axiom 1 of the corpus puts a turning freedom on each node, and Grant's lean on
  the surface of a voxel is that it is at once a real field and a spin's phase space
  (2026-12-21, "Both feels right").

## 2. The two readings (frozen)

Unchanged in both: M2, Q, the net, the constants, the ring energy as a function of the
ring's variable, and the one-angle step read with a sphere's count as the net push out of
that sphere. A unit hops along contact $c$ by the step $X_c$, which raises the whole-number
push $E_c$ by one.

### Reading A: a spin on every sphere, as the source of the sign

Every sphere carries a spin of one half, whether a unit sits on it or not: a two-state
object with three axes. Each contact is given one of the three axes, so that the three
contacts of every sphere carry three different axes (test A1). The hop along a contact is
the plain hop multiplied by the spin of each of its two end spheres along that contact's
axis. The ring's variable is the ordered product of these hops once round the ring. The
spins have no energy of their own. This replaces the sign rule of the last two steps.

### Reading B: two states carried by the unit

The unit has two states on whatever sphere it sits. When it hops from a sphere to a
neighbour along the unit vector $\hat n$, its two-part amplitude is multiplied by
$\cos(\varphi/2) + i\sin(\varphi/2)\,\hat n\cdot\sigma$: its label is turned by the angle
$\varphi$ about the line of the contact. $\varphi$ is one new constant, the same on every
contact. Exclusion is taken from the sign rule of the last steps. M2, P and Q are not
touched, so the light and Coulomb's law are as they were, by construction.

*Mine.* A contact is carried into itself by a half turn about its own line and reversed by
a half turn about either of two lines across it (the net's tabulated symmetry at a contact;
from memory, and checked by test B3). A turning of the label at a hop to the
nearest neighbour that respects these, and reversal in time, must be about the contact's
own line. So reading B is the whole family that keeps all the net's turns, and $\varphi$
is its one number. On the mirror image of the net the sign of $\varphi$ is reversed, so
both signs are worked. The net is taken as laid out in this branch's scripts.

**The sea, in both readings (mine).** As in the last step, a sea of units is treated as a
filling of one unit's levels. Three things are left out and named. The push energy between
units. The fixed background count that a charged sea needs for its field to stay finite.
And, new in reading B: two units in different states may sit on one sphere at a cost $U$,
which with $U$ large is not a small correction for a dense sea. The band question is asked
first because if the bands cannot do it nothing follows.

## 3. Claims (frozen)

**Claim A.** A spin on every sphere, laid as in reading A, gives exactly the sign rule of
the last step: the same relations between hops and rings, the same exchange sign, and the
same levels, each repeated once for every state of the spins.

**Claim B.** For some turning angle $\varphi$ and some filling, a sea of two-state units
has only isolated points at its top, at which two-part waves leave at one speed in every
direction.

Claim B is put so that it can fail. My expectation, in §6, is that it does.

## 4. Method (frozen)

**Reading A, by pencil, to be checked.** Write $S_c$ for the product of the two end
spheres' spins along the axis of contact $c$. $S_c$ and $S_{c'}$ change sign under
reordering exactly when $c$ and $c'$ share a sphere. Put the contacts in any fixed order
and let $V$ be the product, in that order, of $S_c$ raised to the power $E_c$. Then
$V X_c V^{-1} = X_c S_c$ times $(-1)^{E_{c'}}$ for every $c'$ that shares a sphere with $c$
and comes before it. That is: the hop of reading A is the hop of the sign rule, with the
marking "the earlier of two contacts that share a sphere is in the later one's set", seen
through $V$. $V$ commutes with every push. So the whole of reading A is the sign rule's
medium with the spins standing idle.

**Reading A, the checks.** On closed blocks of 256 and 500 spheres, with every operator
held exactly as a sign, a whole-number power of each hop and a spin term on each sphere:
every pair of hops, every pair of ring variables, every ring variable with every hop, the
exchange test at every sphere, the product of the three ring variables of every cell. On
the star of four with two units ($U=1$, $t=0.001$): the 160 levels with the spins against
the ten levels of the sign rule. On both blocks: the sets of rings that close up with no
edge and are not made of cells (three sheets that wrap right round the block), and the
product of the ring variables' spin parts over each.

**Reading B, the levels.** One unit, eight levels at each wave vector, for $\varphi$ from
$-178.5^\circ$ to $180^\circ$ in steps of $1.5^\circ$ (240 values), on a grid of 24 points
a side in the zone of the net's repeat.

**Reading B, the sea.** For each $\varphi$ and each whole number $n$ of filled bands from 1
to 7, take the $n$-th and $(n+1)$-th level at every wave vector. The rules are those frozen
for the ring-sign step. If on the grid the highest $n$-th level is above the lowest
$(n+1)$-th by more than $10^{-6}\,t$, the sea has a surface. Otherwise the least difference
between the two is sought by local search from the twenty grid points where it is least;
above $10^{-6}\,t$ the sea has a gap, below it the two meet. A meeting point is isolated if
on spheres of radius $0.01/d$ and $0.02/d$ about it (400 directions each, with a local
search for the least) the difference divided by the radius is nowhere below
$0.02\,td/\hbar$. Straight lines: the difference at the larger radius is between 1.9 and
2.1 times that at the smaller in every direction sampled. One speed: at radius $0.01/d$
the distance of each of the two levels from the meeting level, divided by the radius, has
its largest value at most 1.01 times its smallest.

**Reported for reading B, not as tests.** For every $\varphi$: a lone unit's lowest level,
where it sits and how many states share it; the levels at the zone's centre, at H and at
P; every filling with a gap, the gap, and where its two edges sit; every filling at which
the two levels meet, and how; and for each filling the least overlap reached at any
$\varphi$.

## 5. Pass tests (frozen)

Reading A:

- A1: "A1 the three axes can be laid: each axis goes on two of the six kinds of contact, the three contacts of every sphere carry three different axes, and a contact carries one axis at both ends"
- A2: "A2 hops: with each hop multiplied by the spins of its two end spheres along its contact's axis, two hops anticommute when their contacts share a sphere and commute when they do not, for every pair on both blocks"
- A3: "A3 rings and exchange: every ring variable commutes with every other ring variable and with every hop, for every pair on both blocks, and the exchange test gives -1 at every sphere"
- A4: "A4 cells: the ordered product of the three ring variables of every cell is exactly the identity, on both blocks"
- A5: "A5 the same levels, repeated: on the star of four with two units the 160 levels with the spins are the ten levels of the sign rule, each sixteen times, to 1e-12 in units of hbar c/d"
- A6: "A6 no half turn is forced through a closed block: over each of the three sheets of rings that wrap right round the block, the spin parts of the ring variables multiply to plus the identity, on both blocks"

Reading B, checks:

- B1: "B1 no turning gives the plain bands: at turning angle zero the eight levels at every wave vector of the grid are the four plain levels, each twice, to 1e-10 t"
- B2: "B2 reversal in time: at each of the eight wave vectors that are their own reverse, every level is twofold for every turning angle on the list, to 1e-10 t"
- B3: "B3 the net's turns: the levels at a wave vector and at that wave vector carried by a third of a turn about the cube's body diagonal, or by a quarter turn about a cube edge, are the same, for twenty wave vectors drawn at random and four turning angles, to 1e-10 t"
- B4: "B4 sums: for every turning angle the levels over the grid add to zero and their squares add to 3 t^2 for each level, to one part in 1e10"

Reading B, the claim:

- B5: "B5 a sea with points only at its top: for at least one turning angle on the list and one whole number of filled bands from 1 to 7, the filled levels are nowhere above the empty ones and the two meet at isolated points only"
- B6: "B6 two-part waves at those points: at every such point two levels or four meet, and they leave it in straight lines in every direction"
- B7: "B7 one speed: at every such point the levels leave at a speed that is the same in every direction and for both levels to within one part in a hundred"

**Summary lines, fixed now.**

- Reading A: "A SPIN ON EACH SPHERE GIVES THE SIGN RULE EXACTLY AND ADDS ONLY IDLE STATES"
  if A1 to A5 hold. A6 is named on its own, whichever way it falls.
- Reading B: "A TWO-STATE UNIT THAT TURNS AT EACH CONTACT PUTS TWO-PART WAVES AT ONE SPEED AT
  THE TOP OF A FILLED SEA" if B5, B6 and B7 hold for one angle and filling. "A TWO-STATE
  UNIT THAT TURNS AT EACH CONTACT LEAVES ONLY POINTS AT THE TOP OF A FILLED SEA, BUT NOT
  TWO-PART WAVES AT ONE SPEED" if B5 holds and, wherever it holds, B6 or B7 fails. "A
  TWO-STATE UNIT THAT TURNS AT EACH CONTACT DOES NOT LEAVE ONLY POINTS AT THE TOP OF A
  FILLED SEA" if B5 fails; B6 and B7 are then not reached.
- If any of B1 to B4 fails it is named, and the three tests of claim B are not relied on.

## 6. What I expect, written before computing (mine)

- **A1 to A5 hold.** They follow from the pencil map $V$ of §4. If they hold, the spin on
  each sphere is an exact source for the sign, and its price is plain: two states on every
  sphere that no term of the medium's energy touches.
- **A6: I do not know.** *Standard, retrieved today (paraphrase of the source's abstract).*
  Chen, Kapustin and Radicevic find that the exact match between particles obeying
  exclusion and a medium of this kind holds only where space has no handles. A closed
  block has three. So a sign on one or more sheets would not surprise me. It would bear on
  closed blocks only, not on the open medium.
- **B1 to B4 hold.** They are checks.
- **B5: I lean to its failing.** Pencil reasons. The lowest level of a lone unit cannot be
  a two-part point, since at such a point one level goes down on leaving it. At one half
  filling the product of the eight levels is a perfect square when there is no turning, so
  its zeros lie on a surface counted twice; I expect turning to split that surface into
  two, not to shrink it to points. The published result promises twofold points at the
  zone's centre and at H for any turning, and by the cube's turns they should leave at one
  speed; but I know of nothing that puts them at the top of a filled sea. Whether strong
  turning opens a gap at a quarter, a half or three quarters I cannot say.
- **If B5 holds** I expect B6 to hold, and B7 to hold only if the points sit at the centre
  or at H.
- Confidence: high for reading A, low for reading B.

## 7. What this does not attempt

- An energy of the spins' own in reading A. With the published relative's energy the
  spins would no longer be idle; that is a further change and is not worked.
- Both jobs from one spin. Reading A's spin sits on every sphere and reading B's label
  travels with the unit. Whether one object can do both is not examined.
- A turning that differs from contact to contact, hops beyond the nearest neighbour, or a
  turning that tells forward from backward in time.
- The background, the push energy between units, and $U$ in a dense sea (§2).
- A speed equal to light's, a rest energy, the weight, the moment.
- Whether the medium has a spin on each sphere. That is Grant's to rule on.

Sources. Retrieved 2026-12-22 through a summarising tool: G. Chang and others, "Topological
quantum properties of chiral crystals", arXiv:1611.07925 (abstract: the quotations of §1);
Y.-A. Chen, A. Kapustin and D. Radicevic, "Exact bosonization in two and three spatial
dimensions and new classes of lattice gauge theory" (meeting abstract, paraphrased by the
tool: the match is exact only when space is simply connected). Retrieved earlier today for
the survey: M. Hermanns and S. Trebst, arXiv:1401.7678. From memory, not retrieved today:
that in that spin model two contact terms anticommute exactly when they share a sphere.
*Corpus* Axiom 1 is as cited in the spin step's note; no corpus line is quoted here.
