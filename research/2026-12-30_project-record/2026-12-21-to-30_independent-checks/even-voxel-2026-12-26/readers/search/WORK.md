# WORK: the search for the lowest pattern of wall signs (second reader, part 2 of the sheet)

Started 2026-12-26 18:20Z. Own code only. Nothing stepped in time.

## 0. My guess, written before the first sum (18:22Z)

Words: S = sum of the singular values of q. Level = 2nE - S, so the lowest pattern has the biggest S.
Cost of a pattern = S(all right) - S(pattern), positive if the pattern lies higher.

By hand first:
- The sum of the SQUARES of the singular values is the same for all signs (E^2 + sum t^2 (r^2+1) per state).
  So S is biggest where the singular values are as equal as can be. The first thing that sees the signs is a
  seam (three steps round it).
- For large E: S = 2nE + sum k^2/(2E) - Tr(h k^2)/(2E^2) + ..., h = -r T, k^2 = -B^2. Round a seam
  Tr(T B^2) = 2*2*(n1.n2+n2.n3+n3.n1)*t1t2t3 per seam = about -6 (equilateral), so a RIGHT seam gains
  about +3 r/E^2 and a wrong one loses it: about 6 r/E^2 = 0.03/r in units of a pair's strength.
  The same sign comes out of the spread of the squares: 48 E r (r^2 + 1/2) per seam, right seams spread less.
- On Kelvin's foam every seam is square + six-sided + six-sided. So ALL seams wrong is possible
  exactly: all squares minus. That is the same as "all walls minus" (body-centre and corner voxels
  change sign). So all-wrong is the all-right table with r -> -r in the steps, and E left alone.
- At r -> 0 (then E -> 0 too) all-right and all-wrong become equal, because S sees only E*r.
  There the odd part goes and the four-step rings decide. Those I cannot guess.
Guess: at r = 0.85 all-right wins, clearly, on every foam, by a few hundredths of a step per wrong seam;
adds up roughly but not exactly (neighbors in a wrong line share the cost, so per-seam cost falls when they are dense).
Shortest closed line = round one square wall (4 seams), on foams without order round a three-sided wall (3).
All wrong should be the best rival or near it. Where I expect trouble: small r (0.3), where E = 4.2 is no longer large
against the pairs (root of the mean square about 3.7); I give it 1 in 4 that some other pattern wins at r = 0.3, 1 in 20 at 0.85.

## 1. What I read and where the sheet is unclear (nothing below was changed to suit a result)

