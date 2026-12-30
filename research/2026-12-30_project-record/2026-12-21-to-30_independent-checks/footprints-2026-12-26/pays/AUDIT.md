# Does it pay? Check of section 9PM: how many kinds until the vacuum full of rings lies lower, and by how much

Own code from scratch in `own/` (static.py, net.py, signs.py, overlap.py, ed.py, dark2.py, dark3.py, darkfit.py, voxel.py, two_vox2.py, ring2.py, price.py, dress_check.py, margin.py, map.py, patterns.py, foams.py, foam2.py, Ldist.py). `own_verdict.md` was written before the test note, scripts and result were opened. Unit: steps, a voxel; Kelvin's foam, walls alike, 24 kinds, r = 1, A = 7/3, unless said.

## What came out the same
| | mine | the notes |
|---|---|---|
| ring side at price 14, best | -24.19 (-0.17 more from two voxels sharing a wall) | -24.10 |
| written-down state, a true upper bound, at price 14 / 13 | -21.156 / -24.62 | -21.160 / -24.61 |
| dark side at price 14 | -22.25 | -22.10 |
| price by the notes' rule | 13.61 | 13.55 |
| margin at that price | 2.83 | 2.83 |
| level at that price | 15.1 kinds | 15.6 |
| margin at 1.5 times stronger steps | 0.30 | 0.2 |
So the arithmetic of the balance stands, given the price rule.

## What does not stand: the price (fault P1)
The balance is taken at the price "at which the electron is light". The notes take for it: strengths of a voxel's walls added up, times mean openness. That counts only that a wall is sometimes shut. It leaves out that the electron's own half, on whatever voxel it sits, turns against the halves already there. That lowers the electron, so its price must be HIGHER for it to be light.
- Second order, brute force with determinants and 24th powers (54 and 128 voxels): -1.19 and -1.10. My closed formula: -1.05.
- With the halves on a voxel already turned against each other (one voxel in full, 14 walls, ends' halves counted in): -0.62. Plus 0.11 from the electron's own kind on the voxel.
- So the price is 14.26 (+-0.15 or so, could be up to 14.6), not 13.55. At 13.55 the electron is NOT light: it stands some 0.7 step (some 130 J) off nought, against a weight of 8e-14 J.
- At the right price the margin with 24 kinds is 1.7 (+-0.4), not 2.8; level at 17.7 kinds (+-1.5), not 15.6. By area (slope from the notes' own numbers, 1.95 per step of price): about 2.1, not 3.4.
- The notes' own rule says "not decided" if the margin is under the difference of their two ways of summing, 2.00 and 2.30. At the right price both margins are under it.
- The "true upper limit" by area lies under the dark sum only for prices below about 13.98 (the notes' own output has +0.043 at 14.00).

## Other states (mine)
All ring signs plus is the best static pattern (four descents from random signs on 16 voxels all end there). Partly open patterns lie 1.7 to 2.9 above the fully open one (three patterns, before anything is given back) and 4 to 5 above the dark one. No magnet on the voxels: A L^2 is a positive form, the ring sum has no zero. Pairs of kinds in the dark vacuum stay some 20 steps up. Nothing lower than both was found; this is a search, not a proof.

## What it hangs on (margin at 24, level) with the electron's own dressing in the price
inertia 2: 3.8, 12 kinds or fewer | 1.33: 2.7, 14 | 1: 1.7, 17.7 | 0.8: 0.7, 21 | 0.71: 0.1, 23.4. So with walls alike the inertia needed is about 0.7 of hbar d/c, not 0.31.
steps/pairs 0.7: 3.2, 14 | 0.85: 2.4, 16 | 1.15: 1.1, 19.5 | 1.3: 0.6, 21.3 | 1.5: 0.1, 23.6.
One light electron stays for every r > 0 if the price is set anew.
Rim remark: in this vacuum a voxel holds two or more whole units nearly a quarter of the time. At hbar d/c two units already run the rim at light's speed (1.2 times with L(L+1)). So the floor is not half of hbar d/c but one or more. That helps the rings.

## Foams without order
Walls alike: nothing given back, 24 kinds fall short by more than on Kelvin (halves 13.9 against 12.25, ring gain 1.287 against 1.313). My estimate of the margin with the dressed price: 0.4 to 0.9, 21 to 22 kinds needed. By area about 4, some 14 needed. The notes have 1.7 to 1.8 and 4.2 to 5.0 with their price rule.

## How much a quark counts (estimate)
Kelvin's circuit: phase round a seam <phi^2> = 1.24 g^2; g^2 = 4 pi/35.5, C_F = 4/3: a quark's round trip is weakened to 0.75. Ring part of the drive 0.309 per kind. With one fixed price: 18 quarks lose 1.4 steps. With each quark's price set anew: 0.5 to 0.6, which is 1.1 to 1.6 kinds, not "under one". With electroweak flicker too 24 count as some 18 to 22.

## Dark side, small slip
The seam's round trips: exact two-kind piece gives -0.154 at price 14; the notes have -0.076, since they damp the hold twice (0.71, squared 0.5), which the exact piece does not show.

## Saved scripts
fp_balance.py, fp_full.py and fp_dark.py compute what the note says. The price rule is in fp_full.py's last lines (price_there) and is nowhere tested; the test note names it as set. Corner check: at the ratio of inertia to drive that 24 kinds have (hop 0.27 of a shut wall) the four-voxel piece is dark too and the ring sum misses by 16 to 18 in 100; the "1 to 4 in 100" is for ratios three to nine times smaller.

## Directly verified / inferred / not checked
Verified: static sums, one wall with 1 to 3 kinds in full, pairs of walls, seam, one voxel in full, two voxels, overlaps, upper bound, second-order dressing of the electron at rest. Inferred: screening of that dressing (one voxel in full + local propagator), by-area price shift, foams, quark weights. Not checked: sampling of a whole vacuum, a rigorous lower bound for either side, heat, flow, the by-hand section 8.
Oddity: an empty file `out/d24_05` (10:39) stands among the saved outputs; it is not from me and not from the notes' list of runs.
