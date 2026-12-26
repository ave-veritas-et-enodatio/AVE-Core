# Does the vacuum itself choose corners that come home only after two full turns? Definitions and tests

**Date:** 2026-12-26, 18:04Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, written before the runs on the smallest whole foam. Paper sums only. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

**Tags.** *Kind:* which of two kinds of corner a vacuum is made of. *Where:* the kind is local, one corner; the energy is a matter of the bulk. *How fast:* at rest. *How strong:* in full, one kind of particle on small pieces; very many by hand. *Depends on the net:* four seams at every corner at 109.47 degrees.

## 1. What is asked

Section 9CW and questions 157 and 157b put in that *a half unit sits at each corner*: a thing that comes home only after two full turns. On 26 December Grant asked (project chat, typed): 17:26Z "Maybe it's a rule around which ports can line up/meet and if it flips one they all flip or something?", 17:35Z "almost like a 90-degree geared offset or something. Question mark.", 17:36Z "Is the 90 degrees emergent from the loop?" Worked by hand and by `co_flip.py` the same hour: the rings round all walls have definite signs at once only if a crossing leaves the corner alone or turns it by a third, and at a third "in by one seam, out by another" is half a turn about one of three axes at right angles. **Question 157, third part (157c):** *does the "two full turns" have to be put in, or does the vacuum choose it?* My pick, not Grant's and not the coordinator's.

## 2. By hand, before the runs

**A corner that remembers.** A corner hangs on its four seams. What hangs on strings remembers whether it has made one full turn and forgets two (Dirac's belt; Grant's words of 25 December, 18:39Z: "what if the bonds are fixed orientation/phase, and they remember the twist, but converge with 2 full rotations?"). So let a corner be a plain body with notches: twelve ways to sit in its four seams, and for each of them the memory of one full turn, 24 states in all. *Nothing with a half in it.* A crossing clicks it on by one notch about the seam crossed, a third of a turn, forward if the corner had an even number of ends before, else back.

**Its kind never changes.** Turning the corner by one full turn more at the start changes nothing in the rule. So each corner keeps a sign for good: **+** if a full turn leaves its state as it was, **-** if it turns the state's sign over. (In full: crossings act on the 24 states from one side, and what acts from the other side is kept: 1, 1, 1 and 3 for +, three times 2 for -.)

- *Kind +, home after one full turn.* In by one seam and out by another is half a turn, and here two half turns are nothing. The clicks of the four seams then do not mind their order, all four have definite signs at once, and the corner does nothing but hand signs to its seams. That is the case of *no turn at all*, with one or another set of footprint signs. Electrons share.
- *Kind -, home after two full turns.* Two half turns count a minus, and the clicks of two seams count a minus for their order. That is the half unit of section 9CW. Electrons exclude.

**So there are just these two kinds of corner,** and the runs of question 157 at nought and at a third of a turn already compare a vacuum all of the one kind with a vacuum all of the other. *Not looked at yet: a mix.*

**Many kinds of particle.** For any pattern of corners the energy of $N$ kinds is at least $N$ times that of one kind, and for corners all of kind - it is exactly that. So the lead over any pattern grows at least with $N$, and one kind is the hardest case. For very many kinds nothing can lie lower than ends that exclude everywhere (test note `7e430925`), and corners all of kind - reach that.

**All of this with a minus put in for two different ends at one and the same corner.** With a plus there I expect the opposite: the vacuum takes corners of kind +.

## 3. What I had seen

All levels of questions 157 to 159 and 157b, among them on the smallest whole foam, step 0.75, price 3, minus at one corner: all corners of kind - at -1.3407, all of kind + at -0.9540 at the lowest; with a plus -0.99 and -1.1955. And on the piece with four corners and three seams at each, minus at one corner, with 0, 1, 2, 3, 4 corners of kind +: **-1.0268, -0.9230, -0.8661, -0.8142, -0.7689.** *Not seen:* any mix on the smallest whole foam, any mix with a plus, with other steps and prices or with uneven seams.

## 4. Words and what is put in

*Unit:* a pair, $\frac34\hbar c$ over a seam; energies for one corner. One kind of particle and its opposite, two spins. Step 0.75, price 3, unless said otherwise. Levels are the lowest over all sets of footprint signs. **Put in:** half units and footprints along the seams; a corner with notches that a crossing clicks by a third; that it remembers one full turn, and that this costs nothing; a minus for two different ends at one corner; never two alike there.

## 5. The lines, fixed before the run

(Numbers from Q2400 on, since the blocks before belong to other lanes.) *Which decides:* **Q2400.** *Which can hardly fail:* Q2403 and Q2404.

- **Q2400, it decides.** Smallest whole foam, five corners with four seams each: with 1, 2, 3, 4 or 5 corners of kind + the lowest level lies at least 0.05 above -1.3407.
- **Q2401.** The same runs: every further corner of kind + raises the lowest level.
- **Q2402.** Four corners, a *plus* for two different ends at one corner: every further corner of kind + *lowers* the lowest level.
- **Q2403.** Four corners, minus, at step 0.5 and price 2, 0.85 and 3.4, 0.75 and 6, 0.75 and 1.5: every further corner of kind + raises the lowest level.
- **Q2404.** Four corners, minus, uneven seams, three draws, all sixteen patterns of corners: turning any one corner from kind - to kind + raises the lowest level.

**What would change.** *If Q2400 holds:* the half unit at a corner need not be put in. It is enough that a corner clicks by a third and remembers a full turn, and the vacuum's energy picks corners that need two. *If it misses:* the half unit stays put in as it was. *Either way* the minus for two different ends at one corner is put in, no part of a voxel is named that clicks, it is no support for voxels, and a second reader goes over it.

*Not asked here:* how a corner gets its kind. A corner keeps it as long as it lives, so the vacuum can only choose where corners are made, when voxels swap neighbors or a new voxel arrives.
