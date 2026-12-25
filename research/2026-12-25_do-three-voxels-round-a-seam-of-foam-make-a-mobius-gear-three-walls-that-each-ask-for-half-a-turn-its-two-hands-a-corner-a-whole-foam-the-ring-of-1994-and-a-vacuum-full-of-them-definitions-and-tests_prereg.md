# Do three voxels round a seam of foam make a Möbius gear? Three walls that each ask for half a turn, the two hands of a seam, a corner, a whole foam, the three-crystal ring of 1994, and a vacuum full of them. Definitions and tests

**Date:** 2026-12-25, 20:29Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Seventeen lines, Q2100 to Q2116. **None is worked by a script at this commit;** section 6 says which I have by head, and that is more than half. Paper only: rest states of foams that stand still, exact levels of three and four voxels, sums and arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the phase that each voxel holds as a whole, and what is left over when three walls round a seam each ask their two voxels to be half a turn apart. *Where:* one seam, one corner, then the whole foam; what light and charges see is bulk. *How fast:* at rest, and the pace at which a seam changes its hand. *How strong:* phases that differ by a third or half of a turn are **large signal.** *Depends on our net:* no. Every line names its foam.
**Inputs, named as Grant's ruling asks.** **Planck's constant and the electron's charge,** which make charges whole and tie a voltage to the pace of a phase; light's speed; 1/137. The spacing $3.5\times10^{-29}$ m only where a number needs a scale. Another step of today has left it open wherever an electron hops (question 211). The electron's weight in Q2113. Measured things: section 9.
**Put in by hand:** **that a wall asks for half a turn.** Nothing here says why it should, but for Q2115, which tries one way. Voxels that fill space as foam (*Grant's* lean), each at one potential and so with one phase (*Grant's* picture, section 9YB). How strongly a wall holds goes by its area over its gap, as in section 9YB (question 210, *Grant* has not answered it). No losses.
**Working assumption** (*Grant*, 2026-12-25: no voxel has a state of its own, only the whole vacuum has one). A rest state is a pattern that the whole foam shares, and there the assumption is kept. The exact levels of three voxels (Q2103, Q2104, Q2110) treat a seam as if it were alone, and go against it. They are read for orders of size only.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Identity*, *arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*, project chat, typed 2026-12-25, 20:01Z: "let's check, and for the foam to hop, that's the magnetic gearing? If the wall is where three voxels join, and each voxel has a different phase, then we could get a mobius strip like emergent gear?" *Grant's* "wall" is what this branch calls a seam.
*Grant*, 20:07Z: "let's step back and evaluate this rotor idea. We are still dealing with a hypothetical metamaterial. What's a logical thing to consider, that would be excluded due to losses in our EE domain?"

**How the question is cut up is the project coordinator's pick, and not Grant's:** (1) does a seam whose walls each ask for half a turn act as a Möbius strip, and try to break it; (2) do its two hands have anything to do with the electron's two halves; (3) is there a reason for a seam to hop; (4) does a voxel's facing act as a ball rotor; and, for *Grant's* second message, compare the seam with the three-crystal ring of 1994, whose current runs with no drive, ask where the energy goes in a medium without loss, and what a vacuum full of such seams would do to light and to charges.

**Not worked again here.** That phases which hold still from voxel to voxel mirror light, if they are electric charge's (section 9YB). How many of color's eight turns the hops round a seam can make (section 9GP). Rotors in motion are another step's. A quick first look at one seam, one corner and a random foam was taken an hour ago by another step of this project; it asked to have it done again another way. I use code of my own, and I say where we differ.

## 2. Words

