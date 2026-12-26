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

## 7. Added 18:27Z: something is put in that section 6 does not name, and what it is good for (question 157e)

**A correction to section 6.** "No sign is put in" is not the whole truth. In `co_flip.py` every crossing also counts *a quarter of a cycle,* forward one way over the seam and back the other way. That is the mark of the footprint, not of the corner: a tied pair of half units looks the same from its other end but for a minus. (Which way is forward does not matter, since the seam's own switch, on or off, turns it over.) Round a wall with an even number of corners the quarters add up to plus or minus one, and such a wall can't tell. Round a wall with an odd number they leave a quarter over, and *that helps the minus.* So the gate has to be told together with its footprints: *half units.*

**What if the footprints are whole units?** Then a crossing counts nothing, forward or back. (A pair still counts a minus if it is looked at from its other end, since it is made with half a turn about its seam; that is asked by the seam's own likeness from both ends and holds for both.) On a net with even walls only, nothing changes at all. On a net with odd walls it is another hardware.

**What I had seen when I wrote this.** Four corners, three seams at each, walls with three corners, one kind, lowest level for one corner. *Footprints of half units:* all corners minus against all plus -1.0268 and -0.9285 (step 0.75, price 3), -1.3384 and -1.2393 (0.5, 2), -1.8136 and -1.6065 (0.75, 1.5). *Footprints of whole units:* -0.9873 and **-1.0616,** -1.3427 and **-1.4116,** -1.8297 and **-1.8693.** So on this piece the vacuum takes the minus for half units and the plus for whole ones. *That is nature's own rule.* On the smallest whole foam I had seen only half units (all minus -1.3407, all plus -1.2022) and two conventions for whole ones in which a pair does *not* look alike from both ends (all plus -1.3211 and -1.2732). *Not seen:* the whole foam with whole units as defined here, and uneven seams.

**Lines, fixed before the run.** One kind, only vacua with all corners alike. *Which decides:* **Q2408.** *Which can hardly fail:* Q2410.

- **Q2408, it decides.** Smallest whole foam, step 0.75, price 3, footprints of whole units: all corners plus lies at least 0.02 *below* all corners minus.
- **Q2409.** Four corners with uneven seams, three draws (those of Q2404 and Q2407): with half units all minus lies lower, with whole units all plus, in every draw.
- **Q2410.** The net of four ports with four corners, whose rings are all even: with whole units both levels are the same as with half units, to 1e-4 (all minus -1.5719, all plus -1.4930).

**What would change.** *If Q2408 and Q2409 hold:* on small nets with walls of three corners one and the same hardware gives half units that exclude and whole units that share, and the vacuum's energy does the picking. *It would not say* what an ordinary foam does: its odd walls have five corners and more, they tell the two apart far more weakly, and where all walls are even the footprint makes no difference. *If they miss:* the four-cornered piece was a chance.

**Three things that section 7 leaves out (added 18:32Z, before the runs for Q2409 and Q2410).**

1. *A sign I had run and did not name.* All numbers above are for electrons and positrons that step with the *same* sign. With the other sign for positrons the four-cornered piece had shown the minus lower for both kinds of footprint (half -0.9509 and -0.9410, whole -0.9850 and -0.9454; step 0.75, price 3). The two in the first pair are very close. The three lines are for the same sign, as an electron and a positron are alike in all but their charge.
2. *A number that was there before its line.* While I wrote Q2408 a program that was already running put the level for "all plus, whole units" on the smallest whole foam into its file: -1.5279, over all 64 sets of ring signs, by the other road (ends that share, worked without the gate). I read it a minute after the note was saved. All minus with whole units comes to -1.2429 (18:28Z, ends that exclude). So Q2408 is no surprise any more, only its run through the gate itself is still owed.
3. *"Whole units" is only half said.* The ends keep their two states, up and down, in both cases. What changes is only what a crossing counts. A thing that really carries whole units has one state or three. For one with *one* state a line isn't needed, there is a proof (known mathematics, H. Nie, H. Katsura and M. Oshikawa, Physical Review Letters 111, 100402, 2013, https://arxiv.org/abs/1302.0013, for things that can't sit at one place): if nothing in the hardware counts a minus, all plus lies lowest, on any net, for any steps and prices. Take the lowest state of any other choice of signs, turn all its numbers positive, and its energy with all plus can only be lower or the same.

## 8. Added 18:47Z, before its runs: my rival all day singles out a direction, and what comes in its place (question 157f)

**The slip.** In questions 156, 157 (with a plus at one corner), 157d and 157e the rival of exclusion is "ends that share": a plus for all that trade places, and never two alike at one corner, where alike means both *up* or both *down.* That rule singles out a direction in space, namely the one along which up and down are told apart. Found at 18:38Z, since the level of a single seam changed with its direction. Turn up and down against the net and the level of the sharing vacuum moves: four corners -0.927 to -0.936, the net of four ports with four corners -1.493 to **-1.572,** which at its best direction (across two of the four seams) is a tie with exclusion (-1.5719). The levels I gave are right for the rule as it was written into the scripts. But *a vacuum that looks the same in all directions can't have that rule,* so it was the wrong rival. **What it spoils:** (1) Q1888. The sum over small pieces took pieces that lie in different directions as alike. For that rival they are not, and this is why the sum did not settle. (2) The reading of 157d and 157e: "all bits plus" is not a vacuum of ours. (3) *Not touched:* everything with a minus at one corner, so Q1893, Q1894, Q1896 to Q1898, 157b, and 157c but for Q2402; and everything with room for one end only.

**By hand: what "never two alike" says if no direction is singled out.** Two ends of the same charge at one corner, one up and one down. Turn both by any angle. With a plus between them the turned state holds "both up" and "both down," which are forbidden, so the state can't be turned at all. With a minus these two drop out and the state comes back *exactly as it was,* the two halves cancel in every direction. So **"never two alike at one corner, whichever way is up" is the same as a minus for two ends of the same charge there.** That part of Pauli's rule for one place need not be put in apart from "never two alike" and "no preferred direction."

**Eight ways to count.** Three signs are open: between corners (what the corner's part or the flip rule gives), for two ends of the same charge at one corner, and for an electron with a positron at one corner. Written in this order, exclusion is (- - -). The four with a plus in the middle single out a direction. Left are (- - -), (- - +), (+ - -) and (+ - +). *Which one a vacuum is made of is again a matter of energy.*

**What I had seen when I wrote this** (one kind, step 0.75, price 3, half-unit footprints, lowest over all ring signs, for one corner):

| piece | (- - -) | (- - +) | (+ - -) | (+ - +) |
|---|---|---|---|---|
| four corners | **-1.0268** | -0.8718 | -0.7689 | -0.8680 |
| four ports, four corners | **-1.5719** | -1.3636 | -1.3022 | -1.4497 |
| the same four corners, a crossing counts nothing (157e) | **-0.9873** | -0.8302 | -0.8583 | -0.9754 |

And the endless Kelvin foam, by adding up connected pieces with up to 1, 2, 3 and 4 seams, now rightly: (+ - +) at price 3 -1.365, -0.945, -1.161, -1.087, against exact -1.3303 for exclusion; at price 6 -0.672, -0.617, -0.625, -0.633 against -0.6653. (+ - -) lies higher still (-0.793 and -0.594). *Not seen:* any piece with five seams, the smallest whole foam with (+ - +) and (- - +), Kelvin's voxel closed on itself, the endless net of four ports, any mix.

**Lines, fixed before the run.** One kind, electrons and positrons step alike, step 0.75. *Which decides:* **Q2411.** *Which can hardly fail:* Q2412.

- **Q2411, it decides.** Endless Kelvin foam at the price of a light electron (3), pieces up to five seams: (+ - +), with squares of the better sign, lies at least 0.10 above -1.3303.
- **Q2412.** The same at price 6: at least 0.02 above -0.6653, and the pieces with five seams bring less than that lead.
- **Q2413.** Smallest whole foam, price 3: (- - +), (+ - -) and (+ - +) all lie at least 0.05 above -1.3407. (The second is known, -0.9551.)
- **Q2414.** Kelvin's voxel closed on itself, price 3, all 16 sets of wall signs, two ways to close each: (+ - +) lies at least 0.05 above -1.3113 everywhere.
- **Q2415.** Endless net of four ports, pieces up to five seams (none of them has a ring): (+ - +) lies above exclusion, exact, by at least 0.10 at price 3 and 0.02 at price 6.
- **Q2416.** Four corners, a mix of (- - -) and (+ - +), all sixteen patterns, even seams and the three uneven draws of Q2404: none lies lower than (- - -) everywhere.

**What would change.** *If Q2411 holds with Q2413 to Q2415:* what has to be put in for exclusion is "never two alike at one corner, in all directions alike," a corner that can count both ways, and half-unit footprints. The minus between corners is the vacuum's own choice, *also on an endless foam,* as far as sums of pieces up to five seams can tell. *If Q2411 misses:* the endless net stays open as before.

## 9. Added 19:07Z, before its runs: a closer rival that section 8 leaves out

**What was left out.** Section 8 puts in that a positron steps with the same sign as an electron. Exclusion with the other sign lies higher (section 7's remarks). But I had not asked the same of its rivals. *By hand, for an electron that costs much to make* (price x, pair = 1, step t, a corner whose four seams pull evenly), above exclusion with steps alike, times x cubed:

| positrons step | (- - -) | (- - +) | (+ - -) | (+ - +) |
|---|---|---|---|---|
| alike | 0 | 12 | 18 + 4t² | 6 + 4t² |
| with the other sign | 4t² | 12 + 4t² | 18 | **6** |

**So the closest rival is (+ - +) with positrons of the other sign.** *Is it a fair one?* On a net without odd rings, like Kelvin's foam and the net of four ports, yes: there the sign can be moved into a sign for every second corner, and a positron is an electron's twin again. On a foam with three-sided or five-sided walls it can't, and electron and positron could not both be light in one vacuum. *That they have the same weight is measured,* so on such a foam the sign is not open. I run it there all the same.

*The first line of the table was worked before section 8's runs came in, by hand, and checked by numbers at 18:59Z. The second at 19:07Z.* *Seen when I wrote this:* that table, and of section 8 that Q2411, Q2412, Q2413 and Q2416 hold (the endless Kelvin foam: (+ - +) with steps alike 0.210 above exclusion at price 3 and 0.045 at price 6). Not seen: any light vacuum with the other sign for (- - +), (+ - -) or (+ - +).

- **Q2417, it decides.** Endless Kelvin foam, pieces up to five seams, squares of the better sign, positrons with the other sign: (+ - +) lies at least 0.05 above -1.3303 at price 3 and at least 0.01 above -0.6653 at price 6.
- **Q2418.** Smallest whole foam, price 3, all 64 sets of ring signs, positrons with the other sign: (- - +), (+ - -) and (+ - +) all lie at least 0.03 above -1.3407.

**What would change.** If Q2417 misses, the vacuum's choice hangs on electrons and positrons stepping alike, which is put in, and I say so. If it holds, that input is not needed for the choice.
