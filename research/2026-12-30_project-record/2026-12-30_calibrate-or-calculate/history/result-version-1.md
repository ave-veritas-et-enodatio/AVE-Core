# Calibrate or calculate: what the sweep found

2026-12-30, by the thread "Build calibrate-or-calculate sweep of materials" (Claude). Paper and scripts only: no try spent, nothing changed in AVE-Core, no engine run.
Whose: the sweep is Grant's (typed 13:13 and 13:15 UTC, quoted in `criterion.md`). The rule is Claude's, and Grant hasn't ruled on it. NOT CHECKED YET, neither by another Claude nor by a person.
The page: https://claude.ai/artifact/2fTBHyjsxH6ZHxdnRfmZD8 (click any box to read why). How to rebuild: `README.md`.

## Result
1. GEOMETRY FIXES NONE OF THE 26 NUMBERS, on any of the eight kinds of vacuum, the four that are out, or the fourteen metamaterial tricks. Wherever a kind has a law for a number, at least one setting moves it that the drawing leaves free.
2. NO SET OF THE 26 GIVES ANOTHER ONE. All 67,108,864 sets were tried on the 22 vacuums that have a law for the 26, by brute force and by rank, and the two methods agree. So how many have to be measured is fixed, and it's all that a kind can run.
3. GEOMETRY GIVES THE COUNT AND THE FORM, NOT THE VALUES. Known physics written out raw has 78 settings, 52 of them only rename copies, and 26 are left. One copy of each particle would leave 10, two 16, four 40.
4. 17 OTHER NUMBERS FOLLOW once those that they need are measured: 377 ohm, space's capacitance and inductance and the electron's magnet from 1/137 alone, hydrogen from 1/137 and the electron's weight, the W and the Z from three, and so on.
5. THE KINDS DIFFER ELSEWHERE: in their own new numbers, and in noughts and ones that known physics gets for free and that parts have to keep by hand.

## Each kind, counted
| Kind | To calibrate | Not shown, line open | No place, line fails | New numbers of its own (all lists equally deep) | Noughts and ones kept by hand |
|---|---|---|---|---|---|
| Smooth space | 26 | 0 | 0 | 0, very likely 1 for gravity | 1 |
| Links laid on a space that's there | 26 | 0 | 0 | 0, very likely 1 for gravity | 1 |
| Neat rows with depth | 14 | 12 | 0 | 2 | 2 (one to 19 digits) |
| Our voxels | 15 | 0 | 11 | 5 (3) | 4 (19 and 15 digits, and 1 part in 23 million) |
| Only readings | 13 | 13 | 0 | 2 | 0 |
| Flashes | 1 | 25 | 0 | 3 | 0 |
| Links with nothing under them | 2 | 23 | 1 | 2 | 0 |
| Strings on a rolled-up shape | 0 | 26 | 0 | 1 | 0 |

The nought that all of the first four share is color's angle: it reads nought, and nobody knows why. What runs, what's open and what fails is taken from the hardware map each time. This doesn't rank the kinds: a kind with few to calibrate is mostly a kind that nobody has worked out.
Strings are the one kind whose drawing leaves no setting free. If somebody found the shape, all 26 would be calculated. Nobody has.

## The geometric reasons
Five things in a drawing can be turned without redrawing it. SIZE (a drawing has no size): the 174 GeV. STRENGTH (it says that a part is there, not how strong): 1/137, the weak force, color, the Higgs, all twelve weights. ANGLE (nothing lines two patterns up): all eight mixings. LEVEL (only differences count): dark energy. SHAPE (it stretches without tearing): none of the 26, but some trims.
WHAT WOULD TURN ONE INTO A CALCULATED ONE is named for each number on the page. For 1/137 it's a whole count that ties a loop's coil to its capacitor, the way a Hall bar ties its ohms to h/e². We know of no such count.