- **Wall:** where two voxels meet. **Seam:** the line where three walls meet, and so three voxels. **Corner:** where four seams meet, and so four voxels, each touching the three others.
- **A wall that asks for half a turn:** its energy is $+J\cos(\varphi_1-\varphi_2)$. It is lowest, $-J$, when the two phases are opposite. $J$ is the wall's **coupling.** The **wish** of a foam is the sum of all its couplings: what it would gain if every wall had its way.
- **Hand of a seam:** the three phases round it, taken by the short way from each voxel to the next, add up to nought or to one whole turn one way or the other. If they add up to a whole turn the seam **has a hand,** and that way round is it. A seam without one is **flat.** For three alike steps the hand's **size** $\kappa=\frac{2}{3\sqrt3}\sum\sin$ is $+1$ or $-1$.
- **Three-phase:** all three steps within 15 degrees of 120.
- **The lock's edge:** where phases that are loose, with light free, change places with phases that hold still, with light mirrored (section 9YB). For walls that ask for half a turn the couplings of all walls of a voxel together are then 2.3 to 3.4 times those for plain walls.
- **The ring of 1994:** three crystals of a copper-oxide superconductor that meet at a point, with a ring cut round it so that it crosses all three joints (Tsuei, Kirtley and others). Its walls ask for an odd number of half turns in all because of how the crystals face: their pairs have four lobes, plus and minus.
- **Quantum of flux:** $h/2e$ in the ring, where pairs run; $h/e$ in a voxel's seam, where single charges are assumed.
- **Facing:** a direction, or a whole set of three axes, that a voxel holds apart from its place.

## 3. What would count as what

| Answer | if |
|---|---|
| **One seam by itself is a Möbius strip with two hands** | Q2100 and Q2101 hold |
| **The lab has built it** | Q2102 holds: one rule for both. It also says how far apart they are |
| **It survives in a whole foam** | Q2107 fails upward: three-phase seams clearly more common than chance makes them. If Q2105 to Q2107 hold, it does not survive as a pattern |
| **For the foam to hop is a gear that turns** | Q2104 fails. If it holds, a seam rocks and does not turn |
| **Measurements allow a vacuum full of them** | Q2109 and Q2110 say in which form |
| **The two hands are the electron's two halves** | Q2111 fails |
| **There is another twist that does belong to the electron** | Q2112 holds |
| **A voxel's facing is a ball rotor** | Q2114 fails |
| **The half turn can come from facings** | Q2115 says at what price |

## 4. The lines, fixed before any script

**One seam**

- Q2100: "three alike walls that each ask for half a turn leave a seam two rest states and no third: its voxels a third of a turn apart, in one hand or the other, with half of the wish kept as strain; a wave handed on through the three walls comes back turned over after one round and as it was after two"
- Q2101: "a hand is there if and only if the weakest wall's own coil is smaller than the coils of the two others and of the loop, all in a row; so three walls that are nearly alike need no size at all, and a loop with one wall needs 2 pi L I over one flux quantum"
- Q2102: "the ring of 1994 and a seam of foam obey this one rule at opposite ends: at 100 pH and 1.8 mA the ring holds more than 0.49 of its flux quantum and its walls rest within 1 degree of what they ask for, so its crystals are not a third of a turn apart; a seam at the lock's edge holds less than 1 part in 10,000 of a flux quantum and its walls stay 60 degrees off"
- Q2103: "where light runs free a seam has no hand that lasts: at the lock's edge the mean square of its size is 0.25 to 0.40, where phases at random give 0.222 and a settled hand gives 1, and it turns over more than 1e34 times a second at 3.5e-29 m; to keep a hand for one second by itself its walls would have to hold 3,000 to 60,000 times as strongly as at that edge"
- Q2104: "the turning over keeps its phase, costs nothing and goes both ways alike, so a seam rocks and does not turn; if the charges on it add up to a multiple of three the two hands split into an even and an odd level, and with one or two more the three ways over cancel and both hands stay at one level, to 1e-9 of the coupling; one wall that differs by a share x parts them again, by a half to one times x times the coupling"

**A corner, and a whole foam**

- Q2105: "at every corner none or two of the four seams have a hand, never one, three or four, and on the two it runs in and out; so a hand never ends, it runs on along seams in closed lines"
- Q2106: "Kelvin's foam has no hand at all: its phases make a checkerboard, nought and half a turn, and its walls get 0.60 of their wish; for anything else its hexagons would have to hold less than one and a half times as strongly as its squares, and by area over gap they hold three times as strongly"
- Q2107: "in foams without order 20 to 45 in 100 of the seams have a hand in the lowest states found, as many of one as of the other within a tenth; but under 4 in 100 are three-phase, where phases at random give 1.04; the walls get 0.45 to 0.65 of their wish"
- Q2108: "it is the foam that strains and not the kind of pointer: letting a voxel point on a ball instead of a circle lowers the foam's level by less than a tenth, and allowing it only a sign raises it by less than a tenth"

