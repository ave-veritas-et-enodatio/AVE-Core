# Independent check of the shrinking voxel, the flat voxel and the drawn-together pair (Q987, Q988, Q989)

Order kept: test note -> own code and own_verdict.md -> saved scripts and outputs (own_verdict.md then extended for the weaker ties) -> result note -> section 9DU.
One lapse: a few of my early light checks ran without the one-thread limit for some minutes; repeated with it.

## Main answer
1. The BOTTOM is open under the rule used: right. A tiny voxel at a corner sinks as -5.98 (tie .81 by area) and -7.34 (tie .70 by the gap) over its width for each kind.
2. The BOWL is not there in a large vacuum for five of the six ties. How many electron-like waves the 12 and the 4 bear, place and room both free, in boxes 2, 3, 4, 6, 8, 12 cubes long:
   | tie | 2 | 3 | 4 | 6 | 8 | 12 | endless (carried on by 1/length^2) |
   |---|---|---|---|---|---|---|---|
   | area .81 | 18.9 | 14.5 | 13.1 | 12.0 | 11.7 | | 11 |
   | area .5 | 30.2 | 22.6 | 20.0 | 18.1 | 17.5 | | 17 |
   | area .3 | 48.6 | 34.4 | 29.4 | 26.1 | 25.0 | 24.2 | 23.5 |
   | gap .7 | 21.2 | 19.7 | 18.8 | 18.0 | 17.7 | | 17 |
   | gap .5 | 28.5 | 26.4 | 24.6 | 23.0 | 22.4 | | 22 |
   | gap .3 | 37.3 | 38.0 | 34.6 | 31.1 | 29.9 | 29.0 | 28 |
   (6 instead of 4 cross points and 2 along change the third digit only.) The box of 16 has only the first column, the box of 54 the second.
   Slide in small downhill steps, 32 voxels (4x2x2 cubes), tie .5 by area, from the softest pattern: smallest room .95 at -0.1, .8 at -0.6, .6 at -5.5, .4 at -17, .2 at -56, .1 at -880 beats. No climb at all.
   At .81 and .70 the same in the box of 16. In that soft pattern a cell's middle and its own number "place" move opposite ways. Who demands that place IS the cell's middle has fewer free numbers; the result note leaves both free, as I did.
3. The RIM "where two valleys cross" (45 beats at .53, 20 at .52) is not a rim.
   - Box of 16, tie .3 by area. The lower valley the note used (their file low_A3_480, 42.4 at width .495, energy confirmed) keeps CLIMBING when followed down: 46 at .47, 55 at .41, 65 at .35, 74 at .28.
     The notes' lower values further down (37.0, 38.2, 38.6 at .46, .43, .41) come from the fault in the light solver (below); the same states have 76, 69, 87.
   - Another valley, the one that really falls (wafer, 110 walls), lies at -9 at full width, -28 at .9, -63 at .6, -99 at .4, -202 at .32, -1192 at .2. It is under the even foam's curve at every width, so "where the curves cross" would put the rim at full width. The criterion says nothing.
   - Road from the even foam found with a chain of states: a small square wall between two second neighbours closes. Top 31 beats (bound from above for that pass), smallest voxel still .91 wide; behind it -5 to -20. That is not a shrinking voxel.
   - Whole road to the falling valley: more such walls to close, tops of 100 to 194 on roads not smoothed to the end. The pass is not pinned: not under 31, not known above.
4. TIME. Age of the universe = e^126 beats at 3.5e-29 m, one second = e^85, voxels in the part we see = e^382. Not one of them lost: exponent over 508; an average voxel lasting: over 126.
   Without a bowl there is no waiting: e-folding 0.4 to 0.6 beat at the trial's ties. With one (gap .3; area .3 in the small box): their e^23 to e^60 stops at the crossing point, leaves out the way from one valley to the other and the way down. Closing the first wall: 27. The one whole road I have: 378, not smoothed and with springs for light, so a bound from above only. So neither "10^-10 s" nor "no voxel would be left" is shown there.
   A formula along one road with the full inertia is right in kind. It gives a bound from above only for a road that runs all the way to nought.
5. WHY no floor. One voxel: the tie on the tiny cell itself, 2 x tie x surface/(2 room). The hop dies out (as the root of the width), light and the plain waves only push up. At tie nought a round tiny voxel does NOT fall (sum against the 16 cells alone +98 at .3 of the width, +276 at .05, corner); at tie .1 only under .06. The list is 28 against 96 in both cases.
   So the note's "because ... 28 bosonic against 96 fermionic states" is not the reason for the collapse of one cell. It is the reason for square-stacked boxes (-12.8 over the thickness without a tie). In Kelvin's foam pressed flat, by area, the same 28 and 96 give a RISE.
   Hand-made part: one place for each electron-like kind in every cell however small. Same states, other rules (24 waves, tie .3, wafer road, width .9, .6, .4, .32, .24, .20):
     one place each                -28 -63 -99 -202 -599 -1192
     electron-like go with room    +91 +63 +186 +318 +549 +754
     smooth cut above 12 over s    -47 -66 -160 -227 -91 -84
     smooth cut above 8            -62 -68 -178 -166 -91 -78
   With a fixed shortest wave the fall ends and turns round. So "no floor" is a property of the counting rule. The sign of a quartic divergence is itself no fact of nature: it hangs on how one cuts off (standard).
