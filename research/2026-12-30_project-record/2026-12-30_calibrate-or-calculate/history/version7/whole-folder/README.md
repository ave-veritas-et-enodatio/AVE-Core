# Calibrate or calculate: how this folder works

What it's for: Grant's sweep. For every kind of vacuum material and each of the 26 numbers of known physics, does it have to be measured, or does the material's drawing give it, and why? `result.md` has the answer, `criterion.md` the rule, `assumptions.md` what was baked in and what happens without it. For one kind's three lists (measure, calculate, trim) in the terminal: `python3 answer.py ours`. The page: https://claude.ai/artifact/2fTBHyjsxH6ZHxdnRfmZD8

One command rebuilds everything: `python3 build.py` (some 90 seconds; needs Python with numpy and scipy, and gcc). If only the page changed it takes a few seconds. If nothing changed it says so and stops.

It first takes copies of the hardware map (five files: `cells.tsv`, `local-bulk.tsv`, `marks-by-reading.tsv`, `counts.tsv`, `lines-as-measured.tsv`) and of the particle circuits into `laws/` (`snapshot.py`), so that nothing moves under it. BUILD AGAIN WHENEVER THE MAP MOVES. Then it reads the criterion, today's measured values, one file for each material and the sky fits, grades every material, tries all combinations, turns the eleven assumptions off, runs the twenty tests, lists every mark that moved since the last build and writes `out/`. A copy of each build stays in `builds/`, with a line in `builds/log.tsv` that says what had changed.

## To change the rule
1. `criterion.json` has the numbers of the rule: what counts as a move, how near a hit has to be, which four values set the units, the size quoted for parts, whose law answers, and since version 7 the mark of the list that says at which reading each number is asked (`meters`; the list is `METER` in `thelist.py`, and T12 fails if one is changed without the other). `criterion.md` has the rule in words. Change both, raise the version, and write down what you expect BEFORE you build.
2. `python3 build.py`. It prints every mark that moved. If one of the page's own sentences no longer holds, it prints that, too, and the page says so at the top. The build stops if a sentence for the page has a hole in it.
3. To try a rule without keeping it: `python3 build.py --criterion other.json --out /tmp/try --force`.
4. `python3 trybreaks.py` breaks the sweep on purpose in thirty-eight ways and writes `breaks.tsv` (some 60 seconds). All lines have to say ok. With a word behind it (`share`, `coil`, `link`, `bare`) it runs only those and writes nothing.
5. Update the page with `out/index.html` and `out/data.json`.

## To swap the law
`"law"` in `criterion.json` is `known`, `own` or `circuits`. A build shows all three side by side in any case. Another law goes in like `engine/circuits.py`: a file with settings and a function that gives observables.

## To add a material
Copy a file in `materials/`, fill in every field, add it to `kinds.py`, rebuild. A missing field stops the build. A new law of its own goes into `law`, and `asked` names which of the 26 its own drawing answers, with the bench or the source.

## What other threads offered, and where it's asked
| Offer | From | Where it stands |
|---|---|---|
| Turn everything round | gas proof | line 1 of the spec, and switch A8 |
| How far does light get before it's lost? | gas proof | line 1, and switch A8 |
| Until when does a law hold? | gas proof | switch A2, tests T17 and T18 |
| The start is a setting, too | gas proof | dark energy as a coil (its level is a value at the start), and line 16 |
| Loops: light on a net needs two free ones in each part | gas proof | withdrawn by that thread: closest packing has five loops and still two waves like light. In its place it offered the next line |
| Waves that start from nought: coils that a slow wave drives, less coils that a steady pattern drives | gas proof | T9 since version 6. The count needs no strength and no size. My own count could only ever say two or three |
| Light on a standing net whose walls and seams go by shape is proved, not only computed (Nicolaides and Wang 1998, Math. Comp. 67, 947; Chung, Du and Zou 2003, SIAM J. Numer. Anal. 41, 37) | gas proof | the bench of T9 stays needed. The later proof wants pyramids with sharp angles only, and Kelvin's cells have some at exactly 90 degrees. That thread read an abstract and a report, not the proofs |
| No answer hidden inside the reading | gas proof | T12, and the column "read through a law" in `thelist.py` |
| Thin argon | gas proof | tenth real material in `golden.py`, corrected at 17:25 UTC: it has to show misses, because its atoms are soft |
| The voltage at a held charge, 0.2527310 and 0.2842979 | sphere packing | T9 |
| Light's noise on cubes, 2.387602 | sphere packing | T10 works it out again on the bench |
| Light's lag for short waves, 5/384, 7/384 and 19/1152 on Kelvin's foam, 1/12, 1/24 and 1/36 on cubes | sphere packing | T9 since version 6. I had left it out because I thought that it catches nothing more, and that was wrong: it alone saw coils of the wrong share |
| A wire on the wrong voxel, walls of the wrong share, coils of the wrong share | sphere packing | caught by T9, see `breaks.tsv`. To end that row, T9 also holds every wall and seam against its own shape, worked out again by another program |
| An order that never repeats | one tile | a trick on neat rows, with the shares that come with the order (0.382, 0.528, 0.618, 0.764) and with its sliding held still by hand to 18 digits |
| A cure for seams: capacitor as wall area over distance, coil as loop area over the seam's length | one tile | taken in version 7. An even slide then does nothing to long waves |
| Two orders without repeats, built in the sweep's form, and a grid of four like directions with 24 links | one tile | candidates for a next version. Their marks are that thread's own, and nobody has read them |
| One burst can't limit the split of light's two waves | one tile and the audit | taken in at 19:28 UTC, see `criterion.md` under version 7 |
| A material's properties first, sixteen sentences, two missing coil forms, nine breaks that slipped through | the audit's check of version 5 | version 7 |
| Which reading each number is asked at, trims that nobody tested, cubes that were never held against their shape | the audit's check of version 6 | version 7. Not taken: color on our voxels as open, because it's asked at bursts there |
| A there-and-back test for a duality | Langlands | belongs to the particle circuits, not asked here |
| "Fixed by a question" as a third mark | sphere packing | waits for Grant's word |

