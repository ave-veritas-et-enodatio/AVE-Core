# Challenge to run/bounds (Q1, Q2), 26 December 2026

Own code only (base, prod, seacost, star, two, full, three, area, strict, darkown). The colleague's code was read, and called in two places only: look.py (to look inside his state) and area_strict.py. Energies in p, a voxel, against the empty foam.

## Verdict
The order stands in the best numbers. The lead at small m is too big, because the price at m = 0 (and a little at m = 1) is too low. At m = 0 with alike walls the lead is 1.3, not 2.7, and about as large as its error: not settled. From m = 2 on his numbers stand within 0.3 of mine.

## The fault
The ends' halves on the voxel are treated as "swings". Their turning operator is sqrt(g) x + (x cross p). That does not obey the rule of turning: [Sx,Sy] comes out twice i Sz for the swing part (checked: 2.069 against 1.034). So the total L is not a real L.
- His settled star at m = 0 holds L = 0 with 10.9 percent. With real halves it is 4.3 to 4.6 percent.
- The rise of F by the electron's own half is 8.08 at L = 0 and below 2 everywhere else. So his false L = 0 share makes D = 1.90. With real halves D = 1.48 (1.51 with L held whole).
- The pull T is 0.45 with him, 0.56 with me.
- Together the bare price goes from 10.25 to 10.70 (alike) and from 10.33 to 10.77 (by area).
- With the old law, or large m, F is nearly straight in L(L+1), D does not care about the shares, and nothing shows. That is why his old-law tests passed.
- At the SAME price and the same costs the ring energies agree (alike, m = 0, 1, 2, 4: his -21.95, -23.77, -25.79, -28.61; mine -21.81, -23.72, -25.76, -28.60). The fault sits in the price, not in the ring sum.
- His stated error for "other parts of the price" at m = 0 was 0.2. The slip is 0.45.

## My road
Swapping like walls leaves the voxel the same, so the near and far halves of n lit walls are a four-way oscillator (n, l = 2j). States without turning are |n,l> only. The 48 orbitals of the ends are a second group of the same kind, with a lone half on 2 n1 (1-n1) = 9 percent of them. F(L) is then a plain number and nothing is cut among the walls: 64 states for walls alone, about 15,000 with the ends, 374,000 with two sorts of wall. The electron's half is put on the same star, all orders. Sea costs come from my own determinants (box of 3 cells a side; 4 cells moves them by less than 1 percent).
Dark side: one wall with up to 7 pairs, two and three walls at a voxel solved exactly with the spins in full.

## Own numbers (price set anew on each line)
Dark includes his small terms for moves and three walls in a row (-0.07 to +0.28).

| walls | m | price | rings | dark | lead | his price | his lead | strict ring limit less dark, at my price |
|---|---|---|---|---|---|---|---|---|
| alike | 0 | 10.70 | -19.9 | -18.65 | 1.3 | 10.25 | 2.7 | -1.4 |
| alike | 1 | 10.78 | -23.3 | -20.9 | 2.4 | 10.67 | 2.8 | 0.0 |
| alike | 2 | 10.87 | -25.7 | -22.6 | 3.1 | 10.85 | 3.3 | 1.1 |
| alike | 4 | 11.05 | -28.6 | -24.5 | 4.1 | 11.05 | 4.3 | 2.6 |
| alike | 8 | 11.30 | -31.3 | -26.0 | 5.3 | 11.30 | 5.4 | 4.4 |
| by area | 0 | 10.77 | -25.2 | -22.3 | 2.9 | 10.33 | 4.6 | 0.5 |
| by area | 1 | 10.84 | -28.5 | -24.9 | 3.6 | 10.72 | 4.2 | 1.5 |
| by area | 2 | 10.92 | -30.9 | -26.8 | 4.1 | 10.89 | 4.5 | 2.2 |
| by area | 4 | 11.08 | -33.8 | -28.9 | 4.9 | 11.08 | 5.0 | not redone |
| by area | 8 | 11.31 | -36.5 | -30.7 | 5.8 | 11.31 | 5.9 | not redone |

(Last column: positive means the strict limit alone puts the rings lower.)
Old law, same code: price 10.64 bare = 12.32, rings -27.51, L(L+1) 4.34 (alike); 10.72 bare, rings -32.80 (by area; T taken from his ratio).

Alike, m = 0, what moves the lead of 1.3: sea costs -15 / +15 percent 1.7 / 0.9; price +0.15 gives -0.4; the voxel sum leaves out some gain (his tests: 3 to 15 percent of 3.4), +0.1 to +0.5; dark 0.2. I put it at 1.3 +- 1.0.

## Upheld
- Strict ring limits at his prices: mine -19.12, -21.36, -27.08, -30.46 (m = 0, 1, 4, 8 alike). Same to 0.01.
- Product state: same to 0.002 at all ten points.
- Dark values: same within 0.2 at the same price.
- Shares of a pair on a dark wall: 0, 1/2, 1/2. By hand: triplet times singlet has turning one in all, so it cannot split into nought and nought.
- Tangent argument, and one p of price moving the lead by about 3 at m = 0 (mine 2.8).

## Looked for and not found
Terms counted twice between voxels (walls one by one are taken off 14 at a voxel and put back 7 a voxel: right). A wrong zero. Different prices on the two sides. F applied to means. Old-law pieces left in that matter. Costs of the sea that do not add up: they grow 10 to 17 percent for 3 to 6 shut walls, but so few walls are not open (0.2 a voxel) that this moves the ring energy by less than 0.02.

## Not checked
Star clusters beyond one voxel. The by-area pull T is his ratio times my alike value, not solved anew. Number swings of the ends (allowing them lowers the m = 0 rings by another 0.1 to 0.3 and the price by 0.05; part of that is already in the sea price). Q3.
