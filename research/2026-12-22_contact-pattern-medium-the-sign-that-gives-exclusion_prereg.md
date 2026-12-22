# The sign that gives exclusion, laid on the srs net: does it exist, what does it cost, and what does it leave undone — PREREG

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Exact algebra of signs on blocks of the
net, eigenvalues of fixed matrices for two small clusters and for the unit's four bands, and
arithmetic. No engine code, nothing stepped in time, no relaxation by repeated steps, no KB
or manuscript edit, no claim minted, no matrix row, no status changed.

**What this is.** The frozen part of the step Grant chose. The claim, the changed
assumption, the method and the pass tests are committed before anything is computed. The
result goes in a separate note in a later commit.

**Grant's choice.** *Grant* (decision card, 2026-12-22 17:23Z): "The sign that gives
exclusion", on the card "Choose the next paper step now that the tetrahedron is on our net".
The card covered this step on paper. It is not a ruling that the medium has this sign.

**This step changes an assumption.** Every earlier note on this branch used the ring energy
P and the hop of the one-angle step as they stood, and found that units of the count do not
obey exclusion. Here both are given a sign. Nothing found here is carried into the other
notes unless Grant rules that the medium has the sign.

**Labels and tags.** *Grant*, *Mine*, *Standard*, *Corpus*: as in the other notes on this
branch. Kind: exact relations between operators, and levels. Where: the rule is laid at
each contact and reaches only the contacts that share a sphere with it; it is tested on
closed blocks of the net, on two small clusters and over the whole zone of wave vectors.
How fast: nothing moves; these are static relations. How strong: whole units of the count,
with the rings at rest.

---

## 1. Where this comes from

- The spin step found that the count's units are not excluded from sharing a state, and
  listed exclusion first among the things that have to be true.
- *Standard, retrieved for the published-results survey and again today (§7).* Levin and Wen
  showed for the cubic lattice that a medium of this kind can be given a sign that turns its
  charges into particles obeying exclusion. In their words the test is one that "relates the
  statistics of a lattice particle to the properties of its hopping operators". Their sign
  sits on the contacts that cross a copy of the path drawn beside it.
- The survey recorded that no such sign was found in print for the srs net. That needs one
  correction, made here before computing: a spin model on this same net is in print
  (Hermanns and Trebst, §7). Its loops "have length ten", there are six per repeat with
  "6-4=2 loop eigenvalues per unit cell that can be chosen freely", its loop operators
  "commute with each other", and what it yields is "Majorana fermions hopping in a static
  gauge field". It has two-valued variables and no electric charge, so it is a relative of
  this step, not this step.

## 2. The changed assumption (frozen)

Unchanged: M2, Q, the net, the constants, and the one-angle step read with a sphere's count
as the net push out of that sphere. In that reading a unit hops along contact $c$ by the
step $X_c = e^{ia_c}$, which raises the whole-number push $E_c$ by one. Write
$Z_c = (-1)^{E_c}$. Then $X_cZ_c = -Z_cX_c$ and everything on different contacts commutes.

**The sign rule, in words.**

1. *On the hop.* The hop along a contact carries a plus or a minus according to whether the
   pushes on a marked set of its neighbouring contacts add to an even or an odd number.
   Only contacts that share a sphere with it can be in its set; there are four.
2. *The marking.* Of every two contacts that share a sphere, exactly one is in the other's
   set.
3. *On the ring.* The ring's variable is the hop carried once round the ring, in order. The
   ring's energy is the same function of that variable as it was of the ring sum's phase.
   In the old variables this reads: the ring's energy is least at a ring sum of zero or at
   half a turn, according to whether a certain set of its own contacts and legs carries an
   even or an odd total push. Which of the two goes with even depends on the ring and on
   the marking; X4 and X7 test that this does no harm.

**In symbols.** $\tilde t_c = X_c\prod_{c'\in T(c)}Z_{c'}$; $\tilde B_r$ is the ordered
product of the $\tilde t_c$ (or their inverses, by sense) once round $r$;

