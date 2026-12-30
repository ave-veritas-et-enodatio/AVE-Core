# Calibrate or calculate: how this folder works

What it's for: Grant's sweep. For every kind of vacuum material and each of the 26 numbers of known physics, does it have to be measured, or does the material's drawing give it, and why? `result.md` has the answer, `criterion.md` the rule, `assumptions.md` what was baked in and what happens without it. For one kind's three lists (measure, calculate, trim) in the terminal: `python3 answer.py ours`. What stands and what runs, for every field, wave and kind: `python3 flow.py`. The page: https://claude.ai/artifact/2fTBHyjsxH6ZHxdnRfmZD8

One command rebuilds everything: `python3 build.py` (some 2 minutes; needs Python with numpy and scipy, and gcc). If only the page changed it takes a few seconds. If nothing changed it says so and stops.

It first takes copies of the hardware map (five files: `cells.tsv`, `local-bulk.tsv`, `marks-by-reading.tsv`, `counts.tsv`, `lines-as-measured.tsv`) and of the particle circuits into `laws/` (`snapshot.py`), so that nothing moves under it. BUILD AGAIN WHENEVER THE MAP MOVES. Then it reads the criterion, today's measured values, one file for each material and the sky fits, grades every material, tries all combinations, turns the eleven assumptions off, runs the twenty-one tests, lists every mark that moved since the last build and writes `out/`. A copy of each build stays in `builds/`, with a line in `builds/log.tsv` that says what had changed.

