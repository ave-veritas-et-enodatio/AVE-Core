# The two top speeds are set equal by hand, his choice, and today's main results are worked a second time by other methods. The input, what is rechecked, and what counts as agreement

**Date:** 2026-12-24, 20:36Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Six lines, numbered on from Q227. **None is worked by script at this commit; section 5 says what is expected by head.** Paper only: levels of waves on fixed surfaces, ringing rates of fixed shapes, one equation along a radius, exact equations for a finite chain. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the electron's wave and light on the matched surface; a trapped wave; two speeds in a chain. *Where:* bulk, alike at every voxel; the trap at the electron's size. *How fast:* long waves, and one steady frequency. *How strong:* small signal. *Depends on our net:* the lines on the surface are for the four-port film.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight, **and from this note on the equality of the two top speeds.**
**Put in by hand:** the two-part wave with spin tied to motion, exclusion's sign, what light is on the surface.
**Labels.** *Grant*: his words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script.

---

## 1. What was asked

*Grant*, by a tap at 20:34Z: "Set it by hand, recheck today's work". The card said: I record equal speeds as a named input, then redo today's main results with separately written code. This answers question 56 for the matched surface. It is a choice of how to go on, and not a ruling that the speeds have no reason to be equal.

## 2. The input

- **What is set:** the electron's top speed equals light's.
- **How well it is known:** to $2.5\times10^{-20}$ if the electron is the faster, and to about $4\times10^{-19}$ if light is (*by head*).
- **What it means for the surface.** The electron's wave makes two thirds of the surface speed $v_s$. Light's speed is $\sqrt{\tfrac32\,(V/S)/(\mu\,\varepsilon_s)}$, with $V/S$ the space for each piece of surface and $\varepsilon_s$ the store of the sheet. So a signal along the surface runs at $v_s=1.5\,c$, and the sheet's store is $\varepsilon_s=1.5\,\varepsilon_0\,V/S$. The surface is folded, so a wave that hugs it at $1.5\,c$ makes $c$ through space.
- **What it costs.** One number set to twenty places for the electron, and one more for each other kind of matter.

## 3. What is rechecked, and what is not

**Rechecked:** the results the other steps now stand on. That is the electron's wave, its count and its slowing by direction; the bend as its weight; light's two waves; the trap's resting shape and leaks; the chain whose speeds part.

**Not rechecked, and still resting on one calculation each:** the push of the charge's own field on the level, the stores of the electron's sea, the pair-making chances, the pressure and stiffness results, and the morning's steps on ports, coats and necks.

**How far this goes.** The code is new and the methods differ. The hand is the same: I wrote both. An error of thought that is in both would not show. That needs another reader.

## 4. The second methods

| Result | First method | Second method |
|---|---|---|
| Electron and light on the film | a covering of small triangles, smoothed to constant bend | the exact soap-film form of the surface in closed form, and waves of open space laid on it |
| Bend as weight | films of constant bend | a film whose bend varies from place to place, given by a plain formula |
| Trap in a wall | polynomials filling the box | ringing waves of a ball, fitted to the wall |
| Slow spots | exact matching; a solver stepping outward from the middle | a power series matched at the rim; a fixed-step rule |
| Chain | integral equations for an endless chain | the exact whole-number equations for finite rings, carried on to an endless one |

## 5. Expected by head before this note was fixed

- **The count can be proved.** On a soap film the electron's levels at nought are pairs of smooth spin waves of a closed surface with three handles. *Standard:* there are at most two of these for each hand, and just two if the surface is a double cover of a ball branched at eight places, which this film is. Hence four levels, no more. Q228's count cannot fail unless the code is wrong.
- **Two speeds can be proved too.** Constant spins, and constant spins turned by the surface's own direction, are exact at the middle. Between them the slope is one less the mean square of a direction, two thirds. For light on a film with no bend, the part of a steady field along the surface piles up no charge anywhere, so the speed formula is exact for long waves.
- **The numbers that could disagree** are the next levels, the slowing by direction, light's third wave, the uneven film, the trap and the chain.
- For the uneven film I expect the level to be the mean of the bend, a little less.

## 6. The lines, fixed before any is worked by script

Levels are in surface speed over voxel radius $R$, half the cube root of the space for each voxel; wave numbers in $1/R$. "To 1 per cent" is against the figure given.

- Q228: "electron, count and speed: on the exact four-port soap film exactly four levels lie below 0.001 at the middle, the next is 2.14 to 1 per cent, the top speed is two thirds to 0.2 per cent along an edge, a face's diagonal and the long diagonal, and no place in the repeat further than 0.4 from the middle has a level below 0.26"
- Q229: "electron, slowing: the part of the speed lost, over the square of the wave number, is -0.015, 0.064 and 0.089 along those three directions, each to within 0.01"
- Q230: "light: two free waves whose speed is the formula's to 0.5 per cent, a third rate 16 times as high at 0.1 to within 1, and a part of the speed lost over the square of the wave number of 0.087, 0.090 and 0.090 to within 0.01"
- Q231: "bend as weight on an uneven film: on the film given by the plain formula at a share inside of 0.45 the lowest level is the surface's mean of the bend to 3 per cent, though the bend varies from place to place"
- Q232: "the trap: the whirling wave's resting shape is 1.388 times as long as wide to within 0.01 and its total 0.983 of the round one's to within 0.001; a spot that slows light ten times has a Q of 174 to 1 per cent; the self-made spot's tail at a strength of 100 is 0.241 to 1 per cent"
- Q233: "the chain: from finite rings the ratio of the two speeds is 2.058 at a push of 4 hops and 7.00 at 20 hops, each to 1 per cent"

**What each outcome would show.** A line that holds: two methods agree, so a slip in either code is unlikely. A line that fails: one of the two is wrong, and nothing should be built on that figure until it is known which.

## 7. Sources

From the branch:

- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:82: "The electron's top speed is two thirds of the surface speed."
- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:28: "and no place in the repeat further than 0.4 from the middle has a level below 0.1"
- `research/2026-12-24_on-the-matched-surface-two-photons-make-a-pair-under-the-measured-conditions-and-as-strongly-the-mismatch-is-the-bend-strong-light-moves-the-line-up-and-one-photon-alone-stays-whole_result.md`:88: "| along a cube axis | -0.015 | 0.087 |"
- `research/2026-12-24_light-cannot-hold-itself-in-place-by-slowing-a-wall-holds-it-at-one-size-and-weight-if-it-whirls-but-a-wall-that-keeps-light-in-keeps-light-out-and-x-rays-find-no-such-ball-round-an-electron_result.md`:43: "| 10 | 174 |"
- `research/2026-12-24_a-medium-that-pushes-hard-on-itself-could-tie-the-electrons-top-speed-to-lights-but-not-with-charge-nor-on-the-surface-as-it-stands-it-takes-another-push-strong-over-a-long-stretch-and-far-closer-voxels_result.md`:61: "| 20 | 1.986 | 0.284 | 7.000 |"

