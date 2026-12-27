# Can a new corner come in without leaving a trace, and does it need a ground? Definitions and tests

**Date:** 2026-12-27, 01:36Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, written before any run with strings from corner to corner that cost something, and before any run in which a corner comes in little by little. Paper sums only. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

**Tags.** *Kind:* what the strings of a foam's corner are tied to. *Where:* one string costs by itself, but what is left over is a matter of the whole foam. *How fast:* levels at rest; how slow is slow enough is worked by hand from them. *How strong:* in full, one kind of particle on small pieces. *Depends on the net:* seams that meet at 109.47 degrees.

## 1. What is asked

*Grant*, 24 December, 19:13Z: "Even if it's slow, that doesn't mean it's not continuous process, right? So even if a new voxel doesn't appear right away, that pressure of another one starting to form could always be there." And 25 December, 18:39Z: "what if the bonds are fixed orientation/phase, and they remember the twist, but converge with 2 full rotations?"

Section 9CZ (question 157i) took a corner as a plain body that hangs on its four seams and remembers one full turn. It is of one of two sorts: home after one full turn, then electrons share, or home only after two, then they keep apart. If a full turn costs it a little, the vacuum's flicker settles every corner on the second sort, new ones too. *There the far ends of the strings were held by something that doesn't turn, the voxels.* Two things were left open. A new corner gave off 370 to 980 J as it settled, and nothing found takes that. And nobody had asked what happens if the strings are not held by the voxels but run on to the next corners.

*Question 157j: can a new corner come in without leaving a trace, and does it need a ground for that?* A step in question 154, what in a voxel keeps two electrons from sharing a place? *My own step, not Grant's pick and not the coordinator's.*

**A ground** here is a thing that holds the far end of a corner's strings and doesn't mind a full turn itself. In section 9CZ the voxels are the ground, which goes with fixed ports. *Without a ground* a seam is an axle from one corner to the next, and only what the two are turned against each other counts.

## 2. By hand, before the runs

**A step turns both ends of its seam alike.** An end that crosses a seam turns the corner it leaves back, and the corner it comes to forward, each about the seam as seen from there. That is the same third of a turn for both. So its own axle isn't wound, only the strings to the other neighbors are.

**Without a ground sorts change in twos.** A string from corner A to corner B feels a full turn of A just as one of B. What it costs then changes the sorts of A and B together, never one alone. *So whether the number of corners of the second sort is even or odd stays as it is for good.* If the number that fits is off by one, one corner of the wrong sort is left over. It can move on from corner to corner, but it can't go. Two of them can.

**It is the odd electron on a superconducting island.** There, too, all go in pairs, and an odd one left over costs the gap, unless there is a ground it can leave to. *A likeness in the bookkeeping, not a claim that a foam is a superconductor.*

**When is one left over?** A new corner that splits off from an old one, at rest and slowly, sits as the old one does. The full turn of the old one is then the full turn of both. That keeps the product of all signs, plus for a corner of the first sort, minus for one of the second. With n corners more, all of the second sort, the product has changed by n minus signs. *So if n is odd, one corner of the wrong sort is left over, however slowly it is done.*

| what happens | corners more | one over? |
|---|---|---|
| a voxel starts in a wall | 0 | no |
| a voxel starts on a seam | 2 | no |
| a voxel starts at a corner, one corner becomes four | 3 | **yes** |
| neighbors swap, two corners become three | 1 | **yes** |
| neighbors swap back, three become two | 1 less | **yes** |
| a whole voxel, in a foam of good order | 6 | no |

A swap can also heal: one wrong corner and one right one become three right ones.

**With a ground nothing is kept.** Then a corner can change its sort alone. If nothing else is kept either, the lowest level stays apart from the next one all the way as the corner comes in. A slow arrival then stays in the lowest state, gives off no heat, and hands what it wins to whatever brings it in, as work. *Standard, Zener 1932:* what is left behind falls off as an exponential of (smallest distance between the two levels)$^2$ times the time.

**What a leftover would weigh.** From section 9CZ's table, no cost: one wrong corner lies 0.415 pairs higher on four corners, 1.113 on the net of four ports, 734 and 1,970 J for one kind of particle at a voxel distance of $3.5\times10^{-29}$ m. The whole sky weighs some $3\times10^{-95}$ J a voxel. *So no more than about one voxel in $10^{97}$ may have one.*

**How strong the strings may be, roughly.** With $T$ for one full turn of one string, the law cos and first order in $T$: the leftover moves on with a strength of up to $T/2$ for each string, which brings its cost down; two wrong neighbors come in to a share of about $(T/2)^2$ times the mean square of the cosine, over the square of what they cost, for each string. Four corners: two wrong ones cost 0.643 pairs, so at $T=0.25$ some 4 or 5 corners in 100 are wrong, at 0.5 some 16.

