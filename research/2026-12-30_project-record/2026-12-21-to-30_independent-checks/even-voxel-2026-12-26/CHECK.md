# Does a voxel have to turn as one piece, or is it enough that it takes half units in twos? One settled list (section 9PP, question 259, lines Q2145 to Q2149)

26 December 2026, 19:07Z, thread "Audit branch results independently". Asked for by the author at 15:09Z, its own pick, not Grant's. I wrote a guess (18:16Z), did my own search, then had three blind readers, who had only `QUESTION.md` and section 9PL. My answer was written down at 19:01Z (`mine/answer_sealed.md`). Only then did I open the test note, the draft and the numbers. *No person has checked this.* The author read the list and took all twelve points over at 19:27Z (branch `1387066c`). Nothing on the branch was changed, no engine was run, nothing was stepped in time.

*Units:* p = strength of one pair, over a mean wall 194 J, along a seam 1,770 J (half unit alone, widest voxel). "All right" = the pattern with no wrong seam (or, along the seams, no wrong wall). r = a step in units of a pair.

## In short
1. **It holds. A voxel, or a corner, need not turn as one piece.** If it only counts half units in twos and that costs nothing, the electron alone keeps the vacuum full of footprints and runs free.
2. **The deciding step was a search. On Kelvin's foam it is now more than that.** No pattern whatever can lie lower than "all right" by more than 0.0042 p a voxel, under one joule. Along the seams, for the half unit alone and for the electron as the author has it, "all right" is proved lowest.
3. **What has to change is the price at a corner.** "At least some 500 to 700 J" belongs to one way of making the electron's pairs, the one that needs a label (C6 of the corner check). For the two other ways (C7) the same sum gives 140 and 190 J.
4. **It does hang on the steps, only not near light's cap.** Below a quarter of a pair (up to 0.4 without order) other patterns win.

