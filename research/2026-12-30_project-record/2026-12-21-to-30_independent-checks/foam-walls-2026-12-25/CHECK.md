# Check of the closed wall with one wave on each face (section 9XA, Q1615 to Q1624, and its page)

2026-12-25. Coordinator's pick. Read and rerun only. Three independent codes (blind checker, second checker told to refute, and the thread itself), plus a full rerun of the saved scripts.
Order of authority: this list, then `challenge/CHALLENGE.md`, then `checker/AUDIT.md`. Reruns: `reruns/AUDIT.md`.

## In one line
The numbers come back. What does not hold is what the numbers were said to be about: the line in these sums is not an electron's line, a face's hand is not left or right, and a wall without an end does not keep the count.

## Reruns
All 18 saved outputs of the shell step came back to the last digit. Of the first step (lineend), two scripts give numbers that change from run to run, because the solver starts at random:
- `le_pass.py`: the 95 per cent left half at a tenth of W's weight came out anywhere from 0.72 to 0.95. THE VALUE IS RIGHT. A second wave at nought sits at the edge of the box and mixes in. Split by where they sit, the inner one has 0.94557 (boxes of 14 and 20, two steps); the one at the edge 0.46. Code: `mine/r1.py`. Please make the script split them.
- `le_twist.py three`: the share in the inner half, same cause; not quoted in the note.

## List for one dated correction
| | weight | where | what it says | what holds |
|---|---|---|---|---|
| S1 | high | page (half mended), 9XA "Put in" | "Two halves do appear when the end sits inside a closed wall", right after hydrogen and the W | Only for a line the wave feels as one whole turn, a magnetic kind of unit. For the line whose end is an electron your own Q1622 says none: 1/137 of a round, 137 lines. 9XA's "Put in" should name it. The note's "In this picture it is the charge" is a slip of the same kind |
| S5 | medium | page, 9XA, note | "picture the left half on one face and the right half on the other" | A face's hand is the sign of i beta (alpha.n). True left/right is gamma5, and it averages to nought on every face: each face wave is half left and half right, shares 0.500 and 0.500. So for the halves that were put in the answer is no, not "not shown". On a sponge: gamma5 of the four waves at nought is +-0.84, 0.55, 0.22, 0.08 at strengths 0.5, 1, 2, 4 (gyroid, first checker); +-0.55 weak to +-0.036 strong (second checker) |
| S3 | medium | 9XA, note, script `sh_depths.py` line "(1)" | 12.7 depths, 111 dB, if only the 174 GeV bias may join the halves | (1+x)e^-x: 15.54 depths, 135 dB. 16.2 for hard sides, 13.8 for sides a tenth as strong. 111 dB stays right for the leak itself. The page is mended. 9XA is not, and its "so it is the 111 dB and not the 365" leans on it |
| S2 | medium | note, 9XA, page: next step | the wall that runs on without end | On a flat endless wall the count does not carry over: waves held at nought are 0, 0, 0, 1, 1, 2 for 0 to 5 lines. One line gives none. Nowhere said. What carries the two halves there is not the line but the evenness of the two kinds. One bent face holds both halves: your proof, confirmed by two more codes. An imbalance of 0.05, 0.1, 0.2 gives a rest rate of 0.0141, 0.0285, 0.0596 |
| S8 | medium | 9XA, note | "the whole weighs 1.2e16 electron weights"; half an electron weight for the next step | The line's own field is left out: 1/(8 alpha) = 17.1 rounds, 3.8e17 electron weights. At the electron's own length it is 17 electron weights, so "half" was wrong (page mended, 9XA not). On an open flat wall the two seas cost 0.025 N^2 a face, not 0.265 (second order, one derivation) |
| S4 | medium | 9XA (openings), Q1620 | 9.1e-17 of the radius; four ports of a tenth join at a fifth of a round | Both are for a wall of no thickness, which cannot hold halves at all. In a wall that can, a hole of 0.7 to 0.8 of a depth adds one electron weight (0.2 to 0.9 per cent of the radius), and four ports give 0.12, 0.05, 0.02 of a round for walls of 0.1, 0.3, 0.5 radius |
| S6 | medium | page table, first row; 9XA "has what it takes" | 9DL's wall: "Yes, one on each face" | True report of 9DL, but there the depth is an extra direction and each face fills all of space. One line on it traps nothing (your Q1623). Not worked in this step |
| S7 | low | note | "exactly" one a face; "if the line's end keeps the two hands apart" | One a FACE stays. With the other end that keeps the hands apart a third wave sits at the end itself, and the leak is sqrt3 times larger |
| S9 | low | note, section 3 | a hole of one depth adds 18 per cent | 10 to 13 per cent. "9 times" for two depths is right (8.6) |
| S10 | low | note table, 5 | 0.16, 0.02, 0.00029; radius against width at 3.5e-29 m | 0.182, 0.0244, 0.000447 exactly; say which is radius |
| N1 | low | page, 9XA | "each with its spin to the same side" | The net spin across the way is nought on every face. What is locked is the wave's magnet (tau_z sigma) |
| N2 | medium | page, question 46 | the depth is asked of Grant as the word the next step needs | A sponge of two kinds with one step needs no depth. Only a layer with two faces does. Two separate asks |
| N3 | low | page, hole figure | "nothing is near nought" with four ports | By the note's own mark (a tenth of the next rate) the thinnest wall still has two near nought. Far from an electron's rate all the same |
| R2 | low | note, Q1615 and section 3 | 1.434 rounds; 9.8 depths, 9 times, 18 per cent | in no saved output; the first is typed into the note script. By hand they follow |

## The oddness proof (one foam wall carries both halves)
Holds, for any bias that is exactly odd about a point. Limits: any even part gives a rest rate in proportion; the four waves are spread over the whole space; the long-wave speed falls (0.98 to 0.66 of the wave's own). A weak even bias of the other kind (along gamma5) gives sqrt(E^2 + m5^2), so a wall does not dampen it.

## Stands
One wave on each closed face for each whole-turn line, for any shape (an index, so it could hardly have failed). The leak e^-x. 42 depths, 365 dB, if the wall joins the halves itself. 0.265 and 0.673 of a round. Spin: none with one line, half a unit with two. 137 lines of light's kind. A hole wider than a depth or two beats the wall. And the verdict: not an electron, which only gets stronger.

## Could it have failed?
Hardly: Q1615, Q1616 (count), Q1617, Q1619, Q1621 (first half), Q1623. Could: Q1618 (did, in a clause), Q1620, Q1622 (the range). All of it holds in a smooth vacuum, so none of it speaks for voxels.

## Not checked
Quarter turns on the net by own code; the graphene and percolation sources; the first step (lineend) beyond its reruns and hydrogen arithmetic; the wall that runs on through all of space, except for the oddness proof.
