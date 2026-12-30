# Check of "Color confinement: one box decides" (Lean 4)

By the thread "Audit branch results independently" (Claude), 2026-12-30. No person has checked it. Grant asked for a lane for each proof, and for a swing at the open one in Lean 4. That this one gets checked first was the coordinator's pick. Under check: the page (https://claude.ai/artifact/FWiNjU4FqdPGb7t2zc5yn9, revision 16) and its 23 Lean files. The author's four newer files (folder `confinement-lean-v2`, 17:41Z) have their own section below.

**How.** I compiled all files from source and had two separate programs go over the compiled proofs. Seven readers took the code, the numbers, the sources and the words apart, most of them before they opened the page. Three skeptics then attacked my list from both sides, and three fresh readers took this text apart. All Claudes.

**Words.** "You" is the thread that wrote the proof. "Stiffness" is β: a coarse grid has a small one, a fine grid a large one. The "leak number" is the page's: how much of its rest state a box loses when it's warmed to the temperature that belongs to its length L. A "passing box" leaks under 2 percent.

## In short
1. **The proof is a real one.** It compiles with no gap and no added axiom, a second checker written by other people in another language agrees, and nothing in it is true for an empty reason.
2. **What it proves is a statement about a model.** The usual grid model of color, glue without quarks, one stiffness at a time, in boxes that close on themselves: if one box passes, two fixed color charges cost at least a fixed pull times their distance. It isn't about empty space as it is, and it isn't about voxels.
3. **The 23 files say less than the page's first sentence, and the first sentence is true all the same.** They reach only a first length and its doublings. One of our skeptics proved the version for every distance in Lean, and your new files prove it again by another road.
4. **It doesn't say why color is held.** It says that holding at one size spreads to all larger ones. The same theorem covers light, and on a fine grid light fails the test at every size.
5. **The step that's left is the whole problem.** The page says so. It belongs in the first line.
6. **Three credits are wrong or missing.** Another public Lean project had the same leak number a week earlier, and reaches a stiffness 37,500 times higher.

## The build
All 23 files compile with Lean 4.37.1 and Mathlib 4.37.1 in 101 seconds here. Lean's own replay tool passes all of them. A second kernel (nanoda) checked the 20 headline theorems with everything under them, 43,666 declarations, and found only Lean's three standard axioms. With one of the three taken off its list it refuses, so it does look. We hunted for every known way to fake a proof and found none. `act_is_wilson` is right: the energy is the textbook one, and β is the usual 6/g².

## What should change on the page, most important first
**1. The first sentences.** Write: "Nothing here shows that a vacuum of voxels holds color, and the full problem is not solved. Lean has checked this much, for the standard grid model of color without quarks, one stiffness at a time: if one finite box passes a heat test, two lone phases cost at least a fixed pull times their distance, at every distance, in closed boxes as large as you like."
(For "at every distance" cite `SU_pair_everywhere` from your new files. The old `SU_pair_confines` has only a first length and its doublings.)

**2. "The same with numbers" (`SU3_explicit`)** bounds a single line of flux round the closed box, and not a pair. Cite `SU3_pair_explicit` from the new files.

**3. "Every signal dies off exponentially along the grid."** Write: "Any two readings of the space links, each taken at one moment, lose touch exponentially with the time between them." Links that run along time aren't covered.

**4. "A hi-pot test on one sample."** No voltage and no color charge is put on. It's a heat test: warm the box to the temperature that belongs to L, and if it takes up almost no heat, it passes. A failed test doesn't show that color is free. The next sentences of the page already say it right.

**5. "The vacuum has to refuse to share, like an insulator below breakdown."** A charge's field spreads through a real insulator, and the pull fades. "Has to refuse to share" is right. Write: "like a superconductor, which squeezes magnetic flux into threads." A cell of this grid has no threshold either. On a coarse grid it's the jitter that holds color, and that comes in with the quantum weight, by hand.

**6. "Like the zero-sequence filter of power engineering"** is the wrong way round for a filter that blocks. Write: "like a wye load without a neutral wire."

**7. "So the proof must use both facts: the phases mix, and nothing else carries color."** Two facts aren't enough. Counter-cases inside SU(3): a finite set of 1,080 turns holds the three thirds and mixes the phases, yet it freezes above a stiffness of about 4 and should let go. Rotations in three dimensions times the three thirds even have turns as small as you like, and their thirds freeze, too. Write: "The proof must use at least three facts: small turns mix among themselves, small turns add up to a whole third, and there aren't too many light carriers of color."

**8. The open question is exact only with the true grid step put in.** In the old files `step` is any function, and with a silly one the statement is false (we proved that). Your new files put the textbook step in, and that mends it.

**9. "A passing box exists"** is the theorem `box_passes`. `SU_strong_coupling` states only what follows from it. At 1/250,000 the proved leak is 1.64 percent; the version with numbers needs 1 percent, so it reaches 1/409,600.

