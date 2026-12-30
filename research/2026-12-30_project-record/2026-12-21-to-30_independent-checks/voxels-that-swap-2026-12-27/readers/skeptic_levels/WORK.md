# WORK, skeptic on S4, S5, S7, S9 (levels)

## 0. Guesses and hand work before any program of mine. Sun Dec 27 14:31:22 UTC 2026
Read by now: the list, the author's note, question, setting, the sealed answer and its outputs, WORK.md of handover, weights, print, refute, odd.py, p2f.py, p2g.py, p2h.out, and in co_recut.py the parts weight, level, drift, split, born, alone, toss. So not blind.

By hand, S4:
- H1. The refuter's climb 0.305 -> 0.399 takes 48 new voxels on 24, that is space made three times as big. At 3H = 2.15e-10 a year that is ln 3 / 3H = 5.1e9 years. "Climbs by a third and levels off" is thus 0.1 pair in five billion years, and 0.1 pair is 2.2e15 electron weights: 4e5 weights a year, one in some 75 s in the mean. The clocks see 4e-17 a year. So without healing the clocks rule out sharing ON FOAM TOO, by 22 powers less a factor of 2 or 3. The list's "So the clocks rule out sharing on an ordered net, not on foam" does not follow from its own number.
- H2. What the "no drift" case needs: level 0.3 pair = 6.5e15 weights, to stay within 4e-17 weights a year: 6e-33 of itself a year. Everything else a foam's make-up sets is asked for to 1e-17 or so, not 1e-33. Under the flip rule the bottom is 0 whatever the make-up is. So "but then so must everything else" evens out what is not even.
- H3. Which share must stay? New arrows by lot make odd walls even with a minus one time in two. Guess: the share of ODD walls stays near 0.55 all through the climb, and what climbs is the share of even walls with a minus (0 at the start by construction, to 1/2). Then "if the share of odd walls stays the same it doesn't drift at all" is wrong as worded.
- H4. Seven times: 6.5 - 3 = 3.5 swaps (net) a voxel is right as a count. Adding up 1 + 3.5 x 1.8 = 7.3 takes for granted that the swaps lie far from each other and from the new voxel. They happen round the new voxel (it has to get from 4 walls to 14). Traces close together do not add. Bound: a cluster of m shut corners costs as its "capacity", some 1.67 m^(1/3) and more. Guess for one new voxel with all its swaps: 2.5 to 4, so 2 to 4 times and not 7.
- G5. In a large foam with arrows by lot the lowest state sits in a small region (localised). Then there is no electron at rest spread over all corners, and "over the number of corners" is a matter of a box of 24 voxels.
By hand, S5: price p times give-back: a light electron costs 0 only at p = 1; at p = 1.1 it costs 0.3 pair = 6e15 weights. So p = 1 was asked for before (section 9QB: price fits to 1.4e-15). New is only that it must hold at each corner and follow the inner step. A cost c alike at every end: merged state normalised, costs c before and after: harmless, exactly, in the limit.
Guess S9: a gain is there if step >> pull, pull as the others; none if pull shrinks, too.

## 1. Program (fnet.py), Sun Dec 27 14:43:22 UTC 2026
Own foam, changed only by the two moves, driven by geometry (weights and places of the voxels); 10 rounds of moving voxels, 80 swaps: each time the same seams as a fresh cut, volumes add up to 1e-14. Arrow on every seam, kept through the moves, new seams by lot. Even walls can all be put at plus at the start (85 of 85); bottom then 0.31 (the list and the readers have 0.29 to 0.31). Plus everywhere: 0.
Slip: first run stopped at a flat tetrahedron on the rim of the outer copies; left out.

