# Step 8 of the hardware map: what keeps space laid out in three directions, if nothing stands behind the parts? RESULT

2026-12-28, 10:26 to 11:12 UTC, thread "Document the key vacuum framings". Paper, reading, sums with dice on small nets. NOT CHECKED YET.
Whose pick: CLAUDE'S OWN (this thread's), not Grant's and not the coordinator's. It falls under Grant's goal of 04:00 UTC, and it bears on question 4 that waits for Grant ("May voxels be all the space there is, with nothing behind them?", framing 42). No try spent, no lane, not one of the plan's two simulations. Questions, marks and expectations were written before the reading and the sums (`questions.md`, 10:26 UTC).
Leans on Planck's constant (put in) and on Grant's working assumption that only the whole vacuum has a state, no voxel has one of its own (one weight for the whole net).

## In short
1. **NOBODY GETS THREE DIRECTIONS FOR FREE.** On every kind of hardware on the map they're put in, or set by hand. "Comes out" stands nowhere.
2. **OUR VOXELS WITH NOTHING BEHIND THEM: four at each corner isn't enough.** Every corner is three-dimensional, and yet a net whose neighbors swap for free crumples into a ball in which any two voxels are 2 to 3 walls apart, and hardly more as the net grows (2.2 for 128 voxels, 3.2 for 5,488). Seen here with dice, and in print since the 1990s.
3. **IT CAN BE HELD, BY HAND.** If each voxel wants some 14 neighbors, the net stays laid out in three directions (3.1 to 3.25 by count, falling toward 3 as the net grows) WHILE NEIGHBORS KEEP SWAPPING. I hadn't expected that. With the wish alone it lasts a while and then runs out into threads, the later the firmer the wish. If crooked walls cost something as well it lasts longer: none of eight nets of 128 voxels let go in 600,000 rounds at the firmer settings. Two of four nets of 432 voxels did within 300,000, at the weaker ones. THAT IT HOLDS FOR GOOD ISN'T SHOWN.
4. **OR BY A RULE IN TIME.** In print equal blocks in layers of time grow into a large three-dimensional universe, with Einstein's count put in and "three plus one" already in each block. One shared clock isn't needed for that, only a rule in time that nothing splits off (shown with two directions of space and time).
5. **LIGHT'S OWN NOISE PULLS THE WRONG WAY.** It amounts to 580,000 to 600,000 J for each corner, whatever the net (at 1e-31 m), and a net of threads can do with three corners a voxel where a flat foam has six. (In the dice above a soft well keeps the corners near six a voxel, in threads too. Then the noise is the same and there's no pull. The pull is on the number of corners.) So by itself it would pull a foam apart into threads, and 1.6 to 1.8 million J a voxel would come free. Whatever keeps the layout has to outweigh that.
6. **FOR QUESTION 4: Claude would still say yes, but the yes isn't free.** It costs our voxels one or two more numbers by hand, or a rule in time.
7. **A 14th LINE FOR THE SPEC is suggested, not ruled:** space has three directions, from 5e-20 m (light) and 5e-5 m (gravity) up to the horizon, and it's flat to a few parts in a thousand. The 91 boxes, the tracker and the score of 36 stay as they are until Grant says.

## How it was done
A foam with three voxels at each seam and four at each corner is, by who touches whom, a net of tetrahedra: point = voxel, line = wall, triangle = seam, tetrahedron = corner. Swapping neighbors is the 2-3 and 3-2 move, a new voxel at a corner the 1-4 move. `scripts/nets.c` throws dice on such nets (Metropolis). Start: Kelvin's foam wrapped round in three directions, 14 neighbors and 6 corners a voxel, 128 to 8,192 voxels. Nothing in the program knows of a place or a length.
A net gets the weight exp(-S), S = g x sum over voxels of (neighbors - 14)^2 + b x sum over walls of (sides - 5.10)^2, and a soft well that keeps the corners near six a voxel. One "round" is one try for each corner. "Directions" = how fast the average number of walls between two voxels grows with the number of voxels: with three directions it doubles when there are 8 times as many.
Own tests, all passed: every seam in two corners, every voxel's surface a ball, Euler's count nought at the start and at the end of each run. With voxels that come and go the known jump sits between rewards 3.5 and 4, in print near 3.8 (hep-lat/9807026). Settled values from a flat and from a crumpled start agree.

