# D1: one yardstick for all eight kinds?

## Short answer
No. The list charges our voxels for things that it gives neat rows for free. By the letter it gives 5 new numbers for voxels and 1 for rows. With one yardstick I get about 7 (4 to 10) and about 3 (2 to 7). Voxels probably still need more, because they can move, but the ranges overlap.

Small counts for flashes, readings and links with nothing under them are floors, not totals.

(M) marks what I know from memory. The rest is from COMMON, RULE, KINDS, OWN and my own sums (sums.py, tally.py). I didn't open NUMBERS.md, because my task doesn't name it.

## Table 1. My count of new numbers
Color's angle is left out. It adds 1 to each of the six kinds that list it.

| Kind | List, by the letter | Mine: low / best / high | Noughts or ones to keep: listed / should be | Lines open / failed / by hand | What is in my count |
|---|---|---|---|---|---|
| Smooth space | 0 | 0 / 0 / 0 | 0 / 0 | 0 / 0 / 1 | nothing |
| Links on a space | 0 | 0 / 0 / 1 | 0 / 0 | 0 / 0 / 1 | High: how long a link is |
| Neat rows | 1 | 2 / 3 / 7 | 2 / 4 | 3 / 0 / 2 | Best: size, a stage's own pitch, a clamp on the trough (last section). Low: no pitch, if a stage uses the net's own link. High: plus the stack's ends (1) and what holds the rows (3) |
| Our voxels | 5 | 4 / 7 / 10 | 3 / 5 | 0 / 1 / 8 | Best: size, pair cost, wall stiffness, footprint, full turn, clamp, share kept in the 45 stages. Low: size, stiffness, full turn, clamp. High: plus the cost of a square meter of wall, how sluggish a wall is, the stack's ends |
| Only readings | 1 | 1 / 2 / 5, a floor | 0 / 1 or more | 6 / 0 / 4 | Best: area step, clamp. High: plus grain or zero, matter on a knot, a strength in the unsettled rule |
| Flashes | 3 | 3 / 3 / no ceiling | 1 / 1 | 10 / 0 / 2 | Distance, how far back a wave listens, jolt |
| Links, nothing under | 2 | 1 / 1 / 2, a floor | 0 / not known | 4 / 1 / 0 | The pull at the edge. High: an angle in the edge's rule (M) |
| Strings | 0 once the shape is picked | 0 / 0 / 1 | 0 / not known | 2 / 0 / 2 | High: string length, while no shape is picked |

## Table 2. Blind sort of every row

| Row | Kinds | My class |
|---|---|---|
| Capacitor and coil for each meter | smooth, links, readings, nothing under | MATCHED. One number in two rows: light's pace ties them |
| Weak, color, trough at the shortest lengths seen | same four | MATCHED |
| Gravity's zero | all but flashes and strings | MATCHED, to dark energy's level |
| Color's angle | all but flashes and strings | NEW NUMBER, common to all |
| Stiffness against bending | smooth | MATCHED. It is gravity's strength, a unit |
| Links through a square meter | links | MATCHED, to gravity's strength, once "one yes or no a link" is picked |
| Row distance, voxel width | rows, voxels | NEW NUMBER |
| Capacitor, coil, weak, color, trough, bias remainder, at one part | rows, voxels | MATCHED ONCE the size is set. Trough: see below |
| Share kept at each stage, and eleven more | rows | MATCHED ONCE the size is set and the stages are picked |
| Remainder for the electron's weight, and eleven more | voxels | MATCHED ONCE size and pair cost are set |
| Electron's top speed over light's | rows, voxels | A ONE TO KEEP |
| What leans the links | rows | A ONE TO KEEP, once somebody draws the part. Doubtful |
| Light's own noise | rows, voxels | MATCHED ONCE the size is set. Not a setting |
| Pair cost over a step | voxels | NEW NUMBER, doubtful |
| Pace of gravity's waves over light's | voxels | A ONE TO KEEP |
| Wall stiffness | voxels | NEW NUMBER |
| Footprint | voxels | NEW NUMBER, doubtful |
| Full turn | voxels | NEW NUMBER |
| How cleanly light is handed on | voxels | A NOUGHT TO KEEP (nothing lost). It's a result, not a knob |
| W and Higgs on the charge limit | voxels | A SUM NOBODY HAS DONE |
| Electron's pace on moving voxels | voxels | A SUM NOBODY HAS DONE |
| Smallest step of area | readings | NEW NUMBER |
| How strongly matter feels the grain | readings | MATCHED by a fit to dark energy's level. Not calculated |
| How far light has come | flashes | MATCHED. A state of our universe, not a setting |
| Distance between flashes | flashes | NEW NUMBER. The level reads it only roughly |
| How the dice fell | flashes | No setting: one throw |
| Gravity's zero, set to nought | flashes | A NOUGHT TO KEEP, by hand. Known physics doesn't get it free either |
| How far back a wave listens, the jolt | flashes | NEW NUMBER, each |
| Pull at the edge | nothing under | NEW NUMBER |
| How far the edge is | nothing under | The pull again, in another dress |
| String length | strings | MATCHED, to gravity's strength, once the shape is picked |

