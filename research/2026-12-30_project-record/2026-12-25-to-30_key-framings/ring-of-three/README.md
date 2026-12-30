# Does a row of whole units close round three voxels?

2026-12-26, 06:31Z. Own check by the thread that keeps the framings doc, for question 258. Paper only, not told to Grant from here. It goes over
the deciding step in `/mnt/project-files/row-end/second-reading.md` with other code, and by hand.

Run `python3 -I ring_of_three.py` (2 s). Output in `ring_of_three.txt`.

**Result: the second reading's table holds.** Sum of all orders over the sum of their sizes:

| Ring | Row ends in | No exclusion | Exclusion |
|---|---|---|---|
| 3 voxels | 1/2 | 0.000 | 1.000 |
| 3 voxels | 1 | 0.49 to 1 | 0.000 |
| 3 voxels | 3/2 | 0 to 0.02 | 0.92 to 1 |
| 4 voxels | 1/2 | 0.5 to 1 | 0.02 to 0.6 |
| 4 voxels | 1 | 0.03 to 1 | 0.03 to 0.9 |
| 5 voxels | 1/2 | 0.000 | 0.001 to 0.2 |
| 5 voxels | 1 | 0.5 to 0.9 | 0.000 |

**By hand, one unit a voxel.** Wall f first, then forward: -2 n(f).n(f-1). Then backward: +2 n(f).n(f+1). Every order has a partner, the same walls
taken in reverse. The two pass the same places, so they cancel whatever an end costs on each of the three voxels (tried with prices spread by 30 percent).

**The sign is in print.** Pollmann, Berg, Turner and Oshikawa, https://arxiv.org/abs/0909.4059, section III.B: a ring with an odd number of whole units
is odd when it is turned over, for S = 1 and every odd S, and even for S = 2. Each link has S bonds, and a bond changes sign when its two ends trade places.

**What it does not say.** Rings of four go the other way, so it is the seams that ask for exclusion, not any net. Nothing here supplies the minus: it is
still put in by hand. Walls with a head and a tail are left out.

**Energy ledger.** In: two ends at 14 steps each, paid back in full when the ring closes. Stored: a unit on each of the three voxels, 903 J each at 3.5e-29 m,
of which a contact has to give back 644 J at every wall, and nobody pays that. Out: nothing. A sign costs nothing and gives nothing.