## What the dice say (all numbers in `scripts/nets_out.txt`)
| What we ask of the voxels | Walls between two voxels on average, 432 / 2,000 / 3,456 voxels | What it is |
|---|---|---|
| Stand still in Kelvin's foam | 3.73 / 6.24 / 7.49 | 3 directions |
| Swap for free | 2.63 / 3.00 / 3.13 | a ball. "Directions" 7 to 13 and climbing. Single voxels gather up to 222 neighbors |
| Swap, crooked walls cost something (b = 0.4) | 3.13 / 4.4 / 5.0 | 4.0 to 4.4 directions. From b = 1 up not one swap in 3,000 rounds |
| Swap, each voxel wants 14 neighbors (g = 1) | 3.44 / 5.56 / 6.62, and 8.75 at 8,192 | 3.24, 3.13, 3.14, 3.09 from size to size. One try in 110 is a swap |
| Both (g = 0.1 to 0.5, b = 0.4 to 0.1) | 3.29 to 3.36 / 5.28 to 5.45 / 6.28 to 6.51 | 3.08 to 3.26 directions. One try in 90 to 230 is a swap |
| Threads (what a weak wish ends in) | 7 to 10 / not run to the end | neither a ball nor a space. With the wish alone they never folded back |

HOW LONG IT LASTS. Wish alone, 128 voxels, six throws each: g = 0.2: 4,500 to 7,700 rounds; 0.3: 6,700 to 14,800; 0.5: 15,700 to 139,500; 0.7: 124,100 to over 300,000 (three of six still there). Both together: g = 0.1 with b = 0.1: 9,100 to 26,200; b = 0.2: 55,700 to 149,800; b = 0.3 and 0.4: none of four let go in 600,000 (g = 0.3 the same). With 432 voxels: g = 0.3, b = 0.2 let go after 127,800; 0.1, 0.3 after 295,600; 0.1, 0.4 and 0.3, 0.4 still there at 300,000.
AND BACK. With both, threads folded back into a laid-out net once in ten runs of 128 voxels, and never in three runs of 432 (1,000,000 rounds each). With the price on crooked walls alone they fold back fast, but into the net with 4 directions. SO WHICH STATE WINS IN THE VERY LONG RUN ISN'T SETTLED at the settings where nothing let go.
A rule against pinches (no four voxels may have all four seams without a corner) helps neither against the ball nor against threads.

## What's in print (all opened, through a summarizer)
- Such nets have a crumpled and a thready state with a jump between, and no smooth one: hep-lat/9712011 (1997), hep-lat/9807026, still so in 2507.01604 (2025). A net at the end of a line of jumps may have a dimension near 3 (hep-lat/9802021, preliminary).
- Blocks in layers of time: a large universe, 3 directions in all with 2 of space (hep-th/0011276), 4.02 +- 0.1 with 3 of space (hep-th/0505154), at short distance 1.80 +- 0.25. One instant of it counts as 3 by its room and only 1.5 by how signals spread, so it's frayed. A review: 2604.05641.
- The shared clock isn't needed: with only a local rule in time (each place has one past and one future) 2.85 to 3.00 directions in all, with 2 of space (1307.5469). With 3 of space nobody could run it yet (1905.08669).
- Without layers: 4.1 +- 0.3 and 3.94 +- 0.16 with one more number tuned (1604.02745).
- THE SAME WISH FOR SHEETS: points that want six neighbors each. On up to 2,000 points they come out as sheets with handles and cuts, about 3 directions instead of 2 on the largest, and the heat at which order comes falls towards nought as the net grows (1210.3372, 2012; 1009.3195, 2010). For three directions we found nobody who tried a wish for 14 (two searches).
- Real sheets: liquid ones crumple, ones that keep their neighbors stay flat (cond-mat/0002038).
- Why three: orbits and atoms only work with three (gr-qc/9702052). That tells why somebody finds three, not what makes them.