## Where things are
| File | What it holds |
|---|---|
| `criterion.md`, `criterion.json` | the rule in seven versions, each written before it was run, and what came of every expectation |
| `thelist.py` | the four units, the 26 numbers, the exact ones, color's angle and the 17 that follow, each with its value, source, geometric reason, the reading behind it, the law it was read through and whether it could settle. `METER` says at which of the spec's 70 readings each number is asked, `LEANS` why there if it has none of its own |
| `materials/` | one file for each kind of vacuum, all with the same fields |
| `golden.py` | ten real materials with known answers and their misses by name and size, to test the tester |
| `answer.py` | for each kind what to measure, what to calculate, what to trim by hand and what was picked, each with its reason in the geometry. `TRIMS` puts a name to every trim that the map counts |
| `atrest.py` | does each material stay at the size it was drawn with (T18) |
| `regime.py` | each kind's regime: which of the spec's readings it meets, and which of the kind's new numbers can be read there. A new number needs an entry in `READ_AT`, or T1 fails. `READS` is what was written down beforehand, and T20 holds the two together. `PATTERNS` are effects that need no reading first |
| `switches.py` | the eleven assumptions, what turning each one off shows and can't show; the dark part in words |
| `claims.py` | eleven claims in print, and what AVE-Core's page on form and value says |
| `engine/software.py`, `vacuum.py` | known physics as a program: from a material's settings to all the numbers |
| `engine/raw.py` | why there are 26: the 78 raw settings of known physics in its usual way of writing, and the 52 that only rename copies |
| `engine/sweep.py`, `grade.py`, `judge.py`, `combos.c` | the table of moves, the verdicts, whose law answered, all combinations |
| `engine/nets.py`, `round_parts.py` | the benches: a net of parts with light and a held charge on it, and every wall and seam held against its own shape, how wide a part may be by the Crab nebula's electrons (`crab()`), and round parts that bump (from the gas-proof thread) |
| `engine/readings.py` | the 26 said as readings of a meter |
| `engine/assume.py`, `ladder.py`, `settle.py` | assumptions off, one sort of part for all, where a setting would come to rest |
| `engine/circuits.py`, `laws/` | the particle circuits as a law, and the copies that a build works from |
| `sky/` | dark energy as sixteen circuit forms next to two yardsticks, fitted to public tables (`second.py` has the coils that remember), and dark matter as a response |
| `tests.py`, `trybreaks.py`, `breaks.tsv` | the twenty unit tests, and what trips them |
| `out/boxes.tsv`, `own-values.tsv`, `tests.tsv`, `sweep.json` | every mark, every own value, every test |
| `history/` | the write-ups of versions 1, 5 and 6. `version6/whole-folder/` (shared folder only) is version 6 as the third check read it. In `version5/` lie the same sweep with the map's marks as their first check had them, and in `version5/whole-folder/` everything as it stood at 17:30 UTC (build 9646e1693e76), which is what the second independent check reads |
