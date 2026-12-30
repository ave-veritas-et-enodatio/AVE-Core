# Attempt to refute the check of the fall (ANSWER, F1 to F10, FA-C1 to FA-C5, NEXT)

Own code: clip.c + cl.py (cells by cutting polygons, no hull; light by a trial state that counts every wave, so a true bound from above). Agrees with the
authors' net on known numbers: 11.82, 11.65, 1.071, -4.652, -3.732, and on a random foam to 7 digits for springs, plain and electron-like.
rep.py = the authors' net with the light repaired (only the n gauge waves left out). Nothing stepped in time.

## Bulk: is there a bowl? (t_long.py, t_long111.py, t_bulk.py)
Energies only, no slopes. Long boxes along the cube's edge give the checker's counts: 13.0/20.0/29.4 | 18.7/24.6/34.6 at 4 cubes, 11.6/17.4/24.9 | 17.6/22.4/29.8 at 8.
Endless limit worked directly with one voxel: a slow wave has two fields, the generators' spacing and the rooms' spacing (weights slide the rooms).
  edge   11.2 16.7 23.6 | 17.2 21.7 28.3    (checker carried on: 11 17 23.5 | 17 22 28)
  face   10.9 15.7 21.1 | 16.7 20.5 25.2
  corner 10.6 15.1 19.6 | 16.3 19.6 23.1    <- softest; the checker did not try it
Direct box along the corner, 36 voxels, wave 13 sides long: 10.8 15.5 20.4 | 16.6 20.1 23.9. So ALL SIX ties fall short of 24, gap .3 by a hair (a few per cent; light is a trial state).
Reading that saves the note: weights alike (ordinary cells, rooms go with the middles): 43 53 53 | 24.5 31 39 in the endless limit. There a bowl exists. But the note frees both numbers, so by its own terms F1 stands.
Slide, 32 voxels, tie .5 by area (t_slide.py, t_slide2.py): room .95 -0.18, .8 -2.7, .6 -9.9, .4 -19, .2 -78, .1 -1657. No climb. 20 of 32 rooms under half, one grows to 4.
Q984 "holds, 31 and 39 borne over long stretches": the softest long stretch bears 10.6 and 16.3 at those ties. 4/9 of the sum is one pattern (all lengths alike), not the softest.

## Rim in the box of 16 (t_states, t_valley, t_pass, t_chain3, t_map2)
All saved energies of the checker's states confirmed to 0.1 (74.1 at .28; -9.1 at 1.0; -1191.9 at .20). First wall: top 30.6 on his road, 31.6 / 29.4 / 31.4 on a straight one, ends at -20 / -23 / -21.
Whole road found with two free numbers (how far four square walls round the voxel are shut; how far its own weight is lowered). Fine steps:
  tie .3 area: top 45.0 at .58 of the width; .5 area: 31.3 at .82; .3 gap: 47.0 at .58; the voxel runs to under .1 of its width.
So an unbroken road exists with just the size of rim that the note gives (45, 20, 50 to 60). The crossing of two curves is no proof, and the note says so itself (section 9; 9DU). Bounds from above; lower ones may exist.

## Time (t_act, t_act3, t_act4, t_map2, t_age)
Inertia agrees with the authors' formula. Whole roads until the energy is back at nought:
  neighbours still, only the voxel's own weight lowered: tops 161 / 129 / 166 / 137 (.3, .5 area; .3, .5 gap), exponent 100 / 80 / 103 / 85 (104 / 86 / 107 / 90 with softened loops)
  authors' own upper valley followed to nought: 127 (.3 area); the road of the lowest rim: 108 / 88 / 109; first dip under nought (walls shut, voxel .75 to .79 wide): 25 / 22 / 26
Age e^125.7, second e^85.0, 1e-10 s e^62.0, voxels in view e^382. So an average voxel would be gone within the age at the four looser ties. 1e-10 s is not shown.
The checker's 378 is a very loose bound and "either side of 126" is wrong.
e-fold in the box of 16: .39 and .57 beat at the trial's ties, .26 and .49 in a longer box.

## Why no floor (t_tiny)
Tie .812 at a corner: own part r S/V = 6.00 over the width, found -6.0; gap -7.37. Tie nought: +98 (.3), +276 (.05), +179 (.02). Tie .1: falls only under about .06. Light there is bounded, plain goes as one over the root.
So one single electron-like kind is enough for the fall; 28 against 96 plays no part for one tiny voxel. At tie nought the wafer states rise too (+224 at .2).
Other counting rules on the wafer road, tie .3, widths .4/.28/.2: one place each -99/-332/-1192; cut at 12 -160/-179/-84; with room +186/+417/+753. On the authors' states the cut gives +656 at .17.
A cut ends the endless fall but does not bring the even size back: the voxel sits 100 to 440 beats lower at a third of its width.

## Shape (t_draw, t_draw2, t_rim, t_flat)
Face diagonal confirmed: top 41 / 59 / 68, 20 times -165 / -99 / -63, 40 times -266 / -159 / -98.
NEW and nearer: along the cube's EDGE the authors stopped at 1.22 (+27). At 1.26 the lattice is the close packed one with 12 walls: -29 beats at EVERY tie, rim 27.7 at 1.222; 2 times -38, 20 times -271 / -220 / -194, 40 times -444 / -358 / -313. Points 4, 6, 8 agree.
Their own list has the 12 wall pattern 28 beats under Kelvin's foam. Corner: 2.5 times the same -29, but behind a high rim (cubes).
Pressed: no way out by area, confirmed; "second valley" is false: +40 / +49 / +53 at .314, not -39 / -30 / -27.
Own waves against drawing along the edge: 26 / 21 / 18 at 20 to 40 times (note: 14 / 9 / 6 in boxes; its total 30 / 24 / 15), more at 3 times (36 / 32 / 32), and none closes the step to 12 walls.

## Light solver (t_light, t_states)
Random foam: kept 211.40 with 17 waves dropped (16 allowed), same state whole 219.9, true best 214.39. low_A5_450 -51.6 -> +13.9; low_A3_450 37.0 -> 76.4; back_A5_60 -184.6 -> -129.3; exact_A3_080 -67,626 -> -67,315. The headline fall does not hang on it.

## Fall safe against light (FA-C4)
All light of the even box is 12 x 186.4 = 2,237 beats. States at -10,000 and below stay under the even foam even if light were nought there.

## Pebble (F9)
With neighbours still the voxel falls all the same (-47 at .385, -173 at .34, -203 at .21), so "needs nobody else" stands. Where the energy goes was not worked.

## Source (F10)
gr-qc/9704079 abstract: measure in two directions, averages of high powers of lengths do not exist, spikes. The note does say "in sums over the lengths, in two directions". Only "the same kind" is too strong.
