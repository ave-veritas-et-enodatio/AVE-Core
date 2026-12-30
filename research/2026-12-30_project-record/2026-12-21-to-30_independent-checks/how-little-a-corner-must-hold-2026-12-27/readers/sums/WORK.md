# WORK, blind second reader, sums (question 157w)
Started Sun Dec 27 20:27:43 UTC 2026. Read only QUESTION.md and FLIP_RULE_SETTING.md (src). Nothing else opened.

## GUESS, before any sum (Sun Dec 27 20:27:43 UTC 2026)
- Part 1, one seam: vacuum x-sqrt(x^2+4K), one more end x-t, so gap sqrt(x^2+4K)-t, best at price nought: 2 sqrt(K)-0.75 = 1.25, 2.08, 2.71. Kelvin voxel closed on itself (6 corners): guess 1.0, 1.9, 2.6. Never light; more kinds make it worse.
- Part 2: minus between corners lies lowest, by about 0.01 a corner at price 3, 0.03 at price 1. Level at price 3 about -1.05 (flip rule -1.33). Lone electron, dear ends: x-4t+6/x (minus), +10/x (plus). At price 3 left over about 1.5, does not go to nought.
- Part 3: (D) lies lower than (C) everywhere. Five corners: by 0.10 (C about -1.66). Kelvin closed: by 0.08. Endless Kelvin and WP by 0.04 to 0.06.
- Best axes in (C): electron and positron axes not all alike; gain from axes about 0.02.

## Programs
nets.py (nets, one-body level), ed.py + ed2.c (exact small nets, own LOCG solver, any way to count), axes.py (gradient over painted axes), nl.py/nlce.py/p2.py (connected pieces), wp2.py (Weaire-Phelan corners), lone.py (one more electron by pieces), p1.py (one seat for all).
## Checks
Five corners flip rule -1.76515 (known -1.7652). Kelvin endless -1.33026 at 8^3 (known -1.33035), all signs alike is best. WP all signs minus -1.31423 (known -1.3145; my seam directions are a best fit of four even directions to the straight seams). Many-body solver with minus signs = one-body level to 1e-13 on five corners, all four choices of positron sign and quarter; axes make no difference to (D) (-1.765147 with random axes).
## Part 3, five corners (20:36Z). MY GUESS WAS WRONG
(C) best -1.909 (seven random starts of the axes: -1.9015 .. -1.9090; all up -1.868), (D) -1.7652. (C) LIES LOWER by 0.144 a corner. Same best seam signs, positron like electron sign, no quarter. Other choices: quarter: C -1.305 / D -1.323. other positron sign: C -1.190 / D -1.252. Best axes: electron and positron axis along one line at each corner (e.p=+-1).
## Part 3, Kelvin closed on itself, 6 corners (octahedron net, 12 seams, 128 sets of seam signs, 14 kinds), all axes up
zeta 1 quarter False orbits [1, 2, 6, 12, 12, 24, 4, 6, 24, 8, 12, 12, 4, 1]
  orbit 2 D -1.35791 C all up -1.30566 its 17 45 [1, 1, 1, 1, 1, 1, -1, -1, 1, -1, -1, 1]
  orbit 6 D -1.34725 C all up -1.24322 its 10 71 [1, 1, 1, 1, 1, 1, 1, 1, 1, -1, -1, 1]
  orbit 12 D -1.33824 C all up -1.29537 its 11 99 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, -1]
  orbit 12 D -1.32555 C all up -1.33188 its 9 121 [1, 1, 1, 1, 1, 1, 1, -1, 1, 1, 1, -1]
  orbit 24 D -1.29471 C all up -1.24738 its 9 144 [1, 1, 1, 1, 1, 1, 1, -1, 1, 1, -1, -1]
  orbit 4 D -1.27203 C all up -1.3417 its 10 171 [1, 1, 1, 1, 1, -1, 1, -1, 1, 1, -1, 1]
  orbit 6 D -1.26219 C all up -1.20013 its 11 200 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, -1, -1]
  orbit 24 D -1.22917 C all up -1.21579 its 9 223 [1, 1, 1, 1, 1, 1, 1, -1, 1, 1, -1, 1]
  orbit 8 D -1.21061 C all up -1.21482 its 10 249 [1, 1, 1, 1, 1, -1, 1, -1, 1, 1, 1, -1]
  orbit 12 D -1.15213 C all up -1.10868 its 11 278 [1, 1, 1, 1, 1, 1, 1, -1, -1, 1, -1, -1]
  orbit 12 D -1.14105 C all up -1.09096 its 10 303 [1, 1, 1, 1, 1, 1, 1, 1, 1, -1, -1, -1]
  orbit 4 D -1.10513 C all up -1.09533 its 10 329 [1, 1, 1, 1, 1, -1, 1, -1, -1, 1, -1, -1]
  orbit 1 D -0.97216 C all up -0.95674 its 9 360 [1, 1, 1, 1, 1, 1, 1, 1, -1, -1, -1, -1]
