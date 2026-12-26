# Does the tie between two half units make the minus that keeps two electrons apart, on how crowded a voxel, and at what price? Definitions and tests

**Date:** 2026-12-26, 10:11Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine* and un-audited. Nine lines, Q1854 to Q1862. I had looked at much of this with loose scripts before; section 3 says which numbers I had seen. What is new in the run: strengths drawn at random, all choices of ports, the uneven voxels. Paper only: levels of small pieces of foam. No engine, nothing followed in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* lines that count only odd or even, with half units of turning. *Where:* what makes the minus is inside one voxel (local); that ends run free is a matter of the bulk and taken from section 9PL. *How fast:* at rest. *How strong:* whole units. *Depends on our net:* the argument by hand holds on any foam; the numbers are for Kelvin's foam.
**Inputs, named as Grant's ruling asks.** Planck's constant. Light's speed and the strong push, through the strengths of section 9PL.
**Put in by hand:** the second line of section 9CM, which every electron ends; two half units with each wall that it crosses, one on each side; a pull inside each voxel that lets its half units cancel in pairs; that a voxel costs the same whatever lines pass it. *Not put in, and that is the point:* any minus.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *By hand*: worked on paper before this commit. *Seen*: a number I had from a loose script.

## 1. What is asked

Question 154 of the living document, the one question left open for the electron: **what in a voxel keeps two electrons from sharing a place?** Section 9PL puts it as a minus between two half units on one voxel, set by hand. *Whose choice:* the question came out of *Grant's* bonds that "remember the twist, but converge with 2 full rotations"; taking the tie as the maker is mine, not *Grant's* pick and not the coordinator's.

## 2. Words, defined

- **Voxel, wall, seam, corner:** a cell of the foam, and where two, three and four of them meet. **Lit wall:** a wall that the second line crosses. An electron sits where an odd number of a voxel's walls is lit.
- **Half unit** (*half* for short, in this note only): half a unit of turning, a thing with two states. A lit wall has two, one on each side. *They are ordinary: two of them change places with a plus.*
- **Tie:** two halves in their one common state. **Plain:** they cancel, $\epsilon_{ss'}/\sqrt2$. **Turned:** the same after half a turn of one of them about the line that joins them, $(\sigma\cdot d\,\epsilon)_{ss'}/\sqrt2$.
- **Made at the wall:** a line that starts to cross a wall brings its two halves as a tie *across the wall.* **Tied in the voxel:** each voxel pulls on every two of its halves with $-w_{ab}|K_{ab}\rangle\langle K_{ab}|$ and stays in its lowest level. **All alike:** $w=1$ for every two ports. **Near first:** $w=1/\text{distance}^2$, ports on a ball of radius one.
- **Three makes of voxel are tested.** *(A) A voxel that only resists turning:* plain ties, all alike, which is the same as a cost $\frac J2 S^2$ for the voxel's whole turning $S$; plain walls. *(B)* Plain ties, near first; plain walls. *(C)* Turned ties, all alike; turned walls. Where the lowest level holds several states, as in (A) from four halves on, all of them are kept.
- **Ring move:** the three walls round a seam change over, lit to dark and dark to lit. A *bare* ring move, of a line without halves, has strength one. **Step:** an electron's charge crosses a wall, and the wall changes over. Charges, too, change places with a plus.
- **Extra minus:** the contrast for the question itself. The same piece, with a minus put in by hand whenever two charges change places.
- **To share or not, read from levels.** Two electrons in one lowest wave that exclude have *one* state, spins opposite. Two that share have *three.*
- **Pieces of Kelvin's foam:** 4 voxels round a corner (6 walls, 4 seams), 5 with two corners (9, 7), 6 round a square wall (13, 12), 8 round a hexagon wall (19, 18), and 9, one with its eight hexagon neighbors (20, 12).

## 3. What is known already, and which numbers I had seen

