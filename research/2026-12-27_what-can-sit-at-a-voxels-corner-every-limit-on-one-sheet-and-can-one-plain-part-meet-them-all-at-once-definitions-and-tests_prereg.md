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
