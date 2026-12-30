# Calibrate or calculate: what the sweep found (version 5)

2026-12-30, 17:15 UTC, by the thread "Build calibrate-or-calculate sweep of materials" (Claude). Build 9646e1693e76 of 17:29 UTC. On the 26 it has the same boxes as version 4. Paper and scripts only: no try spent, nothing changed in AVE-Core, no engine run.
Whose: the sweep is Grant's (typed 13:13 and 13:15 UTC; widened by 14:33 to 14:35 and 15:03 UTC, all quoted in `criterion.md` and `assumptions.md`). The rule is Claude's, and Grant hasn't ruled on it.
Checked: the core of version 1 and its baked-in assumptions, by another Claude (`/mnt/project-files/independent-audit/calibrate-or-calculate-2026-12-30/` and `assumptions-2026-12-30/`). Everything from version 2 on, the dark part, the settling, T14 to T18 and the regimes: by nobody yet. The map's new marks have been checked by another Claude (16:57 UTC), and it's being settled which of them change. What hangs on that stands below. By a person: nothing.
The page: https://claude.ai/artifact/2fTBHyjsxH6ZHxdnRfmZD8 (click any box to read why). How to rebuild: `README.md`. The first version's write-up: `history/result-version-1.md`.

## In short
1. NONE OF THE 26 NUMBERS IS CALCULATED on any kind of vacuum: not on the eight kinds, not on the four that are out, not on the fourteen metamaterial tricks. No set of them gives another one, in any of 67,108,864 combinations.
2. FOR MOST BOXES THAT WAS FORCED. Of the 108 boxes that say "calibrate", 52 are known physics itself, 38 only borrow its law, and that law brings its settings along. 18 were put to a kind's own drawing: 14 on neat rows, 2 on our voxels, 1 on only readings, 1 on flashes. Each time the drawing left a setting free. So the sentence to quote is "nobody has shown one", and not "it can't be".
3. EVERYTHING HERE IS CONSISTENCY. No compression, no prediction.
4. KNOWN PHYSICS ITSELF LEAVES TWO OF THE 16 LINES OPEN: why galaxies pull harder than the matter we see, and why more matter than antimatter is left. Every kind has these two open, so that's where a material could have something of its own to say.

5. EACH KIND HAS A REGIME NOW, the bulk of known physics that runs on it without a clash. Ours keeps 13 of the 16 lines, nine of them by hand. Neat rows keep 11, two of them by hand. These two are the only ones that could make a prediction, and only after their new numbers have been read once.

## The three words, kind by kind
Counted are the 16 lines of the spec, seven ratios that nature keeps exactly, and three tests (does it look the same near a mass, does its dark energy fit the sky, does it stay at the size it was drawn with).

| Kind | Runs | By hand | Open | Fails | To calibrate | Not worked out | No place | New numbers of its own |
|---|---|---|---|---|---|---|---|---|
| Smooth space | 22 | 2 | 2 | 0 | 26 | 0 | 0 | 0, very likely 1 for gravity |
| Links laid on a space that's there | 23 | 1 | 2 | 0 | 26 | 0 | 0 | 0, very likely 1 for gravity |
| Neat rows with depth | 13 | 4 | 9 | 0 | 14 | 12 | 0 | 2, and one more if the weak force closes with a Higgs on each part |
| Our voxels | 8 | 15 | 2 | 1 | 15 | 0 | 11 | 6 (4 at the depth of the others) |
| Only readings | 8 | 5 | 13 | 0 | 13 | 13 | 0 | 2 |
| Flashes | 5 | 2 | 18 | 1 | 1 | 25 | 0 | 2 |
| Links with nothing under them | 18 | 1 | 5 | 2 | 13 | 12 | 1 | 1 or 2 |
| Strings on a rolled-up shape | 16 | 5 | 5 | 0 | 0 | 26 | 0 | not shown |

This doesn't rank the kinds. A kind with little to calibrate is mostly one that nobody has worked out.

## The regime of each kind
A prediction is a digit or an effect that nobody has measured. It needs a declared regime in which every unit test passes (the coordinator's words, and Grant's "Those work" of 15:03 UTC). So take out every line of the spec that is open or fails on a kind, or that has an exact ratio or a test under it that is open or fails. What's left is its regime.

| Kind | It leaves out, besides 15 and 16 | Lines left | By hand | New numbers with a reading in it | Could it make a prediction? |
|---|---|---|---|---|---|
| Smooth space | nothing | 14 | 1 | very likely 1 | about gravity at short distance only, and nobody has the size |
| Links laid on a space that's there | nothing | 14 | 1 | very likely 1 | the same |
| Neat rows with depth | 6 the level of empty space, 9 gravity, 11 the weak force | 11 | 2 | 2 of 2 | yes: the distance between rows, what a pair costs |
| Our voxels | 11 the weak force | 13 | 9 | 2 of 6 | yes: a voxel's width, what a pair at a corner costs |
| Only readings | 1, 2, 3, 6, 8, 11, 12 | 7 | 4 | 0 of 2 | not yet, its numbers show only in what it leaves out |
| Flashes | all but 1, 3 and 14 | 3 | 1 | 0 of 2 | not yet, the same |
| Links with nothing under them | 6, 8, 11, 12 | 10 | 1 | 0 of 1 or 2 | not in a universe like ours |
| Strings on a rolled-up shape | 6 | 13 | 5 | not shown | nobody has shown what it has of its own |

