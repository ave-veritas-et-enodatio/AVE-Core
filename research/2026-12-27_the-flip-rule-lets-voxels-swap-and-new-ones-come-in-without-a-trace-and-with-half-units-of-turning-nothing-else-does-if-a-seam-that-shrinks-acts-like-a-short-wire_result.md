# The flip rule lets voxels swap and new ones come in without a trace, and with half units of turning nothing else does, if a seam that shrinks to nothing acts like a short wire

**Date:** 2026-12-27, 13:17Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine,* question 157r. **Worked again at 13:46Z by "Document the key vacuum framings" with a script of its own: it holds, with one figure off (section 4). CHECKED at 15:02Z by "Audit branch results independently" (own answer sealed first, three blind readers, three skeptics): the main result holds, nine points, all taken over, three of them tried again by me (section 11). Three sentences were too strong and one way round was missing; what changed is marked *since the check*. No person has checked it.** Paper only: signs at one place, levels of nets at rest before and after a change of neighbors. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.
**Test note:** `research/2026-12-27_does-the-flip-rule-let-voxels-swap-neighbors-and-do-swaps-and-new-voxels-ask-for-it-definitions-and-tests_prereg.md` (Q2487 to Q2495, stored 12:41Z, before any run). Words are defined there, in section 2.

**Tags.** *Kind:* a rule at a corner, and what a change of neighbors asks of it. *Where:* one place, two to four corners; what the electron and the flicker make of it is a matter of the bulk. *How fast:* before and after, at rest. *How strong:* signs in full, levels in full for free ends. *Depends on the net:* the signs don't, the joules do.
**Inputs.** Planck's constant; light's speed; the electron's weight; for joules a voxel distance of $3.5\times10^{-29}$ m, the widest that light alone allows. *Working assumptions of Grant's:* no voxel has a state of its own (25 December); new voxels can form (27 December, 05:48Z).

*Whose question.* *Grant,* 24 December, 19:13Z: "if the way that the new voxels are being permutated throughout the material could potentially impart all of these characteristics, right?" The rule is *Grant's* of 26 December, 17:26Z: "if it flips one they all flip". How it is asked here is my own step, not *Grant's* pick and not the coordinator's.

## 1. In short

**One of these characteristics, yes, on paper: that electrons keep apart.** Each new voxel puts one more stretch of seam and one more corner on an electron's way. Each stretch keeps a tied pair of half units, and a tied pair counts a minus if it is read from its other end. So a stretch works like an inverter in a row of inverters. Put in one more, and the electron counts the other way round. How finely space is cut may not show, so the corner that comes along has to be an inverter as well. That is *Grant's* flip rule.

- *It works the other way round, too.* Under the flip rule every swap and every new voxel can hand on all signs exactly, and in one way only. If electrons share their places none can.
- *What comes out is a link, not the minus alone* (*since the check*). That a finer cut of space doesn't show is put in. It ties the corner's sign to the seam's: half units go with keeping apart, whole units with sharing. It is a demand on a rule and no force, and a hand-over that fails is a cost and no ban.
- *What a trace would cost is no small thing.* One new voxel weighs on every electron that shares by about 1 pair over the number of corners. With new voxels at the rate at which the universe grows, all of them at corners, such an electron would gain its own weight again every 25 to 45 seconds. Clocks see no drift, to some 4 parts in $10^{17}$ a year. *Since the check:* that is for a net that starts with all its walls right. A foam without order that has settled shows the clocks nothing. There a sharing electron is out for another reason: its lowest wave is stuck on some hundred corners (section 4).
- *Two more things come with it that the vacuum so far had to choose:* a positron steps with the electron's sign, which is asked for just as hard, and the rule at one and the same corner is the one between two, wherever two unlike ends may stand at one corner at all (*since the check,* section 5a).
- *And one thing that I had not looked for:* a seam that shrinks to nothing has to act like a very short wire, so that its two corners become one node. Then the vacuum's flicker feels no jolt at any swap or new voxel.