## The boxes of the suggested line 14 (`cells-line14.tsv`)
Put in: smooth space, neat rows, flashes, a liquid like helium-3. By hand: our voxels, only readings, links first, strings. Comes out: nobody.
By who touches whom, equal blocks are our own foam one step up, so they're still no eighth kind.

## How flat, and how well is three known?
- Equal blocks fill flat space with 5.1043 corners round each wall, and 13.4 neighbors on average. If every wall has five sides the net closes after 120 voxels. Our space is so flat (at most 0.34 percent off, radius of curvature over 2e27 m; 2505.00659, 2609.22470) that this average has to be right to some 117 digits at 1e-31 m (by hand). That's no new mystery: it's the same long number as dark energy's level (level times side squared is 1e-114).
- Directions: gravity goes as three down to 52 micrometers, and an extra one would have to be under 30 (2002.11761). Waves of gravity over 40 Mpc: 4.02 +0.07 -0.10 with time (1801.08160). An extra one that light can enter: under 4.7e-20 m (from the 4.16 TeV on pdglive.lbl.gov).

## Where it would show
Only at the size of the parts (fewer directions at short distance), so it's hidden by its size. If the layout let go somewhere, a region of space would turn into threads and grow. We'd not be here to see it, so all that's known is that it hasn't happened.

## Energy (voxels 1e-31 m wide)
| What | In | Stored | Out | Who pays |
|---|---|---|---|---|
| A foam that stays laid out | nothing | light's noise, 3.56 million J a voxel (six corners), and what the layout costs, not known | nothing | nobody has been found who pays for the noise |
| The same, crumpled | | 3.49 to 3.54 million J | 30,000 to 70,000 J a voxel would come free | |
| The same, threads with three corners a voxel | | 1.76 to 1.92 million J | 1.6 to 1.8 million J a voxel would come free | the layout's price has to outweigh that. OPEN BILL |
By hand from that: a wall less is a corner less and 590,000 J of noise less, and two voxels lose a neighbor. So for the noise not to pull each voxel more than one neighbor under 14, a wrong neighbor has to cost at least some 150,000 J.

## What I expected, and what came
Q1 as expected. Q2 as expected (it crumples). Q3: I expected a price to freeze the foam or to curl it up. WRONG: the wish for 14 neighbors holds three directions while neighbors swap. I also thought one shared clock is what does it for blocks in layers. TOO STRONG: a local rule in time does, too. Q4 nearly as expected (links, strings by hand; readings by hand, not open). Q5 as expected. Q6: that light's noise is a price on corners and pulls towards threads was new to me.

## Soft spots, for whoever checks
1. SMALL NETS, ONE INSTANT. 128 to 8,192 voxels, and lifetimes only on 128 and 432. A larger net has more places where it can let go. How the lifetime goes with size and firmness isn't fitted.
2. A FIRMER WISH HOLDS LONGER AND SWAPS LESS (one try in 74 at g = 0.3, one in 220 at 2). Gravity needs a foam that flows (framing 42). Whether one setting can do both for the age of the universe is open.
3. ONLY WHO TOUCHES WHOM. No sizes of walls or voxels, no inertia, no light on the net. An even mix of all nets, or one with weights exp(-S), is the exact resting state only of the simplest rule of swapping. In joules the dice's unit isn't known.
4. THE WISH ISN'T DERIVED. A favorite size for each voxel would give one, in a room. Without a room nobody has shown it.
5. The noise is worked with the same capacitor on every wall and the same coil round every seam, on nets of up to 432 voxels.
6. "By hand" for ours, readings, links and strings, against "put in" for flashes and rows, is a judgment.
7. That a rule in time without a clock works is shown with two directions of space only.
8. Papers came through a summarizer. "Nobody" means two or three searches.
9. Does it clash with "only readings" or with "no state of its own"? The dice give one weight to the whole net. That uses the working assumption.

## Files
`questions.md`, `cells-line14.tsv`, `scripts/nets.c` (gcc -O2 -march=native, options in its head), `nets_out.txt` (all runs), `noise.py`, `balls.py`, `noise_out.txt`, `nets/` (the nets for the noise), `numbers.py`, `numbers_out.txt`.