## Matched to SI, or new
- A LIST OF NEW NUMBERS GOES AS FAR AS A KIND HAS BEEN WRITTEN OUT, and a full one never ends: every longer link or bent curve of a part would add a setting that nothing measured reads. Ours goes furthest, because the walk on our voxels went on. Cut to the depth of the others it's 3 and not 5 (width, a pair's cost, the walls' stiffness), as the map's own count has it.
- Neat rows, 2 new: the distance between rows, and what making a pair costs over a step. The second one was missing until 14:40 UTC on December 30. The thread "Document the key vacuum framings" found it, and `engine/stack.py` bears it out: turned from 0.77 to 1.3 on a stack of stages it moves no light wave's weight at all, and above 0.32 the copies at the corners stay heavy. Once the distance is set, the capacitor of one link, the coil round one square and what a wave keeps at each stage are all matched to numbers we have. 15 of its settings are matched, 12 wait for a line that's open.
- Our voxels, 5 new: a voxel's width, what a pair at a corner costs over a step, how stiff a wall is, what a footprint costs, what a full turn costs. For the last two we know of no reading. 16 are matched, 11 have no place while the weak force's line fails.
- Readings, 2: the smallest step of area, how strongly matter feels the grain. Flashes, 3: their distance, how the dice fell, how far back a wave or a particle listens. How hard a flash jolts follows from the first and the last in the simplest model, so it's no number of its own (I had counted it as a fourth). Links with nothing under them, 2. Strings, 1: how long a string is.
- Each has its limit and the reading that could tell it, on the page and in `out/own-values.tsv`.

## Next to AVE-Core's page on form and value
Six things that both speak about, and they agree on all six: the electron's weight, 1/137, gravity's strength, charge, spin a half, the electron's magnet. Gravity's strength is a unit here and a fitted value there, which is one number seen from two ends. Two of its entries (K = 2G and the field where the vacuum yields) aren't on the list of 26, so they aren't compared.

## Tests
Thirteen, the same for 34 materials: 376 passed, none failed, 66 can't be run on that material and say why. The tester first graded eight real materials with known answers. All came out as expected, and magnesium oxide and copper as misses, because their drawing leaves a setting out.
WHAT THE TESTS CAUGHT: the muon's life was turned into seconds with a wrong factor in my own program (T2, 4.8 percent). It's fixed. By eye I found three wrong sentences on the page, fixed, too: spin a half as "derived" in AVE-Core (its page says the pick of the half is put in), the one number that flashes calibrate (dark energy's level, not the electron's weight), and four tricks that showed plain rows' limit in place of their own.
THE BENCH: neat rows, Kelvin's foam and a random foam carry two waves of light, at one pace, alike in all directions to 2.3 parts in a million or better, and a charge's push falls as one over distance to the power 2.000 (off by 0.0006 at most).

## What I had expected, and what came
X1, X2, X3, X4 and X7 came out. X5 came out only in part: the kinds also differ in how many of the 26 are shown at all. X6 (ours has the most new numbers) came out only because our list goes deepest. With all lists equally deep ours has 3, as many as flashes.

## When the rule changes
Shown once: with the coarse grade at 0.05 percent and not 1 percent, six boxes moved, all of them numbers that follow (on smooth space and on links laid on it, the W, the Z and a muon's life lean on more inputs). None of the 26 moved.

## Limits
- It sees only settings that somebody has written down. One setting that moves a number proves "calibrate". "Calculate" is only as good as the list, as copper shows.
- For kinds with parts the law is known physics carried down to one part, 1e-31 m wide, with two rounds of corrections. Nobody has derived it from the parts, so "calibrate" there says that this law has a free setting.
- On only readings, and on links with nothing under them, known physics' own law stands in where a line is open.
- It doesn't look for new formulas, because that would be a try. The eight claims in print are listed with what each one picks by hand.

## Energy
In: nothing, out: nothing, because turning a value on paper moves none. What each vacuum stores is an open bill on every kind: light's own noise, 755,000 J a cube on neat rows and 3.7 million J a voxel on ours, both at 1e-31 m, and nobody pays for new parts or links as space grows. Flashes put in at most 6.4e-28 W for each electron, and nobody pays for that. The page has a line for each kind.
