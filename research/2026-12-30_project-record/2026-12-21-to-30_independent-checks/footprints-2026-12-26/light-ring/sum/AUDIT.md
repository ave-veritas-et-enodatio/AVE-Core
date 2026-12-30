# Adding up the two vacua with the new law (folder sum, 26 December 2026)

**Short:** the rings vacuum lies under the dark one at every m from 0 up, for both wall rules. The lead grows with m: about 0.8 / 1.7 p a voxel at m = 0 (alike / by area) to 5.0 / 5.5 at m = 8. It is more than its own error from m = 1 on for walls alike, and already at m = 0 for walls by area. I find no m at which the two are level; only "alike, m = 0" is close enough that I cannot rule it out.

## Q1 (energies in p a voxel, against the empty foam)

| walls | m | rings | dark | lead | may be off by | bare price P0 | P0 + 3/4 slope | <L(L+1)> |
|---|---|---|---|---|---|---|---|---|
| alike | 0 | -20.06 | -19.24 | 0.8 | 0.8 | 10.71 | 12.33 | 4.6 |
| alike | 1 | -23.45 | -21.25 | 2.2 | 0.7 | 10.77 | 12.34 | 4.8 |
| alike | 2 | -25.80 | -22.79 | 3.0 | 0.7 | 10.86 | 12.30 | 4.9 |
| alike | 4 | -28.66 | -24.66 | 4.0 | 0.6 | 11.04 | 12.19 | 5.3 |
| alike | 8 | -31.31 | -26.30 | 5.0 | 0.6 | 11.30 | 12.05 | 5.9 |
| by area | 0 | -24.37 | -22.64 | 1.7 | 0.8 | 10.94 | 12.55 | 4.4 |
| by area | 1 | -28.04 | -25.07 | 3.0 | 0.7 | 10.93 | 12.48 | 4.6 |
| by area | 2 | -30.59 | -26.89 | 3.7 | 0.7 | 10.98 | 12.39 | 4.8 |
| by area | 4 | -33.65 | -29.05 | 4.6 | 0.6 | 11.11 | 12.23 | 5.2 |
| by area | 8 | -36.40 | -30.89 | 5.5 | 0.6 | 11.32 | 12.05 | 5.8 |

Same code, old law (I = 1.035 / 1.065): rings -27.88 / -33.09, dark -24.78 / -29.23, lead 3.1 / 3.9.

"Slope" is dF/d(J(J+1)) at the mean. The table holds the raw runs plus three small corrections: L kept whole in the rings (-0.20 at m = 0, -0.04 at m = 1, nothing above), a sixth wall with a pair in the dark (-0.02 to -0.09), the second pair on a dark wall kept apart by the unit it leaves (-0.01 to -0.10).

## Q2
Lead above its error: alike from m = 1, by area from m = 0. No crossing at m >= 0. For "alike, m = 0" a bare price higher by 0.3 p would make the two level. The lead equals the old law's at about m = 2.
Check that needs no turning correlation: the plain trial state (all X = 1, L kept whole) is an upper limit for the rings. It gives alike -16.44, -20.18, -22.94, -26.56, -30.17 and by area -21.18, -25.07, -27.92, -31.63, -35.27 for m = 0, 1, 2, 4, 8. It is level with the dark sum at m = 2 (alike) and m = 1 (by area), and under it above that. So for larger m the lead does not hang on the fine points of my method, though the dark energy is an estimate and no bound.

## What changes the lead, from the old law to the new (p a voxel; plus = more lead)

| walls | m | (b) stiffness | (a) offset at the mean | spread about the mean | dark: F(1), F(2).. instead of old | (c) price | sum |
|---|---|---|---|---|---|---|---|
| alike | 0 | +0.40 | -10.06 | +2.02 | +5.50 | -0.25 | -2.40 |
| alike | 1 | +0.76 | -6.30 | +1.69 | +3.37 | -0.40 | -0.86 |
| alike | 2 | +1.55 | -3.94 | +1.31 | +1.64 | -0.58 | -0.02 |
| alike | 4 | +3.49 | -1.68 | +0.74 | -0.67 | -0.93 | +0.95 |
| alike | 8 | +6.50 | -0.46 | +0.27 | -3.03 | -1.36 | +1.93 |
| by area | 0 | -0.16 | -9.50 | +1.65 | +6.41 | -0.61 | -2.20 |
| by area | 1 | +0.29 | -5.92 | +1.46 | +3.93 | -0.55 | -0.79 |
| by area | 2 | +1.16 | -3.70 | +1.17 | +1.96 | -0.63 | -0.03 |
| by area | 4 | +3.20 | -1.57 | +0.68 | -0.62 | -0.86 | +0.83 |
| by area | 8 | +6.27 | -0.43 | +0.26 | -3.19 | -1.21 | +1.69 |

