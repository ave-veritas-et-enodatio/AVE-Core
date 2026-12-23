# The cage with rolling contact: what can still turn, seven round one against eight

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Program step chosen by Grant on
a card (§0). This note is committed before its tests are run. The order of commits can show
only that order; what was worked or known beforehand is declared in §5, and it is a great
deal: the answer to the two main tests was worked by head before this note was written.
Hypothesis level. Nothing here is a ruling. Paper only: the rank of fixed tables of numbers
built from fixed arrangements of spheres, and static searches for those arrangements.
Nothing is stepped in time and no engine code is used.

**Tags.** Kind: a count of free motions of a defined object. Where: one cage of eight or
nine spheres (local, three grains). How fast: static for the count; the report L6 gives
vibration rates. How strong: small signal, and exact at any size for rolling with centres
held. Depends on our net: not on the net. The srs net contains no trapped sphere, and its
closed chains have ten members.

**Labels.** *Grant*: his words. *Standard*: textbook. *Exact*: algebra or a count. *Mine*:
my argument, unaudited.

## 0. What was asked

*Grant* (card, 2026-12-23 11:41Z): chose "Same cage, with rolling contact" on "Choose the
next paper step now that the plain rule breaks the cage". The option read: "I put the
rolling rule (gears, as in the first medium) on the cage, count exactly what can still
turn, and compare seven round one with eight. Here the cage's shape matters."

His choice covers this paper test. It is not a ruling that the cage is the electron, nor
that touching voxels roll.

## 1. Assumptions, frozen

- **R1. The cages.** Equal spheres of diameter $d = 1$. *Seven round one:* seven in one
  closed chain, each touching its two neighbours and the trapped sphere, no two centres
  nearer than a diameter, the seven contacts fixing the trapped sphere's place. This is a
  family of shapes with four free bends. Used: the arrangement stored with the earlier
  result, and 200 more found by the same search. *Eight round one:* the zigzag of the
  earlier result, and 200 arrangements of eight in one closed chain found the same way.
- **R2. The contact law.** That of the first medium on this branch (its M3; Sources). For
  spheres $i$, $j$ touching along the unit vector $n$, with small displacements $u$ and
  small turns $\theta$,
  $\Delta = u_j - u_i - \tfrac d2(\theta_i + \theta_j)\times n$, and $\psi = \theta_j - \theta_i$.
  The part of $\Delta$ across $n$ is slide; the part of $\psi$ along $n$ is twist.
  *Rolling, twist free:* no slide at any contact; twist and roll cost nothing.
  *Rolling, twist gripped:* no slide and no twist.
  A **free motion** is a small motion that meets these at every contact.
- **R3. Two settings.** *Centres held* ($u = 0$, three turning freedoms a sphere): the
  setting of the first medium's rotation layer. *Centres free* (six freedoms a sphere, the
  cage taken alone, spheres staying in touch, $\Delta = 0$ in full): the six motions of the
  whole cage as one body always cost nothing and are not counted.
- **R4. The count.** Columns less rank of the table of conditions, a singular value below
  $10^{-9}$ of the largest being taken as zero.
- **R5. With centres held the count is exact at any size of motion**, because the
  conditions do not depend on how far the spheres have turned (*standard* for spheres).

## 2. The tests, frozen

L1, L2 and L3 can fail only if my algebra of §5 is wrong or some arrangement is special.
L4, L5 and L6 are reports with no pass mark; L4 and L6 are not known to me.

