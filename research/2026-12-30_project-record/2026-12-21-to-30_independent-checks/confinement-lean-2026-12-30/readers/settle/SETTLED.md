# Settling "Color confinement: one box decides" (page revision 25, 29 Lean files)

Three fresh readers read the changed page and the two new Lean files as new text, 2026-12-30. All Claudes, no person has checked it. All of the check's points were taken over. Settled once the wordings below are in. Reports: T1 (the Lean files), T2 (the pole theorem), T3 (the page and the circuits).

## The build
All 29 files compile and replay. The second kernel accepts all 38 headline names with everything under them, and refuses when one proof is swapped or one axiom forbidden. Only Lean's three standard axioms.

## The pole theorem and the circuit theorems hold
Nobody could break them. They're new to the check, and they say this much:
- Where no zeros of the box sum come near, a leak that's tiny on one stretch of β can't jump on the next.
- The first β at which all the boxes 2, 4, 8 and so on fail is one that zeros close in on. They may close in lower down as well, and while color is held on both sides.
- A threshold in every part is enough for a fixed pull, and on this grid it's needed as well.

## Wordings
**The pole theorem**
1. Table, row 5: "Either color is held at every β, or there is a β above zero on which poles of the two test boxes close in as the boxes grow, and color is held at every β below it. Both can be true at once." The README's "a first coupling at which zeros" needs the same. "First" can stay if `t4_color_first_zeros` (T1.lean) is added, though Lean can't exclude zero as that β.
2. "By the pole theorem, that could only fail where poles close in" becomes "By the pole theorem, if it fails at some β, poles close in on that β or on a lower one."
3. From "their distance from the real β is a stability margin" to "walk onto the real β first" becomes: "β is a setting and not a frequency, so this is no gain or phase margin, and no pole of a finite box reaches the real β. The theorem says: turn β up from zero. At the first β where all the boxes 2, 4, 8 and so on fail, poles come as close as you like, in boxes as large as you like. Poles can also close in while color stays held, as expected for five or more phases."
4. The margin's row, add: "It may be smaller at larger β."
5. The margin's evidence: "For three phases I found only boxes 4 cells wide: about 0.10 to 0.12, near β = 5.55 (https://arxiv.org/abs/0710.5771), so no trend. For two phases it's 0.15 at 4 cells and 0.12 at 6 (https://arxiv.org/abs/1112.2734), and the authors expect it to settle above zero. For light it falls to 0.0001 at 20 cells (https://arxiv.org/abs/1202.2109). These boxes have equal sides. The test also needs the short box, L by 2L by 2L by 2L." So the evidence speaks neither way.
6. "Lean now holds three ways to finish" becomes "Lean holds three conditions that would be enough. None is known to be easier than the open step. Only the first answers it. The other two give no size in meters."
7. "I found no earlier version of the pole theorem" becomes: "The pole theorem is a known idea in a new setting. Penrose and Lebowitz (1974) spread a gap through a zero-free region for lattice gases. Dobrushin and Shlosman (1987) tied zeros to dying off for classical spins. Meurice (https://arxiv.org/abs/2612.06189, December 2026) proposes this road for color. New, as far as I could find: the leak number as what spreads, the pull, and Lean." We know the 1974 and 1987 papers only secondhand.
8. Comments in Margin.lean: "Which of the two cases holds for color is open" becomes "Whether zeros close in for color is open, and both cases can hold at once". "Color cannot let go quietly" goes. In Margin.lean and Refinement.lean "every signal dies off in every large box" becomes "any two readings of the space links, each on one slice, lose touch in every box of side 2^(k+1) L".

**The circuits**
9. "On a coarse grid the phases jump at random ... whether a threshold is left is the open step" becomes: "Flux through a link comes in whole units on every grid, because a link is a turn that closes on itself and the quantum weight is put in by hand. On a coarse grid a unit is costly and the resting links are almost all empty, so one unit more meets a threshold. On a fine grid units are cheap and every count jumps, so one unit more can spread as if it came in fractions. Light lets go that way with its units still whole. Whether color keeps a threshold is the open step."
10. "Even resistors hold if a link can carry only whole units": add "and the counts stand still", in Circuit.lean, too.
11. "What holds is a threshold": add "Nothing weaker gives a fixed pull here, because weak current would spread over many rows."
12. "At most 4 watts" is true. Add: "The real value is 0.33 watt between neighbors and 0.51 far apart." "As in a resistor" becomes "as in a coil", since the grid has no losses.

**Numbers and books**
13. "About 700,000 numbers at 2%, or 2 million at 1%" becomes "about 2 million numbers at 2%, or 5 million at 1%".
14. "15 to 19 newtons" becomes "13 to 19 newtons".
15. "Not used: weak coupling" becomes "Not used in the proofs: weak coupling, smooth fields, or a box of infinite size. The textbook grid step comes from weak coupling." "Near 30 on the project's voxel": add "by the textbook formula, far beyond the last simulated grid (0.026 femtometers)".
16. Ledger, "In": "the work of making the pair and pulling it apart, together at least σ times the distance." Under "Unpaid", add: "The jumping draws no power. In known physics it's the resting state's own motion."
17. "Passed them through a second proof checker" becomes "passed the headline theorems and everything under them through". This settling did the same for all 38 names, so "for them there is only Lean's word so far" can go.
18. Under "Assumed about the material", add: "For color, a voxel's link would need small turns that mix and small turns that add up to a whole third."

## Where our check was wrong
"15 to 19 newtons" (13 to 19). The counts 700,000 and 2 million, which our readers gave the author (fine-grid masses used on a coarse grid). And silence on light's units, which stay whole on a fine grid, too.

## Not checked
The step from zeros to poles, one line on paper that isn't in Lean. The simulation papers beyond the numbers quoted. A preprint (preprints.org 202611.1282) claims a passage from zeros to the gap for every compact simple group. We saw only its abstract.