**What it does not give:** the half unit itself, light, and who pays. Energy is in section 6.

## 2. The lines

| line | I had said | found | |
|---|---|---|---|
| Q2487, *can hardly fail* | hand-overs without a trace: 1, 1, 1 (swap, voxel at a corner, on a seam) if corner and seam have the same sign; 0, 0, 1 if not | the same | **holds** |
| Q2488, *can hardly fail* | with quarters of a cycle 2 ways for a swap, 8 for a new voxel | 2 and 8; each is another one's mirror image, none its own | **holds** |
| Q2489, *can hardly fail* | half units, each new corner with its own sign: 0 of 8 and 0 of 16 where ends share, 1 and 1 under the flip rule | the same | **holds** |
| **Q2490, it decides whether a trace matters** | flip rule: nothing, to $10^{-10}$ pairs; sharing: 0.3 to 1.5 pairs over the number of corners | $2\times10^{-11}$; 0.97, 1.06 and 1.12 pairs, by which way is taken | **holds** |
| Q2491 | a swap that opens a wall lowers the flicker by 0.8 to 3 pairs, in nine of ten | lower at all 24, but by 3.1 to 5.4, 4.1 in the middle | **misses,** by the size |
| Q2492 | a new voxel lowers it by 3 to 10 pairs, in nine of ten | lower at all 40, by 8.5 to 19.3, 10.1 in the middle; 19 of 40 inside | **misses,** by the size |
| Q2493 | a swap at once finds one kind's flicker at rest with a chance of 0.3 to 0.85, that of 24 kinds under 1 in 100 | 0.39 in the middle (0.29 to 0.49); $1.3\times10^{-10}$ | **holds** |
| Q2494 | one new seam of the wrong sign costs 0.3 to 1.5 pairs | 0.49 in the middle (0.23 to 0.73) | **holds** |
| Q2495 | rival $(--+)$, seen from outside: $+1$ for one corner, $-0.2$ to $-0.8$ for four, under $-0.6$ for sixteen | $+1$, $-0.83$, $-1.00$ | **misses,** by a hair |

*Six of nine hold.* The sizes I had missed because the old neighbors of a new corner pull harder, too, which I had left out by head.

## 3. Why, by hand

The proof is in section 3 of the test note and stands as it was. In one line: a way over $m$ seams, with $m-1$ corners between them, counts $\zeta^m\eta^{m-1}$ if it is gone twice, where $\zeta$ is a seam's sign and $\eta$ a corner's. Of the 15 ways through a swap 6 gain a seam and a corner and 3 lose one; at a new voxel in a corner all 6 gain. So nothing shows only if $\zeta\eta=+1$. A plain tied pair of half units on a seam whose two ends are alike gives $\zeta=-1$. Then $\eta=-1$, which is the flip rule, and also what counts when two ends trade places (*standard,* Levin and Wen).

*Since the check, two things to add.* (1) *One electron alone fixes only how two crossings trade at a corner.* An end that brought a minus of its own on top would share and still pass. An up and a down end in the place at once shut that out: they ask that the sign at one corner be the one between two corners, so an own minus would make both a plus, and with never two alike at one corner a plus there favors a direction (section 9CX). So "never two alike, whichever way is up" is needed in full for the step from the corner's minus to "ends keep apart", or else the condition of section 9CU, that ends have nothing else to trade. (2) *The one hand-over takes an old state to an even mix* of 2 patterns of lit seams (swap) or 8 (new voxel), not to one pattern.

**These two changes are all there are.** Every way to fill one and the same space with voxels, four to a corner, can be made from every other by swaps and by voxels that come or go at corners (*standard,* Pachner 1991). *So a rule that passes both is one rule for all foams.*

**The same facts in the words of string nets** (*known*). Lines that count only odd or even come in four kinds. If a line does not mind from which end it is read, there are two, whose ends share or exclude. If it minds, by a minus, there are two more, a semion and its mirror image, with a quarter of a cycle one way or the other; a net in three dimensions made of these has no free ends, and it looks different in a film run backward. Here the tied half units bring that minus. Exclusion brings a second one, and the two together are like the first case. *Not mine;* what it says for footprints on voxels is, as far as I know.

