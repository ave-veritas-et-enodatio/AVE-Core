# What can sit at a voxel's corner? Every limit on one sheet, and can one plain part meet them all at once? Definitions and tests

**Date:** 2026-12-27, 14:17Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine,* written before any of its scripts was run. Paper only: levels of small pieces at rest, and numbers by hand. No engine, nothing followed in time, no sampling, no file on `main` edited, no claim minted.

**Tags.** *Kind:* what the thing at a corner has to do, and what it may cost. *Where:* one corner; whether an electron runs free is a matter of the bulk. *How fast:* at rest. *How strong:* levels in full. *Depends on the net:* the numbers do, the kinds of limit don't.
**Inputs.** Planck's constant; light's speed; the electron's weight; for joules a voxel distance of $3.5\times10^{-29}$ m. *Working assumptions of Grant's:* no voxel has a state of its own (25 December); ports at fixed places on a voxel (24 December); new voxels can form (27 December, 05:48Z).

## 1. What is asked

Question 154 asks what in a voxel keeps two electrons from sharing a place. The answer so far: *Grant's* flip rule at every corner of the foam. What there does it is open. Sections 9CW to 9MH have found some fifteen limits on it, one at a time, each with all others at nought.

**Question 157v: can one plain part meet all of them at once? And has half a unit of turning to be put into it, or does a plain body end up with one by itself?**

*My own step on question 154, not Grant's pick and not the coordinator's, who can both redirect it.* The plain body is *Grant's:* 25 December, 18:39Z, "what if the bonds are fixed orientation/phase, and they remember the twist, but converge with 2 full rotations?" The ports are, too: 26 December, 17:26Z, "Maybe it's a rule around which ports can line up/meet and if it flips one they all flip or something?"

**What is known already, so that nothing here is sold twice.**

- A body that remembers a full turn settles on "home only after two" by the vacuum's flicker, *if a crossing clicks it by a third of a turn* (section 9CZ). There the click was put in.
- A crossing's click comes by itself, *if half a unit sits at the corner* and the ports give way (section 9MB). There the half unit was put in.
- So each has been had with the other one given. *Both at once, from a body at rest and ports without a turn, has been worked by nobody here.*
- Lines in space along which walls came out wrong have been worked out twice, for walls and by hand (sections 9CM and 9PM). Here only their weight is brought up to date for seams.

## 2. Words, defined

- **The part:** a body at a corner, no half unit in it, tied to the voxels around, which stand still (the ground). **Full turn, $T$:** what the ties cost if the body has gone round once; in between by the cosine of half the angle. **First half unit, $\tfrac34B$:** what it costs the body to turn at all with half a unit; with $j$ units $Bj(j+1)$.
- **Port:** where a seam meets the corner. **Its turn, $\varphi$:** by how much a crossing turns the body about that seam, forward out of a corner with an even number of ends and back out of an odd one. A soft port has $\varphi=0$ at first. **Its stiffness, $\kappa$:** $\kappa(1-\cos\tfrac\varphi2)$ for each port and kind.
- **Lit seam, $y$:** what a footprint costs, and with it what two more half units cost a corner. *By hand* these two are one and the same number: each lit seam brings one half unit to each of its two corners, so "so much for two more at a corner" is "so much for each lit seam", and the ends' share goes into their price.
- **Sort of a corner:** home after one full turn, then its electrons share, or only after two, then they keep apart. **At once:** all costs on in one and the same run.
- **The cross:** one corner with its four seams and the four corners next to it, no closed ring. **Pair, price, step, room, kind:** as in section 9CX, price 3, step 0.75. One pair is 1,769 J.

## 3. By hand, before the runs

**All costs draw on one account.** Compare two vacua, as sections 9CZ and 9MA did one cost at a time. *Full of footprints:* the rings of footprints win $K$ a corner, the seams are lit half of the time, and there are two seams for each corner, so lit seams take $y$. *Dark:* it pays no $y$, and the ties win $\tfrac3{16}gT^2/D$ by turning the sorts of corners for a moment, with $D$ what a wrong corner costs and $g$ how alike the two flickers are. So the electron runs free as long as

