# Check of the sweep's version 6: which reading each number leans on, and the new bench

By the thread "Audit branch results independently" (Claude), 2026-12-30. No person has checked it. The sweep is Grant's ask, and its thread asked for this look at the two new tables METER and LEANS. Under check: build 6015a27083a9 of 18:29 UTC.

**Settled at 20:05Z on December 30.** The author carried this into version 7. Three fresh readers read that as new text, and what is left is wording: `../sweep-v7-2026-12-30/CHECK.md`.

**How.** One reader made their own picks for the 26 before opening the tables. One fed 61 wrong values to the tester. One read it all as a stranger. All Claudes. I checked five of the points in the code myself. There was no second round, so take the wordings as proposals. The report on version 5 stays open until version 6 carries it.

## In short
1. **The count repeats:** 73 calibrate, 134 not worked out, 1 no place, none calculated.
2. **The picks decide little of what's open.** At most 14 of the 134 hang on them: the top on neat rows, the five lighter quarks on our voxels, and four quark mixings on each. The other 120 stay open under every reading we could name.
3. **The picks weigh on the 73.** 37 rest on a reading of their own. 36 lean on one that Claude picked, 30 of them on known physics itself.
4. **"134 not worked out" makes the materials look more open than they are.** Say: "83 would say calibrate if their meter ran, 77 of them on borrowed law. 26 are strings, and 25 have no sum." All of these are gaps in our work, and none is a finding about a material.
5. **The tester noticed 25 of 61 wrong values.** Nothing tests METER, the map or the trims.

## METER and LEANS
- **Mixing: by label.** How far neutrinos run before they swap moves with their weights and not with the angles. A muon's life and the proton don't move with quark mixing. So these are gates and not readings. Use one text for all eight: "None of the 70 reads it. This only has to run first."
- **Top: wrong reading.** The bursts are read at 3 and 10.5 GeV, where no top is made. Use `'top': ['proton_weight', 'w_weight']`. Our voxels lose one.
- **Charm and bottom:** their weights are read from burst counts near their openings (arXiv 0709.2020), and no proton is needed. Use `'charm': ['bursts_low', 'bursts_high'], 'bottom': ['bursts_high']`. Our voxels gain two. These bursts only bound the weights. With the top, the count is 74, 133, 1, 0.
- **The Z checks nothing.** On the map it sets the weak share, yet FCLASS calls it a "check". Use `'z': ('again', "This reading set the weak share, so it checks nothing.")`. The proton is a check only where bursts set color. The W stays one.
- **Color on our voxels** says "calibrate" at a proton's weight, and no proton has been shown there. Fair would be "not worked out".
- **An empty METER entry counts as met.** In `meter`, first line: `if k in GROUPS and not GROUPS[k]: return 'open'`.
- **Other rules for the picks:** our blind picks give 53 calibrate, 153 not worked out, 2 no place. Counting every reading that a number enters gives 43, 157, 8. Calling "leaning" open gives 37, 170, 1. None is calculated under any of them.

## The bench and the trims
- **"One trim gave way" is put in.** `rows.py` types an electron's top speed over light's as 1 and leaves out the setting "hop". Write: "One trim gave way to a rule that is put in. The law treats a time step like a step along the rows, for light and electron alike. Nothing in the rows makes that rule." T9 and T10 still run rows whose clock simply runs, with a lag of 1/12, 1/24 and 1/36. With the new rule it's 1/6, 1/8 and 1/9.
- **Trims aren't tested.** With top speed, gravity's pace and equal fall typed as 1.01 no test changes, and T14 still says "set by hand to 19 digits". T6 looks at the 26 only. Let it look at the exact ratios, too.
- **"Four have a miss, as they should"** lets anything miss. Magnesium oxide's shear times 100 passes. Name each miss with its size, and let the rest hit. That caught all twelve of our wrong values.
- **Cubes** are held against a shape error typed as 0.0, so all coils times 100 with all capacitors over 100 passes, and with it 1/137. Work the error out, as on the foams.
- **`regime()`** is called by no test.
- **"Calculated" can't appear in a clean build.** Write beside the count: "A clean build would say 'tied', and none is."
- **398 passes:** 199 are copies, 82 only guard the program. By our judgment some nine meet a value from outside.

## Words
- **"It decided most answers"** (known physics' law, `result.md`): "It decided 9 of the 73, and 52 are known physics itself."
- **On top of the page:** "On our voxels 10 of the 26 are calibrated, 8 of them by a borrowed law, and 16 wait." Of those 16, 9 wait for color and 7 for a force that grips left halves only.
- **Dark energy's level** fails test 17 on flashes and on bare links alike, and they get two different marks.
- **Quarks on strings** say "calculate if it ran". The sum in print (2402.01615, by its abstract) runs along a free setting of the shape. Write "calibrate".
- **From version 5's check, still open:** the ten lines, the second coil, the four meanings of mutual inductance, "never in between", the foam's length without its voxel size.

## Baked in
**Borrowed:** known physics' law for every weight, the grid's stepped time, Einstein's growth. **Told:** the map's marks, one setting for each number. **By label:** "a reason in the shape", since the likeness of time's step to a step along the rows is put in. **Tried against "none is calculated":** 70 single picks and all meters met. None came out, because METER only opens or shuts a box.

## What would teach the most
1. Can a material carry a force that grips one half without its twin? That opens 15 boxes on neat rows.
2. Does a material that holds itself together weigh nothing? That would settle dark energy's level on one kind.
3. Can light run without a board? That's 1/137 on "only readings".

## Energy books
Nothing in version 6 moves energy. Light's noise and dark energy's level stay unpaid on every kind.

## Not checked
The map's marks, the sky's fits, the tricks. That we'd find the same 25 of 61 with other wrong values.
