# Which nets let the spheres' sizes vary: six contacts or fewer can follow one over distance with every sphere touching, eight and twelve cannot, every net carries an even gradient, and the same neighbours everywhere still bends light by half

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. A result note. Hypothesis
level. Nothing here is a ruling. Paper only: static counting by the rank of fixed
matrices, one exact geometric map, static linear solves on finite pieces of a net, and
sums along lines of spheres. No run, no engine, no edit to any existing file.

Prereg-file: `research/2026-12-23_which-nets-let-the-spheres-sizes-vary-from-place-to-place-with-every-contact-kept_prereg.md`
Prereg-commit: `5dc6c307eaceb1f2e39eba3c73f5a106e48c9faf`

**Tags.** Kind: static counting (K1, K2, K5), exact geometry (K3, K4), static linear
solves and sums (K6). Where: bulk. How fast: static. How strong: first order in the
change of size for K1, K2, K5 and K6; exact at any size for K3 and K4. Depends on our
net: worked on five nets; the answer goes with the number of contacts a sphere has.

**Labels.** *Grant*: his words. *Tested*: one of the six lines fixed beforehand.
*Carried*: taken from a finished note on this branch, in the Sources list. *By head*:
reasoned, not computed. *Standard*: textbook physics or geometry. *Published*: read
through a reading tool on 2026-12-23, not checked by eye. *Mine*: my reading, un-audited.

## 0. In plain words

All six tests hold as written beforehand. Every expected answer had been reasoned by
head, and two of the six could hardly fail; both facts were declared.

1. **The rule is a count.** A sphere has three freedoms of place and one of size. Each
   contact is one condition shared by two spheres. Six contacts use up the three of
   place and leave the size. More than six and the spheres cannot even sit freely; fewer
   and touching no longer fixes where they sit.
2. **Every net can carry an even gradient of size, with every angle kept.** It is done
   by turning the net inside out through a far point, which keeps spheres as spheres
   and touching spheres touching. An even gradient is what a uniform field of gravity
   asks. So the nets differ only in how they take a gradient that changes from place to
   place: the tide.
3. **Twelve contacts take nothing but the even gradient. Eight take a tide only in
   special directions.** Neither can follow a closing that falls off as one over
   distance.
4. **Six contacts in the regular form can follow it, at a price.** Whole lines of
   spheres slide past their neighbours by a fixed amount however far out one goes.
5. **Four and three contacts follow it in every direction.** The net then closes up
   round the mass and not toward it. But touching does not hold these nets' shape in
   the first place.
6. **On every net but the twelve-contact one, the spheres fall into two colours.** One
   colour can grow while the other shrinks, with nothing moving. Touching fixes only the
   sum of two neighbours' sizes.
7. **None of this gives the second half of the bending of light** (*carried*). A net
   with the same neighbours everywhere bends light by half, whatever its sizes do. The
   other half needs rows that end: about one for each patch 3 cm across at the
   Earth's surface, at the largest grain allowed.

## 1. His words

- Typed, 2026-12-23 18:50Z: "Proceed". It was his reply to a recommendation to take
  this step first of the four then on offer, with the step on what holds a wide pattern
  open to follow it. A go-ahead for a paper step. Not a ruling.
- Typed earlier the same day, 15:27Z (Sources 7): "So we don't have a chosen lattice, we
  have a derived lattice from observed material properties."

## 2. The tests, as fixed, and what was found

Copied by script from the test note. Zero in a count means a singular value below
$10^{-9}$ of the largest; the least kept was 0.09 and the greatest dropped
was 0.

- Frozen (K1): "K1 count at one wave vector: at the wave vector (0.31, 0.47, 0.73)/d the number of independent size patterns that keep every contact is 0 on fcc, 0 on bcc, 1 on sc, 2 on diamond and 4 on srs, and the number of independent motions that keep every contact with no size changing is 0, 0, 0, 2 and 6; holds if all ten whole numbers are found"
  **Holds.** All ten whole numbers as written (3.1).
- Frozen (K2): "K2 where the count changes: (a) fcc has no size pattern at any of the 511 non-zero wave vectors of the 8 by 8 by 8 grid of its zone; (b) sc has one at exactly the 343 grid points whose three components along the cube axes are all non-zero and none at the other 168; (c) bcc, at wave lengths 200 d, 20 d and 5 d along each of the 21 directions, has one size pattern for the five directions that lie in a cube plane off its diagonals, namely (1,0,0), (0,1,0), (0,0,1), (1,2,0) and (0,1,3), and none for the other sixteen; holds if all three are found"
  **Holds.** fcc: none at 511 points. sc: one at 343, none at 168. bcc: as written at all 63 cases (3.1).
