# WORK, blind second reader, parts 3, 4, 5, 6 and the levels of part 1

## 0. Guess, written before any sum, Sun Dec 27 14:17:16 UTC 2026
(what I had read by then: QUESTION.md, the task, ho_net.py, and the headings only of SETTING_SECTIONS.md; no result seen)

Unit g = pull of a seam in Kelvin's foam, "one pair".

* Part 1 levels. For one long wave k, one unit m along k: x = price less steps, d = what the pulls make of the wave.
  Exclude: E = root(x^2 + d^2); share: E = root(x^2 - d^2). Plain pull: d = 4g less a bit k^2. Along the seam: d = c k m/S.
* Part 3. By hand: x = w + D k^2, pull c k, so w >= c^2/(4D), D = (2/3) t l^2. With t = 0.75 g and g l = 0.75 hbar c: about 0.89 g at k = 1.33/l,
  a wave of some 4.7 seams = 2.1 voxels across; far too short for the long-wave sum, so guess 0.6 to 0.9 g on Kelvin for all S, nearly the same for all S.
  Foams without order: guess 0.7 to 1.5 g with the price that fits each corner, clearly more (2 to 5 g) with one price for all, worst on "fell" with the step over the length.
  Steps F times as strong: least weight falls as 1/F, wave grows as F. So never light with steps of the pull's own order: guess NO.
* Part 4. Longest wave of ends that exclude with a plain pull: 4 g at least (some 7,000 J); the cheapest wave 2.4 g at w = 0. Price has to fit
  to m/g = 5e-17 (electron) for exclude + along the seam; to (m/g)^2/8 = 3e-34 for share + plain; W: 7e-12 and 7e-24.
* Part 5. In step: squares add, exclude gets light only if the plain pull is as small as the weight; share with S = 1/2 light at one speed, a bit less, S >= 1 several speeds.
  Quarter of a cycle: pulls add straight, the light wave is not the longest one but one of finite length and of one hand.
* Part 6. price + steps + pairs = level exactly (all levels are of first degree in price, step, pull); nothing counted twice if each seam is split half and half.

## 1. Part 3 on Kelvin's foam (Sun Dec 27 14:21:23 UTC 2026)
* Hand: turn the positron ends by the tie T; then the box matrix [[P-T, D],[D+, P-T]] splits into (P-T)+K and (P-T)-K, K_ij = -i g n_ij.S/S.
  So least weight = - lowest level of (L +- K), L = (steps give back) - T >= 0. An ordinary hermitean sum, no search over w needed.
* Slip 1: first run (p3_kelvin.py) looked for F > 1 only at waves F times longer; p3_kelvin2.py looks at the whole zone: same tops, nothing shorter wins.
* Slip 2: p3_kelvin2.py names wave lengths wrongly (0.1 to 0.4): Kelvin's corners lie on a lattice of their own, so many waves have the same peak
  and it took any of them. Mended in p3_kelvin3.py (shortest wave number among equal peaks).
* (p3_kelvin.py prints "0.59393 = 4/3 g l": in units g x side it is 4/3 x 0.4454 = 0.5939. right)
* Kelvin, least weight at rest at the set steps (F = 1), whole zone: S = 1/2 1.0134 g, S = 1 0.9495 g, S = 3/2 0.7671 g, S = 2 0.7648, S = 3 0.7631, limit of large S (one arrow for all) 0.7604.
  Wave that gives way: 1.54, 1.45, 2.55 sides (3.4, 3.3, 5.7 seams); for S = 1/2 and 1 it is no plain wave any more (share of the even wave 0.44, 0.33).
  F = 3: 0.2914, 0.2901, 0.2901; F = 10: 0.0887 all; 30: 0.0296; 100: 0.00889. = 0.889 g/F by hand, wave 4.71 F seams by hand.
