# Step 3 of the hardware map: can an electron live on hardware that only flashes? The answer on paper

By the thread "Document the key vacuum framings", 2026-12-28, 05:03 to 05:20 UTC (evening of December 27, Pacific). Questions and expectations were fixed at 05:03 UTC in `questions.md`. Paper only: some 25 papers looked at, two arguments by hand, small sums and dice (`jolts.py`, `arrow.py`, `four_things.py`, `highrung.py`, each with its output). CHECKED at 07:17 UTC by another Claude (`/mnt/project-files/independent-audit/flashes-and-closest-sign-2026-12-28/CHECK.md`, points F1 to F7), by no person. All seven points are taken over since 07:27 UTC, and this file is corrected in place. No simulation of a vacuum, no lane, no try spent.
Rests on Grant's pick of 04:00 UTC ("Yes, with the suggestions"). Leans on Planck's constant (put in), on no state of rest (line 3) and, where it says "in a sum over all throws", on Grant's working assumption (no part has a state of its own, only the whole vacuum has one).
**Flashes** = parts that don't last. Each is one event, thrown at random over space and time alike.

## What the check changed
The main point stands: no electron on single flashes, if its own wave is to be read there. No box on the map moves.
1. **F1, the big one. The electrons in ordinary matter are watched, too.** A gram of silicon has 8.6 x 10^22 outer electrons, and a chip deep underground sees 39.8 come loose in it a day (SENSEI, 2410.18716). Blame them all on jolts, at 4.9 eV each. Then an electron picks up 2.6 x 10^-26 eV a second at most, and k is under 3 x 10^-63 GeV^3, 17 powers of ten below the trap. TRIED TO BREAK IT (`check-taken/f1_own.py`): the same numbers from the readings alone. The energy that a sudden push gives an electron is 3k/m whatever state it sits in, filled rungs or not, because p^2/2m pushed twice leaves a plain number. If the push takes many electrons along, the energy goes into two to five loose ones at a time, and those are 73 times rarer (55 in 100.72 gram-days, 2312.13342). So it holds. THE CONDITION: flashes push each electron in matter by itself and suddenly, within some 10^-16 s. My hopping model does both, a hop lasts some 10^-21 s. No reading decides it. My case of a harmless memory, the electron's own length at 1e-31 m, is 225 times over that limit.
2. **F2. "Of four things at most three" was too wide.** It holds for parts that each sit at one place and can be felt there. Strings aren't caught, because nothing on them sits at one spot. One case was missing: flashes whose noise isn't linked at all. Each one's noise is then white by itself, up and down in energy alike, so they hand out energy, too. With that the proof closes.
3. **F3. The half-unit argument is right, and its core has been in print since 2025** for a spot in smooth space (Fedida, 2510.00786, abstract opened here). "So it needs a few switches" holds if the wave is to be read at one spot. Two more ways out: many flashes share one twist (nobody has done it, and it doesn't save the energy), or the wave lives on smooth space and flashes only knock it (then flashes aren't the whole hardware). "Nobody has tried it" is now "we found nobody who has shown it".
4. **F4. The lead is answered.** See "The lead" below.
5. **F5. The sum over all throws takes the jolts away and doesn't bring the half unit back,** as long as the flashes lie in ordinary space. And no smallest size is won, because no pattern happened.
6. **F6.** In all three directions the trap allows 4.0 x 10^-9 eV a second, not 2.6. The electron didn't "sit still": its circling did, along the field it was driven to and fro by 60 micrometers. 0.1 eV since the beginning is what an old NEUTRINO gets at most.
7. **F7.** Wording and sources, corrected below.