- Frozen (K3): "K3 two colours: the spheres of sc, bcc, diamond and srs can each be given two colours so that every contact joins unlike colours (found by colouring outward from one sphere on a block of 4 by 4 by 4 cells that closes on itself), and fcc cannot; with one colour's radius 0.55 d and the other's 0.45 d every contact still touches exactly with no sphere moved, and no two spheres overlap; holds if all of that is found"
  **Holds.** Four nets take two colours and fcc does not. Worst mismatch of a contact 7e-16 $d$; least gap between spheres that do not touch 0.055 $d$ (3.4).
- Frozen (K4): "K4 an even gradient on every net (a classical identity; can hardly fail): turning the piece of each of the five nets that lies within 4 d of the origin inside out through a point 30 d from the origin along (0.36, 0.48, 0.80) gives spheres whose contacts all still touch within 1e-10 of the smaller radius, no two of which overlap, and whose largest is more than 1.4 times its smallest; and with the point at D = 3000 d each sphere's relative change of size departs from the even gradient 2 g.x/D by less than 5 (4.5 d/D)^2; holds if found on all five"
  **Holds** on all five. Worst mismatch 2e-14; largest over smallest between 1.58 and 1.66; departure at 3000 $d$ at most 4.8e-06 against the bound 1.13e-05 (3.2). An identity, as declared.
- Frozen (K5): "K5 slow waves, by direction: the number of independent free changes of shape is 0 on fcc, 2 on bcc, 3 on sc, 5 on diamond and 5 on srs; a slow wave of size along a unit direction k keeps every contact only if a free change of shape f and a vector U give delta_ab + f_ab = (k_a U_b + k_b U_a)/2; over the 21 directions this is met on fcc for none, on bcc for the five of K2, on sc for the thirteen with no zero component, and on diamond and srs for all; the least such f, as the root of the sum of its squared components, is root 6 on diamond and srs in every direction, is the root of 2 times the sum over the three pairs of ((k_a/k_b + k_b/k_a)/2)^2 on sc, and on bcc in the plane z = 0 is the size of the diagonal set (3 k_x^2/(k_x^2 - k_y^2) - 1, -3 k_y^2/(k_x^2 - k_y^2) - 1, -1), with the like in the other two planes; and the exact count of K1's kind at wave length 200 d agrees direction by direction, at least one size pattern where met and none where not; holds if all of that is found (met means a least misfit under 1e-9, not met means over 1e-3, sizes of f to 1e-8)"
  **Holds.** Free changes of shape 0, 2, 3, 5, 5; met in 0, 5, 13, 21, 21 of the 21 directions; least misfit where not met 0.29; the sizes of $f$ as written to 1e-8; the exact count at 200 $d$ agrees (3.2).
- Frozen (K6): "K6 the one-over-distance closing: with each sphere's relative change of size set to -1/R, R its distance in units of d from the point (0.21, 0.37, 0.13) d, on the piece of each net within 6 d of the origin, the least misfit of the contact conditions over all shifts of the spheres, as a fraction of what is asked, is under 1e-9 on sc, diamond and srs (can hardly fail: a finite piece of these three can meet any change of sizes) and on fcc and on bcc is more than a million times the largest of those three; for an even gradient of size along (0.3, -0.5, 0.8) it is under 1e-9 on all five; and on sc the two lines of spheres along x through (y, z) = (3, 0) d and (4, 0) d shorten, over the stretch from x = -X to x = X, by amounts whose difference is within 1e-3 d of 2 ln(rho_B/rho_A) d = 0.64334 d at X = 400 d and changes by less than 1e-3 d from X = 100 d to X = 400 d, rho being each line's distance from the point; holds if all of that is found"
  **Holds.** One over distance: fcc 0.30, bcc 0.10, the other three at most 1e-14. Even gradient: at most 1e-14 on all five. Lines on sc: difference 0.64332 $d$ at $X = 400\,d$ against 0.64334 $d$, changing by 2.9e-04 $d$ from $X = 100\,d$ (3.3).
