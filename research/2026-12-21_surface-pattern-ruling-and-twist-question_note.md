# "Pattern, which can only exists on surfaces of voxels" — ruling of 2026-12-21, the twist question, and a (2,3) on a ring of spheres — RECORD AND HYPOTHESIS NOTE

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** record of one ruling plus paper analysis. No driver, no engine run, no KB or
manuscript edit, no claim minted, no status changed. The counts are plain linear algebra on
small matrices and a ring count on a small block.

**What this is.** Grant's typed reply of 2026-12-21 (17:33 UTC) to two questions put to him
that day. One part is a ruling and is recorded in his words (§1). The other part is a question
back (§2). The suggestions he was given in answer are checked here and marked as suggestions.
**Only §1 is a ruling.**

**Labels.** *Grant*: his typed words. *Answer given*: a suggestion put to him, in summary.
*Checked*, *Added*, *Standard*, *Measured*, *Mine*: as in the other notes on this branch. The
wording of each QUESTION is a summary; his ANSWERS are verbatim.

---

## 0. One screen

1. **Ruling.** The electron is a pattern, not a cluster of four cells, and the pattern exists
   only on the surfaces of voxels.
2. **His question: locks look interdependent, so what does that say about free or gripped
   twist?** By itself, nothing: under BOTH contact rules no single contact locks anything, and
   a lock is always a property of closed rings of contacts. The rules differ in how many rings
   it takes. With gripped twist one ring nearly locks and two lock. With free twist one ring
   does nothing, and a lock needs many rings sharing spheres, with odd rings among them. So
   interdependence is stronger with free twist, as he was told, but it does not decide.
3. **Added.** Real pressed contacts are neither. A contact pressed hard enough to carry weak
   waves has a patch of finite size, and a finite patch grips twist weakly. The ratio of twist
   stiffness to slip stiffness is about the pre-compression divided by the radius. "Free or
   gripped" is one number, and it is the same number as the pre-load.
4. **A (2,3) on a ring of touching spheres: the topology does not hold as stated.** On spheres
   that touch at points, only the count the long way round the ring is conserved. The count
   round the spheres can slide off. Both counts are defined only if the contacts have finite
   area, which means twist is at least weakly gripped. So the two working suggestions, free
   twist and a (2,3) on a ring of spheres, pull against each other.

---

## 1. The ruling

**Question put to him (summary).** Does "smallest lock" mean four cells sitting together, or a
pattern spread over many cells?

> **Grant, 2026-12-21:** "2. Pattern, which can only exists on surfaces of voxels"

**Reading (mine).** Two statements. The electron is a pattern spread over many voxels, not four
voxels. And what carries the pattern is the voxels' surfaces, not their insides. This matches
his spoken words of the same day, taken down by speech recognition: "The voxel stays, it's
just the boundary conditions that are transferring the strain".

**What it settles on this branch.**
- Question 1 of `research/2026-12-21_voxel-size-signal-regimes-planck-length_note.md` §5.
- The cell-to-cell barrier: a pattern many cells wide glides, a pattern a few cells wide sticks
  (`research/2026-12-21_boundary-backreaction-and-whole-turns_note.md` §2.2). The ruling puts
  the electron on the gliding side.
- The four-sphere tetrahedron stays the smallest cluster that locks. It is no longer a
  candidate for the electron itself.

**What it does not settle.**
- *Measured.* The electron's charge sits inside about $10^{-19}$ m. A pattern may be spread
  over $\ell_{node}$, but the model has to say which part of it is the charge and why that part
  is point-like (hardware note B7).
- Which surfaces, and what quantity on them: the direction of each surface point, a phase, or
  the contact points alone. §3 shows the answer changes which whole numbers can exist.

---

## 2. "The locks seems like it's interdependent on other voxels, what does that imply for 1?"

**Question 1 put to him (summary).** Is the twist at a contact free or gripped?

**Answer given (summary).** Interdependence fits free twist, because locking then arises only
from closed loops and no single contact locks, whereas gripped twist locks pairwise and
everywhere. Free twist implies point contacts, so spheres and not space-filling cells. The
floppy gear-train motions need an interpretation. Free twist was proposed as the working
choice with gripped as the control. That proposal is waiting for his yes and is not adopted
here.

*Added 2026-12-21, 17:48 UTC.* His reply to that proposal and to the ring idea of §3:

> **Grant, 2026-12-21:** "Ah live it, both suggestions seem logical"

He wrote it before the checks in §2 and §3 of this note had been put to him. It is recorded as
approval of the direction. It is not taken as a ruling for free twist: §2.3 finds the choice is
a number, and §3.2 finds the ring idea needs contacts of finite area.

### 2.1 The counts (*mine*; method as in the rulings note §3.2)

Free spin motions left, out of 3 per sphere.

