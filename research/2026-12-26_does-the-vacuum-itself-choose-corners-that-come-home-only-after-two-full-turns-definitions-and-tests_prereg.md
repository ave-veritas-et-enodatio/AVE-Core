# Does the vacuum itself choose corners that come home only after two full turns? Definitions and tests

**Date:** 2026-12-26, 17:53Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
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

## 6. Added 18:01Z, before its runs: the whole flip rule as a plain gate (question 157d)

**By hand.** *The rule as a row of switches.* Give each corner eight switches, its four seams (lit or dark) and the four states an end can be in (electron or positron, up or down). A crossing flips two of them at each of its two corners, its seam and its state, and counts a minus for every switch that is on and stands between the two in the row. By `co_flip.py rule` this alone gives the levels of ends that exclude each other everywhere, on four corners with 0, 2 and 4 electrons more, six levels each, to $10^{-13}$. It holds the half unit at the corner and the minus for two different ends in one rule.

*The minus as a bit.* Now put in no minus at all. Give the corner **one bit of memory** instead, and let each crossing *turn that bit over* where the rule above counts a minus. That is a plain gate, an XOR of the switches between the two: on or off goes in, on or off comes out. Turning the bit over by itself, on top, changes nothing in the rule. So each corner again keeps a sign for good. If the bit's two states go together with a plus, the gate does nothing: electrons share, footprints or not. If they go together with a minus, every turn of the bit counts one, and that is the flip rule: electrons exclude, exactly. **No sign is put in, and both cases are states of one and the same hardware.** Which one a vacuum is made of is a matter of energy.

*Many kinds.* Let every kind have its own four switches in the row. Where all bits count a plus, and where all count a minus, the kinds do not feel each other, and the energy is that of one kind times their number. So the lead for each kind is that of one kind.

*What this asks again.* It is question 156 (does a vacuum of half units settle on exclusion by itself), in which both sides now belong to one hardware and mixes are possible. Its deciding lines miss as written, since the endless net can't be had by adding up small pieces. *So here too the endless net stays open.*

**Seen before:** four corners, uneven seams (draw 1726): all minus -4.6079, all plus -4.1462, for the piece as a whole. Smallest whole foam, step 0.75, price 3: all minus -1.3407, all plus -1.1967 for one corner (from question 157, a plus and no turn). Kelvin's voxel closed on itself: all minus -1.3113 on the mean over the ways to close, all plus -1.2209 in the like mean. *Not seen:* any mix.

**Lines, fixed before the run.** *Which decides:* **Q2405.**

- **Q2405, it decides.** Smallest whole foam, step 0.75, price 3, one kind: with 1, 2, 3, 4 or 5 corners whose bit counts a plus the lowest level lies at least 0.02 above that with none.
- **Q2406.** Every further such corner raises it.
- **Q2407.** Four corners, uneven seams, three draws, all sixteen patterns: turning any one corner from minus to plus raises the lowest level.

**What would change.** *If Q2405 holds:* on every piece tried the vacuum picks the minus everywhere, and what is put in for exclusion is a gate and a bit, with no sign and no half unit. *If it misses:* the vacuum is a mix, or its corners share, and the sign stays put in. *Put in either way:* which switches there are and what flips them; that the bit's two states weigh the same; never two ends in one and the same state at one corner, which is what a switch says.
