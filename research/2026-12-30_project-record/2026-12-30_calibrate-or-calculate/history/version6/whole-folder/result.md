# Calibrate or calculate: what the sweep found (version 6)

2026-12-30, 18:28 UTC, by the thread "Build calibrate-or-calculate sweep of materials" (Claude). Build 6015a27083a9 of 18:27 UTC. Paper and scripts only: no try spent, nothing changed in AVE-Core, no engine run.
Whose: the sweep is Grant's (typed 13:13 and 13:15 UTC; widened by 14:33 to 14:35 and 15:03 UTC, all quoted in `criterion.md` and `assumptions.md`). That meter readings are the pass marks is Grant's pick, too (card, 15:40 UTC). The rule is Claude's, and Grant hasn't ruled on it.
Checked: the core of version 1 and its baked-in assumptions, by another Claude (`/mnt/project-files/independent-audit/calibrate-or-calculate-2026-12-30/` and `assumptions-2026-12-30/`). The hardware map's marks, which decide most boxes, by another Claude, settled at 18:06 UTC (`/mnt/project-files/independent-audit/meter-readings-and-grades-2026-12-30/`). Everything else from version 2 on, the dark part, the settling, T14 to T18, the regimes and the choice of meters: by nobody yet. By a person: nothing.
The page: https://claude.ai/artifact/2fTBHyjsxH6ZHxdnRfmZD8 (click any box to read why). How to rebuild: `README.md`. Earlier write-ups: `history/`.

## In short
1. NONE OF THE 26 NUMBERS IS CALCULATED on any kind of vacuum: not on the eight kinds, not on the four that are out, not on the fourteen metamaterial tricks. No set of them gives another one, in any of 67,108,864 combinations.
2. MOST BOXES ARE NOT WORKED OUT. Of 208 boxes (8 kinds times 26 numbers) 73 say "calibrate", 134 "not worked out" and 1 "no place". Version 5 had 108, 88 and 12. Nothing about nature changed. The pass marks are meter readings now, and a box counts only where somebody has shown that its own meter reads right on that kind.
3. THE SENTENCE TO QUOTE is "nobody has shown one", and not "it can't be". Of the 73, 52 are known physics itself, 9 borrow its law, and that law brings its settings along. 12 were put to a kind's own drawing: 10 on neat rows, 2 on our voxels. Each time the drawing left a setting free.
4. EVERYTHING HERE IS CONSISTENCY. No compression, no prediction.
5. ONE EXACT NUMBER HAS A REASON IN THE SHAPE NOW. That an electron's top speed is light's to 19 digits had to be set by hand on neat rows. The map judges rows whose law treats a step of time like a step along the rows, and four like directions forbid two top speeds. It isn't one of the 26, the likeness is put into the law, and our voxels still need the 19 digits.
6. EACH KIND HAS A REGIME, the readings that it meets. Our voxels meet 46 of 70, twelve of them by a trim. Neat rows meet 41. These two are the only ones that could make a prediction, and only after their new numbers have been read once.

## What changed in the rule, and why
Grant picked meter readings as the pass marks for every kind, so the spec has 70 of them on 16 lines, and a line can run in part. Up to version 5 a number stood or fell with its whole line. Now each number is asked at its own meter: met, then the dial test decides as before; open, then not worked out; missed, then no place. Eleven of the 26 have a reading of their own among the 70. FIFTEEN HAVE NONE: the six quarks, the lightest neutrino and the eight numbers of mixing. They are asked at the readings that their own meters lean on (five quarks at the proton's weight, quark mixing at a muon's life and the proton, neutrino mixing at the swaps, and so on). THAT CHOICE IS MINE. It's `METER` and `LEANS` in `thelist.py`.

## Kind by kind
Trims are settings that have to sit dead on, like a bridge that's nulled by hand. The digits are the map's.