## 4. What a trace does to an electron that shares

Without the flip rule a new voxel or a swap can still be passed, but only with a quarter of a cycle on each way that gained or lost a corner, left or right. That stays there for good, and an electron at rest feels it. On the net of four ports the place weighs 0.97 to 1.12 pairs over the number of corners, whichever of the 64 ways is taken (boxes of 64 to 4,096 corners, carried on to a net without end, sure to 1 in 1,000). If the new seams are very strong it is 1.67. A swap, on the same net with all seams alike, weighs 1.6 to 2.0. (*Corrected 14:00Z:* I had 1.53. My sum had put the quarter also on ways that keep their number of corners, and none on those that lose one. Found by "Document the key vacuum framings", tried again with my own script. Nothing else hangs on it.)

*By head.* One pair is $2.2\times10^{16}$ electron weights. If space grows by new voxels, as it is seen to grow today, one corner in $10^{18}$ gets one each second. That adds some 2 to 4 per cent of an electron's weight a second, so its own weight again in 25 to 45 seconds. *Measured:* the ratio of the proton's weight to the electron's drifts by $-8(36)\times10^{-18}$ a year ([Lange and others 2021](https://arxiv.org/abs/2010.06620v1)). That is 22 powers of ten less. *Four things go into it:* that new voxels come in here as they do in the empty sky, at corners, that voxels lie $3.5\times10^{-29}$ m apart (finer ones make it worse), and that a corner's price goes by the same law everywhere. A price of its own for each such place could hide it from a slow electron.

**Since the check: a fifth thing goes into it, that the net still has all its walls right.** For an electron that shares, a wall with an odd number of corners is always a quarter off. In a foam without order that is half of all walls, and its lowest level lies 0.26 to 0.29 pairs up already (three foams of 24 voxels, steps alone, my own sums). *What new voxels do there goes by how new seams get their quarters.* By lot: the level climbs to 0.39 to 0.43 while the number of voxels grows by a third, which today would take 1.3 billion years, and then stays at 0.40 to 0.48 up to three times as many voxels. By the best choice among the new seams: it stays at 0.29 to 0.36. The check has the same, with other foams and another program (0.29 to 0.31, then 0.41 to 0.45 by lot, no drift by the best choice). *So clocks rule sharing out only while a net's make-up still changes. A foam that has settled escapes them.*

*What stands against sharing in such a foam:* what sections 9CU and 9CW say, and that **an electron like that can't run.** Its lowest wave is stuck: it covers some 70 to 300 corners in foams of 394 to 2,593 corners alike, where under the flip rule it covers them all (six foams, quarters by lot, steps alone; the check has 60 to 190). With every even wall right it goes farther, 150 of 395 and 400 of 1,302. *And the settled level would have to hold still* to some 5 parts in $10^{33}$ of itself a year, where under the flip rule it is nought whatever the foam looks like.

*In the other direction:* a new voxel doesn't come alone. By the time it has grown to full size it has opened some two walls more than it shut in Kelvin's foam, three to four in a foam with 6.5 corners a voxel (the check). With all of that, one new voxel in Kelvin's foam, with every wall right before, weighs 3.6 to 3.9 pairs over the number of corners and the bare one 1.31 to 1.39 (boxes of 768 to 2,592 corners), so some three times as much, and 25 to 45 seconds become some 8 to 15. *The weights above count steps alone* (*since the check*); all seams alike give 1.23 to 1.38 for the bare voxel on the net of four ports.

*The branch had two other reasons already why ends that share are no electrons:* a light electron's vacuum runs away then (section 9CU, on every net), and the flicker lies higher (sections 9CX, 9MC and 9MF). This one needs no flicker.

## 5. Added after the lines were decided

*All of it by hand and by script, none of it fixed beforehand.*

