# WORK.md - reader 'click1'

## 0. Guess, written before any machine sum
Time: Sat Dec 26 22:44:01 UTC 2026

(hand thinking only so far; no program has been run)

Notation: u_n = turn by 120 deg about n in 2T. T = u_n in an irrep. A crossing at a corner: M_n = T + r T^-1 (even->odd), its adjoint odd->even.
P_n = M_n^+ M_n = 1 + r^2 + r(T^2+T^-2).

Irreps. one-turn sort: 1, 1', 1'' (T = 1, w, w^2), 3. two-turn sort: 2 (eigenvalues of T: e^{+-i60}), 2', 2'' (2 times w or w^2, eigenvalues e^{i60 or -i60} and -1).
P_n:  1: (1+r)^2 ; 1',1'': 1-r+r^2 ; 3: 1-r+r^2+3r|n><n| ; 2: 1-r+r^2 ; 2',2'': 1+r/2+r^2 -+ (3/2) r n.sigma.

Order 1/x (pair made and taken back on same seam): E = -(2/x) Sum_seams <P_i P_j>. Per corner
 1: -(4/x)(1+r)^4.  1',1'',2: -(4/x)(1-r+r^2)^2.  2',2'': -(4/x)[(1+r/2+r^2)^2 + O(r^2)]; linear n.sigma terms cancel as sum n = 0.
So first order in r: gain of the best one-turn sort over the best two-turn sort = (4/x)(4r - r) = 12 r/x per corner.

Order 1/x^3 at r=0: a sequence seam a, seam b, seam a, seam b at one corner has the thing-factor (q_b^-1 q_a)^2 = -1 for the two-turn sort, +1 for the one-turn sort. All else equal.
 pair,pair,unpair,unpair: 12 norm x 12 ordered seam pairs /(16x^3) = 9/x^3; pair,hop,hop,unpair: -(4/3)t^2 *12/(8x^3) = -2t^2/x^3 (straight seams, a.b=-1/3).
 Difference E(one-turn) - E(two-turn) = 2*(9 - 2t^2)/x^3 = (18 - 4t^2)/x^3 per corner (nets with no rings of 3 or 4 or less).
GUESS A1: level at r* = (18-4t^2)/(12 x^2) = (9-2t^2)/(6x^2). The penalty and the gain are both per corner, so mixed patterns are degenerate with the pure ones to this order.
 t=.75,x=6: r*~0.036; x=3: ~0.15 (outside the reach of the formula).
Rings of three: one-turn sort earns -2t/x^2 per ring, the two-turn sort gets phase +-i one way and -+i the other way round -> nothing at this order.
 So on K5 (10 triangles) commuting gets -4t/x^2 per corner extra: guess that on K5 the one-turn sort may already be lower at r=0 for x=6.
GUESS A2: 4-corner piece: r* ~ 0.05-0.15 at x=3, 0.03-0.04 at x=6. K5: r* smaller or none. Mixed patterns: nearly degenerate near r*, may win by a hair somewhere; guess no big window.
GUESS A3: r = rho e^{i theta}: only cos(theta), cos(theta+-120) matter. slope of the advantage is (8 sqrt3 rho/x) cos(theta+30deg) for theta folded in 0..60: zero at theta=60 or 180.
 r<0: 1',1'' and 2 have same strength 1+|r|+r^2; level at order 1/x; two-turn sort keeps its lead for all r<0.
