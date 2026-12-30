# WORK, blind second reader "weights": parts 2, 4, 6

## 0. Guesses, before any sum (Sun Dec 27 13:41:28 UTC 2026)
Read so far: QUESTION.md, SETTING_SECTIONS.md, FLIP_RULE_SETTING.md. Nothing else.

Part 2.
- G1 Flip rule, all signs plus, steps alone, own price = what the steps give back: shift exactly nought at any size (even wave stays the lowest wave). Sure by head.
- G2 Rule with a plus between corners: each inner seam gets a quarter, + or - ; 64 ways of arrows; the four triangles can only be two plus two minus, or all alike (8 of 16), since the four must add up to a full number of turns. Shift goes as 1/(number of corners). Shift x corners = 1.2 pairs (range 0.8 to 1.6), some 2,000 J. An upper bound is the cost of a corner that the wave has to avoid, t x 4/1.793 = 1.67.
- G3 With pulls: about the same size, a bit less: 0.6 to 1.3 pairs. The flip rule gives nought only if the pulls round each new corner cancel (triangle rule); with pulls all alike the flip rule itself gives a shift not nought.
- G4 Space growing: 3 H = 6.8e-18 a second, 2.1e-10 a year; times 1.2 pairs/6.5 corners gives some 7e-8 J a year for one electron, some million electron weights a year.
- G5 That is not a fair bill for a foam without order that has odd walls everywhere already: there the level is a number for the bulk (band edge) and does not move if new voxels bring the same share of odd walls. All of it hangs on an old net without odd walls + new voxels not healing. What stays is a fixed price (put into x) and roughness.
Part 4.
- G6 With step = 0.75 pull the level at the moment of a swap moves by some -1 to +1 pair (I guess -0.5 for 2 to 3), for a new voxel by some -4 pairs (more corners with stronger pulls).
- G7 With own price = what steps give back, and the inner step growing without bound, the change goes to nought as 1/step for both, if the rooms of the new corners add up to the old room and the outer triangles are untouched (true for the 2-3 flip and the 1-4 flip of tetrahedra). For the swap the old inner seam has to be let grow, too.
- G8 With a price p times that, p not 1, the change does not go to nought: for p > 1 the whole flicker of the place gets lost (+1 to +2 pairs), for p < 1 it runs to minus without bound.
Part 6.
- G9 At the very moment nothing in, nothing out if the step runs off like 1/length and price = give-back. After that new corners bring some -1.3 pairs each and kind (3 more corners for a voxel, 1 more for a swap): 7,000 J a new voxel given off, the foam's walls pay/take the rest.


