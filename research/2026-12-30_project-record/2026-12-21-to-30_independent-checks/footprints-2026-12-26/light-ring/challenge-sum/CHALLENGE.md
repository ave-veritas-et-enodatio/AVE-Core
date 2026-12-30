# Challenge to folder sum (new law, rings against dark), 26 December 2026

**Outcome:** the rings side, the alike price and the rise of the lead with m stand. The dark side is treated worse than the rings side. With the pair rule the colleague says is used, the lead is 0.6 / 0.5 / 0.4 / 0.2 / 0.1 p a voxel smaller for walls alike (m = 0, 1, 2, 4, 8). At m = 0 alike that leaves 0.2(8): no lead that can be told from none. If the pair follows the sheet's own table (sigma.n), the lead comes back to 0.9, 2.1, 2.9, 3.9, 5.0, close to the colleague's numbers, because two slips cancel.

## My numbers (own code, p a voxel, own price)
| walls | m | P0 | L(L+1) | rings | dark, sheet's 1/4-3/4 rule | lead | dark, pair made with sigma.n | lead | colleague's lead |
|---|---|---|---|---|---|---|---|---|---|
| alike | 0 | 10.71 | 4.4 | -19.90 | -19.67 | 0.23 | -18.98 | 0.92 | 0.82 |
| alike | 1 | 10.78 | 4.6 | -23.29 | -21.62 | 1.67 | -21.19 | 2.10 | 2.19 |
| alike | 2 | 10.87 | 4.8 | -25.70 | -23.07 | 2.63 | -22.77 | 2.92 | 3.01 |
| alike | 4 | 11.05 | 5.2 | -28.58 | -24.79 | 3.79 | -24.63 | 3.94 | 4.00 |
| alike | 8 | 11.31 | 5.8 | -31.26 | -26.33 | 4.93 | -26.27 | 4.99 | 5.01 |
| by area | 0 | 10.78 | 4.8 | -25.11 | -23.54 | 1.57 | -22.96 | 2.15 | 1.73 |
| by area | 1 | 10.84 | 5.0 | -28.48 | -25.77 | 2.71 | -25.40 | 3.08 | 2.97 |
| by area | 2 | 10.92 | 5.1 | -30.82 | -27.37 | 3.45 | -27.12 | 3.70 | 3.70 |
| by area | 4 | 11.07 | 5.5 | -33.73 | -29.29 | 4.44 | -29.15 | 4.58 | 4.60 |
| by area | 8 | 11.31 | 6.1 | -36.37 | -30.96 | 5.41 | -30.90 | 5.47 | 5.51 |

Old law, same code: alike rings -27.80, dark -25.00 (-24.74 with sigma.n), lead 2.8 (3.1); by area -33.17, -29.59 (-29.36), lead 3.6 (3.8). Known: 2.6 to 2.8 and 3.3 to 3.6.
I keep the colleague's plus-minus of 0.6 to 0.8. I did not work it out anew. The colleague's small term for moves over several walls and footprint rings (0.05 to 0.2) is taken over; its main part is checked below.

## Slips found
1. **The dark is treated worse than the rings.** For the rings, a neighbor's half costs what makes the sum stationary. For the dark, a neighbor's unit always costs the full F(1), though that neighbor often has a unit already (a second unit costs 3.9 p on average at m = 0, not 13.2). Same treatment on both sides lowers the dark. With the colleague's own voxel code, only this changed: -0.19, -0.15, -0.09, -0.02 (alike, m = 0, 1, 2, 4) and -0.28, -0.19, -0.11, -0.03 (by area). With my code -0.28 and -0.38 at m = 0. Exact dark foam of 4 voxels and 6 walls: far cost F(1) misses 0.0086 at m = 0, the stationary cost 0.0004 (strongest pairs tried). smalldark.py
2. **Units of a wall with two pairs do not feel the voxel's other units** in the colleague's sum. Letting them: another -0.13 (m = 0), -0.14 (m = 1), -0.07 (m = 4). chk2.py
3. **"If sigma.n is right the lead goes up by 1.4" is about twice too much.** Only the single wall was redone, not the voxel sum, where the pulls grow because more voxels carry a unit. I get +0.7, +0.4, +0.3, +0.15, +0.06 (alike) and +0.6, +0.4, +0.25, +0.15, +0.06 (by area). That sigma.n is what the table says, and that it gives none 0, one side 1/2, both 1/2, I confirm with explicit spins (samekind.py, one wall: -0.04882 in full, -0.04875 by counting).
4. **By-area price too high** by about 0.15 (m = 0), 0.10, 0.06, 0.04, 0.01. The colleague's six-sided walls are open by 1.009 (m = 0) and 1.003 (m = 1), which cannot be; I get 0.982 and 0.984. The colleague says 0.1. It is worth +0.4 in the lead at m = 0. This one goes the other way.

## What stood up
- Rings energy: a different road (trial state with a free weight g(L) on every voxel, tilt cost paid once a wall, no far cost and no half-wall subtraction) gives at the colleague's price -19.93, -23.33, -25.72, -28.59, -31.27 alike, and -24.45, -28.06, -30.56, -33.57, -36.33 by area: within 0.15 of the table. On the exact 3-wall foams it is within 0.04, on one voxel with 14 walls within 0.04 of the exact voxel.
- Sea costs of a flipped or shut wall: within 1 percent, own code.
- Price alike: within 0.01.
- F is applied to states, not to means. Only whole L enters my sum, so F at half units is not needed; no sign of trouble at m = 0.
- Zero: both sides against the empty foam, F(0) = 0. No old-law piece of any size left in.
- Counting between voxels: ends on neighbors are linked only 1 to 2 percent as strongly as on one voxel, so leaving that out is harmless.
- Moves over several walls in the dark: one kind on three voxels in full gives +0.10, +0.13, +0.20 before damping (alike, m = 0, 1, 4) against the colleague's +0.11, +0.15, +0.24.
- Plain trial state: same to 0.02. But with the dark put right it is about level at m = 2 alike (-22.94 against -23.07), and by area only between m = 1 and 2, not at 1.

## Answer to Q2 as I see it
By the 1/4-3/4 rule: alike the lead is above its error from m = 1 on; at m = 0 it is level within the error. By area it is above the error from m = 0 on, by a factor 2. No crossing found for m >= 0 on the middle numbers, but "still lies under at every m from 0 up" is too strong for alike at m = 0.

## Not checked
Sea as a fixed cost instead of an answer in time; steps r; the plus-minus itself; no sampling. In the sigma.n case I let units on one voxel point anywhere (their true directions follow the walls). The far cost made stationary is tested on 3 walls a voxel, not on 14. My dark is an estimate, not a bound. Electron's scattering: my own rough one-step formula (0.70 against 0.61 at m = 0).

Files: sea.py, ringg.py, ringh.py, ringk.py, r14.py (.out), darkg.py, final.py (.out, main table), smalldark.py, samekind.py (.out), chk2.py, last.py, cmpstar.py. rings14.py (.out) and the foam() in ringh.py are an early wrong try (tilt held in the wrong way) and must not be used.
