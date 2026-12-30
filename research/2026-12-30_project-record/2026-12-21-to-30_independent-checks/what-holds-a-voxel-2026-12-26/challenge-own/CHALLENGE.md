# Second reader on "own waves": trying to refute the check and its answer, 2026-12-26

Levels of nets that stand still, sums and closed formulas only. Only copies were run (`rerun/note` = saved scripts of the note, `rerun/chk` = the checker's). Own scripts in `mine/` and beside the copies. Outputs in `out/`.
Beats; side of a voxel's room = 1. "Own wave" = one whole quantum in the lowest level of a closed cell. Twice, and once with a job of another worker, two of my processes overlapped for some minutes.

## 1. The count (OWN-1, OWN-2, ANSWER, NEXT 1)

**The note's own saved shapes already break 30 and 660** (`c1.py`, `out/c1.txt`; the note's functions only). The note tried each shape at the tie at which it was found, and has a single shape at .81. Read at .81:
`low_A3_340` asks for 33.0, `low_A5_220` for 32.8, `low_A5_280` for 32.3; for the row 925, 917, 905. With 30: -28,900 and -640,000 beats; row with 660: -2.5 and -60 million.
The checker's states in the note's functions: 35.0, 34.3, 34.3, 34.0; row up to 981. So his "30 fails, 660 fails" holds.

**But 15 and 24 do not stand, and 37 and 1,040 are too low.**