- Frozen (R1): "R1 reported, not tests: (a) for bcc, how many of the 511 grid points of its zone have a size pattern and how many of those lie off the cube planes; (b) the largest difference between the two colours' sizes that each net allows before like colours touch; (c) the size of the largest patch that can stay free of ended rows where the closing has a tide T, L = (d/T)^(1/3), an estimate good to a factor of order one, at the Earth's surface with T = g/(c^2 R_Earth), for d = 5e-28 m and for the Planck length; (d) a published bound on any dependence of light's speed on direction, looked up only after this note is fixed, set against the change of shape of K5 at the Earth"
  Reported in 3.1 (a), 3.4 (b) and 4 (c, d).
- Frozen (S1): "S1 headline: if K1, K2, K5 and K6 hold, the headline reads SIX CONTACTS OR FEWER LET THE SIZES FOLLOW ONE OVER DISTANCE WITH EVERY SPHERE TOUCHING; EIGHT AND TWELVE DO NOT; EVERY NET CARRIES AN EVEN GRADIENT; AND THE SAME NEIGHBOURS EVERYWHERE STILL BENDS LIGHT BY HALF. If any of the four fails, the headline reads THE COUNT BY CONTACTS DOES NOT SORT THE NETS AS EXPECTED and names the line. K3 and K4 are reported either way. The last clause of the first headline is carried from the review and is not tested here"
  All four hold, so the headline is the first: **SIX CONTACTS OR FEWER LET THE SIZES FOLLOW ONE OVER DISTANCE WITH EVERY SPHERE TOUCHING; EIGHT AND TWELVE DO NOT; EVERY NET CARRIES AN EVEN GRADIENT; AND THE SAME NEIGHBOURS EVERYWHERE STILL BENDS LIGHT BY HALF.** The last clause is carried, not tested.

## 3. What was found

### 3.1 The count (K1, K2)

*Tested.* $z$ is the number of contacts a sphere has. The general wave vector is
(0.31, 0.47, 0.73)$/d$.

| Net | $z$ | Freedoms left a sphere, $4 - z/2$ | Size patterns found, of spheres in a cell | Motions with no size changing | Where the count changes |
|---|---|---|---|---|---|
| fcc | 12 | -2 | 0 of 1 | 0 | nowhere on its grid of 511 points |
| bcc | 8 | 0 | 0 of 1 | 0 | one size pattern for wave vectors in a cube plane, off the face diagonals |
| sc | 6 | 1 | 1 of 1 | 0 | none when a component of the wave vector along a cube axis is zero (168 of 511 grid points) |
| diamond | 4 | 2 | 2 of 2 | 2 | nowhere but at no wave at all |
| srs | 3 | 2.5 | 4 of 4 | 6 | nowhere but at no wave at all |

- The whole numbers found are the count of section 0 with each net's cell put in.
- **bcc** (*reported*, R1(a)): of the 511 points of its grid, 169 lie in a
  cube plane and 127 of those have a size pattern. None of the
  342 points off the cube planes has one.
- **Diamond and srs** (*by head*, and found at every wave vector tried): on these two a
  set of contact forces can balance at every sphere only if it is the same on all of a
  sphere's contacts, and that can close on itself only for no wave at all. So every
  size pattern is open at every wave vector but zero.

### 3.2 An even gradient is free; the tide is not (K4, K5)

**The even gradient** (*tested*, K4; a classical identity). A piece of each net was
turned inside out through a point 30 $d$ away.

| Net | Spheres | Contacts | Worst mismatch of a contact, of the smaller radius | Largest sphere over smallest | Greatest change of an angle between two contacts of a sphere |
|---|---|---|---|---|---|
| fcc | 381 | 1872 | 2e-14 | 1.66 | 4.3 degrees |
| bcc | 339 | 1112 | 2e-14 | 1.66 | 4.4 degrees |
| sc | 257 | 624 | 1e-14 | 1.65 | 4.0 degrees |
| diamond | 167 | 272 | 2e-14 | 1.66 | 3.0 degrees |
| srs | 90 | 108 | 2e-14 | 1.58 | 3.3 degrees |

- Every contact still touches and no two spheres overlap, with sizes that differ by
  more than half across the piece.
- With the point 3000 $d$ away the sizes follow an even gradient to within
  $4.8\times10^{-6}$, against the bound of $1.13\times10^{-5}$ fixed beforehand.
- The angles change only by the piece's size over the distance to the point. The last
  column was not asked beforehand.
