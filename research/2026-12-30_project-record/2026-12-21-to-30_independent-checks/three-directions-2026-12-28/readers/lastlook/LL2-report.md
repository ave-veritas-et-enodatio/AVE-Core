# LL2: the ring thrown again with a different program (row D1)

2026-12-28, 12:46 to 13:12 UTC, 22 minutes of runs. My files are in `run3/LL2_work/`: `mkring.py` and `mklat.py` (starts), `chk.py` (check), `shape.py` and `shapeq.py` (modes and shape), logs and nets there and in `s/`. The dice are reader A's `nets.cpp`, unchanged (it already has a loader). No web. No person has checked this.

**In short.** At 128 voxels the skeptic is right, and it has its second leg: 13 of 13 rings came into the foam's own range in reader A's program. But it's an effect of the small size. The dice fatten a ring that's too thin until it's some four voxels wide. At 128 voxels something four wide is the 4x4x4 foam. At 432 voxels two rings stopped there, still six times longer than wide, and a box of 4x4x13 cells grew longer, not rounder. So "The dice do pick" is too strong, and so is "In your favor".

## 1. The ring as a net (my own construction and check)
Corners i, i+p, i+p+q, i+7, with p, q, r the six orders of 1, 2, 4.

| | ring of 128 | Kelvin 4x4x4 |
|---|---|---|
| corners, neighbors a voxel | 6, 14 | 6, 14 |
| walls a voxel | 3 with four sides, 4 with six | the same |
| wish, price on walls (a voxel) | 0, 6.8675 | 0, 6.8675 |
| each seam in two corners, one ring round each wall, no doubles | yes | yes |
| ball round every voxel | 128 of 128 | 128 of 128 |
| b0, b1, b2, b3 (counted modulo 2, 3, 5 and 1,000,003) | 1, 3, 3, 1 | 1, 3, 3, 1 |
| mean way, shortest loop round | 5.04, 3 | 2.49, 4 |
| three ways round (cube = 1, 1, 1) | 0.54, 0.54, 3.83 | 1.00, 1.00, 1.00 |

It's exact and not only b1: the ring is Kelvin's foam on the points (x, y, z), with points put together when x + 2y + 4z is the same modulo N. So it's the same closed space (three directions, each wrapped), and swaps can't change that. 15 and 16 voxels pass, 14 fails.

"Three ways round" is my measure of shape: the three shortest independent loops of the evenest layout of the net, scaled to volume 1. Long/short is 1 for a cube, 7.0 for the ring of 128, 23.7 for the ring of 432. Width below is the shortest one in cube roots of a voxel.

## 2. The runs
Well e = 0.002 at 6 corners a voxel (softer than the 0.005 of the author's and the skeptic's runs), no price on a corner. g = 1 throughout. All 594 saved-state checks passed. The largest number of neighbors ever seen was 18, so none is on its way to the ball.

**128 voxels**

| start | b | seeds | rounds | first way at or under 2.5 | what then |
|---|---|---|---|---|---|
| ring | 0 | 1 to 4 | 300,000 | 17,000 / 18,000 / 23,000 / 41,000 | three went on to branching threads (way over 3 from 174,000 / 102,000 / 47,000), one stayed (2.29) |
| ring | 0 | 11 to 16 | 100,000 | 14,500 to 50,000 | all six stayed, way 2.34 to 2.49 |
| foam | 0 | 1 to 3 | 300,000 | from the start | one went to branching threads (from 188,000), two stayed |
| foam | 0 | 21 to 26 | 100,000 | from the start | all six stayed, way 2.34 to 2.40 |
| ring | 0.2 | 31 to 33 | 600,000 | 420,000 / 262,000 / 252,000 | stayed, way 2.34 to 2.48 at the end |
| foam | 0.2 | 41 | 240,000 | from the start | stayed, 2.35 |

- Late half of the 100,000-round runs: long/short 1.84 on average for rings (1.13 to 2.67), 1.63 for foams (1.07 to 2.33). Width 4.05 and 4.13. Wish 1.25 and 1.24, walls 8.2 and 8.2, corners 6.42 and 6.42. The same state within the scatter, with rings a little longer still.
- The weakest of the 13: ring seed 33 at b = 0.2 ends at way 2.48, long/short 1.94, where the one foam at that setting never went over 2.41 and 1.6. It came close and may not be all the way there. The other twelve are inside the foam's range.
- The foam doesn't keep its own cube either. It wanders between 1.0 and 2.4.
- Slowest modes: ring at the start 0.024 0.024 0.094 0.094 0.204 0.204. Kelvin six times 0.310. End net of ring seed 4: 0.328 0.343 0.357 0.374 0.404 0.422, so three pairs alike, with long/short 1.11.

**416 and 432 voxels**