| Arrangement | Twist free | Twist gripped |
|---|---|---|
| Two spheres, one contact | 4 of 6 | 3 of 6 |
| Open chain or tree of $n$ spheres | $n+2$ | 3 |
| One ring of $n$, not flat | $n$ | 1 |
| One flat ring, $n$ odd | $n$ | 1 |
| One flat ring, $n$ even | $n+1$ | 3 |
| Tetrahedron | 0 | 0 |
| srs, periodic block of $L^3$ cubic cells ($8L^3$ spheres), $L = 1,2,3,4$ | 3, 9, 23, 45 | 0 |

### 2.2 What the counts say (*checked*)

- **No single contact locks under either rule.** A free-twist contact removes 2 freedoms and
  leaves the pair 4. A gripped contact removes 3 and leaves the pair 3: it does not lock the
  pair, it makes the second sphere's spin follow the first's exactly. "Gripped twist locks
  pairwise" is not right as stated.
- **A lock is a property of rings under both rules.** With gripped twist a whole tree of
  spheres turns as one body with 3 freedoms, one ring cuts that to 1, and a second ring with a
  different tilt cuts it to 0. With free twist one ring removes exactly as many freedoms as it
  has contacts and nothing more. A lock then needs at least three contacts per sphere on
  average, and rings of odd length, because any arrangement that splits into two alternating
  sets keeps a gear-train motion (rulings note §3.2).
- **So interdependence does not choose between the rules.** It is true of both. It is stronger
  with free twist: there a sphere's lock depends on many rings at once. That part of the
  answer given is right.
- **The floppy motions on srs with free twist.** *Mine:* the count on four block sizes fits
  $4L^2 - 6L + 5$ exactly (three constants fitted to four points, so one independent check).
  It grows as the square of the block size while the number of spheres grows as the cube. The
  free motions are a vanishing fraction, about $1/6L$. *Standard (from memory):* srs with free
  twist has exactly as many conditions as freedoms ($3n = 2E$), and a network balanced like
  that keeps a number of free motions that grows like its boundary, not its bulk, each paired
  with one redundant condition (Maxwell 1864; Calladine 1978). That is the interpretation
  standard mechanics offers. Whether those motions can be excited by a passing wave is kill
  test 1 of the rulings note §3.4, still open.

### 2.3 Real pressed contacts are weakly gripped (*added*)

- *Standard (contact mechanics, from memory: Hertz 1882, Mindlin 1949).* Two spheres of radius
  $R$ pressed together by a distance $\delta$ touch over a patch of radius $a$ with
  $a^2 = R\delta/2$. The stiffness against slipping goes as $Ga$. The stiffness against twisting
  about the contact goes as $Ga^3$. Compared on the same footing, twist is weaker than slip by
  a factor of order $(a/R)^2 = \delta/2R$.
- *Mine.* `research/2026-12-21_boundary-backreaction-and-whole-turns_note.md` §2.1 finds that
  weak slow light requires the contacts to be pressed together at rest. Then the patch is finite and twist is gripped, weakly, by a factor
  of about the pre-compression over the radius. "Free" is the limit of no pre-load, which is
  excluded. "Gripped" is the limit of a face contact.
- So the contact rule is one number, not a yes or no, and it is the same number as the
  pre-load. That number is already on the hardware note's list as a characterization the
  sphere picture needs unless it is derived (§7 there). A model with one twist stiffness that
  runs from zero to large covers both rules.
- "Free twist implies point contacts" is right, in the limit.

---

## 3. What the ruling implies: the suggestions given, checked

**Answer given (summary).** Surface windings are size-free, so mass ratios are pure numbers. A
(2,3) could live on a ring of touching spheres, with one winding round the ring through the
contacts and the other round the spheres. The (2,3) needs at least 7 nodes and the srs ring has
10: a coincidence to test. Does the topology claim hold, given that a necklace of spheres
joined at points is a pinched torus?

### 3.1 Size-free windings, pure-number mass ratios (*checked: half right*)

- *Standard.* A winding count is a whole number and does not depend on size. Right.
- *Mine.* Mass ratios come out as pure numbers fixed by geometry only if the model has ONE
  stiffness. Pressed spheres have at least two, slip and twist, and their ratio is the
  pre-strain (§2.3). Mass ratios would then depend on the pre-strain unless it is fixed by
  something. That is a hidden number of the kind charter term T3.4 forbids.

### 3.2 A (2,3) on a ring of spheres (*checked: does not hold as stated*)

There are two separate questions, and both matter (*standard topology*).

**Where the pattern lives.**
- The surface of a ring of $n$ spheres touching at points is a torus pinched at $n$ places. On
  it only one count is conserved: how many times a closed path goes the long way round the
  ring. A path round one sphere can slide off over the top of that sphere and shrink to
  nothing. One whole number, not two.
- If the contacts have finite area, the outer surface of the ring is a true torus with $n$
  narrow necks. Both counts are then defined. The count round the spheres is held only at the
  necks, and it is lost in the limit where a neck shrinks to a point.