## In short
1. **Not on single flashes (by hand).** An electron is a wave with half a unit of turning. A finite number of switches for such a wave, at one spot, always comes with an arrow in time, that is, with a state of rest. A voxel that lasts has one. A flash has none, and a random throw can't offer one (that part is a proof in print).
2. **Perhaps on the steps from flash to flash.** Each step has an arrow of its own, from the earlier flash to the later one. A rule for them gives the right wave on the average over all throws (F4), and on one throw only if it's smeared over very many flashes. I found nobody who has shown an electron there. Light's force on one has been written down once, by a rough argument and without a wave worked out (0808.2956), so there is no magnet and no hydrogen.
3. **So flashes aren't out, and no box of the 91 gets a better mark.** The reasons get sharper.
4. **There is a price for any wave, spin or no spin (by hand).** Take a vacuum made of parts that each sit at one place and can be felt there. It can have only two of these three: no state of rest, chances that never drop under zero, no energy out of nothing. Flashes that are really there give up the last one. They jolt what feels them one by one. Parts that last give up the first.
5. **How hard they jolt isn't fixed by anything known.** One lone electron in a trap that didn't jump in 7.4 days caps it at 4.0 x 10^-9 eV a second. The electrons in silicon deep underground cap it at 2.6 x 10^-26 eV a second, if flashes jolt each of them by itself and suddenly (F1).
**A smooth line passes every question here.** So a pass is no evidence for flashes.

## The electron's lines, one by one
| Line of the spec | On flashes |
|---|---|
| 1 lossless | By hand. Jolts put in energy from nowhere, and their size has to be set low |
| 2 light, 377 ohm | Light has only been written down (0807.2066). A wave from far off keeps its beat (1009.3058) |
| 4 whole charge | Nobody has shown it |
| 5 two turns, never two alike | Not at single flashes (by hand). On steps I found nobody who has shown it. The proposals in print are named below |
| 7 weight and motion | A wave without spin has it. In two directions the average over throws is exact at any density, in four only when flashes lie dense against the wave (2306.04800, 1010.5514, 2307.08864). An electron doesn't yet |
| 8 hydrogen and the magnet | Can't be asked yet, because there's no force on an electron there |
| 11 left halves | Can't be asked yet, for the same reason |

## A half unit has nothing to sit on at a flash (by hand, checked)
**The argument.** Take one half of an electron, a wave with two parts, b = (b1, b2), read at one flash.
1. Its noise is a table of two by two, N = <b b+>. If chances never drop under zero, N can't either. The rule for two alike, A = b b+ + b+ b, is a table of the same sort.
2. Somebody who moves by reads S b in place of b, so N turns into S N S+. A table that turns this way and never goes under zero is an arrow in time, N = n0 + n.sigma with n0 >= |n|. (Checked on 1,000 random tables: PASS.)
3. A boost by speed angle e multiplies n0 + n3 by exp(e), and n0 - n3 by exp(-e).
4. If only the throw fixes N, its odds are the same for every steady observer. A number that is never under zero and has the same odds as exp(e) times itself, for every e, is nought. So n0 + n3 = 0 and n0 - n3 = 0, thus N = 0. There is no wave at that flash.
**In print** is the general fact behind it: no rule can draw a direction in time out of a random throw, not even at one marked flash (Bombelli, Henson, Sorkin, gr-qc/0605006). It even says that no finite set of directions can be drawn, only endlessly many. That paper says nothing about spin. For a spot in smooth space the same has been proven for a half unit in 2025 (Fedida, 2510.00786, found by the check). For a random throw nobody was found.
**By dice** (`arrow.py`): the arrow that the nearest flashes offer goes with the box one looks through (0.97 to 1.08 of the way), not with the flashes.
**Ways out, each with its price:**
- *On steps.* A step has an arrow of its own, and a table built on it never goes under zero (checked: PASS). But each flash has endlessly many nearest steps, along light's edge, and nobody has a law.
- *Endless switches at a flash,* one set for every speed. Then nothing is smallest any more. A smooth line gets by this way: its noise at a point has no end.
- *Chances under zero.* One written proposal has them (1305.0443: waves with negative norm, free waves only, no random throw). A second one is 0808.2956.
- *A sum over all throws,* in which no flash can be pointed to. That takes the jolts away. It doesn't bring the half unit back as long as the flashes lie in ordinary space (F5). The rule for chances there isn't found (1903.11544).
- *One twist shared by many flashes,* the way a charge and a magnetic pole share half a unit. Nobody has done it on flashes.
- *The wave on smooth space,* with flashes that only knock it. Then flashes aren't the whole hardware.
- *An arrow from the far past.* In a universe with a beginning the farthest steps do give one, the rest of the universe as a whole. That is a state of rest again, and it would have to hide.
**A case in print that fits.** Finster's version of "links first" builds everything out of electron-like waves and gives them a smallest size. That size picks a direction in time at every point (2111.05556 calls it a preferred observer and says it breaks the sameness for all observers). That's the version with left halves (1409.2568). Its authors call the form with that arrow an assumption, so: no version worked out so far has lines 3 and 11 both. Its line 11 and the "comes out" on line 3, which is from the best-worked case, belong to two different versions.
**What it says about our own voxels.** Four on/off switches at a corner, beside the half unit, need the corner's own rest. A voxel that lasts has one. So the four switches and the state of rest that we have to hide belong together.