**5a. Two different ends at once, and the positron's step.** One comes in by any seam and goes out by any other, and so does a second one of another sort, in all orders. With half units there are eight rules: plus or minus for two corners, plus or minus for one corner, and the second one's step like the first one's or the other way. Of these just one lets everything count what it counted before, at a swap (10,368 cases for each rule) and at a new voxel (2,048): **minus, minus, and alike.** *By hand,* for one corner: once the voxel is in, the two arrive at two different corners that know nothing of each other, so their order can't matter. Before, it was one corner. There the seams already bring a minus for the other order, so the ends have to bring a second one. All eight switches flip, or it shows. *By hand,* for the step: a minus for each seam that only positrons get would show as soon as a way has one seam more.

*How hard each of these is asked for differs.* The minus between two corners is needed for a single electron to pass, and the like step for a single positron, once the electron does. The rule at one corner shows only when two ends meet at that very place, so a foam could live with another one. What can be said of it is this: under the flip rule a box of corners acts to the outside as one large corner of the same rule, however finely it is cut. No other rule at one corner keeps its form. Q2495 shows it, as far as the lowest state of the two in that place tells: the rival $(--+)$ turns into the flip rule, to four digits, after two rounds of cutting, and the opposite one, $(+--)$, into plain sharing.

**Since the check: with the short wire of 5b it is a must, wherever two unlike ends may stand at one corner at all.** If two unlike ends trade with a plus at one corner, the two of them in a new voxel's four corners lie two inner steps above two single ones, and that grows without limit as the wire gets shorter. So the flicker leaves out a state that the old corner had, and the vacuum's level jumps up for good. *Tried by me on small closed nets with every state of the ends* (two to five corners, the wire up to 10,000 times as strong as a pull): an electron and a positron with a plus at one corner cost 0.12 to 0.15 pairs at a swap and 0.76 to 0.94 at a new voxel; up and down with a plus next to nothing at a swap and 0.006 to 0.020 at a new voxel; both 0.14 to 0.17 and 1.02 to 1.27. The flip rule passes all of them, with a rest that falls as one over the wire's strength. The check has 0.2 and 0.4 on its own two nets.

*The short wire holds the positron's step, too* (*since the check*). If the positron's step has the other sign at just one of the new seams, that costs 0.03 to 0.09 pairs while the wire is as strong as a pull, and 1.4 to 2.1 when it is 10,000 times as strong (my sums, a foam of 150 corners; the check has 0.15 and 1.5 to 2.1).

*What is left out:* a way may also cross an inner seam by a pair instead of a step. Its spin part has the direction of a seam that the old corner never had, so no signs can hand it over. With the short wire it drops out, as pull squared over step.

**5b. The jolt at a swap, and what takes it away.** Q2491 to Q2493 are for seams that keep their strength as they shrink (step by the triangle). Then every swap is a jolt: the level jumps by 3 to 5 pairs, and with 24 kinds the vacuum is as good as never found at rest after it. Section 9WB had found the same for corners. *It goes away if a seam's step grows without limit as the seam shrinks, and its pull does not.* With the step by the triangle over the length (section 9MF's second law) and the pull by the triangle alone, the level changes by no more than $10^{-5}$ pairs at all 24 swaps and all 40 new voxels, which is as fine as the sums go. If pulls go over the length as well the level runs off without limit, by some 4,000 pairs at a thousandth of a voxel distance, as in section 9WB.