**Two that trade, one wrong corner about.** Beside one electron alone, a trade round a wall takes the same steps and differs at one corner only, where the one leaves before the other comes. If that is the wrong one of four corners, the trade counts plus, else minus. *On the mean one half, with a minus.*

## 3. How it is read off

*All can be right, one is left over:* the lowest states with an even and an odd number of corners of the second sort, on pieces with four corners. *The share of the right sort, the trade, rings that are definite:* as in the test note of question 157i. *A corner comes in little by little:* the crossings over its seams, steps and pairs, grow from nothing to full strength, in nine steps, everything else as it is. That is one way in among many.

## 4. What I had seen

- *Nothing for a full turn,* to try the script (`co_ground.py`): four corners -4.107173 with an even number of the second sort, -3.692102 with an odd one; one wall -2.066256 and -1.834946. These are the levels of section 9CZ with none and with one of the first sort. The same on one wall by a second script that knows nothing of sorts and turns each corner's matrix step by step, to eight digits.
- Section 9CZ's runs with a ground at full strength.
- No run without a ground in which a turn costs something. No run in which a corner comes in little by little.

## 5. Words and what is put in

*Unit:* a pair, 1,769 J at a voxel distance of $3.5\times10^{-29}$ m. Step 0.75, price 3, one kind of particle and its opposite, two spins. *Four corners:* six seams, four walls of three corners. *Four ports:* the net of four ports with four corners, eight seams, all rings even. *Two laws,* as in section 9CZ: cos, $T(1-\cos\frac\theta2)/2$, and square, $T(\theta/360^\circ)^2$, with $\theta$ the angle by which one string is wound. **Put in:** a body at each corner that a crossing clicks on by a third of a turn, always the same way round; that it remembers a full turn; what that costs, and what the strings are tied to; half units with footprints along the seams, and with them a quarter of a cycle for each crossing; a minus for two different ends at one corner, never two alike there.

## 6. The lines, fixed before any run named above

*Which decide:* **Q2448, Q2449 and Q2452.** *Which can hardly fail:* Q2447 and Q2453.

- **Q2447.** Four corners and the net of four ports, both laws, strings at one pair: on a state drawn by lot the strings move nothing between the even and the odd, to $10^{-12}$.
- **Q2448, it decides.** No ground, a quarter of a pair for a full turn of one string, both nets, both laws: where all can be right, every corner is of the second sort to at least 0.90.
- **Q2449, it decides.** No ground, four corners, both laws, strings at 0.25, 0.5, 1, 2, 4 and 8 pairs: wherever two electrons that trade places count a minus of at least one half in size, on the mean over all walls and ways, the one left over costs at least 0.05 pairs. *That is, the rule can't be had without the leftover.*
- **Q2450.** At a quarter of a pair the one left over costs at least 0.15 pairs on four corners and at least 0.5 on the net of four ports, both laws.
- **Q2451.** Four corners, one left over, a quarter of a pair, both laws: two that trade count a minus on the mean, but a smaller one, between -0.8 and -0.2.
- **Q2452, it decides.** With a ground, four corners, a full turn at a quarter and at half a pair, both laws, the last corner comes in little by little: at each of the nine steps the next level lies at least 0.05 pairs above the lowest.
- **Q2453.** No ground, a quarter of a pair, both laws, the same way in: at the start "all can be right" and "one is left over" are equally high, to a millionth of a pair; at full strength they lie as far apart as in Q2450's run.

**What would change.** *If Q2448, Q2449 and Q2452 hold:* corners tied to each other alone keep electrons apart just as well, but an odd number of new corners always leaves one behind that is far too heavy for the sky. Tied to the voxels a slow arrival is clean. So the hardware needs a ground, and fixed ports give one. *If Q2449 misses:* there are strings for which electrons keep apart and nothing is left over, and no ground is needed. *If Q2452 misses:* a slow arrival can get stuck even with a ground, or has to be slower by as much as the two levels come closer. *If Q2448 misses:* a quarter of a pair is too much without a ground. *Either way:* no part of a foam is named that clicks a corner on, it is no support for voxels, and a second reader goes over it.

*Energy.* In: what brings the corner in, from outside of this sum. Stored: what the strings hold. Out: with a ground and a slow arrival nothing as heat, and what the flicker wins goes back as work. Without a ground and with an odd number of corners what one wrong corner costs stays behind for good. *What does bring voxels in, and whether it takes that work, is not asked here.*
