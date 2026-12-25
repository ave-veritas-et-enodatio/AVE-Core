# Which three-phase tools fit: Clarke's zero, alpha and beta, the inverter's eight switch states, fast flicker, and wye against delta for three quarks? Definitions and tests

**Date:** 2026-12-25, 19:57Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Five lines, Q1525 to Q1529, added to the eleven of the test note on a quark's odd side (`d328863`). **Q1525, Q1526 and Q1527 I have by head. The counts of directions in Q1529 I tried in a throwaway check minutes before writing this, so they are no forecasts; there two couplers gave 3 where I had expected 8. The risk is in the numbers for the foam and for the sheet in Q1528.** Paper only: tables, small matrices, shortest ways through a foam at rest, one least-cost sheet. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* three phases on walls and seams. *Where:* each line says it. *How fast:* at rest, but for the flicker of Q1529. *How strong:* both ends of the scale. *Depends on our net:* no.
**Inputs, named as Grant's ruling asks.** *Measured:* the three pushes' strengths at the weight of the Z, for Q1527 alone. All other lines give ratios and need no measured number.
**Put in by hand:** foam (*Grant's* lean), three phases and two labels, whole units on seams, and that a voxel cannot tell its phases apart.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script.

---

## 1. Whose question

*Grant*, project chat, typed 2026-12-25. 19:46Z: "are light and color two view of the same thing, just diluted over different amounts of voxels? i.e. quarks are confined within a proton". 19:49Z: "sqrt(3)*Vphase = peak to peak right? What power systems tools should we review and see if they apply here?" 19:51Z: "perfect, and this goes back to my FoC BLDC motor driver circuit work. The different transformations are useful for calculating where the position of the rotor will be compared to the stator, derived from back emf. If the control/sensing loop is faster than the rotation, you can also stay effectively in sync. I visualize this as creating a time averaged magnetic gear".

*The coordinator's* picks, not *Grant's*: Clarke's transform, wye against delta for three quarks, and whether fast flicker among a seam's three sides can average into a smooth turn of color. How to work them is my choice, and *Grant* can redirect it.

## 2. Words

- **Clarke's three parts** of three phases a, b, c: *zero*, all three in step; *alpha* and *beta*, the two ways in which they can differ. *In circuit words* zero is the common mode, and alpha and beta are what a motor feels.
- **Phase to phase** is the difference of two phases. At 120 degrees it is √3 times one phase. (Peak to peak is something else, twice the peak of one phase.)
- **Switch state:** each of three phases is tied to the upper or to the lower rail, so there are eight.
- **Wye and delta** for three loads: three lines that meet in a joint, or a line along each side of the triangle.
- **Swap held on for a moment, coupler.** A swap done in full trades two sides. Held on for a moment, with the phase kept, it passes a little of each into the other. A *coupler* does so for two sides while the third stands by. Neither is a switch thrown by chance.
- **Flicker by chance** averages what comes out. **Flicker that keeps phase** adds up small turns, one after another.

## 3. The lines, fixed before any script

- Q1525 (*one wall*): "Clarke's zero is light's part and alpha and beta are two of color's eight waves, the two that turn no side into another. A quark's three colors are three phasors of equal length in the alpha-beta plane, 120 degrees apart. The six other waves carry the six phase-to-phase differences, √3 as long. Close in, alpha and beta give one quarter of a quark's pull on its opposite and the six give three quarters. Two of three quarks pull each other half as hard, since the cosine of 120 degrees is −1/2"
- Q1526 (*one voxel*): "the eight switch states of a three-phase inverter are the eight ways to load three phases. The common-mode voltage takes 0, 1/3, 2/3 and 1 of the supply, and those are the charges of a neutrino, an anti-down, an up and a positron. Two of the eight show nothing on alpha and beta, all off and all on. They are the neutrino and the positron, or the electron with the rails exchanged. So an electron is a switch state that a motor cannot feel"
- Q1527 (*one wall*): "a wall that cannot tell its phases apart has two numbers, self plus twice mutual for zero, self less mutual for alpha, beta and the six. With five alike places and nothing mutual, color would arrive at the Z with a strength of 0.066 to 0.075 in place of 0.118. A mutual part of 5 to 7 per cent of the self part, between the three sides alone, mends it. That is a dial and no evidence"
- Q1528 (*one wall's rule, and what it makes of the bulk*): "between plain walls wye or delta has no answer, since every delta of plain parts has a wye that does the same, and three loads cost the sum over pairs, each half that of a quark and its opposite. Whole lines through shut walls choose the wye, since a side of the delta would have to carry half a line. At equal sides the wye is 1.155 times half the delta's length, and in no triangle more. On the uneven foam, along the shortest ways at a side of 12 voxels, 1.08 to 1.16. Lines that may thin out at will make neither but a sheet, for 1.3 to 1.5 sides, less than either"
- Q1529 (*one seam*): "flicker by chance among the six orders of three phases leaves the part in step whole and shrinks alpha and beta; with all six alike nothing of them is left, and no such average is a turn unless it is one order alone. Flicker that keeps phase adds up to smooth turns. Swaps held on for moments reach 3 of the 8 directions, since a swap never touches the part in step; with one side's phase free to run ahead, all 8. Couplers between all three pairs of sides reach all 8 by themselves, between two pairs only 3. A finite list of switch states will not do at the voxel: past orders and phases it has at most 1,080 members, and those freeze at a stiffness of 0.66, where 2.9 is needed (published numbers)"

## 4. How each is worked

- **Q1525, by head.** Clarke's axes are the two diagonal ones among the eight. The phasor of one phase, less a third of the sum, has the length squared 2/3, a difference of two phases has 2, and 2 : 2/3 = 3. Of the 4/3 that a quark and its opposite pull with, the diagonal ones give 1/3. *Standard.*
- **Q1526:** a table of eight rows. The charges of one family as three things that are each there or not are *known* (Harari and Shupe, 1979).
- **Q1527:** the three strengths run from the Z to the voxel, to second order, and back. *Standard*, and that five alike places miss the measured strength is an old failure.
- **Q1528:** the lengths by plane geometry. On the foam: the shortest way through walls from each of three voxels to every other, and the voxel where the sum is least. The sheet: least $\int|D|$ for a flow $D$ with three loads at 120 degrees in the alpha-beta plane; by head it cannot cost less than √(3/2) = 1.22 sides. *Published calculations for quarks at rest* are looked up beside it.
- **Q1529:** all that comes from doing small turns one after another (the closure under commutators), and averages of the six orders. *Published:* the largest such finite list and where it freezes (arXiv 1906.11213, 3.935/6).

## 5. What would count against, and against what

- If a delta came out cheapest for whole lines on the foam, the coordinator's wye would be wrong for voxels.
- If fast swaps with phase reached all eight directions, no phase would have to run ahead, and foam's swaps would be enough.
- **Nothing here can speak for voxels against known physics.** The lines translate it into three-phase words. New would be only where foam gives the three.

**Energy, after Grant's standing rule.** A wye stores 0.9 GeV for each femtometer of line, like a quark and its opposite, and gives it back as whole particles when it breaks. An inverter takes the power for its smooth vector from the supply. A seam has no supply, so only flicker that keeps phase and costs nothing on the average is allowed.

**Nothing here is a ruling.**
