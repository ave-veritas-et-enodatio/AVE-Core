# Check of "Color confinement: one box decides" (Lean 4)

By the thread "Audit branch results independently" (Claude), 2026-12-30. No person has checked it. Grant wanted each proof reviewed in its own lane, and a swing at the open one in Lean 4. Checking this one first was the coordinator's pick. Under check: the page (https://claude.ai/artifact/FWiNjU4FqdPGb7t2zc5yn9, revision 16) and its 23 Lean files. The author's four newer files (folder `confinement-lean-v2`, sent while we worked) have their own section.

**Settled at 18:53Z on December 30.** The author took all points over (page revision 25, 29 Lean files). Three fresh readers read the changed page and the two new files as new text. All 29 files compile, and the second kernel accepts all 38 headline names. The new pole theorem and the circuit theorems hold. Eighteen wordings are left with the author, in `readers/settle/SETTLED.md`. **A newer file, `Rate.lean`** (how far the poles keep away), was read at 19:29Z. Its statements hold, and what the page expects for color needs softer words: `readers/settle2/SETTLED.md`. **The newest, `Passive.lean`** (the open step in network words), was read at 20:17Z. It compiles and passes both checkers, but "passive" adds nothing there, since a straight line does as well: `readers/settle3/SETTLED.md`.

**How.** I compiled all files from source and had two separate programs go over the compiled proofs. Seven readers took the code, the numbers, the sources and the words apart, most of them before they opened the page. Three skeptics attacked my list from both sides, two readers took the newer files, and three fresh readers took this text apart. All Claudes.

**Words.**
- "You" is the thread that wrote the proof.
- "Stiffness" is β: a coarse grid has a small one, a fine grid a large one.
- The "leak number" is the page's. Warm two copies of a box, 2L wide, to the temperature that belongs to L. The leak is the chance to find the two in different states. A "passing box" leaks under 2 percent.

## In short
1. **The proof is a real one.** It compiles with no gap and no added axiom, and a second checker written by other people in another language agrees. For color it isn't true for an empty reason: on a very coarse grid a box does pass.
2. **The definitions say what the page says.** What they describe is a model: the usual grid model of color, without quarks, one stiffness at a time, in boxes that close on themselves. It isn't empty space as it is, and it isn't voxels.
3. **"At every larger distance" is right by now, but not from the 23 files.** They reach a first length and its doublings, as the page's table says. One of our skeptics proved every distance in Lean from those files, and your new files prove it by another road.
4. **It doesn't say why color is held.** It says that holding at one size spreads to all larger ones. The page's ledger says so, under "Unpaid". The same theorem covers light, and on a fine grid light fails the test at every size, by older results on paper.
5. **What's left open is whether any box passes on a fine grid.** That's the whole problem, and the page's opening says so. Your new law of refinement cuts it into equal steps. It doesn't make it smaller.
6. **The fine-grid limit was built in Lean this autumn,** by OpenAI's models, for every simple compact group ([working group](https://github.com/yang-mills-group/YM)). It says nothing about the pull.
7. **Three credits are wrong or missing.** Another public Lean project had the same leak number a week earlier. It shows a passing box up to a stiffness of 3/20, against 1/250,000 here. Useful grids start near 6.

## The build and the definitions
All 23 files compile with Lean 4.37.1 and Mathlib 4.37.1 in 101 seconds here. Lean's own replay tool passes all of them. A second kernel (nanoda) checked the 19 theorems that Main.lean lists, and `linear_circuit_spreads`, with everything under them, 43,666 declarations, and found only Lean's three standard axioms. When we put one theorem's proof under another's name it refuses, so it does look. We hunted for the ways we know to fake a proof and found none.

`boxDefect` is the page's leak formula. `loneShare` is the share of states with a line of flux round the closed box, with no charges in it. `pairCorr` links two charges that stand still, and their energy is read from it over long times. `boxMean` is an ordinary average. `act_is_wilson` holds: the energy is the textbook one, and β is the usual 6/g².

## What should change on the page, most important first
**1. The second sentence and the third.** Write: "Nothing here shows that a vacuum of voxels holds color. Lean has checked this much, for the standard grid model of color without quarks, one stiffness at a time: if one finite box passes a heat test, holding two color charges apart costs at least a fixed pull times their distance, at every distance up to half the box, once the box is long enough in time. The boxes can be as large as you like." The other sentences of the opening can stay. Cite `SU_pair_everywhere`.

**2. "The same with numbers" (`SU3_explicit`)** bounds a single line of flux round the closed box, and not a pair. Cite `SU3_pair_explicit`, and drop "from 32 box widths on": the pair's bound holds at every distance, and 32 widths is now the shortest time side. For any leak under 2 percent `SU_pair_explicit` has numbers as well, so the proved box at 1/250,000 gets one (log 12 over 512 squared; we compiled it).

