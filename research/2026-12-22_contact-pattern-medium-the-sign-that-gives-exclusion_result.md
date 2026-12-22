# The sign that gives exclusion, laid on the srs net — RESULT: THE SIGN CAN BE LAID ON THIS NET, COSTS NOTHING IN SYMMETRY OR LIGHT, AND GIVES EXCLUSION; EXCLUSION ALONE DOES NOT MAKE THE TWO-PART WAVES THE LOW STATES

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Exact algebra of signs on blocks of the
net, eigenvalues of fixed matrices for two small clusters and for the unit's four bands, and
arithmetic. No engine code, nothing stepped in time, no relaxation by repeated steps, no KB
or manuscript edit, no claim minted, no matrix row, no status changed.

Prereg-file: research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_prereg.md
Prereg-commit: 5a62e2f0c12eab0647fd59fa7da334b20941ba23

**What this is.** The result of the step Grant chose. The claim, the changed assumption, the
method and thirteen pass tests were committed before anything was computed (commit
`5a62e2f`). Nothing in the frozen part was changed afterwards. Read-outs that the frozen
part did not list are marked "extra".

**Grant's choice.** *Grant* (decision card, 2026-12-22 17:23Z): "The sign that gives
exclusion".

**This step changes an assumption.** A sign is put on the hop and on the ring term together
(§2 of the frozen note). Nothing found here is carried into the other notes of this branch
unless Grant rules that the medium has the sign.

**Labels and tags.** *Grant*, *Mine*, *Standard*, *Corpus*: as in the other notes on this
branch. Kind: exact relations between operators, and levels. Where: a rule laid at each
contact, reaching only the contacts that share a sphere with it; tested on closed blocks of
256 and 500 spheres, on two small clusters, and over the zone of wave vectors. How fast:
static relations; nothing moves. How strong: whole units of the count, rings at rest.

---

## 0. One screen

- **All eleven tests of the claim hold. Both tests of "is exclusion enough" fail, as
  expected.** Both frozen summary lines apply; they are the title.
- **The rule, in one line.** Two hops count with opposite sign, according to the order they
  are made in, exactly when their contacts share a sphere. Everything else follows.
- **It can be laid on this net.** On blocks of 256 and 500 spheres, every pair of ring
  variables still commutes, every ring variable commutes with every hop, and no ring is
  forced off rest. Every pair was checked, more than a million in all.
- **It costs nothing in symmetry.** Which contact of a pair carries the mark is a
  convention: any two markings differ by a relabelling of signs that depends on the pushes
  alone. What is left when the convention is taken away picks out no direction and no
  sphere.
- **It costs nothing in light.** With no unit present, one cell has exactly the same levels
  with the rule and without it. The two sets of states differ only by a relabelling of
  signs.
- **It gives exclusion.** The exchange test gives $-1$ at every sphere. Two units on a star
  of four have the levels of two particles that cannot share a state: every sum of two
  different one-unit levels, and no level counted twice, to within the small corrections
  the frozen tolerance allowed for.
- **What it does not give.** A lone unit has the same bands as before, with a single
  lowest state at the zone centre. A sea of units filled up to the two-part waves still has
  a whole surface of other states at its top. The weight and the speed are untouched.
- **One thing worth Grant's eye (mine).** In the one published relative on this same net,
  this pattern of signs is not put in by hand. It comes from a spin on each sphere, with
  the three contacts of a sphere tied to the spin's three axes. "A spin on each sphere" was
  one of the options on the card that was not taken. That relative has no light and no
  electric charge, so it does not replace this step; it says where such a sign could come
  from.

## 1. The frozen tests and their outcomes

- Frozen (W1): "W1 plain medium: with no marks every pair of hops commutes and the exchange test at every sphere gives +1, on both blocks"
  - Outcome: HOLDS. With no marks all 73,536 pairs of hops on the smaller block and all 280,875 on the larger commute, and the exchange test gives $+1$ at all 256 and all 500 spheres.
- Frozen (W2): "W2 the rule can be laid: on both blocks a marking exists in which, of every two contacts sharing a sphere, exactly one is in the other's set, and no set holds a contact that does not share a sphere with its own"
  - Outcome: HOLDS. Both markings (the cycle round each sphere, and the random one) meet both conditions on both blocks.
- Frozen (X1): "X1 hops: two dressed hops anticommute when their contacts share a sphere and commute when they do not, for every pair on both blocks and both markings"
  - Outcome: HOLDS. On both blocks and both markings, two dressed hops anticommute exactly when their contacts share a sphere. Every pair was checked.
