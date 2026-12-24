# The higher surface patterns let into the full coat: does exactly one light electron survive? Definitions and tests

**Date:** 2026-12-24, 16:57Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Seven lines, numbered on from Q184. **None is worked by script at this commit; section 4 says what is known.** Paper only: patterns on a sphere, levels of fixed nets, counting. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* waves that live on the voxels' surfaces, with all their patterns and not only the two lowest. *Where:* bulk, alike at every voxel. *How fast:* at rest, near one operating frequency. *How strong:* small signal. *Depends on our net:* the numbers do.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Labels.** *Grant*: his words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, by a tap at 16:55Z on a card asking what to test next on the coat: "Let the complicated patterns in". A go-ahead for this step on paper, not a ruling.

Why it matters: the coat's electron was worked with the two lowest patterns of the wave on each sheet. A real surface carries all of them. On a single sheet, letting the next ones in moved the balance far away or lost it. That was the largest mark against the coat.

## 2. The model

- **A sheet** is a sphere that carries a two-part wave, spin tied to motion. Its patterns have levels at $\pm1,\pm2,\pm3,\dots$ times the *store* (the wave's speed over the radius), and are named by $j=1/2,3/2,5/2,\dots$ A pattern with a high $j$ has many nodes.
- **A port** is a round patch. It passes the wave to the facing point of the next voxel's patch with its spin unchanged. Its *width* is the angle from the middle of the patch to its rim, seen from the voxel's center. At 54.7 degrees four ports touch each other. Its *strength* is what the plain pattern passes, in stores.
- **A coat** is $n$ sheets. Each runs on through every port into its own continuation, and leaks a share $c=0.1$ of what it passes into the next sheet up and down. From sheet to sheet on one voxel the wave steps along its spin: spin outward goes outward. This is now written for every pattern at once, as the wave's own motion through the thickness, with strength $w=0.125$ store. For the two lowest patterns it is the step used before.
- **The balance** is a strength at which the two levels on either side of half full meet. **One electron passes** there if the filled half changes its count by an odd number when the net is turned inside out about a contact, as in the last step on the coat.

## 3. What would count

The coat survives if, with all patterns in, there is a balance that one electron passes, that has settled as patterns are added, and that the full coat turns into one light electron.

## 4. Known before this note was fixed

From the step on the coat, on one sheet, strengths in stores at which one electron passes, by the highest pattern let in:

| Width of the ports | up to 1/2 | up to 5/2 | up to 7/2 | up to 9/2 |
|---|---|---|---|---|
| 10 degrees | 0.26 | 0.62 | 0.50 | 0.36 |
| 20 degrees | 0.28 | none | none | none |
| 30 degrees | 0.30 | none | none | 2.86 |
| 40 degrees | 0.32 | none | 1.32 | 0.76 |
| 54 degrees | 0.40 | 0.58 | 0.52 | 0.52 |

*By head:*

- a narrow port is strong on its small patch, so it stirs high patterns. The answer should settle once the highest pattern is well past that local strength: soon at 54 degrees, late at 20 or 10;
- with very strong ports the sheets of all voxels are one smooth surface that runs through every port. That limit should not depend on the strength any more;
- a coat should hold an electron when the balance of one sheet lies within $1\pm2c$ times its port strength, as for the two lowest patterns.

**Not known:** the settled answer at any width; whether the full coat behaves with all these patterns; whether other light things appear.

## 5. The lines, fixed before any is worked by script

- Q185: "settling: for ports of 30, 40 and 54 degrees the port strength at which the first single electron passes the balance settles as patterns are let in, changing by less than 5 per cent from patterns up to 21/2 to patterns up to 31/2"
- Q186: "room: past that strength the count of one electron stays until the strength is at least half as large again, at each of the three widths, with patterns up to 31/2"
- Q187: "narrow ports: at 20 degrees no single electron passes at any strength up to 4 stores, with patterns up to 31/2"
- Q188: "the full coat: with patterns up to 9/2 on every sheet, ports of 54 degrees and a port strength at the balance, coats of 4, 6 and 8 sheets hold one electron, its leftover falling by a factor between 0.3 and 0.7 a sheet and its speed alike in every direction to 1 per cent"
- Q189: "one only: in that coat with 4 sheets no other place in the repeat has a level nearer the middle than a fortieth of the store"
- Q190: "the rule: a coat of patterns up to 9/2 holds the electron exactly when the balance of one sheet lies between 1 - 2c and 1 + 2c times its port strength, in all of 12 settings of width, strength and leak"
- Q191: "no setting: in a coat of 20 sheets that grow outward, with patterns up to 9/2, changing all stores by 10 per cent either way leaves one electron with a leftover under a four-hundredth of the store, and moves only the depth of its inner hand"

**What each outcome would show.** Q185 failing: the coat's electron rests on where I stop adding patterns, and nothing can be claimed for a real surface. Q188 or Q189 failing: the coat is ruled out as it stands. Q190 failing: the way a coat picks its electron is not understood. Q191 failing: the balance has to be set after all.

**What it cannot show.** Why the wave is there, why there are sheets, or what sets the width of a port.

## 6. Sources

From the branch:

- `research/2026-12-24_one-smooth-surface-does-not-carry-the-row-of-waves-but-a-coat-with-some-thickness-that-runs-on-through-every-port-does-and-with-sheets-that-grow-outward-it-finds-its-own-balance_result.md`:50: "The row of the table does not settle down as patterns are added."
- `research/2026-12-24_with-the-coat-in-place-one-light-stays-free-even-and-without-a-hand-the-coats-own-sea-ties-its-sheets-together-and-the-electron-stays-light-if-the-store-sits-low-enough_result.md`:98: "The higher surface patterns, which stay the largest mark against the coat."
- `research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md`:292: "which can only exists on surfaces of voxels"