- *Standard.* A tie has an arrow: turn it round and it counts minus. When two loose halves trade places through a common neighbor, all ties come back, one with its arrow turned round. So loose halves in a liquid of ties exclude (Read and Chakraborty 1989; Hao and Tchernyshyov, arXiv 0902.0378, for corner-sharing triangles; Levin and Wen, cond-mat/0302460, for media of ordinary parts in general). **Nothing here is new as physics.** New for us is a voxel with 14 ports and many lines at once, turned ties, and the price in our numbers.
- *Seen,* all with equal strengths: the lowest level for two electrons is single on 5 and 6 voxels with all three makes and on 4 with (B) and (C), and an extra minus puts it up by 9 to 23 parts in 100. One electron held on the middle voxel of the nine has two states lowest and the next 0.134 up with (C) and 0.086 with (A); on eight voxels 0.21 with (A). With (B) and (C) all signs alike would put the vacuum lower by 0 to 5 in 100. Ring energy left: 13 to 17 in 100 of bare lines on 4 and 5 voxels, 10 to 13 on 6 and 8. With six more lines through each voxel a ring move keeps 0.05 of its strength.
- *Seen, and it corrects me:* I had thought, by head, that plain ties fail as soon as a second line passes. On these pieces they do not.
- *Section 9PL:* the ring current brings 92,000 to 99,000 J a voxel. A whole unit of turning on a voxel costs 903 J (for a voxel's inertia $\hbar d/c$, *a free number*). That cost is itself make (A): plain ties, all alike, 903 J for every two halves.

## 4. By hand, before the lines were fixed

**Halves that exclude would be the same hardware.** Suppose that halves changed places with a minus. Write a state with its halves in order wall by wall. A wall's two come and go together, so no ring move and no step ever sees a sign. Write it voxel by voxel, and no tie sees one. Between the two ways of writing lies a sign that hangs only on which walls are lit, and such a sign moves no level. *So "do halves share or exclude" is no question here,* as long as none ever goes alone from one port to another. The minus of section 9PL is then no input of its own.

**Where the minus comes from.** Let one line pass a voxel with ports $a$, $b$, $c$, one electron on the voxel, one beyond port $b$. First way: the first electron leaves through $a$, the second comes in from $b$ and leaves through $c$. Second way: the first leaves through $c$, the second through $a$. The two ways end alike, but for which electron is where. One after the other, the first forward and the second backward, they are a trade, and each of the three ties $ab$, $bc$, $ca$ is made once and undone once, *read from its other end.* A plain tie read from its other end is minus itself. Three times that is **minus.**
A turned tie reads the same from both ends, so the trade counts plus. But then each electron's spin follows the bends of its line. The way of the one is the way of the other seen through the voxel's middle, both together go once round, and a half unit that goes once round counts minus. So here too, the trade itself is minus. *[Added 10:57Z: this paragraph is wrong, see section 8.]*

**What a crowded voxel needs.** One lowest state for an even number of halves and two for an odd one would leave it no state of its own beside the electron's spin, as *Grant's* working assumption asks. (B) and (C) have that. With (A) there are 2, 5 and 14 for four, six and eight halves, and the ring moves have to choose among them. *By head:* a large vacuum of voxels of make (A) is close kin to the strong force's, and might hold its ends together. No piece of this size can tell.

**The price.** The ring current makes ties across walls, and the voxel has to tie them over. Six halves in three ties across walls are only for a part in three ties inside voxels. That is what a ring move loses. Ties inside voxels win if they bring more than the ring moves lose.

## 5. The lines, fixed before the run

- Q1854: "halves that exclude give the same hardware: on four and five voxels with two electrons, all three makes, strengths of ring moves and steps at random, all levels are equal to $10^{-9}$ of a ring move"
- Q1855: "one line at a voxel: for all 2,184 choices of ports $a$, $b$, $c$, and for 2,000 triples of directions at random, the trade gives $-1$ with plain ties and $+1$ with turned ones, to $10^{-10}$, always with the same strength"
- **Q1856, it decides:** "two electrons, strengths of all ring moves and steps drawn between half and three halves of their mean, steps at 0.3, 1 and 3 of the ring moves: on four voxels (60 draws), five (60) and six (12), for all three makes, the lowest level is single, and an extra minus put in by hand lifts it by at least 5 in 100, even if the steps may then take the better one of their two signs, in every draw". *If it fails in more than one draw in twenty, the tie is no maker of the rule, and I say so and stop*
- Q1857: "spins: with makes (A) and (B), where the whole spin is kept, the two electrons' lowest state has spin nought in every one of those draws; and on six voxels with steps as strong as ring moves or stronger the lowest level with the extra minus has spin one, three states"
- Q1858: "an electron held on one voxel has its two spin states lowest and nothing else within 0.05 of a ring move, for all three makes, with seven ports (eight voxels) and with eight (nine voxels)"
- Q1859: "ring moves pull the same way: on all five pieces and for makes (B) and (C) the vacuum lies within 6 in 100 of where it would lie with all signs alike"
- Q1860: "the price: of the ring energy of bare lines at most 17 in 100 is left on four voxels, less on each larger piece up to eight, and less than 10 in 100 when six more lines pass every voxel"
- Q1861: "who pays: ties inside voxels win only if they are 10 to 45 times as firm as the 903 J of today's picture, for all three makes"
- Q1862: "evenness: if a voxel's cost differs at random from one set of lit walls to the next, the ring energy that is left falls to half at a spread between 0.05 and 0.5 of a bare ring move (400 to 4,000 J)"
*Could hardly fail,* if the hand work is right or the numbers seen are typical: Q1854, Q1855, Q1859, Q1860. *Open to me:* Q1856 and Q1857 for random strengths, Q1858 for make (B), Q1861, Q1862.
**Q1856 and the first argument of section 4 go to a second reader before *Grant* hears of them.**

## 6. What it can not show

That a voxel ties its halves inside, or why a lit wall should bring two. That a vacuum of such voxels is a liquid in the bulk, where ends run free: the pieces have 4 to 9 voxels, and make (A) is the doubtful one. Whether one light electron comes out with the weight as measured: that rests on section 9PJ, which wants pairs made with half a turn, as turned ties do. What makes a voxel cost the same whatever passes it. The weak force's grip on one half only.

## 7. Sources

- Sections 9CL, 9CM, 9CU, 9PJ and 9PL of `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`, questions 144, 154 and 259.
- Looked up today through a page reader: Hao and Tchernyshyov, <https://arxiv.org/abs/0902.0378>; Levin and Wen, <https://arxiv.org/abs/cond-mat/0302460>. *From memory and abstracts:* Read and Chakraborty, Phys. Rev. B 40, 7133 (1989).

## 8. Added at 10:57Z, after the nine lines had run: my deciding line was blind, and five sharper ones

**What was wrong.** Q1856 asks whether an extra minus *lifts* the lowest level. It does so for ends that share as well: two bare ends, whose moves all pull the same way, lie lowest without any minus. So a lift says nothing about sharing or not. What tells the two apart is in section 2 already, the *number* of states: with opposite spins only, one; with sharing, three.

**What I then saw,** in loose scripts and with equal strengths. Plain ties (B), five and six voxels, steps ten times as strong as ring moves: two electrons have one lowest state with spin nought, and three with spin one once the extra minus is in. *That fits exclusion.* Turned ties (C): three close states as they are, and one with the extra minus. *So with turned ties two electrons share.* The last paragraph on turned ties in section 4 ("So here too, the trade itself is minus") **is wrong.** The full turn of the two spins is real, but it takes the tie's minus away instead of hiding it. If ties and walls are turned bit by bit, the ring moves die at about two fifths of the way (0.023 of the bare lines' ring energy left on five voxels) and come back with the other rule.