- *Standard* (Liouville): in three dimensions these are the only maps that keep every
  angle. So an even gradient is the only change of size that needs no change of shape.
- *Mine*: a uniform field of gravity is an even gradient of $U$. Every net carries it
  with no change of shape and no ended row. What tells the nets apart is the tide.

**The tide** (*tested*, K5). A slow wave of size along a direction $k$ asks every length
to change alike in every direction. A shift of the spheres can only supply a change
along $k$. A free change of shape, one that keeps every contact at fixed sizes, has to
make up the difference.

| Net | Free changes of shape | Directions, of 21, in which a slow size wave keeps every contact | Least change of shape for a unit change of size | Least misfit where not met |
|---|---|---|---|---|
| fcc | 0 | 0 | none can | 1.41 |
| bcc | 2 | 5 | 2.449 to 3.742 over those tried | 0.29 |
| sc | 3 | 13 | 2.449 to 5.906 over those tried | 1.00 |
| diamond | 5 | 21 | 2.4495 in every direction | met in all |
| srs | 5 | 21 | 2.4495 in every direction | met in all |

- The exact count at a wave length of 200 $d$ agrees direction by direction.
- **On diamond and srs the least change of shape is the same in every direction**,
  $\sqrt6$. It is the simplest one there is: where the spheres shrink by 1 per cent,
  the net closes up by 3 per cent along the wave and not at all across it.
- **On sc the price depends on direction** and grows without limit as the wave turns
  into a cube plane. On bcc likewise toward a face diagonal.

### 3.3 A closing that falls off as one over distance (K6)

*Tested.* Each sphere's size was changed by $-1/R$ on a piece of each net 6 $d$ in
radius, and the least misfit of the contacts was found over all shifts of the spheres.

| Net | Spheres | Contacts | Least misfit, one over distance | Least misfit, even gradient |
|---|---|---|---|---|
| fcc | 1289 | 6744 | 0.302 | 1e-14 |
| bcc | 1243 | 4368 | 0.103 | 1e-14 |
| sc | 925 | 2436 | 1e-14 | 9e-15 |
| diamond | 633 | 1116 | 6e-15 | 1e-14 |
| srs | 314 | 411 | 5e-15 | 5e-15 |

- **fcc and bcc cannot follow it.** About a third and a tenth of what is asked is left
  unmet on these pieces, most of it close in, where the tide is strongest.
- **sc, diamond and srs meet it exactly on a finite piece.** This part could hardly
  fail, as declared: a finite piece of these three can meet any change of sizes.
- **On sc the price is not local** (*tested*). Each line of spheres along a cube axis
  takes up its own shortening. Two neighbouring lines, 2.633 $d$ and 3.632 $d$
  from the centre of the closing, shorten by amounts that differ by:

| Half-length of the stretch, $X/d$ | Line A shortens by, $d$ | Line B shortens by, $d$ | Difference, $d$ |
|---|---|---|---|
| 50 | 7.2752 | 6.6331 | 0.64209 |
| 100 | 8.6606 | 8.0175 | 0.64303 |
| 200 | 10.0466 | 9.4033 | 0.64326 |
| 400 | 11.4328 | 10.7895 | 0.64332 |

  The difference tends to $2\ln(\rho_B/\rho_A) = 0.64334$ and stays. However far out
  one goes along the three cube axes through the mass, the lines have slid past each
  other by that much.
- **On diamond and srs it is local** (*by head*, from the least change of shape of K5;
  not checked by script). Adding up the slow waves, the spheres shift toward the mass
  by the same $1.5\,GM/c^2$ at every distance. The net closes round the mass by one and
  a half times the spheres' shrinkage and not at all along the radius. It is one way
  among many: these nets have freedoms to spare, and what would choose among them is
  not in this step.

### 3.4 Two colours (K3)

*Tested.* On sc, bcc, diamond and srs every contact joins a sphere of one colour to a
sphere of the other. fcc has triangles and cannot be coloured so. With one colour at
radius 0.55 $d$ and the other at 0.45 $d$ every contact still touches (worst mismatch
7e-16 $d$), nothing has moved, and nothing overlaps.

| Net | Least distance between like colours, $d$ | The larger colour can grow, and the smaller shrink, by up to |
|---|---|---|
| bcc | 1.1547 | 15.5 per cent of $d$ in diameter |
| sc | 1.4142 | 41.4 per cent of $d$ in diameter |
| diamond | 1.6330 | 63.3 per cent of $d$ in diameter |
| srs | 1.7321 | 73.2 per cent of $d$ in diameter |

