# K3, read as an electrical engineer new to it

**Verdict.** The ten lines answer the question for our voxels only, and need repairs. Five lines of "In short" mislead when quoted alone. `/home/user/audit74/last/K3/short.md` has all of this built in: 2,012 words against 2,609, table bars and bullets not counted.

## The ten lines
- **The answer for any material is missing.** Put on top (my words, after `criterion.md`): "Geometry fixes what can be counted and what a symmetry forbids. It leaves every size, strength, angle and level free."
- **Line 4 is wrong.** Farads don't follow from "the width, light's speed and 1/137". New: "once the units, the width and 1/137 are in. The shape gives the share." Put it after line 5, or the two look circular.
- **Line 5:** "It's coil against capacitor" becomes "It's the net's impedance, the root of coil over capacitor, against 2h/e²" (`vacuum.py`).
- **Line 6 forgets color's strength,** one of the 15 calibrated. New: "Color's strength and each particle's weight".
- **Line 3:** "Only the first has a reading named" is wrong, because `own-values.tsv` names others. New: "Only the first has a usable reading."
- **Line 8** gives plain cubes under "our voxels". Add "0.2843 on Kelvin's foam" (`nets.py`).
- **Line 9** doesn't explain "TRIM" and lost S3's largest one. Add: "because known physics has these exact and our drawing leaves them free. Gravity must also ignore the voxels' own noise, 109 digits above dark energy."

## "In short", quoted alone
- **1.** "The machine is right" contradicts line 7. New: "The build repeats: 108 to calibrate, 88 not worked out, 12 without a place. 'None calculated' says little by itself, because a clean build can't print that word."
- **2.** "Is missing" is too hard, because the page has it. New: "The summary answers half of Grant's question."
- **3.** "Closest" and "best" are hidden rankings. The curve is the surveys' usual one, and the textbook energy of two coils is nearer to the words, and out. New: "One circuit form was missing. A shorted second winding, which remembers how fast space grew earlier, fits 6 to 12 better than a steady level if we also pick when it starts. The surveys' usual two-number curve does about as well, and luck isn't ruled out."
- **7.** Too broad: six of the ten real materials have to hit everything (`tests.py`, T4). New: "Four of the ten real materials don't guard the program. Any miss will do."
- **8.** "Falls" is too strong, because S2's small net at light's pace still runs to an end. New: "A strength can rest in between."

## Wrong further down
- "All forms in the table answer at once": two add up the past (`past`, `age` in `sky/forms.py`). New: "No form in the table has a time of its own."
- "My 27 points": the list has 26.
- "All breaks are caught" reads as all twelve. `fix.py` tried six. New: "all six breaks we tried are caught".
- The tau "without a setting" hides its inputs. New: "from the electron's and the muon's weights".
- "0.31 ... dice give 0.29. Say so": `result.md` already gives the dice. Ask only for "root mean square".

## Where I stumbled
- "Pace" is light's or space's. "Level", "stuff", "footprint", "hidden stage", "rung", "T17", "neat rows", "links" and "flashes" come unexplained. I found no meaning for "footprint" in the files.
- "We" are the checkers, then the builders ("we had put the free setting in").
- "Second coil": add "its own time is L over R". A shorted winding does behave that way (by hand).

## Cuts
1. "Where this check was wrong": all but "The coil's square does as well from redshift 5." Nobody outside saw that list.
2. "For the page" on the second coil: it repeats line 3.
3. The "By label" bullet: it repeats four sections.
4. The table's two nearly equal coil rows: merge.
5. "Baked in" and "Energy": one section. The small wording points (38 of 56, 4e-7, 0.31): one bullet.
6. Side remarks: the tau author's later correction, where heavy stars would sit.

Cuts 1 and 6 drop side facts, no finding about the sweep.

## Not checked
The physics, the fits, any paper. I compared only texts, tables and code.