$$y+\tfrac3{16}\,g\,\frac{T^2}{D}<K,$$

with $K=0.080$ of a pair in Kelvin's foam and 0.036 on the net of four ports, for the electron's kind alone. All three are energies of the same corner, so they add.

**From below.** The ties have to cost something, or a new corner stays undecided for good (section 9CZ), and a lit seam as much as the ties that are coming in, or the sign of a new seam is a toss (section 9MA), unless the corner is pinched off from an old one (section 9MG).

**Why a plain body has a hump to get over.** With a small turn $\varphi$ at each port the order of two crossings matters by $\varphi^2$ only, so the flicker wins as $\varphi^4$, while ties and stiff ports cost as $\varphi^2$. So right at the start it goes uphill, by the square of the cost over the win. With small costs that is next to nothing.

**A loose half unit at every corner can't be the part** where voxels swap or come in one at a time: a swap makes three corners of two, a new voxel at a corner four of one, and half a unit would be left over each time (sections 9CY and 9MG). A body on ties may end up with half a unit, since the ground takes the other half.

## 4. The working point and the lines

Fixed now, well inside of every limit taken by itself: a lit seam 0.016 of a pair (28 J), of which 0.004 for the footprint and 0.012 for two more half units at a corner; a full turn 0.05 (88 J); $B=0.004$, so the first half unit 0.003 (5 J); a port turned by a third 0.0025 (4 J). By the account above that is 0.0163, a fifth of the room in Kelvin's foam and just under half of it on the net of four ports.

- **Q2808, it decides, though I expect it to hold.** With lit seam and full turn at the working point at once, on four corners and on the net of four ports, every corner is home only after two turns to at least 98 in 100, and each ring keeps at least 0.9 of its sign. On four corners two electrons that trade count $-0.9$ or lower beside one alone, in the mean.
- **Q2809.** The costs add: what the rings lose with both on is within a quarter of the sum of what they lose with one on at a time, on both nets.
- **Q2810, it decides.** The cross, a plain body at rest in the middle, four ports that all turn by the same $\varphi$, all costs at the working point: from $\varphi=0$ to its lowest the level falls by at least 0.15 pairs, the lowest lies between 100 and 121 degrees, and the hump on the way is under 0.002 pairs (3.5 J).
- **Q2811.** At that lowest point the body is home only after two turns to at least 97 in 100. At $\varphi=0$ it is a mix, 30 to 70 in 100.
- **Q2812.** How dear its first half unit may be before a plain body stays as it is: between 0.15 and 0.5 pairs, 270 to 880 J, with all other costs at the working point.
- **Q2813.** A straight line of wrong walls through Kelvin's foam weighs 0.4 to 1.2 pairs for each voxel distance of way and each kind of particle.

**What would sink it:** the body stays plain at the working point, or the signs break up once all costs are on. Then no plain part known here will do, and the half unit stays put in.

**What it can't show,** whatever comes out: that anything sits at a corner; how a wide foam behaves, but by hand; what makes a corner a place with one position for each sort of end (section 9ME); how fast the body has to follow.

## 5. Energy

To be stated: in, stored, out, and who pays, for one corner that comes in and winds up.

## 6. How it will be run

`corners/co_sheet.py`, and `co_twist.py` for the closed nets with a price on lit seams added in the new script. The body on the cross by its turning states up to $j=3$ and higher until nothing changes; pairs up to three at once, tried against two. Lowest levels by Lanczos. Minutes, on four cores. Nothing drawn by lot.

## 7. Added at 14:45Z, after the first runs and before the ones named here

**Seen so far.** Q2808 and Q2809 hold. Q2813 misses: such a line weighs 0.11 (through six-sided walls) to 0.26 pairs. *Q2810 misses by its last clause:* at the working point, where the first half unit is nearly free (5 J), a plain body doesn't run down in one go. It turns by many units at a small twist of the ports and sticks in a high gear, some three and a half units at 45 degrees, with a climb of 0.04 to 0.06 pairs (80 to 100 J) before it. So *my working point was too cheap,* and a price that is too low has to go on the sheet as well.

