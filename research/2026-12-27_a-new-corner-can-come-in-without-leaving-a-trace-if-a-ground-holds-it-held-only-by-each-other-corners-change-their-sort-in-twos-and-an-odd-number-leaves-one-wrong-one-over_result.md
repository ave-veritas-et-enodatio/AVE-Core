# A new corner can come in without leaving a trace if a ground holds it and a lit seam costs a little. Held only by each other, corners change their sort in twos, and an odd number of new ones leaves one wrong one over

**Date:** 2026-12-27, 02:03Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` · **Lane class:** result note, hypothesis level.
**Test note:** `research/2026-12-27_can-a-new-corner-come-in-without-leaving-a-trace-and-does-it-need-a-ground-definitions-and-tests_prereg.md` (question 157j, lines Q2447 to Q2453, fixed 01:36Z, `c359f648`, before any run named there).
**Status:** worked, then *read blind by another Claude on 27 December, 09:36Z (12 points, P1 to P12, all taken over, section 12).* **The exact part, the counts and all stored numbers stand. "Without leaving a trace if a ground holds it", as this note first said in its title, does not hold for a corner with four seams, and a foam's corner has four: a second thing is kept there that no ground touches. It takes a lit seam that costs a little as well.** *No person has checked it.* **Of 7 lines 3 hold and 4 miss. Of the three that decide, Q2448 holds, and Q2449 and Q2452 miss as worded,** the first because I had set numbers of two different states side by side, the second because two levels come somewhat closer than I had asked for. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.
**Whose choice:** mine, not *Grant's* and not the coordinator's, who can both redirect it. It takes up *Grant's* words of 24 December, 19:13Z: "Even if it's slow, that doesn't mean it's not continuous process, right? So even if a new voxel doesn't appear right away, that pressure of another one starting to form could always be there", and of 25 December, 18:39Z: "what if the bonds are fixed orientation/phase, and they remember the twist, but converge with 2 full rotations?"
**Tags.** *Kind:* what the strings of a foam's corner are tied to. *Where:* one string costs by itself; what is left over is a matter of the whole foam. *How fast:* levels at rest, slowness by hand. *How strong:* in full, one kind of particle on small pieces. *Depends on the net:* the first part doesn't; the numbers do.

## 1. In plain words

Four voxels meet at a corner. For electrons to keep apart the corner has to be of the right sort: home only after two full turns. Section 9CZ found that the vacuum's flicker turns every corner into the right sort, new ones too, if a full turn costs it a little. There each corner was tied to the voxels around it, and the voxels don't turn.

**What if corners are tied only to each other?** Then nothing in the vacuum could ever notice a full turn of *all* corners at once. So its sign is kept for good, and corners can go from wrong to right only two at a time. If an odd number of corners comes in, one wrong one is left over. It is like a three-phase line without a neutral: what doesn't cancel has nowhere to go. Or like the odd electron on a superconducting island, which stays and costs the gap.

**What if they are tied to the voxels, too?** Then the odd one has somewhere to go. A corner that comes in slowly settles as it comes. A weak tie will do, if the voxel takes its time.

**But that is only half of it** (*corrected after the check; I had written "nothing is left behind, and no heat is given off"*). A foam's corner has four seams, and my runs had corners with three. With four, a second thing is kept for good, whatever holds the corner: whether the number of seams that count with the wrong sign is even or odd. It is like the dots on a motor's windings: a new winding goes in with its dots or against them, and if nothing notices, it is a toss. So **every new corner has an even chance of leaving one seam of the wrong sign behind, some 700 J in Kelvin's foam, however slowly it comes in.** What cures it is a footprint that costs a little, for good or only until the corner is in. Then sort and sign both come out right.

**So a voxel's hardware needs two things:** a ground, something that holds each corner, however weakly, and doesn't itself care about a full turn; and something that notices whether a seam carries a footprint. Voxels with fixed ports that are locked to each other give the first. A loose voxel does not. For the second nothing is named.

## 2. The exact part, by hand

**Without a ground the sign of a full turn of all corners is kept.** Every string runs from one corner to another and feels only what the two are turned against each other. Every crossing turns corners by a third and doesn't care where they started from. So a full turn of all corners together changes nothing, at any time, also while voxels come in, swap or go. Its sign is the product of the corners' signs, plus for one that is home after one full turn, minus for one that is home only after two. With N corners, all of the right sort, it is $(-1)^N$. *If N changes by an odd number the sign no longer fits, and one corner is of the wrong sort.* It can wander. It can't go, unless it meets another one.

**When is N changed by an odd number?**

| what happens | corners more | one over? |
|---|---|---|
| a voxel starts in a wall | 0 | no |
| a voxel starts on a seam | 2 | no |
| a voxel starts at a corner, one corner becomes four | 3 | **yes** |
| neighbors swap, two corners become three, or back | 1 more or 1 less | **yes** |
| a whole voxel, in a foam of good order | 6 | no, *as a mean over a crystal* (P1: one voxel more put into Kelvin's foam leaves it out of order around it, and then what its steps add up to decides) |

And a corner is where a voxel starts most easily (*standard, Clemm and Fisher 1955, for grains in a metal*). With walls that all pull alike the hump to get over is 10 in 100 of that of a voxel that starts away from all walls, on a seam 16, in a wall 31 (their formulas, worked out here).

**A swap can heal, too.** One right corner and one wrong one have a minus together, and so have three right ones. So a swap next to a wrong corner can turn the two into three right ones. That is why nothing has to stay behind once a whole voxel has come in, in a foam of good order: three corners at the start, then three swaps, and the last one can take the wrong one away. In a foam without order voxels don't all bring six corners, so there some come out odd.

**With a ground nothing of this is kept.** A corner that is also tied to something that doesn't turn can change its sort alone.

## 3. What the runs say

Four corners have six seams and four walls of three corners, the net of four ports with four corners has eight seams and even rings only. One kind of particle, price 3. *A pair* is 1,769 J at a voxel distance of $3.5\times10^{-29}$ m.

| | full turn of one string, pairs | right corners, all can be right | what one left over costs, pairs (J) | two of the flicker's own electrons that trade | two electrons more: trade | two electrons more: one left over costs |
|---|---|---|---|---|---|---|
| four corners, cos | 0.25 | 0.912 | 0.108 (191) | -0.88 | -0.99 | 0.910 |
| four corners, cos | 0.5 | 0.600 | 0.011 (20) | -0.13 | -0.98 | 0.743 |
| four corners, cos | 1 | 0.535 | 0.002 (4) | -0.03 | -0.85 | 0.283 |
| four corners, cos | 2 | 0.512 | 0.000 (1) | -0.01 | -0.08 | 0.006 |
| four corners, square | 0.25 | 0.986 | 0.279 (494) | -0.98 | -1.00 | 0.963 |
| four corners, square | 0.5 | 0.828 | 0.066 (117) | -0.85 | -0.99 | 0.879 |
| four corners, square | 1 | 0.556 | 0.006 (10) | -0.10 | -0.95 | 0.668 |
| four corners, square | 2 | 0.522 | 0.001 (2) | -0.03 | -0.74 | 0.174 |
| net of four ports, cos | 0.25 | 0.993 | 0.843 (1490) | | | |
| net of four ports, cos | 0.5 | 0.928 | 0.376 (664) | | | |
| net of four ports, square | 0.25 | 0.995 | 0.964 (1705) | | | |
| net of four ports, square | 0.5 | 0.981 | 0.760 (1344) | | | |

*The new corner comes in, tied to the voxels, on four corners* (three seams at each; for four seams see section 12): how far the next level lies above the lowest, in pairs, while the crossings over its seams grow from nothing to full strength.

| a full turn costs | 0 in 100 | 12 in 100 | 25 in 100 | 38 in 100 | 50 in 100 | 62 in 100 | 75 in 100 | 88 in 100 | 100 in 100 |
|---|---|---|---|---|---|---|---|---|---|
| cos, 0.25 | 0.182 | 0.182 | 0.183 | 0.182 | 0.159 | 0.131 | 0.114 | 0.128 | 0.163 |
| cos, 0.5 | 0.416 | 0.415 | 0.414 | 0.411 | 0.407 | 0.399 | 0.377 | 0.331 | 0.280 |
| square, 0.25 | 0.062 | 0.059 | 0.052 | 0.042 | 0.042 | 0.069 | 0.117 | 0.178 | 0.230 |
| square, 0.5 | 0.223 | 0.219 | 0.207 | 0.187 | 0.159 | 0.125 | 0.099 | 0.108 | 0.154 |

*Tied only to each other, the same way in, a quarter of a pair a string:* how far one left over lies above all right.

| | 0 in 100 | 12 in 100 | 25 in 100 | 38 in 100 | 50 in 100 | 62 in 100 | 75 in 100 | 88 in 100 | 100 in 100 |
|---|---|---|---|---|---|---|---|---|---|
| cos | 0.000 | 0.000 | 0.000 | 0.001 | 0.002 | 0.006 | 0.017 | 0.046 | 0.108 |
| square | 0.000 | 0.000 | 0.000 | 0.003 | 0.016 | 0.056 | 0.118 | 0.196 | 0.279 |

## 4. Lines, one by one

- **Q2447 holds.** *It can hardly fail.* Strings at one pair move nothing at all between even and odd, on both nets, with both laws, to the last digit the machine has.
- **Q2448 holds.** *It decides.* No ground, a quarter of a pair a string: 0.912 and 0.986 of the right sort on four corners, 0.993 and 0.995 on the net of four ports. I had asked for 0.90. *Close on four corners with the law cos.*
- **Q2449 misses.** *It decides.* Two electrons put on four corners still count a clear minus with strings of half a pair and one pair (law cos) and one and two pairs (law square), where the one left over costs the empty vacuum next to nothing, 0.011 pairs and less. *Why:* two electrons on four corners hold the corners right by themselves. With them about, the one left over costs 0.28 to 0.91 and 0.17 to 0.96 pairs in the same runs. I had set a number for the empty piece beside a number for the full one. *Read off the empty vacuum for both, the two do go together* (section 5), but that is added after the lines and doesn't turn the miss into a hit.
- **Q2450 misses,** by one of four numbers. 0.108 pairs on four corners with the law cos, where I had asked for 0.15. The others: 0.279, and 0.843 and 0.964 on the net of four ports.
- **Q2451 misses.** One left over, two that trade: -0.12 and -0.13, where I had asked for -0.8 to -0.2. *Why:* I had forgotten that a wrong corner spoils the rings through it, see section 6. Then an electron alone has no definite sign there either.
- **Q2452 misses.** *It decides.* The next level never touches the lowest, but in one of the four runs it comes closer than I had asked for: 0.042 pairs, 74 J, with the law square at 0.25, instead of 0.05. The other three stay at 0.099 or more. *What that changes:* a slow arrival has to be slower, by the square of that.
- **Q2453 holds.** *It can hardly fail.* All right and one left over start at the same height, to the sixth digit, and end as far apart as in Q2450's runs.

## 5. Too strong a hold spoils the rule, with or without a ground

Without a ground a string between two corners may cost about a quarter to half a pair for a full turn, 440 to 890 J with one kind of particle. On the net of four ports 99 corners in 100 are still right at a quarter of a pair, 93 to 98 at half a pair. On four corners it is 91 to 99 and 60 to 83. Section 9CZ found half a pair for a whole corner, all its strings together, so this is no less. More kinds should bear more, as they did there (*not run*).

**The rule and the one left over go together,** *for these two laws, and that is no general rule* (P5: a string that is slack up to half a turn and costs only beyond it does without, by a mean field, for a full turn of some 0.77 to 0.85 of a pair; and five corners with at most two ends, cos at 0.08, show a trade of -0.75 beside a cost of 0.026). Read off one and the same state, wherever two that trade count a clear minus, the one left over costs something, and where it costs next to nothing, the minus is gone (*added after the lines,* in the table the columns "what one left over costs" and "two of the flicker's own electrons"). *By hand, for an endless net:* if the strings win, all corners sit alike. Then a trail of lit seams costs by its length, because the corners along it sit differently from their neighbors, and an electron isn't free any more. So wherever an electron runs free, one left over is a thing of its own, with a cost. *This is by likeness with Ising's model in a cross field, not a proof.*

## 6. How heavy the one left over is

With strings of a quarter of a pair it costs 0.108 and 0.279 pairs on four corners, 0.843 and 0.964 on the net of four ports, 190 to 1,700 J for one kind of particle. With nothing for a full turn it was 734 and 1,970 J (section 9CZ). It is lighter now because it can wander from corner to corner. More kinds should make it heavier (*not run*).

The whole sky weighs some $3\times10^{-95}$ J a voxel. *So at most one voxel in some $10^{97}$ to $10^{98}$ may have one.* If every new voxel left one for good, the sky would be too heavy by just that factor. Two that meet can cancel, but then they give off as much as heat or light, which is no better.

**A wrong corner spoils the walls around it.** A ring of footprints that runs through it, done twice, counts a minus where it used to count a plus. So once round is worth i or minus i, both equally good, and neither an electron alone nor two that trade have a definite sign there. In the runs with two electrons about, a ring keeps a fifth to a quarter of its value (0.20 to 0.25), as if only the one wall of four counted that misses the wrong corner.

## 7. With a ground: how slow is slow, how weak is weak

*Corrected after the check: all of this is the corner's own sort, on corners with three seams. The sign of its seams is another matter, section 12.*

On four corners tied to the voxels, with a full turn at a quarter and at half a pair, the lowest level and the next one never meet while the last corner comes in. They come closest at 0.042 pairs, 74 J, with the law square at 0.25, when the corner is about half grown. In the other three runs it is 0.099 pairs or more. So a slow corner stays on the lowest level all the way, and that level ends in section 9CZ's vacuum, with the rule at the new corner as at the old ones.

**How slow.** *This sum holds for a tie of a quarter of a pair and more; for a weak one see section 12 (P6).* By the standard formula for two levels that pass each other (*Zener 1932*), the share left behind falls off as $\exp(-\frac{\pi}{2}g^2t/\hbar D)$, with g the smallest distance between the two levels, D how far they move past each other, t the time. For less than one in $10^{98}$, with g = 74 J and D up to two pairs, t has to be some $10^{-32}$ s. That is some 80,000 times what light takes across a voxel. *A rough sum,* for one corner of four, and only for its sort. How much light a voxel shakes loose as it comes in is not asked here.

**How weak.** *Added after the lines:* strings of a quarter of a pair between the corners, law cos, and besides a tie to the voxels of only 0.05 or 0.01 pairs for a full turn, 90 or 18 J. The even and the odd then no longer start at the same height. All the way in, the next level stays at least 0.097 or 0.036 pairs above the lowest. That is two to four times the tie, since on this piece all four corners are tied. *Corrected after the check* (I had 24,000 electron volts for a corner that takes a second, by a formula for levels that pass each other): with a weak tie the two sorts lie one full turn's cost apart at first and then move away from each other, and what counts is how gently that begins. If the corner's strength grows e-fold in a time $\tau$, smoothly, the share left wrong is $\exp(-\pi T_0\tau/\hbar)$, and one in $10^{98}$ asks for $T_0\tau=72\,\hbar$: $5\times10^{-14}$ electron volts for a second, $10^{-31}$ for the age of the universe. If it starts with a jerk, far more. So a very weak tie will do, *if* the corner comes in smoothly, and if nothing shakes the tie. *How long a voxel takes to come in, nobody knows here.*

**What can be a ground?** A body that takes the odd full turn has to spin by half a unit from then on. That costs $\frac38\hbar^2/I$, I its inertia. A single loose voxel that weighs what light's hum in it weighs, 10,200 J, pays some 300 J (*by hand,* as a full ball). *So a loose voxel is no ground.* Voxels that are locked to each other share the turn among all of them, and it costs nothing. It is the chassis of one small box against the earth. *Added after the check* (P7): the locked frame need not be held by anything in its turn, and the lock between voxels need not notice a full turn, only the string from corner to voxel must.

## 8. What it means for a voxel's hardware

| | before | now |
|---|---|---|
| what holds the strings of a corner | the voxels, taken for granted (section 9CZ) | **it has to be a ground:** something locked together that doesn't turn, or new voxels leave wrong corners behind |
| fixed ports, voxels in a locked frame | *Grant's* working assumptions | they give the ground. *So this speaks for them, if corners are built this way* |
| corners tied to each other | not asked | harmless if weak, no use alone |
| a new corner's sort | settles by itself, and gives off 370 to 980 J | with a ground and a slow arrival it settles as it comes |
| the signs of a new corner's seams (*added after the check*) | not asked | **a lit seam has to cost a little,** for good or until the corner is in, or one new corner in two keeps a seam of the wrong sign, 704 J |

*Still put in:* a body at each corner that hangs on strings and remembers a full turn; that a crossing clicks it on by a third of a turn, always the same way round; what a full turn costs; half units with footprints along the seams and their quarter of a cycle; a minus for two different ends at one corner, never two alike there. **No part of a foam is named that does the clicking.**

## 9. Energy

*Levels at rest are compared, one corner with three seams, one kind of particle.*

- **In:** what brings the corner in, from outside of this sum.
- **Stored:** the lowest level falls by 1.6 to 2.0 pairs, 2,900 to 3,500 J, as the corner grows in. That is the flicker of its new seams.
- **Out, with a ground, a lit seam that costs a little, and slowly:** all of that as work, handed back to what brings the corner in. No heat. *Section 9CZ's 370 to 980 J a corner had no taker. With such an arrival they are part of this work.* So that gap closes, on paper and for the corners.
- **Out, with a ground alone** (*corrected after the check,* P10): one new corner in two leaves a seam of the wrong sign, 0.40 pairs, 704 J in Kelvin's foam with one kind of particle. **Not paid by anything.**
- *One corner with three seams* is what the 1.6 to 2.0 pairs are. Over a whole Kelvin foam, four seams a corner, the flicker lies 1.33 pairs a corner below the dark net.
- **Out, without a ground, an odd number:** what the one left over costs, 190 to 1,700 J, stays behind for good. **Not paid by anything.**
- *Not here:* what a new voxel's walls and its share of light's noise cost. Whether the sum of all of it is what the sky allows is as open as before (section 9WC).

## 10. What it does not show

That there are corners with strings at all. How a big foam behaves; four corners is as small as it gets. That a voxel takes long enough to come in. What a new voxel does to light. What clicks a corner on. It is no support for voxels, and on the scorecard nothing moves before a second lane has read it.

## 11. Where it could be wrong, and where things are

- **Weak places, in the order I would try them:** (1) that nothing notices a full turn of all corners together: is there anything in a foam, a wall or light itself, that would? Then it is a ground already; (2) the way in, only one was tried: crossings that grow from nothing to full strength; a corner that is pinched off by a swap comes in another way; (3) the likeness with Ising's model in section 5; (4) in the sum for how slow there are two levels only, and the corner starts and stops coming in smoothly; a jerk leaves more behind; (5) that a wrong corner can't leave by way of the ends of other kinds.
- **Checks the script passed.** Nothing for a full turn: the levels of section 9CZ with none and with one wrong corner, on four corners and on the net of four ports. One wall, strings at one pair, both laws: a second script that knows nothing of sorts, but turns each corner's matrix step by step and winds every string by what it then is, gives -1.55787061 and -1.67447715, the same to eight digits.
- **Changed on the way.** The first run with a ground looked for three levels at once and was slow, so I had it look for two, one after the other. The runs on the net of four ports were stopped after half a pair, which no line asks for. The trades of the flicker's own electrons were added after the lines, in a second run that gives the same levels.
- **Scripts and outputs:** `research/2026-12-23_spherical-voxel-working-scripts/corners/`: co_ground.py, co_ground_picture.py, co_ground.sh (runs it all), co_table.py with the word ground; outputs in `out/ground_*.json` and `out/table_ground.txt`. Picture: a_new_corner_needs_a_ground.png.
- **Sources.** The odd electron on a superconducting island: Tuominen and others 1992, [Phys. Rev. Lett. 69, 1997](https://scilit.com/publications/a0dd29077ecb4eda3704e491379f19a7), and Schön and Zaikin 1993, [cond-mat/9311051](https://arxiv.org/abs/cond-mat/9311051). Where new grains start: Clemm and Fisher 1955, with the formulas [on this page](https://kawin-org.pages.dev/docs/03-documentation/gbfactors). Slow passage of two levels: [Landau and Zener's formula](https://wikipedia.com/wiki/Landau-Zener_formula).
- **Next, my own suggestion (question 157k):** what clicks. *One lead I tried by hand and set aside:* that nothing has to push, and the vacuum's flicker winds a corner up by itself, as a column buckles. The stored levels of section 9CX (smallest foam with four seams at every corner, step 0.75, price 3) say that this needs the minus for two unlike ends at one corner to be there first. With it no turn at all is a top (-0.954 pairs a corner at 0 degrees, -1.013 at 30, -1.341 at 120). With a plus, the plain start, it is a hollow of its own (-1.196 at 0 degrees, -1.172 at 30, -0.992 at 120). *One lead still open:* Faraday's motor of 1821, in which a current pushes a magnet's pole round the wire. It is a screw by nature. What the pole would be, and whether the push comes to a third of a turn, is not worked.

## 12. What the check found, and what became of it

Thread "Audit branch results independently", 27 December 2026, 09:36Z, blind from a question sheet: its own answer first, three blind readers, one who tried to refute them, two who tried to refute the list. *Not checked by a person.* Report: `/mnt/project-files/independent-audit/corner-ground-2026-12-27/CHECK.md`. **The exact part of section 2, the counts and all stored numbers stand, to the last digit. The main sentence did not.**

| | weight | the point | what I did |
|---|---|---|---|
| P1 | agrees, one word more | what a whole voxel brings, six corners, is a mean over a crystal | taken over, section 2 |
| **P2** | **high, decides** | with four seams at every corner "all seams changed over, ends and bodies left alone" is kept for good, whatever holds the corners. The way in of section 7 starts as an even mix of its two values. My runs had three seams a corner, where it breaks the even rule, and my search for the next level started where the first had, so it can't see a twin | taken over: title, sections 1, 7, 8 and 9. *Tried again, below* |
| **P3** | **high, new** | what is left behind is one seam of the wrong sign, a thing at a place: 0.40 pairs in an endless Kelvin foam, 0.25 on the net of four ports. It goes when it meets a second one, and only ties or strings move it | taken over. *Tried again:* 0.398 pairs, 703 J, in Kelvin's foam of 324 and 768 corners |
| **P4** | **high, new** | a way in that is clean: a lit seam that costs something, for good or only until the corner is in | taken over. *Tried again, below* |
| P5 | medium | "the rule and the one left over go together" is right for the two laws here, and no general rule | corrected, section 5 |
| **P6** | medium | how slow and how weak: how gently the start is decides nearly everything, and my formula was for another case | corrected, section 7 |
| P7 | agrees, more | a locked frame need not be held in its turn, and the lock need not notice a full turn | taken over, section 7 |
| P8 | low | with nothing for a full turn two wrong neighbors cost about as much as one, 1.23 against 1.11 pairs on four corners, 1.87 if no seam joins them (all in my own stored numbers of section 9CZ) | taken over: they draw each other in, about half comes out before they meet, and an even change can leave a bound pair |
| P9 | low | one electron alone draws a wrong corner in, two push it off (0.215 and 1.271 instead of 0.772 pairs) | taken over from the check, not tried again |
| P10 | medium | "no heat" only with the clean way of P4; 1.6 to 2.0 pairs is a corner with three seams | corrected, section 9 |
| P11 | low | that the four corners have three seams each stood neither in the title nor in section 7 | named there now |
| P12 | low | the two halves of P2 stood in the check of section 9CZ already (its N1 and N9) | yes, and I had not carried them over |

**The swap, by hand.** Two crossings at a corner turn it by half a turn about one of three axes at right angles, and the other two seams' crossings do the same about the same axis. So with one set of its four seams lit a body sits where it sits with just the others lit, up to a full turn. A crossing asks how many ends a corner has and which way its body sits, never which seams are lit. So "all seams changed over" can be done before or after any crossing, any string and any tie, and nothing can tell. *On a state drawn by lot* the two orders differ by 2e-16; once a lit seam costs something they do differ.

**The way in, tried again** (co_ground_check.py: net of four ports with four corners, four seams at each, at most four ends at once, tie to the voxels 0.02 of a pair, law cos, a new start for every search). In pairs:

| the new corner's seams at so much of their strength | 0 in 100 | 10 in 100 | 20 in 100 | 30 in 100 | 50 in 100 | 75 in 100 | 100 in 100 |
|---|---|---|---|---|---|---|---|
| a lit seam costs nothing: the lost half above the good one | 0.0000 | 0.0024 | 0.0253 | 0.0670 | 0.1909 | 0.3882 | 0.6005 |
| a lit seam costs 0.02 for good: the next level of all | 0.0200 | 0.0198 | 0.0193 | 0.0339 | 0.0887 | 0.1655 | 0.2333 |
| a lit new seam costs 2 at first, nothing at the end: the next level of all | 0.0200 | 0.0200 | 0.0199 | 0.0199 | 0.0256 | 0.1120 | 0.2339 |

- *With a lit seam that costs nothing* both halves start at the same height, and a corner whose seams grow from nothing is half of each. The new corner's own sort comes out right in either. In the lost half one seam has the wrong sign.
- *With a lit seam that costs 0.02,* as much as the tie, the next level of all stays at least 0.0193 above the lowest, 0.96 of the tie. At the end 1.0000 of the corner is of the right sort, and the swap reads +0.9964. *With a price that is taken away* it is 0.0199, 0.99 of the tie, and 1.0000 and +1.0000. So the vacuum has one lowest level all the way, and a slow corner ends in it.
- *With a tenth of that price,* 0.002 of a pair, 3.5 J, for good: the next level stays at least 0.0068 above the lowest, a third of the tie, and it ends at 1.0000 and +1.0000. *With a tie of 0.25:* the twin is there at the start just the same if a lit seam costs nothing; with a lit seam at 0.05 the next level stays at least 0.131 above, and it ends at 0.992 and +0.96. At 0.25 for good the seams' signs are no longer sharp (+0.26), as the limit below says.

**How large may the price be if it stays?** *By hand.* In Kelvin's foam the rings of footprints are worth 0.080 of a pair for each corner (section 9CZ's check, N4), and they need every seam lit half of the time. With two seams for each corner a price y on a lit seam costs y a corner. So up to some 0.08 of a pair, 140 J, the rings win and an electron runs free; beyond that seams stay dark and an electron hangs on a string. On the net of four ports it is 0.036, 60 J, and for an electron twice as dear 18 and 3 J. *By likeness:* the simplest net of this kind changes over with a jump just where a lit seam costs what a wrong wall costs ([Reiss and Schmidt 2019](https://arxiv.org/abs/1902.03908)). *How small it may be:* as small as the tie, by the same law of slowness (section 7).

**A price on a footprint is no new number** (*by hand, pointed out by the thread "Document the key vacuum framings", another Claude session, 27 December, 10:15Z; read by nobody else*). Every lit seam puts one half unit on each of its two corners, and every end one on its corner. So if two more half units cost a corner $c$, a lit seam costs $c$ and an electron $c/2$, which only shifts its price. That $c$ is the number of section 9PP, "what two more half units cost a corner". There it was only asked how large it may be, and by a rough sum exclusion bears at least some 140 to 700 J of it. Now it has a floor, too: it can't be nothing at all. *So the question "what would notice a footprint" is "why do two more half units cost a corner a little".*

**What stays open.** Why they would. Whether a corner that is pinched off from an old one, its new seams short at first, takes over the old seam's value and needs no price (*argued by the check, worked by nobody*). A foam without order, both leftovers together. More than one kind of particle. Anything followed in time.

Script and output: `co_ground_check.py`, `out/table_ground_check.txt`.
