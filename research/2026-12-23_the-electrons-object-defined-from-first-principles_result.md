# The electron's object, defined from first principles: A COUNT WITHOUT A HOLD. A (2,3) can be counted on seven spheres and on the net's ring of ten, neither simple law holds it, and the smallest chain that locks a sphere inside is the same seven — RESULT

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Products of fixed frames, counts on small
sets of spheres, least values of fixed tables, two published figures looked up. No engine
code, nothing stepped in time, no KB or manuscript edit, no claim minted, no matrix row, no
status changed.

Prereg-file: research/2026-12-23_the-electrons-object-defined-from-first-principles_prereg.md
Prereg-commit: 6523909d533974edd007e8d67838e2b9a6dc9ed0

**What this is.** The result of the step Grant chose in words on 2026-12-23 02:45Z ("Yes we
need to understand the fundamentals first"). The earlier note fixed the definition, the two
candidates and the tests, and was committed before its tests were run. What was worked
before that is declared in its §7. Every figure below is filled by script from stored
output. §3 holds what was added after the tests were run; none of that was a fixed test.

**Tags.** Kind: a definition with its tests. Where: one closed chain of spheres or one
small cage (local, a few grains). How fast: static. How strong: whole turns, a large signal.

**Labels.** *Grant*, *Mine*, *Standard*, *Exact*, *Published*, *From memory*: as in the
other notes on this branch.

## 0. One screen

Verdict by the rule fixed beforehand: **A COUNT WITHOUT A HOLD.** All eight tests that
could fail hold. Nothing here is a ruling.

1. **Is a (2,3) forced? No.** What the frames give is a sign: followed once round the
   chain, the two-valued form of the frames comes back reversed whenever the two counts add
   to an odd number. (0,1) and (1,2) already do that. A (2,3) is the first pair that does
   it and is also knotted. *Exact* (W1, W2). Whether that sign is the electron's sign
   under a full turn in space is not shown here: a standard argument allows it for patterns
   of this class and does not force it (*from memory*).
2. **The two readings on file are different objects.** Read as a direction that goes round
   2 times and a twist that goes round 3, the pattern carries that reversed sign. Read the
   corpus's way, as two phases that go round 2 and 3 times, it carries none, and as frames
   it is direction once and twist five times.
3. **Smallest by count.** Seven spheres in a closed chain is the fewest that can carry a
   (2,3). On our net the fewest is the ring of ten, because the net has no shorter closed
   chain.
4. **His two candidates meet.** Four spheres are the fewest that lock one inside, and those
   four do not touch each other, so they carry nothing round. A closed chain of touching
   spheres locks the sphere inside it only from seven up (a search, and a standard result
   on closed paths on a sphere; §3). So the smallest chain that locks
   a sphere inside is exactly the smallest that can carry a (2,3), and on seven or eight it
   is the only knotted pair that fits. On our net no sphere is locked by its contacts at
   all, since each has three.
5. **Nothing holds it.** Under both simple laws for neighbours the evenly spaced (2,3) on a
   ring of ten is not a resting state once the tilt is free: it is pushed, or it sits on
   the top of the hill. With the tilt held by something else, it rests only on longer
   rings: from 11 or 13 under one law and from 16 or 21 under the other. Not on
   seven and not on ten.
6. **No heavier copy and no size.** Other pairs on the same ring weigh between 0.355 and
   2.468 times the (2,3). The widest object is 4 grains, about $2\times10^{-27}$ m at
   the largest grain the waves allow: point-like for any scattering test, and
   $1.9\times10^{14}$ times smaller than the electron's own length.

So the object can be defined and counted. As defined it meets one of the ten requirements
outright (no structure in scattering) and has the right kind of sign for a second, in one
reading. What it lacks first is whatever keeps the tilt in the middle.

## 1. His words

*Grant* (typed, 2026-12-23 02:42Z): "Yeah that’s my read, now what are our calls and sims
treating an electron as? Tetrahedron shape or a ring?"

*Grant* (typed, 02:45Z): "Yes we need to understand the fundamentals first. Would you say
it’s reasonable to say the electron pattern must have a (2,3) phase space, and logically
is either the smallest way our vacuum model could do that with spheres as voxels, or the
smallest way it could lock a single voxel inside"

## 2. The tests, one by one

### The sign and the count

- Frozen (W1): "W1 sign under one turn: for a closed loop of frames of reading E at fixed tilt in which the direction goes a whole turns and the twist goes b whole turns, the two-valued form followed step by step round the loop comes back multiplied by (-1)^(a+b), for every a and b from -5 to 5 at tilts of 30, 90 and 150 degrees, to 1e-9; in reading K the form comes back unchanged, and the frame it stands for goes |b - a| times round in direction and |a + b| times in twist, so that reading K's (2,3) is reading E's (1,5)"
  **Holds.** 363 loops, worst difference 4.3e-14. Reading K, for (2,3): the
  frame's direction goes round 1 time and its twist 5 times.
- Frozen (W2): "W2 the first pair: listing the pairs of whole numbers with no common factor and an odd sum, in order of the sum and then of the smaller number, the first pair with both numbers 2 or more is (2,3)"
  **Holds.** The list begins (0,1), (1,2), (1,4), (2,3), (1,6), (2,5).
- Frozen (C1): "C1 shortest chain: in both readings the shortest evenly spaced closed chain on which both angles of a (2,3) step by less than a half turn has 7 members"
  **Holds.** 7 members.
- Frozen (C2): "C2 on the net: a ring of ten carries a (2,3) with steps of 72 and 108 degrees, both under a half turn, and the srs net, searched on blocks of 216 and 512 spheres, has no closed chain shorter than ten, so on the srs net candidate A is a ring of ten"
  **Holds.** Shortest closed chain: 10 on 216 spheres, 10 on 512. In a ring of ten the
  nearest members that are not neighbours are 1.732 diameters apart, so the ring
  touches only along itself.

### Whether anything holds it

- Frozen (H1): "H1 not held with the tilt free: for the evenly spaced (2,3) on a ring of ten at the middle tilt, under each of the two laws and in each of the two readings, the state is not a minimum of the energy: either the largest first difference of the energy in small turns of the frames exceeds 1e-6 J (it is pushed), or the least second difference, the motions that cost nothing taken out, is below -1e-6 J"
  **Holds, in all four cases.**

| Reading | Law | Energy per link, $J$ | Largest first difference, $J$ | Least second difference, $J$ | What it is |
|---|---|---|---|---|---|
| E | frame | 1.5477 | 0.9045 | -1.6819 | pushed, and unstable besides |
| E | two-valued | 0.5245 | 0.4755 | -0.1806 | pushed, and unstable besides |
| K | frame | 2.0000 | 0.0000 | -3.6180 | at rest on the top of the hill: every neighbour a half turn away |
| K | two-valued | 1.0000 | 0.3090 | -0.4548 | pushed, and unstable besides |

- Frozen (H2): "H2 report, tilt held: the least second difference of the energy in the two angles alone at the middle tilt, the two shifts that cost nothing taken out, for rings of 7 to 14, both laws, both readings, and the smallest such ring on which it is above 1e-6 J"
  Reported. Least second difference, in $J$:

| Ring | E, frame law | E, two-valued law | K, frame law | K, two-valued law |
|---|---|---|---|---|
| 7 | -1.7175 | -0.5926 | -3.0795 | -1.7127 |
| 8 | -2.2882 | -0.3827 | -5.4641 | -1.4142 |
| 9 | -2.2636 | -0.1684 | -6.5461 | -0.9698 |
| 10 | -2.1027 | -0.0000 | -7.2361 | -0.6180 |
| 11 | -1.6952 | +0.0113 | -6.9737 | -0.2789 |
| 12 | -1.3028 | +0.0173 | -6.6056 | -0.0000 |
| 13 | -0.8560 | +0.0203 | -5.7846 | +0.0138 |
| 14 | -0.4528 | +0.0215 | -5.0292 | +0.0220 |

  Smallest ring above the mark, 7 to 14: frame law none in either reading; two-valued law
  11 in reading E and 13 in reading K. On ten in reading E and on twelve in reading K
  the two-valued law gives exactly no stiffness (a step of a quarter turn).

### The cages

- Frozen (B1): "B1 smallest lock: four equal spheres touching one equal sphere at the corners of a regular tetrahedron fix its place, no three contacts can, and the four do not touch one another (centres 1.633 diameters apart), so the smallest lock contains no closed chain of touching spheres and cannot carry a (2,3) round a chain"
  **Holds.** Four fix the place (margin 0.5774); no three of them do; 2,000 random
  sets of three, none fixes; centres 1.6330 diameters apart.
- Frozen (B2): "B2 twelve round one: in the shell of twelve equal spheres round one in cubic close packing the twelve touch one another at 24 contacts, and closed chains of exactly 7, 8, 9, 10, 11 and 12 of them exist; reported beside it, the longest closed chain whose members touch only their two neighbours in the chain"
  **Holds.** 24 contacts, 4 on each. Closed chains of 7, 8, 9, 10, 11, 12:
  120, 240, 320, 312, 240, 100. Chains whose members touch only their two neighbours exist with
  3, 4, 6 and 8 members; the longest has 8.
- Frozen (B3): "B3 eight round one: eight equal spheres can touch one equal sphere and each touch two neighbours in one closed zigzag chain, no two centres nearer than a diameter less 1e-9, and their contacts fix the inner sphere's place"
  **Holds.** Latitude 20.38°, nearest other pair 1.3257 diameters (83.03°),
  margin 0.3483.
- Frozen (B4): "B4 report, seven round one: whether a search from 2000 random starts finds seven equal spheres touching one equal sphere in one closed chain, each touching its two neighbours to 1e-9 and no two centres nearer than a diameter less 1e-6, and whether the best such arrangement fixes the inner sphere's place; a search that finds nothing proves nothing"
  Reported. **Found.** 961 of 2,000 starts end on such a chain of seven;
  430 of those fix the inner sphere (largest margin 0.4280, nearest other pair
  1.3608 diameters). The rest lie too much to one side.

### Ratios and size

- Frozen (M1): "M1 report, ratios: for every pair with no common factor, an odd sum up to 9 and both numbers 2 or more, on every ring of 7 to 14 where both of its angles step by less than a half turn, the energy of the evenly spaced state at the middle tilt divided by that of (2,3) on the same ring, under both laws and in both readings; the largest such ratio, and whether any is within 0.1 per cent of 206.768 or of 3477.2"
  Reported. Pairs: (2,3), (2,5), (3,4), (2,7), (4,5); (2,7) fits no ring up to 14. Ratios run from 0.355
  ((4,5) on 11 under the frame law, reading K) to 2.468 ((4,5) on 14 under the two-valued law, reading E). None is within 0.1 per cent of either
  target. Under the frame law in reading K some pairs weigh less than the (2,3).
- Frozen (R1): "R1 report, size: the widest object in A or B, in grains and in metres at the largest grain the waves allow (5e-28 m), against the scattering figure of R3 and against the electron's own length"
  Reported. Widths in grains: ring of ten on the net 4.00, free ring of seven
  3.30, any cage round one sphere 3. Widest: 4 grains, $2\times10^{-27}$ m. The
  scattering figure of $10^{-18}$ m is $5\times10^{8}$ times that; the electron's own length is
  $1.9\times10^{14}$ times that.
- Frozen (S1): "S1 verdict: if W1, W2, C1 and C2 hold and H1 fails in some case, the verdict is DEFINED AND HELD, with the case named; if W1, W2, C1 and C2 hold and H1 holds, the verdict is A COUNT WITHOUT A HOLD, meaning a (2,3) on the smallest chain is defined and countable but neither law holds it there once the tilt is free; if any of W1, W2, C1, C2 fails, the verdict is NOT DEFINED AS STATED; B1 to B4 are reported for candidate B; a largest ratio in M1 below 10 means the definition by itself gives no heavier copy"
  W1, W2, C1, C2 hold and H1 holds: **A COUNT WITHOUT A HOLD.** The largest ratio is below
  10: the definition by itself gives no heavier copy.

## 3. Added after the tests were run (not fixed beforehand)

1. **Seven round one, checked a second way.** For the arrangement with the largest margin,
   400,000 random directions of motion were tried; the least blocked still has a contact
   0.315 in its way. Fixed.
2. **Five and six round one.** The same search on closed chains of five and of six:
   730 and 634 chains found, and 0 and 0 of them fix
   the inner sphere (best margins -0.430 and 0.000; six is the flat hexagon, which
   leaves the sphere free along its axis).
3. **Why seven** (*standard*, from memory; *mine* in its use). Neighbours in a chain round
   one sphere are 60° apart as seen from the centre. A closed path on a sphere shorter
   than a full circle lies inside one half of the sphere, and then the inner sphere can
   leave through the other half. Six steps make exactly a full circle and five make less.
   Seven is the first that can go round.
4. **What fits on the smallest chains** (*exact*). A pair fits a chain of $N$ when $N$ is
   more than twice its larger number. On seven and on eight the only knotted pair with an
   odd sum is (2,3). On the net's ring of ten there are two, (2,3) and (3,4).
5. **The cage of seven is not one shape** (*mine*, a count). Seven directions have 14
   angles; turning the whole takes 3 and the seven contacts along the chain take 7. Four
   bends are left free.
6. **Longer rings under the frame law, tilt held.** The least second difference first
   passes the mark on 16 in reading E and on 21 in reading K (rings to 30 tried; the
   rerun agrees with the first run on 7 to 14 to 8.1e-8).
7. **Two published figures, looked up after the earlier note was committed.**
   *Published:* contact scale for four electrons above 8.3 and 10.3 TeV at 95 per cent
   (the Particle Data Group's listing, a combined analysis of the four LEP experiments,
   2001). As a length that is about $1.9\times10^{-20}$ to $2.4\times10^{-20}$ m, by the convention of that
   listing. *Published:* the electron's electric dipole is below $4.1\times10^{-30}$
   $e$ cm (JILA, trapped molecular ions; the page read gives no confidence level).
   Requirement R3's "about $10^{-18}$ m or less" was loose by about 50; it changes nothing
   here.
8. **A limit on "seven" in reading K (added 2026-12-23, after the cage test).** Under the
   frame law, which does not see the sign of the form, a (2,3) of reading K on seven
   spheres is the same set of frames as a pattern of direction 1 and twist 2. As frames it
   is direction 1 and twist 5, and a twist of 5 steps by under a half turn only on eleven
   or more. C1 holds as worded, for the two phases. The count of seven stands for reading
   E under either law and for reading K under the two-valued law. Found and recorded in
   `research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_result.md`, §3.4.
9. **A limit on "the two candidates meet at seven round one" (added 2026-12-23, after the
   rolling-contact test).** That sentence holds for cages that are one closed chain. With
   rolling contact, six round one in two triangles of three, on opposite sides, pins the
   trapped sphere's place and stops all turning with one sphere fewer; it is not one closed
   chain. Found and recorded in
   `research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_result.md`, §3.8.

## 4. The answers he was first given, checked

| What he was told | Checked |
|---|---|
| The calculations mostly use a point, twice a ring of ten, the tetrahedron only as the net's frame | Right (table in §1 of the earlier note). |
| Spin one-half is what measurement forces; a (2,3) is fair and not forced | Right. Sharper: the frames' sign needs only an odd sum, and (2,3) is the first knotted pair with one. *New:* in the corpus's own reading the pattern carries no sign at all. |
| Seven or eight along a loop to carry a (2,3) | Seven, by the rule of steps under a half turn. Ten on the net. |
| Four contacts to pin a sphere, twelve to close round it | Right. *New:* the four carry no chain; a chain that pins needs seven; eight and twelve also work; in the shell of twelve the longest chain touching only along itself has eight. |
| The two candidates give different counts | Not so, for free spheres: both give seven. On the net they do differ: ten for the chain, and no lock at all. |
| Smallest cannot mean smallest in size | Right: a few grains is $1.9\times10^{14}$ times short of the electron's own length. |

## 5. Against the list of requirements

| | Requirement | This object, as defined |
|---|---|---|
| R1 | one whole unit of charge | not addressed: frames with a neighbour law make no flux |
| R2 | sign under one turn; moment | the pattern carries a reversed sign round its chain in reading E and none in reading K; that this is the sign under a turn in space is not shown. Moment: not addressed |
| R3 | no structure in scattering | yes by size, $2\times10^{-27}$ m |
| R4 | weight, an input | not addressed: $J$ is not fixed by anything here |
| R5 | its own length | no |
| R6 | stable | no, under either law |
| R7 | all alike, no two in one state | not addressed |
| R8 | no electric dipole | not addressed; a knotted pattern has a mirror image, which is a warning |
| R9 | heavier copies at 206.768 and about 3477 | no: ratios 0.355 to 2.468 |
| R10 | Thomson scattering | not addressed |

## 6. What would have to be true for a hold

*Mine.* 1. Something must cost energy when the tilt leaves the middle. Neither law has
it. 2. Even then the ring must be longer than the smallest: 11 or more, where the net's ring
has ten and the smallest cage has seven. 3. Or the steps must not be even, which was not
tried. 4. Or the law is not one of these two.

## 7. Where my expectations were off

W1, W2, C1, C2, H1, B1, B2, B3 and the verdict came out as expected, and H2 under the
two-valued law at 11 and 13 as expected. M1 was expected below 3 and is. Not expected and
not declared: that a chain of seven round one exists and fixes the sphere (I had written
"I do not know"), and that the two candidates then meet at seven. Under the frame law I
had no expectation; it holds nothing up to fourteen.

My heading for W1, "sign under one turn", was loose. The test follows the form once round
the chain. It is not a turn of the whole object in space, and the result is worded
accordingly.

## 8. For Grant to rule

1. Which reading of (2,3) is his: direction 2 and twist 3 (a reversed sign round the
   chain), or the corpus's two phases (none).
2. Which medium the object lives on: a full frame on each sphere (this note), or the
   medium of the last ten steps (one number on each contact, one angle on each sphere),
   which has no such pair of counts.
3. Whether the object is the net's ring of ten, or a cage of seven or more round one
   sphere, which the net as built does not contain.
4. What keeps the tilt in the middle.

## 9. Which of these depend on our net (added 2026-12-23, after Grant's words of 03:12Z)

*Grant* (typed, 03:12Z): "The second to last paragraph is perfect, we are attached to the
search, not the present object/net". Recorded, with how it is applied, in
`research/2026-12-23_working-rule-attached-to-the-search-not-the-present-object-or-net_note.md`.
Sorted by that rule (*mine*):

| Finding | Depends on our net? |
|---|---|
| The sign once round a chain; (2,3) as the first knotted pair with an odd sum (W1, W2) | No. Frames on any closed chain. Bookkeeping. |
| Seven as the fewest that can carry it (C1) | No. Arithmetic on any closed chain. |
| Ten as the fewest on the net (C2); a ring of ten touches only along itself | Yes: the net's shortest closed chain is ten. |
| Not held with the tilt free; held only on longer rings with the tilt held (H1, H2, §3.6) | No. Any evenly spaced closed chain under these two laws. |
| Four lock a sphere; a chain locks one only from seven; eight and twelve work (B1 to B4, §3) | No. Any equal spheres. |
| No sphere is locked by its contacts | Yes: each sphere of the net has three contacts. |
| Ratios 0.355 to 2.468 (M1) | No. Any evenly spaced closed chain under these laws. |
| Width of 4 grains | Yes for the ring of ten; the cages are 3 grains on any packing. |
| The cage of seven round one | Not on the net: the net as built does not contain it. |

So nothing in this result is evidence for the present net. What is special to the net is
that its smallest chain is ten and that it locks no sphere.

## Sources

- `src/ave/topological/srs_dec.py`:132: "SRS_GIRTH: int = 10"
