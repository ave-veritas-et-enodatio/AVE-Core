# Own verdict, written before any script, output or result was opened (only the test note was read)

Own code: fallib.py (net from the lifted hull, slopes by formula), light2.py (light with whole lines = best Gaussian state, a bound from above),
cons/slide/sym/vols/flat/box/tiny/two/inert/act/rules.py. Known numbers of the test note reproduced: light 11.82 (springs), plain 1.07, electron -4.65 / -3.72 a voxel;
springs 41.80 (springs) , 1.54, -6.22, -11.84; places give way 44.9 / 21.9 (16 cells), 44.9 / 21.2 (54 cells); one voxel shrunk, neighbours still, width 0.47: +74.1 / +98.9;
tiny voxel at a corner -5.98 / -7.34 over its width. So the definitions are the same.

## Q987
1. THE START IS NOT A HOLD. With every voxel's place AND room free, 24 electron-like waves, the even foam is a saddle, not a bowl. It gives way at n = 19.3 (area) and 21.6 (gap)
   in a box of 16, at 14.9 and 19.6 in a box of 54 (18.9 and 21.2 in the 16 box with whole-line light). Six downhill patterns by area in the 16 box, omega^2 = -5.9, e-folding 0.4 beat; gap -2.9, 0.6 beat.
   Slid down from a shake of 0.004 in small steps, energy falls at every step: -0.05 at room 0.8, -0.5 at 0.6, -5 at 0.4, -20 at 0.2, then without end. No hump. 11 other starts by area, 6 by gap: no bowl found at 24.
2. ONE voxel shrunk, the other rooms kept alike, places free, by area: 0.00 at start, -0.03 (0.8), -0.26 (0.5), -0.97 (0.3), -8.5 (0.1), -65 (0.02) in 16; -0.11, -0.86, -2.3, -10.7, -44.8 (0.03) in 54. No hump
   by area at 24 even with a holder that keeps the others alike. The single voxel's size spring at 24: +0.2 (16) and -3.6 (54) with places free; +27.5 / +22.7 with places nailed.
   A hump of 40 to 110 exists only with neighbours nailed (74/99) or with fewer waves (n=12, area: 62 on the straight road at width 0.27, a bound from above for the pass).
   So as worded ("climbs a hump of 40 to 110 by area") : WRONG for a foam that is free; "then runs to nothing": right.
3. No floor: c/w with c = 24 x 5.98 = 143 by area, 176 by gap at a corner; all of it is the tie on the tiny cell itself, 2 x r x S/(2V). Hop dies as sqrt(w), plain and light only grow as w^-1/2 or stop.
   At tie 0 no fall for a corner or edge cell (+98 to +276 and rising); tie 0.1: from about 0.05 of a width. A wafer falls even without a tie once light's walls are frozen, with a hump of ~1000.
   So the bottomlessness is made by: one site for each kind in every cell however small AND a tie that goes with wall/room. If waves above a fixed 8/s do not count, the same road ends after -45 beats: finite.
   If waves go with room it goes up by more than 100. So it is about one counting rule, not about "what is known to push". The sign (28 up, 96 down) is standard for one plain cut-off, but quartic terms depend on the cut-off.
4. Time: with no hump there is no waiting time at all: a few beats, 1e-37 s. exp(20..80) is not the answer. For a hump of 62 (n=12) the road alone up costs an exponent of 71, inertia nearly all light's.
   Age = e^126 beats, one second = e^85, voxels in the seen universe e^382; none lost needs an exponent over ~508.
5. All or one: each voxel falls by itself in the last stage, but the start is collective (one grows to 4 to 5 rooms, neighbours shrink). With a sum over nought every voxel lost pays (4/3) sum = 44 / 73 beats: coarsening goes on.
## Q988
 Exact boxes: -99 for cubes by area (not +30!), pressing goes downhill from the first step, -36 over thickness; no hump. Gap -33 over thickness squared. OK for boxes.
 Kelvin's own lattice pressed along 001, 111, 110 by AREA: never comes under its start. 001: 32.7 -> 99 (0.4) -> 45 (0.2) -> 64 (0.1) -> 136 (0.05), rising as +8.6 over thickness; 111 rises all the way (787 at 0.05); 110 92 at 0.05.
 Reason: staggered stacks have 7 walls a cell, light has 6 shakes a cell and not 2. "Ordinary space across it, 28 up" holds only for stacks that sit square on each other.
 Drawn out along 110 by area: +42 hump, under start at 10 times. By GAP all roads fall, humps 0.4 (press 111), 2 (draw 110), 25 (press 001).
 So "by area -30 to -42 over the thickness" WRONG for Kelvin's lattice pressed, right for boxes; hump 2 to 40 mixed.
## Q989
 By gap two centres with all rooms kept: hump 0.4, then -34/D for the pair, holds (at 24 waves places are over the edge anyway). By area rises to +558: no way out through place: holds.
 "Known waves make a bowl": NOT a bowl at 24 when place and room are free together, by either tie. "no floor": yes under the one-site rule.
 "holding the one does not hold the other": by gap yes; by area with rooms kept I found no way down by pressing Kelvin's lattice, only by drawing 110 very long or for boxes.
Could it have failed? Q987 hump and time: yes and it does. Q988 by area: yes, does for Kelvin's lattice. -36/h, -6.0/w: arithmetic. Q989 place by gap: follows from area over gap, hump could have been large.

# Added after reading scripts and outputs, before the result note
The scripts look for a hump at WEAKER ties (.5 and .3) because at .81 / .70 they too find none (shrink_free: A .812 falls at the first step; springs: 19.7 and 21.9 borne with both free).
Own check of the weaker ties, all four numbers free, box m cubes long (2m voxels), whole-line light: electron-like waves borne by the even foam
  q=1/2: area .5 30.2, .3 48.6; gap .5 28.5, .3 37.3
  q=1/3:        22.6     34.4          26.4     38.0
  q=1/4:        20.0     29.4          24.6     34.6
  q=1/6:        18.1     26.1          23.0     31.1
  q=1/8:        17.5     25.0          22.4     29.9   (q^2 to nought: about 16.8, 23.6, 21.6, 28.4)
So at a tie of .5 (either kind) the even foam is NO bowl at 24 waves once the box is longer than about 3 (area) or 5 (gap) cubes; at .3 by area it is on the edge. The box of 16 hides it: a short box allows only short waves.
Slide in a box 4 cubes long, area .5, from the softest pattern at -0.005: -0.05 at room .9, -1.6 at .6, -6 at .3, then without end. No hump.
So the humps of 29 (area .5) belong to a box of 16 voxels, not to the vacuum.