Order of the steps: rings with the new slope at the old bare price; then the offset F(mean) - slope*mean; then the full F; then the dark at the old bare price; then both at the new price. (From the raw runs, before the small corrections.) The offset is the biggest single item at small m, but the dark pays more for its units too and gives back more than half. The price is a small item: the lead falls by about 2 to 3 p for each p of bare price.

## How
- star.py: one voxel with 14 walls in full. In the state that is alike in all walls, near halves and far halves carry the same spin, so the states are (lit walls, J). F(L) is then diagonal: no expansion of F anywhere on that voxel. The ends of all kinds are put in as 48 weakly lit "walls" (chance 2p(1-p) each, p from the band), up to 12 at a time.
- bal.py, rings: band energy + [voxel in full - half its 14 walls taken one by one] - (sea price - P0) * ends. The far halves cost l a lit wall, and l is set where the sum is stationary, which is where the voxel and the single wall agree on how often a wall is lit. l comes out near 0.36 slope at m = 0 to 0.47 slope at m = 8, not 0.75. The sea's resistance to turning or shutting a wall is from the 24 kinds' own overlap (function answers/costs copied from the earlier checker's own_price.py).
- Price: electron at rest, all rounds of scattering of its half off the full voxel with F(L+half) - F(L); its first-order cost is lowered by the own kind's exchange. P0 is what is left.
- Dark: one wall with up to 6 pairs, voxel with up to 5 (6) walls with pairs and F(L) in full, moves over more walls from random ring signs, rings in second order. Same P0.

## Tests
- Old law, numbers in the sheet: with the far cost fixed at 3/4 hop and price 12.30 / 12.27 I get rings -27.69 / -33.06 (known -27.4 to -27.6 / -32.7 to -33.0), dark -24.74 / -29.28 (-24.8 / -29.4), <L(L+1)> 4.33 / 4.28 (4.3 / 4.6), electron's level -0.02 / -0.07 (0).
- No turning, fixed cost of a lit wall: lead 0.52 / 1.71 (sampled 0.7(2) / 1.5(3)).
- Voxel with 4 walls against brute force: same to 8 digits, with and without an extra half.
- Exact small foams (4 voxels with 6 walls, 6 voxels with 9 walls, no ends): the stationary sum is off by 0.03 or less a voxel at m = 0, 0.02 at m = 1, 0.004 for m = 4 and the old law. The fixed 3/4 slope is off by 0.27 at m = 0.
- Sea box 54 against 128 voxels: costs differ by less than 1 percent.

## How far off, and from what
- Bare price +-0.2: +-0.5 in the lead. Largest item.
- The sea's resistance (used as a fixed cost, not as a time-dependent answer): 25 percent changes the lead by 0.3 to 0.7 at m = 0 and 1, about 0.3 at m = 4. I take 10 to 15 percent.
- Ends as 48 like walls with one stiffness: 25 percent changes it by 0.25 at m = 0.
- Size of the no-turning mismatch with the sampling: 0.2.
- Moves over more than one wall in the dark: 0.1. How F is read at half units, where the sum passes through them: 0.3 at m = 0, nothing at m = 1.
- One-sided, not in the +-: see fault 1. It can only raise the lead.

## Faults found
1. The sheet says a pair on a dark wall leaves no unit one time in four and a unit on both voxels three times in four. That holds if the two ends are made cancelling. But the sheet's own table makes them with sigma.n, and then (explicit vectors, t4.py) it is: never none, one voxel only half of the time, both half of the time. The mean of the cost is the same, the dark energy is not: it goes up by 1.4, 0.9, 0.6, 0.25, 0.1 at m = 0, 1, 2, 4, 8 (0.3 in the old law), and the lead grows by that much. My table keeps the sheet's rule.
2. The neighbors' halves at a fixed 3/4 hop is not stationary. It loses 0.1 to 0.5 of the rings' depth.
3. m/4 as the inertia is only good for m well above 2 sqrt(J(J+1)), about 4 to 5. At m = 4 the slope at the mean is 0.66 hop, not 1 hop. At m = 1 the law is exactly F = 4 hop J.
4. By area at m = 0 the six-sided walls' openness comes out at 1.009, a little over 1, which cannot be. Worth about 0.1 in the price.
5. My own: at first I counted at most 8 ends on a voxel, which made the rings 0.7 too high (caught with the old numbers); and a variant "ends quite stiff" (in t6_*_m0.out) is worthless because of the same cut; its proper form is ends_stiff3 (changes the lead by 0.05).

## Not checked
Steps r = 0.85 were kept from the old law, not set again. The time-dependent answer of the sea, and any link between an end's hop and the footprint it makes in the rings vacuum beyond the mean. No sampling was run. Q3 not worked.

Files: star.py, bal.py, old_own_price.py (copy); t0 to t8 scripts with .out files; t3.json; main table from t6b_alike.out, t6b_area.out, t6_area_m0.out; corrections from t7.out.
