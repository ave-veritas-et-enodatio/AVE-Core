# Rerun and compare: notch, onekind, byitself, gain

Ran copies in WORK/rerun with one BLAS thread, numpy 2.5.3, scipy 1.18.1. Saved outputs were moved to WORK/saved first.
Match rule: relative 1e-6; differences below 1e-8 absolute are counted as noise and reported apart.
Machine time was about 63 minutes. Originals were not written to. matplotlib is absent, so no picture script was run.

## notch

| Commands (nt_voxel.py) | Saved files | Rerun | Result |
|---|---|---|---|
| swap, ports, levels x4, fill, net, stranger, seats, many x2, sky | 13 | 13 | identical |
| straight x4, medium x2 | 6 | 6 | identical |
| angle x23, hold x19 | 42 | 42 | identical |
| all | 61 | 61 | 934 fields, no difference |

## onekind

| Commands (ok_voxel.py, ok_weak.py) | Rerun | Not rerun | Result |
|---|---|---|---|
| all except star_1_* and together_* | all | none | identical |
| star 1 <angle> | all but 8 | 45, 50, 65, 7.5, 70, 75, 82.5, 97.5 | identical |
| together <angle> | 4 (0, 75, 120, 180) | 15 angles | identical |
| all | 109 of 132 | 23, for time | 3839 fields, no difference |

## byitself

| Commands (bi_run.py) | Rerun | Result |
|---|---|---|
| signs, counts x2, first x2, closed 2 (both, plain, turning, own) at 4, 1.5 | 9 | identical |
| floor turning 4 1.5 | 1 | match; 2 fields differ only below 1e-8 |
| open star 60 | stopped at 530 s on one core | could not check |
| sum (all), instep, named, open (rest), closed (rest), bi_patch, bi_check | 0 | could not check |
| all | 10 of 69 | |

Most headline figures of byitself.md rest on outputs that were NOT rerun (sums, the other closed nets, open, instep, patches, named).

## gain

| Script | Output | Result |
|---|---|---|
| gn_walls.py | walls.json | identical |
| gn_paper.py | paper.json | identical |
| gn_link.py | link.json | 27 fields differ, relative up to 8.1e-6 (gain of the weight, link over slope); no printed figure of the note changes |
| gn_check.py | check.json | 14 fields differ, relative up to 8.3e-6; two printed figures of ripple.md change (F1). Second rerun equal to the first |

## Figures of the result notes against saved outputs

Each note was regenerated from the SAVED outputs with its own mknote script (output into WORK/notes) and diffed.

| Note | Differences from the printed note |
|---|---|
| notch.md | only 5 source line numbers |
| onekind.md | only 6 source line numbers |
| byitself.md | 1 source line number; the paragraph "Worked again from other random starts" is supplied to the script as a text file (F2) |
| ripple.md | none |

The line numbers differ because src's WHERE-IT-STANDS has grown. For notch, onekind and byitself each, a commit of ave-core exists at which all cited lines of that file are right. Not counted as a fault.

The generator fills placeholders only; hand-written numbers in "In short" were traced apart: onekind "about a third" (counts.json 0.165+0.165) and "56 degrees" (star_1_56); ripple "240" (paper.json 239.7), "0.12, 0.25" (paper.json), "four or fourteen" (walls.json), nepers (walls.json); notch "13 figures" (levels_*.json, 4e-14). All agree. The measured rates in ripple section 3 are typed into gn_paper.py and gn_mknote.py from a publication, which was not checked.

## Faults

| Id | Severity | Where | What |
|---|---|---|---|
| F1 | low | ripple.md line 72 and line 79 | "0.9998" (25 per cent row) reruns to 0.9997; "to 10 parts in a million" reruns to 2 parts in a million. Saved output and note agree; the rerun does not. Cause not established (values are near solver accuracy, by appearance). Q843 verdict unaffected |
| F2 | medium | byitself.md section 10 | "agree to 1e-7 hop, the largest patch to 4e-6, the openings to 4e-4": no saved output of the second runs; not traceable. Not an "In short" figure |

## Fixed lines quoted against test notes

| Note | Lines | Quoted | Word for word |
|---|---|---|---|
| notch | 9 | 9 | 9 |
| onekind | 9 | 9 | 9 |
| byitself | 8 | 8 | 8 |
| ripple | 7 | 0 | nothing to compare: the result note gives verdicts in its own words |

The src/preregs copies of notch, onekind, byitself equal the files at their Prereg-commit.

## Could each line have failed (from the test note's own "known by head" section)

| Line | Verdict in note | Could it have failed |
|---|---|---|
| Q453 | holds | No: algebra of turns (standard) |
| Q454 | holds | No: finite count already argued by head |
| Q455 | holds | Mostly no: published algebra (Ryu 2008); tests script and reading |
| Q456 | holds | Mostly no: numbers were worked by hand beforehand |
| Q457 | fails | Yes |
| Q458 | holds | Yes: only a rough estimate beforehand |
| Q459 | fails | Yes |
| Q460 | holds | Yes |
| Q461 | holds | No: arithmetic |
| Q462 | holds | Hardly: test note says so |
| Q463 | holds | Yes, weakly: hand estimate pointed the same way |
| Q464 | holds | Yes, weakly: the simple sum already gave 120 degrees |
| Q465 | holds | Yes, weakly: the simple sum already gave the answer's size |
| Q466 | fails | Yes |
| Q467 | fails | Yes |
| Q468 | fails | Yes (standard for solids; depends on the reading) |
| Q469 | holds | First part no (carried over); stiffness part yes |
| Q470 | holds | No: worked by hand, script is a check |
| Q471 | holds | Yes, though the sign was known on two small systems |
| Q472 | holds | Partly: sign at weak swap known by hand |
| Q473 | holds | Yes |
| Q474 | fails | Yes |
| Q475 | holds | Yes for the window; the sign at weak swap was known by hand |
| Q476 | fails | Yes |
| Q477 | holds | Yes for the path; both end points were known from 9CH |
| Q478 | fails | Yes |
| Q843 | holds | Yes for how far (slope rule itself is standard) |
| Q844 | holds | Partly: form known; author had seen the layer's front factor |
| Q845 | holds | No: formula by head |
| Q846 | holds | Yes: no second window was not checked beforehand |
| Q847 | holds | No: arithmetic |
| Q848 | fails | Numbers no (standard); the last clause did fail |
| Q849 | fails | Numbers no (standard, arithmetic); the last clause did fail |
