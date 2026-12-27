# What turns a corner on as an electron passes? Does the vacuum's flicker wind it up by itself? Definitions and tests

**Date:** 2026-12-27, 03:11Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, written before any run in which the turns at the corners are let go from anywhere but exactly a third. Paper sums only. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

**Tags.** *Kind:* how far, and which way round, an end that passes turns what sits at a foam's corner. *Where:* a dial of each corner, set by the flicker of the whole net. *How fast:* levels at rest; a round of a run is a step downhill and no time. *How strong:* very many kinds of particle on whole nets, and one kind alone, worked in full, on small pieces. *Depends on the net:* four seams at a corner.

## 1. What is asked

*Grant*, 26 December, 17:26Z: "That makes sense, our walls meet at junctions, and they are the ports right? Maybe it's a rule around which ports can line up/meet and if it flips one they all flip or something?" And at 17:35Z: "almost like a 90-degree geared offset or something. Question mark."

That rule keeps two electrons out of one place, and the vacuum picks it as the cheapest of all fair ones (9CX). Half a unit of turning at each corner does it (9CY). *But the click was put in by hand:* an end that passes turns the half unit by a third of a turn about the seam it takes, always the same way round, electron or positron. Section 9MA left open what does that.

**The question here (157k, my own step): does anything have to click at all?** Suppose an end that passes does *something* to the half unit, however little, and that this something can give way. Where does the vacuum's own flicker push it?

And with it goes Grant's idea of 24 December, 19:13Z, that new voxels "could potentially impart all of these characteristics": *is a new voxel's corner wound up by the vacuum it comes into?*

## 2. By hand, before the runs

1. *What an end that passes can do.* If it does the same with time run backward, it is a strength times a turn, by any angle about any axis. That is standard for half a unit. So a sieve, which lets one state of the half unit by more easily than the other, is out as a law of its own. *Faraday's motor* of 1821 is out, too: there a current drives a magnet's pole round the wire. An electron and a positron that go the same way are opposite currents and would turn the corner opposite ways. One corner can't serve both.
2. *It needs a hand.* No turn and half a turn are their own mirror images. A third of a turn to the left is not, so a corner that is to click has to be left or right. The electrons don't notice which (9CY).
3. *Four arrows.* A turn is four numbers whose squares add up to one, an arrow of length one in a space of four. So a corner with four seams has four arrows. What it can serve, pulled alike by all four, is the sum of their four singular values: **2 with no turn, when all arrows point the same way, and 4, all seams in full, only when they stand at right angles.** For turns about the seams that is a third of a turn each, all left or all right. *Half a unit has room for just four arrows at right angles, and a corner of a foam has just four seams.*
4. *No other place to rest.* That sum is a convex function of the arrows. So with all four pulled the only level places are the right angles, and everywhere else there is a way uphill in what is served, which is downhill in energy. If only turns about the seams are allowed, a script for one corner says the same: 400 starts by lot, 400 times a third of a turn, all four the same way round. A seam that starts off the wrong way goes on through half a turn to two thirds, which is the same but for a sign.
5. *So the flicker should wind a corner up, as a load buckles a slender column.* Straight is level but can't last, and left or right is chance. Electrons and positrons should end with the same turn although nothing asks for it, because they share the corner's four things.
6. *What it does need: a minus for two different ends at one corner.* With a plus "no turn" is a hollow of its own (seen in the runs of 157j).
7. *If a turn costs something.* Take $\kappa(1-\cos\frac\varphi2)$ pairs an end and kind, so half of $\kappa$ for a third of a turn. The four arrows then share the cost most cheaply if each turns by exactly a third, whatever the axes.
   - *Nothing wound anywhere, very many kinds:* corners first hold on to each other in twos. Then the pull grows only as the fourth power of the turn and the cost as the square. That leaves a hump of $\kappa^2/2.6$ pairs a seam and kind. A stiff corner doesn't start by itself.
   - *Next to a corner that is wound up* the pull grows as the square, too. By a rough sum it wins as long as $\kappa$ stays below 0.65. So a wound vacuum should wind up what comes into it, and a wound patch should grow.

## 3. How it is read off

`corners/co_wind.py`. Every end of every seam has a turn of its own, electrons and positrons each their own, at first by lot, up to 10 degrees about an axis by lot. A round: the crowd settles once, then each turn moves by at most 3 degrees towards its pull (one kind alone: 6). It stops when nothing changes any more. *Very many kinds:* each kind feels the corners through their mean only, which is exact for many kinds. The footprints' signs settle on the best ring signs, as in 9CX. *One kind alone:* the lowest state in full, footprints' signs as they are, for a turn that goes once round takes their place.

*Exact rule:* the same net with ends that exclude (9CX). *Overlap:* of two arrows at a corner, nought at right angles, one if they are the same. *New corners:* one corner by lot and all within two steps of it, 15 to 17, start with nearly no turn, all others at a third, left or right by lot. *Seed:* the other way about.

## 4. What I had seen

- *Stored runs of 157c to 157j*, one angle for all corners, very many kinds, price 3: smallest whole foam -0.32 with no turn, -1.3305 at a third, -0.91 at half a turn. One kind alone, four corners: -0.7689 with no turn, -1.0268 at a third.
- *The new script where the answer is known:* these levels again, on Kelvin's foam and for one kind on both small nets, to six digits and more. The pull on five single turns is the slope of the level, to eight digits. Started exactly at a third on two nets nothing moves.
- *Turns held at up to 10 degrees by lot:* -0.323 to -0.328 with very many kinds on three nets. One kind alone -0.772 on four corners, -0.745 on the net of four ports.
- *No turn at all, very many kinds:* on the larger nets the vacuum falls into islands of two or four corners, -0.3246 and -0.3306 at price 3, with dead seams between them. On the smallest foam all seams stay open at half strength, -0.3378. I had written "in twos" for all of them, and that was wrong.
- No run in which turns are let go from anywhere but exactly a third.

