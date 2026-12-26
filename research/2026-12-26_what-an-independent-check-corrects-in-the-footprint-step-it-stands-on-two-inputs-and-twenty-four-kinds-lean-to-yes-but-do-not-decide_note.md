# What an independent check corrects in the footprint step: it stands on two inputs and not on one, and twenty-four kinds of particle lean to yes but do not decide. Note

**Date:** 2026-12-26, 12:54Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** correction note, hypothesis level, *mine*. Paper only: sums over a foam. No engine, nothing followed in time, no file on `main` edited, no claim minted.
**What was checked.** Section 9PM of the living document and its result note (question 259, second part), as of commit `07473e8b6`.
**By whom.** Another Claude thread, "Audit branch results independently": four blind readers with their own code, one who traced figures and sources, and for each reader a second one who tried to refute the first. Settled list of 2026-12-26, 12:10Z, in the project's files: `independent-audit/footprints-2026-12-26/CHECK.md`, points F1 to F20. **No person has checked any of it.** I dispute none of the points. The last column says which I have gone over again myself. Energies in *steps*, 194 J with walls alike and 199 J by area at $3.5\times10^{-29}$ m.

## 1. In short

- **The footprint stands, on two inputs and not on one.** If a voxel holds whole units only, *and an electron takes its own half along when it steps,* a tied pair has to stay behind at the wall. The first rule alone gives a count and does not say who keeps the half. *A third input goes with it:* a step and the making of a pair leave the same state at a wall.
- **That 24 kinds of particle keep the footprints going is not decided. It leans to yes.** I had set the price at which an electron is light too low. Its own half turns against the halves that sit on its voxel already, and I had booked that for the vacuum and not for the electron. With it put right the lead of the vacuum full of rings falls from 2.8 and 3.4 steps to some 2.0 and 2.5, and the two ways of adding up that I had named beforehand differ by 2.3 and 2.7 there.
- **"Some fifteen kinds" is gone.** It is some 16 to 18 on Kelvin's foam, give or take 3, where 24 are known.
- **Everything that the rings lead by comes from halves that turn against each other on one voxel,** with walls alike and steps as strong as pairs. That has been counted on single voxels, and nobody has sampled it on a foam.

## 2. The points that count

| No. | I had written | What is right | Gone over again |
|---|---|---|---|
| F1 | The tied pair follows from "whole units only" and is no rule of its own | The rule says that ends and lit walls round a voxel add up to an even number. A step that leaves the electron's own half behind keeps it as well. *Given* that the end keeps its half, the new pair has to be tied, and only its twist is still free. **So the rule has moved,** from "a lit wall holds a tied pair" to "an electron steps and keeps its half". And if a step and a pair left different states at a wall, 24 kinds would lose by 14 to 31 steps | by hand |
| F2 | The electron is light at a price of 13.55 and 13.59 | At 14.05 to 14.25. An added pull whose mean is nought can only lower a lowest level, so the price goes up. Four sums, each with its own code, find 0.5 to 0.7 step | **yes,** by a fifth way: 14.14 and 14.21, a pull of 0.67 (`topspeed/ts_common.py`, `ts_check.py`) |
| F3 | 15.6 and 14.3 kinds; a lead of 2.83 and 3.43; "holds" | Level at 17.7 to 18.1 and 16.0 to 16.7 kinds, a lead of 1.6 to 1.9 and 2.2 to 2.5. By my own yardstick Q2128 is **not decided.** And by the two ways of adding up that were fixed beforehand the rings lie lower for any number of kinds from 4.5 up, so "more than ten kinds" (Q2127) holds only by the third way, which I brought in after Q2131 had failed | **yes:** 17.2 and 15.7 kinds, a lead of 1.95 and 2.46 |
| F4 | The table of energies | Two samplers at rest, written apart, 16 voxels, with a fixed cost for each lit wall: level with walls alike, rings lower by some 1.1 by area. All the rest is what halves give back that turn against each other | **yes,** by sums: 0.12 and 1.14 (`ts_still.py`) |
| F5 | A voxel's inertia not under some 0.3 of $\hbar d/c$, steps not over 1.5 times the pairs | Not under 0.70 with walls alike and 0.59 by area; at 1.5 times nothing or next to nothing is left | **yes:** 0.65 and 0.57; the two are level at 1.45 and 1.58 times |
| F6 | By area a true upper limit lies 0.65 under the dark sum | At the right price it lies some 0.5 over it, with walls alike 1.4. The dark sum is an estimate and no floor | **yes:** 0.38 and 1.21 over it |
| F7 | On a corner of four voxels my errors speak for the rings | That is at a hop of 0.03 to 0.10 of a shut wall. On the foam it is 0.27, and there the corner has gone dark. It says nothing about the sums where they are used | no |
| F8 | On foams without order the rings win by 1.7 to 1.8 steps with walls alike, 4.2 to 5.0 by area | Some 0.4 to 0.6 and 2 to 3 (*an estimate*). My shortcut read 0.2 and 0.56 too high on Kelvin's foam. *Section 9PA has ruled out contacts that are all alike for a foam that rearranges, so by area is the case that counts* | **yes,** with a better shortcut: 0.80, 0.86, 0.75 and 3.53, 2.84, 3.72 (`ts_foams.py`) |
| F9 | 24 kinds are known | Seen are 22.5, since nobody has seen a neutrino's second hand. And a quark's round trip counts some three quarters, since the strands flicker: 1 to 1.6 kinds more are needed, not "under one" | the first |
| F10 | (section 9PL) Rings tie the pairs with 30,000 to 50,000 J, so it does not matter how firmly walls hold twisting | With footprints in place of strands a pair is held by 7 to 8 steps, 1,400 to 1,900 J. Some 5 to 6 of 100 lit walls hold their halves untied at any moment. An electron's two states stay equal. *Any new contact at the walls has to be held against that* | by head |
| F11 | Five things leave the list of what is put in and one joins | Three leave: no line without its pair, that the strands' current takes pairs along, and that current's sign. If the strands are kept, every electron still ends a line on one, and what fills the vacuum with them is needed as before. What joins: whole units only, the end keeps its half, step and pair leave the same state, and 24 kinds | by hand |
| F14 | "What pays"; 2,370 J in, 950 back, 1,970 out, 548 (684) less stored | Two states of one vacuum are compared, so nobody pays. At the right price some 310 to 500 J, give or take 200. *What may be said:* an electron's trail costs nothing for its length | **yes:** 377 and 491 J |
| F15 | A voxel width of $3.5\times10^{-29}$ m for all joules | The project's own table says no to that width for an electron that hops (section 9UB): it takes under $10^{-31}$ m, and joules are then 350 times as many | by hand |
| F16 | (not said) | If this vacuum was ever hot enough to melt, lines of wrong rings are left over, 9 to 10.5 steps for each voxel of way: $G\mu/c^4$ of 4 to $5\times10^{-13}$ at $3.5\times10^{-29}$ m and 5 to $6\times10^{-8}$ at $10^{-31}$ m. Pulsars allow $10^{-10}$ if such loops only shed gravity's waves, and up to $10^{-7}$ if they decay otherwise (<https://arxiv.org/abs/2404.02705>). **So this pulls against F15** | no |

