# A spin on each sphere, in two readings: as the source of the sign, and as two states carried by the unit — RESULT: A SPIN ON EACH SPHERE GIVES THE SIGN RULE EXACTLY AND ADDS ONLY IDLE STATES; A TWO-STATE UNIT THAT TURNS AT EACH CONTACT DOES NOT LEAVE ONLY POINTS AT THE TOP OF A FILLED SEA

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Exact algebra of signs and spins on
blocks of the net, eigenvalues of fixed matrices for one small cluster and for one unit's
eight bands, and arithmetic. No engine code, nothing stepped in time, no relaxation by
repeated steps, no KB or manuscript edit, no claim minted, no matrix row, no status changed.

Prereg-file: research/2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_prereg.md
Prereg-commit: 1d65bcbd004fc58a1b2f3f51edad4b21598ceac9

**What this is.** The result of the step Grant chose. The claims, the changed assumptions,
the method and thirteen pass tests were committed before anything was computed (commit
`1d65bcb`). Nothing in the frozen part was changed afterwards. Read-outs that the frozen
part did not list are marked "extra".

**Grant's choice.** *Grant* (decision card, 2026-12-22 21:06Z): "A spin on each sphere".

**This step changes the medium, in two readings.** Reading A puts a spin of one half on
every sphere as hardware. Reading B gives the moving unit two states, turned by one angle
at each contact. Nothing found here is carried into the other notes of this branch unless
Grant rules on it.

**Labels.** *Grant*, *Mine*, *Standard*, *Computed*: as in the other notes on this branch.
Levels are in units of the hop $t$; wave vectors in units of $1/d$, with $d$ the sphere's
diameter; speeds in units of $td/\hbar$.

**Tags (the four I put on every note, proposed, not ruled).** Kind: exact operator algebra
(A); levels of one unit and the filling of them, with the units taken not to push on one
another (B). Where: the bulk, every sphere alike. How fast: at rest (A); all wave vectors of
one unit (B). How strong: whole-number pushes, large signal (A); one unit, then a sea
filled to a fixed share (B).

---

## 0. One screen

1. **Reading A holds in full.** A spin on every sphere, with each contact given one of the
   spin's three axes, gives exactly the sign rule of the two steps before this one. All six
   tests hold on blocks of 256 and 500 spheres.
2. **Its price.** The spins then do nothing else. On the small cluster every level of the
   sign rule comes back sixteen times over, once for each setting of the four spins, to
   $1.3\times10^{-14}$. Two idle states on every sphere is a debt, not a gain.
3. **No half turn is forced through a closed block** (test A6, which I could not
   predict): over each sheet of rings that wraps right round the block, the spin parts
   multiply to plus one.
4. **Reading B, the checks, hold.** The eight levels of a two-state unit were found for 240
   turning angles on 13,824 wave vectors. All four checks hold to $10^{-14}$.
5. **Reading B, the claim, fails.** Of 1,680 pairs of angle and filling, 1,651 have a sea
   cut by a surface. No pair has a gap. The other 29 are all at half filling, for turning
   angles from 88.5° to 130.5°.
6. **Those 29 are the nearest miss of the three sea steps.** At 28 of them the filled and
   empty levels do meet at isolated points only, two levels at each (sixteen points at the
   one angle where they were counted).
   But the points sit at two different levels, eight above and eight below, so small
   pockets of the filled level still stand above the empty one. And the two levels leave
   each point at two very different speeds, not one.
7. **I count test B5 as failed, and say why the frozen procedure did not see it.** Its
   check for a surface looked at grid points only, and the pockets fall between them. By the
   letter of the procedure 28 angles would have passed B5 and then failed B7. Either way
   claim B fails.
8. **Extra, not a test: three angles at which the turning is nothing at all.** At no
   turning, at 109.47° and at twice that, the turns once round every ring of ten cancel
   exactly, and the unit's levels are the plain ones over again. 109.47° is the angle of
   the net's own twist from one sphere to the next, less half a turn. The 29 angles are the
   neighbourhood of it.
