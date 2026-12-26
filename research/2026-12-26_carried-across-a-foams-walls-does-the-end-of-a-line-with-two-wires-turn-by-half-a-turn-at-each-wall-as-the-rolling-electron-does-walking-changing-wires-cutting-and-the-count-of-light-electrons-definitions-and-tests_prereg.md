# Carried across a foam's walls, does the end of a line with two wires turn by half a turn at each wall, as the rolling electron does? Walking, changing wires, cutting, and the count of light electrons. Definitions and tests

**Date:** 2026-12-26, 00:03Z by the clock (the evening of the 25th for *Grant*) · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Written before any script of this step ran. Paper only: closed formulas on foams that stand still, and levels of tables of numbers. No engine, nothing stepped in time, no file on `main` edited, no claim minted. No black holes.

**Whose choice.** The coordinator's pick of 23:33Z on 2026-12-25, not *Grant*'s, who can redirect it: "take only the joint between them: do that line's two ends, carried across foam walls, turn by half a turn at each wall as your rolling electron does? If yes, sign, two states and foam would come together, so say what is still put in. If no, say what breaks." It was agreed with the lane "Find where spin and exclusion originate" at 23:43Z. That lane keeps the line itself, what fills the vacuum with it, exclusion, the split in an uneven foam and the price (section 9CP, Q1831 to Q1837). I take what happens at a wall.
**Settled first, since the coordinator asked it at 23:39Z: nothing has to roll.** The voxels stay where they are. What crosses a wall is the end of a line, and what may turn is its state. Voxels that rolled on each other would jam at every corner of a foam (section 9RA).
**Tags.** *Kind:* the double end of section 9CN with the two wires of section 9CP. *Where:* a step of one end is local, at one wall or one seam. The count of light electrons and both signs are matters of the bulk. *How fast:* at rest, and waves up to a hop. *How strong:* large signal where the end sits, small signal for the count. *Depends on our net:* the signs and the axis of the turn do not, the shares and the price do.
**Inputs, named as *Grant*'s ruling asks.** **Planck's constant:** it makes line ends and partner ends come in whole units. For the last two lines also the price of a partner's end from section 9CN, and 1/137.
**Put in by hand:** that lines and partner lines exist and light is free; that a line has two wires and that foursomes fill the vacuum (both of section 9CP); that a partner's end spreads its whole turn alike in all directions; the strengths of the steps. *Not put in: any spin, any direction, any minus, any turn at a wall.*
**Working assumptions.** *Grant*'s: an electron is the end of a field line (16:59Z on the 25th); foam (18:34Z, a lean and not a ruling); no voxel has a state of its own (15:55Z). "An end sits in a voxel" is short for a pattern of the whole vacuum.
**Labels.** *Grant*, *standard*, *published*, *mine*, *by hand*, *by head*, *identity* as in the notes before. One hop is $\hbar c/2d$, half a beat, with $d$ the mean distance of neighbors: 452 J at $3.5\times10^{-29}$ m.

---

## 1. Words

- **End:** one end of the line, in a voxel, and one end of its partner line, at one of that voxel's corners. It is in one wire at a time. In wire 2 the partner's end is turned the other way (as section 9CP fixes it). A *plus end* and a *minus end* differ in both the line and the partner, so what goes round in a wire has the same sense for both.
- **Pointer:** the direction from the line's end to its partner's end.
- **Lean:** the pointer goes round, and its two lowest ways of doing so are the half unit of section 9CN. Each leans to one side: in wire 1 the pointer is found more on the side of the lean, in wire 2 more on the other.
- **Step:** the line's end crosses a wall, its partner staying at a corner of that wall, or the partner's end runs along a seam, the line's end staying in its voxel. **Walking** is a step in the same wire. A **change of wires** goes with a step, never on the spot, and counts opposite on the way back.
- **Cut:** the line and its partner line are cut at one wall. A plus end is left on the one side and a minus end on the other, both in the same wire.
- **Crossing table of a wall:** two rows and two columns, how the leans behind a wall follow from those before it, all corners of the wall added up. It has a part *without a turn,* a part that is *half a turn about the line straight across the wall,* and a rest about lines that lie in the wall.
- **Tie:** how strongly ends change wires. *Like signs* or *opposite signs:* whether minus ends change wires with the same sign as plus ends, the cuts in both wires being each other's film image.
- **Price:** what one end costs at rest. **Balance:** the price at which the lowest level of an end comes down to nought.
- **Light electron:** four states that meet at nought, two directions of spin times two halves, with energy in proportion to the wave number. The **index** counts them, with a sign, from the waves of the whole net.

