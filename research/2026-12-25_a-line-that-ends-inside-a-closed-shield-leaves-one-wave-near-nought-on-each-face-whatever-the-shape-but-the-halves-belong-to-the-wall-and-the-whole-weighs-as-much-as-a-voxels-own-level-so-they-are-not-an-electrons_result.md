# A line that ends inside a closed shield leaves one wave near nought on each face, whatever the shape. But the halves belong to the wall, and the whole weighs as much as a voxel's own level. So they are not an electron's

**Date:** 2026-12-25, 18:43Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) · **Lane class:** result note, hypothesis level, *mine*. Paper only: levels of fixed fields, counts and sums. No engine, nothing stepped in time, no file on `main` edited, no claim minted.
**Corrected 2026-12-25, 20:31Z, after an independent check: section 15.** The verdict stands and gets stronger. What changes is what the numbers are about: the line here is not an electron's line, a face's hand is not left or right, and 12.7 depths are 15.5.
**Test note:** `research/2026-12-25_does-a-line-that-ends-inside-a-closed-layer-with-two-faces-bring-two-halves-near-nought-without-their-being-asked-for-what-joins-them-what-spin-they-have-and-what-the-end-costs-definitions-and-tests_prereg.md`, commits `86b430e` and `cc85d12`, ten lines fixed before any script.
**Comes after:** the first step of this lane, commit `c35f36c`. It found that a line's end alone brings no two halves.
**Whose question.** *Grant* agreed at 18:11Z to the question that leads the project: "Why does a line's end have two halves that are almost isolated?" The closed shield is my pick. At 18:21Z *Grant* asked: "1. do we have a spherical bias? 2. skin effect right?" Section 3 answers in the words of a coax cable.

**Tags.** *Kind:* waves on the two faces of a closed wall round a line's end. *Where:* local, on one voxel. *How fast:* standing waves, from nought to the first rounds of a face. *How strong:* the wave is small signal; the lines and the change of the bias are large signal. *Depends on our net:* no, but for what is said of ports.
**Inputs, named as Grant's ruling asks.** **Planck's constant.** One top speed on both faces. The strength of the bias in the wall. For the numbers in electron weights also light's speed, the electron's weight, the bias's level, 174.1 GeV, and voxels $3.5\times10^{-29}$ m apart. 1/137 in one line only.
**A trial, and *Grant's* to allow.** The wall has a depth. That says something of what is inside a voxel's boundary (question 46). It is put in only to see what it would bring.

*Words.* **Wall:** the stretch in which the vacuum's bias has the other sign. **Shield:** a wall that closes round a voxel. **Depth:** the distance over which a wave in the wall falls by a factor of $e$. **One round:** the slowest rate a wave has that runs once round a face. **Hand:** on which side of its way a wave carries its spin, seen from outside. *(The hand is that of the magnet and not of the net spin: section 15, 2.)*

---

## 1. In short

