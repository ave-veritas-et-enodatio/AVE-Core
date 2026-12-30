# X1: where the sweep's law comes from

Files: `src/sweep/`. My sums: `small_sums*.py` here.

## The three that would change most

**1. Every number got a knob of its own, on kinds with parts too.**
"GEOMETRY FIXES NONE OF THE 26 NUMBERS", "NO SET OF THE 26 GIVES ANOTHER ONE" (`result.md`:8, 9). The settings come from running known physics backwards from the measured 26 (`engine/vacuum.py`:18, 70 to 76), so none could be tied. **T** on smooth space (premise: known particles), **B** elsewhere.
*Counter-case.* Rows' drawing calls "All parts" alike (`rows.py`:16), but each of the twelve weights gets its own share at each stage (`vacuum.py`:108). I gave the electron, the muon and the tau one share, with 61, 60 and 59 stages, picked blind. The program said that the muon follows from the electron. The values miss by about 100 and 900 times.
*Beside it.* The eight real materials have 2 to 4 free settings for 3 to 7 numbers, and each has a number that's tied or calculated. The six kinds with a law for the 26 have 28 to 32.
**STANDS ONLY IF** every particle gets a setting of its own, which we put in and the drawing doesn't ask for.

**2. A find would count as a failed test.**
"376 passed, none failed" (`result.md`:44). T12 fails once one of the 26 is "calculate" on a vacuum (`tests.py`:105 to 107). T4 fails if a tie misses (54 to 56). **P**.
*Tried on smooth space.* Color fixed as if a count gave it: "calculate", a hit, T12 red. The muon tied at ten times the electron: "follows", a miss, T4 and T6 red. The muon tied at the measured ratio: a hit, all green, with only a note in T5. On real materials a miss is a result. No mark moves today.
**STANDS ONLY IF** the page adds "a calculated one of the 26 counts as an error here". Better: give a tie its own mark.

**3. "The same everywhere and always" and "no loss" are missing from the exact ones.**
"Noughts and ones kept by hand" (`result.md`:15) counts from eight (`thelist.py`:88 to 105). Each setting has no place or time in it. Smooth space gets sameness for free, parts have to keep it. **P**, though measured: 1/137 holds still to 1e-8 of the growth (`outs.py`:25).
*Counter-case.* I turned every capacitor and coil of a foam by a random 10 percent. Two waves still run, and pace and ohms (so 1/137) stay within half a percent on average. Unevenness by direction is 2.0 percent at 24 parts and 1.0 at 96. So parts needn't be equal, only their average from place to place. At 30 percent the average itself moves by 1 percent, so the spread is one more setting. Scattering isn't summed.
*Loss.* In 5e25 m light crosses 5e56 parts of 1e-31 m. If space is clear to a percent over that (from memory), a part loses under 1 in 10^58.
*Light's speed* is a unit here, so a local one shows only as a ratio: to an electron's top speed, to gravity's waves, between directions, or in 1/137.
**STANDS ONLY IF** the column says "of the eight we listed". Add both.

## Which law decides

| Kind | Law in the code | From its own parts? |
|---|---|---|
| Smooth space | known physics | Its own drawing |
| Links laid on it | the same, G renamed as a link count | No |
| Neat rows | known physics carried down to a part | 1/137, on the bench. The stack's form, but the shares are typed |
| Our voxels | the same | 1/137 only |
| Only readings | smooth space's (`readings.py`:6) | No |
| Flashes | its own (`flashes.py`:5 to 8) | Dark energy, its middle put at nought by hand |
| Links, nothing under | smooth space's (`links.py`:6) | No |
| Strings | none, "nothing free" is a flag (`strings.py`:5) | From papers |

**Settled before the run:** results 1, 2 and 4 on the four kinds with smooth space's law, the count of 26, strings, and most exact ones. Those are typed constants (`vacuum.py`:37, 94), so they read "calculate". Worst case: "how fast two different metals fall" says "calculate" on our voxels, where the map has gravity by hand. **BY LABEL**, the honest word is "by hand".
**Not settled:** light and a charge's push on the bench, and that a pair's cost moves no weight. Even there a wall's capacitor is typed as area over distance (`nets.py`:91), though my uneven foam shows two waves without it.

**Where a tie would show:** "follows" at `grade.py`:24 to 26, "calculate" at line 22, a rank under 26 in T5. It needs fewer settings than numbers. One case is in print: a net with a single rule gives its own 1/137, about 0.08 by the earlier check's sum, 11 times too large (2009.04499). `tricks.py`:46 quotes the paper, but its box uses plain rows' law. "Calibrate" there **STANDS ONLY IF** a second rule of any strength may be added.

## Other things taken for granted
- **"It doesn't say how strong it is"** (`criterion.md`:14). **P**. It decides 16 of the 26. In salt the drawing does tie two stiffnesses. **STANDS ONLY IF** nothing in the drawing makes two parts one.
- **The same law down to one part.** **B**, admitted (`result.md`:56). On our voxels the weak force has "no place", but its waves count in the carrying. Without W, Z and Higgs a wall's capacitor is 30 percent smaller. No mark moves, own values do. **STANDS ONLY IF** nothing new sits in between.
- **Dark energy as LEVEL** (`result.md`:30). **B**. If gravity read the program's own 755,000 J a cube, the level would be calculated, and miss by 10^108. **STANDS ONLY IF** gravity ignores the noise and nothing sets the zero. Whether it's steady is open: a drift at 2.7 sigma (`map/page/map.txt`:236).
- **Quantum rules.** **P**, on no list of picks. This law divides by h (`vacuum.py`:47). Bell tests (**M**) rule out parts with a state of their own, unless signals outrun light or all is fixed beforehand. **STANDS**, but name it.
- **Three directions.** **P**, on no list of picks. **STANDS**, but name it.
- **Four units.** **STANDS.** But on ours "Bending is set by the walls' pull" (`ours.py`:10), and no wire joins that to G. A wall's stiffness may be matched and not new.
- **"Doubling".** **P**, and never done: it's a slope at a tiny turn. Seven of the twelve shares can't double, they'd pass 1. **STANDS** for the 26, but hides how much one moves: with its tie 16 times stronger on our voxels, the top gets 1.47 times heavier.

## The author's list, opened after mine
It misses the knobs, "how strong", T4 and T12, the typed exact ones, the strings flag and the doubling. It has two that I lacked: whether 26 is the right list (A3, a real switch), and gravity reading only changes. The other switches:
- **A1, local light speed: no.** It asks which turns nobody can read. There are four because there are four units, so E1 is known beforehand. What a slope from place to place does isn't in the program.
- **A2:** a table of readings. On flashes the level itself changes with time.
- **A4: half.** It takes boxes away and puts no law in, so it can't find a tie. The stack keeps Dirac's equation (`stack.py`:6 to 12).
- **A5: no.** The settings are refitted at each size, so E5 can't fail.
- **A6: no.** It leads to the water-like kind, whose law returns nothing.
- **A7: for light only.** The carrying is for three directions.
- **A8: only with noise added**, because under quantum rules a loss brings noise.
- **A9: partly.** DESI's distances are read through Einstein's law of growth, which rows and flashes haven't shown.

**The switch to add:** one sort of part for all particles, and see what ties, and by how much it misses.