- Read: `src/QUESTION.md`, `src/sections/9PL.md`. Not read: the test note, any repository, any other folder.
- Sheet against 9PL. Same: the tied pair (two halves, one on each side, half-turned about the wall's line, not cancelling), the rule
  "even number of halves on a voxel" (9PL: "holds whole units only"), the price of 14 steps on Kelvin's foam.
  Different: (a) 9PL puts in "steps as strong as pairs", that is r = 1; the sheet has r = 0.850. (b) 9PL needs a ring current that takes the pairs
  along and holds a seam in step; the sheet has none. So in 9PL a wrong seam costs because of the rings' hold; here only the ends
  can make it cost anything. (c) 9PL does not write down the one-particle table, so I could not check it there. One thing checks:
  9PL says that with the sign turned over "two light electrons come out at 6 steps". With all walls minus, my table has its light
  electrons at E = 6 r, at two places. So 9PL's "turned over" = all seams wrong here.
- The sheet does not say that n_w has length one. I took it so. In foams without order it is the line from voxel to voxel (square on the wall).
- "whole sheets of walls turned over round the box change none" is true of the SEAMS. In a finite box the LEVEL does change. At wave number
  nought it changes a lot (0.10 a voxel in a box of 54, 0.029 in 128, 0.011 in 250, all in favor of the sheet, r = 0.85). Whoever uses
  a plain periodic box finds a "pattern" below all right that is only this. I use quarter wave numbers, where a sheet
  changes nothing on Kelvin's foam and 0.001 to 0.002 a voxel on foams without order.
- "Lowest dip" is clear: there is one dip only, close to the top of the steps' table.
- All seams can be made wrong on ANY foam: turn all walls over, (-1)^3 = -1.

## 2. By hand (proved)

1. h = [[A,B],[-B,-A]] has levels +-(singular values of A+B); vacuum = 2nE - sum. (Checked: filled levels of h to 1e-8.)
2. Sum of squares of the singular values = 2n(E^2) + 4 sum_w t_w^2 (r^2+1), for every pattern. Hence (Cauchy) S <= 2n sqrt(E^2 + 2 sum t^2 (r^2+1)/n).
   So on Kelvin's foam no pattern whatever can lie lower than all right by more than, a voxel (walls alike / by area):
   r=0.3: 0.080/0.085; 0.5: 0.108/0.156; 0.7: 0.289/0.373; 0.85: 0.452/0.563; 1.0: 0.622/0.759; 1.2: 0.850/1.022.
3. S is convex in the signs (norm of something linear), so sign -> sign of slope never lowers S.
4. At a corner four seams meet and each of its six walls is in two of them: the product of the four is +1, so wrong seams make closed lines.
   The shortest is the rim of the smallest wall: 4 seams (square) on Kelvin's foam, 3 on foams without order.
5. For a large price, third order: a wrong seam costs 4 (cos a + cos b + cos c) t1 t2 t3 r/E^2 (angles of the triangle of three voxels), always > 0
   because cosines of a triangle add up to more than 1. On Kelvin's foam 5.95 r/E^2. (Checked at E = 50, 100, 200: ratio to the table 0.89, 0.945, 0.972 for a six-sided ring.)
   At E = 14 r this is only half of the true cost, so it is a reason, not a proof, there.

## 3. Programs (all: python3, numpy, scipy; one thread)

foam.py nets and tables; voro.py foams without order (power diagram through a hull in four dimensions; checked: voxels - walls + seams - corners = 0 exactly,
walls of every voxel close to 1e-14, no wall dropped, down to 1e-7 of the mean area); repeats.py every pattern of 1, 2, 3 voxels, also with a
flux that needs a doubled cell (all 8 classes); full4.py every pattern of 4 voxels; small.py climbs from chance in cells of 3, 4 voxels with all fluxes;
big.py price, slope, climbing, annealing; t0..t13, bets.py, lines.py the single questions. Outputs out_*.txt.
Run: `python3 repeats.py 2 0.25,0.3,0.5,0.7,0.85,1.0,1.2 0,1 6` ; `python3 small.py 4 0.25,0.3,0.4,0.5,0.85 0 400 4 120` ; `python3 full4.py 0.85 0 560` ;
`python3 t2.py 0,1,2,3 0.85 0,1 10 4 400` ; `python3 t4.py` ; `python3 t9.py 0,1,2,3,4,5,6` ; `python3 bets.py` ; `python3 lines.py` ; `python3 t12.py`.
In repeats.py the mesh is coarse and all right itself comes out at -0.003 (n=1,2) to -0.03 (n=3): compare with that line, not with nought.
Annealing here is a noisy version of the slope rule (few walls at a time, noise turned down), not detailed-balance; good for finding, not for weights.

## 4. Results (cost = S(all right) - S(pattern); positive = lies higher; unit: the strength of a pair over a mean wall)

Kelvin's foam, E = 14 r, infinite foam (mesh error of the regular ones below 0.0005; a ring in a box of 250 voxels: square 0.0001, six-sided 0.003 too high):

| r | level/voxel all right | square ring (4 seams) | six-sided ring (6) | 1/6 wrong* | 1/3 wrong** | all wrong |
|---|---|---|---|---|---|---|
| 0.3 | -2.9914 | 0.233 | 0.353 | 0.065 | 0.058 | 0.515 |
| 0.5 | -2.2015 | 0.290 | 0.394 | 0.112 | 0.176 | 0.553 |
| 0.7 | -1.7352 | 0.306 | 0.395 | 0.126 | 0.206 | 0.515 |
| 0.85 | -1.4947 | 0.305 | 0.386 | 0.127 | 0.208 | 0.476 |
| 1.0 | -1.3111 | 0.300 | 0.372 | 0.124 | 0.202 | 0.439 |
| 1.2 | -1.1252 | 0.289 | 0.353 | 0.118 | 0.191 | 0.393 |
| by area 0.3 | -3.4327 | 0.144 | 0.571 | 0.066 | 0.097 | 0.458 |
| by area 0.5 | -2.5158 | 0.195 | 0.535 | 0.093 | 0.164 | 0.519 |
| by area 0.7 | -1.9785 | 0.209 | 0.512 | 0.099 | 0.180 | 0.495 |
| by area 0.85 | -1.7023 | 0.209 | 0.493 | 0.099 | 0.179 | 0.462 |
| by area 1.0 | -1.4921 | 0.205 | 0.473 | 0.096 | 0.173 | 0.429 |
| by area 1.2 | -1.2796 | 0.197 | 0.447 | 0.091 | 0.163 | 0.387 |
(rings: cost of the one ring; the last three: cost a voxel.) *squares facing one axis minus in every second layer. **all squares facing one axis minus.
0.849 in place of 0.850 changes the by-area numbers by less than 0.0005.

- One wrong seam alone cannot be. Per seam, r = 0.85, walls alike: square ring 0.076, six-sided ring 0.064, a long straight line 0.102
  (cube axis, 4 seams a unit length, 0.408 a length) to 0.119 (body diagonal, 3 seams a period, box of 12 a layer), 1/6 share 0.063, 1/3 share 0.052, all wrong 0.040.
- It adds up only for rings far apart (to 0.00004). Rings that touch pull: square and six-sided walls side by side 0.610 against 0.691;
  turned-over discs cost by their rim, 0.10 a seam, not by their area. The more crowded the cheaper a seam, by a factor 2 to 2.5, never below nought for r >= 0.3.
- Small repeats: all patterns of 1 and 2 voxels (all fluxes, 7 values of r, both kinds of wall); of 3 voxels (1,572,864 at each of r = 0.3, 0.85, walls alike, all fluxes);
  of 4 voxels, 4,194,304 a shape at r = 0.3, 0.85, walls alike, without flux (see out_n4full*); 4 voxels with flux by 200 to 1,500 climbs at each r. All right is lowest in all of them from r = 0.3 on.
- Larger boxes of 54 and 128 voxels (r = 0.25 to 1.2 alike, 0.25 to 0.85 by area): climbs from chance end on all right in at least 4 of 16 (54, r = 0.85) and 4 of 5 (128, r = 0.85, walls alike), 1 of 5 by area; the rest in traps up to 0.07 a voxel higher at r = 0.85. None lower.
- **Another pattern wins below r = 0.251 +- 0.001 (walls alike)**: all squares facing one axis minus, 1/3 of all seams wrong. At r = 0.2 it lies 0.080 a voxel lower, at 0.1 0.314.
  By area below r = 0.184 +- 0.001: six-sided walls of one direction minus, 1/2 of the seams wrong. Found again from chance in cells of 4 and 8 voxels, nothing better near the crossing.
- For large r (E = 14 r) the cost falls as 1/r and stays positive (0.61/r for all wrong, 0.34/r for 1/3; looked at up to r = 100).
- The price matters: at r = 0.85 and E below about 2 r the 1/3 pattern lies lower; at E = 14 r it is far from that.

Foams without order (5 at r = 0.85: 60 and 250 chance, 100 and 200 weighted, 125 relaxed; 64 relaxed and 80 weighted more at small r):
- r = 0.85, walls alike: price E/r = 15.50, 15.24, 15.64, 15.43, 14.60; cheapest single wall 0.131, 0.144, 0.129, 0.126, 0.183 (all three-sided); mean over all walls 0.052 to 0.061 a seam (250 voxels: 0.058 from twelve walls).
  By area: 0.070 to 0.072 a seam on average (60, 100, 125) but NO lower limit: a wall of nearly no area costs nearly nothing (1e-5 and less). Turning the smallest 7 of 100 walls
  makes 13 to 14 of 100 seams wrong for 0.001 to 0.005 a voxel. It is never a gain, but by area there is no gap.
- Climbs and annealing from chance (r = 0.85 on all five; 0.5, 0.7, 1.0, 1.2 on 60 and 100): with walls alike many end on all right, on every foam, and none below it.
  BY AREA THE SEARCH FROM CHANCE IS WEAK: on 60 and 125 voxels it finds all right again, on 100, 200 and 250 at r = 0.85 it stops 0.011 to 0.013 a voxel above it (1.5 of 100 seams wrong, left-over traps).
  So there I also annealed from all right at four warmths (out_t15.txt): it comes back to all right or stops higher, never lower.
- No single wall and no pair of walls with a common seam pays: foam of 60, r = 0.42, 0.45, 0.5, 0.85, all 461 and 2,406, exact (out_t14.txt). Single walls by the slope's estimate, the lowest twelve exactly: all foams, r >= 0.5.
- Named patterns (walls of 3 sides, 3 or 4, 6 and more, odd, smallest ones, far pairs along one axis, all) all cost, r = 0.3 to 1.2 (out_t6.txt).
- **At r = 0.3 with walls alike all right is NOT the lowest** on six of seven foams: turning over a few walls of 3, 4 or 5 sides gains 0.0001 to 0.0056 a voxel (0.0076 the best by annealing, 60 voxels, 8 of 100 seams wrong).
  A single wall pays below r = 0.408, 0.357, 0.311, 0.311, 0.354, 0.271, 0.361 (foams 60, 100, 125, 200, 250, 64, 80; +-0.003). By area below 0.25 to 0.31, and then only at tiny walls, gain 1e-5 a voxel.
  It is not an effect of the low price there (13.3 r in place of 15.4 r): at 14.3 r and 15.4 r the gain is still 0.004 and 0.003.

## 5. Weakest places
- Foams without order, walls by area: chance starts get stuck; and there is no gap, since tiny walls cost nothing.
- Patterns of 4 voxels "in full": first all at four wave numbers, then the lowest 60,000 on a mesh of 12 to 27; not every pattern on the fine mesh. The winner sat at place 1 to 1,719 of the first list, so the cut (0.17 to 0.28 a voxel) is far off. All seven shapes, walls alike, no flux.
- Nothing here is a proof that all right is lowest at r = 0.85. Proved is only the ceiling of 0.452 a voxel.
- At r = 0.3 on foams without order I did not find the true lowest pattern, only ones that lie below all right.

## 6. My guess against the outcome
Right: all right wins at 0.85; small r is where it breaks. Wrong: I had bet on "all wrong" as best rival; it is the dearest a voxel (cheapest a seam). The rival is one axis of squares. My "a few hundredths a seam" is right for crowded seams, a lone line costs 0.10 to 0.12.