| start | b | seed | rounds | long/short on the way | way | width, late |
|---|---|---|---|---|---|---|
| ring | 0.2 | 71 | 720,000 | 23.7, 11.6 (40,000), 8.7 (200,000), 6.5 (360,000), then 6.4 to 7.1 | 15.9 to 5.5 | 3.9 |
| ring | 0.2 | 72 | 712,000 | 23.7, 12.3, 8.9, 5.7 (360,000), then 5.6 to 6.8 | 15.9 to 5.9 | 4.1 |
| box 4x4x13 | 0.2 | 81 | 320,000 | 3.25, 3.5, 3.4, 4.6: **longer** | to 4.60 | 4.2 |
| box 4x4x13 | 0.2 | 82 | 640,000 | 3.25, 3.3, 3.9, 4.8, 4.3 to 5.4: **longer** | to 4.81 | 4.1 |
| foam 6x6x6 | 0.2 | 73 | 360,000 | 1.0, 1.11 to 1.37 | 3.36 to 3.41 | 6.9 |
| ring | 0 | 61, 62 | 120,000 | 23.7 to 5 to 7 | 5.2 at best, then up | branching from 100,000 / 105,000 |
| foam 6x6x6 | 0 | 91, 92 | 120,000 | | 3.4 to 11.2 and 9.8 | branching from 24,000 / 28,000 |

"Branching" means the price on walls stays over 8.8 (unbranched rings and foams 7.4 to 8.2, threads 15 to 19). At b = 0.2 it stayed at 4.7 to 5.3 for all starts. So near by, all of them are the same foam.

## 3. Does it get there at 432, or is it stuck?
Neither. It thickens fast while it's three voxels wide, then slower, and stops near four. For the last 360,000 rounds neither ring got shorter. It isn't frozen, because at the same setting the boxes changed shape in the same time, away from the cube. Rings (from above) and boxes (from below) come near each other at long/short 5 to 6.5. The skeptic's three rings (4.5 to 6.9 after up to 620,000 rounds) fit this. His end nets p1 and p2 have modes in steps of 1, 4, 9, the mark of one smooth long ring.
*Sure that the rings stop near there on this scale: 85 percent. That a box four wide grows longer: 80 percent (two seeds, one setting).*

## 4. What the dice prefer
- 128 voxels: the ring goes to the foam's range, not straight to threads or the ball. With the wish alone it then leaves for branching threads, as the foam does. *Sure: 97 percent.*
- 432 voxels, wish alone: the ring starts branching before it's round (two of two). It never became the foam.
- 432 voxels, b = 0.2: the dice dislike a ring three wide, and that's all we can show. Nothing shows a pull to three equal ways round. The skeptic's reason ("few of the ways to wrap a net are long and thin") doesn't fit, because then the boxes should round up. *Sure: 80 percent.*
- His sentence "the laid-out foam is a resting place of its own that other wrapped nets go to" holds for 128 voxels only.

**The one sentence for D1:** "In two programs a thin ring fattens until it's some four voxels wide: at 128 voxels that's your small foam (21 of 21 rings), but at 432 two rings stopped there, six times longer than wide, and a 4x4x13 box grew longer (g = 1, b = 0.2)."

## What must change in CHECK.md (each new text is shorter, counted by program)
1. **D1.** Now: "*The dice do pick:* thrown with your program, all eight rings of 128 voxels grew into your laid-out foam, five of them with the wish alone. (Three rings of 432 grew wider and were still long after 200,000 to 620,000 rounds.)"
   New: "*The dice only fatten it.* In two programs all 21 rings of 128 voxels became your small foam, some four voxels wide. At 432 they stop near that width, six times as long (g = 1, b = 0.2), and a 4x4x13 box grew longer." *Sure that a change is needed: 95 percent.*
2. **In short.** Now: "*In your favor:* the dice leave a long thin thread of the same price for your foam (D1)."
   New: "*At 128 voxels* the dice turn a thin thread of the same price into your foam (D1)." *Sure: 92 percent.*
3. **What we did not do.** Now: "Whether a long thin ring of thousands of voxels turns into the foam we don't know."
   New: "Rings of 432 voxels were still long after 710,000 rounds. We threw none larger." *Sure: 90 percent.*

**Holds:** "The price alone doesn't pick a layout", the ring's 14 neighbors, and "the same to the last digit (exact)". The price ties after throwing, too: at b = 0.2 long rings, boxes and the cube have the same wish and walls within the scatter.

## Limits
One firmness (g = 1), two prices, one well. Two rings and two boxes at 416 to 432 voxels with b = 0.2, one cube. The cube's drift from 1.11 to 1.37 is one seed and proves nothing, since it can only go up from 1. A stop over 360,000 rounds isn't a stop for good. The 21 rings are 8 of the skeptic's and 13 of mine. I didn't rerun his.