## To change the rule
1. `criterion.json` has the numbers of the rule: what counts as a move, how near a hit has to be, which four values set the units, the size quoted for parts, whose law answers, and since version 7 the mark of the list that says at which reading each number is asked (`meters`; the list is `METER` in `thelist.py`, and T12 fails if one is changed without the other). `criterion.md` has the rule in words. Change both, raise the version, and write down what you expect BEFORE you build.
2. `python3 build.py`. It prints every mark that moved. If one of the page's own sentences no longer holds, it prints that, too, and the page says so at the top. The build stops if a sentence for the page has a hole in it.
3. To try a rule without keeping it: `python3 build.py --criterion other.json --out /tmp/try --force`.
4. If you typed a value anew, or put one in, name it: `python3 typed.py` lists what differs from the list as somebody else last read it, and `python3 typed.py name 'why'` writes the change down with its reason. Until then T1 fails.
5. `python3 trybreaks.py` breaks the sweep on purpose in sixty-nine ways and writes `breaks.tsv` (some 2 and a half minutes: the untouched nets are worked out once for all breaks, and a net or a program that a break changes is worked out anew). All lines have to say ok. With a word behind it (`share`, `coil`, `link`, `bare`) it runs only those and writes nothing.
6. The page quotes `breaks.tsv` and says so if it's from an older version. So run the breaks before the last build.
7. Update the page with `out/index.html` and `out/data.json`.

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
| Two orders without repeats, built in the sweep's form, and a grid of four like directions with 24 links | one tile | candidates for a next version. That thread ran the twenty-one tests of version 8 on both, in a copy of its own: 16 pass, 2 hold by hand, 3 can't be run, none fails. Their marks are that thread's own. With links to nearest neighbors only, an electron with the plain step rule isn't sound on the 24, and such links could be at most 2.1 to 2.4e-27 m long (that thread, 22:18 UTC, after the audit's check) |
| One burst can't limit the split of light's two waves | one tile and the audit | taken in at 19:28 UTC, see `criterion.md` under version 7 |
| The bench picked how far out it reads a ring's field by the net's NAME, and took as many steps for every net | one tile, by running nets of its own on it | taken in at 22:50 UTC. The bench now reads all of that off the net, and T9 holds one net against itself, drawn twice. A net of yours can go on it as it is: `tests.did(net)` |
| A material's properties first, sixteen sentences, two missing coil forms, nine breaks that slipped through | the audit's check of version 5 | version 7 |
| Wordings of the ten lines, digits against the map's own words, a second count of all boxes, a check sum on the sky fits, a list of all that's typed by hand | the audit's check of version 7 | version 8 |
| Wheels in pairs, and streams that run out of room (sheets M9 and M9b) | SPICE circuits | version 8, `rates` and `crawl` in `flow.py` |
| Three levels: the parts travel, the parts stay and hand something on, only a phase runs (framing 102, "What moves, and what gives?") | framings | version 8, `flow.py` |
| The pair rule by another road, and what else it rests on: one and the same charge feels both fields. Hidden twins of light don't get round it. A jelly that can't be squeezed at all has light's two waves, too | framings | version 8, `films()`, `hidden()` and `jelly()` in `flow.py` |
| The conditions of the pair rule, the sink's stream as a picture for a mass's pull, light as strain and flow at once, a level for each of the eight waves, what an electron's turning is and isn't, and seventeen points in all | the audit's check of the new part | version 8, `criterion.md` under "The independent check of the new part", `films(mirror=True)`, `rings()` and `gyrators()` |
| Twelve last wordings: a level that sags pulls together though it's a strain, two drains push apart if they let go of the push of what they swallow, layers in place of levels, whose energy the drag's number is | the audit, two fresh readers of the changed text | version 8, `criterion.md` under "The text settled", `drains()` in `engine/still.py` |
| Capacitors tied by resistors and windings never ring | SPICE circuits | version 8, in words |
| Which reading each number is asked at, trims that nobody tested, cubes that were never held against their shape | the audit's check of version 6 | version 7. Not taken: color on our voxels as open, because it's asked at bursts there |
| A there-and-back test for a duality | Langlands | belongs to the particle circuits, not asked here |
| "Fixed by a question" as a third mark | sphere packing | waits for Grant's word |

## Where things are
| File | What it holds |
|---|---|
| `criterion.md`, `criterion.json` | the rule in eight versions, each written before it was run, and what came of every expectation |
| `thelist.py` | the four units, the 26 numbers, the exact ones, color's angle and the 17 that follow, each with its value, source, geometric reason, the reading behind it, the law it was read through and whether it could settle. `METER` says at which of the spec's 70 readings each number is asked, `LEANS` why there if it has none of its own |
| `materials/` | one file for each kind of vacuum, all with the same fields |
| `golden.py` | ten real materials with known answers and their misses by name and size, to test the tester |
| `answer.py` | for each kind what to measure, what to calculate, what to trim by hand and what was picked, each with its reason in the geometry. `TRIMS` puts a name to every trim that the map counts |
| `atrest.py` | does each material stay at the size it was drawn with (T18) |
| `flow.py` | strain or flow (T21): nine still fields, twenty pictures of a medium, eight waves and the layer in which each swings, the three layers (the parts, what they hand on, the phase), what each kind has for each field, who pays, and the comparison that strikes a picture. `FITS` and `WAYS` are what was written down beforehand |
| `typed.py`, `typed.tsv`, `typed-changes.tsv` | every number and every short word that somebody typed by hand, 8,009 of them as the reader of version 7 saw them, and each change since with its reason. T1 holds the folder against it. It says that something was changed, not which of the two is right. After somebody else has read everything: `python3 typed.py read 'by whom'` |
| `recount.py` | all boxes counted a second time from the map's own file, with a list of its own. T8 holds the two together |
| `regime.py` | each kind's regime: which of the spec's readings it meets, and which of the kind's new numbers can be read there. A new number needs an entry in `READ_AT`, or T1 fails. `READS` is what was written down beforehand, and T20 holds the two together. `VALUES` has every kind's own values and what they are a second time, and `said()` reads the digits of a trim in the map's own words. `PATTERNS` are effects that need no reading first |
| `switches.py` | the eleven assumptions, what turning each one off shows and can't show; the dark part in words |
| `claims.py` | eleven claims in print, and what AVE-Core's page on form and value says |
| `engine/software.py`, `vacuum.py` | known physics as a program: from a material's settings to all the numbers |
| `engine/raw.py` | why there are 26: the 78 raw settings of known physics in its usual way of writing, and the 52 that only rename copies |
| `engine/sweep.py`, `grade.py`, `judge.py`, `combos.c` | the table of moves, the verdicts, whose law answered, all combinations |
| `engine/nets.py`, `round_parts.py` | the benches: a net of parts with light and a held charge on it, and every wall and seam held against its own shape, how wide a part may be by the Crab nebula's electrons (`crab()`), and round parts that bump (from the gas-proof thread) |
| `engine/still.py` | the still bench: a held charge, a held ring, a wave, run backward, read with the names traded, two like sources, two drains, two rings, a net of gyrators in place of coils, a level in the net, six ways to stretch space |
| `engine/readings.py` | the 26 said as readings of a meter |
| `engine/assume.py`, `ladder.py`, `settle.py` | assumptions off, one sort of part for all, where a setting would come to rest |
| `engine/circuits.py`, `laws/` | the particle circuits as a law, and the copies that a build works from |
| `sky/` | dark energy as seventeen circuit forms next to two yardsticks, fitted to public tables (`second.py` has the coils that remember), and dark matter as a response. `fits.json` carries a check sum, so run `sky/fit.py` again if you change it |
| `tests.py`, `trybreaks.py`, `breaks.tsv` | the twenty-one unit tests, and what trips them |
| `out/boxes.tsv`, `own-values.tsv`, `tests.tsv`, `sweep.json` | every mark, every own value, every test |
| `history/` | the write-ups of versions 1, 5, 6 and 7. `version7/whole-folder/` and `version6/whole-folder/` (shared folder only) are those versions as their checks read them. In `version5/` lie the same sweep with the map's marks as their first check had them, and in `version5/whole-folder/` everything as it stood at 17:30 UTC (build 9646e1693e76), which is what the second independent check reads |