- L1: "L1 seven is locked: with centres held and twist free, the cage of seven round one has no free turning motion, for the stored arrangement and for every one of 200 arrangements of the family (rank 24 of 24)"
- L2: "L2 eight has one: with centres held and twist free, the cage of eight round one has exactly one free turning motion, for the zigzag and for every one of 200 arrangements of the family; in it the trapped sphere does not turn and each of the eight spins about its own line to the trapped sphere's centre, at equal rates, alternately one way and the other, to 1e-9"
- L3: "L3 gripped twist locks both: with centres held and twist gripped at every contact, neither cage has a free turning motion, in every arrangement tried"
- L4: "L4 report, centres free: the number of free motions beyond the six of the whole cage as one body, for seven and for eight round one, twist free and twist gripped, over the same arrangements"
- L5: "L5 report, what the trapped sphere adds: with centres held and twist free, the number of free turning motions of the bare chain of seven and of eight with no trapped sphere, of four round one at the corners of a tetrahedron, of the flat six round one, and of the shell of twelve round one"
- L6: "L6 report, how stiff the lock is: with centres held, twist free, slide stiffness k_t and turning inertia I, the least and the greatest of the 24 squared vibration rates of the cage of seven in units of k_t d^2/(4 I), over the arrangements, and the same for the zigzag of eight with its free motion left out"
- S1: "S1 verdict: if L1 and L2 hold, the verdict is LOCKED AT SEVEN, ONE MOTION LEFT AT EIGHT, meaning that with rolling contact and held centres no sphere of the cage of seven can turn without slipping while the cage of eight can; if L1 fails for the stored arrangement or for more than 5 of the 200, the verdict is NOT LOCKED; if L1 holds and L2 fails, the verdict is LOCKED AT SEVEN with what was found at eight stated; L4 says whether the lock survives when the centres are free; nothing here says that the cage holds a (2,3) or is the electron"

## 3. Method

- Arrangements: the search of the earlier result (a standard least-squares routine from
  random starts on the sphere), keeping those whose contacts fix the trapped sphere's
  place, until 200 are kept.
- The table: three rows a contact for $(\theta_i + \theta_j)\times n$ with centres held,
  or for $\Delta$ with centres free; one more row a contact for the twist where gripped.
  Rank and free motions from its singular values.
- L2: the one free motion found is compared with the stated one after scaling.
- L6: the squared rates are the values of the table's own square, in the unit named.

## 4. What would change the picture

A free turning motion of the cage of seven (L1 failing), or more than one of the cage of
eight. Either would mean the algebra of §5 is wrong.

## 5. Declared: worked or known before this note was committed

1. **The whole of L1 and L2, by head.** With centres held and twist free, the contact of
   the trapped sphere $c$ with sphere $j$ gives $\theta_j = -\theta_c + \lambda_j n_j$,
   with $n_j$ the line from the centre to sphere $j$ and $\lambda_j$ free. The contact of
   $j$ with its neighbour then needs $2\theta_c$ to lie in the plane of $n_j$ and
   $n_{j+1}$, for every $j$. Those planes share no line unless the arrangement is special
   (a flat chain is one such), so $\theta_c = 0$. What is left is $\lambda_{j+1} = -\lambda_j$ round the chain. On an odd
   chain that forces every $\lambda$ to zero. On an even chain it leaves one motion: each
   sphere spinning about its own line to the centre, neighbours opposite ways. It is the
   rule of a ring of gears.
2. By head, from the same lines: gripping the twist removes that one motion (L3). A bare
   chain of $N$ has $N$ free turning motions (a flat one has more). Four round one at a tetrahedron's corners
   have 7. The shell of twelve has none, because its twelve touch in triangles.
3. Counts made on 2026-12-22 for a picture of cages, by another line of work on this
   program and not on this branch (un-audited): the shell of twelve 0 with twist free and
   0 gripped; the flat ring of six round one 3 and 0; a flat ring of ten alone 11 and 3.
4. From the first medium: on the srs net three slide conditions meet three turning
   freedoms a sphere, and single rings of ten have rocking motions (Sources).
5. Nothing was computed for this note before it was committed. L4 and L6 are not known.

## 6. Expected

L1, L2, L3 hold in every arrangement. L5: 7 and 8 for the bare chains, 7 for the
tetrahedron, 3 for the flat six, 0 for the shell. L4: I do not know; a plain count of
conditions against freedoms gives none beyond the six for seven and at least one for
eight. L6: I do not know. Verdict expected: LOCKED AT SEVEN, ONE MOTION LEFT AT EIGHT.

## 7. Not attempted here

What a locked cage would carry, or weigh. Slip: what happens when a contact gives way.
Cages of nine to eleven. Unequal spheres. Any link to a (2,3).

## Sources

- `research/2026-12-21_derivation-01-small-signal-wave-equation_prereg.md`:45: "\Delta = u_j - u_i - \tfrac{d}{2}\,(\theta_i + \theta_j)\times n"
- same file :53: "Four stiffnesses: push ($k_n$), slide ($k_t$), twist ($k_w$), roll ($k_r$)."
- `research/2026-12-21_derivation-03-far-field-of-a-winding_result.md`:44: "The medium is exactly balanced: three slide conditions per sphere against three"