- Frozen (X2): "X2 rings: every ring variable commutes with every other ring variable and with every dressed hop, for every pair on both blocks and both markings"
  - Outcome: HOLDS. Of 73,536 and 280,875 pairs of ring variables none anticommute. Of 147,456 and 562,500 pairs of a ring variable and a hop none anticommute. Both markings.
- Frozen (X3): "X3 exchange: the exchange test at every sphere of both blocks gives -1, for both markings"
  - Outcome: HOLDS. $-1$ at every one of the 256 and the 500 spheres, for both markings.
- Frozen (X4): "X4 no ring is forced off rest: the ordered product of the three ring variables of every cell is exactly the identity"
  - Outcome: HOLDS. For all 256 and all 500 cells the ordered product of the three ring variables is exactly the identity: sign $+1$, no step left over, no sign factor left over.
- Frozen (X5): "X5 support: every ring variable is the plain ring variable times signs on that ring's own contacts and legs only, and is the same wherever on the ring the path starts"
  - Outcome: HOLDS. Every ring variable steps its own ten contacts once and carries sign factors only on its own contacts and legs. Started from three different places on the ring it is the same operator.
- Frozen (X6): "X6 convention: for the two markings of one block, a single sign that depends on the pushes alone carries every dressed hop of one into the dressed hop of the other"
  - Outcome: HOLDS. The two markings differ by a pattern that is the same read either way round between any two contacts. The sign $(-1)$ raised to the sum of the products of the pushes over that pattern carries each dressed hop of one marking into the other's, on both blocks.
- Frozen (X7): "X7 light untouched: on one cell with no unit the forty lowest levels with the rule and without it agree to 1e-10 in units of hbar c/d"
  - Outcome: HOLDS. On three cells and both markings (127 states each) the forty lowest levels agree exactly; the lowest is $-5.107745$.
- Frozen (X8): "X8 exclusion in the levels: on the star of four with two units the six lowest levels, measured from their mean, are -sqrt(3) t twice, 0 twice and +sqrt(3) t twice with the rule, and -2t, -t twice, +t twice and +2t without it, each to within 0.01 t"
  - Outcome: HOLDS. With the rule: $-1.73155\,t$ twice, $-0.0030\,t$, $+0.0010\,t$, $+1.73255\,t$ twice; the largest departure from the frozen values is $0.0030\,t$. Without it: $-2.0010\,t$, $-0.9995\,t$ twice, $+1.0005\,t$ twice, $+1.9990\,t$; largest departure $0.0010\,t$.
- Frozen (Y1): "Y1 lone unit: with every ring variable at rest a lone unit's hop carried round each of the six kinds of ring gives +1, so its four bands are those of the plain hop and its lowest state is single"
  - Outcome: HOLDS. The ring's variable is by the rule the hop carried once round, so at rest it is $+1$, and X4 shows no ring is forced off rest. The bands are then those of the plain hop: lowest level $-3t$ at the zone centre, at one grid point only, with the next level there at $+t$.
- Frozen (Y2): "Y2 a sea filled to the two-part level: over the grid the highest level of the lowest band is not above the lowest level of the second band, so that filling the lowest band leaves states at its surface only where the two bands meet"
  - Outcome: FAILS, as expected. The lowest band rises to $-t$ at the zone point H. The second band comes down to $-\sqrt3\,t = -1.732\,t$ at P. They overlap by $0.732\,t$.
- Frozen (Y3): "Y3 a half-filled sea: the product of the unit's four levels has one sign at every wave vector of the grid, so that levels at zero occur at isolated points only"
  - Outcome: FAILS, as expected. The product of the four levels is negative at 1,518 of the 13,824 grid points, positive at 12,230 and zero at 76. It is $-3t^4$ at the zone centre and $+9t^4$ at P.

Both frozen summary lines are supported: W1, W2 and X1 to X8 hold; Y1 holds and Y2 and Y3
fail.

## 2. What the rule is, written out

*Mine.* Write $X_c$ for the hop along contact $c$ (it raises the whole-number push $E_c$ by
one) and $Z_c = (-1)^{E_c}$. The dressed hop is
$\tilde t_c = X_c\prod_{c'\in T(c)}Z_{c'}$, where $T(c)$ holds, for each of the four
contacts that share a sphere with $c$, either that contact or not, such that of every two
contacts sharing a sphere exactly one is in the other's set. Then:

- $\tilde t_c\tilde t_{c'} = -\tilde t_{c'}\tilde t_c$ when $c$ and $c'$ share a sphere, and
  $+$ otherwise (X1);
- the ring's variable $\tilde B_r$ is the ordered product of the dressed hops once round
  the ring. It is the plain ring variable times a sign in front and sign factors on the
  ring's own contacts and legs (X5).

