# Challenge of the check "sampled" (Q2127 to Q2131). Read and rerun only; everything I wrote is in this folder

Energies in steps a voxel, 24 kinds, steps as strong as pairs, walls alike, price 13.55, unless said otherwise. "Simple table": a lit wall costs a fixed 3.5, only the tied state.

## Tools of my own
- `setup.py`, `smp.c`/`smpf.c`: own sampler of the simple table. One factor a wall (one wall alone is exact), rank-8 updates, |det|^N. No code shared with the checker's `dq.c`; only the list of walls (`k2.net`) is his.
- Tests: one wall, one kind, 1/T=1: 0.448(8) against 0.4573 exact. One wall, 24 kinds, against my own exact ladder (`onewall_T.py`): -1.532(26) against -1.501 (1/T=1), -1.593(13) against -1.580 (1/T=2).
- Known error of my factors when all walls are open: -0.50 at slices of 0.0125 and -0.12 at 0.00625 with 3 walls in 100 turned over (`static.py`). It goes with the square of the slice.
- `bands.py` own sums over waves; `corner_split.py` exact corner of four voxels, full against simple; `signabs.py` one voxel with 14 walls; `jcheck.py` stored numbers of the note.

## The sampling
- Table and signs of `dq.c`: agree with QUESTION.md term by term (step r - s.n one way, r + s.n the other). Weight |det|^24 is right: half the kinds with a phase, half with the opposite one.
- **Ring, simple:** mine -23.257(23) at 0.0125 and -22.64(4) at 0.00625; less the known error -22.76 and -22.52, with +0.21 for the box -22.4(1). Checker -22.55. Lit 0.346 and 0.358, his 0.346. X 0.936, his 0.938. Confirmed.
- **Box:** own sum over waves: 16 voxels with a quarter turn miss the endless net by 0.21 to 0.22 (X from 0.94 to 1), half turn by 7.93 at X=0.94. Confirmed.
- **Dark, simple:** the checker's dark runs drift (energy in sixths, 0.025: -22.64 -22.43 -22.92 -22.48 -22.37 -22.13; lit 0.098 to 0.133), and at 1/T=2 the sampler lets in voxels with an odd number of halves, which the table forbids. For one wall that costs 0.09 with 3.5 a wall and 0.31 with 2.4 a wall (gap 2.69 and 1.85). So I ran 1/T=4, 1,690 sweeps: -22.70(7) after sweep 400, still wandering by 0.3. Checker -22.6(1). Confirmed, and T is not the trouble for 3.5.
- So **level in the simple table is confirmed:** ring -22.4(1), dark -22.7(1). If anything the dark one lies a little lower.
- **By area:** the dark run is not settled: sixths -27.39 -27.01 -26.79 -26.59 -25.64 -26.16, memory some 20 sweeps in 300, true error 0.33 and not 0.14. Without its start -26.3(3). Rings lower by 1.1(4), not 0.9(2).
- **Stand-in (2.4 a wall), 20 kinds, dark start, 1/T=3, own sampler:** ring sign 0.18, 0.23, 0.45, 0.83, 0.92, 0.91 in 885 sweeps, lit 0.12 to 0.39. The dark state does NOT hold at 20 kinds. The checker's own second run at 20 (`ad20b`) creeps from 0.10 to 0.23 in 500 sweeps, and the one at 16 from 0.09 to 0.20.
- **Second order in the dark state was not measured:** `e2d24_025`, two walls: +0.07 +- 0.99. "-0.6 to -0.8" is the part with the ends' halves only (-0.64). The note's own exact count of the dark side's turning is -0.38 - 0.13 = -0.51.
- **The recipe "second order times the one-voxel factor"** tested on the only full piece at hand (corner of four, 250,000 states): exact over second order 1.01, 1.04, 1.12, 1.16 at a hop of 0.03, 0.10, 0.20, 0.27 of a shut wall; one voxel with 3 walls says 1.01, 1.03, 1.06, 1.08. With 14 walls 0.75, with 20 (ends' halves as 6 more) 0.64. So the recipe is good to 0.1 there, and x 0.65 to 0.75 is fair for the foam.
- **Price.** The rule with X=0.94 gives 13.2. There the ring gains 3.0 and the dark 1.6 for each step of price: the margin grows by 0.45. The checker names that and leaves it out of the 2.35.
- Full table, my own estimate: ring -22.5 - 3.1 = -25.6, dark -22.7 - 0.5 = -23.2, rings lower by 2.4 at 13.55 and 2.8 at the light price, each +-1. The note's 2.83 lies inside.

## Can the full table be sampled another way?
`signabs.py`: one voxel, 14 walls, leaps of walls between their five states taken one by one: the lowest level of the table with all leaps of one sign lies 195 to 250 steps under the true one, a voxel. The mean sign then falls as exp(-200 x voxels / T). Hopeless as well. Open, and hard.

## Stored numbers behind S1 to S3
All confirmed from the json files. Rings lower by the two ways fixed beforehand (all rounds / second order), walls alike: 8 kinds 2.00 / 11.22, 14 kinds 2.09 / 6.67, 24 kinds 4.27 / 6.28; by area at 8 kinds 2.34 / 12.62. So by them Q2127 ("more than ten kinds") would have FAILED: the rings win with 8 already. And with steps twice as strong the rings lie lower by 0.71 and 1.25 (all rounds), so the third part of Q2129 fails by them too. The note writes "Holds" for both and does not say that only the way brought in later makes it so.

## Corner
At 0.03 and 0.10 the ring sum misses by 0.7 to 3.8 in 100, at 0.27 by 16.1 and 18.0, where the corner is dark (lit 0.84 of 6 walls in the simple table). The note says "as long as the piece is full of rings"; it does not say that at the foam's own ratio it is not.

## Third vacuum
Own crude sum, patterns that repeat from voxel to voxel, k of the 7 sorts of wall open and the others dark: best -21.05, -19.93, -19.55, -18.55, -18.51, -19.49 for k = 1 to 6, against -21.04 (all) and -22.21 (none) in the same sum. All mixtures lie 1.2 to 3.7 above the dark one. No sign of a third state of this sort. Larger patterns stay open.

## Unequal prices
The heaviest kind weighs 2.8e-8 J, a step is 194 J: 1 part in 7e9. Unequal weights change nothing. Unequal strengths (charge, color) stay open.

## Half the inertia (4.3 a wall, price 13.0), own sampler
Dark, 1/T=3, 489 sweeps and more: -22.76(8) (checker -22.96(10)). Ring: see `out/R43` and the line added below.
Own sampler, final: dark -22.94(7), ring raw -23.04(7), less the known error (-0.50) and with +0.21 for the box -22.3(1). Dark lower by some 0.6(2) (checker 0.3(1)). That is a stand-in with a fixed cost and not the full table, but it is on the far side from the note's "the rings still win by 1.1".

## Verdicts in one line each
ANSWER partly (direction and tie confirmed; the 2.35 is not at the light price and leans on an unsampled part; +-1). S1 upheld. S2 partly, low. S3 upheld. S4 partly (no third free number, but an unsampled part as large as the margin). S5 partly. S6 upheld, low. S7 mostly refuted (the same bullet of the note says it). S8 refuted (dark does not hold at 20 kinds in a longer run). NEXT partly. WAYS partly. NEW1: Q2127 and part of Q2129 hold or fail by the late way only. NEW2: the dark side's turning was not measured by the checker.