- This is exact, not first order, and it is the shortest pattern of size there is.
- *Mine*: on these nets touching does not fix a sphere's size. It fixes the sum of two
  neighbours' sizes. Whether the two colours stay equal is a question touching cannot
  answer, and nothing on the branch answers it. The branch's own net, srs, allows the
  widest difference.

## 4. What light then sees

*Carried* (Sources 1 and 3), not tested here. On a net with the same neighbours
everywhere, the number of contacts between two spheres is fixed by the net. The closing
of sections 3.2 and 3.3 moves spheres; it does not add any. The delay it adds to a ray
is the same however near the mass the ray passes, so it bends nothing. What bends the
ray is each contact's own delay, up by $U$: half the measured amount. The measured
figure is the full amount to about 2 parts in 100,000 (Sources 3).

So the nets that pass this step pass a necessary test and no more. For the second half:

- **Rows must end, or there must be no rows** (*carried*, Sources 1).
- **How often** (*reported*, R1(c); an estimate good to a factor of order one). Where
  the count is up by $U$ in every direction, a circuit of side $L$ fails to close by
  about $TL^3$, with $T$ the tide. One row ends where that reaches one grain:
  $L = (d/T)^{1/3}$. At the Earth's surface $T = g/(c^2R)$ is $1.71\times10^{-23}$ per square metre.
  So $L$ is 3 cm for $d = 5\times10^{-28}$ m and 0.1 mm for the Planck length.
  Inside such a patch the net can be regular and carry the local even gradient exactly.
- **Light and rulers must not see the angles** (*reported*, R1(d)). At the Earth the
  Sun's $U$ is $9.87\times10^{-9}$. The least change of shape of section 3.3 closes the net by
  $1.5U$ across the line to the Sun and not along it, a difference of $1.5\times10^{-8}$ between
  directions. *Published*: Nagel and others (2015) find no change with direction in the
  rate of a pair of resonators, to $(9.2 \pm 10.7)\times10^{-19}$. So any part of
  light's speed that follows the angles between contacts, and that a solid ruler does
  not share, is below about $1.3\times10^{-10}$ of full strength. The comparison is of sizes only:
  that experiment looked for a direction fixed among the stars, not one that points at
  the Sun.

## 5. What he was told, against the result

1. "Gravity as a closing of the spacing now needs spheres that can change size from
   place to place and still all touch." Right, if the spheres are hard (his to rule).
2. "Counting which nets allow that is a way to derive the net from a measured fact."
   Half right. The count does sort the nets, and one measured fact, that gravity falls
   off as one over distance, rules out twelve and eight contacts in a regular net. But
   it leaves six, four and three, and it does not give the full bending of light on any
   of them. Two requirements come out, not one net: six contacts or fewer, and
   neighbours that are not the same everywhere.

## 6. Against the rest of the branch

- **srs**, the net the branch has worked on, passes easily. It is also the loosest of
  the five: 6 motions in a cell keep every contact with no size changing.
  Touching does not hold its shape, and fixed pulls on the contacts do not either
  (*carried*, Sources 5).