**Why the rings stay compatible (mine; the pencil argument of the frozen note, now checked
by X2).** Two ring variables commute or anticommute according to the number of spheres at
which the two rings part company. With three contacts at every sphere, two rings that meet
share whole stretches of contacts and each stretch has two ends. The number is always even.

**The exchange test.** At a sphere with contacts to three neighbours, carry one unit out
along the first, bring a second unit in along the third, and carry it out along the second;
then do the same with the first and second swapped. The two results are the same two units
with their places exchanged. Three pairs of hops are reordered between the two, all three
share the sphere, and an odd number of sign changes is left: $-1$ (X3).

## 3. The numbers

### 3.1 The blocks

| | smaller block | larger block |
|---|---|---|
| spheres, contacts, rings, cells | 256, 384, 384, 256 | 500, 750, 750, 500 |
| pairs of hops checked | 73,536 | 280,875 |
| pairs of ring variables checked | 73,536 | 280,875 |
| pairs of a ring variable and a hop | 147,456 | 562,500 |
| ring variables with a minus in front, cycle marking | 208 | 400 |
| ring variables with a minus in front, random marking | 188 | 364 |

The last two rows are extra. They show what the frozen note warned of: in the old variables
some rings rest at a ring sum of zero and some at half a turn when their marked pushes are
even, and which is which depends on the marking. X4 and X7 show that this does no harm: the
relations between the ring variables are those of the plain medium.

### 3.2 One cell with no unit

Three cells of the smaller block, 127 states each (three flows along the cell's three
chains, adding to zero, each cut off at $\pm6$). Ring energy $-\kappa\cos$ of the ring's
phase, push energy $\hbar^2/2\rho$ per contact.

| | plain | with the rule |
|---|---|---|
| lowest level ($\hbar c/d$) | $-5.107745$ | $-5.107745$ |
| largest difference among the forty lowest | | 0 |

*Extra.* On one of the cells, with the cycle marking, the rule changes the sign of 228 of
the 342 off-diagonal entries of the matrix (each pair of states counted once). A relabelling of the signs of 60 of the 127
states turns the one matrix into the other exactly. And the test could have failed: turning
one ring of the cell to prefer half a turn, with nothing else changed, raises the lowest
level by 2.69.

### 3.3 Two units on a star of four

$U=1$, $t=0.001$; ten states. One unit alone on the star has the levels $-\sqrt3\,t$, 0, 0
and $+\sqrt3\,t$.

| | six lowest levels, from their mean, in units of $t$ | the four with both units on one sphere |
|---|---|---|
| without the rule | $-2.0010$, $-0.9995$, $-0.9995$, $+1.0005$, $+1.0005$, $+1.9990$ | $U$ above the six |
| with the rule | $-1.73155$, $-1.73155$, $-0.0030$, $+0.0010$, $+1.73255$, $+1.73255$ | $U$ above the six |
| two particles that cannot share a state | $-\sqrt3$, $-\sqrt3$, 0, 0, $+\sqrt3$, $+\sqrt3$ | |

The small departures are of the size $t^2/U$, from the states with both units on one
sphere. Three different markings of the star give the same levels (extra).

*Mine.* Without the rule the six levels are not sums of one-unit levels at all: the two
units get in each other's way through $U$. With the rule they are the six sums of two
different one-unit levels. The lowest is $-\sqrt3\,t + 0$, not twice $-\sqrt3\,t$: the
two units cannot both take the lowest one-unit level, and apart from that they do not
disturb each other. That is exclusion as it shows in levels.

### 3.4 The lone unit's bands

| point of the zone | levels, in units of $t$ |
|---|---|
| centre | $-3$, $+1$, $+1$, $+1$ |
| P | $-\sqrt3$, $-\sqrt3$, $+\sqrt3$, $+\sqrt3$ |
| H | $-1$, $-1$, $-1$, $+3$ |

These are the spin step's levels. On a grid of 24 points a side:

- the lowest level is $-3t$, at the zone centre only (Y1);
- the lowest band reaches $-t$ at H and the second comes down to $-1.732\,t$ at P (Y2).
  *Extra:* with the sea filled exactly to the two-part level, the lowest band is left
  unfilled at 501 of the 13,824 grid points, 3.6 per cent of the zone, in a region that
  includes H;
- the product of the four levels is negative over 11.0 per cent of the zone, in regions
  that include the centre and H, and positive over the rest but for the points where it is
  zero (Y3). So a half-filled sea ends on closed
  surfaces, not at points. The published relative on this net reports the same thing for
  its own particles.

## 4. What I expected and what came out