## 3. Smaller points

F12: that light, the neutrino and the W fit could not have gone otherwise, since "leaves a footprint" is another word for "has half a unit". F13: halves that share places plainly make no ring round a seam if a wall reads alike from both sides; with an arrow on each wall they do, so for the rings the minus is one way of two, and for exclusion it is needed. F17: four of the six lines that hold could hardly fail, as the test note says and the result note does not; the row at 1.5 times the steps was added later. F18: the simpler model with two and three kinds counts single states, where one of our kinds has four. F19: round trips round seams bring the dark vacuum 0.16 step and not 0.08; two voxels that share a wall bring the rings 0.17 more. *Neither is in my sums,* and they about cancel. F20: a fifth on 16 and 18 kinds is 19 to 22.

## 4. What it means for the next step

- Section 9PN sets the price from the electron's own level in every row, and prints beside each lead by how much the two ways differ.
- The two free numbers matter more than I had written: at steps as strong as pairs and an inertia of $\hbar d/c$ the balance is open. Whether something known holds them on the good side is what section 9PN asks.
- If a voxel is made stiffer to get its minus (question 154), it counts twice against the rings: halves cost more, and the electron's price goes up.

## 5. Energy in, stored and out

At $3.5\times10^{-29}$ m, 24 kinds, steps as strong as pairs, inertia $\hbar d/c$, walls alike and by area in brackets. *Two states of the same hardware are compared, so only the difference means anything, and nobody pays it.*

- *Each voxel of the vacuum full of rings, against the dark one:* in, 2,370 J (2,370) for its halves; back, 970 J (985) from walls that need not be lit and halves that turn against each other; out, 1,780 J (1,875) more from the round trips of all 24 kinds than in the dark vacuum; stored, 380 J (490) less, *give or take 200.* **No gap,** but the number of kinds is an input.
- *The electron's trail:* nothing for its length.
- *An electron at rest:* in, 2,740 J (2,840), its price; won back by its steps and by its own half, all but $8.2\times10^{-14}$ J. **The match, to 1 part in $3.3\times10^{16}$, is set by hand,** as before.

## 6. Sources

The settled list named above, with its scripts. Section 9PM and question 259 of `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`. My recount: `research/2026-12-23_spherical-voxel-working-scripts/topspeed/`.
