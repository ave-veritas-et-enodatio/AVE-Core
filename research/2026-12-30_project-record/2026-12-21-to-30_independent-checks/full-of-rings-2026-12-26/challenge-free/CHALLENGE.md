# Challenge of the check of section 9PL (part "free")

Everything below is from my own code in own/ unless said otherwise. Sampling at rest only, nothing followed in time.

## Decisive new number: how much margin is left if the filling is weak
own/strands.cpp, strands2.cpp: whole-number lines on Kelvin's foam (54 voxels, checked on 128), cost e n^2 with the note's costs (3.14 and 6.41 hops,
halves paid; dearest 3.69 and 8.08), the full soft ring energy x(4 - cos f - 3 cos f/3) with x = 10.43 hops, and pairs J(1 - cos 2 theta) a wall.
Checked against small swings in slices (0.0589 sampled, 0.0587 by formula). First version froze at J > 0 and at fine slices (whole turns could not form);
strands2 has smooth windows for that, and J = 0 then agrees at two slice widths. Numbers of the frozen runs (J_scan*.txt, J0_slices*.txt) are not used.

| pairs, hops a wall | ring current could be weaker by |
|---|---|
| none | 6.5 (dearest costs 4.9) |
| 0.05 | 6.5 |
| 1 | 8 |
| 3 | 11 |
| 5 | 16 |
| 10 | over 30 |
| note, two states a wall | 17.7 (dearest 13.7) |

- So 14 to 23 needs some 5 hops a wall. With 9CM's twentieth of a hop it is 5 to 8 (6.5 and 4.9, times 1.3 at 1e-31 m).
- No leash at the real strength with no pairs at all: the mark for two free ends stays at 0.36 to 0.38 on 54 and 128 voxels, and drops to nought beyond 6.5.
- Published: charge-1 loops keep the perimeter law at weak push whatever the strength of charge-2 pairs (arXiv 2602.21679, theorem 1.3c, read through a page reader; cubic net).
- Four strands with no filling: the push grows strong at 8e-10 hop (with known quarks and leptons) to 2.5e-7 hop (strands alone), one loop. The pairs only have to beat that.
- Cross-check: 8/g^2 = 22.6 against 10.2 for the change on the cubic net (hep-lat/0006016), squared 4.9.

## The change itself
own/z2.cpp (other method than the checker's): alike walls, crossing at 0.2545 to 0.2555, ring move 0.24 to 0.71 there, two-end mark 0 to 1. Note's costs: crossing at 1.068 hops, margin 17.1.

## Who pays
- Both zeros reproduced: 98,911 J and 7,063 J (dearest 91,866 and 8,614).
- NEW: both are numbers of a table with two states a wall. The strands as the note takes them have fifteen fields; half a quantum in each wave is 27.5 hops a voxel a field (own/waves.py, foam's own
  capacitors and coils), 412 hops = 186,000 J. All dark, in full: 501 hops = 226,000 J. Difference some 40,000 J (small swings, rough). So neither "83,000 to 92,000 J less" nor "7,000 to 8,600 J up" is the strands' number.
- What survives: the row's length costs nothing, whatever the zero.

## Contacts
- Two units a voxel: 0.600 U; three: 0.571 U; row at U/2: 270 J. Right. But "one unit" is put in by name in 9PJ section 3 and "where rows do not cross" stands in Q2117 and section 5 of 9PL. Missing in section 1, table, ledger.
- g = 1/3: octahedron -0.8432 J, six square walls lit exactly -1 J a voxel (pays from J = U), row -2/3 (pays from 1.5 U). The note compared with 2/3 for each wall.
- Best all-lit pattern -3.667 has one wall a voxel at +0.98 to +1; those dark: -4.65 to -4.67.
- Contacts that store: 62 to 69 J at 5 times, 25 to 27 J at 15 times, 19 to 21 at 20 times. Never nought. With the ends' own hold of 5 to 7.6 J the row would be free from some 13 to 20 times on (same measure as the note's; that the units follow is not shown).

## Factor of two
Bit-string tables: one wall -0.324555 (one kind), -0.649111 (two kinds), formula -0.649111; ring of three -1.081841, -2.163682, -2.163682. 9PJ section 5 says it in words: "Mine has two kinds and gives 0.17 to 0.18".
Holds 5.0 to 7.6 J. Needed: 15.2 J for a 59 J leash, 8 to 10 J for the 31 J one. No other script uses exclusion() with a second factor (grep).

## Ways
Many numbers with soft rings: closed here. Crossed vacuum at 1/3: open, and nothing hangs on it. Filling's cost: 3,000 to 8,000 J a voxel of half quanta for 5 hops a wall (small swings), the pairs' own binding stays open.
