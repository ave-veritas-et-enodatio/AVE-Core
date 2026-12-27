# The flip rule wins on five-sided walls, too. On a foam with nothing but walls of five sides the next best way to count costs the vacuum 362 to 371 J more for each corner and kind, about as much as on Kelvin's foam, and there the lead doesn't lean on the quarter of a cycle

**Date:** 2026-12-27, 05:43Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level. *Read by nobody else yet.* Paper only: work by hand and sums over the states of small nets and pieces of nets. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

Test note: `research/2026-12-27_does-the-flip-rule-still-win-where-walls-have-five-sides-definitions-and-tests_prereg.md`, lines Q2464 to Q2470, fixed at 04:42Z (`172fd8ab`), before any level of a net with five-sided walls was worked.

**Tags.** *Kind:* which way of counting two ends that trade places costs the vacuum least. *Where:* corners, seams and walls of a foam. *How fast:* levels at rest. *How strong:* a costly electron by hand, a light one in full, one kind of particle and its opposite. *Depends on the net:* yes, and here it is asked how much: walls with three, four, five and six sides.
**Inputs, named as Grant's ruling asks.** Planck's constant; light's speed; for joules a voxel distance of $3.5\times10^{-29}$ m, the widest that the measurements leave. All else that is put in stands in section 8.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*: worked on paper. *Added after*: not among the fixed lines.
**Unit.** One *pair*, 1,769 J at the widest voxel. Levels are for one corner and one kind. Step 0.75; price of an end 3, or 6 where it says so.

**Where this stands with Grant.** Question 157m, a step in question 154: what in a voxel keeps two electrons from sharing a place? *Asked by the coordinator, "does your flip rule still win on five-sided walls?", and Grant said "Sure" (27 December, 04:16Z).* The rule is Grant's own, of 26 December, 17:26Z: "Maybe it's a rule around which ports can line up/meet and if it flips one they all flip or something?" The check of section 9CX had noted that nobody had worked walls with five sides, the most common ones in foam.

![What one wall saves, and how far the next best way lies above the flip rule on five nets](2026-12-23_spherical-voxel-working-scripts/corners/the_flip_rule_wins_whatever_the_walls.png)

*Picture:* left, one flat, even wall by itself, each way at its best ring sign. Right, whole nets. The flip rule's level is exact everywhere; the next best way's is added up from pieces, and the range shows how much hangs on where the sum is cut off.

## 1. In short

- **It still wins.** On a foam with nothing but five-sided walls the flip rule lies lowest of the four fair ways to count, at both prices. The next best one costs 0.205 to 0.210 pairs more, *362 to 371 J for each corner and kind*. On a foam that fills flat space and has 48 five-sided walls among 54 it is 359 to 376 J. *Kelvin's foam, with four- and six-sided walls: 357 to 376 J.*
- **One five-sided wall saves the flip rule 105 J and the next best way about 1 J.** Every wall with an odd number of sides is like that: charge can run round it one way or the other, with the flip rule the two ways add up, with the next best way they cancel. Even walls help both.
- **What carries the lead.** A good third of it comes from those walls, the rest from the corners themselves, where two pairs can be made in either order. Corners don't ask how many sides a wall has. *That is why the lead changes so little from net to net, 285 to 376 J on the five in the picture.*
- **It doesn't lean on the quarter of a cycle here.** Take the quarter away and the lead on five-sided walls is still 326 J. On a foam of only three-sided walls the rule needs it (9CX). Real, settled foam has none of those (test note, section 5).
- **The golden ratio stands in the energy of a flat five-sided wall, but only because 72 degrees is that wall's own angle.** On the closed space where all seams meet at 109.47 degrees another number stands there, 1.633. *It is no evidence either way.*
- **Five of the seven lines hold, two miss.** Of the three that were to decide all hold, but one of them turned out to test nothing new. *My hand rule for walls without the quarter was wrong*, and two slips in the older sums were found and mended (section 7).
- Nobody else has read this. It rests on the same things put in as before: half units with footprints, and never two alike at one corner.

## 2. By hand: what one five-sided wall brings

*The ways to count* are three signs, for two ends that trade places: at two corners; two of the same charge at one corner; an electron with a positron at one corner. (- - -) is the flip rule. The middle one has to be a minus, or the vacuum favors a direction. That leaves four, each with positrons that step with the electrons' sign (*alike*) or with the other one.