| Kind | Readings met, of 70 | of them trimmed | open | missed | Lines in full, in part | To calibrate | Not worked out | No place | New numbers of its own |
|---|---|---|---|---|---|---|---|---|---|
| Smooth space | 68 | 1 (55 digits) | 2 | 0 | 14, 0 | 26 | 0 | 0 | 0, very likely 1 for gravity |
| Links laid on a space that's there | 68 | 1 (55 digits) | 2 | 0 | 14, 0 | 26 | 0 | 0 | 0, very likely 1 for gravity |
| Neat rows with depth | 41 | not worked out | 29 | 0 | 6, 6 | 10 | 16 | 0 | 2, and one more if the weak force closes with a Higgs on each part |
| Our voxels | 46 | 12 (196 digits at 1e-31 m) | 23 | 1 | 7, 3 | 10 | 16 | 0 | 6 (4 at the depth of the others) |
| Only readings | 7 | not worked out | 63 | 0 | 2, 1 | 0 | 26 | 0 | 2 |
| Flashes | 4 | not worked out | 66 | 0 | 1, 0 | 0 | 26 | 0 | 2 |
| Links with nothing under them | 19 | not worked out | 48 | 3 | 1, 4 | 1 | 24 | 1 | 1 or 2 |
| Strings on a rolled-up shape | 31 | not worked out | 39 | 0 | 4, 7 | 0 | 26 | 0 | not shown |

THIS DOESN'T RANK THE KINDS. Open means that nobody has shown it either way, and few misses can mean few tries.
- To calibrate on neat rows: 1/137, the electron, color, the muon, the tau, and the up, down, strange, charm and bottom quarks. Gravity and the weak force aren't there yet, so dark energy, the bias, the weak force, the Higgs, the top quark, the neutrinos and all mixing wait.
- To calibrate on our voxels: 1/137, dark energy, the electron, the bias, the weak force, the Higgs, color, the muon, the tau and the top quark. The one miss is how often the Higgs' ripple is made. Five quarks wait for a proton, which nobody has shown there, and the neutrinos wait for left halves.
- ALL OF OUR COLUMN HOLDS ONLY WHILE THE VOXELS STAY LAID OUT IN THREE DIRECTIONS, and that isn't shown for good (line 14). Of the 196 digits 134 would fall due on any kind whose parts end at 1e-31 m.
- The one box without a place: dark energy's level on links with nothing under them. In the best-worked case empty space pulls together.

## Where a prediction could come from
A prediction is a digit or an effect that nobody has measured. It needs a declared regime in which every unit test passes (the coordinator's words, and Grant's "Those work" of 15:03 UTC). The regime of a kind is the readings that it meets. A new number of its own can be read there only if the readings are met that its own meter leans on.

| Kind | It leaves out, besides 15 and 16 | In part | New numbers that can be read | Could it make a prediction? |
|---|---|---|---|---|
| Smooth space, and links laid on it | nothing | none | very likely 1 | about gravity at short distance only, and nobody has the size |
| Neat rows with depth | 9 gravity, 11 the weak force | 1, 2, 3, 6, 13, 14 | 2 of 2 | yes: the distance between rows, what a pair costs |
| Our voxels | 1, 8, 14 open; 11 misses | 4, 12, 13 | 2 of 6 | yes: a voxel's width, what a pair at a corner costs |
| Only readings | all but 5, 9, 10 | 9 | 0 of 2 | not yet, its numbers show only in what it leaves out |
| Flashes | all but 10 | none | 0 of 2 | not yet, the same |
| Links with nothing under them | 1, 4, 7, 8, 11, 12, 13 open; 6 and 14 miss | 2, 3, 5, 9 | 0 of 1 or 2 | not in a universe like ours |
| Strings on a rolled-up shape | 6, 8, 13 | 2, 4, 5, 7, 9, 11, 12 | not shown | nobody has shown what it has of its own |

Three places lie outside for all: fields strong enough to make pairs, behind a black hole's edge, and waves as short as one part. Lines 15 and 16, the extra pull in galaxies and the leftover matter, are open everywhere, on known physics itself, too.
How it would go: the first readings are used up in setting the new numbers. A fast electron that misses light's pace by a hair sets how wide a part is. Light's own pace for short waves sets what a pair costs. Only what comes after them can fail, and that would be the prediction. None of these has been seen. All there is are upper limits.
What it rests on: the map's marks, and a list of which reading each new number needs (`regime.py`), which is mine.