- For any network of spheres touching at points, the whole numbers available to a pattern on
  the surfaces are: one per independent ring of the contact network ($E - V + 1$ of them; on
  srs that is half the number of spheres, plus one), and, if the pattern is a direction at
  each point of each surface, one wrapping number per sphere.

**What values the pattern takes.**
- If the pattern is the orientation of each sphere, turned step by step round a ring, only odd
  or even is conserved: two full turns can be undone without cutting (hardware note B4). A
  count of 2 unwinds and a count of 3 reduces to 1.
- To hold 2 and 3 apart, the orientations have to be confined to two angles by an energy cost
  for leaving them.
- Rolling without slipping is a condition on motion, not on position (*standard mechanics*). A
  rolling sphere can reach any orientation. So the rolling rule by itself protects no winding.
- A toy relaxation made on 2026-12-21 (not on this branch; neighbours prefer to agree, static)
  agrees: free orientations lost the (2,3) in 390 runs of 390, and orientations held on a torus
  kept it.

**Verdict.** With point contacts the claim fails: one of the two numbers is not protected.
What would have to be true for a (2,3) on voxel surfaces, any one of:

1. Contacts of finite area, so the ring's surface is a true torus.
2. Orientations confined to two angles by an energy cost.
3. A different reading of "(2,3)": 2 round one ring of the network and 3 round another ring
   that shares spheres with it. That is well defined with point contacts. Whether it is the
   corpus's (2,3) is not known, and it is not proposed here.

**The tension (*mine*).** Option 1 needs finite contact patches. Finite patches grip twist
(§2.3). So "free twist as the working choice" and "a (2,3) on a ring of touching spheres" pull
against each other. The pre-load is what connects them: it sets the patch, the grip, and the
stiffness seen by weak waves.

### 3.3 The numbers 7 and 10 (*checked: compatible, and one flag*)

- A (2,3) needs at least 7 nodes along its loop, or 8 under the engine's rule that each step
  turns less than 90° (counts made 2026-12-21, not on this branch). The shortest srs ring has
  10. So the shortest ring is long enough. That is all the two numbers say.
- *Mine.* On a ring of 10 the two windings turn 72° and 108° per step.
- *Mine (ring count on a block of 64 cubic cells).* srs rings are not separate objects: every
  sphere sits on 15 ten-rings and every contact on 10. A winding on one ring shares all its
  contacts with other rings. This is the interdependence Grant pointed at, in numbers.
- *Flag.* The same toy relaxation kept a (2,3) held on a torus only from 11 nodes (linear
  spring) or 13 (cosine law). A ring of 10 is under both. The toy did not use rolling contacts,
  so this is a test to make, not a result.

---

## 4. What changes in the other notes on this branch

- **Rulings note.** A dated section records this ruling and points here. Its open item 2 (twist
  free or gripped) stays open, now with §2.3 attached.
- **Companion notes.** Each has a dated line pointing here where the ruling answers a question
  it asked.
- **Hardware note.** §2.3 belongs with its sphere requirements (§7): the pre-load now also sets
  the twist grip.

## 5. For Grant

1. On twist, with the check in hand: is "weakly gripped, by an amount set by the pre-load"
   acceptable as the working rule, with free and fully gripped as its two limits?
2. What lives on the surfaces: a direction at each point of the surface, a phase, or only the
   state of each contact? The whole numbers that can exist differ for each (§3.2).
3. Where in a spread pattern is the charge, given that it is measured to be point-like?

## 6. Arithmetic and sources

*Mine.* Counts by the method of the rulings note §3.2: the rolling condition
$(\omega_i+\omega_j)\times n = 0$ at each contact, plus $(\omega_i-\omega_j)\cdot n = 0$ for
gripped twist; free motions counted as the null space. Chains of 2, 3, 5, 8 spheres with random
bends: $n+2$ and 3. Flat regular rings of 3 to 12: $n$ or $n+1$ (odd or even) and 1 or 3. Rings
bent out of the plane, 3 to 10: $n$ and 1. srs on periodic blocks of 1, 8, 27, 64 cubic cells:
conditions minus freedoms $= 0$ on each; free motions 3, 9, 23, 45; $4L^2-6L+5$ gives 3, 9, 23,
45. Ring count on the 64-cell block by exhaustive search: no rings of 4, 6 or 8; 15 ten-rings
through a sphere; 10 through a contact. Steps on a ring of 10: $360°\times2/10$ and
$360°\times3/10$.

*Standard, from memory, not retrieved today:* the pinched torus and its conserved count; the
two-full-turns property of orientations; rolling as a condition on motion only; Maxwell's and
Calladine's counting; Hertz and Mindlin contact stiffnesses; the ring statistics of srs in the
literature (they agree with the count above).

*Measured, from memory:* the limit on the size of the electron's charge.
