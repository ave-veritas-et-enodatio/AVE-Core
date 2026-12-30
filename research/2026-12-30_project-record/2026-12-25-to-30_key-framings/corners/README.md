# The simple numbers of an electron at the corners of a foam, worked again (question 155, section 9CW)

Own scripts of the thread "Document the key vacuum framings", 26 December 2026, 15:08Z to 19:01Z. Written before the independent check had reported,
not copied from the authors. A second look at single numbers and no check of the whole. No person has read it. Planck's constant, light's speed and
the voxel distance (3.5e-29 m, the widest) are put in. Paper sums, nothing stepped in time.

One pair on a seam = 3/4 hbar c over a seam = 1,769 J. Steps 0.75 of a pair.

| script | question | here | authors, check |
|---|---|---|---|
| kelvin_corner.py | the net of corners, the bare half, its price | 4 r = 3 pairs, light's speed | the same |
| checks1.py | from which step on do short waves outrun light? | 0.7514 | 0.7512 |
| checks1.py | a charge stuck in one voxel keeps at least | 0.713 of its own pairs | 0.713 |
| sea.py | full vacuum under one with random signs, 24 kinds, flicker only | 1.73 pairs a corner | 1.80; 1.8 +- 0.1 |
| patterns.py | other repeating patterns of ring signs (takes some minutes) | 1.03, 2.84, 3.26 pairs higher | 1.1 or more |
| table_check.py | price if the charge goes along, both charges of a new pair in one voxel | 2.92 pairs, 5,160 J | 5,200 J |
| table_check.py | the same, any of the three voxels round the seam alike | 3.75 pairs, 6,640 J | in the authors' output, not in the note |
| table_check.py | price if the charge steps by itself | 4.34 pairs, 7,690 J | 7,700 J |
| c7.py, c7_zone.py | a new pair's charges in neighboring voxels: price 3(r + u), u = the charge's own step | 2.384 pairs, 4,220 J at u = 0.0446; the second state 4 u = 0.178 pairs up | the same (C7) |
| c7.py, c7_zone.py | a mix, 2/3 in one voxel and 1/3 for each way with one charge at the seam's end | 2.25 pairs, 3,980 J at u = 0; the next state 0.48 pairs up | 0.42 |
| price_corner.py | what two more half units may cost a corner if it only counts, the electron alone (section 9PP), rough sum | 631 to 715, 190 to 214, 143 to 161 J for pairs made in one voxel, in the mix, in neighboring voxels | 500 to 680, 190 to 200, 140 to 160 J |

**Energy, one electron, widest voxel.** In: 4,000 to 7,700 J to hold it at one corner, depending on how its charge gets along. Out: its moves win back
all of that but its weight, 8.2e-14 J, which stays stored. The match is put in by hand. The two vacua are compared, nobody goes from one to the other,
so nobody pays.

**A trap.** With no pair starting in one voxel and u = 0, the electron at rest looks fine, but a second light one sits among the shortest waves
(points H and P of the zone). c7.py only looks at rest and misses it, c7_zone.py finds it. So look through the whole zone, not only at rest.

`out.txt` and `out_price_corner.txt` have what the scripts printed. `../even-voxel/` has the same question over the walls.
