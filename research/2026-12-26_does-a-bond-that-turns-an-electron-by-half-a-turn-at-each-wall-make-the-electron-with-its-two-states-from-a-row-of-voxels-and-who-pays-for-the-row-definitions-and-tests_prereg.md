# Does a bond that turns an electron by half a turn at each wall make the electron, with its two states from a row of voxels, and who pays for the row? Definitions and tests

**Date:** 2026-12-26, 04:50Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine* and un-audited. Eight lines, Q2079 to Q2086. **None is worked by script at this commit;** section 4 says what I have by hand. Paper only: lowest states of rows, levels of tables of numbers. No engine, nothing followed in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the end of a line of the second kind (section 9CM of the living document), and the row of voxels along that line. *Where:* a contact is local; the half unit belongs to the end of a row and fades over some six voxels; whether an end is light is a matter of the whole net. *How fast:* at rest, and waves up to a step. *How strong:* whole units; steps and pairs of any strength. *Depends on our net:* that a line can go round a seam does (rings of three voxels); the half unit does not.
**Inputs, named as Grant's ruling asks.** Planck's constant. The electron's weight, a measured number since 04:27Z.
**Put in by hand:** one whole unit of turning on each voxel along a line; what a contact holds and how firmly; how a voxel gets its unit; exclusion, where it is said.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *By hand*: worked on paper before this commit. *By head*: an estimate.

## 1. What was asked

*Grant*, 18:39Z on the 25th: "what if the bonds are fixed orientation/phase, and they remember the twist, but converge with 2 full rotations?" One reading of it, a wall that swaps two wires, is out (section 9PI). This is the other one: **a wall that turns the electron itself by half a turn.** Two walls make one whole turn and four make two.

*Grant*, 04:27Z on the 26th: "Ok, so if weight is a proposed measurement, what's next". The coordinator told *Grant* what this step has to pass:

1. the half unit travels with the electron,
2. one light electron comes out, with a matching positron,
3. two electrons can't share a place,

and that the energy for lining up the rows, and who pays it, is part of the test. It also asks me to say whether the whole unit in each voxel is the only thing put in. *The pick is the coordinator's,* and *Grant* can redirect it.

## 2. Words, defined

- **Row:** the voxels along one line, each with one whole unit of turning. It ends in half a unit (section 9CB).
- **Contact:** what holds two neighbors of a row at their wall. It resists *sliding* (across the line $n$ from middle to middle), *twisting* (about $n$) and *rolling*. *Even:* twisting is resisted as firmly as sliding. It *rolls* if rolling is resisted less than sliding; otherwise the two voxels are *grown together*.
- **Flat wall:** a wall glued evenly over its whole area. With area $A$, $a^2=A/\pi$ and $r$ half the way from middle to middle, sliding, twisting and rolling are resisted as $Ar^2$, $Aa^2/2$ and $Aa^2/4$. *By hand:* it rolls, since $a<2r$, and it is far from even: $a^2/2r^2$ is 0.28 for the large walls of Kelvin's foam and 0.08 for the small ones.
- **How a voxel gets its unit** when a line reaches it. *From the wall:* the wall gives it, straight across, like an arrow. *Handed on:* it follows the turning of the voxel before.
- **Step:** the end moves on by one voxel. **Pair:** an end and an opposite end, made on the two sides of one wall. Both can be *plain* or *half-turned*, $i\,\sigma\cdot n$ or $\sigma\cdot n$.
- **Round a seam:** three voxels meet at a seam. A line from one to the second can cross their wall or go round through the third.
- **Price** of an end, **strength** of a step and of a pair, all in steps. An end is *light* if its lowest level at rest can be brought to nought by the price alone.
- **Pays:** what gives the energy back.

## 3. What is known already