**A vacuum full of them**

- Q2109: "if hands stood still while light ran free, the ring currents of a foam without order would give a mean magnetic field of 1 to 50 microtesla over a ball of 1 m and 1e9 to 5e10 T over one the size of an atom, different at every place; an electron would be thrown off its way within 1e-17 m, and real ones hold theirs for 1e14 m and more, so the currents would have to be at least 1e15 times weaker"
- Q2110: "hands that flicker are allowed and do not show: to a slow magnetic field the loops round the seams answer with a constant that changes light's own coil by less than 1 part in 10,000 at the lock's edge, and with walls that ask for half a turn it pulls flux in, where plain walls push it out"

**The electron's two halves**

- Q2111: "a seam's hand stays the same if everything is mirrored through a point and turns over if time runs backward; the electron's two halves change places in that mirror and stay when time runs backward; so the two hands are not the two halves"
- Q2112: "every wall that a half of the electron crosses turns it half a turn about the wall's own line, one half clockwise and the other counter-clockwise; round any seam of any foam three walls leave exactly half a turn, about a line at right angles to the seam, two rounds count minus and four bring it home; on Kelvin's foam one sense gives long waves whose spin runs along their way and the other sense against it, both at one speed"
- Q2113: "three regions in which the electron's bias has phases a third of a turn apart hold exactly one trapped wave at the line where they meet, which runs one way only, and the hand says which; without a hand none is held at the line; the wave is as wide as hbar c over the bias, 386 fm for the electron, so the regions can not be single voxels"

**A voxel's facing**

- Q2114: "a voxel of foam has no facing of its own; given one, with walls that roll and do not slip, three voxels round a seam can turn in three ways, one of them alike for all three, like a smoke ring, in either direction; but four round a corner can not turn at all, and so no voxel of any foam"
- Q2115: "facings with four lobes, as in the crystals of 1994, can supply the half turn: held at random they leave one at 48 to 52 in 100 of the seams; but three voxels whose facings are free get rid of it and lie lower for it, and whole foams let go end up facing alike, 0.9 or more on a scale where 1 is alike and 0 is random, with a half turn left at under 5 in 100 of the seams"

**Energy**

- Q2116: "a seam that takes a hand sets free half of one wall's coupling; the ring of 1994 some 7 eV, of which less than 1 part in 100 stays in its field and the rest goes off as heat; without loss a seam can not settle, light is its only drain, and that takes at least 100,000 swings"

## 5. How each is worked

- **Foams.** Kelvin's; Weaire and Phelan's; ten boxes of 200 voxels without order, five as thrown and five evened out by moving each point three times to the middle of its own voxel. Flat walls. Walls, seams and corners are read off the geometry.
- **Q2100, Q2101:** the energy of three phases, and of three walls with a coil, by search from many starts, against the closed formula $E=-\frac12\left(J_1J_2/J_3+J_2J_3/J_1+J_3J_1/J_2\right)$.
- **Q2102:** the ring by its published coil and current. A seam's coil is taken as light's permeability times the area of the triangle between the three voxels' middles over the seam's length.
- **Q2103, Q2104, Q2110:** exact levels in whole numbers of charge, three voxels and, as a check, the four of a corner, with what a charge costs in the foam round them. For strong couplings the levels are followed as far as numbers allow and carried on by the known exponential.
- **Q2105:** counted on every corner of every foam.
- **Q2106 to Q2108:** the lowest level found from many starts, by descent with random kicks. *A second way* for Kelvin's foam: the lowest wave of its couplings. Also with walls that hold by their area, and with all walls alike.
- **Q2109:** the currents of those lowest states, $(e/\hbar)J\sin$, and the long-wave part of the field that they make; three sizes of box. *By head:* seams at random, each a small magnet of its current times its triangle.
- **Q2111:** both turned about in the arrays themselves. **Q2112:** the product round every seam; levels of Kelvin's foam at small wave numbers.
- **Q2113:** a sheet of carbon-like sites whose three sorts of bond are uneven in three ways, a textbook stand-in for a two-part wave with a bias that has a phase. Three regions meet at the middle. The direction along the seam is put in as one more term.
- **Q2114:** the count of free turns, from the rank of a matrix, for a seam, a corner and every foam.
- **Q2115:** the sign left over at each seam; then facings and phases together, from many starts at random and from facings alike.
- **Q2116:** arithmetic; the drain from the levels of Q2103 and the textbook rate at which a small dipole gives light.

