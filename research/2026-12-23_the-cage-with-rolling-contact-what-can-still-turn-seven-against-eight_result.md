# The cage with rolling contact: seven round one is locked and eight keeps one motion. The trapped sphere is what locks, the reverse of its part under the plain rule. The lock goes by odd count, is not special to seven, holds any pattern and chooses none — RESULT

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Ranks of fixed tables built from fixed
arrangements of spheres, static searches for those arrangements, and a two-colouring of
the net. No engine code, nothing stepped in time, no KB or manuscript edit, no claim
minted, no matrix row, no status changed.

Prereg-file: research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_prereg.md
Prereg-commit: abafd969667c1d8b204f680c5deaac98454aab52

**What this is.** The result of the step Grant chose by card on 2026-12-23 11:41Z ("Same
cage, with rolling contact"). The earlier note fixed the cages, the contact law and the
tests, and was committed before its tests were run. Its §5 declares that the answer to the
three pass tests had been worked by head beforehand, so their holding confirms that algebra
and is not a discovery. What was not known beforehand is L4, L6 and everything in §3.
Every figure below is filled by script from stored output.

**Tags.** Kind: an exact count of the free motions of a defined object. Where: one cage of
eight or nine spheres (local, three grains). How fast: the counts are of velocities at an
instant and hold at every instant; L6 gives vibration rates, all of the order of the
grain's own rate. How strong: with centres held, any size of turn; with centres free, the
first order, which is enough to show a body rigid. Depends on our net: not on the net, and
the net as built cannot show it: every closed chain on the srs net has an even number of
spheres (§3.6) and no sphere on it is touched by a closed chain.

**Labels.** *Grant*, *Mine*, *Standard*, *Exact*: as in the other notes on this branch.
"Rolling" means no slide at a contact. "Twist free" means the two spheres may spin
against each other about the line joining them at no cost; "twist gripped" means they may
not. A "free motion" is one that meets these at every contact.

## 0. One screen

**By the rule fixed beforehand: LOCKED AT SEVEN, ONE MOTION LEFT AT EIGHT.** All three
pass tests hold in every arrangement tried.

1. **Seven round one: no sphere can turn.** With rolling contact and held centres, the
   cage of seven round one has no free turning motion, in 201 of 201 arrangements.
   With centres held this is exact for a turn of any size (L1).
2. **Eight round one: one motion is left.** Each of the eight spins about its own line to
   the trapped sphere, alternately one way and the other, at equal rates, and the trapped
   sphere stands still. 201 of 201 arrangements (L2). Gripping the twist removes it
   (L3).
3. **The trapped sphere is what locks.** A chain of seven with nothing inside has seven
   free motions. Put the eighth sphere in and none is left (L5). Under the plain rule of
   the earlier note the trapped sphere did the reverse: it removed every state the bare
   chain could hold.
4. **It goes by odd and even, not by the cage's shape, and seven is not the smallest.**
   Three, five, seven and nine round one are locked; four, six, eight and ten keep one
   motion (§3.3, §3.4). Within the family of seven the lock is about equally firm
   everywhere. Seven is the first single closed chain that both stops the turning and
   pins the trapped sphere's place. A cage that is not one chain does both with one sphere
   fewer: six round one in two triangles of three, on opposite sides (§3.8).
5. **The lock survives when the centres are free.** Seven round one, taken alone in
   space with rolling contact, is one rigid body: 42 conditions against
   42 freedoms, none spare and none left over. Eight keeps its one motion (L4).
6. **The lock holds any pattern and chooses none** (*mine*, §4). Nothing in the cage of
   seven can turn, so whatever pattern its spheres carry stays, a (2,3) or any other. And
   rolling stores nothing in a pattern at rest. It is a hold with no weight and no choice.
7. **Its own rates are the grain's.** If the contacts have slide stiffness, the locked
   cage vibrates at 0.53 to 5.74 times $c/d$ of the first medium (L6).
8. **Our net cannot show this lock.** Every closed chain on the srs net is even, and on
   any such net all the spheres can turn together, neighbours opposite ways, at no cost
   (§3.6).

## 1. His choice, and a question of his

*Grant* (card, 2026-12-23 11:41Z): chose "Same cage, with rolling contact" on "Choose the
next paper step now that the plain rule breaks the cage". Not a ruling that the cage is
the electron, nor that touching voxels roll.

*Grant* (typed, 2026-12-23 11:41Z, just before): "1. Is the 2,3 in the trapped voxel or a
bulk property of all of the spheres". He was answered at once: neither, in what has been
worked; the two counts belong to the closed chain round the trapped sphere, a single
sphere cannot carry them, the trapped sphere cannot feel them, and a (2,3) living in the
trapped voxel's own surface would be a different object, not yet tested. Checked against
this branch: that agrees with the two earlier results as far as they go (seven is the
fewest that can carry the counts; the trapped sphere's energy is the same whichever way it
faces). What this note adds: under rolling contact the lock is likewise a property of all
eight together. Take the trapped sphere away and the seven can turn; open one contact of
the chain and one motion comes back (§3.5).

## 2. The tests, one by one

Arrangements: the stored one and 200 more for seven (891 searches), the zigzag and 200
more for eight (542 searches). Each keeps neighbours touching to $10^{-9}$, no two
centres nearer than a diameter, and the trapped sphere's place fixed by its contacts.

- Frozen (L1): "L1 seven is locked: with centres held and twist free, the cage of seven round one has no free turning motion, for the stored arrangement and for every one of 200 arrangements of the family (rank 24 of 24)"
  **Holds.** No free turning motion in 201 of 201, the stored arrangement included.
  The smallest singular value of the table stays between 0.093 and 0.110 of
  the largest, so no arrangement of the family is near to unlocking. Worked by head
  beforehand; it could hardly fail.
- Frozen (L2): "L2 eight has one: with centres held and twist free, the cage of eight round one has exactly one free turning motion, for the zigzag and for every one of 200 arrangements of the family; in it the trapped sphere does not turn and each of the eight spins about its own line to the trapped sphere's centre, at equal rates, alternately one way and the other, to 1e-9"
  **Holds.** Exactly one free turning motion in 201 of 201, the zigzag included. It
  differs from the stated motion by at most 5.6e-16; the trapped sphere's turn in it
  is at most 2.6e-16. Worked by head beforehand; it could hardly fail.
- Frozen (L3): "L3 gripped twist locks both: with centres held and twist gripped at every contact, neither cage has a free turning motion, in every arrangement tried"
  **Holds.** None in 201 of 201 and none in 201 of 201.
- Frozen (L4): "L4 report, centres free: the number of free motions beyond the six of the whole cage as one body, for seven and for eight round one, twist free and twist gripped, over the same arrangements"
  **Report.**

| Cage | Twist | Free motions beyond the six of the whole cage |
|---|---|---|
| Seven round one | free | 0, in 201 of 201 |
| Seven round one | gripped | 0, in 201 of 201 |
| Eight round one | free | 1, in 201 of 201 |
| Eight round one | gripped | 0, in 201 of 201 |

- Frozen (L5): "L5 report, what the trapped sphere adds: with centres held and twist free, the number of free turning motions of the bare chain of seven and of eight with no trapped sphere, of four round one at the corners of a tetrahedron, of the flat six round one, and of the shell of twelve round one"
  **Report.**

| Object (centres held, twist free) | Free turning motions |
|---|---|
| Chain of seven, nothing inside | 7, in 201 of 201 |
| Chain of eight, nothing inside | 8, in 201 of 201 |
| Four round one at a tetrahedron's corners (they do not touch each other) | 7 |
| Flat six round one | 3 (twist gripped: 0) |
| Shell of twelve round one (36 contacts) | 0 |

  All as expected in §6 of the earlier note. The flat six and the shell agree with the
  counts made for a picture on 2026-12-22 that the earlier note declared.
- Frozen (L6): "L6 report, how stiff the lock is: with centres held, twist free, slide stiffness k_t and turning inertia I, the least and the greatest of the 24 squared vibration rates of the cage of seven in units of k_t d^2/(4 I), over the arrangements, and the same for the zigzag of eight with its free motion left out"
  **Report.** In units of $k_t d^2/(4I)$:

| Cage | Least squared rate | Greatest squared rate | Greatest over least |
|---|---|---|---|
| Seven round one, over 201 arrangements | 0.0710 to 0.0852 | 6.851 to 8.238 | 82 to 115 |
| Eight round one (zigzag), free motion left out | 0.2829 | 8.415 | 30 |

- Frozen (S1): "S1 verdict: if L1 and L2 hold, the verdict is LOCKED AT SEVEN, ONE MOTION LEFT AT EIGHT, meaning that with rolling contact and held centres no sphere of the cage of seven can turn without slipping while the cage of eight can; if L1 fails for the stored arrangement or for more than 5 of the 200, the verdict is NOT LOCKED; if L1 holds and L2 fails, the verdict is LOCKED AT SEVEN with what was found at eight stated; L4 says whether the lock survives when the centres are free; nothing here says that the cage holds a (2,3) or is the electron"
  **LOCKED AT SEVEN, ONE MOTION LEFT AT EIGHT.** By L4 the lock survives when the centres
  are free. As fixed beforehand, nothing here says that the cage holds a (2,3) or is the
  electron.

## 3. Added after the tests were run (not fixed beforehand)

1. **Conditions against freedoms.** A contact gives two independent conditions with
   centres held and three with centres free.

| Cage | Setting | Freedoms | Conditions | Independent | Spare conditions | Free motions |
|---|---|---|---|---|---|---|
| Seven round one | centres held | 24 | 28 | 24 | 4 | 0 |
| Seven round one | centres free | 42 beyond the six | 42 | 42 | 0 | 0 beyond the six |
| Eight round one | centres held | 27 | 32 | 26 | 6 | 1 |
| Eight round one | centres free | 48 beyond the six | 48 | 47 | 1 | 1 beyond the six |

   With centres free a closed chain of $N$ round one always has $6N$ conditions against
   $6N$ freedoms beyond the six (*exact*, a count). At seven none is spare and nothing
   moves. At eight one condition repeats the others and one motion is left.
2. **The motion left at eight is the same with the centres free.** The alternate spinning
   breaks the centres-free conditions by 4.2e-17, moves no centre, and is not a motion
   of the cage as one body (0.969 of it lies outside those six).
3. **Nine and ten.** Nine round one: no free turning motion in 40 of 40 arrangements. Ten
   round one: exactly one in 40 of 40. Centres held, twist free.
4. **Three to six.** None of these pins the trapped sphere's place (the earlier result),
   but the turning goes the same way:

| Chain round one | Arrangements | Free turning motions, centres held | Beyond the six, centres free |
|---|---|---|---|
| Three | 40 | 0 | 0 |
| Four | 40 | 1 | 1 |
| Five | 40 | 0 | 0 |
| Six | 40 | 1 | 1 |

   Three round one is four spheres all touching each other. So the turning lock begins at
   the smallest odd count, not at seven.
5. **Which contact matters.** Open one contact of the chain of seven, keeping the trapped
   sphere: one free motion comes back, whichever contact it is. Open instead one
   contact to the trapped sphere: still none. Open one contact of the chain of
   eight: still one. It is the closing of an odd chain round the trapped sphere that
   locks.
6. **The net as built.** The srs net can be coloured with two colours so that every
   contact joins unlike colours, on blocks of 1728 and 4096 spheres. So every
   closed chain on it has an even number of spheres. On any such net, turn every sphere of
   one colour by the same small turn and every sphere of the other colour by its opposite:
   $\theta_i + \theta_j = 0$ at every contact, so no contact slides (*exact*, by head).
   That is three free motions for the whole net however large it is. In my reading it is
   why the first medium has waves that cost nothing at long wavelength, and it means
   nothing on that net can be locked in the way found here.
7. **The rates of L6 in the first medium's own unit.** There $c^2 = k_t d^4/(16 I)$, so
   $k_t d^2/(4I) = 4c^2/d^2$. Seven round one: lowest rate 0.53 to 0.58 $c/d$, highest
   5.24 to 5.74 $c/d$. Eight (zigzag): 1.06 and 5.80 $c/d$. For comparison,
   the single rings of ten of that medium rock at 2 and 2.83 $c/d$.
8. **A cage that is not one closed chain.** Six round one, in two triangles of three
   touching spheres on opposite sides of the trapped sphere (seven spheres, 12
   contacts). Centres held, twist free:

| Cage | Place of the trapped sphere fixed | Free turning motions | Beyond the six, centres free |
|---|---|---|---|
| Two triangles, second triangle turned a sixth of a turn (antiprism) | yes | 0 | 0 |
| Two triangles, second triangle straight below the first (prism) | yes | 0 | 0 |
| Two triangles, the second tilted at random (60 kept of 60 tried) | yes, by selection | 0 in 60 of 60 | 0 in 60 of 60 |

   So this smaller cage pins the place, stops all turning and is rigid when taken alone.
   A triangle with one sphere opposite (four round one, five spheres) pins the place and
   keeps one free motion, the spin of the single sphere about its line to the centre;
   gripping the twist removes it. Smaller cages were not searched exhaustively.

## 4. What it means (*mine*)

1. **The two laws give the trapped sphere opposite parts.** Where touching neighbours
   prefer to agree, a sphere touched by all the others ties them to one common frame and
   every winding goes. Where touching neighbours roll, the same sphere takes away every
   way the chain had of turning. The first is a field's law and does not see the direction
   of a contact. The second is what two bodies in contact do.
2. **Why odd locks.** Rolling on the trapped sphere leaves each outer sphere one thing it
   can do: spin about its own line to the centre. Rolling on its neighbour then makes
   neighbours spin opposite ways. Round an even chain that closes; round an odd chain it
   cannot. This is the rule of a ring of gears. It is not the bare chain that jams: a bare
   chain of seven in space has seven free motions, because spheres, unlike gears on fixed
   axles, can choose their axes. The trapped sphere is what takes that choice away.
3. **What the lock does not do.** With centres held and no slip, nothing in the cage of
   seven turns by any amount. A (2,3) put on it could not unwind. Neither could any other
   pattern, so the lock does not pick out (2,3). And rolling stores nothing in a pattern
   at rest: with no slip there is no slide, and every pattern costs nothing. So the plain
   rule gave the (2,3) an energy and no hold, and rolling gives a hold and no energy.
   Neither alone is a particle. Whether the two act together is not worked here and is
   his to rule.
4. **Seven is not singled out.** His two candidates met at seven round one because seven
   is the fewest in one closed chain that pin the trapped sphere's place. Under rolling
   contact that cage also stops all turning, because seven is odd; eight pins the place
   and does not. But six round one in two triangles pins the place and stops all turning
   with one sphere fewer (§3.8). So under rolling contact "the smallest way to lock a
   single voxel inside" is not seven round one. The smallest found here is six round one,
   and that cage is not one closed chain, so counts taken round a chain, as the earlier
   note defined them, have no place on it. Nothing here singles out a (2,3).
5. **Size.** The lock's own rates are of the order of $c/d$, the grain's rate, like every
   lock found on this branch. On the later medium's limit for the grain ($5\times10^{-28}$
   m) that is at least $4\times10^{14}$ times the electron's own rate. Not a test.