$$H' = \tfrac U2\sum_s Q_s^2 + \tfrac{\hbar^2}{2\rho}\sum_c E_c^2 + \sum_r V(\tilde B_r) - t\sum_c\big(\tilde t_c + \tilde t_c^{\dagger}\big),$$

with $Q_s$ the net push out of sphere $s$ and $V$ the ring energy of P.

Both changes go together. With the sign on the hop alone, a moving unit would flip the
energies of the rings it passes and leave a trail.

## 3. Claim (frozen)

1. **It can be laid.** On the srs net the rule exists, every ring's variable still commutes
   with every other and with every hop, and hops on contacts that share no sphere commute.
2. **It costs nothing in symmetry or in light.** Which contact of a pair is marked is a
   convention: two markings differ by a relabelling that depends on the pushes alone. The
   content of the rule, that hops sharing a sphere anticommute, is the same at every sphere
   and picks out no direction. With no unit present the medium's levels are unchanged.
3. **It gives exclusion.** The exchange test at every sphere gives $-1$ where the plain
   medium gives $+1$, and two units on a star of four have the levels of two particles that
   cannot share a state.
4. **It does not, by itself, give the electron's other requirements.** A lone unit has the
   same four bands as before and a single lowest state. A sea of units filled to the level
   of the two-part waves has other states at its surface. The scale is untouched.

Parts 1 to 3 would settle whether exclusion is available on this medium and at what cost.
Part 4 says what would still be missing. A failure of any part is a finding.

**Why I expect parts 1 to 3 (mine, pencil only).** With the marking of §2, two hops
anticommute exactly when their contacts share a sphere. Two ring variables then commute or
not according to the number of spheres at which the two rings part company. On a net with
three contacts at every sphere two different rings that meet share whole stretches of
contacts, and each stretch has two ends, so that number is always even. The same count is
even for a ring and a single hop. For the exchange test the three hops at a sphere give
three anticommuting pairs, an odd number.

## 4. Method (frozen)

1. **Sign algebra.** Every operator used is a product of steps $X$ and signs $Z$ with a
   sign in front. Such products are multiplied exactly by keeping the sign, the whole-number
   powers of each $X$ and the parity of each $Z$. Closed blocks of $L^3$ body-centred
   repeats, $L$ = 4 and 5 (256 and 500 spheres, 384 and 750 contacts and as many rings).
   Every pair is checked, not a sample.
2. **Two markings.** One that goes round each sphere's three contacts in a cycle, and one
   drawn at random pair by pair with a fixed seed.
3. **One cell, no unit.** The cell of 14 spheres, 15 contacts and 3 rings, restricted to
   states with no net push out of any sphere. These are labelled by two whole numbers, cut
   off at $\pm6$. Ring energy taken as $-\kappa$ times the cosine of the ring's phase, the
   part of P on which a sign shows most. Levels with and without the rule.
4. **Star of four, two units.** Ten states: the two units on different spheres (six) or on
   one sphere (four). Energy $\tfrac U2 n^2$ on each sphere, hop $-t$ along each of the
   three contacts with the rule's sign taken from the pushes on the other two; the push on
   a contact equals the count on its outer sphere. $U = 1$, $t = 0.001$.
5. **Bands.** The unit's four levels at each wave vector from the 4-by-4 matrix of the hop,
   with the signs a lone unit meets on going round each kind of ring, on a grid of 24 points
   a side through the zone.

## 5. Pass tests (frozen)

Checks of the method:

- W1: "W1 plain medium: with no marks every pair of hops commutes and the exchange test at every sphere gives +1, on both blocks"
- W2: "W2 the rule can be laid: on both blocks a marking exists in which, of every two contacts sharing a sphere, exactly one is in the other's set, and no set holds a contact that does not share a sphere with its own"

The claim:

