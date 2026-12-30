# Own verdict on every frozen test — written BEFORE opening the saved scripts, saved outputs or the RESULT file

Item: "A spin on each sphere, in two readings" (key spin-on-sphere).
Frozen file read in full: `research/2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_prereg.md`.
Earlier prereg notes read for definitions only (the sign rule, the star of four, the sea rules of the
ring-sign step, the net, rings and cells): the-sign-that-gives-exclusion, ring-signs-other-than-rest,
one-angle-on-each-sphere, small-cluster-exact-levels (star of four section), wave-and-charge-count (M0-M6, K2).

All numbers below come from my own code in `/home/user/audit/run2/spin-on-sphere/own/`
(net built from the textbook coordinates of the srs net, Wyckoff 8a of I4_132; nothing imported from the repository).

## My construction

- Net: 4 spheres per body-centred repeat at (1,1,1),(3,7,5),(7,5,3),(5,3,7)/8 of the cube side, contact length
  d = cube side * sqrt(2)/4. Closed blocks of L^3 body-centred repeats, L = 4, 5: 256 / 500 spheres, 384 / 750 contacts,
  384 / 750 ten-rings (all ten-cycles of the infinite net, 6 kinds), 256 / 500 cells (triples of rings whose contacts
  cancel in pairs), 6 kinds of contact. These are the counts the frozen notes quote. Both hands of the net were built.
- Reading A: operator = power of i x whole-number powers of the X_c x a Pauli string, multiplied exactly
  (class `Op` in own/readA.py; unit-tested against dense matrices on 4 spins, 6000 comparisons, 0 mismatches).
- Reading B: 8x8 matrix H(k) = -t sum over contacts [cos(phi/2) + i sin(phi/2) n.sigma] e^{ik.delta}, t = d = 1.

## Ambiguities in the frozen text and the reading I took

1. **"Exchange test"** is not defined in this prereg. I took the Levin-Wen identity of the small-cluster prereg:
   t_il t_ki t_ij = theta t_ij t_ki t_il at sphere i, checked for all six orderings of the three contacts of every sphere.
2. **A4 "ordered product of the three ring variables of every cell"**: sense and start of each ring are not stated.
   I took each ring started at one of the cell's two poles and traversed so that the shared chains cancel
   (P1 P2^-1, P2 P3^-1, P3 P1^-1). I also checked that the spin parts alone multiply to + identity whatever the senses.
3. **A5 "the ten levels of the sign rule"**: which marking is not stated. I used both the cyclic marking and the
   "earlier contact is in the later one's set" marking; they give the same ten levels to 1e-15.
4. **A6 "three sheets"**: I took any three closed ring sets that are independent modulo cells (GF(2) algebra:
   closed sets have dimension 258 / 502, cells span 255 / 499, quotient 3), and I tested all seven non-zero combinations.
5. **A1**: the frozen text does not say which assignment of axes. I enumerated all assignments of an axis to each of the
   six kinds of contact: exactly 6 are proper (one way of pairing the kinds, 3! labellings). All six were run.
6. **B5, the important one.** This prereg's method says "if ON THE GRID the highest n-th level is above the lowest
   (n+1)-th by more than 1e-6 t, the sea has a surface", and then says "the rules are those frozen for the ring-sign step".
   The ring-sign prereg adds that "the highest n-th and lowest (n+1)-th levels are sought the same way" (by local search).
   B5 itself says "the filled levels are NOWHERE above the empty ones". I took B5 as written: nowhere, with the top of
   the filled level and the bottom of the empty level refined off the grid. This matters: see B5 below. A grid-only
   reading gives a different (and physically wrong) answer at half filling for 28 angles.
7. **"400 directions with a local search for the least"**: I used 400 Fibonacci-sphere directions and a Nelder-Mead
   search over direction from the 5 least. "The twenty grid points where it is least": Nelder-Mead from each.
8. **Grid**: k = (i b1 + j b2 + l b3)/24, i,j,l = 0..23, in the reciprocal cell of the body-centred repeat (13,824 points).
9. **Sign of phi / hand of the net**: my net is one hand; the other hand at phi has the levels of mine at -phi
   (checked, 4e-15). Angles below are for MY hand; the saved scripts' net may show the same things at -phi.

## Reading A

