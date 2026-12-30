# Bounds and small exact pieces (Q1, Q2), 26 December 2026

Blind. Own folder only. Nothing stepped in time: level sums, exact small tables, limits. All energies in p, a voxel, against the empty foam. Bare price P0 = price of an end without any turning.

## Result
The rings vacuum lies under the dark one at every m asked, with both wall rules. No level point for m >= 0.

| walls | m | bare price | rings, best | rings, strict limit | dark | lead | may be off by | L(L+1) | lead by the strict limit alone |
|---|---|---|---|---|---|---|---|---|---|
| alike | 0 | 10.25 | -21.9 | -19.1 | -19.2 | 2.7 | 1.3 | 4.9 | -0.1 |
| alike | 1 | 10.67 | -23.8 | -21.4 | -21.0 | 2.8 | 1.0 | 4.8 | 0.4 |
| alike | 2 | 10.85 | -25.8 | -23.7 | -22.5 | 3.3 | 0.8 | 4.9 | 1.2 |
| alike | 4 | 11.05 | -28.6 | -27.1 | -24.3 | 4.3 | 0.6 | 5.3 | 2.8 |
| alike | 8 | 11.30 | -31.3 | -30.5 | -25.9 | 5.4 | 0.5 | 5.8 | 4.6 |
| by area | 0 | 10.33 | -27.5 | -24.8 | -22.9 | 4.6 | 1.4 | 5.2 | 1.9 |
| by area | 1 | 10.72 | -29.1 | -26.9 | -24.9 | 4.2 | 1.1 | 5.1 | 2.0 |
| by area | 2 | 10.89 | -31.1 | -29.1 | -26.6 | 4.5 | 0.9 | 5.2 | 2.5 |
| by area | 4 | 11.08 | -33.8 | -32.4 | -28.8 | 5.0 | 0.7 | 5.5 | 3.6 |
| by area | 8 | 11.31 | -36.5 | -35.7 | -30.6 | 5.9 | 0.5 | 6.1 | 5.1 |

"May be off by" is my judgement from the spreads below, not a strict limit. The dark column holds the raw sum in final.txt moved by -0.4 to +0.2 for the small corrections below.

Safe: with the strict limit of the rings alone, alike from m = 2 on, by area from m = 1 on. With one voxel counted in full, at all m; alike at m = 0 is the weakest (2.7 +- 1.3).
"Strict" means strict for the table at a given bare price, up to about 0.05 (stars cut at 6 walls not open, F read between whole J, whole L not forced on the stars). The price and the dark value it is held against are not limits.

## Ways
1. Strict limit (rings.py, starbound.py). (a) All walls apart, sea of a trial price, L held whole, mean of F from the exact shares of L. (b) Better: every wall given to one star; stars of 14, 8 and 6 walls on separate voxels, solved exactly, multiplied. (b) is the number in the table.
2. Straight line (t_tangent.py). F is under its tangent, so rings(new) <= rings(old law, I = sqrt(m^2+4x0)/4) + F(x0) - x0 F'(x0). At m = 0 and x0 = 4.3 this I is 1.037: the old flywheel is the tangent of the light ring. It gives -19.5 (m=0), -21.9, -24.4, -27.8, -31.0 alike. This leans on the known old-law ring energy.
3. Best rings value (star.py, final.py): product state, plus one wall, plus one voxel with 8+6 walls and the ends' halves, with F(L) in full.
4. Price: an electron at rest is light when P0 = steps still open + pull of the halves - rise of F by its own half. The pull was taken in all orders with F itself (t_pull.py); a straight-line cost overstates it by a fifth at m = 0.
   In the plain product state, without the pull, the same rule gives 10.84, 10.88, 10.93, 11.07, 11.29 (alike) and 10.89, 10.92, 10.97, 11.10, 11.31 (by area). From m = 2 on the two agree within 0.1. At m = 0 they are 0.6 apart, and one p of price moves the lead by about 3. At that higher price the best lead alike at m = 0 would be about 0.9 and the strict limit alone would not decide.
5. Dark (dark.py): one wall with 24 kinds and up to 6 pairs, one voxel with 14 walls and up to 5 (alike) or 4 (by area) of them with a pair, one kind's moves over two walls (exact).

## Tests
- Old law: rings -27.53 / -32.94, price 12.32 / 12.29, L(L+1) 4.33 / 4.61, ends 3.7 / 4.2; dark -24.76 / -29.26 with the sheet's shares. All near the known numbers.
- Nothing turning, fixed cost of a lit wall: rings lower by 0.61 / 1.81; the sampling in the sheet says 0.7(2) / 1.5(3).
- Exact table with ends in full (ed.py): without turning it gives the filled sea to six digits (one wall, two walls, ring of 3, one and two kinds).
- Voxel by voxel sum, 4 voxels with 6 walls and 3 voxels with double walls held open by a fixed push (t_static.py): it finds 95 to 97 percent (4 voxels) and 84 to 90 percent (double walls) of the exact gain at m = 0, and 96 to 98 and 85 to 86 percent at m = 4. It always gives too little, so the rings are if anything lower.
- Dark side (t_dark.py, t_dark2.py, t_rows.py): one wall within 0.02 of exact; two walls within 0.003 (m = 0) and 0.013 (m = 4) for 2 and 3 kinds, part of it from cutting the number of pairs; three walls in a row add -0.16 (m = 0) and -0.02 (m = 4) a voxel.
- Product state against exact on rings of 2 and 3 voxels with ends (t_limit_small.py): always above, as it must be.

## What the error is made of (alike, m = 0 / m = 4, on the lead)
- Cost of the sea when a wall flips, +-15 percent: 0.6 / 0.2 (price moved along).
- Price, other parts, +-0.2 / +-0.1: 0.6 / 0.2.
- Slope of the far halves' cost, two choices: 0.3 / 0.1.
- Ends' halves as swings, and what the voxel sum leaves out: about 0.5 / 0.3, mostly in favour of the rings.
- Dark: 0.3 / 0.3.

## Faults
1. The sheet says a pair on a dark wall leaves no unit one time in four and a unit on both voxels three times in four. The table as written gives: none on both sides never, a unit on one side only half the time, on both half the time. The ends come out of the sigma.n part as a triplet, the footprint is a singlet, so the whole is a unit and cannot split into nought and nought. Checked in the exact table. The dark vacuum moves up by 0.3 (old law).
2. My ring-side test with ends in full on 2 and 3 voxels failed as a test of adding up (small.txt): on so few walls the sign of a single wall is not a thing of its own, so its cost has no meaning there. The adding up was tested with walls held open by a push instead.
3. My own voxel sum for the dark vacuum is cut at 5 walls with a pair (alike) or 4 (by area); one more wall moves it by -0.05 and -0.23 at m = 0. The table above holds this.

## Not checked
Rings value beyond one voxel in the bulk; ends and turning walls together on a small ring in the ring state; larger boxes; other vacua than these two; Q3.