- **Six is the break-even.** Only there does touching fix every place and leave each
  sphere its size and nothing else. The regular net of six pays for it along its three
  axes (section 3.3). A jammed uneven packing of smooth spheres has six on average
  (*standard*, Maxwell's count) and no axes. None was made or tested: making one is a
  run and needs his GO.
- **A lead, not a finding** (*mine*). The step on bulk and shear found that published
  uneven packings reach the corpus's Poisson's ratio only when loosely braced, near 4.5
  contacts a sphere (*carried*, Sources 8). This step asks for six or fewer and for
  neighbours that are not the same everywhere. Two measured facts now point the same
  way.

## 7. What has to be true

For gravity to be a closing of the spacing on a net of hard spheres that all touch:

1. A voxel has no size of its own (*carried*, Sources 2; his to rule).
2. A sphere has six contacts or fewer (*tested* on five nets).
3. Below six, something other than touching holds the net's shape. It is not named.
4. The neighbours are not the same everywhere: rows end at the rate of section 4, or
   there are no rows (*carried*).
5. Light and rulers see the count of contacts and each contact's own delay, not the
   angles between contacts, to the level of section 4.
6. Something fixes the two colours' sizes, or they are free (section 3.4).

## 8. For Grant

1. **Has a voxel a size of its own?** Still open from the core step. This whole step
   supposes it has not.
2. **May the net's rows end, or may the packing be uneven?** This is the open question
   on gravity's second half, now sharper: no net with the same neighbours everywhere
   gives it, however its sizes vary.
3. **On a net of two colours, are the two colours' sizes equal by rule, or free?**

The preferred curl is not used anywhere in this step.

## 9. Limits

- First order in the change of size, except the inside-out map and the two colours. A
  change allowed at first order can be stopped at second, and one stopped at first
  order can sometimes be had by a buckling that this count does not see.
- Five nets. The rule by number of contacts is read from them, not proved for all nets.
- "Every contact kept" allows no contact to open and no new one to form.
- "Least" change of shape is least by one measure.
- Nothing is said about which nets let rows end with every sphere still touching. The
  patch size is an estimate.
- Nothing moves in time. Nothing says the closing is what the net would choose.
- Every expected answer was reasoned before the tests were fixed. Holding as written
  shows the reasoning and the script agree; it is not an independent check.
- Mine, un-audited. Not a ruling.

## Sources

Sources 1:

- `research/2026-12-23_settling-the-far-boundary-and-four-circuit-basics-a-review-of-todays-steps-what-stands-and-what-is-redone_note.md`:145: "slow by $U$: **half of M2, for every law of the contact and for any shifting of the"
- same file :150: "meets all three facts with one scale. But the count itself is then curved: there are"
- same file :152: "that is regular everywhere cannot do that. It needs places where the rings are not rings"

Sources 2:

- `research/2026-12-23_a-voxel-with-a-core-the-exchange-carries-the-level-only-as-an-input-the-voxel-can-have-no-size-of-its-own-and-a-hand-in-the-contact-is-hidden-or-fades_result.md`:43: "2. **The core must not give the voxel a size of its own.** This is the one new"
- same file :292: "2. If gravity is the closing of the spacing, a voxel can have no size of its own. Is"

Sources 3:

- `research/2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md`:78: "| 5 | Link carrying a fixed force, fixed action | an action; a force | 1 | -1 | 1 | 0 | 1 | 1 | **Passes** (by construction) |"
- same file :99: "| Light slowed near the Sun (Bertotti, Iess and Tortora 2003, Cassini) |"

Sources 4:

- `research/2026-12-23_which-packing-gives-bulk-twice-shear-not-by-packing-fraction-and-on-none-of-five-nets-while-direction-free_result.md`:200: "- Diamond, any grips: $K = 2/9$, $C_{44} = r/(1 + 2r)$, $C' = r/3$."
- same file :134: "| srs | 0 | 0.1667 | 0.0000 | 0.0000 | 16 |"

Sources 5:

- `research/2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md`:51: "length of every contact free, so they cannot be what sets the spacing in the first place."

Sources 6:

- `research/2026-12-23_a-voxel-with-a-core-the-exchange-carries-the-level-only-as-an-input-the-voxel-can-have-no-size-of-its-own-and-a-hand-in-the-contact-is-hidden-or-fades_result.md`:99: "H1 an even exchange drives no turn (bookkeeping): at every sphere of fcc, bcc, sc, diamond and srs the unit vectors along its contacts sum to zero within 1e-12"

Sources 7:

- `research/2026-12-21_spherical-voxel-derivation-program_note.md`:817: "step himself and made it the top priority (typed, 15:22Z and 15:27Z): "So we don't have a"
- same file :818: "chosen lattice, we have a derived lattice from observed material properties." Test note"

Sources 8:

- `research/2026-12-23_bulk-twice-shear-in-uneven-packings-what-published-simulations-give_note.md`:28: "- Loosely braced (about 4.5 contacts to a sphere at low pressure; solid fractions near"

Published, retrieved 2026-12-23 after the tests were fixed and worked, through a reading
tool:

- M. Nagel, S. R. Parker, E. V. Kovalchuk, P. L. Stanwix, J. G. Hartnett, E. N. Ivanov,
  A. Peters and M. E. Tobar, "Direct terrestrial test of Lorentz symmetry in
  electrodynamics to 10^-18", arXiv 1412.6954 (2015).

Scripts and saved output: `research/2026-12-23_spherical-voxel-working-scripts/sizes/`.
