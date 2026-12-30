---
name: One voxel size for gravity and the hardest cosmic ray (test 10, result)
description: Read before work on voxel size limits, cosmic rays, light's slowing
---
# Test 10 of the plan: one size for both? (2026-12-27, 07:39Z to 08:51Z)

## Whose choice
The coordinator's pick, 07:37Z, in the plan's order that Grant was told of. Grant has not spoken on it. Paper only: NO go-ahead for runs, edits on main, a PR or a merge.

## Where
AVE-Core branch `analysis/voxel-pitch-kill-tests`: test note `77fe9e8` (Q2553 to Q2568, beside the nine parked lines Q1463 to Q1471), result and living document `4985ebff` (section 9LD, row and question 303). Scripts `.../working-scripts/onesize/` (oz_all.sh, five minutes). For Grant: `/mnt/project-files/one-size/`. Rechecked a second way by me; UN-AUDITED. Next free: 9LE, 304, Q2569.

## Words
SLOWING b: pace = top speed x (1 - b (ks)^2); over nought short waves of light fall behind long ones. HANDED ON: when a voxel moves, the field's values change as those of a field that stays where it is. HELD: they stay on wall and seam.

## Result (15 of 25 lines hold, 10 fail, my main guess among them)
- THE TWO MEET ONLY BY HAND. Gravity on a liquid vacuum: 12.2 Planck lengths at the least (all three terms matched by hand), 56 to 206 with bending alone. The hardest ray, 3.2e20 eV: 0.34 to 2.6 at the most as iron, 4.5 to 34 as lead, under 0.003 as a proton, where light falls behind.
- AT REST light always falls behind: b = 0.0266 on the liquid (60 foams), 0.0145 on more even foams, 0.0103 to 0.0145 on Kelvin's.
- ON VOXELS THAT TREMBLE the liquid doesn't decide the sign, the rule of handing on does (inertia 0.9 | 3 beats over c^2): best rule across the voxel's whole neighborhood +0.006 | +0.018; best across the nearest walls alone -0.125 | -0.040; least change in energy -0.216 | -0.075. The cleaner the handing on, the more surely light falls behind.
- HELD VALUES ARE OUT: light's top speed would double, an electron's grow by 3 to 4 per cent.
- RUNNING AHEAD is hardly a way out: the ray itself comes apart, iron leaves 28 to 16 Planck lengths (10 to 6 if quarks run ahead too).
- BY HAND: b nought to 1 part in 94 to 730 at 12 Planck lengths for iron, 1 in 1e8 for a proton; then up to 440 (proton). A voxel of 3.5e-29 m needs 1 part in 3e12 for iron.
- INERTIA LIGHT LENDS A VOXEL: the 0.9 beat used since 9WC is Kelvin's foam with values HELD. Handed on: 1.9 to 3.2 across the nearest walls, next to nothing across the whole neighborhood.
- Counts on the scorecard as set by hand, no pass. No support for voxels.

## Energy
An iron ray on voxels of 12 Planck lengths: in 51 J, stored nothing, out 28 to 41 J as hard light, 10 to 23 J arrive, no gap. The trembling holds 8 to 15 beats a voxel (7,600 to 13,900 J at 3.5e-29 m), unpaid, part of the resting level.

## Lessons
- A floor under tiny walls spoils "even fields stay even": keep it at 1e-8 of a voxel's store.
- A loss rate at the start isn't the loss over the way: follow the ray down.
- Best rule over the wide reach: conjugate gradients, one big table runs out of memory.

## Since
Test 18 (`/voxel-size-from-gravity.md`, 2026-12-28, un-audited): the 12.2 is what light's noise makes SLIDING cost on foams as they fell; on evened foams the same floor is 6.7 to 7.7. A mass at rest reads only bending: 7.3 to 12.2 with walls and light's noise, anything up to 13 or no gravity with an electron beside light.

## Next, on record
What sets how light is handed on when a voxel moves (question 303)? If least reflection (question 300) holds there too, light falls behind.
