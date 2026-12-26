# Is the electron trapped in a Josephson junction the same thing as ours? Whose half turn is it, does it run, and where is the second place it leaks to? Definitions and tests

**Date:** 2026-12-25, 23:49Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Written before any script of this step ran. Paper only: levels of small tables of numbers that stand still. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Whose choice.** *Grant*, typed 22:35Z: "lossless seems right, and jospehson junction is essentially the closest to voxel circuit example we have right?" and 22:36Z: "perfect, let's explore that". Asked what would hold a junction at exactly half a turn, *Grant* typed "right, topology" (22:38Z) and "vacuum, or emergent from the voxels to the bonds/junctions?" (22:39Z). The rest of the junction is mapped in section 9YF, and whether half a turn comes from the junctions by itself in section 9PF. *The coordinator* asked this lane for the one part that is left: the single electron that a junction can trap. Are its halves true left and right, does it move freely from voxel to voxel at light's top speed, what holds the half turn, does it bring a twin, and what is still put in. Whose is the half turn, the electron's or the vacuum's? If the vacuum's, does the trapped state become an ordinary moving wave, and what is the second place that it leaks to?
**Tags.** *Where:* one junction; a chain of them, one at each voxel's wall; the two ends of a row of waves at a port. A light half, its weight and its top speed are facts of the bulk. *How fast:* at rest and in slow motion, but for the top speeds. *How strong:* the half turn is large signal, the electron on it small signal. *Depends on our net:* the row does (cubic net, one electron), the other steps do not.
**Inputs, named as *Grant*'s ruling asks.** **Planck's constant.** Light's speed; that there are electrons, with a half unit of spin and with exclusion; for the junction the metal's coat of pairs; for ours the coat's 174.1 GeV, the electron's 0.511 MeV, the row of waves with the steps of section 9DP (question 49, a trial on which *Grant* has not ruled).
**Working assumption** (*Grant*, 2026-12-25): no voxel has a definite state of its own, only the whole does. Needed for a light half, which is one wave over all voxels.
**Labels.** *Grant*, *standard*, *published*, *mine*, *by head*, *identity*, *arithmetic* as in the notes before.

## 1. Words