GUESS B: time-reversal-symmetric operator on spin 1/2 = real quaternion = strength x turn. s = sqrt(1-r+r^2), tan(phi'/2) = sqrt3 (1-r)/(1+r).
 scalar part of u_b^-1 u_a : w = r/(1-r+r^2); exclusion lead over commuting ends of same strength is (1-w^2)(18-4t^2)/x^3 > 0 for r<1, nought at r=1. So energy rises mainly by loss of strength 8r/x per corner; competing vacuum never lower before r=1 (costly, no short rings); on light four-corner piece guess same.
 Exclusion no longer exact: exchange factor is not -1 but a quaternion.

## 1. First checks (Sat Dec 26 22:46:58 UTC 2026)
- kern.cpp + lib.py: exact pieces, ends x things x frozen seam signs (ring products). Moves commute between corners; all signs come from the things.
- test1.py: two-turn sort r=0 on the four-corner piece (doubled ring cut out of the diamond net, straight seams): lowest -6.287511 = free ends in frozen pattern u=+-1 with factor i on every seam (my own second route). OK.
- test2.py: star with one inner corner: (E1-E2)x^3 -> 17.898, 15.689, 9.037 at x=40 for t=0,.75,1.5; hand 18-4t^2 = 18, 15.75, 9. OK.
- slip: first ctypes call had one pointer too few (crash), mended.

- slip (Sat Dec 26 22:53:02 UTC 2026): I listed background output with a wildcard over the shared task folder, and a preview of other, older tasks' files was printed (start/end lines of an earlier audit of research notes). It held nothing on this question; I did not open the saved file. From here on I read only my own files by exact name.

## 2. Hand results checked by small sums (Sat Dec 26 23:07:43 UTC 2026)
- Energy per corner without rings of 3 or 4: two-turn r=0: -4/x+(7-4t^2)/x^3 (diamond net band sum: 4.739 at x=40,t=.75, hand 4.75). one-turn 1, r=0: -4/x+(25-8t^2)/x^3.
- swap of two ends at any angle: scalar part -1+6w^2-4w^3, w=r/(1-r+r^2) (fits my numbers at all r tried: hand fit, checked at 8 values).
- neighbour coupling between sorts from a tree of two inner corners (<=3 pairs, exact through x^-5): J0 = E11+E22-2E12 = -53.8/x^5 (t=0), -38.3/x^5 (t=.75) (extrapolated). Hand part from r: +13.5 r^2/x. At r*: total -23 and -15 /x^5: pure patterns favoured on nets without short rings.
- ring rule by hand: a ring with an ODD number of two-turn corners has product +-i one way, -+i back: earns nothing. Even number: earns. So on K5 triangles T,T,T and T,S,S earn, S,S,S and T,T,S do not. New guess (before the K5 sums): on K5 mixed patterns with 3 or 4 S corners may be lowest.

## 3. Numbers so far (Sat Dec 26 23:21:33 UTC 2026), t=.75
- four-corner piece '22' (doubled ring): x=3 level at r=0.0915 (one-turn '1' against two-turn 2',2'' alternating); x=6 level at r=0.032 (hand 0.0365). Mixed patterns there lie 0.1-0.3 (x=3) and 0.1 (x=6) per corner higher (doubled seams: a two-ring with one corner of each sort has product +-i and earns nothing).
- five-corner whole foam (five equal points on a sphere in four dimensions, straight seams: n_j=-n_i exactly in the turned-along frame): r=0: x=3 one-turn -1.10037, two-turn -1.24285 (direct sum and free ends agree); k=1..4 two-turn corners: -1.0532,-1.0851,-1.1265,-1.2075. x=6: one-turn -.65532, two-turn -.65257: one-turn lower already at r=0.
- B on '22': files o_b22.txt.

## 4. More results (Sat Dec 26 23:36:54 UTC 2026), t=.75
- nets without short rings, order x^-5 at the level point (mixeff.py: 8-corner diamond cell, all 254 mixed patterns): every mixed pattern costs energy; one odd corner costs 25/x^5 (t=.75), 40/x^5 (t=0). (J0 from tree sums, the r^2/x and r/x^3 parts by hand.)
- tree estimate of the level (star_r.py): x=3: 0.16-0.22, x=6: 0.037-0.039, x=12: 0.0092; hand 0.146, 0.0365, 0.0091.
- K5 straight frames, r=0: sorts cross at x=5.755. K5 spin carried along the great circles of the sphere: cross at x~2.48; at x=3 one-turn -1.2852, two-turn -1.2213; x=6 -.7530, -.6504. So the answer on K5 hangs on the choice of the spin carrying (rings of three).
- B on '22' x=6: commuting rival of same strength lower from r~0.54 on (tight sums, o_b22fine.txt), by at most 0.0016 per corner; x=3: half unit lower for all r<1.

## 5. Closing table (Sun Dec 27 00:01:02 UTC 2026), t=.75
A levels: four-corner doubled ring x=3 r=0.0915, x=6 r=0.032; other four-corner piece (triple+single seams) x=3 r~0.055; K5 straight x=3 r=0.0597 (one-turn -1.32565, two-turn 2'/2'' mix -1.32498, one odd corner -1.31531 at r=.06), x=6: r=-0.036 (one-turn 1' against 2), i.e. one-turn lower for every r>=0. K5 spin carried on the sphere: one-turn lower for all r>=0 at x=3 and 6 (r=0 crossing at x~2.48).
Mixed: never lowest in anything summed. K5 at the crossings: one odd corner is .010 (x=3,r=.06), .004 (x=5.75,r=0), .02 (sphere, x=2.5) per corner above.
 My second guess (mixed lowest on K5 with 3-4 two-turn corners) was WRONG.
A3 four-corner x=3: r=-.05: 1' -1.41465, 2 -1.72059; r=-.1: -1.54082, -1.88545; r=-.3: -2.19471, -2.72136. r=.1 e^{i60}: same numbers as r=-.1; r=.1 e^{i120}: same as r=+.1.
B: K5 straight x=3: half unit below the commuting rival at every r tried up to .5 (and see o_b5d2.txt).
Left undone: K5 second pair choice for r>0 beyond r=0; sectors with product -1 on K5 for r>0 (they lie .012 higher at r=0) not summed for the two-turn sort; charged sectors not summed; K5 patterns with 2 odd corners at r=.06 not finished (stopped).
Guesses that failed: four-corner B at x=6 (rival wins from r~.54), K5 mixed.