## 1. Part 2, steps alone (by hand, then boxes)
By hand. Net without corner 0: answer of the four neighbors to a push. G = level of the net of four ports at its own corner, 0.448220 (in 1/t, = 1.79288/4); neighbors G01=G-1/4, second neighbors G02=G-1/3 (both from H G = 1). Even push: the seam plus the net behind it hand on K_s = 1/(4G) = 0.557761; the three uneven pushes K_t = 2/3 exactly.
Shift x corners = t [4K_s - K_s^2 1'(3 + K_t - A + (K_s-K_t)P)^-1 1], A = i x arrows of the six inner seams.
Result over 64 ways of arrows: 1.2302 (24 ways, all four corners differ: 3,1,-1,-3), 1.3326 (16 ways, all four triangles alike), 1.3775 (24 ways, scores 1,1,-1,-1). Mean 1.3111. Flip rule all plus: 0 (1e-15). Bound: 1.6733 for a corner the wave keeps out of.
Triangles: only 8 of 16 hand-outs of +-90 to the four walls exist: 2 plus 2 minus (6, each with levels 1.2302 or 1.3775 by the signs of the seven-sided walls outside), all alike (2, 1.3326).
Boxes (p2b.py), N x lowest: N = 219, 1003, 2747, 5835, 10651: 1.4166 1.3308 1.2995 1.2832 1.2731 -> 1.23 (slope 1/L). Others alike. OK.
Check of the machine: p2c.py, flicker of the endless net of four ports, x=3, t=.75: -1.29014, sheet says -1.290. OK.
## 2. Part 2 with pulls. Stand-in: free ends that exclude (Bogoliubov 4x4 a corner), for the rule with a plus between corners the quarter phases are put on the six inner seams, on steps and pairs alike (positron sees the opposite phase). True commuting ends are NOT solved.
Slip: p2d.py ran into the 120 s limit of my shell at N=2747 (long LU); I stopped it by its process id after N=1731 and went on with small boxes, which suffice (levels x N settled to 3 digits from N=515).
Pulls all alike, g=1 (N=1731): flip rule 0.814 (both spins; pulls no longer cancel at the new corners); quarter phases: 4.12/4.41 (24 ways), 3.73/5.59 (16), 3.58/6.66 (24), two numbers = two spin states.
Triangle pulls, rooms 1/4 (N=1003): flip rule 0 (exact); 4.42/5.17, 3.86/6.36, 3.53/7.41.
All of them up (electron share .91 to 1 in the plus levels).

## 3. Part 4 by hand
Rules: pull g_ij = A_ij/sqrt(V_i V_j) (A triangle, V room of the corner = tetra), step s_ij = .75 g_ij x f_ij, price x_i = sum_j s_ij sqrt(V_j/V_i), i.e. H_steps = sum s_ij (V_iV_j)^.5 |psi_i/V_i^.5 - psi_j/V_j^.5|^2.
1. Even wave u_i = sqrt(V_i) costs nothing (price = give-back) and makes no pairs (sum of area vectors round a corner = 0).
2. Let the f of the m inner seams run off. The m corners then have one state (times 4) that costs nothing inside, u ~ sqrt(V_i/V), V = sum V_i; the m-1 others cost ~ f. The kept state has step .75 A/sqrt(V V_j), pull A/sqrt(V V_j) to outside, price .75 sum A_out/V: exactly those of ONE corner with room V. The inner pulls drop out of it, since n_ij = -n_ji. So it does not matter how the place is cut: 1 corner, 2, 3 or 4, as long as rooms add up and the outer triangles stay. Both hold for 2->3 and 1->4 of tetrahedra.
3. What is left: the dear states flicker with -(pull)^2/(2 cost) ~ 1/f. If inner pulls grow as f^a: ~ f^(2a-1): needs a < 1/2.
4. Price = p x give-back: the kept state costs (p-1) x (inner steps) ~ f: p > 1 it drops out, its flicker is lost (change > 0, a fixed number if the inner pulls stay), p < 1 it falls without bound and gets filled. So only p = 1 gives nought.
5. For the swap the old seam shrinks to nought as well, so its f runs off, too.

Slip: p4c.py stopped once: I had gone to within 2e-12 of the moment and the program that cuts space into tetrahedra then cut two copies of the same place differently. Now stops 2e-7 away.

## 4. Results, part 2, rest (Sun Dec 27 14:07:37 UTC 2026)
- Pulls, endless net by N -> inf (a + b/N): triangle pulls 3.52/7.42 (24 ways), 3.86/6.36 (16), 4.41/5.17 (24); all alike 3.58/6.67, 3.73/5.59, 4.11/4.41; flip rule 0 and 0.813. Variants of the stand-in (p2h.py): positron with the same quarter 3.3 to 7.6; quarters on the steps only 2.0 to 2.9. So the stand-in moves it by a factor of 2 to 3.
- Money: 3H = 2.15e-10 a year (H = 70, from memory). x 1.311 pairs x 1770 J / 6.5 = 7.7e-8 J a year = 9e5 electron weights a year (steps alone). With pulls 2.1e-7 to 3.0e-7 J, 2.5 to 3.7 million weights.
- Fair? p2f.py: 24 voxels without order, quarter phases on every seam, arrows by lot, even walls all at plus: bottom 0.288 (Voronoi), 0.302 pairs (Laguerre) BEFORE any new voxel (flip rule: 0). New voxel there: change of the bottom x corners 0.24 +- 0.93 (sd) and 0.18 +- 0.83, both signs, -2.2 to 3.8; best of the 64 ways -0.12. p2g.py: share of four-port corners made four, 1/n .. 1: rises straight at first, then settles at 0.524 pairs when all are done.
## 5. Results, part 4
- Kelvin box of 54: -1.3287 (sheet -1.330 endless). Voronoi 159 corners -1.623 a corner, Laguerre 164 corners -1.744, pull unit = A/V of Kelvin's foam with the same room a voxel.
- p4c.py, true moments (one voxel's weight turned until the first seam is gone), step .75 pull: 2->3 -4.02 (-4.89..-3.36, 9 events) and -4.05 (-5.45..-2.84, 9); 3->2 +3.80 (13) and +4.10 (14). Inner steps x1e5: under 1e-4 in all 45.
- p4b.py, 40 swaps by hand each: -4.41, -4.88; inner step x10,100,1000,1e5: -.68 -.058 -.0055 -.00005. New voxel at the middle of a corner's tetrahedron, 40 each: -11.3 (-8.5..-31) and -12.5 (-8.5..-36); -2.6 -.30 -.031 -.0003 (Voronoi).
- p4d.py (six each): price x1.1, 1.5, 2: new voxel ends at +2.75, +1.99, +1.48; swap goes to 0 (place is dead before and after). Price x0.9: runs to minus without bound in both. Price = plain sum of the steps (rooms left out): swap -0.34, new voxel +0.60, not nought. Inner pull as step^.25: goes to 0; ^.5: stays (-5.6, -13.3); ^.75: runs off.
- By hand: a fixed extra price alike at each corner changes nothing either (sum of u_i^2 = 1).
Slip in p4d/p4b: only some of the swaps tried in p4b are ones that a real foam does next; p4c does the real ones.
## 6. Guesses: G1 G2 G4 G5 G7 held. G3 missed (3.5 to 7.4, not 0.6 to 1.3). G6 missed (-4, not -0.5; -11 to -12, not -4). G8 missed for the swap with p > 1 (goes to nought there too), held otherwise.