(a) *Two neighbours that shrink together* (new; `mine/cluster.py`, `pt2.py`, `pt3.py`). The checker's bound 37.1 is for one tiny cell alone among large ones; there only the tie's part on the cell itself counts. If two tiny neighbours share a wall, the hop between them does not fade either. For two flat pyramids base to base (half of each one's wall shared) the filled levels of one electron-like kind are, per cell, in A/V: .583, .707, .954 at ties .3, .5, .812, in place of .300, .500, .812. An own wave there has pi/H, and A/V = 6/H. So the count is

| tie by area | one tiny cell (checker) | two together, ideal | found with the note's own functions, imperfect pyramids | certain |
|---|---|---|---|---|
| .30 | 13.8 | **26.7** | 23.0 | 47.9 |
| .50 | 22.9 | **32.4** | 28.3 | 51.2 |
| .812 | 37.2 | **43.7** | 38.8 | 59.0 |
| row, .812 | 1,042 | **1,224** | 1,116 to 1,175 | 1,653 |
| no tie at all | 0 | 22.9 | 18.4 | 45.8 |

With 15 at .3 the sum is -59,500, -295,000, -4.3 million beats at a height of 3e-4, 1e-4, 1e-5: without end. With 24 at .5: +28,700, -30,800, -1.7 million. With 37 at .812 (`out/pt2.txt`, height 3e-5): (37-38.8) x 214,516 = some -0.4 million.
The grid gives own levels 1.03 pi/H where 1.001 to 1.005 is due, so the found counts err low.

(b) *What is certain, for any foam, any number of cells* (own derivation). Split the matrix into its walls. One wall's block has, for each spin, a sum of singular values (A/2) sqrt(r^2 (1/Vi+1/Vj)^2 + 4/(Vi Vj)) <= (A/2) sqrt(1+r^2) (1/Vi+1/Vj). Sums of singular values only add up, so filled levels of one kind lie above -sqrt(1+r^2) times the sum of A/V over all cells. A convex cell has A/V <= 3/rho and an own level >= pi/(2 rho) (*published*, Hersch and Protter), so own level >= (pi/6) A/V. A floor is certain from 24 (6/pi) sqrt(1+r^2) on: 48, 51, 59. Tested on 54 states: filled levels reach 0.68 of their bound, own levels 1.06 of theirs (`out/bound.txt`).

(c) *A small voxel at 0.38 of its width* (new; `c2.py`, `m2.py`). Started from the note's `back_A5_60`, own waves in the shaping, energy = the note's functions: tie .3 with 15: -60.7 beats under the even foam, asks 23.5. Tie .5 with 24: -23.1, asks 26.9. Tie .81 with 30: -11.6, asks 31.5. By the note's own yardstick (no state under the even foam) all three of its counts fail, without any vanishing cell. The note's 24 at .5 came from this very state (23.7) before own waves shaped it; at .3 this valley was never tried.

*Readings under which the note is right.* "Enough in every state found" is literally true if each shape is judged only at its own tie. The limits paragraph says own waves did not shape the foam. A lower number may still make a rim high enough to last long: with 30 at .81 one cell alone climbs some 400 to 700 beats before it wins. That was not worked by anyone. As a floor none of 15, 24, 30, 660 holds.

## 2. Place (OWN-3, NEXT 3)
`h1.py`: +3.91 per s^2 each, light-like 36.7 (rooms kept, one voxel). So "none" is wrong. Known list at .81: one voxel 302, with 15 to 37 own 361 to 447; stray goes with the fourth root, 4 to 9 % less. So "hardly anything to freezing" is fair for the known kinds.
Row: 672 push with -4,030; 1,000 own give +3,910. Net 325 for one voxel, under light's own 440, and the softest pattern of the even foam is at -1,470 with 1,000, -823 with 1,650, over nought only from some 2,500. So a row's worth of own waves does not make the foam stiffer in place than light does. In the settled, uneven state walls are about to close and my slopes there are not usable.

## 3. Quanta and towers (OWN-4, OW-C2)
Finite part in a cube -0.0157 (own sum with a smooth cut, three cuts). 25.5, 4.0, 0.2 reproduced. But by the note's rule each kind has one place a voxel, so a full tower never arises in its model; there a quiet plain wave has half a quantum and the count doubles. The words list says "one filled level", and the bag formula in the sources counts real quanta. Only the "In standard words" sentence is wrong.

## 4. Other holders (OWN-5, OW-C1, ANSWER)
- Waves that go with the room: my rerun gives 42 beats at .60, end 207 and 154 beats for two starts. Finite. **But it changes nothing on any road on which rooms are kept** (identity). Boxes pressed flat alike (-36 over the thickness by area), foam pressed flat and middles that meet by area over gap still fall without end. So "the endless fall is gone" is true for one shrinking voxel only.
- Hard inner radius: closes all by area. **Not by area over gap**: draw two middles together with rooms kept, and every cell keeps an inner radius of 0.455 (even foam 0.544) while the sum falls -541, -1,724, -3,849 beats at 0.05, 0.02, 0.01 (`pin.py`). It works only if the ball sits on the middle, so that no wall comes near a middle. It is also a property of the single voxel.
- Partners: same matrix, other sign, four half quanta: an identity. They need a second-neighbour coupling that knows spin, so they are not the coat's plain waves.
- More light-like kinds: light on the note's wafers grows as about the root of one over thickness; kinds needed 36 at .17, 148 at .08. No number does it.
- The text: "one place for each kind in every voxel, however small" is under "Put in by hand", not under "What decides most". "That no other holder exists" is under "What it does not show". Living line 2282 says "Only something that lives in a voxel": that is too much.

## 5. Tie by area over gap (OWN-6, OW-C3, NEXT 5)
Speeds 1.17, 2.15, 6.93 c at 0.5, 0.3, 0.1 reproduced. The threshold is not 0.7 s. E^2 = sin^2 + R^2 (1-cos)^2 stays under light's speed up to R = 1.155, so under 0.61 s at .70, 0.43 at .50, 0.26 at .30. Q983's line says that this tie holds a fixed length, but not for Q991.

## 6. Four to a level (OWN-7)
Kelvin: 12, 18, 22. In the flat cell: 15, 23, 28, 33 for 15, 24, 30, 35. In the limit all levels of a flat pyramid merge, and four to a level gains nothing: at least 27, 32, 44.

## 7. Rows (OWN-8), weight (OWN-9), push (OWN-10)
162, 141, 121 at 9.5, 11, 14 dB with "+3"; with 0.05 eV 28, 24, 19 places each and 243, 210, 175 in all; hold 16 to 39, so 4.5 to 15 times. Conditions are in the script and its output, not in note or 9DU. The error favours the row, so the conclusion only gets firmer.
80 to 156 beats: 1.7 to 3.3e90 J/m3, as said. The known sum of 32 to 93 beats already needs the same exemption, and section 9WC's floor covers any energy that is alike on all voxels. So it is an omission and no new difficulty.
Push with own waves by the note's counts 1.2 to 1.4e90 Pa. Row 18 and section 8 say that a push does nothing for one voxel against its neighbours.

## 8. OW-C5
"Whose choice" marks the pebble as the writer's reading. That the energy leaves as waves follows from the books only (it has to go somewhere); no radiation is worked, and section 9 does not say so.

## Not done
No ideal pyramids in numbers, no cluster of three or more, no search for the exact count between 44 and 59. Whether a count below that gives a rim that lasts. Boxes at any count (note says own waves do not stop them).