## 2. Growth of a foam, 24 -> 72 voxels (grow.py, grow.out), two foams, arrows of new seams by lot, nothing healed
- new voxels alone (as the refuter did it; 6.5 corners a voxel fall to 4.2, no foam): bottom 0.28 -> .30 .33 .35 .38 .40 .41 (at 32, 40, ... 72 voxels). Share of odd walls .50 -> .67, even walls with a minus 0 -> .41.
- new voxels WITH the swaps that geometry asks for (6.45 to 6.6 corners a voxel all along, a real foam): bottom 0.29 -> **.39 already at 32 voxels**, then .41 .41 .42 .45 .41. Share of odd walls stays .48 to .57 ALL ALONG. Even walls with a minus: 0 -> .40 -> .45 to .5.
- so the climb is not one of odd walls. "If the share of odd walls stays the same it doesn't drift at all" is WRONG as worded: it stays the same and the level climbs by 0.1 pair within a growth of one third. What has to stay are both shares, odd walls and even walls with a minus.
- if all even walls are put right again at each stage: 0.28 .27 .27 .28 .28 .29 .27: no drift at all.
- swaps: 9.0 opening + 5.4 shutting a voxel, net 3.6. "3 to 4 swaps go with each" is the NET number; some 14 happen.
- first slope with swaps: 0.1 pair over 8 voxels in some 185 corners = 2.3 pairs over the number of corners for each new voxel, not 0.3 to 0.6. The list leaves the swaps out in its foam half and counts them in its last sentence.
- time: a growth by one third is ln(4/3)/2.15e-10 = 1.3e9 years; 0.1 pair is 2.2e15 weights; one weight each 20 s all that time. So until a foam has settled the clocks rule sharing out there just as on the ordered net. After that not. A foam that has grown for many billions of years HAS settled; but so has any net, also one that was ordered.

## 3. One event at a time (single.py, single24.out, single120.out), Sun Dec 27 14:53:49 UTC 2026
(change of bottom) x corners, foam of 24 voxels, 159 corners, half of the walls odd:
| start | bare new voxel | a swap that opens a wall | new voxel WITH its swaps |
|---|---|---|---|
| even walls all at plus (bottom .275) | +0.66 +- .12, spread .79 | +1.02 +- .16, spread 1.0 | **+4.05 +- .64**, spread 2.0 (10 tries) |
| settled: all arrows by lot (bottom .444) | +0.10 +- .16, spread 1.0 | +0.39 +- .27, spread 1.7 | +0.30 +- .55, spread 1.8 |
So the list's 0.3 to 0.6 with spread 0.8 to 0.9 is right for the bare new voxel (mine .66, .79). With the swaps that the list itself says go with it, it is some 4, as on the ordered foam.
120 voxels: bare +.16 +- .06 (best), few tries.

## 4. "Some seven times more": cluster.py, cluster.out. Ordered foam (Kelvin's, all walls even, bottom 0 to 1e-15), arrows of new seams by lot
| corners | bare new voxel | one swap by itself | new voxel swelled, with all its swaps (6 open, 1.7 to 2 shut) |
|---|---|---|---|
| 768 | 1.38 | 1.99 | 4.83 (3.98 to 5.63) |
| 2,592 | 1.32 | 1.89 | 4.28 (4.22 to 4.35) |
| endless, by 1/L from these two | 1.19 | 1.70 | 3.2 |
Adding up 1.19 + 4.3 x 1.70 gives 8.5; the true one is 3.2, because all these swaps sit in one place. So the factor over the bare voxel is **some 3, not 7**, and 25 to 45 s become some 10 to 17 s, not 4 to 7. The third box (6,144 corners) I stopped by its number, too slow.
Also not like for like in the list: 1.6 to 2.0 a swap is for all seams alike, 0.97 to 1.67 for a voxel is by the pulls and for strong seams.

## 5. S5 (s5.py, s5.out), foam of 155 corners, one kind, 4 places each; Kelvin check -1.32866 (sheet -1.330)
Jump at the moment, inner step x1, x100, x1e6: swap -4.55, -.058, -1e-5; voxel -10.9, -.28, -3e-5. Price 0.3 or 3 dearer alike at each corner: the same to 1e-5: "does no harm" HOLDS (by hand: the kept state is normalised, so it pays the same once). Price x1.1, 1.5, 2: voxel +3.04, +2.20, +1.64 (list +2.7, 2.0, 1.5: fine, places differ). Swap: goes to 0 also at 1.1 to 2. So "a new voxel jumps" is right, a swap does not. Price x.95: runs off, both.
What the list leaves out: at price x1.1 a light electron costs 0.3 pair = 6e15 of its weights. p = 1 is thus no second condition but the one that makes the electron light, and section 9QB has it on its books (1.4e-15 beats, "its own steps give back as much"). New is only: corner by corner, and it has to climb with the wire's step.

