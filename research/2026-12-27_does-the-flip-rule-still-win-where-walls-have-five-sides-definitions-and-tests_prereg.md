# Does the flip rule still win where a foam's walls have five sides? Definitions and tests

**Date:** 2026-12-27, 04:42Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, written before any level of a net with five-sided walls was worked. Paper sums only. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

**Tags.** *Kind:* which way of counting two ends that trade places costs the vacuum least, and what a wall with five sides does to that. *Where:* corners, seams and walls of a foam, one kind of particle and its opposite. *How fast:* levels at rest. *How strong:* a costly electron by hand, a light one in full. *Depends on the net:* that is what is asked here.

## 1. What is asked

*Grant's* flip rule of 26 December: "Maybe it's a rule around which ports can line up/meet and if it flips one they all flip or something?" It is exclusion, and of all fair ways to count it costs the vacuum least (9CX). *But how firmly depends on how many sides a wall has.* Four- and six-sided walls and foams of only three-sided ones were worked. **Five is the most common number in foam** (section 5), and the check of 9CX noted that nobody had worked it (F4). On 27 December the coordinator put it to Grant: "does your flip rule still win on five-sided walls?" with the energy it saves on such a wall. Grant, 04:16Z: "Sure".

It began with Grant's thought at 04:14Z that numbers which repeat in nature, like the golden ratio, might be tied to the vacuum's material. *The golden ratio decides nothing here:* it turns up on any ring of five equal parts, with the rule or without. It does show up in the energy (section 2), and section 2 says where from.

## 2. By hand, before the runs

*The ways to count* are three signs, as in 9CX: for two ends that trade places at two corners, for two of the same charge at one corner, for an electron with a positron at one corner. (- - -) is the flip rule. The middle one has to be a minus, or the vacuum would favor a direction. That leaves four fair ways, each with positrons that step with the electrons' sign (*alike*) or with the other one. *Unit:* a pair, its strength is 1; an end costs $x$, a step has the strength $t$.

1. **Only odd walls bring odd powers.** With $1/x$ small, the vacuum's level is a sum over crossings, one after the other, that lead from dark to dark. Every seam has to be crossed an even number of times, unless the crossings run round a wall. So a wall with five sides comes in at the fifth crossing, $1/x^4$, and nothing else does at that power but walls with three sides.
2. **Two ways round.** Five crossings carry one unit of charge round the wall, one way or the other. For these five no corner ever holds two ends at once, so only the sign between corners matters. *With a plus there* each crossing also counts a quarter of a cycle, forward one way and back the other: five of them give $+i$ and $-i$, and the two ways round cancel. *With a minus* the two add up if electrons and positrons step alike, and cancel if not. **So a five-sided wall helps the ways with a minus between corners, and with positrons alike, and no other.**
3. **How much.** The five seams can be crossed in 120 orders. In 40 of them one pair is made, takes three steps and meets itself again, with weight $1/16$. In 80 two pairs are made and one step is taken, with weights $1/32$ (40 orders) and $1/64$ (40 orders). A flat, even wall turns by 72 degrees at each corner, and what counts are $2\cos72^\circ=\phi-1$ and $2\cos144^\circ=-\phi$ with the golden ratio $\phi=1.618$. All terms have the same sign:

$$E_5=-\frac{5}{4x^4}\left(3\,\phi\,t+\phi^3t^3\right)\quad\text{for each five-sided wall,}$$

   at step 0.75 that is $-6.785/x^4$. Set beside a three-sided wall, $-3t/x^2$. *So the golden ratio stands in the energy, because 72 degrees is the five-sided wall's own angle.* In a foam it is not even exact: there the seams meet at 109.47 degrees and not at 108, the wall turns by 70.53 degrees, and in the place of $\phi-1=0.618$ and $\phi=1.618$ stand $2/3$ and $14/9$.
4. **All walls can have their best sign at once.** With all footprints' signs plus, a three-sided and a five-sided wall both lie lowest for the flip rule. Nothing pulls against anything.
5. **Without the quarter** all four ways win the same from such a wall, as with three sides. What is left then is what the corners bring by themselves: 6 to 18 over $x^3$ (9CX, section 6), and that does not ask for walls or quarters. *On the smallest whole foam the rule fell behind without the quarter. There its lead came from the walls. Here I expect the corners to keep it ahead.*

*So for a costly electron on a foam with only five-sided walls, $w_5=1.2$ of them for each corner:* the flip rule lies lowest, by $6/x^3+8.1/x^4$ pairs a corner.

## 3. How it is read off

`corners/co_five.py`. A light electron, step 0.75, price 3, and at twice the price.

