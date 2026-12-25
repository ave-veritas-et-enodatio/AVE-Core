# Do light and the one light electron survive on a voxel surface that has no pattern? Definitions and tests

**Date:** 2026-12-25, 00:33Z by the clock (UTC) · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Twelve lines, Q656 to Q667. **None is worked at this commit; section 5 says what was tried beforehand and what is expected by head.** Paper only: rest shapes of thin sheets, steady fields and wave levels on them, by linear algebra, and closed formulas. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* a thin sheet between voxels and gaps, and small waves on it. *Where:* the bulk, away from particles; boxes of 20 to 160 voxels stand for it. *How fast:* light and electron waves far longer than a voxel, so far below the voxel's own rate; the sheet itself stands still. *How strong:* small signal. *Depends on our net:* the main results are for sheets with no net at all; two lines are for the ordered nets with four, six and three ports, four being the working assumption.
**Inputs, named as Grant's ruling asks.** Light's speed and measured energies, distances and beam times. Planck's constant enters Q664 alone.
**Put in by hand:** the sheet stores light's electric part alike on every piece of itself; the electron's wave on it, with its spin tied to its motion; the same rule for both sides.
**Labels.** *Grant*: Grant's own words or card taps. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. Why this step

Section 9EE of the living document found that on paper a vacuum whose voxels change neighbors freely can carry light and gravity's waves. It also found that the contacts between voxels then cannot be identical parts: on a net with no order they would make fog. *Grant* ruled that light rides the voxels' surfaces. So question 95: what does the branch's own surface give when it has no pattern? If light or the electron fails on it, the vacuum has a pattern, and the freely flowing stuff of 9EE is out.

*Grant has not chosen this step.* It was the one recommended on the card of 00:03Z. At 00:13Z the coordinator, another Claude, picked it and asked for the card to be withdrawn. Grant can redirect it at any time.

## 2. Words