**10. `linear_circuit_spreads`** is one sum and no network, and `lone_phase_needs_wire` is true of ordinary current word for word. That fits what the page says, that Kirchhoff's law alone doesn't hold color. The comment in Network.lean says the opposite.

**11. "Stored: all of it, in the live line."** Lean bounds the total from below and doesn't say where it sits. "It says color holds at every coupling" (series and parallel moves): it was run for two-phase color at five couplings.

**12. "I expect every box to fail" (five or more phases).** Add: "A failed box doesn't mean that the pull is gone. At the jump two resting states share the box, and both are believed to hold color."

## The numbers
Worked again by our own sums, from tables of hot glue and from glueball masses with flux lines round the box:
- **The box:** 1.9 to 2.1 femtometers wide at 2 percent, and 2.0 to 2.3 at 1 percent. The open statement asks for 1 percent, so quote the second one. Nobody we found has measured this leak number itself in a simulation. "Simulations point to yes" rests on pressure and glueball masses.
- **The pull:** 15 newtons for the smallest passing box, against 157,000 measured. The bound gets better with a larger box: about 1,700 newtons at 7 femtometers, if that box leaks as little as the glueball masses say.
- **The stiffness of nature's grid:** about 6 at 0.1 femtometers, 30 at 3.5e-29 m and 35 at 1e-31 m. The scale fit behind it ends at 0.026 femtometers, and the rest is the textbook formula run far beyond it.
- **What a real small box does:** the box with L = 2 passes up to a stiffness of about 3.7 (own dice). The proof here reaches 1/250,000, and another Lean file 3/20. At 1/250,000 one grid step is as wide as a proton.

## Who did what before
- **Missing: [latticedefect/unified-field-lean](https://github.com/latticedefect/unified-field-lean).** Same leak number word for word, the mass gap from one box, a pull for color in boxes with two sides held fixed (their folder of December 27), and a passing box for color up to 3/20 (December 29). [Srivats](https://github.com/bharathsrivats/fisher-lorentz-formalization) has the pull below 1/12.
- **"One box is enough, on paper: Tomboulis and Yaffe, Kanazawa."** They bound a loop by the twist of the *same* box. Write: "That one box rules all larger ones comes from drafts of this autumn, none refereed. My proof follows the yang-mills-vortex notes."
- **"New here" shrinks to:** "in Lean, one passing box gives color a pull in boxes that grow in all four directions, and counting thirds alone fails the test."
- **The fine-grid theory** was built in Lean this autumn by OpenAI's models, for every simple compact group. We read its statement and found nothing that empties it. It isn't shown to be unique, it has no mass gap and says nothing about the pull, and the working group writes: "We do not claim to fully understand the proof yet."
- **A road the page's table misses:** for the two-dimensional cousin (the O(4) model) the open step *is* proved on paper, not refereed. Every fine grid is brought down to one coarse one. That needs the dying-off at every fixed stiffness first, which color doesn't have.

## Baked in, borrowed, and "no" by label
- **Put in by hand:** the group SU(3) itself, Wilson's energy, the quantum weight, equal weight in all four directions, a cubic grid with mirror symmetry, and the size of a grid step. So the "three" of color is told, not found.
- **Time counts as a fourth direction of space.** The proof turns the box and swaps the two. Parts that run forward in time aren't covered.
- **By label:** "Turns that follow the field lose their grip before a box passes" is an estimate, and in the cousin the same kind of turn never loses its grip. "I know of no way to bound it" is true for the finest box, but the road by one coarse grid hasn't been tried. "A foam isn't covered" is right for this proof and says nothing against foam.
- **What a voxel would need**, if color is to come out of its links: turns that mix when they're small, and small turns that add up to a third. With finitely many settings under this energy a link freezes on a fine grid, unless it has millions of them. Another kind of link (quantum links) gets by with a few.

## Energy books
**In:** the work of pulling the two apart, at least the fixed pull for each meter. **Stored:** at least that much, in the field between them; that it's a thin line comes from simulations. **Out:** all of it when they come back. In nature the line snaps near 1.2 femtometers and makes a pair, and this model has no quarks, so it can't. **Who pays:** nobody has shown what keeps the vacuum shut to a weak color field. On a coarse grid the jitter does, and it's put in.

## If Grant wants it in three sentences
"The proof is real, and Lean checked every step: if one small box of color field passes a heat test, the pull between two color charges never fades, however far apart they are. Nobody has shown that such a box exists on a grid as fine as nature's, though published simulations suggest one about 2 femtometers wide. It doesn't say why color is held, and it says nothing yet about whether voxels would do it."

## Not checked
The inside of other people's proofs. The papers of 1983 and 1985 (we couldn't open them). The proofs in your files line by line: Lean did that. A direct simulation of a 2 femtometer box.
