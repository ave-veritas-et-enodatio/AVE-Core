# Can a feedback loop hold plus and minus in balance? The control loop block by block, the bias or offset as its sensor, its setpoint or its error, what holds a voxel in minus, and the rival, exact likeness

**Date:** 2026-12-25, 20:40Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Paper only: levels of fixed patterns, sums, poles of small linear models. No engine, no file on `main` edited, no claim minted.
**Comes after:** the sponge, commit `ef7c69c`: plus and minus voxels in balance keep one weightless electron, its weight is the imbalance, and nothing found there holds the balance (Q1625 to Q1639).

**Whose ideas.** *Grant's*, typed on 2026-12-25: "maybe it takes something to hold a voxel in minus that plus doesn't. Is one at the bias of the bulk and the other just offset from it?" (20:21Z); to what could hold the balance, "feedback, let's map our PID/stability and controls diagram" (20:30Z); "the bias/offset?" (20:31Z). The coordinator's sketch: setpoint zero difference, plant the walls, stiffness as P, a store that adds up the error as I, loss as D; and a split supply, plus and minus voxels as the rails, the bulk's average as the neutral, its shift as the sensor, perhaps the 174 GeV itself. The coordinator asked to have the sketch checked. The rest is mine.

**Tags.** *Kind:* a loop round one number, the imbalance. *Where:* bulk, the same in every voxel; the voxel as a latch is local. *How fast:* from nought to a few beats of a voxel. *How strong:* the electron's wave and the imbalance are small signal, the rails are large signal.
**Inputs.** Planck's constant; one top speed; the rails' strength $M_0$; the spacing $s$ (3.5e-29 m, or 1e-31 m where that is said); the electron's weight; the bias at 174.1 GeV; the W's weight. **A beat** is $\hbar v/s$, 5.6e12 GeV at 3.5e-29 m.
**Put in, and said openly.** Each voxel has a sign that stays (against "no voxel has a state of its own"). How stiff a voxel holds on to its room is not known. It is a dial.
**Energy.** In: whatever makes plus and minus differ. Stored: in the voxels' stiffness, half of stiffness times imbalance squared. Out: what the ringing gives off. Who pays: asked in every line below.

## 1. The loop, block by block

| block | in the vacuum | in a circuit |
|---|---|---|
| controlled number | the imbalance $x$: how much more plus than minus the wave meets | the bridge's difference voltage |
| setpoint | $x=0$. Nobody sets it. It is the point of likeness | nought volts |
| reading | the electron's weight, $\mu\,(\hbar v/s)\,x$ | the galvanometer |
| disturbance | an offset $\delta$ common to all voxels, unequal cost of plus and minus, noise, misfits, new voxels | DC offset, drift, noise |
| P | a stiffness: energy $\tfrac12Kx^2$ per voxel | a spring, a proportional gain |
| wrong-way paths | the electron's own filled waves; the tension of the walls | positive feedback |
| I | something that adds up $x$ | an integrator |
| D | something that takes energy out of the swinging | a damper |
| delay | one voxel to the next, one beat at least | dead time |

By head, before any script. (a) The filled waves' energy is minus half the sum of all rates' sizes. That sum curves upward in anything that enters in proportion (*standard*), so the energy curves downward, for every pattern: the filled waves always push away from a balance. (b) In a medium without losses and without a supply, all hidden parts together answer a constant push with a shift that is larger than nought, because a stable energy has a positive inverse. So such a medium has P and no I. The way round it is a part that can slide for nothing and adds to the imbalance itself. Then the sum settles where the reading's energy is least, and with (a) that is not at balance. (c) The W's weight goes with the mean of the bias squared, the electron's with the mean of the bias.

## 2. The lines, fixed now

*The offset*

- (Q1640): "a uniform offset $\delta$ gives the electron a weight $f\delta$ in all four sponges, straight to 2 per cent up to a twentieth of $M_0$, four states alike; for voxels 1, 3 and 12 depths across $f$ is over 0.9, between 0.5 and 0.75, and between 0.02 and 0.12"
- (Q1641): "with strong walls an offset does to the electron what moving every wall by $\delta/M_0^2$ into the minus side does, because the wave leans to the weaker side by just that much: at 12 depths the two weights agree to 20 per cent; so $f$ falls as the square of the depths across a voxel and not as an exponential, and an electron's 3 parts in a million of 174 GeV would ask for voxels 500 to 3,000 depths across"
- (Q1642): "the balance is one number and not two: an offset of a twentieth of $M_0$ can be trimmed away by giving minus more room, down to 1e-6 of a beat, on every sponge, though plus and minus are no longer alike then"
- (Q1643): "it is not enough that the plain average of the bias is nought by some law, as the three currents of a motor without a neutral wire add up to nought: with rooms unequal and strengths trimmed so that the average is nought, 25 to 40 per cent of the weight is left at 6 depths; in a faint sponge the rest falls as the square, to under 1 per cent at half a depth"

*The wrong-way paths*