- X1: "X1 hops: two dressed hops anticommute when their contacts share a sphere and commute when they do not, for every pair on both blocks and both markings"
- X2: "X2 rings: every ring variable commutes with every other ring variable and with every dressed hop, for every pair on both blocks and both markings"
- X3: "X3 exchange: the exchange test at every sphere of both blocks gives -1, for both markings"
- X4: "X4 no ring is forced off rest: the ordered product of the three ring variables of every cell is exactly the identity"
- X5: "X5 support: every ring variable is the plain ring variable times signs on that ring's own contacts and legs only, and is the same wherever on the ring the path starts"
- X6: "X6 convention: for the two markings of one block, a single sign that depends on the pushes alone carries every dressed hop of one into the dressed hop of the other"
- X7: "X7 light untouched: on one cell with no unit the forty lowest levels with the rule and without it agree to 1e-10 in units of hbar c/d"
- X8: "X8 exclusion in the levels: on the star of four with two units the six lowest levels, measured from their mean, are -sqrt(3) t twice, 0 twice and +sqrt(3) t twice with the rule, and -2t, -t twice, +t twice and +2t without it, each to within 0.01 t"

What the rule leaves, stated as tests so that a surprise would show:

- Y1: "Y1 lone unit: with every ring variable at rest a lone unit's hop carried round each of the six kinds of ring gives +1, so its four bands are those of the plain hop and its lowest state is single"
- Y2: "Y2 a sea filled to the two-part level: over the grid the highest level of the lowest band is not above the lowest level of the second band, so that filling the lowest band leaves states at its surface only where the two bands meet"
- Y3: "Y3 a half-filled sea: the product of the unit's four levels has one sign at every wave vector of the grid, so that levels at zero occur at isolated points only"

Verdict lines:

- "THE SIGN CAN BE LAID ON THIS NET, COSTS NOTHING IN SYMMETRY OR LIGHT, AND GIVES EXCLUSION" if W1, W2 and X1 to X8 all hold.
- "EXCLUSION ALONE DOES NOT MAKE THE TWO-PART WAVES THE LOW STATES" if Y1 holds and Y2 and Y3 both fail.
- Otherwise each test is named with its outcome, and no summary line is given that the tests do not support.

## 6. What I expect, written before computing (mine)

- W1, W2 and X1 to X6 hold, by the pencil argument of §3.
- X7 holds: with X2 and X4 the ring variables obey the same relations as the plain ones,
  so the levels must agree. This is the test I would least like to see fail.
- X8 holds: the six states form a ring of six with hop $t$, and the rule threads half a
  turn through it.
- Y1 holds. Y2 fails: from the levels of the spin step, the lowest band reaches $-t$ at the
  zone point H while the second band comes down to $-\sqrt3\,t$ at P, so they overlap.
  Y3 fails: the product of the four levels is $-3t^4$ at the zone centre and $+9t^4$ at P,
  so it changes sign on a whole surface between them. The published relative on this net
  reports a surface as well.

## 7. What this does not attempt

- Any choice of ring signs other than rest. Rings that prefer half a turn would change the
  bands and might remove the surface; that is a further changed assumption with its own
  frozen note.
- The published route from the sign to light, two-part charges on the cubic lattice
  (restricted hops and a tuned speed). It is not carried to this net here.
- Weight, speed and the moment. The spin step's figures for the speed stand.
- A spin on each sphere, the free cage, a second net. None is approved.
- Whether the medium has the sign. That is Grant's to rule on.

Sources. Retrieved 2026-12-22 through a summarising tool, in part: M. Levin and X.-G. Wen,
"Quantum ether: photons and electrons from a rotor model", arXiv:hep-th/0507118 (the
framing of their sign: it counts "the number of times that the link i crosses the curve"
drawn beside the path); M. Levin and X.-G. Wen, "Fermions, strings, and gauge fields in
lattice spin models", arXiv:cond-mat/0302460 (abstract: the quotation of §1); M. Hermanns
and S. Trebst, "Quantum spin liquid with a Majorana Fermi surface on the three-dimensional
hyperoctagon lattice", arXiv:1401.7678 (the quotations of §1; they report an "extended
two-dimensional Majorana Fermi surface" and take the rest state of the loops on numerical
grounds). From memory, not retrieved today: that in that spin model two bond terms
anticommute exactly when they share a site.