| test | my verdict | numbers |
|---|---|---|
| A1 | PASS | 6 proper assignments exist; each puts every axis on exactly 2 of the 6 kinds; the three contacts of each of the 256 / 500 spheres carry three different axes; an axis is attached to the contact, so it is the same at both ends (this last clause is true by construction). The pairing is geometric: a contact along (±1,±1,0) gets one axis, along (0,±1,±1) another, along (±1,0,±1) the third. |
| A2 | PASS | 256 block: 73,536 pairs of hops, 768 share a sphere: all 768 anticommute, all 72,768 others commute, 0 violations. 500 block: 280,875 pairs, 1,500 sharing, 0 violations. Both hands, all 6 assignments. |
| A3 | PASS | ring-ring: 73,536 / 280,875 pairs, 0 non-commuting. ring-hop: 147,456 / 562,500 pairs, 0 non-commuting. Ring variable independent of start point (0 of 384x9 / 750x9 differ). Exchange test: -1 for all 1,536 / 3,000 (sphere, ordering) cases. |
| A4 | PASS | 256 / 500 cells: product exactly the identity (phase 0, all X powers 0, no Pauli left); spin parts alone also + identity. |
| A5 | PASS | sign-rule ten levels: 0.998267449985 (x2), 0.999996000016, 1.0, 1.001731550013 (x2), 2.0, 2.000001000002 (x2), 2.000003999984. 160 levels with spins = these x16, max difference 8.0e-15 (limit 1e-12), for all 6 axis orders. Against the plain (no sign) levels the difference is 1.0e-3, so the comparison is able to fail. I also built V = prod S_c^{E_c} as a matrix: V H_sign V^-1 - H_A = 0 exactly and the frozen hop relation holds hop by hop. |
| A6 | PASS (plus) | spin parts of the ring variables multiply to + identity over each of the 3 independent sheets and over all 7 non-zero combinations, on both blocks, both hands, all 6 assignments (168 products, none minus). Sign unchanged when 20 random cells are added to a sheet. |

Remarks made before seeing the result.

- The pencil map of the frozen method (V X_c V^-1 = X_c S_c times signs of earlier contacts sharing a sphere) is
  correct; I re-derived it by hand and confirmed it by matrices on the star.
- A2, A3 (rings and exchange) and A4 are not independent tests once A1 holds: with three different axes at every sphere,
  two contact spin terms anticommute exactly when they share a sphere (standard, any three-valent net), a ring product
  then commutes with every contact term, the exchange sign is (-1)^3, and the cell product cancels chain by chain.
  They are identities of this class of model; they test the bookkeeping, not the net. A5 is likewise forced by the map V.
  A1 (a proper assignment exists that repeats with the net) and A6 (the sign over wrapping sheets) are the tests that
  could have come out otherwise; the frozen note itself says it did not know A6.

## Reading B

| test | my verdict | numbers |
|---|---|---|
| B1 | PASS | phi = 0: max difference from the four plain levels each twice, over 13,824 grid points: 5.3e-15 t (limit 1e-10). |
| B2 | PASS | 8 self-reverse wave vectors x 240 angles: largest splitting inside a pair 4.9e-15 t (limit 1e-10). |
| B3 | PASS | 20 random k, 4 angles (37, -64.5, 120, 180 deg): third of a turn about [111] 4.4e-15; quarter turns about x, y, z 4.9e-15 / 5.3e-15 / 5.8e-15 (limit 1e-10). Same on the other hand. |
| B4 | PASS | all 240 angles: mean level 1.0e-17 t; mean square / 3t^2 - 1 = 2.2e-16 (limit 1e-10). |
| B5 | **FAIL** | see below |
| B6 | not reached (B5 fails) | for information only, see below |
| B7 | not reached (B5 fails) | for information only, see below |

B1, B2, B4 are true by construction for any hop of this form (unit 2x2 turn at each contact, three contacts per sphere,
reversal in time kept); B3 is true for any hop built from n.sigma on a net with these turns. They check the code.

### B5 in detail

Fillings n = 1, 2, 3, 5, 6, 7: a surface at every one of the 240 angles, already on the grid (grid values are true
level values, so a positive grid overlap is a rigorous lower bound). Least overlap of the highest n-th over the lowest
(n+1)-th: n = 1 and 7: 0.449925 t (phi = -70.5); n = 2 and 6: 0.107471 t (phi = 180); n = 3 and 5: 0.874467 t (phi = -70.5).