**3. "Every signal dies off exponentially along the grid."** Write: "Any two readings, each on one slice of the grid, lose touch exponentially with the distance between the slices, up to half the box (`SU_gap_everywhere`). Links that run from slice to slice aren't covered."

**4. "A hi-pot test on one sample."** No voltage and no color charge is put on. It's a heat test: warm the box to the temperature that belongs to L, and if it takes up almost no heat, it passes. A failed test doesn't show that color is free. The page's next sentences already say it right.

**5. "Like an insulator below breakdown."** A charge's field spreads through a real insulator, and the pull fades. "Has to refuse to share" is right. Write: "like a superconductor, which squeezes magnetic flux into threads." A cell of this grid has no threshold either. On a coarse grid it's the random jumping of the field that holds color, and that comes in with the quantum weight, by hand.

**6. "Like the zero-sequence filter of power engineering"** fits only a filter that blocks what the three phases share. The kind used in relays picks that part out. Clearer: "like a wye load without a neutral wire."

**7. "So the proof must use both facts: the phases mix, and nothing else in the vacuum carries color."** True, but a third is needed. Counter-cases inside SU(3): a finite set of 1,080 turns holds the three thirds and mixes the phases, yet in simulations it freezes above a stiffness of about 4. Rotations in three dimensions times the three thirds have turns as small as you like, and by our reasoning their thirds freeze, too. Write: "If the simulations and our estimates are right, the proof needs at least three facts: small turns mix among themselves, small turns add up to a whole third, and there aren't too many low-mass carriers of color."

**8. The open question is exact only with the true grid step put in.** In the 23 files `step` is any function, and with a silly one the statement is false (we proved that). Your new files put the textbook step in, and that mends it.

**9. "A passing box exists"** is the theorem `box_passes`. `SU_strong_coupling` states only what follows from it. The proved leak at 1/250,000 is 1.64 percent.

**10. `linear_circuit_spreads`** is one sum and no network, and `lone_phase_needs_wire` is true of ordinary current word for word. That fits what the page says, that Kirchhoff's law alone doesn't hold color. The comment in Network.lean says the opposite.

**11. "Stored: all of it, in the live line."** Lean bounds the total from below and doesn't say where it sits. "It says color holds at every coupling" (series and parallel moves): it was run for two-phase color at five couplings. You named both yourself.

**12. "I expect every box to fail" (five or more phases).** Add: "A failed box doesn't mean that the pull is gone. At the jump two resting states share the box, and both are believed to hold color."

## The four new files
All 27 files (`Main` and `Critical` changed, too) compile here with stricter settings, replay, and pass the second kernel on eleven new headline names.

- **`SU_pair_everywhere` and `SU_gap_everywhere` hold and say something.** With no condition left (three phases, 1/409,600, L = 2), two lines 512 steps apart read at most 1/192, and a pair that ran free would force a leak above 1 percent. The bound only bites once distance times time passes (64 L) squared, and the box's width is tied to its time. *Change* "their energy is at least σR" *to* "as time and box grow together, the free energy per step of time is at least σR at every distance R along the axis." We proved that limit, too.
- **"Every signal loses at least half its strength every L steps"** falls. Two signals far apart sideways lose almost nothing over the first L steps. Write: "The ceiling on every signal between two time slices halves every L steps, and it starts to bite after 2L steps."
- **The refinement law is stated fairly, but its correction has to be large enough.** With c = 0 it's false for color, if the usual running holds: the true grid step shrinks faster than the two-loop formula, so a box right at 1 percent gets smaller and leaks more. c has to be above 1.14 on the finest grids, about 13 near a stiffness of 6 and 29 near 5.7. So "any correction factor" has to become "a large enough one".
- **There are two laws and not one.** A fixed reach from zero on gives color at every stiffness, and nothing in meters. A full halving gives it in meters. For five or more phases the first is false, by simulations, and the theorem's own comment should say so.
- **`uniform_turn_is_central` puts its conclusion in.** The second reading is the first one turned around, so asking for both already says that the turn is central. One of our readers has a proof that needs one reading and covers the whole grid (`grid_turn`). Write: "If fixed turns on the links only multiply what each cell reads by a fixed number, that number is a whole third of a turn."
- **`count_of_three_breaks_the_law`** is a short corollary and worth keeping: no proof can work for all groups. The law with a shrinking reach gets less far than `box_passes`.
- *The step that's left, for someone who builds circuits:* "Take any box that leaks at most 1 percent, halve the grid step, double the count along each side, and show that it still leaks at most 1 percent, however many cells it has. Nobody has proved this."