**What is left of the idea** is therefore plain ties, makes (A) and (B). *A plain way to say it, by hand:* an electron on a voxel leaves it with half a unit of turning. Two electrons with like spins on one voxel would turn it by a whole unit. A voxel that lets its halves cancel has no such state.

**The lines, fixed before the run.** Strengths of ring moves drawn between half and three halves, steps ten times that, both signs of the steps. *One electron's gap:* from the two lowest states of one electron on the same piece with the same strengths (its line leads out at the voxel farthest from the first) to its next level. *Count:* the number of states of two electrons that lie less than 0.8 of that gap above the lowest.

- **Q1863, it decides now:** "plain ties: on five voxels (30 draws for A and for B) and on six (4 for A, 8 for B) the count is one as it is, with spin nought, and three with the extra minus, with spin one, for both signs of the steps". *If a make fails in more than one draw in twenty, it is no maker of the rule, and I say so*
- Q1864: "turned ties, make C, on five (30) and six voxels (8): the count is three as it is and one with the extra minus"
- Q1865: "between plain and turned lies a dead point: ties and walls turned together from plain to half a turn in 21 steps, on five and on six voxels, leave less than 0.05 of the bare lines' ring energy somewhere between three and five tenths of the way"
- Q1866, *open to me:* "plain ties keep the rule in a crowd: four voxels with two, four and six other lines through each (make B, 20 draws each, steps plus) and with two (make A, 10 draws): the lowest level of two electrons has spin nought as it is and spin one with the extra minus"
- Q1867, *open to me:* "an electron's own steps all pull the same way, as section 9PJ needs: with make B on five, six and eight voxels, steps as strong as ring moves and ten times as strong, one electron's lowest level lies within 10 in 100 of where it would lie with all signs alike"

*Seen:* (B) and (C) of Q1863 and Q1864 for equal strengths, Q1865 on five voxels in steps of a tenth or two. *Not seen:* anything for (A), random strengths, crowds, Q1867. **Q1863 goes to a second reader before *Grant* hears of it.**