6. **A correction to my own card.** I wrote "Here the cage's shape matters". It does not,
   beyond the cage not being flat: the count goes by odd and even.

## 5. Where my expectations were off

L1, L2, L3 and L5 came out as worked beforehand. L4 came out as the plain count suggested.
L6 was not known. Not foreseen and found afterwards: that three and five round one lock as
well (§3.4), so that the lock is not a fact about seven; that opening a contact to the
trapped sphere does not unlock the cage (§3.5); and that a smaller cage, not one closed
chain, locks in full (§3.8). The earlier result's sentence that the two candidates meet at
seven round one holds for single closed chains only.

## 6. Published work, looked up after the tests were run

- R. Mahmoodi Baram, H. J. Herrmann and N. Rivier, "Space-filling bearings in three
  dimensions", Physical Review Letters 92, 044301 (2004), arXiv cond-mat/0312460. From
  its summary: "a packing which contains only loops with even number of spheres can be
  constructed in a self-similar way", in which the spheres turn without slip. Retrieved
  today.
- D. V. Stäger, N. A. M. Araújo and H. J. Herrmann, "Prediction and control of slip-free
  rotation states in sphere assemblies", Physical Review Letters 116, 254301 (2016),
  arXiv 1505.07348. Its summary states that an assembly with only even loops has a
  slip-free state with at least four degrees of freedom. Retrieved today. Three of the
  four are the opposite turns of §3.6; the fourth, each sphere spinning about its line
  from one common point, alternately, is the motion left at eight (*mine*, by head, not
  checked against the paper's own text).

So a net of touching spheres with only even closed chains, turning without slip, is a
known object in the study of grains, where it is named a bearing. What this note adds is a
count for these particular cages.

## 7. Which of these depend on our net

None is on the net. L1 to L6, §3.1 to §3.5 and §3.8 hold for any equal spheres so
arranged. Only §3.6 is about the srs net, and the property it uses is that the net can be
two-coloured.

## 8. For Grant

1. Whether touching voxels roll (no slip), prefer to agree, or both. The two give the
   trapped sphere opposite parts.
2. If they roll: the net as built has only even closed chains and no trapped sphere, so
   nothing on it locks. Whether the medium is to have cages at all is the open question of
   the medium again.
3. What gives a locked pattern its weight. Rolling alone gives none.
4. Whether the object has to be one closed chain, so that counts round it mean something,
   or may be any cage that locks. Under rolling contact the two part company: the
   smallest lock found is not a chain.
5. The four rulings asked in the result on the electron's object still stand open.

## Sources

- `research/2026-12-21_derivation-01-small-signal-wave-equation_prereg.md`:45: "\Delta = u_j - u_i - \tfrac{d}{2}\,(\theta_i + \theta_j)\times n"
- `research/2026-12-21_derivation-03-far-field-of-a-winding_result.md`:44: "The medium is exactly balanced: three slide conditions per sphere against three"
- The two earlier results: `research/2026-12-23_the-electrons-object-defined-from-first-principles_result.md` and `research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_result.md`.
