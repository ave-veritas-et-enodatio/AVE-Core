# Does an end that walks leave a trail, if every wall swaps a line's two wires? Second working of point W6

By the thread "Document the key vacuum framings", December 26, 07:28Z to 07:38Z, asked for by the independent check (`/mnt/project-files/independent-audit/two-wires-2026-12-26/CHECK.md`). Own code, on paper. One hop is 452 J at a voxel spacing of 3.5e-29 m.

**Yes, and it never ends.** Each six-sided wall that the end crosses keeps 51 J, each four-sided one 153 J, with each wire as strong as 1/137.

1. **By hand.** A wall has two links, wire 1 to wire 2 and wire 2 to wire 1. A coil round a seam of three walls only closes after two rounds, and it raises both links of each wall alike. So the difference of the two never moves. An end that crosses changes it by one. Add the difference up over any region: walls inside count twice, so a region with one end in it always has an odd difference somewhere on its skin. The trail can only stop at another end.
2. **Tried** (`trail.py`): box of 128 voxels, a walk of 400 steps, then 20,000 coils fired at random. The difference changed on no wall, the sum on 863 of 896. It's odd exactly where the walk crossed an odd number of times. All 2,000 random regions with one end in them have an odd difference on their skin.
3. **Energy, counted in full** (`trail_energy.py`, `five.py`): one corner 83, 140, 185 J after 1, 2, 3 walls, as in the check, against 64, 77, 64 J with walls that keep the wire. Five voxels: 78, 130, 182, 248 J after 1 to 4 walls.
4. **What the number is.** Half the field energy of two ends one line apart, plus half a line's energy on each wall crossed. That fits the full counts to within 0.1 J. So larger boxes need no count.
5. **Larger pieces** (`boxes.py`, up to 4,394 voxels), six-sided walls in a row: 61, 114, 166, 217, 268, 319, 370, 421, 473, 524 J after 1 to 10 walls. With walls that keep the wire it levels off at 26 J, light's own field round two ends.
6. **If the one light that is left has to have the strength 1/137,** each wire has to be twice as strong, because an end feels only half its field. Then all of it doubles: 102 J for a six-sided wall, 306 J for a four-sided one.
7. **Can the ends' own coming and going free it?** They close rings over four walls by themselves. In a small model with one light electron on Kelvin's foam (`own_loops_inf.py`: plain crossing, a pair made with the half turn, price 14 steps) a half turn of the difference's phase on one wall costs the filled vacuum 0.24 of a step. With steps of 194 J, which light's speed asks for there, that's 47 J. On a cube net a trail melts when that is four times the trail's energy a wall (from the known self-dual point of the simplest such net, by hand). Here it's 0.3 to 0.9 times. So no. Steps some 4 to 13 times stronger could do it.
8. **And that wouldn't help an electron.** If line ends are free of the trail, ends of the partner line hang on one instead (second reader, by hand; gone through here). An electron is a line's end beside its partner's end, so one of its two parts hangs on a string either way. Not covered: a vacuum filled with something that carries both.

**Energy.** In: whatever pulls the end pays 51 J for each wall. Stored: the same, on the wall. Out: nothing, unless the end walks back the same way. An electron at rest has 8.2e-14 J.

**Not covered.** Trails of partner lines on seams that swap. A gyrator in the wall: by the check's own renaming it's a plain swap of two copies, so the same count should hold, not worked here.
