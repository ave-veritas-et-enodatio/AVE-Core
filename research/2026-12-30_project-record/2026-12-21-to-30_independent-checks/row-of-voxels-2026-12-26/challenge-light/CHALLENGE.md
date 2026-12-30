# Trying to refute the check of 9PJ, scope "light"

Own code: net.py (own Voronoi reader; only the POINTS come from te_common), c1 to c11 with .out files here. Copy rerun: rerun/c2_copy.py. Checked 2026-12-26, 08:05Z to 08:25Z.

## What decides the count (new, closes L10 and most of L7)
Table D = E - T(q) - i p sigma.S(q). T(q) is hermitian, the pair part anti-hermitian on every net. Then the k-th smallest singular value of D is at least the
k-th smallest eigenvalue of its hermitian part (Fan and Hoffman): level_k(q) >= E - lambda_k(T(q)).
So the second doublet lies at least E - lambda_2(T) up: 10.7 to 12.9 steps at rest on the ten foams (Q2082 asks 1), and at least 4.16 steps over 1,500 other waves a foam. Exactly one, on any foam whose step table has one
top level. No violation in 30,000 cases. First level over |q| at least 4.03 at all these waves: no second zero.

## ANSWER
Count, Wilson form, 2.07, 14, 194 J: all reproduced. Three corrections.
1. The price is NOT the largest eigenvalue of the step table on foams without order. It is the real part of the top eigenvalue of steps and pairs together, 0.08 to 0.17 steps lower (alike), 0.004 to 0.022 (area). The answer's price would leave 15 to 32 J (alike).
2. "First-order equation impossible on any net" holds for a LIGHT end, cost counted from the vacuum. Half-turned steps alone give a term odd in the wave at any price above 6.43 steps on Kelvin.
3. The hand condition is stated in 9CR of the living document.

## L1
Holds. Q2082 as quoted says "of equal strength", but neither ledger nor section 3 does. Own rows with both halves loose: rms step over pair 1.40 (2->3) to 1.308 (9->10), exactly solved row 1.414.
Narrower: that ratio is for moves weak against the row. A pair of 194 J takes a raw move of 474 J, the row's gap is 265 J. So 3,500 to 3,610 J is no better founded than 2,710.
88 GeV: 14/16 of 100 GeV, walls alike; 93 by area. Foams with walls alike lose the one light end between t = p/10 and p/20 (offset 0.6 to 4 t); by area it holds to p/100.

## L2
All 20 offsets reproduced. But 9CR says: "The foam may have no hand", misses "up to 0.007 of a step", "averages out as one over the root of the number of voxels", "Measured is under 1.2e-19 eV". Test note 4 cites it. So it is not unstated on the branch, only missing in the 9PJ result.
rms by size, 8 to 198 foams each. Alike: 6.1e-3 (16), 4.8e-3 (64), 3.1e-3 (216), 2.1e-3 (512), 1.5e-3 (1000), 9.6e-4 (2000), 4.1e-4 (4000). Area: 2.1, 3.2, 2.7, 1.9, 2.6, 2.2, 1.7 e-4: NO clear fall up to 4000. The checker's fall to 1.0e-4 came from three foams.
Over an electron's own size (2e48 voxels) the alike law leaves 3e-26 steps, 7e-11 of its weight. Exact cure: see NEW2.

## L3
Pauli's abstract speaks of a "relativistically invariant" wave equation; the note leaves that out. Plain steps with plain pairs: level^2 = E(E - 2T) on EVERY net since a table commutes with itself; light at twice the top of T (28; 29.3 to 31.6), whole at 251 waves on five foams.
Published too: symmetric vacua with half units that do not exclude, on nets full of triangles (cond-mat/0608129).
Narrower: (a) 9CU says right after its sentence "That is a look at patterns and no proof". (b) such ends are light only at the edge of break-up: price above 28 by 6e-33 steps. The two-wall kind is whole at every price only for an exact square; an extra -0.01 breaks it up from 13.9 to 14.1. (c) none of them comes from this row's hardware.

## L4
Without exclusion the SAME table always lies lower: 20,000 random tables, five foams, no exception. But the note compares at the light price (14), where that rival has no whole vacuum (it needs 16.07). Against left-right patterns at 14 the claim holds: -1.3126 against -1.1087 (best of 150).

## L5
Levels are sqrt2 x those of the pair table. By area zero at rest by closed surfaces; next 0.014 to 0.76; and on each of ten foams levels of 0.000 to 0.008 at other waves. By Nielsen and Ninomiya there can never be exactly one. Kelvin: 1+7+8+2 = 18, checked by hand.

## L6
Reproduced: 2,671 to 2,754 and 3,052 to 3,199 J. But the range is scatter of 16-voxel boxes: 512 voxels give 2,744 +- 5 (alike) and 3,136 +- 16 J (area).

## L7 to L9
L7: holds; largest offset in 198 foams 0.0205, under 0.05. Result section 9 does say "Found twice". L8: g-2 = -4 a m/v^2 = -0.431 m by hand; 9CR states the same shrinking for its own table. 11 % is a field effect (root of the field), not weight. L9: least 2.3806; the 461 J beside it is right.

## LI-C1 to C5, SE-C5
LI-C1: the lean on exclusion is printed in the same table row. LI-C2: holds. LI-C3: right for neutral alike ends without arrows and for half-turned pairs, wrong as "lightness itself". LI-C4: Q2088 shows that one step for both is not enough; lone weights alike are put in and section 7 says so.
LI-C5: magnet 2 can be had without exclusion (0.017 1.96 2.09 3.92 4.18), so the magnet alone does not tie it; the first-order equation does.
SE-C5: at 14 the left-right vacua are whole, 2.3 (cell patterns) or 1.2 to 1.7 steps above break-up, so no other phase. Each at its OWN light price: median -1.63 against -1.31, lower without exclusion; the highest one -1.26.

## NEXT, WAYS, NEW
NEXT 2 is known (9CR) and too lax: published limit for a hand-like constant on electrons 7e-15 GeV (arXiv 1404.2723) = 6e-27 steps, so 1e-2 must cancel to some 1e-24.
WAYS: closed: plain pairs, two-wall moves, unlike steps (4.3e-2 x weight in steps), negative prices (= steps of the other sign: 7, 8, 2 at once), price nought (theorem), other waves (floor above), neutral ends (published). Open: the row's ratio when moves beat its gap; a hand of a real, moving foam.
NEW1: each foam had its own price. Scatter 1.5 steps over root of voxels. In a still foam an electron at 370 km/s is thrown off about every 0.5 s (by hand, golden rule), as 9CR has for its table (0.2 s). The 9PJ result does not carry that over.
NEW2: with walls by area and an end's price equal to its own voxel's steps added up, the level at rest is nought exactly on every foam: each step row adds up to the price, and a closed surface cancels the pairs. Numbers: 0.000000 on three foams. With walls alike 0.08 to 0.17 is left.

Sources: https://ui.adsabs.harvard.edu/abs/1940PhRv...58..716P/abstract , https://arxiv.org/abs/cond-mat/0608129 , https://arxiv.org/abs/1404.2723v2 (abstract pages only, through a page reader).
Not checked: contact rule on bent rows, seams, six orders, search patterns on foams, the 0.05 to 0.18 on foams without order.