## How firm this is
The boxes hang on the map's marks, and those moved twice on December 30. With the marks of 17:49 UTC this version had 74, 133 and 1. The check moved 34 of the 490 marks, and one box followed (dark energy's level on only readings waits for light now). "None is calculated" didn't hang on it either time, and neither did which kinds could make a prediction. A reader who graded five kinds without seeing the marks agrees on 290 of 340, so about one mark in seven would come out another way in other hands.

## The same sweep with another law
| Law | Calibrate | Calculated | Not worked out | No place |
|---|---|---|---|---|
| Known physics' law wherever a kind has none of its own | 73 | 0 | 134 | 1 |
| Only a kind's own law | 64 | 0 | 143 | 1 |
| The particle circuits (draft 0.2.1 of the thread "Map known physics onto electrical engineering") in place of the borrowed one | 70 | 0 | 137 | 1 |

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
Eighteen tests, the same for 36 materials. No test of the sweep itself fails. Five results fail against nature, and they belong there: flashes and links with nothing under them on the dark part, an uneven foam that stands still on one exact ratio (one top speed for all) and on the dark part, parts like water molecules on all seven ratios. 40 hold by hand, 205 can't be run or are open.
DON'T QUOTE THE NUMBER OF PASSES (398) AS EVIDENCE. 214 runs on the tricks are copies of the run on neat rows, and 82 of the passes only guard the program.
Twenty-two deliberate breaks (`trybreaks.py`, `breaks.tsv`): seventeen that should be caught are caught, three runs with nothing broken stay clean, a find with a name isn't booked as a failure, and neither is a tie with a name that misses.
THE BENCH WAS TOO KIND UNTIL TODAY. Three faults had slipped past it, one after the other: a link on the wrong voxel, walls of the wrong share, coils of the wrong share. The sphere packing thread found all three. The bench now reads the voltage at home and light's lag, too, and holds every wall and seam against its own shape, worked out again by another program. And my own count of light's waves could only ever say two or three. It counts by the wiring now, which the gas proof thread offered.

## Energy
In: nothing, out: nothing, because turning a value on paper moves none.
Stored, and measured: only dark energy, 5.25e-10 J in each cubic meter. It pays for itself. What is one cubic meter now held 1.56e-10 J at redshift 0.5, its own pull has put in 3.69e-10 J since, nothing went out, and there's no gap. As a coil it's the same bill, with the level as a value at the start. As a transformer dark matter pays.
Stored, and not measured: light's own noise, 755,000 J a cube on neat rows and 3.7 million J a voxel on ours, both at 1e-31 m, less or more with matter's waves. NOBODY PAYS FOR IT on any kind that keeps it, nor for new parts or links as space grows.
A setting that settles gives the difference away as heat or as ringing. Nobody names who takes it.
A dark matter that is a lossless loop at the Bullet Cluster: some 1.2e61 J by weight, and nobody has a payer.

## Limits
- It sees only settings that somebody has written down. Both words mean "on this drawing".
- Regime: small signals, no loss, each part a lumped element, waves long against a part, everything in bulk unless a box says local. The dark part is bulk and large.
- For kinds with parts the law is known physics carried down to one part of 1e-31 m, with two rounds of corrections. Other sizes move no mark (`assumptions.md`, A5). On our voxels that size needs an electron's step finer than the simplest one along the seams, which asks for under 1.4 to 2.4e-32 m.
- Neat rows follow the version that the map judges. The fourteen tricks and the parts that stretch were worked out on rows with a clock of their own, and they keep the trim of 19 digits.
- It doesn't look for new formulas, because that would be a try. Eleven claims in print are listed with what each one picks by hand, among them AVE-Core's 2/9 for the weak force, a miss by 7 errors. The rest of what AVE-Core says about the 26 is "claimed there, not shown there, not tested here".