- (Q1644): "the filled waves' energy is greatest at balance against a uniform offset too, in every sponge, and on 200 patterns drawn at random its curve never bends upward"
- (Q1645): "if the filled waves themselves hold the rails up, the loop's gain for a uniform offset is over 1 for voxels 1 depth across, so the whole vacuum latches to one sign, and under 1 at 3 and 6 depths, where each voxel is a latch of its own; but moving the walls lowers the energy at every depth, so without something that holds each voxel's room there is no balance at all"
- (Q1646): "the area of the walls between unlike voxels is greatest at balance in all four sponges, so their tension pushes away from balance as well"

*P, I and D*

- (Q1647): "stiffness alone: holding the imbalance to the electron's 3e-17 to 9e-17 against a push of full size takes 320 to 332 dB at 3.5e-29 m and 370 to 382 dB at 1e-31 m; and as a loop with one beat of dead time, stiffness alone can not even halve the error without breaking into oscillation"
- (Q1648): "an integrator does null a constant error; but in a medium without losses it does not only ring, the ringing grows, for every strength of it: loss has to exceed the integrator's strength over the stiffness. With dead time of one beat and a steady loss it could bring a full-size error down to 1e-16 in under 200 beats, 1e-34 s"
- (Q1649): "no lossless network without a supply, whatever its hidden parts, nulls a constant push: 1,000 networks drawn at random, none under a thousandth of the free answer times its own stiffness ratio; a part that slides for nothing nulls a constant offset exactly if the reading's energy is least at balance, and runs to the rail if it is greatest, as the filled waves' is"
- (Q1650): "the ringing's energy goes into pairs of electrons and positrons: a swing of 1 to 5 beats with a stiffness of 10 to 200 beats dies within 1 to 3,000 swings; under twice an electron's rate only light can take it"

*The 174 GeV*

- (Q1651): "the 174 GeV is not the shift of the rails' average: rails that carry the weak label would make the W 1e10 times or more too heavy, since the W reads the mean square; rails that do not carry it can not tie a labelled half to one without a label. Added on top of the rails it is *Grant's* offset, and goes through with the same $f$"
- (Q1652): "a loop that stops at 174 GeV and not at nought: by its own saturation its gain has to sit within 1e-20 of one; by a latch that trips as the bias comes on it has been written down (2015), with a slow ramp as the integrator and the expansion of space as the damper, but it reaches 1e8 GeV, and voxels 3.5e-29 m apart ask for 5.6e12"

*Minus, and the rival*

- (Q1653): "if plus and minus are exactly alike, minus needs nothing that plus does not. With the 174 GeV as common offset a minus voxel lies higher by 1e3 to 1e6 GeV, a billionth or less of what holds it, and that difference moves the walls and adds to the weight by an amount of the same size as the offset's own"
- (Q1654): "the rival: with plus and minus exactly alike the energy is even in the imbalance to rounding in all four sponges, so nought is a resting point with no gain at all, and the loop has only to be stable. A small difference between them comes out magnified by the wrong-way paths and is never nulled"
- (Q1655): "so of the sketch: the reading, the setpoint and the sign of the filled waves' path stand; the walls are not the P but a second wrong-way path; an integrator without losses grows; and nothing in this foam is an integrator"

**What can hardly fail:** Q1644, Q1649, the first half of Q1648, Q1654 by the arguments under (a) and (b); half of Q1640 and Q1643 is known from the step before (2, 6 and 12 depths on three sponges); Q1647 is arithmetic but for its last clause. **What can:** the numbers in Q1640 for the three-port sponge and at 1 and 3 depths, Q1641, the faint end of Q1643, Q1645, Q1646, the sizes in Q1650 and Q1653.

## 3. How it will be worked

- Offsets, trims and moved walls: the lowest four waves of one repeat, as in the step before (`sponge/waves.py`). Walls are moved along their own normal.
- Filled waves: all rates of one repeat at one or two points of the zone, with the cut-off of the grid. Second differences in the offset. The self-loading gain is the answer to a uniform offset over the answer that holds the rails up.
- Area: from the room swept as the walls move, on a fine grid.
- Loops: roots of the characteristic equations, dead time by its own equation, random networks by their inverse.
- Pairs: the standard rate at which a swinging weight makes pairs, checked by a sum over free waves.
- Each part under two minutes. Scripts in `research/2026-12-23_spherical-voxel-working-scripts/loop/`.

## 4. Read beforehand

- The sponge's numbers on room, strength and the filled waves (mine, un-audited).
- Published, looked up on 2026-12-25: the loop that stops at a level, "Dynamical evolution during the early universe drives the Higgs mass to a value much smaller than the cutoff", with friction from the expansion, and "The highest cutoff achieved in any technically natural model is 10^8 GeV" (<https://arxiv.org/abs/1504.07551>). The strong force's angle, under 1e-10 as measured from the neutron (<https://arxiv.org/abs/2601.19735>), and the slider that would null it, whose energy is least at nought (<https://arxiv.org/abs/1812.02669>). That a system which nulls every constant disturbance must hold an integrator, under stated conditions (<https://arxiv.org/abs/q-bio/0309003>, after Francis and Wonham).