* Proved: least weight never rises with S (S.n/S is the mean of the 2S halves' n.sigma in their even states, so the lowest level of L+-K for S' > S is a mean of S-sums and
  can't lie lower). Holds on every foam, both laws, both prices. The table keeps it.
* Guess was 0.6 to 0.9 and "nearly the same for all S": wrong for S = 1/2 (1.013), short waves decide there. Asymptote 0.889/F guessed right.

## 2. Part 4 (Sun Dec 27 14:27:58 UTC 2026, p4.py, p4.txt)
* Hand: Kelvin, plain pull, one voxel pattern: T = t A, D = g A, so E^2 = (P - t alpha)^2 + (g alpha)^2, alpha = sum over four seams, 4 for the longest wave.
  So 4 g = 7,076 J (4.4e13 GeV) at ANY price; cheapest wave 0.8 P (2.4 g with w = 0). Numbers agree.
* Not foreseen: at a price of nought other waves (alpha = 0) are light, also three patterns at k = 0 that alternate inside a voxel. Looked at in p5.
* exclude + along: E = |w|: electron 4.63e-17 g (1.5e-17 of the price 3 g), W 7.28e-12 g (2.4e-12). Vacuum holds on both sides of the fit.
* share + plain: E^2 = w^2 - 16 g^2, so w = 4 g + m^2/8g: electron 2.68e-34 g = 4.7e-31 J (3.8e-35 of the price 7 g), W 6.6e-24 g = 1.2e-20 J (9.5e-25). One-sided: a hair under it the vacuum runs away.
  Speed 2.291 hbar-c units with the pull that gives the electron hbar c; root 5.25 by hand. For the same speed the plain pull has to be 0.436 g (step 0.75 of it) or 0.313 g (step kept at 0.75 g).
* Slip 3: p5.py ran past the shell's two minutes and went on in the background while p6.py ran, so for about a minute two or three of my programs ran at a time instead of one.
* Sum over one voxel pattern at a price of nought: along 001 the three patterns with alpha = 0 at k = 0 stay near nought (flat to first order). A light thing only if an end costs nothing at all.

## 3. Part 5 (Sun Dec 27 14:34:28 UTC 2026, p5.py, p5.txt, p6b.py)
Kelvin, plain pull u, along-seam pull v (in pairs), step 0.75, M(n) = (u + v n.S/S)T or (u + i v n.S/S)T.
* Hand, long waves: exclude, in step E^2 = x^2 + (4u)^2 + (v c k m/S)^2; a quarter apart E^2 = x^2 + (4u - v c k m/S)^2; share: the same with minus signs behind x^2; x = w + D k^2.
* Exclude, in step: longest wave root(w^2+16u^2): light only if u is as small as the weight. S = 1/2 both states at one speed v c; S = 1: m = 0 stands still.
* Exclude, quarter: lightest is a wave of finite length k0 = 4u S/(v c m), one hand, on a whole shell of directions, cost D k0^2 with w = 0 (u 0.01: 0.00048 g at k 0.067; longest wave 0.04 g).
  With w a little under nought it is nought exactly: u = 0.25: no gap at all for w from about -0.305 to -0.278.
* Share, in step: light at w = 4u, vacuum holds if v^2 < about 2.25u + 3u^2 (S = 1/2; u = 1: up to v near 2). Speeds root(5.25 - v^2 m^2/S^2) at u = 1:
  v = 1: S = 1/2 2.02 (both states); S = 1 2.02 (two states), 2.29 (one); S = 3/2 2.02 and 2.26. One speed for S = 1/2 alone, and nothing of first order ties turning to motion there.
  Under that: u 0.25 v 1: gives way at w = 1.12 (S 1/2), longest wave still costs 0.51 g.
* Share, quarter: gives way first at a finite wave of one hand; u = v = 1: w = 4.373, |k| 1.245 (a wave of 5.0 sides), longest wave then costs 1.77 g, the other hand 3.3 g. Hand: 4u + v^2/(3(0.375+0.5u)) = 4.381.

## 4. Part 6 (Sun Dec 27 14:34:28 UTC 2026, p6.py, p6b.py)
* Slip 4: first run took slopes with too wide a step (1e-5 of the price) for the weight 0.04 g and got a sum of 8.49; with 3e-8 it is 0.040082. By hand exact (Euler).
* By hand: at the longest wave of share + plain, price part (3+w) w/E, steps -3 w/E, pairs -16/E: sum (w^2-16)/E = E.
* Part 3, foams without order, by hand + p3_hand.py: with the step over the seam's length the long-wave stiffness is the same as Kelvin's on EVERY foam, exactly
  (t root(r r') = 0.375 F w lK/l; the four triangles at a corner close, so nothing is left to give way; sum w l nn = room). So least weight -> (8/9) g/F on every foam, S of any size.
  With the step 0.75 of the pull: raw stiffness 1.24 to 1.33 of Kelvin's, 0.89 to 0.97 of it (softest way) after corners give way: least weight x F -> 0.92 to 1.00 g.
* Part 4 on foams: exclude + plain with the price that fits: lowest level 1.95 to 2.36 g, even wave 4.4 to 4.7 g. Share + plain: with a price that fits only the steps, waves stuck at some corners
  give way first (w 4.6 to 6.2 against 4.4 to 4.6 for the even wave). Light only if each corner's price also holds what its own pulls give (by hand: then (h-G) root(room) = 0 and h-G, h+G >= 0).
* Slip 5: the runs of 96 voxels took too long with 14 starts; I stopped p3_foams.py a (my own process) after the first evened foam and went on with fewer starts (4 twists x 2 hands) and S = 1/2, 3/2 only (stage a2).
* Slip 6: my own time limit cut p3_check.py short after three of four cases and left the long run held for some three minutes; let go again 14:52Z.
* Check of the search: random starts agree on 3 foams of 3 but for one, 1.1434 against 1.1398 (so least weights can be some 0.4 in 100 low). Whole matrix with the tie written out changes sign at w +- 1e-5 in all three.
* Part 6, vacuum, one corner of Kelvin's foam, J (g = 1,769 J; price / steps / pairs / sum; the sum equals the levels' sum in each):
  electron (exclude, along, S 1/2) 2,373 / -775 / -3,952 / -2,353, with 0.224 ends of each kind;
  share + plain, each of its 2S+1 states 1,117 / -276 / -1,457 / -617 (0.045 ends of each kind); same with the pull that runs at light's speed (0.436 g) 487 / -121 / -636 / -269;
  share + along at its least weight: S 1/2 8,323 / -2,750 / -8,032 / -2,459; S 1 5,529 / -1,711 / -6,171 / -2,353; S 3/2 10,272 / -4,541 / -8,564 / -2,832;
  exclude + plain, w = 0, one state: 1,093 / -492 / -1,831 / -1,230.
* One end more, at rest: electron 5,307 - 5,307 - 0 = 8.2e-14 J, one bare end. Share + plain with the W's weight: 5.5e11 bare ends of the two kinds together, price 6.8e15 J, steps -2.9e15, pairs -3.9e15,
  left 1.3e-8 J (spread over a wave, not at one corner); with an electron's weight 8.6e16 bare ends, 1.1e21 J.
* p6c.py: one seam alone with every state of its ends written out gives the same lowest level as the sum over the paired levels, S = 0, 1/2, 1, both rules, both pulls, in step and a quarter apart
  (to 1e-8; share S = 1/2 to 3e-8 with five fillings). So the two orders (electron end here, positron end there, and the other way) are two things and nothing is counted twice.
  Careful: "one pair 1,769 J" is the pull for one state m. The tied pair of all 2S+1 states together is pulled root(2S+1) times as hard, and both orders again root 2.
* Slip 7: "96 evened pull same" seed 1 gave S = 1/2 10.3 but S = 3/2 1.52: the sparse solver was set just over -4 g and does not always see a level far under that. So every
  96-voxel number near or over 4 is in doubt; done again below -40 g (stage c), and the numbers under 4 checked by a dense sum at the wave found. 24 voxels: dense for S = 1/2 to 3/2 (up to 700 rows), not touched.
  Stage b stopped by me after 145 of 192 cases; what was still missing for 96 voxels is in stage c for S = 1/2.

## 5. Part 3 on foams without order, final (Sun Dec 27 15:17:35 UTC 2026; sum.txt, p3_foams_*.jsonl, dense.txt)
Least weight at rest in g (1,769 J), steps as set. 24 voxels: 5 foams each; 96: 2 each (S = 1 there one evened foam only).
| price, step | S 1/2 | S 1 | S 3/2 |
|---|---|---|---|
| fits each corner, step over length, 24 | 1.05 to 1.17 | 0.85 to 0.95 | 0.77 to 0.82 |
| same, 96 | 1.12 to 1.15 | 0.92 | 0.80 to 0.83 |
| fits each corner, step 0.75 of the pull, 24 | 1.57 to 1.79 | 1.38 to 1.62 | 1.17 to 1.46 |
| same, 96 | 1.79 to 2.02 | 1.76 | 1.39 to 1.67 |
| one price, step 0.75 of the pull, 24: over the lowest level of the steps / over the longest wave | 2.5 to 6.6 / 3.3 to 13.6 | 2.3 to 6.6 / 3.1 to 13.5 | 2.1 to 6.5 / 2.9 to 13.5 |
| same, 96 | 3.3 to 10.3 / 6.0 to 22.7 | - | 3.2 to 10.3 / 5.9 to 22.7 |
| one price, step over length: over the longest wave | 107 to 8,763 | same | same |
In the last case what is cheapest is an end stuck on the foam's shortest seam (2 to 3 corners), 0.001 to 0.07 g over that; it does not run, so it is no light end.
Wave that gives way: 1.8 to 2.6 sides with the step over the length; 1.2 to 2.3 with 0.75 of the pull, and there it sits on 10 to 50 corners (a spot, grows with the foam: the worst spot decides).
Steps F = 3, 10, 30, 100 (24: 2 foams each; 96: 1 each): weight x F = 0.86-0.89, 0.886-0.888, 0.889, 0.889 (over length, every foam); 0.95-1.04, 0.95-0.99, 0.95-0.99, 0.95-0.99 (0.75 of pull; hand 0.92-1.00).
One price, 0.75 of the pull: over the lowest level of the steps 2.6-5.0 g/F; over the longest wave it GROWS with F (3.6, 9, 27, 88 g for the first foam), as the steps tie the end to a few corners.
Not done: S = 1 at 96 voxels beyond one foam; F > 1 for S = 1 on foams; part 5 on foams without order; F > 1 with one price at 96 for "fell" beyond what p3_foams_c shows.
Accident report: no answer seen. My shell starts in /home/user/audit41/mine; nothing in it was listed or opened.
Sun Dec 27 15:17:39 UTC 2026