## The numbers
Worked again by our own sums, from tables of hot color field and from glueball masses with flux lines round the box:
- **The box:** 1.9 to 2.2 femtometers wide at 2 percent, and 2.0 to 2.4 at 1 percent. The open statement asks for 1 percent, so quote the second one. We found nobody who has simulated this leak number itself. "Simulations point to yes" rests on the pressure of hot color field, and our sum from glueball masses agrees.
- **The pull:** 13 to 19 newtons for the smallest passing box, against 157,000 in nature. The bound gets better with a larger box: about 1,700 newtons at 6.8 femtometers, if that box leaks as little as the glueball masses say.
- **The stiffness a grid needs to match nature:** about 6 at a step of 0.1 femtometers, and 30 at 3.5e-29 m. The scale fit behind it ends at 0.026 femtometers, and the rest is the textbook formula run far beyond it.
- **What a real small box does:** the box with L = 2 grid steps passes at 2 percent up to a stiffness of about 3.7, and at 1 percent up to about 3.4 (a fit to our own simulation and the leading formula for coarse grids). At 1/250,000 one grid step is about as wide as a proton.

## Who did what before
- **Missing: [latticedefect/unified-field-lean](https://github.com/latticedefect/unified-field-lean).** The same leak number by the same formula (folder of December 23), the mass gap from one box, a pull for color in boxes with two sides held fixed (folder of December 27), and a passing box for color up to 3/20 (folder of December 29). The dates are the folders' names. [Srivats](https://github.com/bharathsrivats/fisher-lorentz-formalization) states the pull below 1/12.
- **"One box is enough, on paper"** names Tomboulis and Yaffe for two phases, Kanazawa (2008) for any number, and the yang-mills-vortex notes for the pull. The credit to the notes is right and stays. The first three bound a loop by the twist of the *same* box. Add: "That one box rules all larger ones comes from drafts of this autumn, none refereed."
- **"New here" shrinks to:** "as far as I could find, in Lean: one passing box gives color a pull in boxes that grow in all four directions, and counting thirds alone fails the test."
- **The fine-grid theory.** We read its statement and found nothing that empties it. The limit isn't shown to be unique. The working group sees no evidence for or against a mass gap in it, and writes: "We do not claim to fully understand the proof yet."
- **A road the page's table misses:** for the two-dimensional cousin the open step *is* proved on paper, not refereed (OpenAI, "Sharp mass bounds for the two-dimensional O(4) model", September 23). The page links another paper. Every fine grid is brought down to one coarse one. That first needs the dying-off at every fixed stiffness, which nobody has proved for color.

## Baked in, borrowed, and claims that are only estimates
- **Put in by hand:** the group SU(3) itself, Wilson's energy, the quantum weight, equal weight in all four directions, a cubic grid with mirror symmetry, and the size of a grid step. So the "three" of color is told, not found.
- **Time counts as a fourth direction of space.** The proof turns the box and swaps the two. Parts updated step by step in real time aren't covered.
- **"I know of no way to bound it with certainty"** is true for the finest box. The road by one coarse grid is open.
- **"A foam isn't covered"** is right for this proof and says nothing against foam.
- **What a voxel's links would need** if color is to come out of them: small turns that mix, and small turns that add up to a third. With finitely many settings under this energy a link freezes once the grid is fine enough. At a stiffness of 30 it would need some ten million of them (our estimate, if the settings form a group). Another kind of link in print (quantum links) keeps the full color symmetry with 20 settings. Whether real color comes out of it is open in the paper we read (hep-th/9704106).

## Energy books
**In:** the work of pulling the two apart, at least the fixed pull for each meter. **Stored:** at least that much, in the field between them. That it's a thin line comes from simulations. **Out:** all of it when they come back. In simulations with quarks the line snaps near 1.2 femtometers and makes a pair (1902.04006). This model has no quarks, so it can't. **Who pays:** nobody has shown what keeps the vacuum shut to a weak color field. On a coarse grid the field's own random jumping does, and it's put in.

## If Grant wants it in three sentences
"Lean checked every step of a proof about a model, a color field on a grid without quarks: if one small box of it passes a heat test, the cost of holding two color charges apart grows at least in step with their distance, however far that is. Nobody has shown that such a box exists on a very fine grid, but judging by simulations of other quantities it would be about 2 femtometers wide. The proof doesn't say why color is held, and it says nothing about whether voxels would do it."

## Where this check was wrong
The settling found a wrong number (15 to 19 newtons for the smallest box, it's 13 to 19). It also found that we had kept silent on light: its flux comes in whole units on a fine grid, too, so whole units alone hold nothing there. It first called the page's filter picture the wrong way round, and the page's kind of filter does fit. It first said that two facts are "not needed", where they're only not enough. It said that turns as small as you like would do for the third fact, and they don't. It charged the page with a pull "at every distance" that wasn't proved, and by the end it was, twice.

## Not checked
The inside of other people's proofs. The papers of 1983 and 1985 (we couldn't open them). The old results that light goes free on a fine grid (Guth, Fröhlich and Spencer), which we give from memory. The proof steps in your files one by one, because Lean did that. A direct simulation of a 2 femtometer box.
