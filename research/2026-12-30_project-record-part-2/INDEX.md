# The project's record, part 2: what was settled or changed late on December 30, 2026

Date: 2026-12-30. Branch `analysis/voxel-pitch-kill-tests`. Kind: a record, not a result. Written by Claude. No claim about the medium is made in this file that isn't in the notes it points to.

**What this is.** [Part 1](../2026-12-30_project-record/INDEX.md) holds the project's files as they stood at 22:24Z. This folder holds what was new or changed by 23:01Z: 71 files, and eight memory notes as of 23:04Z. No file on this branch gets changed, so a newer version lies here under the same path as in part 1. **Where a file is in both, the one here counts.** Work went on after that, so the project may hold something newer.

**How to read it.** Like part 1. Its [section 1](../2026-12-30_project-record/INDEX.md#1-how-to-read-it) says what "checked", "settled", "shared" and the three rungs mean, and where the paths inside the files lead. All checks are by Claudes. **No person has checked anything here, and nothing here goes beyond consistency.** Times that end in Z are UTC.

**On whose word.** Grant's, as in part 1 (typed 2026-12-30 21:20Z). These are new files only. Nothing was run again for this copy, no engine, no simulation. No pull request, no merge, nothing on `main`.

## 1. What's new

| Item | What came of it | Checked, by Claudes only |
|---|---|---|
| [Step 6 of the electrical map](#2-step-6-one-number-nobody-has-measured), the last step of Grant's plan of 15:38Z | **Settled 22:58Z.** It fails by its own line, and no number is ours. It aimed at a prediction and didn't reach it | [Yes](2026-12-21-to-30_independent-checks/ee-step6-one-number-2026-12-30/CHECK.md), and the changed text was [read once more](2026-12-21-to-30_independent-checks/ee-step6-one-number-2026-12-30/readers/settle/SETTLED.md) |
| [The electron, folds in time and light's noise](#3-the-electron-folds-in-time-and-lights-noise) | **Changed at 23:00Z, not settled.** A way out that the check had offered at 21:53Z falls | This is the check itself. The author's newest sum: read by nobody |
| [Calibrate or calculate](#4-calibrate-or-calculate-build-85425acfe62b), build `85425acfe62b` of 22:51Z | The test bench now looks at a net and not at its name. None of the 208 boxes moved | The change: read by nobody else yet |
| [One shape that never repeats](2026-12-30_one-tile-order/result.md), state of 22:26Z | Held against version 8 of the sweep: 16 of 21 tests pass, 2 by hand, 3 not run, none fails | The marks: read by nobody else |
| [Three second workings](#5-second-workings) of 22:28Z to 23:02Z | Two drains, step 6 by hand, and how much a vacuum may bend light by itself | They are second workings themselves |
| [The circuits of strain or flow](2026-12-21-to-30_independent-checks/strain-or-flow-2026-12-30/readers/settle/SETTLED-circuits.md), last word of 22:26Z | The circuits' author took all eight points in | Yes, but for one rough sum of the author's |

Steps 1 to 5 of the electrical map stand as they are in part 1. Step 5 was settled at 22:01Z.

## 2. Step 6, one number nobody has measured

[`after-the-freeze.md`](2026-12-30_ee-map/step6/after-the-freeze.md) is the log, 55 items. [`pick-table.md`](2026-12-30_ee-map/step6/pick-table.md) has the 15 candidates against the six lines. Four scripts and their printouts are new. The [frozen list](../2026-12-30_project-record/2026-12-30_ee-map/step6/frozen-list.md) is in part 1. It hasn't changed, and it matches its [hash](../2026-12-30_project-record/2026-12-30_ee-map/step6/frozen-list.sha256). Memory notes: [the step](2026-12-30_memory-notes/one-number-nobody-has-measured.md), [its check](2026-12-30_memory-notes/check-step6-one-number.md).

- *Came out:* two of 15 candidates pass the frozen lines by the letter, and both are known physics' own. **A magnet splits light's pace** by 4.03e-24 per tesla squared: it slows light that swings across it by 4 parts and light that swings along it by 7. Nobody has read that, and it's the one to bet on. **No muon turns straight into an electron at a nucleus.** That's a weak pick. It has been read down to 7e-13, and a true nought can't fail the line "nobody has read it".
- *For a medium:* a steady magnet can only slow light of low rate, if that light gets through undimmed. Two circuit rules and two assumptions about empty space say so. A voxel model would have to earn the two assumptions, and a net can break one: perfect line pieces with small capacitors at the joints go from 0.953 to 0.958 of the top pace. A share of the bend that is a medium's own and as big as the electron's has room only if it fades below some 0.1 MeV.
- *Energy:* 24 magnets hold 5.6 MJ. The bend takes 4e-16 J off at the same field. At the same current it adds 13e-16 J, and the supply pays. Light in equals light out. Nobody pays for the delay, because the light only comes later.
- *Rests on, all of it borrowed:* the law of 1936 and its next load, smooth space, the electron as the only light charge, one filter and one Higgs for the muons, three neutrinos and standard cosmology for the five bets. **No medium was tested.**

**[`page-as-drafted.md`](../2026-12-30_project-record/2026-12-30_ee-map/step6/page-as-drafted.md) in part 1 is an early draft. Don't quote it.** These sentences were corrected after the check. The page as it stands is the tab "Step 6" of [the electrical map](https://claude.ai/artifact/6YpBG8nmSi1ZCDkzXVbReC), a private page.

| The draft says | As settled |
|---|---|
| Nobody has read either of the two | The split is unread. The muons' nought is read down to 7e-13 |
| The muons are "the one number" | They're the pick by the letter only. The one to bet on is the split |
| "Four circuit rules alone say that a magnet can only slow light" | Two circuit rules and two assumptions about empty space say that a steady magnet can only slow light of low rate, if it gets through undimmed |
| "Light gets swallowed, never added to" | Swallowed or sent back, never added to |
| "The split tests your hypothesis" | It tests known physics. A miss would hurt the picture that electrodynamics maps the lightest charge. A hit wouldn't prove a medium |
| "Its size tells how light the lightest charge is", its sign tells the half unit | Only if one kind of charge makes the split |
| A share of a medium's own: at most 4 parts in 10^17 of the electron's | Some 1e-20, if it's alike at all rates up to 1 TeV. As big as the electron's only below some 0.1 MeV |
| A proposal "would put 24 old magnets in a row" | They stand in a row already. The light meter is missing |
| The root of 2 is read "about 2031" | 2031 by plan, 2033 to 2035 by the first year's pace |
| "The sharpest test is the alpha mode's" | That bet is in the most trouble |

## 3. The electron, folds in time, and light's noise

The [check](2026-12-21-to-30_independent-checks/one-tile-electron-fold-noise-2026-12-30/CHECK.md) as changed at 23:00Z, its [first version](2026-12-21-to-30_independent-checks/one-tile-electron-fold-noise-2026-12-30/mine/CHECK-first-version-2153.md), and seven new reports under `readers/folds-in-space/`. The author's own sum is [`after_weight_on_folds.py`](2026-12-30_one-tile-order/scripts/after_weight_on_folds.py) with its [printout](2026-12-30_one-tile-order/out/after_weight_on_folds.txt). Memory notes: [the study](2026-12-30_memory-notes/one-tile-aperiodic-order.md), [its check](2026-12-30_memory-notes/check-electron-fold-noise.md). A "layer" is one step of the net in time, a "fold" a place where the net is turned round.

- *Stands:* if a step in time counts like a step in space, long free waves of light and of an electron get one top speed, as long as the stretch that repeats holds a mirror or a fold.
- *New:* where only time has folds, light's noise asks two prices. Folds have to lie some 1e17 layers apart, or a hop is set to 8 to 10 digits for each kind of charge. And noise lays a weight on every fold, which has to be set to 4 or 5 digits on top. If it's left alone, the folds have to lie 1e22 to 1e29 layers apart at links of 1e-31 m.
- *Falls:* folds in all four directions as a way round the noise. A fold in space is a wall in the net, and things whose parts are tied together get shaken loose at it. The exception is links below some 1e-32 m.
- *Energy:* a free wave puts nothing in and takes nothing out. A fold in space keeps energy, but the net takes up to twice a wave's momentum. Light's noise is 632,000 J in a cube of 1e-31 m, and nobody pays for it.
- *Put in, not derived:* a fade is read as a beat, and light and the electron share one ruler for time. The common top speed comes from there. *Borrowed:* Wilson's step rule, Maxwell's law, 1/137, the limits from the sky.

## 4. Calibrate or calculate, build 85425acfe62b

Start with [`result.md`](2026-12-30_calibrate-or-calculate/result.md). What was expected before the change, and what came, is at the end of the version 8 part of [`criterion.md`](2026-12-30_calibrate-or-calculate/criterion.md). Files that aren't here haven't changed since part 1. Memory note: [`calibrate-or-calculate-sweep.md`](2026-12-30_memory-notes/calibrate-or-calculate-sweep.md).

- *What:* the bench had picked how far out it reads a ring's field by the net's name, and it took as many steps for every net. The one-tile thread found both faults by running nets of its own. Neither touched a net of the sweep.
- *Came out:* none of the 208 boxes moved, all 21 tests kept their marks, and 69 breaks made on purpose came out as they should. Nobody has shown one of the 26 numbers to come out, as before.
- *Energy, and what it rests on:* as in part 1.

## 5. Second workings

[`worked-again-2026-12-30/README.md`](2026-12-25-to-30_key-framings/worked-again-2026-12-30/README.md), items 15 to 17, by the framings thread. Every law in them is borrowed.

- [`two_drains.py`](2026-12-25-to-30_key-framings/worked-again-2026-12-30/two_drains.py): two drains in a liquid without friction pull each other together, if each keeps the push of what it swallows. By pressure alone the signs turn round. *Energy:* a drain is fed all the time, and nobody has said by whom.
- [`step6_by_hand.py`](2026-12-25-to-30_key-framings/worked-again-2026-12-30/step6_by_hand.py): the split is 3.97e-24, and 4.03e-24 with the next load. The light lost at high rates makes up the whole delay at low ones. *Energy:* nobody pays for a delay.
- [`own_bend.py`](2026-12-25-to-30_key-framings/worked-again-2026-12-30/own_bend.py): a share of the bend as big as the electron's has to fade below 68 to 109 keV. Our voxels would bend light 7e-72 times as much as the electron's part does at 1e-31 m, if a seam's energy repeats with every whole unit of flux. *Energy:* a bend takes none.

In [`could-be-measured/README.md`](2026-12-25-to-30_key-framings/could-be-measured/README.md) one row names a second paper on the magnetic star.

## 6. Circuits

[`SETTLED-circuits.md`](2026-12-21-to-30_independent-checks/strain-or-flow-2026-12-30/readers/settle/SETTLED-circuits.md) has a last paragraph of 22:26Z: the author adds that light's noise always rounds off the springs' kink, so that the third wave is back. The check looked only at the size of that. [`ltspice-materials-v5-2151Z.zip`](2026-12-30_spice/older/ltspice-materials-v5-2151Z.zip) is the package before version 6. Version 6 is in part 1.

## 7. Memory notes

As they stood at 23:04Z. Seven are newer versions of notes in part 1, one is new. Internal ids: none in these eight, so nothing was marked or left out.

| Note | Saved |
|---|---|
| [`check-step6-one-number.md`](2026-12-30_memory-notes/check-step6-one-number.md), **new** | 22:58Z |
| [`one-number-nobody-has-measured.md`](2026-12-30_memory-notes/one-number-nobody-has-measured.md) | 22:58Z |
| [`ee-map-of-known-physics.md`](2026-12-30_memory-notes/ee-map-of-known-physics.md) | 22:58Z |
| [`check-electron-fold-noise.md`](2026-12-30_memory-notes/check-electron-fold-noise.md) | 22:59Z |
| [`one-tile-aperiodic-order.md`](2026-12-30_memory-notes/one-tile-aperiodic-order.md) | 22:40Z |
| [`calibrate-or-calculate-sweep.md`](2026-12-30_memory-notes/calibrate-or-calculate-sweep.md) | 22:56Z |
| [`walk-of-2026-12-30.md`](2026-12-30_memory-notes/walk-of-2026-12-30.md) | 22:32Z |
| [`hardware-design-space.md`](2026-12-30_memory-notes/hardware-design-space.md) | 22:26Z |

## 8. What this replaces in part 1's index

- Sections 2, 3 and 4 there call the check of step 6 under way. It's settled.
- Section 4 there names build `4293abd22d5d` of the sweep. The newest is `85425acfe62b`.
- Section 5 there counts 101 folders of checks. With step 6's it's 102.
- The open point on the electron and light's noise is still open, and it's a different one now (section 3 here).

**Still not checked, or not settled:** section 3 here, the sweep's bench as changed at 22:51Z, the author's sum on folds, the reviews of the geometric Langlands and the sphere packing proofs, and the counts on 16 lines in the razor table and in "local or bulk".

## 9. Left out

By the same rules as [in part 1](../2026-12-30_project-record/INDEX.md#8-left-out-and-where-it-is), and still in the project's shared folder: 136 programs and printouts of the readers of the two checks, the tables of the new build (they can be built again), the word-for-word chat log of the walk of December 30, and the texts of the project's pages. No file was changed in copying.

## 10. The repository's own checks

The same three as in part 1, run with both folders in place, before the commit:

- **Links in notes:** no gating error, and no warning from this folder.
- **Provenance stamps:** no gating failure.
- **Frozen lines:** it stops at the same long name of December 25 as before. With such names counted as "no such file" it reports the same 44 lines in seven notes of that day, and none here.
