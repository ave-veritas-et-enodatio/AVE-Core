# A new corner can come in without leaving a trace if a ground holds it. Held only by each other, corners change their sort in twos, and an odd number of new ones leaves one wrong one over

**Date:** 2026-12-27, 02:03Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` · **Lane class:** result note, hypothesis level.
**Test note:** `research/2026-12-27_can-a-new-corner-come-in-without-leaving-a-trace-and-does-it-need-a-ground-definitions-and-tests_prereg.md` (question 157j, lines Q2447 to Q2453, fixed 01:36Z, `c359f648`, before any run named there).
**Status:** worked, read by nobody else yet. **Of 7 lines 3 hold and 4 miss. Of the three that decide, Q2448 holds, and Q2449 and Q2452 miss as worded,** the first because I had set numbers of two different states side by side, the second because two levels come somewhat closer than I had asked for. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.
**Whose choice:** mine, not *Grant's* and not the coordinator's, who can both redirect it. It takes up *Grant's* words of 24 December, 19:13Z: "Even if it's slow, that doesn't mean it's not continuous process, right? So even if a new voxel doesn't appear right away, that pressure of another one starting to form could always be there", and of 25 December, 18:39Z: "what if the bonds are fixed orientation/phase, and they remember the twist, but converge with 2 full rotations?"
**Tags.** *Kind:* what the strings of a foam's corner are tied to. *Where:* one string costs by itself; what is left over is a matter of the whole foam. *How fast:* levels at rest, slowness by hand. *How strong:* in full, one kind of particle on small pieces. *Depends on the net:* the first part doesn't; the numbers do.

## 1. In plain words

Four voxels meet at a corner. For electrons to keep apart the corner has to be of the right sort: home only after two full turns. Section 9CZ found that the vacuum's flicker turns every corner into the right sort, new ones too, if a full turn costs it a little. There each corner was tied to the voxels around it, and the voxels don't turn.

**What if corners are tied only to each other?** Then nothing in the vacuum could ever notice a full turn of *all* corners at once. So its sign is kept for good, and corners can go from wrong to right only two at a time. If an odd number of corners comes in, one wrong one is left over. It is like a three-phase line without a neutral: what doesn't cancel has nowhere to go. Or like the odd electron on a superconducting island, which stays and costs the gap.

**What if they are tied to the voxels, too?** Then the odd one has somewhere to go. A corner that comes in slowly settles as it comes, nothing is left behind, and no heat is given off. *Slow* here means slower than some $10^{-32}$ seconds. A weak tie will do, if the voxel takes its time.

**So a voxel's hardware needs a ground:** something that holds each corner, however weakly, and doesn't itself care about a full turn. Voxels with fixed ports that are locked to each other are one. A loose voxel is not.

## 2. The exact part, by hand

**Without a ground the sign of a full turn of all corners is kept.** Every string runs from one corner to another and feels only what the two are turned against each other. Every crossing turns corners by a third and doesn't care where they started from. So a full turn of all corners together changes nothing, at any time, also while voxels come in, swap or go. Its sign is the product of the corners' signs, plus for one that is home after one full turn, minus for one that is home only after two. With N corners, all of the right sort, it is $(-1)^N$. *If N changes by an odd number the sign no longer fits, and one corner is of the wrong sort.* It can wander. It can't go, unless it meets another one.

**When is N changed by an odd number?**

| what happens | corners more | one over? |
|---|---|---|
| a voxel starts in a wall | 0 | no |
| a voxel starts on a seam | 2 | no |
| a voxel starts at a corner, one corner becomes four | 3 | **yes** |
| neighbors swap, two corners become three, or back | 1 more or 1 less | **yes** |
| a whole voxel, in a foam of good order | 6 | no |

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

*The new corner comes in, tied to the voxels, on four corners:* how far the next level lies above the lowest, in pairs, while the crossings over its seams grow from nothing to full strength.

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

**The rule and the one left over go together.** Read off one and the same state, wherever two that trade count a clear minus, the one left over costs something, and where it costs next to nothing, the minus is gone (*added after the lines,* in the table the columns "what one left over costs" and "two of the flicker's own electrons"). *By hand, for an endless net:* if the strings win, all corners sit alike. Then a trail of lit seams costs by its length, because the corners along it sit differently from their neighbors, and an electron isn't free any more. So wherever an electron runs free, one left over is a thing of its own, with a cost. *This is by likeness with Ising's model in a cross field, not a proof.*

## 6. How heavy the one left over is

With strings of a quarter of a pair it costs 0.108 and 0.279 pairs on four corners, 0.843 and 0.964 on the net of four ports, 190 to 1,700 J for one kind of particle. With nothing for a full turn it was 734 and 1,970 J (section 9CZ). It is lighter now because it can wander from corner to corner. More kinds should make it heavier (*not run*).

The whole sky weighs some $3\times10^{-95}$ J a voxel. *So at most one voxel in some $10^{97}$ to $10^{98}$ may have one.* If every new voxel left one for good, the sky would be too heavy by just that factor. Two that meet can cancel, but then they give off as much as heat or light, which is no better.

**A wrong corner spoils the walls around it.** A ring of footprints that runs through it, done twice, counts a minus where it used to count a plus. So once round is worth i or minus i, both equally good, and neither an electron alone nor two that trade have a definite sign there. In the runs with two electrons about, a ring keeps a fifth to a quarter of its value (0.20 to 0.25), as if only the one wall of four counted that misses the wrong corner.

## 7. With a ground: how slow is slow, how weak is weak

On four corners tied to the voxels, with a full turn at a quarter and at half a pair, the lowest level and the next one never meet while the last corner comes in. They come closest at 0.042 pairs, 74 J, with the law square at 0.25, when the corner is about half grown. In the other three runs it is 0.099 pairs or more. So a slow corner stays on the lowest level all the way, and that level ends in section 9CZ's vacuum, with the rule at the new corner as at the old ones.

**How slow.** By the standard formula for two levels that pass each other (*Zener 1932*), the share left behind falls off as $\exp(-\frac{\pi}{2}g^2t/\hbar D)$, with g the smallest distance between the two levels, D how far they move past each other, t the time. For less than one in $10^{98}$, with g = 74 J and D up to two pairs, t has to be some $10^{-32}$ s. That is some 80,000 times what light takes across a voxel. *A rough sum,* for one corner of four, and only for its sort. How much light a voxel shakes loose as it comes in is not asked here.

**How weak.** *Added after the lines:* strings of a quarter of a pair between the corners, law cos, and besides a tie to the voxels of only 0.05 or 0.01 pairs for a full turn, 90 or 18 J. The even and the odd then no longer start at the same height. All the way in, the next level stays at least 0.097 or 0.036 pairs above the lowest. That is two to four times the tie, since on this piece all four corners are tied. By the same formula the two levels have to stay some 24,000 electron volts apart if a corner takes a second to come in, and some $4\times10^{-5}$ if it takes the age of the universe (*by hand*). So a very weak tie will do, if voxels take their time. *How long a voxel takes to come in, nobody knows here.*

**What can be a ground?** A body that takes the odd full turn has to spin by half a unit from then on. That costs $\frac38\hbar^2/I$, I its inertia. A single loose voxel that weighs what light's hum in it weighs, 10,200 J, pays some 300 J (*by hand,* as a full ball). *So a loose voxel is no ground.* Voxels that are locked to each other share the turn among all of them, and it costs nothing. It is the chassis of one small box against the earth.

## 8. What it means for a voxel's hardware

| | before | now |
|---|---|---|
| what holds the strings of a corner | the voxels, taken for granted (section 9CZ) | **it has to be a ground:** something locked together that doesn't turn, or new voxels leave wrong corners behind |
| fixed ports, voxels in a locked frame | *Grant's* working assumptions | they give the ground. *So this speaks for them, if corners are built this way* |
| corners tied to each other | not asked | harmless if weak, no use alone |
| a new corner's sort | settles by itself, and gives off 370 to 980 J | with a ground and a slow arrival it settles as it comes and gives off nothing as heat |

*Still put in:* a body at each corner that hangs on strings and remembers a full turn; that a crossing clicks it on by a third of a turn, always the same way round; what a full turn costs; half units with footprints along the seams and their quarter of a cycle; a minus for two different ends at one corner, never two alike there. **No part of a foam is named that does the clicking.**

## 9. Energy

*Levels at rest are compared, one corner with three seams, one kind of particle.*

- **In:** what brings the corner in, from outside of this sum.
- **Stored:** the lowest level falls by 1.6 to 2.0 pairs, 2,900 to 3,500 J, as the corner grows in. That is the flicker of its new seams.
- **Out, with a ground and slowly:** all of that as work, handed back to what brings the corner in. No heat. *Section 9CZ's 370 to 980 J a corner had no taker. With a slow arrival they are part of this work.* So that gap closes, on paper and for the corners.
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