Every expectation of the frozen note's §6 was met: W1, W2 and X1 to X8 hold, Y1 holds, Y2
and Y3 fail for the reasons given there. Nothing came out differently. The one thing I had
not foreseen is in §3.1: how many ring variables carry a minus in front (about half), which
is why the frozen wording on the ring's rest value had to be loosened before the freeze.

## 5. What it means (mine)

- **Exclusion is available on this medium at a known price.** The price is one rule of
  hardware: the sign of a hop depends on whether the pushes on the neighbouring contacts are
  odd or even, and the ring term follows the hop. It needs the pushes to be whole numbers,
  which is assumption Q. It needs nothing else: no marked direction, no change to the
  light, no extra constant.
- **What the rule does, said plainly.** Each hop reads whether the pushes on some of the
  contacts next to it are odd or even, and takes its sign from that. Two hops made at one
  sphere each change what the other reads, so the order they are made in matters by a
  sign. Nothing in this is a mechanism for why a sphere's contacts should behave so.
- **Where such a rule could come from.** Not derived here. The published relative gets the
  same pattern from a spin on each sphere. Whether that can be joined to this branch's
  angles so as to keep the light and the charge is not known to me and was not looked for
  in print beyond the survey.
- **What stays open for the electron.** Of the four things the spin step said have to be
  true, this supplies the first, as a rule and not as a consequence. The other three stand:
  the unit's lowest states are not two-part, their speed is not light's, and the weight is
  the grain's. Exclusion makes a filled sea possible, which the count without it could not
  have; but on the plain bands no filling leaves only the two-part waves at the top.
- **What the rule would change elsewhere, if adopted.** Units that obey exclusion cannot
  all take one state, so the in-step state of the one-angle step, as found there, would not
  be open to single units. That is standard reasoning and was not tested here.

## 6. Limits

- The light is shown untouched by the relations between ring variables on the blocks (X2,
  X4) and by the levels of one cell (X7). The whole medium's waves were not recomputed.
- A closed block has three further relations between its rings, one for each way a sheet
  of rings can wrap right round it. They were not examined; they concern the block's
  closure, not the medium.
- The rule does not forbid two units on one sphere. That state exists at a cost $U$ above
  two units apart, with or without the rule (§3.3). Exclusion here is the sign under
  exchange.
- Y1 holds by the rule's own wording for the ring signs. Rings that rest at half a turn
  would change the bands; that was set aside in the frozen note.
- The star test takes the two units' lines of push out through the centre and allows no
  pair to be made.
- Only two markings were tried on the blocks. X6 shows why a third would add nothing.
- Papers were read through a summarising tool, in part.

## 7. What follows

The spin step's list is unchanged except that its first item now has a known way to be
met. The paper steps open from here are each a further change of assumption with its own
frozen note. The choice is Grant's and none is started:

1. **Ring signs other than rest.** Let chosen rings rest at half a turn, in every pattern
   that repeats with the net and forces no cell off rest, and ask whether any leaves only
   two-part waves at the top of a filled sea. A short, finite list of 4-by-4 band problems.
   The construction in print for the cubic lattice takes this road (half a turn through
   chosen squares); its later section was not read in full for this step.
2. **A spin on each sphere as the source of the sign.** What it would take to get this rule
   from a spin on each sphere and keep the light and the charge.
3. **What law gives the big ratio.** The option of the earlier card that was not taken: the
   weight and the second length, with spin set aside.

## 8. Checks

- Every frozen line of §1 is copied from the frozen note by a script, not retyped.
- The sign of every product is kept exactly: each operator is held as a sign, a whole-number
  power of each hop and a parity of each sign factor. The rule for pairs was checked
  against direct multiplication on 2,000 random pairs for each block and marking, with no
  mismatch.
- With no marks the same machinery gives the plain medium's answers (W1).
- Each block has as many cells as spheres, as the earlier steps found.
- Scripts and outputs are kept with the project's files (three scripts and three output
  files for this step); they are not part of the repository.
- Sources are those listed in §7 of the frozen note. Nothing further was retrieved for the
  result.
- Every figure in §1 and §3 was read from the stored output after the note was drafted.

## 9. Dated addition, 2026-12-22 (21:20Z): two corrections from the step that followed

*Mine.* Found while freezing and working the next step
(`research/2026-12-22_contact-pattern-medium-ring-signs-other-than-rest_prereg.md` and its
result). Nothing above is altered.

- §7, item 1, described the ring-sign problems as 4-by-4. They are not. No pattern of hop
  signs that repeats with the net gives any ring a half turn, so the least problems are
  8-by-8; the largest on the list worked there is 32-by-32.
- The two sea tests here (Y2 and Y3) fill one unit's levels with units. A sea of charged
  units needs a fixed background count for its field to stay finite, and M2 as it stands
  has none. That was not stated here. It does not change either outcome.