## 2. What I have by hand (*mine, un-audited*)

**The wires are no up and down.** A turn of space leaves a partner's end what it is. It never swaps the wires. A mirror does, and a film run backwards. Up and down are swapped by turns of space and not by a mirror. So the two states that can turn at a wall are not "in wire 1" and "in wire 2" but the two leans, and an end has four: two leans times two wires.

**A step.** Let $x$ be the pointer before a step and $y$ after it, both of length one, and $P_x=\tfrac12(1+\sigma\cdot x)$. The end picks up half the solid angle that its pointer sweeps (*standard*). Laid over the leans, walking gives $P_yP_x/|\langle y|x\rangle|$. The one change of wires that is alike in all directions gives $P_{-y}P_x/|\langle -y|x\rangle|$. It is nothing on the spot and changes sign with the way back, so the rule for the odd tie need not be put in (point 6 of section 9CP says the same in other words).

**At a wall.** Each corner of a wall lies equally far from the middles of both voxels. So with $n$ straight across, $\alpha$ the angle between $n$ and the corner, and $\rho$ the direction from the line of the two middles to the corner, $x=n\cos\alpha+\rho\sin\alpha$ and $y=-n\cos\alpha+\rho\sin\alpha$, exactly. Then, added up over the wall's corners:

- *walking:* $\tfrac12\sum\,[\sin\alpha+\sigma\cdot\rho-i\cos\alpha\,\sigma\cdot(n\times\rho)]$. No part turns about $n$. In wire 2 the middle term has the other sign.
- *change of wires:* $\tfrac12\sum\,[\sigma\cdot n+\cos\alpha+i\sin\alpha\,\sigma\cdot(n\times\rho)]$. The half turn about $n$ is always the larger part.
- *cut,* where the partner line is cut along a seam of the wall's rim: with $C=\cos\alpha$, $S=\sin\alpha$, and $\varphi$ the angle between the seam's two corners round $n$, the half turn has the weight $C(1+\cos\varphi)$ and the part without a turn $-\big[(C^2-\tfrac14S^4\sin^2\varphi)/W^2+\tfrac12((1+C^2)\cos\varphi-S^2)\big]$, $W^2=\tfrac12(1+C^2+S^2\cos\varphi)$. In wire 2 the half turn has the other sign and the rest the same. This is the sign between the two wires that the other lane left for me to find.

**On Kelvin's foam.** $\cos\alpha$ is 0.775 at walls with six sides and 0.894 with four. That is the part without a turn against the half turn when wires are changed. For cuts it is 0.717 and 0.870. From the leans alone, all strengths at one hop, an end wins 4.56 hops by walking and 3.39 by changing wires, and a cut's part without a turn adds up to 2.81.

**One light electron.** With opposite signs the levels at rest are $\pm c\pm\sqrt{(E-a)^2+b^2}$, with $E$ the price, $a$ the walking, $c$ the tie and $b$ the cut's part without a turn. Four of them meet at nought when $c^2=(E-a)^2+b^2$. With like signs they are $\pm\sqrt{(E-a\pm c)^2+b^2}$ and never do. Measured is that electron and positron together are odd when turned inside out (1950, 1975), and that is the case of opposite signs.

**A bound.** From one place an end has six steps to walk, six to change wires and six cuts. So no level can come down by more than six times the three strengths together, 18 hops if each is one hop, on any foam.