## Hand work: one seat for all, one seam (K kinds)
Vacuum: nothing, or an electron on one corner and its positron on the other; the pull joins "nothing" to one even mixture of the 4K pair states with strength 2 sqrt K. Hops are barred (other corner taken). Level x - sqrt(x^2+4K). One more end: x - t. Cost sqrt(x^2+4K) - t, least at price nought: 2 sqrt K - t = 1.25, 2.08, 2.71. Exact.
## Hand work: lone electron, (B), dear ends (price x)
A seam's pair flicker is worth 4/(2x). The electron's corner is taken, so four seams lose it: +8/x. (Flip rule: only the same-way-up quarter is lost, +2/x.) Then the electron can go out with the positron of a pair next door and leave that pair's electron: with a minus this gives at rest -2/x (sum of n is nought at the middle corner, minus the way back). Flip rule: 2/x-2/x = 0. (B) with minus: x-4t+6/x. (B) with plus: x-4t+10/x. So a cost of 6/x or 10/x is left, on every net with sum n = 0, whatever the box.
## Part 3, Kelvin closed on itself (primitive translations: 6 corners, octahedron net), best axes
Truncated to 6 ends all 14 kinds of signs x positron sign x quarter (t6.out), then in full (t8.out): (C) best -1.3705 and still creeping down by about 0.001 a step (signs: the kind of 4 sets whose (D) is -1.272); (C) on (D)'s own best signs -1.3412; (D) best -1.43471. HERE (D) LIES LOWER by about 0.063. Other choices do not help (C): quarter best -1.261 vs -1.302 cut at 6 ends; other positron sign -1.19.
## Part 2, sums over pieces, (B) (p2_*.out). Partial sums swing, see below
Best axes on endless Kelvin, sums to 3 seams (cnl.out): six starts, all fall to -1.2413..-1.2414: each corner's axis along its own fourfold line (all four seams at the same angle to it, 45 deg), electron and positron axis on one line. All up: -1.2270. Flip rule, same pieces: -1.25622.
## Part 1, Kelvin 6 corners (p1.out). Best way: plain (no quarter), positron like electron, minus: vacuum lowest.
 One more end costs, at price nought: K=1 2.07 (minus) / 1.44 (plus) ; K=2 3.00/2.62; K=3 3.73/3.42 (same seam signs as the vacuum's best).
 If the one more end may have its own seam signs: 1.24 / 1.43. If price could be below nought: smaller still.
SLIP: first run of lone.py with a plain Lanczos search missed twofold levels (diamond, 6 seams, lone_d6_faulty.out, overlap 0.26). Replaced by a block search grown from all bare one-electron states; then overlap 0.86 and smooth.
Lone electron by pieces, Kelvin, price 3, sums to 1..5 seams: flip rule .649 .267 .160 .103 .071 (goes to 0, known exactly); (B) minus 2.422 1.313 1.883 1.513 1.748; (B) plus 2.422 2.321 2.637 2.387 2.582.
Lone electron, box-free (Kelvin 5 seams / diamond 6 seams, repeated means and Wynn): price 3: (B) minus 1.656 / 1.615, (B) plus 2.497 / 2.495, flip rule 0.04 and falling (exact 0). Price 2: minus 1.03, plus 1.97. Price 1.4: minus 0.64-0.78, plus 1.7-2.2 (not settled). Price 30: minus 27.2056, plus 27.342 = x-4t+6/x, +10/x as by hand, to order t/x^2.
(B) level, Kelvin endless, 6 seams, Wynn: price 3 minus -0.944, plus -0.926; 2: -1.144, -1.119; 1.4: -1.294, -1.266; 1: -1.41, -1.376. Diamond: 3: -0.931, -0.928; 2: -1.123, -1.1205; 1.4: -1.269, -1.267; 1: -1.381, -1.379.
## Hand work: lone electron with one seat for K kinds, dear ends: four seams lose all 4K pair states: x-4t+(8K-2)/x (minus), (8K+2)/x (plus). K=1,2,3: 6/x, 14/x, 22/x. Grows with the number of kinds.
## Hand work: lone electron in (C), dear ends: blocking +2/x as in the flip rule, but going out with a neighbour pair's positron counts plus: +2/x in place of -2/x. So x-4t+4/x: (C) leaves 4/x on the lone electron too (uniform state). The flip rule: exactly 0 left.
One seam: (C) with the axis along the seam falls into two halves that never talk, no sign ever shows, so (C) = (D) there exactly.
SLIP: an older queue of mine was not stopped at 21:14, so from 21:15 to 21:34 two of my programs ran side by side (the 5-seam run of (C) beside others). Found at 21:35; its 43 finished pieces are kept (cnl5_5_part.out), matched by the flip-rule level of the same piece.
## Part 3, endless
Kelvin, 1..4 seams: (C) -1.29822 -1.23874 -1.24144 then -1.24245 (squares +) or -1.24361 (squares -); (D) -1.29822 -1.24746 -1.25622 -1.31375 (squares +), 5 seams -1.30204, 6 seams -1.32711, exact -1.33035.
WP (wpC.out): (C) to 2, 3 seams with best axes -1.2361, -1.2387 (all up -1.2294); (D) -1.2473, -1.2561, 4: -1.2547, 5: -1.3164, exact here -1.3142. Five-rings alone: (D) -0.0614 a corner with sign minus (+0.0626 with plus); (C) only -0.0216, with sign PLUS (+0.0218 with minus); with a quarter both nought. So (C) about -1.26.
In (C) a ring of four or five is worth a third of what it is in (D), or less.
## Part 2 on WP, to 5 seams (p2_wp5.out): price 3 minus about -0.94, plus about -0.93; price 2 minus -1.14, plus -1.12..-1.13. Minus lowest, by about 0.01. Rough (rings come in only at the last step).
## Last results
(C) endless Kelvin to 5 seams: -1.29822 -1.23874 -1.24144 -1.24245 -1.24128 (squares +); squares -, 4 seams: -1.24361. Settled near -1.243(2). (D) by the same pieces -1.302 at 5, -1.327 at 6, exact -1.3303.
Lone electron in (C), endless Kelvin, sums to 1,2,3 seams, uniform state: price 3: 0.772 1.535 1.592; price 2: .176 1.272 1.124; price 30: 27.1396 (by hand 27+4/30). Flip rule, same pieces: .649 .267 .160 (to 0).
Five corners: (C) gap to one more electron 1.88, (D) 3.37.
Check of the many-body program against plain Kronecker matrices on three corners: (C), (D), (B-), (B+), no and one extra electron: agree to 1e-13 (chk.out).
Kelvin 6 corners full (C): axes stopped at -1.37053, slope still 0.002: true best maybe 0.002 to 0.005 lower.
Not done: endless WP for (C) beyond 3 seams + five-rings; 5 seams of (C) with squares minus; B on 12 corners; A with two or three kinds on 8 corners; long patterns of (C).