## Table 3. The same sort of thing, kind by kind

| Sort of thing | Voxels | Rows | Others |
|---|---|---|---|
| Size | listed | listed | readings, flashes, strings: listed |
| Cost of a wave that isn't wanted | pair cost, listed | MISSING: a stage's own pitch | readings: missing for matter on a knot |
| What holds parts in place | wall stiffness, listed. A second one is missing | MISSING: three stiffnesses for cubes, or a rule "never moves" | readings, flashes: nothing to hold |
| Stack: share and ends | MISSING, though 45 stages are picked | share listed, ends MISSING | not known |
| Faults: footprint, full turn | listed | none, if the rows are frozen | not known |
| Clamp on the trough | MISSING | MISSING | readings: MISSING |
| Pace of gravity's waves | listed | MISSING | comes free where every speed is alike |
| Equal bending of clocks and rulers | MISSING | MISSING | same |
| What leans the links | MISSING | listed | same |
| Longer links | left out | left out | left out |
| Settings that only short waves feel | left out, but for the pair cost | left out | smooth space has them too |

## The main unfairness
**Rows held still.** "Never moves" is a stiffness set to infinity. Do the same to the voxels' walls, and wall stiffness, clean hand-over and pace on moving voxels all leave their list. Charge both kinds or neither. A cube crystal has three stiffnesses (M, sure).

**The stack.** A stage has a share that it passes on, and a pitch of its own, where unwanted waves start. A weight reads only the share. In grid sums of this kind the pitch is a free knob (M, fairly sure). It's the twin of the pair cost.

**Longer links.** RULE step 1 holds still what touches what, so a longer link is a new drawing. That gives 0 for all kinds.

**Short waves.** Their list has no end on any kind, smooth space included. Leave it out everywhere.

**One pace for all.** "Electron's top speed" is one row, but each particle needs its own trim. Coleman and Glashow counted 46 such terms for a world with a state of rest (M). I count one family.

## Doubtful, or counted twice
- **Pair cost, 6.326.** Four digits, but it has no reading yet. If pairs hopping round a seam make the coil, as in known nets of this sort (M), it's tied to the coil and isn't new.
- **Footprint.** The value says "next to nothing". The limit says at least 49,000 J. That's 0.16 of the natural 316,000 J. Both can't hold.
- **Edge.** In the best-worked case the pull fixes the edge's distance over a string's length (M, sure). If "link" means Planck's length, the count of kinds fixes it. Either way one row goes.
- **Readings.** Gravity's zero and the grain share one reading. Either one is spare, or one is new.
- **Capacitor of one wall.** 7.08e-43 F is a cube's value. For 13.4 to 15.6 equal walls I get 0.27 to 0.41 of it. The class stays.
- **Rows' share.** 0.4974 to the 61st power is 22 percent above the electron's weight at the quoted size. The ends or the hop must hold the rest.
- **Flashes.** 1.37e26 m is light's pace over today's rate of growth. Light's pace times the age is 1.31e26 m.
- **Color's angle.** It isn't "a nought to keep", because known physics doesn't get it free. It's a new number for smooth space too.
- **Perhaps missing for all:** a pull between the trough and the bending of space, and two neutrino angles if neutrinos are their own mirror image (M).

## No settings at all
Light's noise, how the dice fell, how far light has come, the W and Higgs sum, the electron's pace on moving voxels, clean hand-over, stiffness against bending, and the coil once the capacitor is set.

## Do open lines make a count small for free?
Yes. Voxels have no open line and 8 by hand. Flashes have 10 of 13 open and only 6 rows. Nobody has priced an open line, so write "at least 3, with 10 lines open". Strings have two lines by hand and no row that pays for them.

Strings get 0 because a shape is a pick. But one shape in 10^500 is a choice of 500 digits. The 26 readings hold fewer than 100 digits together (M, rough).

## The trough below nought
The trough is the curve that gives the bias its resting place. Below nought, the curve bends down for ever at large swings, so one part has no lowest state. Think of a capacitor whose energy falls as you charge it more. It needs a clamp.

- **One more setting: yes,** for rows and voxels, and for readings if their knots are about as small as Planck's length. It's the strength of the clamp, the next term in the curve.
- **It's a NEW NUMBER.** Turn the clamp, let the steepness follow, and no measured number moves. The steepness shifts by 1.9 to 2.7 times the clamp's strength. A clamp of 0.005 to 0.007 shifts it by its whole value.
- **It doesn't cure the sign.** A stronger clamp needs a steepness further below nought.
- **Limit:** no deeper trough that we would have dropped into by now.
- **Smooth space** has no single part, so it needs no clamp there. Its trough lasts very long, but perhaps not for ever (M).
- **Strings:** the shape must supply it.

The sign is likely, not certain. My run gives the quoted value for a top quark between 172.6 and 173.3 GeV, and the sign flips near 171. It assumes nothing new in between. The printed number is smooth space's, the same for cubes and foam. Its value at a real part is a sum nobody has done.

## How sure
Yardstick uneven: 95 percent. Clamp needed if the sign holds: 90. Voxels need more than rows: 75. Any one best count right to within 1: about 50.