## Of four things at most three, for flashes (by hand, checked)
A smallest size (each flash has a finite noise v). No state of rest (the average over throws looks alike to everybody). Chances never under zero. No energy out of nothing.
- With the first three, the noise between two flashes a distance r apart can be at most v.
- With the last three, the same noise is a mix of known shapes with weights that aren't under zero (Kaellen, Lehmann), and each of them grows like 1/(4 pi^2 r^2) without end as r shrinks. For an electron like 1/(2 pi^2 r^3). (`four_things.py`: three mixes, all the same at small r.)
- Both can't hold. The clash starts at some 0.3 to 0.9 of the spacing.
One more case (found by the check): the noise of different flashes isn't linked at all. Then the first two points don't clash. But each flash's own noise is white, up and down in energy alike, and that hands out energy, too.
So flashes that are really there and keep good chances hand out energy. This holds with any forces on, because it uses none. **In print** I found it neither stated nor denied, for flashes. Near it: noise that favors no state of rest, felt point by point, makes particles out of the vacuum without end (Pearle, quant-ph/9902046). His own cure is a noise of the faster-than-light sort, which has no state of rest and makes no particles.
**What print does instead:** it gives up energy that's never under nothing ("some modes will have negative energy", 1411.6513). If good chances suffer, too, its authors leave open. The averaged law for a wave without spin in four directions has parts with negative weight and an unstable pair (1411.6513; a computer study in 1403.1622 points the same way). In two directions the weights stay positive.
**In a sum over all throws** the argument doesn't bite, because no flash can be pointed to. Then a grain can't show in the noise between two places at all. A length could still show in how things scatter.

