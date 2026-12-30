# E1: audit of the code behind "calibrate or calculate"

Run on my own copy, with the map in audit62/src. My map files have the same fingerprint as the stored build. "Box" means one number on one kind of vacuum. "Memory" marks what I know and didn't read in a file.

## Verdict
The counts in result.md are right. What they prove is less than the text says. "No set of the 26 gives another" was built in, not found: the law has one setting for each number. Four breaks on purpose make that sentence false, and all thirteen tests still pass. The proton rests on a number put in by hand, 2.78, that nobody lists. That is against rule 5.

## 1. Recount
I graded all 26 vacuums and ran all tests on all 34 materials again, with a fresh brute force. No test result differs from the stored build.

| Claim | My count |
|---|---|
| The table of eight kinds, all five columns | all right |
| 376 passed, 66 not run, none failed | right |
| Matched: 15 on rows with 12 waiting, 16 on voxels with 11 without a place | right |
| Six boxes move at 0.05 percent | right: the W, the Z and the muon's life on two kinds. Also six at 0.1 percent |
| 78 settings, 52 names, 26 left, and 10, 16, 40 | right |
| 17 that follow | only on smooth space and on links laid on it. There 15 follow, and 2 (flux count, Hall step) come from the units alone. Rows show 13, voxels 14, links alone 8, readings 5, flashes 1, strings 0 |
| All sets tried on 22 vacuums | true by label. There are only 4 different tables: smooth (3 kinds), links laid on space (1), rows (16), voxels (2) |
| X1 came out, copper "as expected" | X1 named only magnesium oxide as a miss. Copper wasn't predicted there |
| T2 caught a 4.8 percent slip | in no stored build. The first one kept has one failed test, T5 on rock salt |

The eight real materials do match their known answers. I had to compare them myself: no code reads the field `expect`.

## 2. Fits and physics
What is right: the formulas for the muon's life, the W, the Z and the magnet. The two-loop running, started from a published set of values (memory), lands on the published strengths at Planck's scale to 0.2 percent, and on the Higgs' steepness to 0.001. Units are clean.

What isn't:
- **The proton is 2.78 times color's own size.** The 2.78 has no source and no comment, and neither result.md nor the page names it. This program would need 2.816 for a hit. The 6 percent room lets anything from 2.65 to 2.99 pass. It looks like the measured proton over a published color size (memory, likely). By rule 5 this box should be "not shown", with the pick listed.
- **The proton's inputs are wrong.** The list says color, charm and bottom. Doubling the up, down or strange weight moves it by exactly nothing here. In nature it's several percent for up and down together (memory), so they belong on the list.
- **LIGHT_HADRONS = 0.3372 is "set by data, see thelist.py".** thelist.py doesn't mention it. The W and the Z lean on it, but weakly: at 1 in place of 0.3372 the W goes from 0.15 to 0.33 percent low, and still passes. Every value I tried from 0.03 to 3 passes, 4 doesn't.
- **The W and the Z are hits only by their room of 0.5 percent.** They miss by 16 and 48 measuring errors. Say "to 0.15 percent", not "inside their readings".
- **Most of the 17 are no second check.** Two are exact by definition. Three are 1/137 in other units. The electron's weight equals twice hydrogen's energy over 1/137 squared to 6 parts in 10^12, so hydrogen gives back what went in. The muon's life sets the bias (thelist.py says so, result.md doesn't). Dark energy's level and the growth come from the same two readings. Only the magnet, the W, the Z and the proton are held against something else, and the magnet only partly (memory).
- **TROUGH = 0.9757** is a published correction, not a fit. No test can see it.
- **Left unsaid:** at one part the trough's steepness is below nought (-0.0127), and what is left behind the bias is 1.6e-26. That is a trim of 26 digits, more than the 19 in the table.
- **Dead knobs in criterion.json:** `fine_move`, `quoted_size_m`, `hand_picks_count_as_calculated` are read by no code. `loops` set to 1 breaks T4, T6 and T7, because the settings are made before it's read.

## 3. Breaks on purpose

| Break | Caught by |
|---|---|
| Color tied to the weak force | none. T5 passes and prints "in 2,097,152 of them others follow" |
| Trough's steepness typed in | smooth space: none, the Higgs "follows" from the bias. Rows and voxels: T7 |
| Electron's tie typed in | none |
| Higgs from the top by a picked factor | none, if the factor has enough digits |
| Weak share typed in, smooth space | T12 |
| Weak share typed in, rows | T7. T12 is silent |
| Muon's life in wrong units, or growth with a fixed G | T2 |
| Proton read in eV, magnet a thousand times off | T4, T6 |
| 2.78 to 2.95, LIGHT_HADRONS to 3, TROUGH to 0.5, Z without the top | none |
| Color's slope 7 to 3, weak slope with the wrong sign | none. Up and down cancel |
| Wrong mark, or a misspelt one ("failed") | none. A misspelt mark counts as "runs" |
| Energy: "The rows pay themselves twice" | none |
| Electron's hop taken out of rows | none |
| Light 1 percent off along one row | T9 |

The page's own sentence check catches the first four. It isn't one of the thirteen tests, and it doesn't stop the build.

Tests that can't fail as written:
- **T8** (26 passes): the judge has already blanked every box whose line is open or fails. 400 random sets of marks gave no failure.
- **T13** (34): build.py hands it "true".
- **T12 on real materials** (8): "pass" is typed in.
- **T3 on nets** (18): the fingerprint leaves out just what is turned. A size a million times larger passes.
- **T9 on smooth space** (2): plain algebra, no material goes in.
- **T10** (34) asks only for text that isn't empty, which T1 has asked already.

That is 122 of the 376. T11 only asks if rows are there. The first half of T4 can't fail, its second half can. T9 puts plain cubes on the bench for all 14 tricks, also for the two whose light fails. T2, T6, T7, T9 on nets and half of T4 do real work.

**Fix:** T5 should fail when a set gives more. T12 should fail when one of the 26 "follows", and should read a list of picks. T4 should read `expect`.

## 4. Does the brute force check anything?
No, beyond the arithmetic. If 26 rows are independent, no subset can give another row. One rank sum settles all 67,108,864 sets. And the rank is 26 by design: smooth space has exactly 26 settings tagged for the 26 numbers, worked out backwards from them. The drawing never enters: `vacuum.py` doesn't use the nets. So the result says "known physics has 26 free numbers, and we wrote it so". T3's count of 78 less 52 is the better proof.

## 5. Where the map decides
With every mark at "in", six of the eight kinds show 26 to calibrate. So the table's differences come from marks:

| Kind | Boxes of the 26 set by a mark |
|---|---|
| Smooth, links laid on space | 0 |
| Rows | 12 |
| Voxels | 11 |
| Readings | 13 |
| Links alone | 24 |
| Flashes, strings | 0. Their law is typed in as "none" for 25 and 26 |

Over all 26 vacuums it's 280 of 676. Some marks aren't the map's but typed in the material files (links laid on space, the four that are out, tricks 3, 4 and 6). All 44 exact ones called "calculate" on the eight kinds are typed as 0 or 1, not worked out.

## How sure
Counts and breaks: certain, I ran them. Built-in independence: certain. Where 2.78 comes from: likely. Light quarks in the proton: quite sure, from memory.
