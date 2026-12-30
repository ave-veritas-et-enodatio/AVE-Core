# Check of "hold" (Q983 to Q986, Q990, Q992 and the patterns), 2026-12-26

Order kept: test note, own code and own verdict (own_verdict.md, written 03:13Z), then saved scripts and outputs, then result note and forerunner (CHECK.md R4), then living document 9DU.
Only copies were run. Nothing was stepped in time. All numbers in beats, mean room = 1.

## What I ran
own/foam.py: own periodic power diagrams (convex hull of the lifted points), own matrices for light, plain and electron waves, light with whole lines (best Gaussian state, an upper limit), slopes by formula checked against differences to 7 digits.
hess.py + ana.py: all four numbers of a cell, Kelvin boxes of 2, 16, 54, 128, 250. longw.py, longw2.py: waves up to 22 cube sides long along [100], to 4 along [110].
relax2.py, path.py, long_desc.py: downhill walks with short steps. gen.py: Weaire-Phelan. rnd.py, rndw.py: foams of 16, 20, 23 cells from random points, evened out, brought to rest, then loaded.
patt.py, cubes2.py, nearcube.py: cubes, prisms, 12 walls, boxes, cubes a little off. flat.py, press.py: scaling, flattening, outward push.
rerun/: copy of hd_springs.py as saved, with a finer step, and with the rounding taken out.

## Main answer
With every room kept, places on Kelvin's foam give way at 45 waves (tie .81 by area) and 21 (.70 by gap), in every box. So by area the known 24 are held in place, by the gap at .70 they are not.
With rooms free too, the count falls with the box and does not stop at 54:

| tie | 16 | 54 | 128 | 250 | longest waves | same, whole lines |
|---|---|---|---|---|---|---|
| .30 area | 50.7 | 36.3 | 31.3 | 29.0 | 25.4 | 23.8 |
| .50 area | 31.6 | 23.9 | 21.2 | 20.0 | 18.0 | 16.8 |
| .81 area | 19.8 | 15.4 | 13.9 | 13.2 | 12.0 | 11.2 |
| .30 gap | 38.6 | 38.6 | 36.6 | 34.3 | 30.4 | 28.5 |
| .50 gap | 29.0 | 27.7 | 25.9 | 25.0 | 23.2 | 21.8 |
| .70 gap | 22.0 | 20.1 | 19.7 | 19.3 | 18.3 | 17.3 |

So a large even foam bears the known 24 only at the two ties of .30 (only by the gap if light has whole lines). The row of 672 asks for 22 to 56 times what is there, 37 to 56 at the trial's ties.
Sizes with middles pinned: 25.0, 24.0, 23.1, 21.4 at .81 and 32.5, 30.5, 28.2, 25.7 at .70 (boxes 16, 54, 128, 250), still falling.
Which goes first: by area the size (a long wave in which the points of the diagram and the walls move against each other), by the gap .70 place and size together.

Why (derived): the points and the walls of a power diagram can be stretched apart from one another, by g and c. Light and plain go as [(1+c)(1+g)]^(-1/2), an electron-like wave by area as 1/(1+c). With rooms and points conserved the count is 3/7 of the ratio of the levels, not the whole ratio: 13.5 instead of 31.5 at .81. The worked long waves give 12.0 to 13.

(b) Whole lines lower the counts by 1 to 7 per cent. That matters only where a count sits near 24.
(c) At 24 the even Kelvin foam is no rest at .81 and .70, box 16 on. Eight starts, two sums over wave numbers, springs and whole lines: downhill without a hump. By area a cell runs to nothing (more than 20 beats a cell gained and going on), by the gap two points meet (thousands). No new rest found.
    At .50 by area the box of 54 does the same: from a jitter of 0.02 it goes down without a hump until a cell is gone. The rim of 20 beats is there only in the box of 16.