**What is left far away.** Where foursomes fill the vacuum, what is left of one end is half a line's end in each wire and half a partner's end in each, the partner halves turned opposite ways. Its field cannot be screened. If each wire is for itself, two ends push each other with the strength $\tfrac12(a_1+a_2)$, where $a_1$ is that of two line ends and $a_2$ that of two partner ends, and $a_1a_2=\tfrac14$ (*standard,* Dirac). That is never under 1/2.

## 3. What is worked by script

- **Foams:** Kelvin's; that of Weaire and Phelan; ten without order with 200 voxels, points picked by chance and evened three times as in section 9CN. For levels, smaller ones without order, 30 to 60 voxels in a box that repeats.
- **Every place** is a voxel and one of its corners, some 24 to 25 a voxel. Every step has the phase of section 2, and the strength of one hop where nothing else is said. Two wires, plus ends and holes of minus ends: some 100 levels a voxel.
- **Leans** are laid over the places by the formula of section 2 only for the crossing tables. The levels and the count do not use them.
- **Cuts** follow in both orders, the line first or the partner line first, half and half.
- **Closed histories,** as a check of the rule for cuts: a pair is made at one wall, its two ends are carried far apart, turned about, brought together and closed at another wall. The phase of all four ends together, from the four solid angles, against the product of the rule's phases.
- **The index** is the winding number of a table that changes sign under film and exchange of plus and minus together, added up over all waves.

## 4. What is not worked

Whether foursomes fill the vacuum, and who pays (section 9CP). Ends that push each other. The foam's own field in place of one alike in all directions, but for a look at how far the two differ. Foams that move. Light's top speed: that of the electron is what the cuts make it.

## 5. The lines, fixed now

- Q2064: "the wires are not the two states that turn: on Kelvin's foam the lowest four states of an end are two leans in each wire; each of the foam's 24 turns leaves the wires as they are and turns the leans as half a unit is turned, a whole turn counts minus, and a mirror swaps the wires; an even tie, as strong as one likes, leaves all four alike to 1e-10 hop, and an odd one parts them into two pairs"
- Q2065: "walking on in the same wire has no part that turns about the wall's own line, at any wall of any foam, to 1e-12; on Kelvin's foam it turns nothing at all, and without order it turns the leans about a line that lies in the wall, by less than 30 degrees at the middle wall"
- Q2066: "a change of wires at a wall is half a turn about the line straight across it, to 1e-12 at every wall of every foam, plus a smaller part without a turn, 0.775 and 0.894 of it on Kelvin's walls with six and four sides and 0.7 to 0.9 at the middle wall without order, plus a part about lines in the wall that is under 0.3 of it at the middle wall"
- Q2067: "a cut at a wall turns too: half a turn about the wall's line, opposite in the two wires, and a smaller part without a turn, alike in both, 0.717 and 0.870 of it on Kelvin's walls; without order the turned part is the larger at 95 walls in 100, and its line is within 15 degrees of the wall's at the middle wall; and on 200 closed histories picked by chance the rule for cuts is never off by more than a quarter turn from the phase of all four ends together"
- Q2068: "opposite signs come by themselves: of the two ways in which minus ends may change wires, the one with opposite signs has the lower energy of the vacuum, on Kelvin's foam and on six without order, at prices of 8, 10, 20 and 30 hops with all strengths at one hop"
- Q2069: "then there is one light electron and no second beside it: with opposite signs the first level that reaches nought as the price falls is fourfold and changes the index by one, on Kelvin's foam and on four without order; with like signs, or with one wire alone, no level at rest on Kelvin's foam reaches nought at any price from 0 to 30 hops; and on Kelvin's foam there is a balance only if the tie is over some 0.7 to 0.95 times as strong as the cut"
- Q2070: "it crosses a wall as the rolling electron does: on Kelvin's foam the crossing of each wall, laid over the four states, is half a turn about the wall's line, opposite for the two halves, plus a swap of the halves without a turn, and nothing else to 1e-9; without order these two parts hold at least two thirds of the strength at the middle wall"
- Q2071: "but the price is not paid: with all strengths at one hop the balance lies at 6 to 7.5 hops on Kelvin's foam and within one hop of that without order, against a price of 28 to 41 hops; walking, tie and cut would each have to be four to seven times as strong as a hop"
- Q2072, by hand and without a script: "and its field is too strong: where foursomes fill the vacuum each end keeps one whole unit of one field that reaches far, and if the two wires are each for itself its strength is at least 1/2, where light has 1/137"