Filling n = 4 (half): on the grid, 211 of 240 angles show a surface (least positive overlap 8.7e-4 t at -70.5).
The other 29 angles, phi = 88.5 ... 130.5 on my hand, show NO overlap on the 24-point grid (grid overlap from
-2.2e-7 t down to -0.084 t), and the least difference on the grid is large (up to 0.156 t). **The grid is misleading here.**
Local search from the twenty grid points of least difference finds, at every one of the 29 angles, points where the
4th and 5th levels meet (difference about 1e-14 t). They lie on the threefold lines, near (x,x,x) 2pi/a with x = 0.315 ... 0.333
and their images; I find up to 16 distinct ones, half at level +e0 and half at -e0:

| phi | e0 / t | true overlap 2 e0 / t |
|---|---|---|
| 88.5 | 0.0564673 | 0.1129 |
| 90.0 | 0.0488544 | 0.0977 |
| 99.0 | 0.0143633 | 0.0287 |
| 108.0 | 0.0002855 | 0.00057 |
| 109.5 | 1.09e-7 | 2.2e-7 |
| 111.0 | 0.0003082 | 0.00062 |
| 120.0 | 0.0145206 | 0.0290 |
| 130.5 | 0.0567696 | 0.1135 |

So at 28 of the 29 angles the 4th level reaches +e0 and the 5th comes down to -e0: the filled levels ARE above the
empty ones, by 5.7e-4 t to 0.113 t, far above the 1e-6 t threshold. I confirmed this by plain evaluation of the levels
at the two wave vectors (no optimiser involved) and, at 90 deg, by uniform grids of 48 and 72 a side, which show the
overlap directly (+0.065 t, +0.061 t) where the 24 grid shows -0.049 t. These seas have a surface (small pockets round
meeting points at two different levels). B5 fails there.

At the one remaining angle, phi = 109.5 (0.029 deg from arccos(-1/3) = 109.4712, where the 4th and 5th levels meet at
zero on extended sets), the overlap is 2.2e-7 t, under the threshold, and the two levels meet; but the meeting points
are not isolated by the frozen rule: least difference / radius = 0.0012 t d/hbar on the test spheres, against the
required 0.02. B5 fails there too.

**B5: FAIL at every angle and filling.** Summary line that follows from the frozen rules:
"A TWO-STATE UNIT THAT TURNS AT EACH CONTACT DOES NOT LEAVE ONLY POINTS AT THE TOP OF A FILLED SEA".

Warning recorded before step 3: a script that decides "surface" on the 24-point grid alone and then runs the point tests
would report, for about 27 angles at half filling, isolated two-level meeting points with straight lines and would then
fail only B7 — that is the SECOND frozen summary line ("leaves only points ... but not two-part waves at one speed"),
and it would be wrong, because those points sit at two different levels. Equally, a script that reads the grid's
least difference without the local search would report a "gap" of up to 0.156 t at half filling that does not exist.
Either would be a discrepancy to look for.

### B6, B7 for information (not reached)

At the meeting points of the 28 angles: two levels meet at each (never three or four). Difference at radius 0.02 over
difference at 0.01: within 1.9 ... 2.1 at 24 angles; outside at 106.5, 108, 111, 112.5 (1.75 ... 2.28) and far outside
at 109.5 (0.29 ... 15.2). Speeds |E - E0| / radius over directions and both levels: from 0.03 ... 0.35 up to 1.63 t d/hbar,
i.e. largest / smallest between 4.7 and about 55, against the allowed 1.01. B7 would fail everywhere.

### Other things I computed that the result may quote

- Special wave vectors, my hand, examples: phi = 30: Gamma -2.897777 (x2), 0.233875 (x2), 1.331951 (x4);
  P: -2.307007, -1.491947 (x3), 1.491947 (x3), 2.307007. phi = 180: Gamma -2.828427 (x2), 0 (x2), 1.414214 (x4).
  Threefold levels at P and fourfold at Gamma and H for phi != 0: three- and four-level meetings exist, but not at the
  top of any filled sea.
- Lone unit's lowest level on the grid: -2.9997 at phi = 1.5 (Gamma, twofold) ... between about -2.74 and -3.0 over the list.
- Mirror image: levels of the other hand at phi = levels of mine at -phi (4e-15).
- The frozen "Mine" argument that the turn must be about the contact's own line (one number phi): I checked it by hand
  from the 222 symmetry of a contact; it is right as a statement about nearest-neighbour, time-reversal-keeping hops.