- **Two halves do come, but the wall brings them and not the line's end.** With no line inside, neither face has a wave near nought. Each line that ends inside leaves exactly one on each face. The two have opposite hands. *(For a line felt as one whole turn, which an electron's is not: section 15, 1.)*
- **It does not have to be a sphere.** Eight lumpy shields drawn at random, with a patchy wall and lines that leave unevenly, all give the same count.
- **It is a skin effect without loss.** Each half fades into the wall by a factor of $e$ for each depth. What reaches the other face joins the two halves, and that is their rate. Nothing is burned on the way.
- **An opening is worse than a thin wall.** An opening wider than a depth or two joins the halves more than the whole wall does, like creepage round the edge of an insulator. Four open ports of a tenth of the radius would join them at 0.2 of a round, and then nothing is near nought.
- **What had to be put in:** a closed wall in which the bias turns over, a wave of two parts, a line that this wave feels as one whole turn, two such lines if the halves are to have spin, and ports that are shut. Light's own line does not do it.
- **What could play the wall:** a stuff in which the bias turns over. A plain superconducting coat does not do it. It mirrors both halves and holds none, though for light it is the right wall. A coat of wound pairs, as in helium-3, holds half as many, but those have no fixed charge.
- **What gives each face one hand** is the sense of the step. Going outward, the bias turns from plus to minus at the inner face and from minus to plus at the outer one. *(That hand is not left or right: section 15, 2.)*
- **It is not an electron.** With one line the halves have no spin. Neither can leave the shield. And the line's end costs the filled sea of the two faces $1.2\times10^{16}$ electron weights at a voxel's size. An electron has one. *(And the line's own field, 30 times as much, was left out: section 15, 4.)*
- **What it leaves open is the same wall, but not closed:** one that runs on through all of space. Then the halves can run, and the vacuum pays for the wall. That is the next step I would take.

## 2. In a picture

![Left: a cut through a lumpy shield with the two waves. Right: how many waves lie near nought in eight such shields](2026-12-23_spherical-voxel-working-scripts/shell/out/shield.png)

*Left.* One line ends in the middle, and the gray arrows are its field, spread out. Blue sits on the inner face, orange on the outer one. *Right.* Each dot is one shield.

![What leaks through a closed wall against its thickness, and what a hole in it does](2026-12-23_spherical-voxel-working-scripts/shell/out/leak.png)

## 3. The same as a coax cable with a thick shield

| in the cable | here |
|---|---|
| the solid shield | the wall in which the bias has turned over |
| skin depth | the wave's own length in the wall, $\hbar v$ over the wall's strength |
| current on the inside of the shield | the half on the inner face, of one hand |
| current on the outside | the half on the outer face, of the other hand |
| what still gets through (transfer impedance) | the rate at which the halves swap: the weight |
| the holes of a braided shield | open ports |
| heat in the copper | nothing. No loss anywhere |

**Is it a skin effect?** In its form, yes: one factor of $e$ for each depth. In copper the induced currents push the field out, and the resistance burns part of it on the way. Here nothing is burned. The wave has no way to run in the wall and comes back whole, as from a superconductor or a waveguide that is too narrow. So the halves swap back and forth without end.

**Is the bias spherical?** It need not be. What counts is that the wall is closed and that a line ends inside. *Grant,* a little later (18:34Z): "I'd say foam, but the spherical might be the perspective if you were inside a voxel looking out." The count is the same for both.

**How thick?** It depends on what joins the halves.

- *If only the vacuum's measured bias can join them,* because just one of them carries the weak force's label (section 9HB), the wall has to keep back all but $2.9\times10^{-6}$ of it. That is 12.7 depths, 111 dB. This is the picture of 110 dB. *(Corrected: 15.5 depths, section 15, 3.)*
- *If the wall itself joins them,* as in the sums of this note, it needs 42 depths, 365 dB. For a wall that fits on a voxel is much stronger than the measured bias ($9.5\times10^{14}$ GeV if it is half a radius thick), and its strength has to be brought down to the same 0.511 MeV (*added after the lines were fixed*).

**What a hole does.** A hole is a pipe through the wall. A wave gets through it if the pipe is not much narrower than the wall is thick. In a thin wall a hole of radius $d$ in a face of radius $a$ joins the halves at $d/2a$ of a round. For an electron it would have to be $9.1\times10^{-17}$ of the radius or less. In a thick wall the pipe gives a further factor $e^{-w/2d}$, with $w$ the thickness. For a shield of 40 depths in radius, as in the picture, a hole of two depths in radius lets more through than a wall of 9.8 depths. At 12.7 depths it is 9 times as much, while a hole of one depth in radius adds 18 per cent. *(For a wall without thickness; corrected in section 15, 7 and 8.)*

## 4. What had to be put in to get two halves?

The coordinator asked for this list, so that a yes is not an empty one.

| put in | what comes | what had to be there |
|---|---|---|
| only a line's end (first step) | no wave near nought | |
| a closed wall and one line | two waves near nought, one on each face, no spin | the wall, its thickness, that it is shut, a line felt as one whole turn |
| a closed wall and two lines | four, half a unit of spin on each face | the same, and the second line |
| a closed wall and light's own line | none. The rates move by 1/137 of a round. It would take 137 lines | |
| a line that is a strip of two wires with a shared flow (section 9CD) | half a unit of spin at the end, and one light electron | the strip, the flow, how far the end reaches in |
| a wall that runs through all of space (sections 9DJ to 9DN) | halves that run, joined by the leak | the wall, its thickness, that voxel and gap differ in hand |

**So the answer to the leading question is:** the two halves belong to a wall, and the charge belongs to a line. They meet where a line crosses the wall. The line does not make the halves. It only leaves one on each face without a partner. *Almost isolated* is then the thickness of the wall, and that is put in.

**What a closed wall can not hide** (*by head*). The count on the outer face is the number of lines that end inside, whatever else is in there. So from outside one can always read that number. In this picture it is the charge. Whether the wall is lumpy, thick or patchy can not be read from the count. *(Not the charge: section 15, 1.)*

## 5. What could play the wall, and what gives each face one hand

*Added after the lines were fixed. One flat face, waves that do not run along it, a wall twice as strong as the bias outside.*

| wall | waves near nought on its faces, for walls of 2, 4 and 8 depths | why |
|---|---|---|
| the bias turned over | yes, at 0.18, 0.024 and 0.00045 of the bias outside *(corrected: section 15, 10)* | on its way from plus to minus the bias goes through nought at each face |
| a plain superconducting coat | none. The lowest rate is 0.91 of the bias outside, however thick the wall | the coat's pairing takes over from the bias by turning, never through nought. Both halves come back from it as from a mirror |
| a coat of wound pairs, as in helium-3 | half as many, with the same leak | here too something goes through nought. But the waves are half electron and half positron, so no fixed charge |

- **For light, a superconducting coat is the right wall.** Its currents fade over the London depth without loss, and those on its two faces know nothing of each other. That is *Grant's* shield. What it lacks for an electron is a bias that turns over.
- **The measured bias can not be the wall by itself.** It has four numbers, so a change of sign can turn away through the others, and nothing holds it (*standard*). It is too coarse as well: one of its depths is $6.5\times10^{10}$ times a voxel's radius.
- **The candidate on this branch** is section 9DL's wall: voxel and gap as the left-wound and the right-wound form of one stuff, with a wall between them that is wound left on the voxel's side and right on the gap's. It has the turn-over. It needs a depth in a voxel's boundary (question 46) or a row of waves at the ports (question 49). Comparing the candidates belongs to the lane on the electron's weight. *(It is of another kind than the wall worked here: section 15, 11.)*
- **What gives each face one hand** is the sense of the step, and nothing else: no magnet, no moving part and no loss. **One-handed is not one-way.** Waves run along a face in every direction, but each direction comes with one side for the spin. To turn back, a wave has to turn its spin over, and a smooth bump can not do that.
- **One-way in the strict sense** is what a half is without any wall. In the one sort of wave that reaches a line's end, a left half only runs in and a right half only runs out. So a bare end turns all of one into the other. That is the opposite of almost isolated.

## 6. The energy ledger

| what | in | stored | out | what pays for the gap |
|---|---|---|---|---|
| one line brought to an end inside, voxel $3.5\times10^{-29}$ m across | $6.0\times10^{12}$ GeV, $1.2\times10^{16}$ electron weights | all of it, in the filled seas of the two faces, half in each | nothing | **nobody.** An electron has one electron weight |
| two lines | $3.0\times10^{16}$ electron weights | the same way | nothing | nobody |
| filling one of the waves near nought | one electron weight, if the wall is as thick as that takes | in the swapping of the two halves | nothing. The wall burns nothing | no gap |
| the line's own field | $1.9\times10^{14}$ GeV, $3.8\times10^{17}$ electron weights *(added: section 15, 4)* | outside the shield. For light's own line $4.0\times10^{13}$ electron weights (first step) | | |
| the wall itself | not worked out. The sums take it as given | | | only a wall that the vacuum has anyway costs an electron nothing |

**The rate is not the weight.** The pair's rate is $8.5\times10^{-17}$ of what the end costs. A heavy bell can have a low note.

## 7. The ratios that come out, and what went into each

| ratio | comes out as | measured inputs it used | measured | earned? |
|---|---|---|---|---|
| waves near nought for each line, on each face | 1 | none | 1 on the bench: each flux line through a sheet of graphene leaves one such wave for each kind, which shows as half steps in its Hall current. Not seen in our vacuum | yes. It is a count |
| the next rate, one line, in rounds | 1.42, for $\sqrt2$ | none | | yes |
| rate of the pair over the wall's strength | $e^{-x}$, with $x$ the thickness in depths | none | electron: $2.9\times10^{-6}$ of the bias | **no.** The thickness is put in |
| thickness for the electron, in depths | 15.5 (not 12.7: section 15, 3) or 42, by what joins the halves | the electron's weight, and the bias's level or a voxel's size | | no. Read backward from the weight |
| cost of one line's end, in rounds of each face | 0.2651 | none | | yes, as in print |
| the whole over the pair's rate | $1.2\times10^{16}$ | light's speed, a voxel's size, the electron's weight | 1 | **no. This rules it out** |
| spin of a half | nought with one line, a half with two | none | a half | only with two lines |

## 8. Is the pair an electron?

The three tests of the first step:

| | one line | two lines |
|---|---|---|
| E1: a wave stays | yes, one on each face | yes, two on each face |
| E2: two states and no more | no. There is no spin | nearly: left up, left down, right up, right down. That is an electron's list at rest, if two lines make one charge |
| E3: light as a whole, with nothing set closer than 1 in 100 | the rate yes, the whole no: $1.2\times10^{16}$ electron weights | the same, $3.0\times10^{16}$ |

And an electron's halves run at light's speed. These two sit on a shield and stay there.

## 9. The lines, and how they came out

- Frozen (Q1615): "a closed round layer of 6 own lengths round an inner radius of 6, with no line inside, has no wave near nought: its lowest rates are one round of the outer and one of the inner face, to 5 per cent; with one line ending inside there are exactly two near nought, one on each face, and the next lie at the root of 2 of a round, to 5 per cent" **Holds.** With no line the lowest rates are 1.004 rounds of the outer face and 1.015 of the inner one. With one line two waves lie at 0.00248 of the wall's strength, which is $e^{-6}$, and the next at 1.419 and 1.434 rounds, where $\sqrt2=1.414$. *Known from print in its parts.*
- Frozen (Q1616): "that is a count and not a matter of shape: on a cubic net, for 8 shells drawn at random with bumps of up to a fifth of their radius, strengths of the bias off by up to 30 per cent from place to place and lines that leave unevenly, no line gives none, one line two and two lines four, each time below a fifth of the next rate" **Holds,** for all eight. The waves near nought lie at 0.0002 to 0.0006 of the wall's strength, the next ones at 0.082 to 0.111 with one line and 0.106 to 0.136 with two. Without a line the lowest are at 0.053 to 0.078. The largest near rate is 0.0055 of the next.
- Frozen (Q1617): "all that sit on the inner face have one hand and all on the outer face the other, to 1 part in 100, and turning the lines round swaps the two" **Holds.** On the eight lumpy shields at most 0.0015 of a wave sits on the wrong side of the wall's middle. On a round one, turning the line round swaps the hands. *Known from print.*
- Frozen (Q1618): "what joins them is what leaks through the layer: their rate is the bias times e to the minus thickness over own length, to 1 per cent for layers of 4 to 14 own lengths and inner radii of 3 to 100, whatever the radius; the electron's 2.9 parts in a million ask for 12.7 own lengths, 111 dB, and one per cent on the thickness moves the rate by 13 per cent" **Fails in one clause, "whatever the radius".** It holds to 0.13 per cent for all radii and thicknesses if the line's end keeps the two hands apart. I had not said so. If the end turns one hand into the other, the inner wave has a second way, through the middle. That one goes as $e^{-2a}$ with the inner radius $a$ in depths (1.00 and 1.02 times that, for radii of 3 and 6), and it spoils the rule where the radius is under half the thickness. One per cent on the thickness moves the rate by 12 to 14 per cent. The 12.7 holds if the measured bias is what joins the halves. If the wall does, it is 42 (section 3). *(The 12.7 fails as well: section 15, 3.)*
- Frozen (Q1619): "with one line each of the two is single and has no spin, because the half unit in the field between the wave's charge and the line undoes the wave's own; with two lines each face holds a pair with half a unit of spin, so that the four are left up, left down, right up and right down" **Holds,** by a quarter turn on the net. With one line the wave comes back as it was, with two the pair turns 90 degrees apart.
- Frozen (Q1620): "an opening in the layer shorts the two halves: with the line spread evenly their rate is the opening's radius over twice the voxel's, in rounds of a face, to 10 per cent for openings of a thousandth to a tenth of the radius, so for an electron an opening would have to be under 1e-16 of the radius of a voxel 3.5e-29 m across; and if the line leaves by the opening nothing near nought is left at all, the lowest rate is over half a round" **Holds.** The formula is good to 1 per cent up to a tenth of the radius and to 5 at a half. If the line leaves by the opening, the lowest rate is 0.79 to 1.00 rounds, and nothing lies near nought. *(For a wall without thickness: section 15, 7.)*
- Frozen (Q1621): "the rate is not the weight here either: one line that ends inside costs the filled sea of each face 0.265 of a round, two lines 0.673, as in print and by my own sum to 1 per cent; on a voxel 3.5e-29 m across, with light's speed on both faces, that is 1e16 electron weights within a factor of two" **Holds.** 0.2651 and 0.6732 for each face, and $1.2\times10^{16}$ electron weights for one line and both faces.
- Frozen (Q1622): "a line of light's own kind does nothing of this for a wave that carries the electron's charge: it moves the lowest rates by one part in 137 of a round, brings nothing near nought, and it would take 120 to 150 such lines to do so" **Holds.** The shifts are 1.004 and 1.014 times 1/137 of a round, and it takes 137 lines.
- Frozen (Q1623): "without a layer the same line does the opposite of keeping two halves apart: in the one sort of wave that reaches the end a left half only runs in and a right half only runs out, so the end turns all of one into the other" **Holds,** to $10^{-11}$ at 200 random places. *Known from print.*
- Frozen (Q1624): "so the answer to the question that leads the project is: not from the end alone, and with a closed layer yes, but these two are not an electron's: with one line they have no spin, the inner one is shut in and can not run, and the whole is as heavy as a voxel's own level" **Holds.** It has to be said more strongly: neither of the two can leave the shield, not only the inner one.

**Nine hold, one fails in one clause.** Most could hardly have failed. Really open were Q1616, the "whatever the radius" in Q1618, the formula in Q1620 and the range in Q1622.

## 10. Second ways

- The count: along the radius of a round shield, and the whole wave on a cubic net of 28 steps a side, with nothing round about it.
- The leak: along the radius to 0.13 per cent of $e^{-x}$, and on a flat wall in section 5.
- The hole: the two faces joined at a rim, to 1 per cent, and a hole in the wall on the net. There the rates are 0.0026, 0.0103 and 0.0163 for holes of 2, 3 and 4 steps, against 0.0057, 0.0130 and 0.0214 by the formula. So the formula is good to a factor of two and no better for pipes only one or two steps wide.
- The cost of the sea: a soft cut that is let go, 0.2650 and 0.6726. A second sum, 0.2651 and 0.6732. In print 0.265 and 0.673.
- The spin: a quarter turn on the net leaves the wave's matrix as it was to $10^{-15}$. With two lines the two waves of a face turn 90 degrees apart, which is half a unit of spin.

Nobody else has checked any of it.

## 11. Where this could be wrong

- **"Hand" is not yet the weak force's label.** Here it is the side of the spin on a face. That the label sits on one face only is what sections 9HB and 9DL take as a working picture, and it is not shown. *(Settled since: it is not. Section 15, 2.)*
- **The wall is put in as it is.** I did not ask what holds it, or whether a line bends it, thins it or tears it open. A wall that a line can thin would leak more just where the line crosses.
- **The cost of the end** counts one kind of wave on each face. More kinds cost more. Something could pull the other way, but it would have to cancel to 1 part in $10^{16}$.
- **The seas are taken with light's speed.** If the faces' own top speed were lower, the cost would fall with it, but so would an electron's top speed.
- **Two lines** stand here for any two whole turns. Whether one charge can bring two is open. Section 9CC's line is a pair of wires.

## 12. In standard words

Surface states of a three-dimensional insulator with a mass that changes sign, on the two faces of a closed shell with a monopole of $N$ units inside. The index on each closed face is $N$. Zero modes of the two faces have opposite chirality and split by $M e^{-Mw}$. The same pair, one wave at the pole and one at the surface, is known for a topological insulator with a pole in it. In the kept boundary condition at the pole ($\theta$ fixed) there is no third path; with the flipping one the inner mode mixes through the core at $e^{-2Ma}$. Casimir energy of a two-component fermion on a sphere in a monopole background, 0.265 and 0.673 (the monopole operator's dimension at large $N_f$). The angular momentum is $(|N|-1)/2$. An s-wave pair potential anticommutes with the mass and gaps the interface. An odd-parity one commutes with it and leaves Majorana surface states. Fermions of either chirality at different depths of a wall and their exponentially small couplings are the split-fermion picture. Callan and Rubakov for the end without a wall. No $\pi_0$ for the Higgs doublet, so no locked walls.

## 13. What comes next

- **A wall that runs on through all of space.** Voxels joined by pipes of wall, so that both faces are connected and both halves can run. Then the same questions once more: does a line's end on it leave one left and one right wave, do they run, and what does the electron itself still pay? *By head:* the cost of the end falls as the place where the line crosses the wall spreads out. Spread over the electron's own length, the two faces' 0.53 rounds would be half an electron weight. That is my recommendation. *(Both guesses were wrong, the half weight and that one line would hold two halves there: section 15, 5 and 6. Worked since: section 9XB.)*
- **It fits *Grant's* foam.** *By head:* let the cells of a foam be of two kinds, one with the bias one way and one with it the other way. The wall between the two kinds then has no edge and never forks, because three cells that meet along a seam leave it one way in and one way out. And with half of each kind at random, both kinds hang together through all of space. For random cells 15 per cent of a kind is enough for that (*published*). What would make the cells be of two kinds is put in.
- **Two lines for one charge:** whether section 9CC's two wires are the two lines that spin asks for.

## 14. Sources

On this branch: sections 9CC, 9CD, 9DJ to 9DN and 9HB of the living document, questions 46 and 49. Scripts, stored outputs and pictures: `research/2026-12-23_spherical-voxel-working-scripts/shell/`.

Published, looked up on 2026-12-25:

- A pole inside an insulator of this kind, one wave at the pole and one at the surface: <https://arxiv.org/abs/1208.3027>. The wall round the pole and the count: <https://arxiv.org/abs/2304.13954>.
- The cost of the sea, 0.265 and 0.673: <https://arxiv.org/abs/hep-th/0206054>, <https://arxiv.org/abs/1303.6125>, <https://arxiv.org/abs/1309.1160>.
- One half only in, the other only out: <https://arxiv.org/abs/2109.01145>.
- Coats of pairs, plain and wound: <https://arxiv.org/abs/0912.3294>.
- Halves at different depths of a wall: <https://arxiv.org/abs/hep-ph/9903417>.
- No locked walls in the measured bias: <https://arxiv.org/abs/hep-ph/9904229>.
- Shields of cables, solid and braided: <https://ewh.ieee.org/soc/emcs/acstrial/newsletters/winter11/pp_ShieldedCable.pdf>.
- Half steps in graphene: <https://arxiv.org/abs/cond-mat/0509330>, <https://arxiv.org/abs/cond-mat/0509355>. That they count one wave at nought for each flux line is the *standard* reading.
- Random cells of two kinds: <https://arxiv.org/abs/1702.00049>, after Jerauld, Scriven and Davis (1984).

## 15. What an independent check corrects (2026-12-25, 20:31Z by the clock)

The thread that checks this branch reran every script of this step and worked the main points with code of its own, twice. All stored outputs came back to the last digit. **The verdict stands and gets stronger: not an electron.** What was wrong is mostly what I said the numbers are about. I have repeated the points marked with a star by a few lines of my own (`shell/sh_audit.py`, `out/audit.json`). They hold. Points 7, 8, 9 and 11 are the checker's, and I have not repeated them.

| | where | I wrote | what holds |
|---|---|---|---|
| 1* | sections 1 and 4 | each line that ends inside leaves one wave on each face | Only a line that the wave feels as **one whole turn** does. That is a magnetic kind of unit. The line that ends on an electron is felt as 1/137 of a turn, and by Q1622 it leaves none. So it is also wrong that the count on the outer face "is the charge" (section 4) |
| 2* | words, sections 1, 3 and 5 | the two faces have opposite hands, and I let that stand for the left and the right half | A face's hand is the sign of $i\beta(\alpha\cdot n)$, set by the sense of the step. True left and right average to nought on every face, to $10^{-15}$: **each face's wave is half left and half right.** For the two halves that were put in, the answer to "one on each face?" is no. And what sits to one side of the way is the wave's magnet. Its net spin across the way is nought |
| 3* | sections 3 and 7, Q1618 | 12.7 depths, 111 dB, if only the measured bias joins the halves | The two waves overlap all through the wall, so the rate is the bias times $(1+x)e^{-x}$. That asks for **15.5 depths, 135 dB.** The 111 dB stays right as the share that the weight asks for |
| 4* | sections 1 and 6 | the end costs $1.2\times10^{16}$ electron weights | That is the filled seas only. The line's own field holds 137/8, that is 17.1 rounds more: $3.8\times10^{17}$ electron weights on a voxel $3.5\times10^{-29}$ m across |
| 5* | section 13 | spread over the electron's own length, the end would cost half an electron weight | With the line's own field it is 17 electron weights |
| 6* | section 13 | the same count on a wall that runs on for ever | Half of each line's field misses a flat wall. With 0 to 5 lines 0, 0, 0, 1, 1 and 2 waves are held at nought. **One line holds none.** What gives a light wave there is the balance of the two kinds of voxel, and no line (section 9XB) |
| 7 | sections 1 and 3, Q1620 | an opening has to be under $9.1\times10^{-17}$ of the radius; four ports of a tenth join the halves at 0.2 of a round | Both are for a wall without thickness, and such a wall keeps nothing apart. In a wall that does, a hole of 0.7 to 0.8 depths, 0.2 to 0.9 per cent of the radius, lets through one electron weight. Four ports give 0.12, 0.05 and 0.02 of a round for walls of 0.1, 0.3 and 0.5 of the radius |
| 8 | section 3 | a hole of one depth adds 18 per cent | 10 to 13 per cent. The 9 times for two depths is right (8.6) |
| 9 | section 1 | "exactly one on each face" | Stays. But if the line's end is of the kind that keeps the two hands apart, a third wave sits at the end itself, and the leak is $\sqrt3$ times as large |
| 10* | section 5 | 0.16, 0.02 and 0.00029 | 0.182, 0.0244 and 0.00045. The net's own stiffness had lowered them |
| 11 | section 5 | section 9DL's wall as a candidate | There the depth is an extra direction, and each face fills all of space. It is not the wall worked here, and one line on it holds nothing |

**The fixed lines.** Q1618 fails in a second clause, the 12.7. Q1620 holds for a wall without thickness only. It stays at nine that hold and one that fails.

**The pictures** of section 2 were drawn again at 23:02Z: the 12.7 depths are gone, the curve with the 174 GeV as what joins the waves is in with its 15.5 depths, and the faces are no longer named by a hand.

**The first step.** Its note says that a wave at the top of the pass is 95 per cent left half at a tenth of W's weight. That is right (0.9456), but the script gave 0.72 to 0.95 from run to run, because a second wave with the same level sits at the edge of the box. `lineend/le_sector.py` now tells the two apart.
