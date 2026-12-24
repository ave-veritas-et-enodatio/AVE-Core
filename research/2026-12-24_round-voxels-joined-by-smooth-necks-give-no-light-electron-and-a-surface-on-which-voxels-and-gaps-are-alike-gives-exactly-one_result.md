# Round voxels that touch or stand apart, joined by smooth necks, give no light electron at any neck width; a smooth surface on which the voxels and the gaps between them are alike gives exactly one, held there by symmetry

**Date:** 2026-12-24, 17:29Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, un-audited. Paper only: levels of a wave on fixed surfaces, counting. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_one-smooth-surface-with-a-neck-at-every-port-is-there-a-neck-width-that-gives-exactly-one-light-electron-definitions-and-tests_prereg.md`
Prereg-commit: `9d9ea3f7ffff34bc47a8d589af86493474602cfc`

**Tags.** *Kind:* a wave that lives on one smooth surface running through all voxels and ports. *Where:* bulk, alike at every voxel. *How fast:* at rest, near one operating frequency. *How strong:* small signal. *Depends on our net:* the numbers do; the symmetry below needs a net whose gaps form the same net.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Put in by hand:** the two-part wave with spin tied to motion, exclusion's sign, a half-full sea. **No longer needed here:** port strength, patches, leak, sheets.

*Grant*, by a tap at 17:19Z: "Test one smooth surface". Not a ruling.

## 1. In short

- **The test as fixed fails, all seven lines.** Take round voxels that touch and join them by smooth necks. The lowest level falls as the necks widen, from 1 for separate voxels to 0.16 where the necks run into each other. It never reaches nought, so no electron is light. Voxels that stand apart are worse (0.26).
- **But one surface does it, and it was not chosen for that.** I had put in a textbook formula surface as a check on shape. Its level goes to nought just at the point where the voxels and the gaps between them are the same shape and size.
- **It has to be so, by symmetry (*found after the lines had failed*).** On the four-port net the gaps form a second net exactly like the first. If the surface is the same seen from inside and from outside, shifting by half the repeat trades voxels for gaps and turns every level into its opposite. *By head:* at the middle one pair of levels then has no opposite left to trade with except itself, so it has to sit at nought. The numbers agree, on three such surfaces.
- **There is exactly one light electron there,** with one speed in every direction, and nothing else light anywhere in the repeat.
- **What that could mean for the balance.** Before, either ports and store had to be equal to about a part in $10^{15}$, or some thirty to fifty waves or sheets had to stand in a row. Here neither is needed: the balance is that inside and outside are alike. **The electron's weight is then how far voxels and gaps are from alike.**
- **What it does not give:** why they would be alike, and why not quite. The tiny number has moved to a new place; it is not explained. The coat did better there, since it made the number out of a count. The electron's weight stays an input, as before.

## 2. The frozen lines

- Frozen (Q192): "the method: on one sphere the lowest levels come out at 1 and 2 to 0.2 per cent, and the waist found in Q193 moves by less than 1 per cent between the two finest coverings" **Fails** for want of a waist to compare. The sphere's levels come out right to 0.04 per cent.
- Frozen (Q193): "passing: on touching spheres, as the waist widens from 0.1 to where the necks meet, the lowest level at the middle of the repeat goes through nought exactly once, at a waist between 0.4 and 0.68" **Fails.** The level falls all the way and is still 0.16 where the necks meet.
- Frozen (Q194): "one electron: past that waist, up to where the necks meet, the count over the eight places is one electron, with nothing passing at the other two kinds of place" **Fails.** Nothing passes.
- Frozen (Q195): "one only: at that waist four levels meet at nought at the middle, no place in the repeat more than half a unit away from the middle has a level below a tenth, and the speed is alike in every direction to 1 per cent" **Fails.** There is no such waist.
- Frozen (Q196): "shape: the passing also happens once, at the middle only, for spheres apart, for spheres overlapping and for the formula, and the four waists, each over the voxel's mean radius, agree to within a quarter" **Fails.** Nothing passes for spheres apart or overlapping. The formula's level reaches nought only at its very end, where voxels and gaps are alike.
- Frozen (Q197): "depth: in a coat of nested surfaces, touching spheres with a waist of 0.4 for the innermost and each next one lifted evenly off the last, the lowest level goes through nought at one depth only before the necks meet" **Fails.** From 0.42 to 0.22, and no passing.
- Frozen (Q198): "room for error: 1 per cent on the waist moves the lowest level by less than a twentieth of the level of a separate voxel" **Fails.** There is no such waist.

**All seven fail.** Three of them (Q194, Q195, Q198) and half of Q192 fail only because there is no such waist. The repair of the last step, one smooth surface through every port, does not work by itself on round voxels. All that follows about the balanced surface was found after, in looking at why, and has not passed a test fixed beforehand.

## 3. Round voxels with necks

Lowest level at the middle of the repeat, in wave speed over voxel radius (a separate voxel has 1):

| Centers apart, in radii | waist narrow | about 0.4 | where the necks meet | share of space inside, there |
|---|---|---|---|---|
| 2.2, standing apart | 0.89 at 0.10 | 0.51 at 0.37 | 0.26 at 0.65 | 34 per cent |
| 2.0, touching | 0.99 at 0.10 | 0.43 at 0.39 | 0.16 at 0.68 | 41 per cent |
| 1.8, overlapping | | | 0.02 at 0.71 | 50 per cent |
| 1.7, overlapping more (*added after*) | | | -0.07 at 0.73, past nought | 56 per cent |

- Only round voxels that overlap a good deal let an electron pass: at 1.7 radii the level goes through nought at a waist of about 0.67, with 54 per cent of space inside. So round shapes can reach the balance, but there it is a matter of setting the width.
- **In a coat of nested surfaces** (Q197) the level falls from 0.42 to 0.22 with depth and does not reach nought either.
- The covering cannot follow the sharp crease of overlapping spheres with a very narrow waist; those rows are left out.

## 4. The balanced surface (*added after*)

**In circuit words.** It is a bridge. The wave on the surface sees the voxel on one side and the gap on the other. If the two arms are the same the bridge is balanced whatever the arms are made of, and nobody has to trim it. The electron's weight is the small signal that is left when the arms differ slightly.

| Formula's level | 0.95 | 0.7 | 0.4 | 0.12 | 0 | -0.25 |
|---|---|---|---|---|---|---|
| share of space inside the voxels | 0.10 | 0.21 | 0.34 | 0.45 | 0.50 | 0.60 |
| lowest level, with its sign | 0.846 | 0.480 | 0.261 | 0.083 | 0.001 | -0.200 |

- **It goes to nought as the covering is made finer,** as the square of the step: 0.0017, 0.0008, 0.0004 and 0.0002 for steps of 0.14, 0.10, 0.07 and 0.05.
- **Past the balance the sign turns.** With more space inside than outside the level comes back with the opposite sign. Those are the same surfaces with voxels and gaps traded.
- **It is the symmetry and not the formula.** Mix in a term that keeps voxels and gaps alike, and the shape changes but the level stays at nought (0.0002 and 0.0007 at the finest covering, still falling). Mix in a term that does not, and it moves to 0.072 and stays there.
- **One electron:** four levels meet at the middle, the next are 2.1 away. Of 107 other places in the repeat none comes below 0.19, and that is the electron's own slope half a unit out. The speeds in five directions agree to 0.1 per cent.
- **How near alike.** Close to the balance the level is about 1.7 times the share inside less one half. For the electron's weight, at a grain of $5\times10^{-28}$ m, the share would differ from one half by about $3\times10^{-16}$.
- **Protected.** *By head:* nothing that treats inside and outside alike can move the level off nought. The push of the charge's own field should be of that kind if light rides the surface itself. *Not worked.* Before, each such push had to be made up for.

## 5. How this sits with what came before

- His ruling stands without help: "Pattern, which can only exists on surfaces of voxels". This wave lives on the surface and nowhere else, and there is nothing to say about the inside.
- His word "continuous" (section 9X) also stands: it is one surface through every voxel and port.
- The voxels are no longer round balls that touch. Their necks are wide, 0.71 of a voxel's mean radius, and they fill half of space.
- The coat of sheets, the row of waves, the leak and the store may not be needed. They stay on record until this has been tested.

## 6. What this does not show

- Why inside and outside would be alike, or why not quite.
- Whether light is free on this surface, and what the charge's field does there.
- Whether the three-port net does the same. *Standard:* its balanced surface is the gyroid, on which the gaps form the same net in mirror image, so the trade there comes with a mirror. *Not worked.*
- Where the wave, exclusion and the half-full sea come from.

## 7. Sources

From the branch:

- `research/2026-12-24_with-all-the-surface-patterns-let-in-the-coat-as-it-stood-loses-its-light-electron-and-if-the-ports-keep-the-spin-locked-to-the-surface-as-one-smooth-surface-would-it-holds-exactly-one-again_result.md`:79: "there has to be a neck width between them at which the electron is exactly light"
- `research/2026-12-24_with-all-the-surface-patterns-let-in-the-coat-as-it-stood-loses-its-light-electron-and-if-the-ports-keep-the-spin-locked-to-the-surface-as-one-smooth-surface-would-it-holds-exactly-one-again_result.md`:79: "That is a guess that can be tested on paper."
- `research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md`:292: "which can only exists on surfaces of voxels"

Looked up on 2026-12-24, after the lines were fixed (as summarized to me, not the full papers):

- Electrons on surfaces of this family have been worked for carbon sheets bent into two of them, and there they get a gap, from the way carbon's rings have to close: <https://arxiv.org/pdf/1511.02628>. That wave is not of the kind used here. I did not find our case worked anywhere.