## 6. What I know by head, and where it could fail

- **Known, and only checked for slips:** Q2100, Q2101, Q2105, Q2111, the first half of Q2112, the corner in Q2114. For Q2101 the case without a coil is published (Orlando and others: with walls 1, 1 and $\alpha$ two states above $\alpha=1/2$). For the corner in Q2114: each triangle that a voxel belongs to keeps its axis in that triangle's plane, and the three planes at a corner share no line.
- **Q2105:** four phases on a circle either all lie within half of it, and then no three go round, or the figure through them holds the circle's middle, and then two of its four triangles do.
- **Q2106** is the known case of a body-centered crystal with two kinds of neighbors.
- **Q2102, Q2109, Q2110, Q2116** are estimates by head to a factor of a few.
- **I do not know:** the shares in Q2107, both numbers in Q2108, and whether free facings line up in a foam without order (Q2115).
- **The two hands and a whole-turn spin.** With one charge more, a seam's lowest level is a pair (Q2104), and so is an electron at rest, spin up or down. By head they are not the same: a pair that rests on three alike walls is parted by any wall that differs, and an electron's pair is parted by no shape at all (*standard*).

## 7. Energy ledger, as far as it can be written now

*In:* what the walls give when the phases fall together. *Stored:* in one seam half of the wish, as strain in three walls that each sit 60 degrees off, and a ring current with hardly any field. *Out:* nothing, while it keeps its hand. *What pays for a gap:* the step from flat to handed sets free $J/2$. In the lab that goes off as heat. In a medium without loss I see one drain only, light. **A bill that I do not expect to be paid:** the wish itself. Per voxel it is some joules at $3.5\times10^{-29}$ m, and if that weighs as other energy does it is far over the measured level of the vacuum, as light's noise is.

## 8. What would break it

- A corner, since four voxels touch each other there. Walls that are unlike. The lock itself, since it mirrors light if the phase is electric charge's. Loose phases, since then no hand lasts. A foam that may flow: *by head* a seam with walls $J, J, J_3$ gains by letting the third wall shrink, once it is over a hump of $0.086\,J$ at $J_3=0.71\,J$, and at the end it is flat.

## 9. Measured things and sources

- The ring of 1994: "the estimated self-inductance of the ring L was 100 pH", currents of about 1.8 mA, three joints alike within 20 per cent, 48 μm across, and a flux of $0.57\pm0.1$ quanta. C. C. Tsuei and J. R. Kirtley, Rev. Mod. Phys. 72, 969 (2000), pages 985 to 987, <https://www.physics.umd.edu/courses/Phys798C/AnlageSpring22/Kirtley%20Tsuei%20RMP.pdf>; a later review by the same two, <https://arxiv.org/pdf/1101.1668>.
- Three contacts in a small loop: Orlando and others, "Above the critical value of α = 1/2, this minimum bifurcates into two degenerate minima", <https://www.arxiv.org/pdf/cond-mat/9908283>.
- A net full of such rings as a made material: "superconducting π-ring metamaterials", each ring in one of two states, clockwise or counter-clockwise, <https://arxiv.org/pdf/1606.01413>.
- A loop in both of its currents at once, seen in the year 2000 by two groups: <https://physicsworld.com/a/new-life-for-schrdingers-cat/>.
- Three regions meeting at a point, worked for carbon: "a Y-junction between them realizes the coveted Kekule vortex", <https://arxiv.org/pdf/1205.4731>.
- Ring currents without a lock are possible in print: "chiral Mott insulators", <https://arxiv.org/pdf/1308.3237>.
- Electrons of 2.3 PeV in the Crab nebula: as in section 9UB.

## 10. What this can not show

That voxels exist, or that a wall asks for half a turn. What the phase belongs to, if not to electric charge. How a net of rotors moves. Anything on color beyond what section 9GP has.

**Nothing here is a ruling.**