## How hard would flashes jolt an electron?
Simplest model in print (Dowker, Henson, Sorkin, gr-qc/0311055): a particle hops from flash to flash and picks the next one that keeps its direction best, among those within its memory L. By hand from that: kick strength k = 0.182 (mc)^2 c l^(8/3) / L^(11/3), l = spacing. Formula and 200,000 throws of dice agree (0.875 and 0.874).
| What's measured | Kick strength k at most |
|---|---|
| Cold rubidium (astro-ph/0607485) | 10^-42 GeV^3 |
| Hydrogen (gr-qc/0311055, astro-ph/0607485) | 10^-44 GeV^3 |
| **One electron in a trap,** 7.4 days on its lowest rung, no jump of 0.61 meV (2208.06519; the step to k is mine) | 4.4 x 10^-46 GeV^3, so it picks up at most 4.0 x 10^-9 eV a second in all three directions |
| **The electrons in silicon,** deep underground, 39.8 loose ones a gram and day (2410.18716), if flashes push each by itself and suddenly (F1) | 3 x 10^-63 GeV^3, so 2.6 x 10^-26 eV a second at most |
| Old neutrinos from the beginning (astro-ph/0607485) | 10^-61 GeV^3 for a neutrino. In the formula above k goes with the square of the weight, so at equal memory a neutrino of 0.01 eV caps an electron about where the trap does |
**What that asks for,** with flashes 1e-31 m apart: an electron has to remember its direction over more than 3.5 x 10^-17 m, that's 3.5 x 10^14 flashes. If it remembers over its own length, 3.9 x 10^-13 m, k is 6.6 x 10^-61 GeV^3. That's 10^15 times under the trap's limit and 225 times over the one from silicon. Past silicon it takes a memory of 1.7 x 10^-12 m, 4.4 own lengths, or flashes closer than 1.3 x 10^-32 m. So the limits still strike out only a short memory, but short now reaches past the electron's own length (F1, on its condition). Memory is a number set by hand.
A wave may feel less than a hopper, because it hears very many flashes at once. For gravity's waves small computer runs show it, for light it's only suggested, and electrons aren't treated (2612.35925). If a weaker push is left, both caps hold for what's left. If none is left, neither says anything. And if the jolts are slow and have no sharp edge, silicon goes blind and the trap doesn't.

## With walls, inside the sum over all throws
Nets thrown at random have been used on computers since the 1980s. There time counts as a fourth direction of space, so no clock runs. With no force on, an electron's unwanted doubles fade. With light's sort of force on they come back (two directions, hep-lat/9307011), and with the strong force in four directions the quarks get an extra weight as large as one over the spacing (hep-lat/0602021). An extra weight can be trimmed with one number, doubles that come back can't. Nobody has turned such a sum back into a clock that runs.

## The sign
**Electrons that come loose deep underground, with nothing to blame** (it was a lone cold electron in a trap before the check). It would point to flashes, or to noise of the same sort beneath the quantum rule (the collapse models), and a smooth line has none.
- No reading can sink flashes yet, because nothing says how hard they jolt.
- For the lone electron the next step would be a high rung. Jolts make jumps at a rate (2n + 1) times that of the lowest rung n = 0, so the same quiet time would cap k 200,000 times lower on rung 100,000 (`highrung.py`, by hand). Such a trap has been proposed for another purpose, with rungs up to a million at 25 GHz and only some 27,000 at 148 GHz (2410.05549), and it isn't built. So rung 100,000 at 148 GHz is out of its reach. Up there the electron falls fast by itself, so jumps up have to be told from falls.

## Energy
| What | In | Stored | Out | Who pays |
|---|---|---|---|---|
| A lone electron jolted by flashes | from nowhere, at most 6.4 x 10^-28 J a second (trap) | as motion | in the trap as light, each rung after some 7 seconds | **nobody: a gap.** It's the price of number 4 |
| Each electron in matter, on the condition in F1 | from nowhere, at most 4.2 x 10^-45 J a second, that's 1.1 x 10^-8 eV in 13.8 billion years | as motion | as loose electrons, light and heat | nobody |
| An electron's own weight, 8.2 x 10^-14 J | | no flash lasts, so it has to be handed on from flash to flash | | not worked: nobody has an electron there |
| A sum over all throws | nothing | light's noise, as on every kind | nothing | nobody pays for the noise |

