# The cage with rolling contact: seven round one is locked and eight keeps one motion. The trapped sphere is what locks, the reverse of its part under the plain rule. The lock goes by odd count, is not special to seven, holds any pattern and chooses none — RESULT

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Ranks of fixed tables built from fixed
arrangements of spheres, static searches for those arrangements, and a two-colouring of
the net. No engine code, nothing stepped in time, no KB or manuscript edit, no claim
minted, no matrix row, no status changed.

Prereg-file: research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_prereg.md
Prereg-commit: {{prereg_commit}}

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
   cage of seven round one has no free turning motion, in {{n7}} of {{n7}} arrangements.
   With centres held this is exact for a turn of any size (L1).
2. **Eight round one: one motion is left.** Each of the eight spins about its own line to
   the trapped sphere, alternately one way and the other, at equal rates, and the trapped
   sphere stands still. {{n8}} of {{n8}} arrangements (L2). Gripping the twist removes it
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
   space with rolling contact, is one rigid body: {{E1_7_cond}} conditions against
   {{E1_7_free}} freedoms, none spare and none left over. Eight keeps its one motion (L4).
6. **The lock holds any pattern and chooses none** (*mine*, §4). Nothing in the cage of
   seven can turn, so whatever pattern its spheres carry stays, a (2,3) or any other. And
   rolling stores nothing in a pattern at rest. It is a hold with no weight and no choice.
7. **Its own rates are the grain's.** If the contacts have slide stiffness, the locked
   cage vibrates at {{E6_7_lo}} to {{E6_7_hi}} times $c/d$ of the first medium (L6).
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

Arrangements: the stored one and 200 more for seven ({{s7}} searches), the zigzag and 200
more for eight ({{s8}} searches). Each keeps neighbours touching to $10^{-9}$, no two
centres nearer than a diameter, and the trapped sphere's place fixed by its contacts.

- Frozen (L1): "{{F_L1}}"
  **Holds.** No free turning motion in {{n7}} of {{n7}}, the stored arrangement included.
  The smallest singular value of the table stays between {{L1_sv_lo}} and {{L1_sv_hi}} of
  the largest, so no arrangement of the family is near to unlocking. Worked by head
  beforehand; it could hardly fail.
- Frozen (L2): "{{F_L2}}"
  **Holds.** Exactly one free turning motion in {{n8}} of {{n8}}, the zigzag included. It
  differs from the stated motion by at most {{L2_diff}}; the trapped sphere's turn in it
  is at most {{L2_hub}}. Worked by head beforehand; it could hardly fail.
- Frozen (L3): "{{F_L3}}"
  **Holds.** None in {{n7}} of {{n7}} and none in {{n8}} of {{n8}}.
- Frozen (L4): "{{F_L4}}"
  **Report.**

| Cage | Twist | Free motions beyond the six of the whole cage |
|---|---|---|
{{L4_rows}}

- Frozen (L5): "{{F_L5}}"
  **Report.**

| Object (centres held, twist free) | Free turning motions |
|---|---|
| Chain of seven, nothing inside | {{L5_b7}} |
| Chain of eight, nothing inside | {{L5_b8}} |
| Four round one at a tetrahedron's corners (they do not touch each other) | {{L5_tet}} |
| Flat six round one | {{L5_hex}} (twist gripped: {{L5_hexg}}) |
| Shell of twelve round one ({{L5_co_contacts}} contacts) | {{L5_co}} |

  All as expected in §6 of the earlier note. The flat six and the shell agree with the
  counts made for a picture on 2026-12-22 that the earlier note declared.
- Frozen (L6): "{{F_L6}}"
  **Report.** In units of $k_t d^2/(4I)$:

| Cage | Least squared rate | Greatest squared rate | Greatest over least |
|---|---|---|---|
| Seven round one, over {{n7}} arrangements | {{L6_7_lo}} | {{L6_7_hi}} | {{L6_7_ratio}} |
| Eight round one (zigzag), free motion left out | {{L6_8_lo}} | {{L6_8_hi}} | {{L6_8_ratio}} |

- Frozen (S1): "{{F_S1}}"
  **LOCKED AT SEVEN, ONE MOTION LEFT AT EIGHT.** By L4 the lock survives when the centres
  are free. As fixed beforehand, nothing here says that the cage holds a (2,3) or is the
  electron.

## 3. Added after the tests were run (not fixed beforehand)

1. **Conditions against freedoms.** A contact gives two independent conditions with
   centres held and three with centres free.

| Cage | Setting | Freedoms | Conditions | Independent | Spare conditions | Free motions |
|---|---|---|---|---|---|---|
{{E1_rows}}

   With centres free a closed chain of $N$ round one always has $6N$ conditions against
   $6N$ freedoms beyond the six (*exact*, a count). At seven none is spare and nothing
   moves. At eight one condition repeats the others and one motion is left.
2. **The motion left at eight is the same with the centres free.** The alternate spinning
   breaks the centres-free conditions by {{E2_resid}}, moves no centre, and is not a motion
   of the cage as one body ({{E2_notrigid}} of it lies outside those six).
3. **Nine and ten.** Nine round one: no free turning motion in {{E3_9}} arrangements. Ten
   round one: exactly one in {{E3_10}}. Centres held, twist free.
4. **Three to six.** None of these pins the trapped sphere's place (the earlier result),
   but the turning goes the same way:

| Chain round one | Arrangements | Free turning motions, centres held | Beyond the six, centres free |
|---|---|---|---|
{{E7_rows}}

   Three round one is four spheres all touching each other. So the turning lock begins at
   the smallest odd count, not at seven.
5. **Which contact matters.** Open one contact of the chain of seven, keeping the trapped
   sphere: {{E4_chain}} free motion comes back, whichever contact it is. Open instead one
   contact to the trapped sphere: still {{E4_hub}}. Open one contact of the chain of
   eight: still {{E4_8}}. It is the closing of an odd chain round the trapped sphere that
   locks.
6. **The net as built.** The srs net can be coloured with two colours so that every
   contact joins unlike colours, on blocks of {{E5_a}} and {{E5_b}} spheres. So every
   closed chain on it has an even number of spheres. On any such net, turn every sphere of
   one colour by the same small turn and every sphere of the other colour by its opposite:
   $\theta_i + \theta_j = 0$ at every contact, so no contact slides (*exact*, by head).
   That is three free motions for the whole net however large it is. In my reading it is
   why the first medium has waves that cost nothing at long wavelength, and it means
   nothing on that net can be locked in the way found here.
7. **The rates of L6 in the first medium's own unit.** There $c^2 = k_t d^4/(16 I)$, so
   $k_t d^2/(4I) = 4c^2/d^2$. Seven round one: lowest rate {{E6_7_lo_r}} $c/d$, highest
   {{E6_7_hi_r}} $c/d$. Eight (zigzag): {{E6_8_lo}} and {{E6_8_hi}} $c/d$. For comparison,
   the single rings of ten of that medium rock at 2 and 2.83 $c/d$.
8. **A cage that is not one closed chain.** Six round one, in two triangles of three
   touching spheres on opposite sides of the trapped sphere (seven spheres, {{E8_contacts}}
   contacts). Centres held, twist free:

| Cage | Place of the trapped sphere fixed | Free turning motions | Beyond the six, centres free |
|---|---|---|---|
{{E8_rows}}

   So this smaller cage pins the place, stops all turning and is rigid when taken alone.
   A triangle with one sphere opposite (four round one, five spheres) pins the place and
   keeps {{E8_t1}} free motion, the spin of the single sphere about its line to the centre;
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