- **One wall in full.** A flat, even ring of three, four, five or six corners, all states of its ends. *What the wall brings* is its level less what its open pieces bring. All four ways, positrons alike or not, both signs of the ring, with the quarter and without.
- **A foam with nothing but five-sided walls.** There is none in flat space without strain, but there is one on a closed space: 120 voxels with twelve walls each, 600 corners, 1,200 seams, 720 walls, every corner at exactly 109.47 degrees (the 120-cell). *Modes and Kamien* (section 6) show that it keeps Plateau's laws, also when it is drawn in flat space as one cluster with voxels of unlike size. The flip rule's level on it is exact, a table of 2,400 rows, with an end's spin carried along straight. The others are added up from all connected pieces of up to five seams, each in full, the closed wall among them. For (- - +) and (+ - -), which lay far above so far, up to four seams and the closed wall.
- **One such voxel closed on itself.** Five corners, ten seams, six five-sided walls (Poincaré's space). All 64 sets of ring signs, all four ways, no pieces. *A flaw, known beforehand:* here every corner touches every other, so there are also rings of three that go round the closed space and are no walls.
- **A foam that fills flat space and has mostly five-sided walls:** Weaire and Phelan's, eight voxels a cube, 46 corners, 48 five-sided and 6 six-sided walls. The flip rule exact, as a sum over waves; the others from pieces.

## 4. The lines, fixed before any run named above

*Which decide:* **Q2466, Q2468 and Q2469.** *Which can hardly fail:* Q2464.

- **Q2464.** The formula of point 3, and nought for the ways that it says get nothing, by numbers to nine digits, at steps 0.25, 0.75 and 1.5, all four ways, with the quarter and without.
- **Q2465.** One five-sided wall in full at price 3: it brings the flip rule between 0.03 and 0.10 pairs, 53 to 177 J, and the ways with a plus between corners less than 0.01, positrons alike or not.
- **Q2466, it decides.** On the endless foam with only five-sided walls the flip rule lies lowest of the four ways, positrons alike or not, at both prices. At price 3 the next one lies at least 0.15 pairs a corner higher, 265 J.
- **Q2467, the one I am least sure of.** That lead is at least as large as on Kelvin's foam, 0.210 pairs at price 3.
- **Q2468, it decides.** One voxel closed on itself, price 3: over all 64 sets of ring signs the flip rule's lowest level lies at least 0.05 pairs a corner under the lowest of all others.
- **Q2469, it decides what the lead rests on.** *Without* the quarter the flip rule still lies lowest on the endless foam with five-sided walls, at both prices.
- **Q2470.** On Weaire and Phelan's foam the lead at price 3 is at least 0.15 pairs, too, and the flip rule's own level is within 0.02 of the one on the foam with only five-sided walls.

*Without a line:* what a wall brings by its number of sides; other prices; how much the last pieces still bring.

**What would change.** *If Q2466 and Q2468 hold:* the gap that the check named is closed, and the flip rule stands on the walls that foam has most of. *If Q2469 holds:* on those walls it does not rest on the quarter of a cycle, unlike on three-sided ones. *If Q2466 misses:* the vacuum does not pick exclusion on an ordinary foam, and 9CX, 9CZ, 9MA and 9MB fall back to foams with even walls. *Either way:* what is put in stays put in (never two alike at one corner, half units with footprints), it is no support for voxels, and a second reader goes over it.

*Energy.* Two vacua are compared, nothing is taken in and nobody pays. The lead is what the vacuum would give off for each corner and kind of particle if it could change over from the next best way to the flip rule.

## 5. How many sides walls have

- *Real foam of like-sized voxels:* by Kraynik, Reinelt and van Swol, ["Structure of random monodisperse foam"](https://scispace.com/pdf/structure-of-random-monodisperse-foam-1t5li5dw27.pdf) (2003), Matzke counted 13.70 walls a voxel, which makes 5.12 sides a wall. Five-sided walls were the most common, **three-sided ones were absent** and seven-sided ones rare, and their own foams agree once they have settled. By a [lecture](https://boulderschool.yale.edu/sites/default/files/files/%5B2%5Dstructure.pdf) nearly all walls have four, five or six sides, and the most common voxel has one four-sided, ten five-sided and two six-sided walls.
- *The foams without order of this branch* (`1`, `2`, `3`, counted for this note, 60 voxels each) are not settled that far. Five-sided walls are the most common there, too, 27 to 34 in 100, but 6 to 12 in 100 have three sides.
- *Kelvin's foam and the net of four ports,* on which most of 9CX was worked, have none with five.

## 6. What is known already

- *Modes and Kamien*, "Spherical Foams in Flat Space", [arXiv:0810.5724](https://arxiv.org/pdf/0810.5724): foams of like cells on a closed space, the 120-cell among them, keep Plateau's laws, there and in flat space.
- *Weaire and Phelan*'s foam, [1993/94](https://en.wikipedia.org/wiki/Weaire%E2%80%93Phelan_structure): a quarter of the voxels have twelve five-sided walls, three quarters twelve five-sided and two six-sided ones, with 0.3% less surface than Kelvin's.
- What the earlier notes name: Levin and Wen, Lieb, Nie, Katsura and Oshikawa (9CX, section 15).