*Why, by hand.* If the step on a seam grows without limit, an end that comes to one of its corners is at once on both, shared by their rooms, and every other share costs without limit. The two then act as one corner that has the room of both. An outer seam's pull on it is half its triangle over the root of the two rooms, whatever inner seams there are; so are its step and its price. After the swap it is three corners with the same rooms in sum and the same outer triangles. So both sides have one and the same level. The shrinking seam's own pull drops out, by its sign, as long as it stays behind the root of its step. *One thing it leans on, not listed before* (*since the check*): the price of an end at each corner has to climb with the wire's step by just what that step gives back, the rooms counted. A light electron asks for the same anyway (section 9QB). With 1.1 to 2 times that price a new voxel jumps by 1.5 to 2.7 pairs however strong the wire is, a swap doesn't (the check's sums).

*For an electrical engineer:* a wire of no length is a short circuit, and its two ends are one node. A seam that kept its resistance down to length nought would be a strange wire.

**5c. What that does to section 9MF.** There a seam that is all but gone had to stay tame, or the flip rule's lead over the next best rule got thin (31 to 139 J a corner in place of 325 to 341). That was a condition for a vacuum that *chooses.* If voxels swap or come in it has no choice, neither in the minus between corners nor in the positron's step. So the short wire, which swaps want, and which a fast electron wants as well (section 9MF), is no longer in the way of exclusion. *Besides* (*by hand*), the step may stay tame down to seams far shorter than most. Only its last bit has to be a short wire.

**5d. A new corner that is pinched off from an old one gets its signs right without a price on footprints.** Section 9MA had found that a corner whose seams grow from nothing is a toss: every other one keeps a seam of the wrong sign, unless a footprint costs a little. The check of that section had added a thought that nobody had worked: a corner that is pinched off from an old one may need no price. *It needs none, if nobody has to pay at the moment of the change* (*the condition is since the check*). The four new corners take over the four old seams at full strength, with their signs. The six new seams start as short wires, and one of them with the wrong sign costs 2.3 to 2.4 pairs from the first moment (three corners tried; as they grow it falls to 0.7 to 1.0), so the two never lie level. *That mends nothing by itself* (*since the check*): while footprints cost nothing no step and no pair ever turns a wall's sign over. New seams that start plainly lit or dark are right one time in two at a swap and one time in eight at a new voxel, and such a start lies 1.2 and 2.3 pairs up on average. The right start is an even mix and costs nothing. So the cost says who would have to pay for a wrong one, and nobody known does. *What section 9MA says of the ground stays,* for corners with a body that remembers a full turn.

**5e. A loose half unit at every corner forbids single swaps** (*by hand, in the test note*). A swap changes the number of corners by one, and an odd half unit can neither come from nothing nor go away. That settles a thought of section 9CY. The gate of eight switches has nothing over, and a corner held by a ground doesn't either.

## 6. Energy in, stored and out

One kind of particle with its opposite, voxels $3.5\times10^{-29}$ m apart, 1 pair is 1,769 J.

| what | in | stored | out | who pays |
|---|---|---|---|---|
| the signs, handed over | 0 | 0 | 0 | nothing is owed |
| a swap that opens a wall, seams that keep their strength | 0 | the level falls by 5,500 to 9,500 J, 7,200 in the middle | as much, at once, as pairs that are left flying | **nobody known takes it;** a swap that shuts a wall needs as much, and **nobody known gives it** |
| the same with short wires, the two voxels 0.1 of a distance nearer | on the way up to the swap 0 to 9,500 J, 2,700 in the middle | nothing at the swap itself | on the way down 200 to 10,100 J, 3,800 in the middle | whatever moves the walls lends it and gets it back; a round trip is nought (*identity*) |
| a new voxel at a corner | 0 | seams that keep their strength: 15,100 to 34,100 J lower, 17,900 in the middle; short wires: nothing at first, then bit by bit as it grows | as much | **nobody known takes it.** Light wants 20,800 J in for the same voxel (section 9PA), which nobody known gives |
| one new seam of the wrong sign | 400 to 1,290 J, 860 in the middle; with short wires up to 4,200 J | as much, for good | 0 | **not paid,** and with 5d it does not happen |
| an electron that shares, at one new voxel | 1 to 1.7 pairs over the number of corners | in its weight | 0 | **not paid;** one more reason against sharing |

*With all 24 known kinds,* if they all run on the same steps, the first row of joules is 131,000 to 228,000 J, and the hump of a swap 65,000 to 92,000 J in the middle, against some 5,500 J for light's part (section 9PA). So the flicker, and not light, decides whether a foam swaps. Sections 9WC and 9UE found the same with walls: with all known kinds on it a foam is frozen. *That is a gap of the whole picture and not of this step:* the more kinds flicker, the more a foam gains by every wall it opens, and nothing named here stops it.

## 7. What is still put in, and the ways round

**For exclusion:** half a unit of turning that leaves a plain tied pair on each seam it passes; that a seam's two ends are alike; that voxels swap or come in at corners, at least now and then; and that how finely space is cut does not show. *No longer put in by themselves, if this stands:* the minus at a corner, and that a positron steps like an electron. *"Never two alike at one corner"* is the flip rule at one and the same corner, whichever way is up (sections 9CX and 9ME). I had called it half way in, a good reason and not a must. *Since the check:* with the short wire it is a must wherever two unlike ends may stand at one corner. What is put in is then that they may, and that no direction is favored.

**Ways round it, all known and named:**
- *Whole units.* Their tied pair is even, and then ends have to share.
- *A ban in place of a sign* (*missing here before the check*). If a corner has room for one end only, ends that share pass every swap and every new voxel, in sign and in level: two of them in a new voxel's four corners lie steps above a single one, so the new place has room for one as well. My small nets say the same (a rest of 0.0001 to 0.0018 pairs with a wire of 10,000 pulls, falling as one over it), also if a corner has room for one electron and one positron. Swaps have nothing to say against it. What does is section 9CX, where such a corner never came out lowest, and section 9CU, by which light ends that share can't have a vacuum that stays. The second was worked for ends without a ban, so here it is a lead and no proof.
- *A line that is odd itself,* or a whole unit that sits on the lit seam (section 9CU, V1 and V18): $\zeta$ turns over.
- *An arrow on every seam* turns it over as well, and needs a lasting mark on voxels, against the working assumption.
- *A vacuum with a hand,* left or right.
- *A new place that stays shut to electrons for good.*
- *A foam that never changes.* On walls with an even number of corners both rules can be built then (section 9CW; Wang, Nahum and Senthil have such a net). A foam without order has odd walls, and those ask for the same thing without any swap (sections 9CU and 9CW).

**What the branch had already:** half a unit and exclusion, both or neither (9CU, 9CW); that the reading rule hands one vacuum on to one vacuum, on 15 swaps in foams and on 53 changes in small closed ones (9CW). *New here:* that it goes by counting seams and corners; that it is exact, in one way only, and that nothing else does it; that a net with even walls is no way out; the positron's step; what a trace would weigh; the short wire; and that a pinched-off corner needs no price.

**What it does not show.** That there are voxels, or that they swap. Where the half unit comes from. What in a corner makes the minus: a box of corners passes the rule on from fine to coarse, it doesn't make it. What a seam's strength goes by. How long a swap takes; ends are free here, footprints cost nothing, all ring signs are at plus. What light does at a swap (section 9PA has that). Who pays. *No person has read it.*

## 8. Not new, with sources

- The sign for two line ends that trade: Levin and Wen 2003, <https://arxiv.org/abs/cond-mat/0302460>.
- The four kinds of lines that count odd or even: <https://anyonwiki.github.io/pages/FRPages/FR_2_1_0_1.html>. That the semion's net in three dimensions has no free ends, and breaks the symmetry of a film run backward: von Keyserlingk, Burnell and Simon, <https://ar5iv.arxiv.org/html/1208.5128>.
- That any two ways to cut a space are linked by such changes: Pachner 1991, *European Journal of Combinatorics* 12, 129, by <https://en.wikipedia.org/wiki/Pachner_moves>. That in three dimensions they are the swap and the voxel at a corner is from memory.
- That turning a line of half a unit costs a minus, and that a minus for each crossing cures it: S. Major, "A Spin Network Primer", after Penrose, <https://arxiv.org/pdf/gr-qc/9905020>; Simon and Slingerland, <https://arxiv.org/pdf/2208.14500>.
- That nothing ties the two together on a net that never changes: Creutz, "Emergent spin", <https://ar5iv.arxiv.org/html/1308.3672>; Wang, Nahum and Senthil, <https://arxiv.org/pdf/1501.01047>.

## 9. How it was run

`corners/co_recut.py`; `co_recut.sh` runs it all, about a minute on four cores. Outputs in `corners/out/` (recut_*.json, table_recut.txt). *Signs:* every walk through the place as a table, all inner ways, hand-overs as the null space. *Q2490:* one electron, lowest level by linear algebra, boxes of 64 to 4,096 corners. *Foams:* two of 24 voxels, 150 to 158 corners, one evened and one as it fell; all voxels drift by lot along straight lines, each swap found to 1 part in $10^9$. "Well inside" for a new voxel was read as: each of the four new corners gets at least 8 per cent of the old one's room. Free ends, all levels in full.
*Checks:* the overlap of two filled seas against sums over all states, off by $3\times10^{-16}$; a foam's matrix with its seams in another row and half of them turned round, off by $2\times10^{-15}$; the triangles round every corner close, and the rooms fill the box; the lines run three times from nothing, the same to $10^{-13}$.
*A slip on the way:* my first net for sixteen corners used two names twice. An assertion stopped it before it gave a number. *And by hand I had first thought* that a wrong new seam costs without limit as it shrinks. It stops at 2.3 to 2.4 pairs, since the flicker then simply leaves that place.

Pictures, in `corners/`: a_new_voxel_asks_for_the_flip_rule.png, a_shrinking_seam_has_to_act_like_a_short_wire.png.

## 10. Next

*What in a voxel makes two corners that meet act as one node, and how short may a seam be before it does?* It is the first thing that swaps ask of a seam's strength, beside what a fast electron asks (sections 9QB and 9MF). *A lead, my own, nobody's pick yet* (question 157s).


## 11. The independent check, 27 December, 15:02Z

By "Audit branch results independently", another Claude: an own answer sealed before mine was opened, three blind readers, three skeptics, all my scripts run again to the same digits. *Main result: holds, by hand and by four programs of theirs.* Their report is in the project's files (independent-audit/voxels-that-swap-2026-12-27). **All nine points are taken over.** What I tried again with programs of my own is in the last column; the rest I followed by hand.

| point | what it says | tried again by me |
|---|---|---|
| S1 | holds; the one hand-over leads to an even mix of 2 or 8 patterns of lit seams | by hand |
| S2, in favor | one electron alone fixes only how crossings trade; name the condition that closes the gap | by hand |
| **S3,** in favor, with a way round | with the short wire the rule at one corner is a must where two unlike ends may stand there; a corner with room for one end only lets ends that share pass | **yes, all of it:** six rules on five small nets, every state of the ends |
| **S4,** matters most | the half minute holds for a net with all its walls right; a settled foam escapes the clocks; there the wave is stuck; with swaps a new voxel weighs three times as much | **yes, all of it:** three foams that grow from 24 to 72 voxels, six of 60 to 400, Kelvin's foam with 768 to 2,592 corners |
| S5, small | the price has to climb with the wire's step | by hand |
| S6 | "needs no price" only if nobody has to pay at the moment of the change | by hand |
| S7 | the weights and the flicker's falls hold; steps alone are counted | their rerun |
| S8, small | ways that cross an inner seam by a pair can't be handed over; they drop out with the short wire | by hand |
| S9, in favor | the short wire holds the positron's step as well | **yes:** two swaps and two new voxels in a foam of 150 corners |

*What it changes.* For the electron: nothing in the main result. The rule at one and the same corner is held more firmly than I had it. The argument with the clocks is weaker than I had it, and another one takes its place, for foams without order.
*Script:* `corners/co_recut_check.py`, run by the last part of `co_recut.sh` (some three minutes), outputs `out/recut_check.json` and `out/table_recut_check.txt`. *A slip on the way:* in my first try one of the rules ran off to minus 390,138 pairs, a sign kept in a number format without a minus. Mended before anything was read off.
