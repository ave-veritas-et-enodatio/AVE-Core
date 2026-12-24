# One smooth surface with a neck at every port: is there a neck width that gives exactly one light electron? Definitions and tests

**Date:** 2026-12-24, 17:22Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Seven lines, numbered on from Q191. **None is worked by script at this commit; section 4 says what is expected by head.** Paper only: levels of a wave on fixed surfaces, counting. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* a wave that lives on one smooth surface running through all voxels and ports. *Where:* bulk, alike at every voxel. *How fast:* at rest, near one operating frequency. *How strong:* small signal. *Depends on our net:* the numbers do.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Labels.** *Grant*: his words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, by a tap at 17:19Z on a card asking what to do next about the smooth coat: "Test one smooth surface". A go-ahead for this step on paper, not a ruling.

Why it matters: in the last step the coat held one light electron only if its ports keep the wave's spin locked to the surface. That was found after its fixed lines had failed. One smooth surface keeps the spin locked by itself. So this is the fair test of that repair.

## 2. The model

- **The surface.** Voxels are spheres of radius 1. Neighbors are joined by a *neck*: a smooth waist, a piece of a ring's inner side, that meets both spheres without a crease. Its *waist* is its smallest radius, in voxel radii. There is no patch, no port strength and no leak.
- **Shapes.** *Touching*: centers 2 radii apart. *Apart*: 2.2. *Overlapping*: 1.8. *Formula*: the level surfaces of the textbook formula for a smooth surface on the four-port net, sin sin sin + sin cos cos + cos sin cos + cos cos sin = level, which has nothing to do with spheres.
- **The wave.** Two-part, spin tied to motion, now on the bent surface: its rate is $-i\,\sigma\cdot(n\times\nabla)+H$, with $n$ the outward direction and $H$ the mean bend. On one sphere that gives the levels $\pm1,\pm2,\dots$ of the last steps. *Standard:* on any smooth surface its levels come in pairs, plus and minus.
- **The balance.** The lowest pair of levels meets at nought. *One electron passes* if an odd number of pairs goes through nought, over the eight places of the repeat that stay put when the net is turned inside out.

Each surface is covered with triangles, and the levels are found from the squared rate, which is free of the false levels that such a covering gives the rate itself.

## 3. What would count

There has to be a neck width at which exactly one electron is light, for shapes that differ. If the lowest level never reaches nought before the necks run into each other, one smooth surface does not do it, and the repair of the last step has lost its reason.

## 4. Expected by head before this note was fixed

- A very narrow neck is separate voxels: levels at $\pm1$, no electron.
- The last step's wide ports let one electron pass at any large strength, and its narrow ones, 30 degrees and less, never did. A smooth neck is like a very strong port. So the passing should come at a waist of roughly half a voxel radius or a little more.
- Necks run into each other at a waist of 0.68 for touching spheres. So there is not much room, and it could fail.
- In a coat of nested surfaces the outer ones have wider necks for their size.
- **Not known:** whether the level reaches nought at all, where, whether other places in the repeat become light too, and whether the shape matters.

## 5. The lines, fixed before any is worked by script

- Q192: "the method: on one sphere the lowest levels come out at 1 and 2 to 0.2 per cent, and the waist found in Q193 moves by less than 1 per cent between the two finest coverings"
- Q193: "passing: on touching spheres, as the waist widens from 0.1 to where the necks meet, the lowest level at the middle of the repeat goes through nought exactly once, at a waist between 0.4 and 0.68"
- Q194: "one electron: past that waist, up to where the necks meet, the count over the eight places is one electron, with nothing passing at the other two kinds of place"
- Q195: "one only: at that waist four levels meet at nought at the middle, no place in the repeat more than half a unit away from the middle has a level below a tenth, and the speed is alike in every direction to 1 per cent"
- Q196: "shape: the passing also happens once, at the middle only, for spheres apart, for spheres overlapping and for the formula, and the four waists, each over the voxel's mean radius, agree to within a quarter"
- Q197: "depth: in a coat of nested surfaces, touching spheres with a waist of 0.4 for the innermost and each next one lifted evenly off the last, the lowest level goes through nought at one depth only before the necks meet"
- Q198: "room for error: 1 per cent on the waist moves the lowest level by less than a twentieth of the level of a separate voxel"

**What each outcome would show.** Q193 failing: one smooth surface has no light electron, and the coat is in real trouble. Q194 or Q195 failing: it has the wrong number of them. Q196 failing: the result hangs on a shape I chose. Q197 failing: a coat does not find the width by itself.

**What it cannot show.** Why there is such a wave, what ends a coat at its two faces, or how the leftover becomes as small as the electron's.

## 6. Sources

From the branch:

- `research/2026-12-24_with-all-the-surface-patterns-let-in-the-coat-as-it-stood-loses-its-light-electron-and-if-the-ports-keep-the-spin-locked-to-the-surface-as-one-smooth-surface-would-it-holds-exactly-one-again_result.md`:79: "there has to be a neck width between them at which the electron is exactly light"
- `research/2026-12-24_with-all-the-surface-patterns-let-in-the-coat-as-it-stood-loses-its-light-electron-and-if-the-ports-keep-the-spin-locked-to-the-surface-as-one-smooth-surface-would-it-holds-exactly-one-again_result.md`:21: "At 30 degrees and below there was no balance once all patterns were in."
- `research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md`:292: "which can only exists on surfaces of voxels"