- **Sheet, film.** The surface between voxels on one side and gaps on the other. $n$ is its direction at a point, $S$ its area, $V$ the space of the box.
- **Voxel count.** By handles, as if each voxel had four open ports: a sheet with $\chi$ (corners less edges plus faces) stands for $N=-\chi/2$ voxels. $R$ is half the side of the cube that holds one voxel and its gap.
- **As it fell.** The place where a sum of many waves of one length, with random directions and phases, is nought. It takes half of space for each side and has no pattern. *Standard:* a [published review](https://arxiv.org/pdf/cond-mat/0301325) calls such a surface the molten state of the ordered one.
- **Bend.** The mean of the two bends at a point. **At rest:** the bend is nought at every point. That is where a sheet that only resists bending, with like sides, has its least energy, nought.
- **Pull.** A sheet with tension $\gamma$ pulls along itself. Added up, the pull through each unit of area of the medium is $\gamma\,T$ with $T_{ij}=\frac1V\int(\delta_{ij}-n_in_j)\,dA$. The pull is **even** if $T$ is the same in every direction and in every region much larger than a voxel. A stuff **holds a shear** if it is not.
- **Light's store.** For a steady even field $E$ the sheet stores $\tfrac12E\cdot M\cdot E$ for each unit of space, after its charge has settled, in units of the sheet's own store. $M$ is what a long light wave meets; its rate squared goes as one over it.
- **Cloudiness.** As in 9EE: light of wave number $k$ is thrown out of its way in a length $\ell_s$ with $1/\ell_s=k^4vg/(6\pi)$, $v=8R^3$ the space for one voxel. If the twelve longest waves of a box stray from their mean by a share $x$ in rate squared, $g=\tfrac14N\langle x^2\rangle$. The sky: light of 3.32 PeV has come 8.0 kpc, so $g\,v<9.5\times10^{-109}$ m$^3$.
- **The electron's wave** of sections 9AP to 9AW: its rate is $D=H-i\sigma\cdot(n\times\nabla)$, $H$ the bend, $\sigma$ the spin.

## 3. How each is worked

- **Sheets as they fell.** Boxes with 3.1, 4 and 5 waves to a side, about 36, 79 and 157 voxels; 48, 32 and 16 of them, numbered from 1.
- **Sheets at rest.** 24 of the first kind and 8 of the second are taken to rest: each corner of a fine triangle mesh moves across the sheet so that the bend squared falls, by least squares and at the end by Newton's rule. Nothing can be cut or joined. A sheet in more than one piece is left out and counted.
- **Light.** The settled store, with straight-sided triangles, for the three steady fields and between the twelve longest waves of the box.
- **The electron.** Waves of open space laid on the sheet, as in 9AW. Each level found stands for one above nought and one below.
- **Ordered nets.** The usual formulas for four, six and three ports, taken to rest in a box that is stretched or squeezed at fixed space.

## 4. What would count

Light survives if its sky can be clear for some voxel larger than the Planck length, $1.6\times10^{-35}$ m. The electron survives if one light wave is left and its weight differs from place to place by no more than stored beams allow. If light fails on the sheet as it fell and at rest alike, a frozen heap is out, and what remains is a pattern, or a sheet whose pull something keeps even.

## 5. Tried beforehand, and expected by head

**Tried beforehand.** The codes were tried on ordered sheets, where the answers are known. At rest the three have areas of 2.420, 2.346 and 2.456 in units of (repeat)$^{2/3}$ on the finest meshes, closing in on the published 2.418, 2.345 and 2.454. Light's store on the four-port one is $\tfrac23S/V$ along each side of the box to 1 part in 5,000, with entries off the diagonal of up to 2 parts in 1,000 from the mesh. The electron's two lowest levels there are nought and the next twelve 1.2 to 1.4 per cent above two thirds of the box's longest wave number. One random sheet of 14 voxels was taken from a bend of 0.55 to one of 0.04, in units of $1/R$, to see the code run. Neither light nor the electron was worked on it.

**Expected by head:**

- **At rest light's store is the pull.** Where the bend is nought the three coordinates have no curvature along the sheet, so an even field is settled as it stands. Then $M=T$ exactly. The electron's top speed along a direction is $T V/S$ in the same way. *One table of three numbers is the sheet's pull, light's store and the electron's speed.*
- **At rest the pull is in balance.** With no bend nothing pushes on the sheet from outside, so $\sum_j\partial_jT_{ij}=0$. That removes the part of its unevenness that points along a wave, and leaves the rest. So rest alone should not clear the fog.
- **What would clear it is that the stuff has flowed.** A liquid at rest holds no shear. With the balance above, $T$ is then the same everywhere, and light meets an even medium though the sheet has no pattern. It takes a sheet that pulls or pushes along itself, and no yield point at all. A frozen heap has neither.
- **The bend as it fell** is $q/\sqrt{30}$, root mean square, for waves of number $q$: 0.54 over $R$. The settled store should then be some 5 to 13 per cent less than the pull. Cloudiness perhaps 0.02 to 0.12.
- **The electron needs rest and not order.** On any sheet at rest a wave whose spin is the same everywhere has rate nought, exactly, and so has its partner with the spin turned about $n$. That makes the four levels. What I do not know is whether loose places in the sheet add slow waves of their own.
- **An ordered sheet that only resists bending is soft.** *Published:* [Fogden and Hyde](https://scispace.com/pdf/continuous-transformations-of-cubic-minimal-surfaces-2jeg67seys.pdf) speak of a "ground-state degeneracy (vanishing bulk and shear moduli)", since the sheet at rest follows a change of the box into another sheet at rest. So softness does not need disorder.
- **Nor can an ordered net hold a pull.** From the same paper, with the box's space fixed: the area of the four-port sheet falls when it is stretched or squeezed along the cube's long diagonal, which is a port's direction, and rises along a cube's side; for six ports it is the other way round; for three ports it falls for both.

Q656, Q664, Q665 and Q667, and the first halves of Q659, Q661 and Q666, could hardly fail. **The risk lies in Q657, Q658, Q660, Q662, Q663** and in the other halves.

## 6. The lines, fixed before any is worked

- Q656: "sheets as they fell: their area, handles and root mean square bend are those of the formulas for random waves of one length to 3 per cent on the average, and the bend is 0.54 over the voxel radius"
- Q657: "a sheet that froze as it fell is fog: the spread of light's twelve longest waves falls as the box's side to the power -1.5, give or take 0.4, and the cloudiness g is between 0.01 and 0.3, so light of 3.3 PeV from 8 kpc asks for a voxel in a cube of less than 0.3 Planck lengths"
- Q658: "a sheet that only resists bending comes to rest without a pattern and with nothing cut or joined: on at least two in three of the sheets of about 36 voxels the root mean square bend falls from 0.54 to under 0.01 over the voxel radius"
- Q659: "at rest light's store for a steady field is the sheet's pull over its tension to 1 per cent in every entry, and the electron's top speeds along the box's sides are the same three numbers over the area to 2 per cent; on the sheets as they fell the store is 4 to 15 per cent less than the pull"
- Q660: "coming to rest does not clear the fog: the mean cloudiness of the sheets at rest is between a third of and three times that of the same sheets as they fell"
- Q661: "at rest the pull is in balance: for the box's longest waves the part of its unevenness that points along the wave is under 5 per cent of the whole, in squares, and on the sheets as they fell it is over 20 per cent"
- Q662: "one electron is light on a sheet at rest that has no pattern: four levels lie within 0.02 over the voxel radius of nought, there is nothing from there up to 0.85 times two thirds of the box's longest wave number, and the next twenty-four levels stand within 15 per cent of that rate"
- Q663: "on a sheet as it fell the four levels are pushed off nought by the box's own mean bend: the lowest level is that bend to 30 per cent wherever the bend is over 0.03 over the voxel radius, and the bend's mean square times the number of voxels is the same for boxes of 36, 79 and 157 voxels to a factor of 1.5"
- Q664: "so for a sheet as it fell a stored beam of 94.5 GeV asks for a spacing under 1e-46 m, while at rest the bend sets no limit"
- Q665: "what the sky asks of a sheet with no pattern: the shear it holds from voxel to voxel may be no more than 1e-12 of its pull at a spacing of 5e-28 m and no more than 1e-11 at 3.5e-29 m, where a frozen sheet holds more than a tenth"
- Q666: "the ordered four-port sheet follows a change of its box by 4 per cent, longer or shorter, along a cube's side or along a port, and comes to rest with its bend under 0.005 over the voxel radius, so if it only resists bending it is soft to every change of shape though it keeps its pattern; light's store along and across then differ by between 0.1 and 2 times the stretch"
- Q667: "no ordered net of the three is at rest against shear under a pull: the area at fixed space is at a saddle for four and for six ports and is largest for three, so four and six ports shear away under a pull and under a push alike, and three ports hold under a push only"

**What each outcome would show.** Q657 *failing* low: a frozen heap is far clearer than I think, and the crystal is not needed. Q658 *failing:* a sheet with no pattern cannot come to rest by bending alone, and Q659 to Q662 are left with whatever films did. Q660 *failing* low: rest by itself clears the sky, and a vacuum with no pattern stands. Q662 *failing:* a heap has slow electron waves of its own, and matter would show them. Q663 *failing:* the weight is not the mean bend once the bend is large. Q666 *failing* in its second half: light does not see a slow stretch of an ordered sheet, or sees it more than one to one.

**To be reported and not tested.** What could keep the pull even. What a voxel's own trembling does to the fog. What Grant would have to rule on.

**What it cannot show.** Whether the vacuum's sheet pulls, pushes or does neither. How a sheet with no pattern would come about, or cut and join itself. That the store is the same on every piece of the sheet, which is put in. Light is taken by its store alone: the unevenness of its magnetic part counts as the square of voxel over wave, *by head*, and is left out. Random waves of one length are one kind of disorder of many.

## 7. Sources

From the branch:

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:208: "I meant that photons on such ride the surface of the voxels"
- `research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`:18: "Its electric part lives on the surface and its magnetic part threads voxels and gaps alike."
- `research/2026-12-24_todays-main-results-stand-when-worked-a-second-time-by-other-methods-the-electrons-wave-its-weight-from-the-bend-lights-two-waves-the-trap-and-the-chain-and-the-bend-need-not-be-even_result.md`:70: "a film whose mean bend wanders from place to place"
- `research/2026-12-24_if-the-boundary-differs-from-place-to-place-measurement-leaves-it-very-little-room-light-finds-patches-of-any-width-alike-and-the-electron-averages-the-bend-over-its-own-length_result.md`:70: "That holds the spread to $1.3\times10^{-11}$ of the voxel's scale"
- `research/2026-12-24_a-steady-one-sided-push-gives-the-electrons-weight-its-form-if-the-voxels-surface-resists-bending-tension-alone-cannot-hold-voxel-and-gap-alike-and-that-push-is-neither-the-expansions-nor-a-rate-of-forming_result.md`:19: "It needs a surface that resists bending."
- `research/2026-12-24_the-boundary-has-to-tremble-does-its-own-shaking-hold-voxel-and-gap-level-does-it-leave-a-small-offset-and-which-pushes-fade-or-grow-on-the-way-out-definitions-and-tests_prereg.md`:41: "And that part drops out in a medium that has settled"
- `research/2026-12-25_a-vacuum-that-flows-can-still-carry-light-and-gravitys-waves-on-paper-if-lines-never-end-and-no-angle-is-missing-where-there-is-no-mass-its-contacts-cannot-be-identical-parts-and-such-a-stuff-has-no-yield-point_result.md`:96: "an even sheet would not do"

Published, read on 2026-12-24 and 25 in part or in summary only:

- Random surfaces and ordered ones, area and bend: Schwarz and Gompper, equations 33 and 34, <https://arxiv.org/pdf/cond-mat/0301325>.
- Ordered sheets at rest under stretch, with their areas: Fogden and Hyde, Eur. Phys. J. B 7, 91 (1999), <https://epjb.epj.org/articles/epjb/abs/1999/01/b8116/b8116.html>; read as <https://scispace.com/pdf/continuous-transformations-of-cubic-minimal-surfaces-2jeg67seys.pdf>, introduction and sections 3 and 4.
- A wave with one spin everywhere has the bend as its rate: Bär, corollary 4.2, <https://arxiv.org/pdf/math/9805064>.
- Lasting stress in liquids and in glass: <https://ar5iv.labs.arxiv.org/html/1709.09962>.
- Motion along such sheets, slowed by the way they wind: Anderson and Wennerström, <https://www.osti.gov/biblio/6067486>.
- Light of $3.735\pm0.411$ PeV from $8.95\pm0.96$ kpc: <https://arxiv.org/abs/2512.16638>, less one error each, as in sections 9Z and 9EE.
