# Which nets let the spheres' sizes vary from place to place with every contact kept — the tests, fixed before any is worked

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. A test note. Hypothesis
level. Nothing here is a ruling. Paper only: static counting by the rank of fixed
matrices, one exact geometric map, static linear solves on finite pieces of a net, and
sums along lines of spheres. No run, no engine, no edit to any existing file.

**Tags.** Kind: static counting (K1, K2, K5), exact geometry (K3, K4), static linear
solves and sums (K6). Where: bulk. How fast: static. How strong: first order in the
change of size for K1, K2, K5 and K6; exact at any size for K3 and K4. Depends on our
net: worked on five nets so that the answer can be read against the number of contacts.

**Labels.** *Grant*: his words. *Carried*: taken from a finished note on this branch,
in the Sources list. *By head*: reasoned before this note was fixed and declared in
section 5. *Standard*: textbook physics or geometry. *Mine*: my choice or reading,
un-audited.

## 1. His words

- Typed, 2026-12-23 18:50Z: "Proceed". It was his reply to a recommendation, put to him
  in the same minute, to take the first of the four next steps then on offer ("Which
  nets let the spheres' sizes vary"), with the step on what holds a wide pattern open to
  follow it. It is read as his choice of this step. It is a go-ahead for a paper step
  and nothing more: not a ruling, and not a go-ahead for a run, for the engine, or for an
  edit to any existing file.
- Typed earlier the same day, 15:27Z, of the search for the net (Sources 7): "So we don't
  have a chosen lattice, we have a derived lattice from observed material properties."

## 2. What he was told, and what is already known about it

He was told, before any of it was checked: gravity as a closing of the spacing now needs
spheres that can change size from place to place and still all touch, and counting which
nets allow that is a way to derive the net from a measured fact.

1. **The first part is the core step's finding** (*carried*, Sources 2), on one
   condition that is his to rule: that the spheres are hard, so that the length of a
   contact is the two spheres' own sizes and nothing else. Then a spacing that closes is
   spheres that shrink.
2. **The second part is half right, and the branch already says why** (*carried*,
   Sources 1). On a net with the same neighbours everywhere, the number of contacts that
   lie between two far points is fixed by the net. Letting the sizes vary moves the
   spheres; it does not change that number. Such a net gives half the measured slowing of
   light "for any shifting of the spheres". The full amount needs the count itself to
   change from place to place: rows that end, or a packing with no rows at all.
3. **So this step can settle a necessary condition and no more.** It can say which nets
   are able to close up at all with every contact kept, sorted by the number of contacts
   a sphere has. That number is a property of the material, so the sorting is a step
   toward a derived net. It cannot by itself deliver the full bending of light. It can
   say how much is left for ended rows to do.

## 3. The setting

- **A net.** Equal spheres of diameter $d$ with a fixed list of contacts, the same at
  every sphere of a kind. Five nets: face-centred (fcc, 12 contacts a sphere),
  body-centred (bcc, 8), simple cubic (sc, 6), diamond (4) and srs (3).
- **Hard spheres** (*mine*, his to rule): the distance between two touching centres is
  the sum of the two radii.
- **A change of size.** Sphere $i$ changes its radius by the fraction $\sigma_i$ and its
  centre shifts by $u_i$. **Every contact is kept** when no contact opens and none
  closes up further. To first order, for each contact from $i$ to $j$ along the unit
  vector $n_{ij}$: $n_{ij}\cdot(u_j - u_i) = d(\sigma_i + \sigma_j)/2$.
- **A wave of size.** $\sigma_i = \rho_s e^{ik\cdot x_i}$ and $u_i = U_s e^{ik\cdot x_i}$,
  with $s$ naming which sphere of the repeating cell. A **size pattern** at $k$ is a set
  of $\rho_s$ for which shifts $U_s$ exist that keep every contact. The count of
  independent size patterns is the rank of the size part of all solutions.
- **A motion with no size changing** is a solution with every $\rho_s = 0$.
- **A free change of shape** is an even strain of the whole net, with the spheres in a
  cell free to re-seat, that keeps every contact at fixed sizes.
- **The 21 directions.** Twelve general ones: (1,2,3), (2,3,1), (3,1,2), (1,−2,3),
  (2,−3,1), (−3,1,2), (1,2,5), (1,4,−2), (3,1,5), (2,5,−3), (1,3,7), (5,2,7). Nine special
  ones: (1,0,0), (0,1,0), (0,0,1), (1,1,0), (1,0,1), (0,1,1), (1,1,1), (1,2,0), (0,1,3).
  Each is scaled to unit length. The cube axes are those of the nets as built in the
  branch's first derivation script.
- **Zero in a count** means a singular value below $10^{-9}$ of the largest.

## 4. The tests, fixed now

- K1: "K1 count at one wave vector: at the wave vector (0.31, 0.47, 0.73)/d the number of independent size patterns that keep every contact is 0 on fcc, 0 on bcc, 1 on sc, 2 on diamond and 4 on srs, and the number of independent motions that keep every contact with no size changing is 0, 0, 0, 2 and 6; holds if all ten whole numbers are found"
- K2: "K2 where the count changes: (a) fcc has no size pattern at any of the 511 non-zero wave vectors of the 8 by 8 by 8 grid of its zone; (b) sc has one at exactly the 343 grid points whose three components along the cube axes are all non-zero and none at the other 168; (c) bcc, at wave lengths 200 d, 20 d and 5 d along each of the 21 directions, has one size pattern for the five directions that lie in a cube plane off its diagonals, namely (1,0,0), (0,1,0), (0,0,1), (1,2,0) and (0,1,3), and none for the other sixteen; holds if all three are found"
- K3: "K3 two colours: the spheres of sc, bcc, diamond and srs can each be given two colours so that every contact joins unlike colours (found by colouring outward from one sphere on a block of 4 by 4 by 4 cells that closes on itself), and fcc cannot; with one colour's radius 0.55 d and the other's 0.45 d every contact still touches exactly with no sphere moved, and no two spheres overlap; holds if all of that is found"
- K4: "K4 an even gradient on every net (a classical identity; can hardly fail): turning the piece of each of the five nets that lies within 4 d of the origin inside out through a point 30 d from the origin along (0.36, 0.48, 0.80) gives spheres whose contacts all still touch within 1e-10 of the smaller radius, no two of which overlap, and whose largest is more than 1.4 times its smallest; and with the point at D = 3000 d each sphere's relative change of size departs from the even gradient 2 g.x/D by less than 5 (4.5 d/D)^2; holds if found on all five"
- K5: "K5 slow waves, by direction: the number of independent free changes of shape is 0 on fcc, 2 on bcc, 3 on sc, 5 on diamond and 5 on srs; a slow wave of size along a unit direction k keeps every contact only if a free change of shape f and a vector U give delta_ab + f_ab = (k_a U_b + k_b U_a)/2; over the 21 directions this is met on fcc for none, on bcc for the five of K2, on sc for the thirteen with no zero component, and on diamond and srs for all; the least such f, as the root of the sum of its squared components, is root 6 on diamond and srs in every direction, is the root of 2 times the sum over the three pairs of ((k_a/k_b + k_b/k_a)/2)^2 on sc, and on bcc in the plane z = 0 is the size of the diagonal set (3 k_x^2/(k_x^2 - k_y^2) - 1, -3 k_y^2/(k_x^2 - k_y^2) - 1, -1), with the like in the other two planes; and the exact count of K1's kind at wave length 200 d agrees direction by direction, at least one size pattern where met and none where not; holds if all of that is found (met means a least misfit under 1e-9, not met means over 1e-3, sizes of f to 1e-8)"
- K6: "K6 the one-over-distance closing: with each sphere's relative change of size set to -1/R, R its distance in units of d from the point (0.21, 0.37, 0.13) d, on the piece of each net within 6 d of the origin, the least misfit of the contact conditions over all shifts of the spheres, as a fraction of what is asked, is under 1e-9 on sc, diamond and srs (can hardly fail: a finite piece of these three can meet any change of sizes) and on fcc and on bcc is more than a million times the largest of those three; for an even gradient of size along (0.3, -0.5, 0.8) it is under 1e-9 on all five; and on sc the two lines of spheres along x through (y, z) = (3, 0) d and (4, 0) d shorten, over the stretch from x = -X to x = X, by amounts whose difference is within 1e-3 d of 2 ln(rho_B/rho_A) d = 0.64334 d at X = 400 d and changes by less than 1e-3 d from X = 100 d to X = 400 d, rho being each line's distance from the point; holds if all of that is found"
- R1: "R1 reported, not tests: (a) for bcc, how many of the 511 grid points of its zone have a size pattern and how many of those lie off the cube planes; (b) the largest difference between the two colours' sizes that each net allows before like colours touch; (c) the size of the largest patch that can stay free of ended rows where the closing has a tide T, L = (d/T)^(1/3), an estimate good to a factor of order one, at the Earth's surface with T = g/(c^2 R_Earth), for d = 5e-28 m and for the Planck length; (d) a published bound on any dependence of light's speed on direction, looked up only after this note is fixed, set against the change of shape of K5 at the Earth"
- S1: "S1 headline: if K1, K2, K5 and K6 hold, the headline reads SIX CONTACTS OR FEWER LET THE SIZES FOLLOW ONE OVER DISTANCE WITH EVERY SPHERE TOUCHING; EIGHT AND TWELVE DO NOT; EVERY NET CARRIES AN EVEN GRADIENT; AND THE SAME NEIGHBOURS EVERYWHERE STILL BENDS LIGHT BY HALF. If any of the four fails, the headline reads THE COUNT BY CONTACTS DOES NOT SORT THE NETS AS EXPECTED and names the line. K3 and K4 are reported either way. The last clause of the first headline is carried from the review and is not tested here"

## 5. Worked by head before fixing (declared)

All of the expected answers above were reasoned before this note was fixed. None was
computed by script. Nothing published was looked up for this step.

1. **The count** (*standard*, Maxwell's way of counting). A sphere has three freedoms of
   place and one of size. Each contact is one condition and is shared by two spheres. So
   a sphere with $z$ contacts has $4 - z/2$ freedoms left: fcc $-2$, bcc $0$, sc $1$,
   diamond $2$, srs $2.5$. At fixed sizes it has $3 - z/2$: fcc $-3$, bcc $-1$, sc $0$,
   diamond $1$, srs $1.5$. The difference is the size itself. K1 is this count with the
   cell's spheres put in.
2. **Free changes of shape** (*carried*, Sources 4): with nothing resisting a slide, the
   shear constants of the five nets are fcc 1/2 and 1/4, bcc 4/9 and 0, sc 0 and 1/2,
   diamond 0 and 0, srs 0 and 0, each with a bulk constant that is not zero. A shear
   constant of zero is a free change of shape: two for bcc, three for sc, five for
   diamond and for srs. The bulk constant is never zero because the unit vectors along a
   sphere's contacts sum to zero on all five (*carried*, Sources 6).
3. **The slow-wave rule** (*standard* compatibility of strains). A size wave asks every
   length to change by $\sigma$ in every direction. A strain that varies along $k$ comes
   from a shift only if it has the form $(k_aU_b + k_bU_a)/2$. An even change in all
   directions has not that form, so a free change of shape has to make up the
   difference. Worked by head: fcc has none to offer; bcc can only in a cube plane; sc
   can unless $k$ lies in a cube plane; diamond and srs always can, by a squeeze of
   $3\sigma$ along $k$ alone. The sizes of $f$ in K5 follow.
4. **bcc exactly.** With one sphere to a cell the four conditions are
   $n_b\cdot U = -i\rho\,(d/2)\cot(\varphi_b/2)$, $\varphi_b = k\cdot b$. The four $n_b$
   sum to zero, so the four cotangents must sum to zero. In a cube plane the $\varphi_b$
   come in opposite pairs and they do, at every wave length. For long waves the sum is
   proportional to $k_xk_yk_z$. On a face diagonal one $\varphi_b$ is zero and the size
   must be zero.
5. **sc exactly.** $U_a = -i\rho\,(d/2)\cot(k_ad/2)$ for each axis. It fails only when a
   component of $k$ is zero: a straight line of touching spheres cannot all grow and
   keep its length.
6. **Two colours.** On sc, bcc and diamond the two colours are plain. For srs, by head
   and not checked: srs is the fullest unfolding of a cell of four spheres each touching
   the other three, and on such an unfolding every closed path uses each contact as often
   one way as the other, so its length is even. fcc has triangles.
7. **Inversion** (*standard*). Turning space inside out through a point sends spheres to
   spheres and keeps touching spheres touching. To first order the sizes then follow an
   even gradient: $\sigma = 2g\cdot x$ with shifts $u = 2(g\cdot x)x - g\,x^2$, which I
   checked by hand to meet the contact condition exactly. *Standard* (Liouville): in
   three dimensions these are the only maps that keep every angle, so an even gradient
   is the only change of size with no change of shape at all.
8. **One over distance on sc.** Each line along $x$ takes up its own change:
   $u_x = -\,\mathrm{asinh}(x/\rho)$ in units of $d$ for $\sigma = -1/R$. Two neighbouring
   lines then differ at far $x$ by $\ln(\rho_B/\rho_A)$ on each side, however far out.
   The figure 0.64334 in K6 is this, worked by hand.
9. **Finite pieces.** On a finite piece of sc, diamond or srs no set of contact forces
   can balance at every sphere (on sc the force is the same all along a straight line and
   the line ends; on diamond and srs it is the same on all of a sphere's contacts and a
   surface sphere has one missing). So any change of sizes can be met. That part of K6
   can hardly fail. Its content is the failure on fcc and bcc and the lines on sc.
10. **The patch estimate of R1(c).** Where the number of spheres along a far length is
    up by $U$ in every direction, a closed circuit of side $L$ fails to close by about
    $T L^3$, with $T$ the second rate of change of $U$ (the tide). One row must end
    where that reaches $d$. By hand, at the Earth's
    surface $T = 1.7\times10^{-23}$ per square metre, so $L$ is about 3 cm for
    $d = 5\times10^{-28}$ m and about 0.1 mm for the Planck length.
11. **The half** (*carried*, Sources 1 and 3). With the same neighbours everywhere the
    number of contacts between two points does not depend on the path. The closing then
    adds a delay that is the same however near the mass the ray passes, and bends
    nothing. What bends the ray is each contact's own delay, up by $U$: half.

## 6. What would have to be true, if the tests hold

For gravity to be a closing of the spacing on a net of hard spheres that all touch:

1. A voxel has no size of its own (*carried*, Sources 2; his to rule).
2. A sphere has six contacts or fewer.
3. With fewer than six, touching does not fix the net's shape, and something else has
   to. Fixed pulls on the contacts do not (*carried*, Sources 5). With exactly six,
   touching fixes every place and leaves each sphere its size and nothing more. A jammed
   uneven packing of smooth spheres has six on average (*standard*, Maxwell's count). No
   such packing is made or tested here: making one is a run and needs his GO.
4. Even so, a net with the same neighbours everywhere bends light by half. The other
   half needs rows that end, at the rate of R1(c), or a packing with no rows.
5. Light and rulers must see the count of contacts and each contact's own delay, and not
   the angles between contacts. Otherwise the change of shape of K5 would show as a speed
   of light that depends on direction, R1(d).

## 7. Where the step leans on his two open questions

- **Has a voxel a size of its own?** The whole step supposes it has not. If he rules
  that the stored waves set the size, sizes cannot follow a profile, this step falls
  away, and the closing near a mass has to come some other way.
- **What did he mean by a preferred curl?** Not used anywhere in this step.

## 8. Limits

- First order in the change of size, except K3 and K4. A change allowed at first order
  can be stopped at second, and one stopped at first order can sometimes be had by a
  buckling that this count does not see.
- Five nets. The rule by number of contacts is read from them, not proved for all nets.
- "Every contact kept" allows no contact to open and no new one to form.
- "Least" in K5 is least by one measure. Where a net has spare freedoms the real shape
  would be chosen by whatever holds the net, which is not in this step.
- Nothing is said about which nets let rows end with every sphere still touching.
- Nothing moves in time. Nothing says the closing is what the net would choose.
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
- same file :68: "the three nets with one sphere to a cell, by head: in units of k_n d^2 over the volume to a sphere the constants are K = 2/3, C44 = (1 + r)/2, C' = (1 + 3r)/4 for the face-centred net"

Sources 5:

- `research/2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md`:51: "length of every contact free, so they cannot be what sets the spacing in the first place."

Sources 6:

- `research/2026-12-23_a-voxel-with-a-core-the-exchange-carries-the-level-only-as-an-input-the-voxel-can-have-no-size-of-its-own-and-a-hand-in-the-contact-is-hidden-or-fades_result.md`:99: "H1 an even exchange drives no turn (bookkeeping): at every sphere of fcc, bcc, sc, diamond and srs the unit vectors along its contacts sum to zero within 1e-12"

Sources 7:

- `research/2026-12-21_spherical-voxel-derivation-program_note.md`:817: "step himself and made it the top priority (typed, 15:22Z and 15:27Z): "So we don't have a"
- same file :818: "chosen lattice, we have a derived lattice from observed material properties." Test note"