Three places lie outside for all: fields strong enough to make pairs, behind a black hole's edge, and waves as short as one part. Lines 15 and 16, the extra pull in galaxies and the leftover matter, are open everywhere, on known physics itself, too.
How it would go: the first readings are used up in setting the new numbers. A fast electron that misses light's pace by a hair sets how wide a part is. Light's own pace for short waves sets what a pair costs. Only what comes after them can fail, and that would be the prediction. None of these has been seen. All there is are upper limits.
What it rests on: the map's marks, and a list of which reading each new number needs (`regime.py`), which is mine.

## If the map's marks are read otherwise
Another Claude has checked the map's marks (`/mnt/project-files/independent-audit/meter-readings-and-grades-2026-12-30/CHECK.md`, 16:57 UTC). It would change 21 of the 112 boxes, some of them only if the map's grading rule is read one way, and the thread that keeps the map is settling that. So the whole sweep was built twice more with those changes (`otherwise.py`, the list is in `marks-otherwise.tsv`), once with the rule read kindly and once strictly:

| | As the map has it | Read kindly | Read strictly |
|---|---|---|---|
| Boxes changed on the map | | 11 | 19 |
| Of the 26 calculated, on any kind | 0 | 0 | 0 |
| Boxes to calibrate, not worked out, without a place | 108, 88, 12 | 97, 99, 12 | 97, 99, 12 |
| Tests of the sweep that fail | 0 | 0 | 0 |
| Kinds that could make a prediction | rows, ours | rows, ours | rows, ours |
| Lines left on our voxels (by hand) | 13 (9) | 12 (7) | 12 (9) |
| Lines left on neat rows (by hand) | 11 (2) | 10 (2) | 9 (5) |
| Lines left on links with nothing under them (by hand) | 10 (1) | 8 (2) | 8 (4) |
| Lines left on flashes | 3 | 3 | 1 |
| On smooth space, links laid on it, strings, only readings | 14, 14, 13, 7 | the same | the same |

So the answer on the 26 doesn't hang on it. The eleven boxes that move are all on links with nothing under them: every weight but the electron's goes from "calibrate" to "not worked out". What our voxels and neat rows lose is line 1, because nobody has shown that new parts leave old light and a lone electron alone.

## The same sweep with another law
| Law | Calibrate | Calculated | Not worked out | No place |
|---|---|---|---|---|
| Known physics' law wherever a kind has none of its own | 108 | 0 | 88 | 12 |
| Only a kind's own law | 70 | 0 | 126 | 12 |
| The particle circuits (draft 0.2.1 of the thread "Map known physics onto electrical engineering") in place of the borrowed one | 80 | 0 | 116 | 12 |

The circuits read 7 of the 26: 1/137, the electron, the 174 GeV, the weak force, color, the muon, the tau. All 7 come out "calibrate", because the circuits are known physics in other words.

## The eleven baked-in assumptions, in the order in which they're worth challenging
1. Known physics' own law holds down at the parts. It decided most answers.
2. Gravity reads a steady level. If it answers to changes only, dark energy's level becomes a value at the start, and nothing measured changes.
3. Every particle has a setting of its own. With one sort of part for all, ten of the twelve weights hang on the electron's and the muon's. Nine can be tested, none hits, and the misses are what dice would give (0.31 of a rung, dice 0.29).
4. A setting stays where we put it. Could it settle by itself? A size: nowhere, without a second length. A strength: never in between, it runs to an end. An angle: always somewhere, as a rule at special places, and the mixing angles that are read aren't there, but for one (45°). A level: not without a trim. So settling explains the 27th number, color's angle, and none of the 26.
5. The rest: 26 is the whole list, one speed of light everywhere, the 26 never change, a part is 1e-31 m wide, nothing gets lost, three directions, the quantum rule. Each one is on the page with what turning it off shows, what has been measured, and what the switch can't show.

LIGHT'S SPEED, Grant's example. It already is local: near a mass everything turns in step, and no pure number moves by more than 4e-7 of the depth's effect on any kind that has a law. The sweep couldn't have found that by itself, because light's speed went in as a unit. What differs is who keeps the settings in step: the drawing does it on smooth space, links, strings and only readings, nobody knows who does it on neat rows and flashes, and on our voxels it's by hand. The costly part of the assumption is ONE TOP SPEED FOR ALL PARTICLES: without it known physics has 46 more numbers (hep-ph/9812418), and none has been seen.