- *On this branch.* The half unit at the end of a row, on any shape of row if contacts are nearly even; how it is handed on (section 9CB). A light electron on foam without order from plain steps and half-turned pairs, both put in there (section 9UB, in other words: *tie* and *plain hop*). A line that every electron, neutrino and quark ends, counted odd or even (section 9CM).
- *Found this morning by the thread "Document the key vacuum framings", on its own and while I was writing this* (04:41Z, `/mnt/project-files/key-framings/end-of-a-row/`): of the four cases only plain steps with half-turned pairs leave one light electron at rest on Kelvin's foam; rolling contacts with units from the wall give just that, in 72 of 72 small rows; without exclusion the vacuum runs away before the end is light; and a W ends one of light's lines but has a whole unit, so the row can not run along light's own line. **So the row has to run along the second line.**
- *Published.* Vacua in which charges have such a half unit and exclude, and others in which they have it and do not (Wang and Senthil). That a positive energy asks for exclusion where spin is a half (Pauli 1940). How to read from three moves whether ends exclude (Levin and Wen).

## 4. By hand, before the lines were fixed

- **A mirror decides where the half turn may sit.** A mirror that contains $n$ turns $\sigma\cdot n$ over and leaves 1 as it is. A contact has no hand, so a step or a pair is wholly plain or wholly half-turned. Which it is hangs on two yes-or-no choices:

| | unit from the wall | unit handed on |
|---|---|---|
| **contacts roll** | step plain, pair half-turned | step half-turned, pair half-turned |
| **grown together** | step half-turned, pair plain | step plain, pair plain |

- **On foam the step has to be plain.** Going round a seam adds one voxel and one contact to a row. All three directions lie in one plane. In the mirror of that plane the row with one contact more reads the same if the step is plain, and turned over if it is half-turned. So in the second case a line can not move across a seam. It is stuck there, or the foam has to have a hand, which is ruled out (section 9CR).
- **So one choice is left on foam: do the contacts roll or are they grown together?** If they roll, electron and positron are odd together in a mirror, as is measured. If they are grown together they are even, and nothing light is left at rest.
- **Exclusion.** If the wall gives the units, all moves of lines commute with one another. By Levin and Wen's test the ends then do not exclude. For a voxel that can hold no more than one unit in all the moves do not commute, and the test at one voxel gives no clean answer.
- **Pay.** A contact that only stores (as a flywheel or a coil) can lower what a row costs, but never below nought. If contacts lower the energy like magnets that point opposite ways, by $J$, a row in good order gives $1.4015\,J$ a voxel (*standard*) and pays for itself from $J=0.71$ of a unit's price.

## 5. The lines, fixed before any is worked by script

- Q2079: "uneven walls: with even contacts whose strength goes as each wall's area times r squared, at least eight of ten endless rows, each a random path of eight walls through a foam without order, repeated, have half a unit at an end"
- Q2080: "flat walls: with flat walls at most three of ten such rows through Kelvin's foam, and at most three of ten through foams without order, have half a unit at an end"
- Q2081: "round a seam: with even contacts, on 100 rows through foams without order, a move round a seam keeps at least 0.2 of its bare probability where the step is plain, and at most 0.05 where the step is half-turned; where all directions of the row lie in the seam's plane it keeps less than 1e-20 in the second case"
- Q2082: "one light electron without order: with plain steps and half-turned pairs of equal strength, on each of ten foams of 16 voxels there is one price at which four levels at rest (electron and positron, two states each) come below 0.05 steps, and the next level lies at least 1 step higher, both with all walls alike and with strengths by area"
- Q2083: "not in the other three cases: there no level at rest comes below 0.5 steps on those foams at any price from 1 to 30 steps"
- Q2084: "no light electron without exclusion: for ends that do not exclude, with half-turned pairs as strong as the steps, the vacuum holds only from a price at least 1.5 steps above the one at which the electron would be light, on Kelvin's foam and on each of the ten foams"
- Q2085: "a swap: three moves in two orders give the same state with a plus, to 1e-12, whether the two halves are alike or opposite, where two units on one voxel add up; where they cancel, the two orders disagree in sign for alike halves and agree for opposite ones"
- Q2086: "where two rows meet: on a cross of two rows with one voxel in the middle, contacts of the magnet kind make that voxel take both units, adding up, at every J at which a row pays for itself; and contacts that only store, which never pay, make the two units cancel at every strength from 0.1 to 30"