## 6. What each outcome would show

- **If Q2065 to Q2070 hold,** the answer to the coordinator's question is yes in its form. An end turns by half a turn at a wall where it changes wires or where the line is cut, and not where it walks on. The two halves of the light electron are then the end in the two wires, and its two spins are the two leans. Sign, two states and foam come together.
- **If Q2064 fails,** I have the wrong two states, and the rest falls with it.
- **If Q2067 fails on the closed histories,** the rule for cuts is wrong, and with it the count.
- **If Q2068 fails,** the measured sign of the pair has to be put in by hand.
- **If Q2069 fails with more than one,** the vacuum has electrons that nobody sees.
- **If Q2071 and Q2072 hold,** this is what breaks: the form is there, and the end is too dear to be light and pulls too hard to be an electron.

*Known by hand before any script, so that the scripts are checks and no news:* Q2064, the first halves of Q2065 to Q2067 with Kelvin's figures, the bound in section 2, Q2072, and that a balance needs opposite signs. *Could go either way:* how much is left over in foams without order, the closed histories, Q2068 (by head four of six short ways speak for it and two against), the count of one, and the balance.

## 7. Energy ledger, by head, whatever comes out

- **An end at rest:** *stored* its price, 28 to 41 hops, that is 12,600 to 18,500 J at $3.5\times10^{-29}$ m. *In and out* nothing. An electron's own energy is $8.2\times10^{-14}$ J. **The gap** is all of the price but for what walking, tie and cut win back, at most 18 hops with strengths of one hop. Nothing known pays the rest.
- **A crossing:** in nothing, out nothing. A turn at a wall is a phase and costs nothing by itself.
- **The vacuum of foursomes:** its own cost is the other lane's (section 9CP).

## 8. Sources

From the branch:

- `research/2026-12-25_does-the-half-unit-sit-in-a-line-with-two-wires-that-a-film-run-backwards-swaps-does-the-minus-then-come-free-how-far-does-the-flat-rule-go-in-3d-and-which-filling-would-a-foam-take-definitions-and-tests_prereg.md`:37: "Fill the vacuum with foursomes. A foursome is its own film image but for a sign, and an end does not notice it. Loose is then an end that may sit in either wire, and it excludes its like in both."
- `research/2026-12-25_a-lines-end-beside-its-partner-lines-end-has-half-a-unit-and-excludes-its-like-from-one-count-and-our-rule-for-lines-follows-but-that-vacuum-costs-too-much-and-an-uneven-foam-must-not-stand-still_result.md`:108: "With the strands' hold that is 28 to 41 hops at $3.5\times10^{-29}$ m"
- `research/2026-12-25_half-a-turn-comes-from-the-junctions-by-itself-only-on-squares-and-brings-two-electrons-on-foam-filled-levels-choose-no-special-turn-and-a-unit-that-each-wall-turns-by-half-a-turn-needs-no-filling_result.md`:106: "That is a half turn about the contact's own line. So the facings' turn is what a rolling contact hands on, as section 9CB found for a row."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4643: "an electron and a positron at rest are together odd when turned inside out (1950, 1975)"

*Standard, from memory:* the phase of a charge beside a pole is half the solid angle; its lowest two states are half a unit; $a_1a_2=\tfrac14$ for one whole turn (Dirac); a vacuum filled with one kind of thing screens only what that thing carries; hopping of the form $\cos\alpha+\sigma\cdot n$ between two halves leaves one light electron on a net (Wilson).