## The expectations
| | Became |
|---|---|
| E1 a wave without spin: every pattern in two directions, the average in four | **misses in part.** Exact only for the average in two. In four only when flashes lie dense |
| E2 half a unit of turning: proposals only, the right wave at most in two directions | holds, as far as print goes. By hand it's worse than expected: nothing at single flashes |
| E3 nobody has light's force on an electron there | holds for flashes without walls. With walls, inside a sum with no clock, there are computer runs (above) |
| E4 a hopper on one fixed throw is jolted, limits rule that out at 1e-31 m | closer to right than I first wrote. It is jolted, and at 1e-31 m the limit from silicon rules out every memory up to 4.4 own lengths, on the condition in F1 |
| E5 at most three of four, and flashes hand out energy | holds as an argument by hand |
| E6 "never two alike" is put in by hand there, too | **misses.** At single flashes it can't even be put in |
| E7 left halves: nobody | holds |
| E8 the best limit comes from something old and cold | **misses,** on the condition in F1. It comes from the electrons in a lab's silicon |
| E9 flashes aren't out, and no mark gets better | holds |

## What it means for the map
- No mark changes. Line 5 stays open, but "at single flashes" is out by hand. Line 1 stays "by hand", now with a measured cap.
- The kinds with parts part once more: parts that last carry an electron's switches and pay with a state of rest. Flashes have no state of rest and pay with switches that have nothing to sit on.
- Links first: no single version has line 3 and left halves both. The table takes its boxes for that kind from two versions, and the page says so now.
- Signs so far, for the last step of the plan: loose electrons with nothing to blame (flashes), a proton that ends (parts that run the weak force), late short waves and the hardest cosmic rays (parts that last), a lone magnetic pole (ours).

## The lead: answered by the check (F4)
Put the half unit on the step and not on the flash, as our own electron leaves half units on the seams between corners. Does a sum over endlessly many steps along light's edge stay finite?
- **On the average over all throws: yes, and with nothing to set.** Count each step once if no flash lies between its ends, minus twice if exactly one does, and leave out the rest. Worked again here by hand: the sum is 12 times the known wave of a half without weight, at any density, so each step counts 1/12. My own integral gives 0.312, 0.396, 0.445, 0.472 and, very dense, 0.4996, where 0.5 is right (`check-taken/f4_own.py`). The check's dice give the same.
- **On one throw: only with smearing.** The scatter grows with how far back the sum reaches, 0.19 times the reach counted in spacings (the check's dice; my integral gives 0.13 for the part from single steps). By hand: smearing over s spacings cuts it by s^3. For an electron at 1e-31 m that takes some 3 x 10^-25 m for 1 percent of scatter, so a second length comes in.
- **What isn't there:** a law with good chances for real switches on the steps. The rule uses the direction of each step, and a flash only knows which ones came before it. And with light's force put on in the plain way, the pull of a magnet on the spin comes out wrong in four directions (the check, by hand). So it's no electron yet.

## Soft spots, as they were put to the check (answers above and in its file)
1. The argument about the half unit: does "only the throw fixes N" cover every fair way to build an electron? Is it known in print under another name?
2. The four things: the step from "no energy out of nothing" to the mix of known shapes assumes that the average itself has no part outside forward time. Is that the right reading for a probe on one fixed throw?
3. The trap's limit takes the jolts as a plain random walk of momentum, the same in all directions in the lab. The trap's walls might hold some of it back, and I took both directions across the field.
4. The hopping model is a stand-in. Nobody knows an electron's memory.
5. The random nets of the 1980s: I read two papers from 1993 and 2006 and not the first ones.

## Pages behind it
arXiv, added after the check: 2410.18716 (abstract), 2312.13342 (abstract), 2510.00786 (abstract). Before: 1305.0443, 2306.04800, 2307.08864, 1010.5514 (read up to its chapter on spin; that chapter was out of reach, its content comes from 2306.04800), 1103.6272, 2402.08555, 1411.6513, 1403.1622, gr-qc/0703099, gr-qc/0605006, gr-qc/0311055, 0810.5591, astro-ph/0607485, 2208.06519, 2410.05549, quant-ph/9902046, 2612.35925, 2409.02188, 1512.02083, 1512.08485, 1903.11544, 2608.18753, hep-lat/9307011, hep-lat/0602021, 2111.05556 (first 100,000 characters), 1909.09229.
