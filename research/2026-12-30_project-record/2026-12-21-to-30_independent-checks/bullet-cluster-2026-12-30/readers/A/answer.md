# Reader A: readings R1, R2, R3, worked blind

**Short result.** R1 and R2 put the lens on the gas in both clusters, and that holds over the whole sweep. R3 has no firm place. On strength, plain Newton and R3 are too weak everywhere. R1 is too weak at the main cluster but not excluded at the small one. R2 is not excluded on strength.

## Base case (lens within 100 kpc)

| | main galaxies | main gas | small galaxies | bullet gas | small galaxies over gas |
|---|---|---|---|---|---|
| Newton | 0.055 | 0.070 | 0.033 | 0.061 | 0.55 |
| R1 | 0.176 | 0.225 | 0.121 | 0.184 | 0.66 |
| R2 | 0.228 | 0.274 | 0.184 | 0.256 | 0.72 |
| R3 | 0.096 | 0.094 | 0.071 | 0.077 | 0.92 |
| measured | 0.36 +- 0.06 | no raw value | 0.20 +- 0.05 | no raw value | none |

Peaks after the 60 kpc blur:
- **Newton:** 6 kpc from the main gas, 8 kpc from the bullet.
- **R1:** 15 kpc from the main gas (height 0.238), 16 kpc from the bullet (0.218). No separate peak on either galaxy.
- **R2:** 3 kpc from the main gas (0.289), 5 kpc from the bullet (0.298). A lower third peak (0.210) is 19 kpc from the small galaxies.
- **R3:** 31 kpc from the main galaxies (0.106), 6 kpc from the small galaxies (0.096), and a near equal peak on the bullet (0.091).

My picks: round lumps in one plane of the sky. Bullet gas has core 60 kpc, falls as r to the minus 3, and is cut at 600 kpc. Stars are one lump per cluster on its brightest galaxy, with cores of 151 and 39 kpc that match all four star weights. Gas is scaled to the two gas spots; it then gives 4.9 and 2.65 at the galaxies (measured 5.5 and 2.7). The program matches two closed-form cases within 0.1 percent.

## Control: two unseen halos plus the visible matter
Fitted to 0.36 and 0.20, it peaks on both galaxies in all 39 shapes tried. Its ratio is not one number:

- **All shapes, 100 kpc circles:** 1.07 to 3.07. Core 60, slope 2, edge 1000 kpc gives 1.29.
- **Core** 0, 30, 60, 100 kpc (slope 2, edge 1000): 1.70, 1.48, 1.29, 1.12.
- **Slope** 2, 2.5, 3 (core 60, edge 1000): 1.29, 1.64, 2.00.
- **Edge** 300, 1000, 3000 kpc (core 60, slope 2): 1.82, 1.29, 1.23.
- **Blur**, read at the points (core 60, slope 2, edge 1000): 1.60 with none, 1.49 at 60 kpc, 1.32 at 120, 1.12 at 200. Over all shapes, the 60 kpc blur gives 1.1 to 12; the top end has no core.
- **Measuring error:** the widest halo (core 100, slope 2, edge 3000) refitted to 0.42 and 0.15 gives 0.89, and there the bullet becomes the higher peak.

So no single control ratio may be quoted as the expected value. The control only says "above about 0.9, usually above 1". R1 and R2 stay below that in every run at half to twice the stars, but R2's highest value, 0.82, is not far below.

## How far each reading moves
Main galaxies / small galaxies / ratio, one change at a time:

| | R1 | R2 | R3 |
|---|---|---|---|
| gas down 10% | 0.166 / 0.115 / 0.66 | 0.217 / 0.175 / 0.73 | 0.091 / 0.068 / 0.96 |
| gas up 10% | 0.185 / 0.128 / 0.65 | 0.238 / 0.191 / 0.71 | 0.101 / 0.073 / 0.89 |
| core 30 | 0.177 / 0.118 / 0.64 | 0.226 / 0.177 / 0.70 | 0.096 / 0.069 / 0.90 |
| core 100 | 0.173 / 0.126 / 0.68 | 0.229 / 0.193 / 0.74 | 0.095 / 0.073 / 0.95 |
| stars half | 0.170 / 0.115 / 0.63 | 0.212 / 0.167 / 0.68 | 0.081 / 0.057 / 0.79 |
| stars twice | 0.187 / 0.133 / 0.71 | 0.252 / 0.208 / 0.78 | 0.118 / 0.092 / 1.09 |

All 27 combinations, shortfall in sigma of the measured lens:

| | main | small | ratio |
|---|---|---|---|
| Newton | 4.9 to 5.2 | 3.1 to 3.5 | 0.47 to 0.69 |
| R1 | 2.7 to 3.4 | 1.1 to 1.9 | 0.61 to 0.75 |
| R2 | 1.6 to 2.7 | none to 0.9 | 0.65 to 0.81 |
| R3 | 3.9 to 4.7 | 2.1 to 3.0 | 0.74 to 1.16 |

## Which verdicts hold
1. **Place, R1 and R2: on the gas. Holds** in 27 of 27 runs, both clusters. A uniform sheet added to the lens cannot change it.
   - Counter-case: with all star weight packed into 20 kpc cores, the circles still favor the gas in all 9 runs each. The 60 kpc peak, however, moves to the main galaxies in 3 of 9 (R1) and 6 of 9 (R2), and to the small galaxies in 1 of 9 each. That packing contradicts the measured star weights at the gas spots.
   - Lifting the small galaxies level with the gas takes about 8 times the stars, or about a tenth of the gas.
2. **Place, R3: open.** The top peak is on the main galaxies in 24 of 27 and on the small galaxies in 16 of 27. A 30 kpc core or half the stars usually hands the small cluster to the bullet.
3. **Strength, Newton and R3: too weak. Holds.**
4. **Strength, R1:** too weak at the main cluster holds (about half of 0.36). At the small one it is within 2 sigma, so "fails" would be too strong.
5. **Strength, R2: not a failure.** Low at the main cluster, fits the small one.

## A trap in the table
The measured 0.05 and 0.02 at the gas are leftovers after two humps are removed. They must not be set against raw values such as R1's 0.225. I removed humps from my own maps in two ways. The leftovers (main gas, bullet) are 0.04 to 0.10 and 0.03 to 0.08 for R1, 0.04 to 0.12 and 0.04 to 0.11 for R2, and 0.01 to 0.05 and 0.01 to 0.04 for the control. All lie within 1.5 sigma of the measured ones, so those rows exclude none of them. My removal may differ from the paper's.

## What this rests on
- Gas, star and lens weights: measured, but read through laws (X-ray emission, star light to weight, light bending).
- Which matter counts as one source: a pick, and it decides the place.
- That the total pull bends light like weight: assumed by the task.
- That the real lens peaks sit on the galaxies: my folder gives no peak positions. I know it from the published literature and did not check it.
- Halos without an edge: counting only 3 Mpc to each side along the sight line lowers R1 and R2 by 0.02 to 0.03.

Not tried: lumps at different depths, or not round.