(d) Other foams: random ones (5 at the trial's ties, 3 at the loose ones) give way at 12 to 16 at .81 and .70, at 16 to 24 at .50, at 28 or more at .30. Weaire-Phelan, box of 8: between 16 and 20 at .81 and .70, 24 to 30 at .50 area, just under 24 at .50 gap.
(e) 4/9: exact by area, if points and walls stretch alike. By the gap the tie holds a fixed length, and the electron's spring is 1.8, 2.1, 2.2 times 4/9 of its level (.30, .50, .70). Counts 38, 24, 17.5, not 69, 51, 39.
(f) Light, one kind a cell: Kelvin 11.82 (whole lines 11.65), Weaire-Phelan 10.77 (10.63), C15 10.50, 12 walls 9.38, prisms 4.45, cubes 2.39 (2.37). Saved values agree. All known waves: Kelvin +35/+57, cubes -99/-85.
    It follows from one way to shake per wall: 6, 5.75, 5.67, 5, 3, 2 ways a cell. Cubes jittered by 0.001 to 0.1 have 15 to 16 walls and light of 330 to 26 (springs), 124 to 21 (whole lines) a kind. So exact cubes are a single point, not the end of a road: the nearest foams lie 200 to 1,460 beats a cell above it for 12 kinds. All of 11.8, 146, the counts and the sign of the sum hang on this counting rule.
(g) 672 against the counts: rooms kept 15 and 31, all free 44 and 34 in the box of 54, 56 and 37 for long waves. One cell moved alone: 8 and 16. The forerunner's 15 to 30 (R4) is right for rooms kept or following.
(h) Q992: 174 GeV 3.1e-11, vacuum level 2.5e-98, gravity 2e-9 at 100 beats, two charges 0.0067, exclusion at most 2.9, own charge about 0.01. All under 5.

## Faults
F1 high. "Bears 16 to 39 ... only just borne at the looser ties", "the counts still fall a little", title "a bowl with a rim". Counts of one box; they fall by another quarter. At .50 by area there is no bowl from 54 cells on. The note's words "upper limits" are there, but the size of the fall is not, and In short, title and picture carry the numbers without it.
F2 medium. hd_springs.py line 30 rounds the pattern's wave number to 0.333. The wave then does not close on the box of 54. It lifts "both free" by up to 3 per cent. Corrected: 36.3, 23.9, 15.3, 38.6, 27.7, 20.0 instead of 38, 25, 16, 39, 29, 20. The +0.2 at .50 by area becomes just under nought, with whole lines clearly under. The box of 16 is not touched.
F3 medium. Q984 "Holds". By the gap 17.5 and not 39. By area 31 only if points and walls stretch alike, 12 to 13.5 if not. It also contradicts the note's own table (16 and 20 for the longest wave of the box). So four lines hold whole, not five. Repeated in the living document (line 8165).
F4 medium. Table row 18 and Q983: a push from outside "holds, if the sum is over nought". At .70 by the gap the sum is +55 and the waves pull inward (-16), and the second slope is -24: a hilltop. The pressures given are for the area ties only. "Only if the waves inside push out" (In short) is right.
F5 medium. "The sum at rest is +32 to +93", "voxels want to vanish", "a push holds": Kelvin's foam only. On stacked boxes, which the note says light would rather have, the sum is -40 to -99 and all three turn round. Not said.
F6 medium. Table rows 1 to 5 give averages over all patterns (hd_row_first.py) without saying so. +570 against -360 reads as "held in place at every tie"; the softest pattern gives way at 21 waves at .70.
F7 medium. Living document, lines 1480 and 2323: a rim of 20 to 60 beats "at every tie tried". The result has none at .81 and .70.
F8 medium. Boxes 130 to 140 beats under Kelvin's foam: right for exact cubes, but the jump next to them (18 to 104 beats a kind, so 200 to 1,250 for twelve) is not named as what it is: the model has no road there, and the living document leaves it out.
F9 medium. The counts are for Kelvin's order. Foams without order bear less (see d); at .50 the 24 are lost even in a box of 20 to 23 cells. In short does not say "Kelvin".
F10 low. Section 3 is worked with springs, section 2 and 4 with whole lines. Not said.
F11 low. "By the gap [a hold on size] does nothing" for places: true at .70 in the box of 54. In a large foam 18 to 21, at .50 23 to 29, at .30 30 to 39.
F12 low. "2.3 beats a wall" is the mean from Kelvin to cubes, a wall shared by two counted once. Step by step 1.8 to 3.8.

## Could each line have failed?
Q983 no for ties that scale (algebra); yes for the push clause by the gap, and it fails at .70. Q984 looked like algebra; its gap half could fail and does. Q985 yes, numbers hold. Q986 yes, fails, rightly reported. Q990 hardly, once the known springs are given (all counts under 340 against 672). Q992 no, arithmetic.

## Verified directly
Everything in the tables above, by own code; saved cubes.txt, springs_16.txt and the levels agree to the digits shown.
## Inferred only
The longest-wave values are read off waves of 14 to 22 cube sides along [100] and 4 along [110]; [111] beyond the box of 250 was not worked (my box builder failed there). That a real foam of many cells at .50 by the gap runs away: only from the second slopes (23.2); two walks in a box of 20 came back to the even foam.
Whole lines are an upper limit of one simple kind of state.
## Not checked
Q987 to Q989, Q991, Q993 to Q995; own waves; times; the cosmic ray bound; the row with its own hops (672 plain copies used instead); published sources.
