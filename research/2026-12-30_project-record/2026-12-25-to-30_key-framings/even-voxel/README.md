# A voxel, or a corner of the foam, that only counts half units in twos: the simple numbers worked again (question 259g, section 9PP)

Own scripts of the thread "Document the key vacuum framings", 26 December 2026, 15:15Z to 19:45Z. Written before the independent check had reported and
kept back until it had, not copied from the authors. A second look at single numbers and no check of the whole. No person has read it. Planck's constant,
light's speed and the voxel distance (3.5e-29 m, the widest) are put in. Paper sums, nothing stepped in time.

One pair on a wall = 194 J (walls alike) or 199 J (by area). One pair on a seam = 1,770 J. Steps 0.85 of a pair over a wall, 0.75 along a seam.
Two more half units cost nothing in the first four rows.

| script | question | here | authors (9PP), check |
|---|---|---|---|
| uniform.py | Kelvin's foam without end, walls alike: gain from the electron's own flicker, all signs right | 1.495 pairs a voxel, 290 J | 290 J |
| uniform.py | the same, all signs wrong | 1.018, so 0.476 pairs higher | 0.48; 0.476 |
| uniform.py | the same two by area | 1.704 (339 J) and 1.241, so 0.463 higher | 340 J; 0.46 |
| search.py, twist.py, area.py | does any pattern with wrong signs lie lower? 54 and 128 voxels, chance starts, downhill | none found; signs at random 0.335 pairs higher | none; 0.34 |
| ../corners/price_corner.py | what two more half units may cost a CORNER, electron alone, rough sum | 631 to 715, 190 to 214, 143 to 161 J for the three ways to make a pair | 500 to 680, 190 to 200, 140 to 160 J; 680, 190, 140 J |

Run `python3 uniform.py`, `python3 twist.py 3 5 4` (voxels a side, seed, starts) and `python3 area.py` from this folder. `price_corner.py A 5` (or B, C) runs from `corners/`.

**Energy, two vacuums compared, widest voxel.** In: nothing, if two more half units cost nothing. Out: along the seams 860 to 4,300 J a voxel more from the electron's
own flicker than with signs at random (authors 900 to 4,100), on the walls 290 J (340 by area) against walls that are all shut. Stored: that much less.
Nobody goes from one to the other, so nobody pays.

**What it doesn't show.** That no pattern lies lower at all: the check has a floor for that on Kelvin's walls, and mirrors along Kelvin's seams. What two more half units
really cost, since nobody has measured it. And why half units fit only in twos, which is put in.