- **Coat:** the pairs of electrons in a superconductor. A lone electron needs at least the energy Δ to live in it.
- **Junction:** a thin place between two coats. **Its turn:** how far the phase of the one coat is ahead of the other's.
- **Trapped electron:** a lone electron whose level lies under Δ, so that it cannot leave the junction (Andreev's bound state). It runs to the coat, comes back as a hole, and so on.
- **Three things are called half a turn,** and they have to be kept apart:
  - **A flip:** the coat, or whatever does its job, changes sign from one side of a place to the other. This is the junction's half turn.
  - **A loop's half turn:** a minus sign that a wave picks up once round a closed loop of voxels (section 9PF).
  - **The spin's half turn:** each wall turns each half of the electron by 180 degrees about the wall's own line, one half clockwise and the other counter-clockwise (section 9RA).
- **Trap's depth:** the length over which a trapped wave falls by a factor of e, $\hbar c/\Delta$.
- **Part sent back:** what a contact reflects, $r$ in amplitude. $T=1-r^2$ goes through.
- **Row, step, light half:** as in section 9DP. Waves stand side by side at a port, one behind the other. **Reach:** the row's two steps together. **Loop count:** how often the row's own balance circles nought, as in Nyquist's test; one means that a light half is left over at each end.
- **Hand:** left or right. **True half:** a wave with one hand only.

## 2. Sources, looked at today

- *Published,* one contact: levels at $\pm\Delta\sqrt{1-\tau\sin^2(\delta/2)}$, a lone trapped electron with a half unit of spin that carries no current, and stays for more than 100 microseconds; best contact shown there 0.994 (Zgirski and others, arXiv 1105.5039).
- *Published,* the spin of one trapped electron has been turned at will: a spin that lasts 17 microseconds and stays in step for 52 nanoseconds (Hays and others, arXiv 2101.06701).
- *Published,* a line between two coats on a surface whose electrons are true halves: $E=\pm[v^2q^2+\Delta_0^2\cos^2(\phi/2)]^{1/2}$, without a gap at half a turn (Fu and Kane, arXiv 0707.1692). That is an electron's law along one line. A wall in an iron superconductor where the coat should turn by half a turn shows a flat count of levels, "consistent with" such waves; the half turn itself is theory there (Wang and others, arXiv 1903.00515).
- *Published,* crystals like those of the ring of 1994 trap electrons at nought volts at edges where the coat's sign turns over (Alff and others, cond-mat/9805162, with earlier work named there).
- *Published,* a wave of one hand at a place where a tie changes sign in an extra direction, and its partner at the other wall, with a weight between them that falls exponentially with the distance (Kaplan, hep-lat/9206013; the statement is repeated in arXiv 2312.01494).
- *Published,* the list of what a sign or a whole number can hold: with charge kept a whole number in four directions; with charge kept only as odd or even nothing in four directions (the ten-fold list, arXiv 0912.2157).
- *Measured:* an electron is smaller than $2.8\times10^{-19}$ m (hep-ph/0002172). An excited electron weighs over 5.6 TeV, if its own strength is of the same size (Particle Data Group 2024). Electron and light share one top speed to $3.7\times10^{-20}$ if light is the faster (section 9SA).

## 3. What I expect by head

- **(a) The law of one contact is an electron's law.** $E^2=(\Delta r)^2+(\Delta t\cos(\phi/2))^2$. The part sent back stands where the weight stands, and the distance from half a turn stands where momentum stands. For an electron under 174 GeV the part sent back would be 2.9 millionths, 110.6 dB down.
- **(b) Its charge is not whole.** At half a turn it is as much hole as electron. The coat takes charge in twos, so only odd or even is kept. It has two states, spin up and down, where an electron at rest has four with its positron.
- **(c) A trap in space never gives a true half.** What is trapped across a wall is an eigenwave of the product of the motion across and the tie. That product turns left into right. So the trapped wave is half left and half right. Across a row that product is the hand itself. So there the trapped wave has one hand.
- **(d) A chain of half turns, one a voxel, has no weight,** and its wave runs at $x/\sinh x$ of the top speed, $x$ being the walls' distance over the trap's depth. To run like light $x$ has to be tiny. Then the wave is spread over billions of walls and no wall traps it. The weight that a part sent back makes is then $r\hbar c/d$ and no longer $r\Delta$.
- **(e) In a junction the half turn can be undone.** The coat's phase can go round from plus to minus by way of a quarter turn without the coat ever opening, and the trapped level climbs from nought to Δ on that way. In a row there is no such way: an electron has four parts, and among four-by-four tables just five are independent in the sense needed. Three are used up by motion in space, one by the way along the row, one is left. One left is a sign and no angle.
- **(f) Flips come in twos** round every closed row, also with a mirror in the joint. So there is always a second place, and for an electron it is the end that holds its other half. The ring of 1994 has an odd number of flips. It can close because its phase makes up the rest with a current.
- **(g) So my guess:** each half of our electron is what a junction at half a turn traps, but the trap does not lie between the voxels. It lies along the row inside every port. The flip is the vacuum's, and there is one at each end of the row. The spin's half turn at every wall is the electron's, and it does not trap anything.

## 4. The lines, fixed now

- Q2244: "one contact on a net, worked without the printed formula: the trapped level is Δ√(1−T sin²(φ/2)) to 1 per cent of Δ, for T of 0.5, 0.9, 0.994 and 1 at five turns; at half a turn the trapped electron's own charge is nought to 0.01 of a whole one; and it has two states"
- Q2245: "on a flat wall at half a turn ordinary electrons that are trapped stand still, their level moves by less than 0.02 Δ for all directions up to 70 degrees off the wall's own line; true halves whose tie turns over run along the wall at their own top speed, to 1 per cent; and if the tie turns by an angle φ instead, they have the weight Δ cos(φ/2), to 1 per cent"
- Q2246: "a wave trapped on a wall in space is half left and half right to ten digits, for 20 walls drawn at random in their depth; a wave trapped at a row's end has one hand to ten digits"
- Q2247: "a chain of half turns runs at x/sinh x of the top speed to one part in a million, for x from 0.1 to 12, and has no weight"
- Q2248: "with an equal part r sent back at every wall the chain's least level is rΔ coth x to 1 per cent; so on thin voxels the coat's Δ drops out, and at 3.5e-29 m the electron's weight asks for 321 dB at every wall and not for 111; if the part sent back changes sign from wall to wall there is no weight, under 1 per cent of rΔ"
- Q2249: "two half turns at a distance L share a level of Δ exp(−κL), 8.7 dB for each depth; on the row of section 9DP, worked anew with a code of its own, 110.6 dB take 28 or 29 waves, and the wave at the one end is left and the one at the other end right"
- Q2250: "neither half turn does it alone: with the spin's half turn and a closed row without a flip no level lies under a quarter of a beat; with a flip and a crossing that leaves the spin alone the ends hold waves without a hand, which are at nought on a whole surface of waves and not at a point; with both there is one light half at each end, at one of the eight resting points of the cubic net"
- Q2251: "in a junction there is a way from half a turn to none on which the coat stays closed, and the trapped level climbs from nought to Δ on it; from a row that holds a light half to one that holds none there is no such way: on 300 ways drawn at random, with complex steps, the row opens on every one, to a thousandth of its usual level"
- Q2252: "what holds it is the whole charge: 100 disturbances drawn at random at one end of the row, up to 0.3 of the reach, that keep charge leave the light half a wave at which its two levels touch, to a millionth of the reach, every time; 100 of the same size that make or take pairs, as a coat does, give it a weight by itself, over a thousandth of the reach in at least 95 of them"
- Q2253: "round 300 closed rows drawn at random, closed plainly or with a mirror in the joint, the number of light halves is even every time"
- Q2254: "as a trap between voxels it is out by measurement: with 174.1 GeV as its coat the trapped wave is 8.0e-19 m wide, root mean square, against less than 2.8e-19 m measured"
- Q2255: "the two flips cost the vacuum between 0.05 and 0.5 of a beat at each end and voxel, once, and nothing more when an electron comes or goes"

## 5. What I will conclude

- **If Q2246 to Q2248 hold,** the likeness fails between voxels: an electron that is trapped at a wall does not run, one that runs is not trapped, and in neither case are its halves left and right.
- **If Q2249, Q2250 and Q2252 hold,** the likeness holds inside the port: each half is what a half turn traps, the flip is the vacuum's, and the second place is the row's other end.
- **If Q2250 fails** because one of the two half turns is enough, "whose is it" has another answer than I expect, and that goes first.
- **If Q2252 fails** in its first half, *Grant*'s "topology" does not hold our halves, and the row loses its main point.
- **If Q2253 fails,** a half can stand alone. That would be news for a neutrino, and goes to *Grant* first.
- **In no case** is this support for voxels. The junction's equation and the row's are known, and both work in a smooth medium.

## 6. How it will be worked

- **One contact:** a chain of some 3,000 places with a coat on each side and one weak link. Levels near nought by a sparse search.
- **Walls in space:** ordinary electrons on a square net with a turn in the coat; true halves as a smooth wave, solved along the depth.
- **Chains:** the wave carried through one cell as a four-by-four table, solved for its level, and a second way on a ring of plane waves.
- **Rows:** a cubic net, the row's steps of section 9DP, with a new code. Levels over all waves. Disturbances with pairs in the doubled table of electrons and holes.
- **Energy ledger:** what a half turn costs in a junction; what the walls of a chain cost; what the row's two ends cost its filled levels; what an electron adds.

Nothing here is a ruling.

## 7. Added, 2026-12-26, 00:03Z, before any of it was worked: a twist that is spread

Lines Q2244, Q2245 to Q2247, Q2250, Q2251 and Q2253 had been worked by then. None of what follows had.

**Whose questions.** *Grant*, typed 23:53Z: "Is a soliton a phase transition of voxels?" 23:54Z: "Spread makes sense, but what's the EE mapping". 23:59Z: "Yes for sure, my assumption is that a phase change means physics change, how can we picture something we can't probe? But we can still guess at its existence. For the 3D line, is that in the voxel space or the em space or phase space? A phase is a line". *The coordinator* had answered with a long Josephson junction, in which a twist is as wide as the stiffness along the line against each junction's own pull makes it, and asked this lane: a still twist in three directions shrinks, so what could hold it, for example a steady turning, and at what cost? Can the charge stay a point below $10^{-18}$ m while the energy spreads? Is the state trapped on such a twist the same as the trapped electron, and does the twist then weigh next to nothing or outweigh it? And of one angle, one direction or one unit quaternion at each voxel, which could be the electron's twist?

**What this branch has already.** Section 9 and the notes of 2026-12-23 and 24: nothing in the medium holds a wide pattern open, only a kept action can; a kept charge as the brace is 6,700 to 10,000 times too wide; a knot wound into the voxels' own facings weighs $10^{33}$ electrons at the electron's width, shrinks to under four voxels and holds no charge. The note of 2026-12-22 on the count in the cells: a point is stable, one voxel wide and as heavy as a voxel's level. So the road is walked. What is new is the trapped electron on a twist, the price of a turning, and one number for what a twist's width and weight have to do with each other.

**By head.** In one direction the stiffness holds a twist open and the pull narrows it, and there is a width. In three both let it shrink. A twist with a whole turn is a square well to an electron, as deep as half a turn over its width: narrow, it traps; wide, the sea of filled levels takes the charge over and no trapped electron is left. And whatever a kept action holds open has a weight times a width of about $\hbar c$. So light means wide, and a point means heavy.

- Q2256: "a half turn that is spread over a width w: the trapped level leaves nought, is over half of the way to the edge of the sea at three depths and over 0.8 at ten; a whole turn: the level of its charge goes from the free electron's, at no width, through nought at 1.5 to 3 depths and on to the filled sea, and from ten depths on the twist itself carries one whole charge to 1 per cent"
- Q2257: "a still twist in three directions has no width but nought; a steady turning with its total kept holds it, and is then between a quarter and a half of the whole energy, whatever the shape; an electron trapped on it holds it with its own push, which is then between a half and three quarters of the whole; so the twist neither weighs next to nothing nor outweighs it"
- Q2258: "a knot of unit quaternions held open by its own half unit of spin: its weight times its width, the root mean square of its winding, is 0.5 to 10 times ħc for every pull tried; so with the electron's weight it is over 10^5 times wider than measurement allows, and small enough to be allowed it weighs over 10^5 electrons"
- Q2259: "a point charge with a spread twist around it is allowed only if the twist holds less than a thousandth of the electron's energy by collisions, and less than 10^-9 by the electron's magnet"
- Q2260: "of one angle, one direction and one unit quaternion at each voxel only the direction leaves a number that can be counted on a far sphere, as charge can, and it costs energy in proportion to the distance; an angle on each wall leaves one too, and that road ended on this branch at one voxel's width and weight"

**What I will conclude.** If Q2257 to Q2259 hold, a spread twist that each electron has to carry is not the electron. The flips at the ends of a row are another matter: they are there without any electron, and no electron has to hold them or pay for them.