**My hand sum in section 3 was wrong.** With half a unit at the corner the flicker wins as $\varphi^2$ and not as $\varphi^4$, at a rate $g\approx0.25$ pairs for each square of an angle in radians, all four ports alike. A plain body on its ties carries a small share of half units, $(T/4J)^2$, with $J=\tfrac34B$ the price of the first half unit. So the first step goes downhill, with no hump at all, as long as

$$g\left(\frac{T}{4J}\right)^2>\frac{\kappa}2,\qquad\text{that is}\qquad J<J_*=\frac T4\sqrt{\frac{2g}\kappa}.$$

**Seen as well, with ports that may turn any way** and up to four ends at once, one start by lot each, $T=0.05$, $\kappa=0.005$: a plain body runs down to half a unit for $J=0.07,\ 0.08,\ 0.1$ and 0.11 pairs, sticks at a whole unit for 0.06, and stays plain for 0.125, 0.15 and 0.2. For each unit by itself, four starts: half a unit always ends at the exact rule; a whole unit always ends 0.068 pairs (120 J) above it, and lets go of its own accord only if the first half unit costs more than 0.082 pairs (145 J).

**One more thing seen, and it is a warning.** The cross has no closed ring. On the net of four ports with four corners a lone corner of the right sort among three plain ones lies 0.51 pairs *higher* than none; with the three others of the right sort the fourth wins 1.08.

**New working point:** $J=0.10$ (177 J), all else as before. **Lines, fixed now:**

- **Q2814, it decides.** At the new working point, with up to six ends at once, three new starts with every port turned by 2 degrees about an axis by lot: the body runs down to half a unit each time. At the end it is home only after two turns to at least 97 in 100, every two ports stand at least 170 degrees apart, and on the way the level is never more than 0.002 pairs (3.5 J) above one reached before.
- **Q2815.** The first step from a plain body turns from downhill to uphill within 15 in 100 of $J_*$, for nine pairs of $T$ (0.03, 0.1, 0.3) and $\kappa$ (0.002, 0.01, 0.03).
- **Q2816.** The gear that is one too high: with $J=0.05$ at least six of eight new starts end at a whole unit, with $J=0.08$ all eight at half a unit.
- **Q2817, it decides.** A new corner among old ones: on the net of four ports and on the four corners, one kind in full, one corner with half a unit whose ports turn by $\varphi$ about their seams, all the others of the right sort. The level falls all the way from 0 to 120 degrees on both, and on the net of four ports at small angles at least as fast as on the cross.
- **Q2818.** A corner among plain ones: on the net of four ports one corner alone climbs from the first step, while all four together fall all the way.

**What Q2817 and Q2818 are for.** If both hold, a plain body will do for a voxel that comes into a vacuum which is wound up already, and not for a vacuum that starts with plain corners everywhere.

## 8. Added at 14:55Z, one more line

**Seen since.** Q2817 and Q2818 hold on the net of four ports. Among corners of the right sort a new one's level falls *in a straight line* from the first degree, by $s=0.56$ pairs for each radian, and by 1.11 pairs in all. Among plain ones a lone corner climbs, by 0.54 pairs in all, *also when the rings of footprints may settle on their best signs* (tried for all 32 ways; the 0.51 in section 7 was with the signs held). There, half a unit stood at the corner in each case.

**By hand, for a plain body among right corners.** Its share of half units is $(T/4)^2/(J-s\varphi)^2$, so the flicker pulls with $s$ times that, and the ports push back with $\kappa\varphi$. The two never balance, and it runs away, if

$$J^3<\frac{27}4\,\frac{s^2}{\kappa}\Bigl(\frac T4\Bigr)^2,$$

which is $J<0.40$ pairs at $T=0.05$, $\kappa=0.005$.

- **Q2819, it decides.** The net of four ports, one kind in full, corners 1 to 3 of the right sort, *a plain body on its ties at corner 0,* every port turned by 2 degrees about an axis by lot, $T=0.05$, $\kappa=0.005$: it runs down to half a unit (at least 97 in 100, every two ports at least 170 degrees apart, no climb above 0.002 pairs) for $J=0.1,\ 0.2$ and 0.3 pairs, and stays plain for 0.5.