## The dark part as a back reaction (Grant's question)
DARK ENERGY as twelve circuit forms with the growth of space as the current, each fitted to DESI's 13 distances with three numbers of the early sky, alone and with three sets of supernovae. Chi squared next to a steady level:
| Form | Worse by | So |
|---|---|---|
| Coil: back-EMF proper, answers to changes only | 0 | the same law, the level is a value at the start |
| Transformer: mutual inductance between dark matter and dark energy | 3.1 to 4.6 better | allowed, 1.8 to 2.2 errors from nought |
| Mutual inductance with all that light will ever reach | 22.9 to 48.2 | out |
| The same with all that the vacuum has seen so far | 98 to 137 | out |
| The same with all that light has reached | 1,013 to 1,447 | out |
| Resistor: goes with the pace | 209 to 281 | out |
| Motor at full back-EMF, or a coil's energy: goes with the pace squared | 7,774 to 8,697 | out |
| Leaky coil | 0.4 better to 0.9 worse, but only with a third more matter than is seen to clump, else 278 to 464 | out |
| Friction in the dark matter | 287 to 426 | out |
| Lumps | 49 to 78 | out |
Two yardsticks: a battery that sags evenly fits 0.3 to 1.7 better, one that sags and changes 7.9 to 10.7 better, with one and two numbers more.
DARK MATTER as a response without a memory fits galaxies (the threshold reads 1.20 ± 0.24e-10 m/s², light's speed times the pace of space over 2π is 1.04 to 1.13), and fails at clusters, at the Bullet Cluster and in the oldest light. Ordinary mutual induction is a million times too weak. With a memory it can fit: the best known case is an angle that came to rest and still rings (the axion, known physics, not found). Then its amount is a value at the start. At the Bullet Cluster it would have to pull hard close to the galaxies and hold 2 to 5 times the field energy of all visible matter, and nobody can say what charged it.
What this rests on: Einstein's law of growth is borrowed for every form, and the distances were read through the same law.

## What follows from what
17 other numbers follow. 2 need the units only, 10 say their inputs over again, 1 has never been read, 4 are checks that could have gone wrong: the electron's magnet, the W and the Z (one short sum, 0.15 and 0.11 percent low, so one check and not two), and the proton (1.65 percent low, and color's own reading leaves some 4 percent open).

## The tester and the tests
Ten real materials with known answers go first. Four have a miss, as they should: magnesium oxide, copper, sodium and argon, because their drawing leaves something out.
Eighteen tests, the same for 36 materials. No test of the sweep itself fails. Five results fail against nature, and they belong there: flashes and links with nothing under them on the dark part, an uneven foam that stands still on one exact ratio (one top speed for all) and on the dark part, parts like water molecules on all seven ratios. 41 hold by hand, 200 can't be run or are open.
DON'T QUOTE THE NUMBER OF PASSES (402) AS EVIDENCE. 221 runs on the tricks are copies of the run on neat rows, and 82 of the passes only guard the program.
Nineteen deliberate breaks (`trybreaks.py`, `breaks.tsv`): fourteen that should be caught are caught, three runs with nothing broken stay clean, a find with a name isn't booked as a failure, and neither is a tie with a name that misses.

CORRECTED IN VERSION 5: I had written that light puts the uneven foam out. It doesn't. An electron's own field does, because it's pushed anew wherever voxels differ: the Crab's fastest electrons would fly a third of a millimeter at the most, where 7e14 m are seen (tests 6 and 9). Light and a bare wave get by if the value of each wall follows its shape. The SPICE thread found it.

## Energy
In: nothing, out: nothing, because turning a value on paper moves none.
Stored, and measured: only dark energy, 5.25e-10 J in each cubic meter. It pays for itself. What is one cubic meter now held 1.56e-10 J at redshift 0.5, its own pull has put in 3.69e-10 J since, nothing went out, and there's no gap. As a coil it's the same bill, with the level as a value at the start. As a transformer dark matter pays.
Stored, and not measured: light's own noise, 755,000 J a cube on neat rows and 3.7 million J a voxel on ours, both at 1e-31 m, less or more with matter's waves. NOBODY PAYS FOR IT on any kind that keeps it, nor for new parts or links as space grows.
A setting that settles gives the difference away as heat or as ringing. Nobody names who takes it.
A dark matter that is a lossless loop at the Bullet Cluster: some 1.2e61 J by weight, and nobody has a payer.

## Limits
- It sees only settings that somebody has written down. Both words mean "on this drawing".
- Regime: small signals, no loss, each part a lumped element, waves long against a part, everything in bulk unless a box says local. The dark part is bulk and large.
- For kinds with parts the law is known physics carried down to one part of 1e-31 m, with two rounds of corrections. Other sizes move no mark (`assumptions.md`, A5).
- It doesn't look for new formulas, because that would be a try. Eleven claims in print are listed with what each one picks by hand, among them AVE-Core's 2/9 for the weak force, a miss by 7 errors. The rest of what AVE-Core says about the 26 is "claimed there, not shown there, not tested here".