With an end that costs much, $x$ pairs, a wall with five sides comes in at the fifth crossing. The five seams can be crossed in 120 orders. In 40 one pair is made, takes three steps and meets itself again (weight $1/16$); in 80 two pairs are made and one step is taken ($1/32$ and $1/64$, 40 orders each). For the two ways with a minus between corners, positrons alike, all terms pull the same way:

$$E_5=-\frac{5}{4x^4}\left(3\,q\,t+(3q-p)\,t^3\right),\qquad p=2\cos\alpha,\quad q=-2\cos\beta .$$

| wall | $\alpha$ | $\beta$ | $p$ | $q$ | $E_5x^4$ at step 0.75 |
|---|---|---|---|---|---|
| flat and even | 72° | 144° | 0.618 | 1.618, *the golden ratio* | -6.785 |
| on the closed space, seams at 109.47°, spins carried along straight | 74.21° | 144.74° | 0.544 | 1.633 | -6.889 |

*Both checked against the levels, the flat one to 15 digits.* For ways with a plus between corners each crossing also counts a quarter of a cycle, forward one way round and back the other. Five of them make $+i$ and $-i$, and the two ways round cancel: *nought*. With positrons that step the other way it is nought for all.

**Two things the test note had wrong.**
1. *It said that without the quarter all four ways win the same.* They don't. With a plus between corners the orders with one pair and those with two pull against each other: $\frac54\,|3qt-(3q-p)t^3|$, 2.317 in the place of 6.785 at step 0.75. With three sides there is only one sort of order, one pair and one step, so there it is true. I had carried it over from three to five without working it.
2. *It gave $2/3$ and $14/9$ for a wall whose seams meet at 109.47 degrees.* That forgets that a spin which is carried round the wall comes back turned by the 7.4 degrees the closed space bends there. The table has the right numbers.

## 3. One wall in full

A flat, even ring by itself, all states of its ends, price 3, the best ring sign for each way. *What the wall brings* is its level less what its open pieces bring, in pairs.

| sides | flip rule | the same in J | (+ - +), positrons alike | (+ - +), the other sign | (+ - -), the better one | (- - +) |
|---|---|---|---|---|---|---|
| 3 | -0.2014 | 356 | -0.0227 | -0.0138 | -0.0396 | -0.1870 |
| 4 | -0.1177 | 208 | -0.1068 | -0.0058 | -0.0628 | -0.0788 |
| **5** | **-0.0592** | **105** | **-0.0007** | **-0.0000** | **-0.0031** | **-0.0355** |
| 6 | -0.0311 | 55 | -0.0090 | -0.0064 | -0.0045 | -0.0149 |

A wall brings the flip rule about half as much with each side more. The next best way gets its share from even walls. From an odd one it gets a ninth of what the flip rule gets with three sides, and a hundredth with five. *At price 6 a five-sided wall brings the flip rule 0.0048 pairs and the next best way nothing.*

## 4. A foam with nothing but five-sided walls

*The net.* No such foam fills flat space without strain, but one fills a closed space: 120 voxels with twelve walls each, 600 corners, 1,200 seams, 720 walls, every corner at exactly 109.47 degrees (the 120-cell, *standard*). For the flip rule the level is exact, a table of 2,400 rows. For the others it is added up from all connected pieces: 35 open shapes with up to five seams, 2, 6, 22, 91 and 402 of them for each corner, and the closed wall as it lies there, each in full.

| way | price 3, up to 1, 2, ... 5 seams, then with the closed wall | over the flip rule | run on to the end | price 6 |
|---|---|---|---|---|
| **flip rule, exact** | **-1.3214** | | | **-0.6612** |
| the same from these pieces | -1.3274 | | -1.3273 | -0.6615 |
| (+ - +), alike | -1.365, -0.945, -1.161, -1.032, -1.116, **-1.1165** | **0.205, 362 J** | 0.238, 420 J | 0.037, 66 J |
| (+ - +), other sign | -1.298, -1.051, -1.135, -1.102, -1.116, **-1.1162** | **0.205, 363 J** | 0.210, 371 J | 0.030, 53 J |
| (- - +), alike, four seams | -1.365, -0.824, -1.184, -0.911, then -0.9540 | 0.367, 650 J | 0.250, 442 J | 0.045, 80 J |
| (- - +), other sign, four seams | then -0.9210 | 0.400, 708 J | 0.313, 554 J | 0.057, 100 J |
| (+ - -), alike, four seams | then -0.7591 | 0.562, 995 J | 0.375, 664 J | 0.075, 133 J |
| (+ - -), other sign, four seams | then -0.6797 | 0.642, 1,135 J | 0.356, 630 J | 0.069, 122 J |