## The list
| | weight | what the author has | what we find |
|---|---|---|---|
| V1 | agrees | The identity: free ends, each wall open, turned over or shut | Holds, proved with a full count of states: nothing is doubled, only levels with an odd number of ends in a closed foam are lost. A reader's own code: all 64,000 levels of three voxels, 5,392 levels of four with their copies, lowest levels of five (11.8 million states), two kinds at once. The sheet's "every wall's switch stays" is loose, as the author's draft already says: one switch alone breaks the count on two voxels |
| V2 | agrees | Shutting a wall never pays | Proved, on any net and for any number of kinds. On Kelvin's foam 0.35 and 0.31 p a wall (68 and 61 J), the author's numbers |
| V3 | agrees, *more* | No pattern with wrong seams lies lower (search) | Four separate codes give the same numbers to the third digit (one square over 0.305, a third of all seams wrong 0.208, all wrong 0.476 p). New: **a floor** for the endless Kelvin foam, walls alike, r 0.85: no pattern is lower by more than 0.0042 p a voxel; one that were lower would have under 1.9 in 100 of its seams wrong and repeat only after more than 17 voxels. So all that repeat sooner are settled. I tried the floor with my own table on 19 patterns and by climbing from three starts, and it held; the count of rings in it is one reader's alone. From three times the price on, "all right" is proved lowest |
| V4 | agrees, *more* | Along the seams nothing lies lower (few starts get down) | **Proved** on Kelvin's foam for r up to 1, by mirrors (`readers/floor/WORK.md` section 8, gone through by me line by line). Every seam is cut in the middle by a mirror that meets no corner. The same proof covers the electron with both charges of a pair in one voxel, since the three voxels round a seam lie in that mirror. So on Kelvin's foam the few starts don't matter. *Not covered:* foams without order, V5 |
| V5 | *new* | One way of pairing, both charges in one voxel | That is a pair of electron and positron only with a label (C6). I tried the two other ways of C7: all 8,192 patterns that repeat with the cube, and 16 climbs on 16 voxels. "All right" is lowest there as well, the next lies 0.17 and 0.21 p a voxel higher. *Added 19:27Z:* the author's code says the same, and finds the other sort of repeat (two voxels along the cube's edge) closer, 0.09 and 0.11 |
| **V6** | **high** | Two more half units may cost a corner "at least some 500 to 700 J", its charge going along | My own code gives the author's sum back (0.2295 against 0.2293 of its pair, 677 J). But it hangs on the pairing. *Both charges in one voxel:* 680 J. *Two thirds of a pair that way, one third for each way with one charge at the seam's end:* 190 J. *No pair with both in one voxel:* 140 J (the author since then, with more draws and three foams: 190 to 200 and 150 to 160 J), about what the half unit alone gives (120 to 130 J). All three run at light's speed. **So say "at least some 140 to 700 J, by how its pairs are made"** |
| V7 | medium | "Nothing hangs on the cap", steps of 0.5 to 1.5 | True there. Lower down it does: on Kelvin's foam below r = 0.251 (walls alike; my own sum the same) a pattern with a third of all seams wrong lies lower, by area below 0.184. Without order and with walls alike single walls pay from 0.27 to 0.41 down, by foam. At light's cap (0.85) we are twice as high or more. Say "at 0.5 and above" |
| V8 | medium | "A line can shrink and vanish by itself" | Not while two more cost nothing: then *nothing* in these rules ever changes a seam, or opens a shut wall. Lowest is not the same as where a vacuum ends up. A small cost gives the wrong seams the means to move, which is one more reason why a small one is welcome |
| V9 | medium | A voxel may pay 19 to 39 J with the electron alone | My own rough sum for Kelvin's foam, walls alike, fixed price: some 21 J, the author has 24. One of my readers had guessed 40 to 80 J. That was too high: it had only half of what pairs bring in the dark foam. The 24 kinds I did not work |
| V10 | low | By area, tiny walls turn over for next to nothing | Same here: 1e-5 p and less. So by area there is no least cost of a wrong seam, "0.039 or more" holds for patterns that repeat after one voxel on Kelvin's foam only |
| V11 | low | Whole sheets turned over change none (sheet, and the head of `ev_rings.py`) | True of the seams, not of the level of a closed box: 17.8/L p for L cubes a side. In a small box that is more than a wrong seam costs and can fool a search. The author's searches count wrong rings, so they are not touched, and the draft says it for the corners |
| V12 | low | One kind or many | All kinds use the same signs, so what is lowest for one is lowest for all, *if all step with the same sign.* The author's draft has that condition too, I had left it out. Two kinds that want different signs settle on a middle way (a reader's sum on three voxels) |

## The fixed lines
| line | |
|---|---|
| Q2145 | holds, by separate code |
| Q2146, it decides | **holds**, with V3 and V10 |
| Q2147 | holds as written; see V7 for smaller steps |
| Q2148 | holds; proved on Kelvin's foam (V4). One foam without order never got down to "all right" from chance for the half unit alone; it ends higher |
| Q2149 | the first half fits my rough sum on one foam (V9). The second half I did not work, the author calls it a miss |

## What stays put in
That a voxel or a corner counts in twos. What two more cost it. The tied state on a wall or seam, the same for a step and a pair. No two ends in one state. The electron keeps its own half. The electron's price, set to its weight. One top speed. So *spin stays "partly".*

## What it does not show
That on a foam without order nothing lies lower: there it is a search, weakest with walls by area, where chance starts end some 0.01 p a voxel above "all right". What a vacuum does that starts with wrong seams. The prices with all 24 kinds. For a corner no sum of the true turning-point, only "at least up to", by two plain states of the vacuum, which is no proof.

## Files
`QUESTION.md` the sheet. `mine/` my guess, my searches, `answer_sealed.md`, and after opening: `floorcheck.py` (V3), `cross.py` (V7), `along.py`, `along3.py`, `cells_along.py`, `speed.py` (V5, V6), `mirror.py` (V4). `readers/hand`, `readers/search`, `readers/floor`: start with each WORK.md.

## Slips on our side
My sealed answer has 40 to 80 J for the price at a voxel; too high, see V9. It speaks of 57 patterns tried on the floor, it was 19 for each of two versions of it. It also says that one kind and all kinds want the same pattern without naming the condition in V12.