9. **Half filling is one unit on each sphere.** That is the one filling a whole-number
   background allows (the note on Grant's question of 21:31Z).

---

## 1. The frozen tests and their outcomes

- Frozen (A1): "A1 the three axes can be laid: each axis goes on two of the six kinds of contact, the three contacts of every sphere carry three different axes, and a contact carries one axis at both ends"
  - **Holds.** Each axis lies on two of the six kinds of contact; the three contacts of every sphere carry three different axes (256 of 256 spheres, 500 of 500); a contact carries one axis at both ends.

- Frozen (A2): "A2 hops: with each hop multiplied by the spins of its two end spheres along its contact's axis, two hops anticommute when their contacts share a sphere and commute when they do not, for every pair on both blocks"
  - **Holds.** 73,536 pairs on the block of 256 and 280,875 on the block of 500: no pair with the wrong sign.

- Frozen (A3): "A3 rings and exchange: every ring variable commutes with every other ring variable and with every hop, for every pair on both blocks, and the exchange test gives -1 at every sphere"
  - **Holds.** Ring with ring: 0 of 73,536 and 0 of 280,875 pairs fail to commute. Ring with hop: 0 of 147,456 and 0 of 562,500. The exchange test gives $-1$ at 256 of 256 and 500 of 500 spheres.

- Frozen (A4): "A4 cells: the ordered product of the three ring variables of every cell is exactly the identity, on both blocks"
  - **Holds.** 256 of 256 cells and 500 of 500.

- Frozen (A5): "A5 the same levels, repeated: on the star of four with two units the 160 levels with the spins are the ten levels of the sign rule, each sixteen times, to 1e-12 in units of hbar c/d"
  - **Holds.** 160 levels; largest difference from the ten levels taken sixteen times each, $1.3\times10^{-14}$.

- Frozen (A6): "A6 no half turn is forced through a closed block: over each of the three sheets of rings that wrap right round the block, the spin parts of the ring variables multiply to plus the identity, on both blocks"
  - **Holds.** Three sheets on each block (16, 16 and 32 rings; 25, 25 and 50). The product is plus the identity over each, and over all seven combinations of them, on both blocks.

- Frozen (B1): "B1 no turning gives the plain bands: at turning angle zero the eight levels at every wave vector of the grid are the four plain levels, each twice, to 1e-10 t"
  - **Holds.** Largest difference $6.2\times10^{-15}$ over 13,824 wave vectors.

- Frozen (B2): "B2 reversal in time: at each of the eight wave vectors that are their own reverse, every level is twofold for every turning angle on the list, to 1e-10 t"
  - **Holds.** Largest split $4.4\times10^{-15}$ over eight wave vectors and 240 angles.

- Frozen (B3): "B3 the net's turns: the levels at a wave vector and at that wave vector carried by a third of a turn about the cube's body diagonal, or by a quarter turn about a cube edge, are the same, for twenty wave vectors drawn at random and four turning angles, to 1e-10 t"
  - **Holds.** Largest difference $4.0\times10^{-15}$ (third of a turn) and $4.9\times10^{-15}$ (quarter turn).

- Frozen (B4): "B4 sums: for every turning angle the levels over the grid add to zero and their squares add to 3 t^2 for each level, to one part in 1e10"
  - **Holds.** Largest mean level $1.1\times10^{-17}$; mean square off from 3 by $3.0\times10^{-16}$.

- Frozen (B5): "B5 a sea with points only at its top: for at least one turning angle on the list and one whole number of filled bands from 1 to 7, the filled levels are nowhere above the empty ones and the two meet at isolated points only"
  - **Fails, on its own words; see §4.2.** At every filling but one half every angle has a surface on the grid. At half filling, 28 angles have isolated meeting points only, but the points sit at two levels, so the filled levels stand above the empty ones by between $0.0006$ and $0.114$. By the letter of the frozen procedure, which checked for a surface on grid points only, those 28 would have passed.

- Frozen (B6): "B6 two-part waves at those points: at every such point two levels or four meet, and they leave it in straight lines in every direction"
  - **Not reached, by my reading of B5.** Reported: at the 28 angles two levels meet at every point, and the lines are straight at 24 of them.

- Frozen (B7): "B7 one speed: at every such point the levels leave at a speed that is the same in every direction and for both levels to within one part in a hundred"
  - **Not reached, by my reading of B5.** Reported: it fails at all 28 angles. The two levels leave each point at speeds between 0.03 and 0.35 for the slowest and 1.63 for the fastest.

**Summary lines, as fixed in advance.**

- Reading A: A1 to A5 hold, so **"A SPIN ON EACH SPHERE GIVES THE SIGN RULE EXACTLY AND ADDS
  ONLY IDLE STATES"**. A6, named on its own: it holds; no half turn is forced through a
  closed block.
- Reading B: B1 to B4 hold. B5 fails on its own words, so **"A TWO-STATE UNIT THAT TURNS AT
  EACH CONTACT DOES NOT LEAVE ONLY POINTS AT THE TOP OF A FILLED SEA"**. By the letter of the
  frozen procedure, whose check for a surface I now think too coarse, the line would have
  been "A TWO-STATE UNIT THAT TURNS AT EACH CONTACT LEAVES ONLY POINTS AT THE TOP OF A FILLED
  SEA, BUT NOT TWO-PART WAVES AT ONE SPEED". Both are given so that the reader can hold me
  to either. Claim B fails under both.

## 2. Reading A: the spin as the source of the sign

*Computed.* On both blocks the three axes go on the contacts by the three ways of pairing
off the four kinds of sphere. Each way pairs the spheres along two of the six kinds of
contact. With each hop multiplied by its two end spheres' spins along its contact's axis:

| | block of 256 | block of 500 |
|---|---|---|
| pairs of hops; wrong sign under reordering | 73,536; 0 | 280,875; 0 |
| pairs of ring variables; pairs that fail to commute | 73,536; 0 | 280,875; 0 |
| ring variable with hop; pairs that fail to commute | 147,456; 0 | 562,500; 0 |
| exchange test gives $-1$ | 256 of 256 spheres | 500 of 500 |
| cells whose three ring variables multiply to the identity | 256 of 256 | 500 of 500 |
| sets of rings that close with no edge | $2^{258}$ | $2^{502}$ |
| of which made of cells | $2^{255}$ | $2^{499}$ |
| sheets that wrap right round (rings in each) | 3 (16, 16, 32) | 3 (25, 25, 50) |
| product of the spin parts over each sheet, and over all seven combinations | $+1$ | $+1$ |

*Computed.* The star of four with two units ($U=1$, $t=0.001$): the ten levels of the sign
rule (the six lowest, from their mean, in units of $t$: $-1.73155$ twice, $-0.0030$,
$+0.0010$, $+1.73255$ twice, as in the sign step) come back as 160 levels, each sixteen
times; largest difference $1.3\times10^{-14}$.

*Computed, extra.* The spin part of every ring variable touches ten spheres and squares to
plus one. On the block of 256 the spin parts take $2^{126}$ independent patterns of sign,
and on the block of 500, $2^{248}$. For the block of 256 that is the number of ring
patterns that hop signs can make, found in the last step, and none of the three
threadings.

*Mine, what this means.* The pencil map of the frozen note is borne out: seen through a
fixed change of description, the medium of reading A is the medium of the sign rule with
one spin standing idle on every sphere. So:

- The sign that gives exclusion need not be put in as a rule of signs. It can be had from a
  spin on each sphere with its three axes laid along the three contacts. That is a picture
  an engineer can hold: three contacts, three axes.
- It is not free. The spin does nothing but supply the sign. Every state of the medium
  comes in as many copies as there are settings of the spins. Any small energy that acted
  on the spins would choose among the copies, and that would be a further assumption.
- The half-turn ring patterns of the last step are, in this reading, settings of the idle
  spins. They all have the same energy and a unit sees the plain bands in every one of
  them. The patterns of the last step arise only if the ring energy itself is changed.
- Light, charge and the weight of the unit are exactly as in the sign step. Nothing is
  gained on the two-part waves, the speed or the weight.

## 3. Reading B: the checks

*Computed.* One unit with two states. A hop along a contact multiplies its two-part
amplitude by a turn of angle $\varphi$ about that contact's line. Eight levels at each wave
vector; 240 angles from $-178.5^\circ$ to $180^\circ$; a grid of 24 a side.

| check | figure | outcome |
|---|---|---|
| B1, no turning | largest difference from the plain levels, each twice, over 13,824 wave vectors: $6.2\times10^{-15}$ | holds |
| B2, reversal in time | largest split of a pair at the eight self-reverse wave vectors, over 240 angles: $4.4\times10^{-15}$ | holds |
| B3, the net's turns | twenty wave vectors, four angles drawn by the script ($178.5^\circ$, $123^\circ$, $-171^\circ$, $-1.5^\circ$): third of a turn $4.0\times10^{-15}$; quarter turn $4.9\times10^{-15}$ | holds |
| B4, sums | largest mean level $1.1\times10^{-17}$; mean square off from 3 by $3.0\times10^{-16}$ | holds |

*Computed, extra.* The check B3 can fail: a quarter turn about a face diagonal, which is
not one of the net's turns, changes the levels by up to $1.24$. And the levels at
$\varphi$ and at $-\varphi$ differ (by up to $0.30$ in the sorted lists compared), as they
should on a net with a handedness: the mirror-image net exchanges the two.

## 4. Reading B: the sea

### 4.1 What the frozen procedure gave

*Computed.* For each of the 240 angles and each of the seven fillings, 1,680 pairs:

- **Surface on the grid: 1,651 pairs.** Every pair at a filling other than one half is
  among them. The least overlap reached at any angle is $0.450$ for one filled band (at
  $-70.5^\circ$), $0.107$ for two (at $180^\circ$), $0.874$ for three (at $-70.5^\circ$),
  and the same three figures for seven, six and five.
- **A gap: no pair.**
- **The two levels meet: 29 pairs**, all at half filling, at every listed angle from
  $88.5^\circ$ to $130.5^\circ$.

At 28 of the 29 the frozen search found isolated meeting points only (20 of its 20 starts
at each angle), with two levels meeting at each. At the 29th, $109.5^\circ$, the meeting
points are not isolated (least difference over radius $0.0012$ against the threshold
$0.02$).

### 4.2 Why I count B5 as failed

*Computed.* The meeting points found by the frozen search do not sit at one level. At every
one of the 28 angles some sit at $+\epsilon$ and some at $-\epsilon$:

| angle | grid: highest filled minus lowest empty | $\epsilon$ | filled above empty by $2\epsilon$ | slowest speed | fastest speed | straight lines |
|---|---|---|---|---|---|---|
| 88.5° | $-0.0085$ | 0.05647 | 0.11293 | 0.350 | 1.632 | yes |
| 93.0° | $-0.0704$ | 0.03519 | 0.07038 | 0.294 | 1.633 | yes |
| 99.0° | $-0.0287$ | 0.01436 | 0.02873 | 0.200 | 1.633 | yes |
| 105.0° | $-0.00527$ | 0.002634 | 0.005267 | 0.089 | 1.633 | yes |
| 108.0° | $-0.000571$ | 0.000285 | 0.000571 | 0.030 | 1.633 | no |
| 109.5° | $-2.2\times10^{-7}$ | $1.1\times10^{-7}$ | $2.2\times10^{-7}$ | 0.001 | 1.633 | points not isolated |
| 111.0° | $-0.000616$ | 0.000308 | 0.000616 | 0.031 | 1.633 | no |
| 114.0° | $-0.00540$ | 0.002702 | 0.005404 | 0.090 | 1.633 | yes |
| 120.0° | $-0.0290$ | 0.01452 | 0.02904 | 0.201 | 1.633 | yes |
| 126.0° | $-0.0709$ | 0.03543 | 0.07086 | 0.295 | 1.633 | yes |
| 130.5° | $-0.0070$ | 0.05677 | 0.11354 | 0.350 | 1.632 | yes |

(Eleven of the 29 rows; all 29 are in the stored output.)

So at a point of the upper family the filled level stands at $+\epsilon$, and at a point of
the lower family the empty level stands at $-\epsilon$. The filled level is above the
empty one by $2\epsilon$, between $0.0006$ and $0.114$ at the 28 angles. Test B5 asks that
"the filled levels are nowhere above the empty ones". They are.

*Mine, the flaw in the frozen procedure.* Its first step said a sea has a surface if, on
the grid, the highest filled level is above the lowest empty one. The grid has no point
inside these pockets. At $123^\circ$, of 200,000 wave vectors drawn at random (extra), 0.018%
have the fourth level above zero and 0.0225% have the fifth below it. So the grid reported
no surface, the search then found the points, and by the letter B5 passes at 28 angles. The
search's own figures show that it should not. I count it as failed. The procedure should
have compared the levels at the meeting points as well as on the grid. That goes in the
lessons.

*Computed, what the letter would have gone on to.* B6 (two levels, straight lines) would
hold at 24 of the 28 angles; at $106.5^\circ$, $108^\circ$, $111^\circ$ and $112.5^\circ$ the
slow speed is so small that the lines are not straight over the frozen radii (ratio between
1.75 and 2.28 against the band 1.9 to 2.1). B7 (one speed) fails at all 28: the slowest
speed is between 0.03 and 0.35 and the fastest 1.63, where the test allows one part in a
hundred.

### 4.3 What the nearest miss looks like (extra)

*Computed, extra.* At $120^\circ$ the meeting points number sixteen. All lie on the net's
threefold axes, the cube's body diagonals: eight at level $+0.01452$, at $0.3287$ of
$2\pi/a$ along each of the eight diagonal directions, and eight at $-0.01452$, at $0.6713$
($a$ is the cube's edge, $2\sqrt2\,d$). The two families are carried into each other by the
two-colour rule of the net, which sends every level to its opposite at a wave vector moved
by H.

*Computed, extra.* The level $\epsilon$ grows as the square of the departure from
$109.47^\circ$: $0.000308$ at $1.53^\circ$ away, $0.002702$ at $4.53^\circ$, $0.01452$ at
$10.53^\circ$, which is $1.32$, $1.32$ and $1.31\times10^{-4}$ for each degree squared. The
slow speed grows in proportion to the departure: $0.031$, $0.090$ and $0.201$, about
$0.02$ for each degree.

*Mine, a pencil reason for the two levels.* The two-colour rule pairs each meeting point
with a partner at the opposite level. No turn of the net sends a point to its own partner.
So nothing holds the points at zero, and in this family they reach zero only at
$109.47^\circ$ itself, where they have run together into a surface (§5).

## 5. Three angles at which the turning is nothing (extra, not tests)

These angles are not on the frozen list. They were looked at after the output showed
something special near two listed angles. Nothing here is a pass of any test.

*Computed, extra.* Write $\varphi_0 = \arccos(-1/3) = 109.4712^\circ$.

| angle | turn of the label once round a ring of ten (384 of 384 rings alike) | the unit's levels | half filling |
|---|---|---|---|
| $0$ | none | the plain levels, each twice | surface (overlap 2.0) |
| $\varphi_0$ | none | the plain levels at wave vectors moved by $+$P and by $-$P (to $5.8\times10^{-15}$) | the two levels meet at zero on a surface |
| $2\varphi_0$, the same as $-141.06^\circ$ | none | the plain levels at wave vectors moved by H, each twice (to $6.7\times10^{-15}$) | surface, since the levels are those of no turning |
| $\varphi_0 - 180^\circ = -70.53^\circ$ | a third of a turn | not the plain ones; lowest level $-(1+\sqrt3)$ at six wave vectors | overlap zero ($10^{-15}$); the two levels meet at zero along lines, with four levels at zero at the centre and at H |

(Twice $\varphi_0$ is $218.94^\circ$; a full turn less is $-141.06^\circ$, and a full turn changes only
the sign of every hop.) At three times $\varphi_0$ the turn round a ring is not nothing. At $180^\circ$ it is a third
of a turn, as at $-70.53^\circ$.

*Computed, extra, the geometry.* The three contacts of a sphere lie in a plane, 120° apart.
The planes of two neighbouring spheres are 70.53° apart. A turn of 70.53° about the contact
that joins them, in the sense set by the net's handedness, carries the one plane into the
other; so does that turn less half a turn. In the convention of the frozen note these two
are $\varphi = -70.53^\circ$ and $\varphi = \varphi_0$. So both special angles are the ones
at which the label is turned exactly as the net itself twists.

*Mine, what it means.* At $\varphi_0$ the two-state unit is not a new thing at all: its
label is carried round with the net's twist and comes back as it left, and the unit is the
plain unit described in other words. What matters physically is the departure from
$\varphi_0$ (or from the other two angles). Near $\varphi_0$ a small departure breaks the
surface of zero levels into the sixteen points of §4.3. That is why the 29 angles sit where
they do.

*Computed, extra.* At $-70.53^\circ$ the half-filled sea has no overlap at all, and that
looked at first like a pass. It is not: the two levels meet along whole lines (the
threefold axes among them), not at points. The share of states within $w$ of zero grows
2.9 times for each doubling of $w$, between a surface's 2 and a line's 4, and one of the
speeds across the lines is only $0.021$.

## 6. A lone unit, and the levels at the named wave vectors (reported, not tests)

*Computed.* A lone unit's lowest level is never below $-3$. It equals $-3$ at the three
angles of §5 and is higher elsewhere, up to $-2.732$ at $-70.5^\circ$.

| angle | lowest level (search) | where, on the grid | levels at the centre | at H | at P |
|---|---|---|---|---|---|
| $-150^\circ$ | $-2.9939$ | 12 wave vectors | $-1.107$ (4), $-0.776$ (2), $2.991$ (2) | $-2.991$ (2), $0.776$ (2), $1.107$ (4) | $-1.918$, $-1.666$ (3), $1.666$ (3), $1.918$ |
| $-90^\circ$ | $-2.8191$ | 6 | $-2.121$ (2), $-0.293$ (4), $2.707$ (2) | $-2.707$ (2), $0.293$ (4), $2.121$ (2) | $-1.978$ (3), $-0.507$, $0.507$, $1.978$ (3) |
| $-30^\circ$ | $-2.9330$ | 24 | $-2.898$ (2), $0.600$ (4), $1.698$ (2) | $-1.698$ (2), $-0.600$ (4), $2.898$ (2) | $-1.908$ (3), $-1.039$, $1.039$, $1.908$ (3) |
| $0$ | $-3$ | the centre, both states | $-3$ (2), $1$ (6) | $-1$ (6), $3$ (2) | $-\sqrt3$ (4), $\sqrt3$ (4) |
| $30^\circ$ | $-2.9326$ | 12 | $-2.898$ (2), $0.234$ (2), $1.332$ (4) | $-1.332$ (4), $-0.234$ (2), $2.898$ (2) | $-2.307$, $-1.492$ (3), $1.492$ (3), $2.307$ |
| $60^\circ$ | $-2.7478$ | 8 | $-2.598$ (2), $-0.548$ (2), $1.573$ (4) | $-1.573$ (4), $0.548$ (2), $2.598$ (2) | $-2.725$, $-1.235$ (3), $1.235$ (3), $2.725$ |
| $90^\circ$ | $-2.9568$ | 2 (P and its reverse) | $-2.121$ (2), $-1.293$ (2), $1.707$ (4) | $-1.707$ (4), $1.293$ (2), $2.121$ (2) | $-2.957$, $-1.042$ (3), $1.042$ (3), $2.957$ |
| $120^\circ$ | $-2.9873$ | 2 (P and its reverse) | $-1.949$ (2), $-1.5$ (2), $1.725$ (4) | $-1.725$ (4), $1.5$ (2), $1.949$ (2) | $-2.987$, $-1.013$ (3), $1.013$ (3), $2.987$ |
| $180^\circ$ | $-2.8875$ | 48 | $-2.828$ (2), $0$ (2), $1.414$ (4) | $-1.414$ (4), $0$ (2), $2.828$ (2) | $-2.449$, $-1.414$ (3), $1.414$ (3), $2.449$ |

(Figures in brackets say how many levels share the value.)

*Computed.* At the wave vector where it is lowest the level is single, except at no turning.
For small turning the grid puts the lowest level at the centre, where two states share it,
but a search (extra) finds it lower on a small shell about the centre: at $3^\circ$, lower
by $0.00034$ at a distance of $0.026$. So the frozen note's pencil point stands: a twofold
point cannot be the lowest level, because one of its two levels goes down on leaving it.

*Mine.* Apart from the three angles of §5, a lone unit's lowest state is not at rest: it
carries a wave vector, one of several alike.

*Computed.* Four levels share one value at the centre and at H at every angle on the list,
and three at P at every angle but the special ones, as the table shows. The four stand at
the top of a half-filled sea only at $-70.53^\circ$, and there they are not alone (§5).

## 7. What I expected and what came out

| | expected | came out |
|---|---|---|
| A1 to A5 | hold | hold |
| A6 | could not say | holds: no half turn forced, on both blocks |
| B1 to B4 | hold | hold |
| B5 | lean to failing, with a surface split in two at half filling | fails, but not that way: near 109.47° the surface breaks into isolated points, which I did not foresee; they sit at two levels |
| gaps | could not say | none, at any angle or filling |
| twofold points at the centre and H | promised by the published result; nothing puts them at the top of a sea | present at every angle; never at the top of a sea |

## 8. What it means (mine)

- **For the sign.** It now has a hardware picture, a spin on each sphere with its three
  axes on the three contacts, and that picture is exact. The cost is two idle states on
  every sphere.
- **For two-part waves.** Three steps have now asked whether a sea of units on this net can
  end on isolated points alone: the sign rule, half-turn rings, and a two-state unit that
  turns. None does. This step comes nearest. It does produce isolated two-level points
  from the net's own geometry, but in two families at opposite levels and with two
  unequal speeds.
- **Why the miss looks structural.** The pairing of the two families comes from the
  two-colour rule, which every nearest-neighbour hop obeys. Bringing the families to one
  level would take a hop between like colours tuned to one value, and making the two speeds
  equal would take a second tuning. I do not think that road is worth a step.
- **Of the four things the spin step said must be true** (exclusion; two-part lowest
  states; their speed equal to light's; the tiny weight): the first is met, by a rule of
  signs or by a spin. The second and third are not met by anything tried. The fourth has
  not been touched by any of these steps.
- **The background.** Half filling of a two-state sphere is one unit on each sphere, a
  whole number. It is the only filling at which this step found anything but a surface.
  The two facts are independent, but they point the same way.

## 9. Limits

- One unit's levels, filled as if the units did not push on one another. The push energy
  between the units, the energy $U$ between two units of different state on one sphere, and
  the background are left out, as the frozen note said.
- Hops between touching spheres only, and one family of turning. The frozen note argues
  that this family is the only one the net's symmetry allows for such hops.
- The frozen procedure's check for a surface used grid points only (§4.2).
- The frozen list of angles goes in steps of 1.5° and misses the angles the geometry itself
  picks out. They are covered by the extras of §5, which are not tests.
- A thing I cannot account for: at the angles from 91.5° to 127.5° the highest filled level
  on the grid equals $-\epsilon$ to twelve figures. It sits at one third of the way along
  each body diagonal. I report it and draw nothing from it.
- Reading A was checked on two closed blocks and one small cluster. The general statement
  rests on the pencil map, which these checks bear out and do not prove.

## 10. What follows

Nothing is started. The choices as I see them, for Grant:

1. **What law gives the big ratio.** The weight problem is untouched by all three sea
   steps: even a sea that ended on perfect points would give waves with no weight at all.
   A paper step listing the kinds of law that can give a ratio of $10^{-15}$ from the
   medium's own numbers without tuning, each with a test. Recommended.
2. **Take stock of the sea route on one page.** Three steps, what each closed, and what
   would have to change for the route to stay open.
3. **Pause.**

Open with him in any case, from today: whether the medium has the sign at all; whether, if
it does, it comes from a rule or from a spin; and whether the medium has a background of
one unit on each sphere.

## 11. Lessons for the freeze rule

- A check for a surface must use the levels at the meeting points the search finds, not the
  grid alone.
- A list of angles in even steps should also carry the angles the geometry picks out,
  written as formulas ($\arccos(\pm1/3)$ and their multiples here).

## 12. Checks

- Every frozen line of §1 is copied from the frozen note by a script, not retyped.
- Every figure in §1 to §6 was read from the stored output after the note was drafted.
- No turning reproduces the plain bands (B1), and their half-filled sea ends on a surface,
  as the two earlier steps found.
- The star of four reproduces the sign step's ten levels.
- The count of closed ring sets on the block of 256 ($2^{258}$, of which three sheets)
  agrees with the last step's count.
- Scripts and outputs are kept with the project's files (five scripts and eight output
  files for this step); they are not part of the repository.
- Sources are those listed in the frozen note. Nothing further was retrieved for the
  result.

## Added 2026-12-23: the hand of this step's net

Found in the search for both hands at one level
(`research/2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md`,
its §8). This step built its own copy of the net, and that copy is the mirror image of
the net the spin step used. Nothing in this note's results changes by it. But a turning
angle has a sense only against the net's hand, so the angles named here ($120^\circ$,
$109.47^\circ$ and the rest) are minus the same angles on the spin step's net. At this
note's $120^\circ$, on this note's net, the eight points at this note's level
$+0.01452$ have turning number $-1$ and the eight at $-0.01452$ have $+1$; on the
mirror-image net the levels are the same and every turning number is reversed. (The
turning number is counted as that search fixes it, on the levels of the neighbour
matrix, which are minus this note's levels.) So the sixteen points are eight of each
hand, and the two hands sit at two levels 0.029 hops apart.