*Run on to the end:* the steps swing to and fro and shrink; the last three give a guess at where they end. With the flip rule, where the answer is known, all these sums end 0.006 too low, since larger pieces are missing. The two rows with five seams are the ones to go by.

**By hand at price 6:** corners $6/x^3$ and walls $8.1/x^4$ make 0.034; worked, 0.030 to 0.037.

**What carries it.** The closed walls bring the flip rule 0.0723 a corner and (+ - +) 0.0009. So they make 0.071 of the lead of 0.205, the open pieces, that is the corners, the rest.

**Without the quarter of a cycle** (Q2469). On open pieces the quarter does the same as turning the sign of a positron's step (all pieces with up to four seams, to nine digits), so only the walls can tell. Next best then: (+ - +), 0.184 pairs or 326 J higher at price 3, 0.028 or 50 J at price 6.

**Positrons.** The flip rule itself wants them to step with the electrons' sign: with the other one it lies at -1.2027, 0.119 higher.

## 5. A foam that fills flat space

*Weaire and Phelan's*, eight voxels in a cube, 46 corners, 92 seams, 48 walls with five sides and 6 with six, here with straight seams, so its corners are uneven (101 to 127 degrees). Flip rule, exact as a sum over waves: -1.3145, only 0.007 from the foam above. Next best, all 131 shapes of pieces up to four seams and the closed five-sided walls: (+ - +) with the other sign for positrons, -1.1020, 0.2125 pairs or 376 J higher, 359 J if run on. At price 6 it is 52 J.

## 6. One voxel closed on itself: nothing new