**What each outcome would show.** Q2079 failing: the half unit asks for walls that are nearly alike, and a foam without order has none. Q2080 failing, on the good side: a plain wall would do, and nothing has to be asked of it. Q2081 failing in its second part: a half-turned step could live on foam after all. Q2082 failing: the disorder spoils the count. Q2084 failing: exclusion would not be needed for a light electron. Q2086 failing in its first part: contacts that pay for the row could bring exclusion with them, the best news possible.
*Could hardly fail:* Q2083 and Q2085. *Open to me:* Q2079, Q2080, the second part of Q2081, and Q2086.

## 6. What it can not show

Why a voxel on a line should carry a unit. What the row does where a voxel has many lines at once, as it must if lines come and go freely. Foams that move. That there are voxels. Why the weight is what it is.

## 7. Sources

- `research/2026-12-24_a-row-of-touching-voxels-that-turn-in-whole-units-has-half-a-unit-at-its-end-because-each-shares-its-unit-with-two-neighbors-and-voxels-that-roll-tie-it-to-motion-but-exclusion-does-not-come-with-it_result.md`: "A contact with no left or right hand can only do the one or the other."
- Sections 9CB, 9CL, 9CM, 9CR, 9PI and 9UB of `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`.
- Wang and Senthil, [arXiv 1505.03520](https://arxiv.org/abs/1505.03520), the table of families: E boson with $T^2=-1$, and E fermion with $T^2=-1$ (*as summarized to me by a page reader*).
- Pauli, [Phys. Rev. 58, 716 (1940)](https://ui.adsabs.harvard.edu/abs/1940PhRv...58..716P/abstract): "the necessity of Fermi-Dirac statistics for particles with arbitrary half-integral spin" from "the energy must be positive" (*from its abstract*).
- Levin and Wen, [cond-mat/0302460](https://arxiv.org/abs/cond-mat/0302460), equation 4 (*as summarized to me*).
- $1.4015\,J$: White and Huse 1993, as cited in the note on rows above.

## 8. Added 05:21Z, before any of it is worked by script: a slip in section 4, and three more lines

Going over section 4 again I found two things by hand.

**The slip.** I said that a half-turned step leaves a line stuck at a seam and that a plain one does not. The first half of that is true for one more voxel, and so is the opposite of the second. Take a seam whose third voxel lies evenly between the two others, and turn the row over by half a turn about the line through that third voxel. The row with one voxel more changes sign against the row without it, *whatever the step is*: three whole units that add up to nought change sign when two of them trade places, two units do not. So **a row that does not know which way it runs can not take in one voxel more at such a seam, in any of the four cases.** It can take in two, or trade one voxel for another. So seams do not decide where the half turn may sit. Only the count of light electrons does (Q2082, Q2083). Q2081 stays as fixed, but it shows less than I said: it puts the new voxel's arrow *along the row*, and a row without a direction has no such arrow.

**What I had left out: which way the wall's arrow points.** *The same for both:* a wall hands its arrow into the new voxel for an electron and for a positron alike. *Turned round with the charge:* into it for the one and out of it for the other, as an electric field does. Make a pair at one wall of a ring of three and close the ring through the third voxel, once by the electron's step and once by the positron's. In the table of Q2082, which has a light electron with a matching positron, the two ways have the same sign. With the same arrow for both they have opposite signs, by the same half turn as above. So **the matching positron asks for an arrow that turns round with the charge.**

- Q2087: "which way the arrow points: at 100 seams of foams without order, with even contacts that roll, the electron's way and the positron's way of closing the ring of three leave its lowest state with opposite signs if the arrow is the same for both, and with the same sign if it turns round with the charge, wherever both angles at the pair are under 80 degrees"
- Q2088: "no match without it: with the same arrow for both, at the price where the electron is light on each of the ten foams, two levels at rest and not four lie under 0.05 steps, and the next one that has all voxels in step lies at least 20 steps higher"
- Q2089: "turning a row over: at seams with two equal sides and arms that are each other's image, the lowest states of the row with and without the third voxel have opposite signs under half a turn about the line through it, in all of 40 cases: rolling and grown together, evenness 1 and 0.9, ten shapes of the arms"

*Could hardly fail,* if the hand work is right: all three. They are there to catch me if it is not.

## 9. Added 05:58Z, before any of it is worked by me: the half unit and exclusion may need each other on a foam, and four more lines

**Found by the second reader,** the thread "Find where spin and exclusion originate" (05:49Z), and gone over by me by hand. It changes what sections 4 and 8 say about the positron and about exclusion.

**The model.** One move per wall, the same for every end. It takes a line on or off the wall. If that line is the first to reach a voxel, the wall hands the voxel one whole unit with the arrow straight across, out of the wall; if it is the last to leave, the unit goes back the same way. *Plain rule:* as it stands. *Port rule* (section 9CL): with an extra minus for each line on the lower-numbered ports of the two voxels, so that two moves over walls which share a voxel trade places with a minus. That is exclusion, read from the lines and from nothing else.

**Six orders.** The three walls of a ring of three can take their lines in six orders. Each leaves arrows on the three voxels, and their shares in the ring's lowest state are plus or minus the cosines of the three angles, plus for even orders and minus for odd ones. So with the plain rule the six add up to nought. The port rule gives each order that same sign once more, and all six add up. For any ring (*by hand, mine*): the share of an order is $-(-1)^L\,n_{\rm first}\cdot n_{\rm last}$ with $L$ the steps taken at the left end; trading first and last wall turns the sign over on every ring with an odd number of voxels.

**A row read from its other end** (*by hand, mine*). A row of $N$ voxels has $N$ units and $N-1$ contacts. Read backward it changes by $-(-1)^{N-1}$ through the units and by $(-1)^{N-2}$ through the port rule. Each by itself changes with every voxel more. Together they give plus for every length. *[Corrected 06:15Z, checked by numbers for two to seven voxels: the units give $(-1)^{N-1}$, and together they give minus for every length. What matters stays: with both the sign is the same for every length.]* *So with half a unit and exclusion both, a row need not know which way it runs. With only one of the two it must, wherever a net has rings with an odd number of voxels.* A foam has them, three voxels round every seam. Cubes, diamond and srs have none.

**What that does to section 8.** The arrow that turns round with the charge is one cure, for rows from a positron to an electron. For a row between two electrons it does not work. The port rule cures all rows, with the same arrow for every end. *And a slip in my words:* the walls treat both ends alike, so a lone positron can not be heavier than a lone electron. What stands 28 steps up in Q2088 is the partner that a light electron is made with in a pair.

- Q2090: "six orders: at 100 triangles of foams without order with all angles under 90 degrees, contacts alike and the three units worked in full, the shares that the six orders leave in the ring's lowest state add up to less than 1e-9 of the sum of their sizes with the plain rule, and all have one sign with the port rule"
- Q2091: "three voxels round a seam in full, lines and units, ten triangles, an end's price and a unit's price both 1, moves of 0.1, 0.3 and 1: with units and contacts of 0.7135, 1 and 1.5 the lowest level with the port rule lies under that with the plain rule in all 90 cases; without units it lies above it in all 30"
- Q2092: "four voxels at a corner, any sign for a move that may depend on the lines at the other ports of its two voxels: at prices 1, contacts of 1 and moves of 0.5, on the even corner and three uneven ones, the lowest level found from 200 random starts is that of the port rule, to 1e-6, and lies under that of the plain rule"
- Q2093: "five voxels, the three round a seam and one at each of its ends, taken from three foams without order: at the same strengths the port rule lies under the plain rule"

*Could hardly fail,* if the hand work is right: Q2090. *Open to me:* Q2091 (with weak contacts it should fail, since then the arrows alone count and they favor the plain rule), Q2092 and Q2093. If Q2092 holds, a vacuum of such rows would save energy by exclusion. That would go against what section 9CM found for lines without units.

## 10. Added 06:15Z: my small pieces of foam had all their walls on one side, and four more lines, fixed before any of them is worked

**What came of the lines in section 9** (worked between 05:58Z and 06:01Z). Q2090 fails in its first half by the letter: on uneven triangles the plain rule leaves up to 1.6 in 100 and not nought. Q2091, Q2092 and Q2093 fail: on three, four and five voxels cut out of a foam the port rule mostly lies *higher* than the plain one.

**Why, by hand** (mine, and found by the second reader as well). The rule first enters through a loop of four moves over two walls that share a voxel: line on wall $i$, on wall $j$, off $i$, off $j$. The voxel's unit was handed over by the wall that came first and is taken back by the other. So the loop carries the factor $\nu_i\cdot\nu_j$, with $\nu$ the outward normals of the voxel. Walls close together favor the plain rule, walls across from each other favor exclusion. In my small pieces every voxel had its three or four walls all on one side. A whole voxel has walls all round, and for any closed body the outward normals weighted by area add up to nought. Then the sum over all pairs is minus half the sum of the squares: **on whole voxels the loops favor exclusion.** The second reader has run this on single voxels with four, five and six walls all round (06:09Z): exclusion lies lower every time if ends are dear.

**On a whole foam, with rows that cost nothing** (*by hand, mine*). Then a closed ring costs nothing either, and what is left are ends that move freely.

- *Exclusion and the units:* each closed ring has a sign, plus or minus, that the vacuum can settle. The electron can be light if all are plus (this is the table of Q2082).
- *The units without exclusion:* the electron's way and the positron's way round a seam have opposite signs. So each seam carries a quarter turn, to the left or to the right, which the vacuum can settle as well. In numbers: every wall gets a head and a tail, a step along it counts $i$ and one against it $-i$.
- At the third power of the moves a pair is made, one end goes round a seam and the pair closes. With exclusion this lowers the level if the ring's sign is plus. Without exclusion the two ways round cancel.

- Q2094: "whole foams, weak moves: the loops of two walls at a voxel, worked with units and contacts in full (contacts of 0, 0.35, 0.7135 and 1 of a unit's price, an end's price three times a unit's), give the port rule the lower level in the sum over all voxels on Kelvin's foam and on each of twenty foams without order, with walls alike and with strengths by area; with the strength squared going as the area and no contacts they do so at every single voxel"
- Q2095: "ends free on a whole foam: at the price where the electron is light, the vacuum with exclusion and all ring signs plus lies lower than the lowest vacuum without exclusion found from 20 random patterns of heads and tails, by at least 0.03 steps a voxel, on Kelvin's foam and on each of ten foams without order, with walls alike and with strengths by area"
- Q2096: "ring signs: at that price, on the same foams, the vacuum in which all ring signs are plus lies lower than every one found from 20 random patterns by turning the signs of single walls until nothing is gained"
- Q2097: "not the lowest of all rules where lines cost something: on the same foams a rule that gives every two walls of a voxel a sign of their own lies lower still at the fourth power of the moves, at least three times as far below the level without any loops as the port rule"

*Could hardly fail,* if the hand work is right: Q2094 without contacts, and Q2097. *Open to me:* Q2095 on foams without order (the second reader has 0.09 steps a voxel on Kelvin's) and Q2096. If Q2095 and Q2096 hold, a vacuum of such rows that can settle its signs settles on exclusion, and on the pattern in which one electron is light. *They would not show* what in the medium carries such a sign, nor that rows and rings can all cost nothing at once.