## 5. Words and what is put in

*Unit:* a pair, 1,769 J at a voxel distance of $3.5\times10^{-29}$ m. Levels are for one corner and one kind. Step 0.75, price 3, two spins. *Nets:* Kelvin's foam (`foam2`, 96 corners), the net of four ports (`ports2`, 64), three foams without order (`1`, `2`, `3`); for one kind alone four corners with six seams and the net of four ports with four corners.

**Put in:** half a unit of turning at each corner; that an end which passes turns it, by any angle about any axis, softly; a minus for two different ends at one corner, never two alike there; half units with footprints along the seams, and with them a quarter of a cycle for each crossing. *No angle, no axis, no hand, and nothing that makes electrons and positrons turn a corner alike.* The turns are taken as slow: they have no flicker of their own.

## 6. The lines, fixed before any run named above

*Which decide:* **Q2454, Q2455 and Q2459.** *Which can hardly fail:* Q2454, by point 4 above, and Q2460 on the net of four ports.

- **Q2454, it decides.** Very many kinds, soft, five nets, three draws each: each of the 15 runs ends within 0.002 of the exact rule's level, and at 95 of 100 corners all overlaps are below 0.05, for electrons and for positrons.
- **Q2455, it decides.** One kind alone, soft, both nets, four draws each: each of the eight runs ends on a level of the exact rule, to 0.002, with every overlap below 0.05.
- **Q2456.** In all runs of Q2454 electrons and positrons end with the same turn at every end (one less their overlap below 0.01, a sign apart). So they do if they start near opposite thirds (`ports2`, `foam2`, `1`, two draws each). Held there, the level is at least 0.3 pairs above the exact rule's.
- **Q2457.** Turns about the seams only, five nets, two draws each: at 95 of 100 corners all overlaps end below 0.05, that is at a third of a turn, all four the same way round; of these corners a share of 0.3 to 0.7 is left.
- **Q2458.** A plus for two different ends, one kind alone, both nets, two draws each: nothing winds up. At every corner the mean of the six overlaps stays above 0.8.
- **Q2459, it decides.** New corners in a wound-up vacuum, very many kinds, `ports2`, `foam2`, `1`, three draws each. Soft: back on the exact rule's level to 0.002, all new corners' overlaps below 0.05. Stiff, $\kappa=0.2$: the largest overlap at a new corner ends within 0.05 of the largest at an old one.
- **Q2460.** Nearly no turn anywhere, very many kinds, $\kappa=0.2$, the same nets, two draws each: the vacuum does not get there by itself. It stays at least 0.3 pairs above the runs of Q2459 with the same stiffness.
- **Q2461, the one I am least sure of.** The same with a seed: the whole net winds up, to within 0.02 of the level of Q2459 with the same stiffness.
- **Q2462.** One kind alone, $\kappa=0.1$, both nets, two draws each: it winds up all the same, every overlap below 0.3.

*Without a line:* what happens if the footprints' signs are not let settle; how stiff is too stiff for a new corner; other prices.

**What would change.** *If Q2454 and Q2455 hold:* no part has to click by a third of a turn. Half a unit at each corner that a passing end turns at all, softly, is enough, and the flicker does the rest. *If Q2459 holds, too:* a new voxel's corners take on the rule from the vacuum they come into, which is Grant's idea of 24 December in one more form. *If Q2454 misses:* the net gets stuck where one corner alone does not. *If Q2455 misses:* it is a matter of many kinds. *Either way:* the half unit, the soft turn and the minus for two different ends stay put in, no part of a foam is named for them, it is no support for voxels, and a second reader goes over it.

*Energy.* In: nothing from outside. Stored: at $\kappa$ above nought what the turns hold. Out: what the flicker wins as it winds up, about one pair, 1,770 J, a corner and kind, against a vacuum with no turn. Two vacua compared, the gap is the win itself. If a corner winds up fast it comes out as heat, if slowly as work. *What takes it is not asked here.*

## 7. Changed at 03:17Z, after the first three runs of Q2454 and before all others

*What the three showed* (net of four ports, all three draws). All corners stood at right angles, and at every end electrons and positrons had the same turn, a sign apart. But the level stayed 0.03 to 0.04 pairs above the exact rule's, and the runs kept hopping instead of settling, up by as much as 0.19 pairs in a round. The sign is why. At one seam in seven the positrons had ended a full turn away from the electrons. At one corner that changes nothing. But then the two sorts see different ring signs, and a footprint's sign can't suit both. **So Q2454 misses.** I stopped the batch there.

*What it says.* The turn should not belong to the end that passes but to the port it passes through, like the twist of a rifled barrel, the same for whatever goes through. That puts in less and not more: one dial for a port instead of one for each sort of end.

*What is changed, before the runs it is about:*

- The script. A port now has one turn for all; the word `each` gives electrons and positrons turns of their own again. A run that finds no new lowest level for 60 rounds has its footprints' signs held from then on, so that it can settle.
- The other twelve runs of Q2454 and the runs of Q2456 go on as planned, with `each`.
- Q2457, Q2459, Q2460 and Q2461 are run with one turn for each port. Their words stay as they are.
- **Q2463, it decides now, in the place of Q2454.** One turn for each port, very many kinds, soft, five nets, three draws each: each of the 15 runs ends within 0.002 of the exact rule's level, and at 95 of 100 corners all overlaps are below 0.05.
- Q2455, Q2458 and Q2462 had one turn for each port from the start.