A voxel with twelve five-sided walls can close on itself (Poincaré's space): five corners, ten seams, six walls. Q2468 asked for the flip rule's lead over all 64 sets of ring signs there. *It turned out to be a net that was worked before:* every corner touches every other in the same directions as on the smallest whole foam, five voxels with only three-sided walls. The levels agree to 15 digits. The lead of 0.212 pairs, 375 J, stands in Q2413 already. I had named the flaw beforehand (rings of three that are no walls) and not seen how far it goes.

## 7. How it was worked, and what I changed on the way

- *The script.* `corners/co_five.py`. The levels of the ways that have no table of rows are worked as in 9CX, all states of a piece's ends, the lowest one found by Lanczos' way. Checked: the flip rule worked that way against its exact level, to 13 digits; pieces on the closed space against the same pieces drawn in flat space, to 14.
- *The closed wall on the closed space* (*mended while this note was checked*): the runs over pieces had it drawn flat and even, but the open pieces inside it at the closed space's own angles, and the two don't go together. That gave the next best way 0.005 pairs too much, so the lead came out as 353 J in place of 362. Now the wall is worked as it lies there, seams at 109.47 degrees and spins carried along straight. With the flip rule its levels agree to 13 digits with those taken out of the foam itself, and it doesn't matter at which seam the round is cut.
- *First slip, mine:* my first way to leave the quarter out depended on which way the seams' arrows are drawn, and with it my hand rule seemed to hold. An even part in what a wall brings gave it away. Replaced by one that doesn't know arrows, and all runs it touched were done again.
- *Second slip, mine, and it reaches back to 9CX:* for pieces with six corners the script used short numbers (seven digits). That is always off upward, by some hundred-thousandths of a pair for one piece, and there are hundreds of pieces for each corner. Here everything is worked in long numbers, and the sums of 9CX for the next best way were worked again: they had come out too high by up to 0.0016 pairs at price 3 and by 0.009 to 0.012 at price 6. *Its note has the new numbers, dated. No line there changes its verdict.*
- *Third, a gap in 9CX that I had not named:* its sums stop at five seams, before the rings of six. One such ring brings the next best way at most 0.009 pairs if it is flat, as on Kelvin's foam, and 0.007 if it is bent like a chair, as on the net of four ports. A corner has two thirds of one on Kelvin's foam and two on the net of four ports. With them in, the lead is 0.202 on Kelvin's foam (0.210 before) and 0.161 on the net of four ports (0.174 before; the check of 9CX had 0.165 ± 0.012). The picture and section 1 have them in.
- The last run was stopped once for want of memory and finished where it had stopped.

## 8. What is put in, and the energy

**Put in, all as before:** half units with a footprint left on every lit seam, and the quarter of a cycle each footprint brings; that two alike never sit at one corner (it falls away with half a unit of turning at each corner, 9CY); a step of 0.75 and prices of 3 and 6, set by hand; one kind of particle; ends that sit at corners. *Taken from outside:* the 120-cell, Weaire and Phelan's foam.

**Energy in, stored and out.** Two vacua are compared, with everything at rest. *In:* nothing. *Stored:* the vacuum's own flicker, 1.3214 pairs or 2,338 J a corner and kind below a dark net with the flip rule, 1.1165 pairs or 1,975 J with the next best way. *Out,* if a vacuum could change over from the next best way to the flip rule: the difference, 362 J, as heat or work. Nobody pays, there is no gap, and nothing is counted twice: the level is the whole energy of ends, steps and pairs. *Who would take it is not named.*

## 9. The lines

| line | asked | came out |
|---|---|---|
| Q2464, *can hardly fail* | the formula for one five-sided wall, and nought for all others, nine digits, three steps, with the quarter and without | **misses.** With the quarter it stands to 15 digits. Without it I had the two ways with a plus wrong (section 2) |
| Q2465 | one five-sided wall at price 3: the flip rule 0.03 to 0.10 pairs, ways with a plus less than 0.01 | **holds:** 0.0592; 0.0031 at most |
| Q2466, *decides* | endless foam with only five-sided walls: the flip rule lowest at both prices, the next one at least 0.15 pairs higher at price 3 | **holds:** 0.205; at price 6 0.030 |
| Q2467, *least sure* | that lead is at least the 0.210 of Kelvin's foam | **misses:** 0.205. *With all put right Kelvin's foam has 0.202 itself* (section 7), so the two are level |
| Q2468, *decides* | one voxel closed on itself, 64 sets of ring signs: at least 0.05 lower than all others | **holds,** 0.212, *but it tests nothing new* (section 6) |
| Q2469, *decides* | without the quarter still lowest, both prices | **holds:** 0.184 and 0.028 |
| Q2470 | Weaire and Phelan's foam: at least 0.15, and the flip rule's level within 0.02 of the other foam's | **holds:** 0.2125 and 0.007 |

## 10. What it does not show, and what a second reader should look at

- *That there is a foam, that ends sit at corners, or that anything puts half units there.* The rule still has to come from something. What the half unit of turning at a corner is stays open (question 157l). It is no support for voxels.
- *One kind of particle only.* With very many kinds the lead grew on the nets of 9CX. On five-sided walls that has not been worked.
- *The rivals are the four fair ways, each with two ways for positrons.* Other ways to count that nobody has named are not beaten by this.
- *Where the sums are cut off* the next best way is uncertain by some 20 to 60 J. On Weaire and Phelan's foam they stop at four seams and leave its six-sided walls out, 6 of 54 (some 2 J, by section 3).
- *A second reader* should start with sections 2 and 7: the wall without the quarter, the arrows, and the closed wall as it lies on the closed space.

## 11. What is known already

- *Modes and Kamien*, "Spherical Foams in Flat Space", [arXiv:0810.5724](https://arxiv.org/pdf/0810.5724): the 120-cell as a foam that keeps Plateau's laws.
- *Weaire and Phelan's* foam: [here](https://en.wikipedia.org/wiki/Weaire%E2%80%93Phelan_structure). *Kraynik, Reinelt and van Swol*, ["Structure of random monodisperse foam"](https://scispace.com/pdf/structure-of-random-monodisperse-foam-1t5li5dw27.pdf): five-sided walls are the most common ones, three-sided ones absent.
- *Milnor*, ["On the 3-dimensional Brieskorn manifolds M(p,q,r)"](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnbries.pdf): the space that a voxel with twelve five-sided walls closes to.
- *Levin and Wen*, [cond-mat/0302460](https://arxiv.org/abs/cond-mat/0302460): line ends that exclude in a medium of lines; more in 9CX, section 15.

## 12. Next

Grant's second yes of the same morning: does the flip rule match a known braid rule, or a known string-net rule (question 157n)? Then what the half unit at a corner is (157l), my own step.

## 13. Files

`corners/co_five.py`, `co_five.sh` (all runs, half an hour on four cores), `co_table.py five` (every number above; its output is `out/table_five.txt`), `co_five_picture.py`; levels in `corners/out/five_*.json`. The sums of 9CX in long numbers: `out/signs_pieces_kelvin_p-p_5_*.json` and `out/signs_pieces_ports_p-p_5_*.json`, in the place of the old ones.