6. AFTERWARDS. Not stepped in time, so where the energy goes is not worked. What can be said: with a sum over nought each voxel lost frees 4/3 of the sum (43 to 125, confirmed), so coarsening goes on. In the slides one voxel grows to 4 or 5 rooms while many shrink together: collective, not one alone.
7. PRESSED FLAT (Q988). Boxes: -36 over the thickness, no rim (confirmed, closed sum -35.9). By the gap: rims .4 to 25 on my roads, then -1/thickness^2 (confirmed). Kelvin's foam by area: no way out (confirmed on 5 axes for pressing).
   But the "second valley 27 to 39 beats under the even foam at a third of the height" does not exist: a solver fault. Correct at height .34, .314, .266, .24: +50 +39 +22 +16 (tie .81), +60 +51 +40 +37 (tie .3).
   DRAWN OUT along a cube's face diagonal, Kelvin's foam by area HAS a way out, and the note says it has none (its runs drew only along the edge to 1.22 and the corner to 1.55 times, and an irregular foam to 12).
   Beats a voxel from the even foam, ties .81 / .5 / .3: 2 times +18 +21 +22; 5 times +41 +59 +68 (about the top); 8 times -23 +7 +23; 10 times -61 -25 -4; 20 times -165 -99 -63; 40 times -266 -159 -98, still falling.
   The authors' own library gives the same where its rounds settle (+41.0 +58.7 +68.0; 20 times -165.5 -99.3 -62.6). So shape has no floor by area either, with every room kept.
8. PAIR (Q989). By the gap -34.5 over the distance, rim .4 (tie .70); by area only up. Confirmed.

## The fault in the light solver (hd_lib.lightw / lightbest)
Loops near a tiny wall are softened by exp(-shake/2). The solver drops every wave whose squared frequency is under 1e-10 of the highest. A softened wave falls under that line, its shake is not counted, the loop looks quiet, stiffens, and the wave returns: the rounds never settle (59 of 59, 149 of 149), and "the lowest is kept" picks the round in which waves were missing.
The same trial state with no wave left out is 3 to 40 beats a kind higher. So those numbers are NOT upper limits as section 9 says. Pressed foam .314: kept 13.31, same state counted whole 24.5, best settled 19.8. Lower valley .46: kept 6.52, whole 18.2, best 9.80.
Hit: low_A3_450, 420, 380, 280; low_A5_520 (-15.0 -> +5.2), 480 (-16.5 -> +14.6), 450 (-51.6 -> +13.9), 420; back_A5_60 (-185 -> -129); back_G3_60, back_G5_60; four rows of flat_edge by area. States with no tiny wall agree with mine to 0.1.

## Lines: could they have failed?
Q987 rim, place and time: yes, and all three fail or are not shown. "Runs to nothing", -c over width: no, once every cell carries a place and a tie. Q988 by area: yes; pressing fails for foam, drawing out along 110 works as fixed, with a rim of 41 to 68 instead of 2 to 40. Boxes: arithmetic. Q989 by the gap: hardly; its rim could have been large.

## Directly verified / inferred
Verified by own code: springs 41.80, 1.54, -6.22, -11.84; levels 11.82, 1.07, -4.65, -3.72; 45 and 22; 74 and 99 at .47; -5.98, -7.34; counts for six box lengths; slides; valleys at tie .3; solver fault with the authors' own library; pressed foams; boxes; pair; other counting rules on fixed states.
Inferred only: the endless-box figures; that the bulk behaves as the longest boxes; exponents above the first wall (one unsmoothed road).
Not checked: own waves (Q991), rows, lines for gravity's inertia, ties .3/.5 by the gap beyond counts and a few states, the pass at .3 by the gap, Weaire and Phelan's foam.
Sources: gr-qc/9704079 opened: it is about the measure of sums over lengths in two directions, not an energy without a floor; "the same kind of runaway" is a likeness.

## Faults
F1 high: title, "In short", section 3: a bowl with a rim. Only in short boxes for five of six ties.
F2 high: section 4, picture, living 9DU: rim 45 at .53, 20 at .52, downhill from half to a third. The crossing is no pass; the valley used climbs on to 74; tie .5 has no rim in 32 voxels.
F3 high: section 4 table, Q988, Q989: "no way out" by area for foam, "a floor in shape". Drawn out along 110 it falls without end.
F4 medium: light solver leaves waves out; the "second valley" 27 to 39 beats under is false; "also an upper limit" is false for such states.
F5 medium: e^23 to e^60 and 10^-10 s.
F6 medium: "because 28 against 96" as the reason for the collapse of single cells and as "what makes the bottom open".
F7 medium: that every cell carries one place for each electron-like kind however small is listed as put in by hand but not named as what decides the missing floor.
F8 medium: counts 16 to 39 "still fall a little"; 17 to 42 times. In long boxes 11 to 28, so 24 to 60 times.
F9 low: the fall "sends its energy off as light" and "needs nobody else": not worked; own states show neighbours falling with it.
F10 low: the cited spikes are a matter of the measure, not of an energy.