## 6. S9 (s9.py, s9.out)
One seam with step x F, pull as it was, price following; the positron's step turned there:
- net of four ports: +.047, -.06, -.19, -.21 at x1, 10, 100, 1e4. Kelvin: +.07, -.02, -.16, -.18. So 0.2 on ordered nets, holds.
- foams without order, 6 seams each: foam 1 mean -.02 at x1e4, from -.30 to **+.83**; foam 2 mean -.17, from -.33 to +.08. So on foam it goes either way.
- if the pull grows too the gain is without limit, but then the level runs off anyway.

## 7. Rest of the runs, Sun Dec 27 15:00:11 UTC 2026
- s9b.out: positron's step turned at ONE of the new seams of a wall of three just opened, step x1, 10, 100, 1e4, pull as it was: COSTS .15, .5, 1.3, 1.5 pairs (foam 1), .19, .70, 1.3, 1.5 (foam 2); at a new voxel .23, .8, 1.6, 1.7 and .34, 1.1, 1.9, 2.1. By hand: a ring of three strong seams with one turned has no even wave for the positron, so its cheap state there is lost. So at the very places the note is about the short wire HOLDS the like step. S9 has it the wrong way round there; it is true only for one strong seam by itself.
- loc.out: the lowest wave of a sharing electron covers some 60 to 190 corners in foams of 396, 799 and 2,116 corners (settled), 115 to 375 (even walls right). It does not grow with the foam: it is stuck. (Steps alone.)
- ports.out: own program on the four-port net: by the triangles .969, 1.059, 1.116 (author .97, 1.06, 1.12); all alike 1.231, 1.333, 1.378; inner x1000 1.672. The list says "the same to 1 in 100 with your seams"; I found no run of that in mine/ or run/, so this is one.
- grow2.out: as section 2 with all swaps, but each new place takes the best arrows its own new seams allow. Then nearly every even wall stays right (under 2 in 100 wrong) and the level does not drift: .28 -> .26 and .28 -> .28 from 24 to 72 voxels (.26 to .31 on the way). So healing needs nothing but a good birth. This CORRECTS my guess H1: on foam the clocks rule sharing out only while places are born by lot and the make-up hasn't settled.
- co_out against the note: .9687, 1.0584, 1.1153, 1.671, swap 1.585 to 2.031; flicker at 24 swaps 3.09 to 5.38, middle 4.09; 40 voxels 8.54 to 19.26, middle 10.10; chance .29 to .49, middle .39, to the 24th 1.4e-10; wrong seam .23 to .73, middle .49; over the length 1.05e-5 at the most; toss 2.30 to 2.38. All as in the note.
Sums: a pair 2.16e16 weights; 3H (70, from memory) 2.15e-10 a year; one corner 1.05e-18 a second.

## 8. Verdict
S4 partly (conclusion for foam holds, condition misnamed, swaps left out of the foam half, seven is three). S5 partly (numbers hold, "same at every corner does no harm" holds; not a new condition; swap doesn't jump). S7 partly (scripts right; 3.5 to 7 mixes two spin states, spread is more than a factor 2). S9 no for new seams, yes for one strong seam on ordered nets.
Guesses: H1 half (true for by-lot births only), H3 held, H4 held (3.2), G5 held, S9 guess held but for foams and new walls.
Proved by hand: cost alike does no harm, price x1 needed, turned ring of three. Computed: all numbers. Argued: that a growing space has long settled.
Not done: pulls with sharing ends (only read), third box of cluster.py, foams at rest (mine are thrown, 6.5 corners a voxel; Kelvin has 6, so 3 swaps net).
