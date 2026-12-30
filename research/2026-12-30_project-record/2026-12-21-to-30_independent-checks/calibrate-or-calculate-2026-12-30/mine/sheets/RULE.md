# The rule: calibrate or calculate
(Fixed by somebody else before anything was graded. Known physics' 26 numbers are listed in NUMBERS.md.)

## The picture
Geometry is the schematic. The settings are the component values. A schematic says what is wired to what. It can say that two equal halves split a voltage at exactly one half, whatever parts you solder in. It can't say that the capacitor is ten nanofarads.

## The test, one number at a time
1. DRAW THE SCHEMATIC. Hold these still: what touches what, which places and directions are alike, what comes in whole counts, and what counts as the same thing (a full turn is no turn, only differences count).
2. LIST THE SETTINGS that can still be turned a little without redrawing the schematic. For each one geometry has to say why it is free. There are five reasons:
   - SIZE. A drawing has no size.
   - STRENGTH. The drawing says that a part may be there. It doesn't say how strong it is.
   - ANGLE. Two patterns lie across each other, and nothing lines them up.
   - LEVEL. Only differences count, so nothing in the drawing marks the zero.
   - SHAPE. A part can be stretched without changing what touches what.
3. TURN EACH ONE and watch the number.
   - Nothing moves it: CALCULATE. Geometry has fixed it. Then compare with the measured value: a hit, or a miss that counts against the material.
   - Something moves it: CALIBRATE. The reason is the setting that moves it, and why that setting is free. One such setting is proof enough.
   - It moves only in step with others: CALCULATE FROM THOSE, once they are calibrated.
   - Nobody knows the law from the settings to the number: NOT SHOWN. If the law would have the same free setting as elsewhere, the box says so.
   - The material can't do the thing the number belongs to: NO PLACE FOR IT.
4. WHOLE NUMBERS ARE PICKS. How many copies, which net, how many stages: they can't be turned a little. They are chosen, checked by counting, and need no digits. A pick isn't a calculation.
5. NOTHING FITTED COUNTS AS CALCULATED. If a formula needs one number picked by hand to come out right, the box stays with what the number costs without it, and the claim is listed with its pick.

## Form and value
FORM is what the schematic forces: a power law, a sign, a whole count, how many numbers of a kind there are. VALUE is what the settings carry. Every number gets both, side by side, as in AVE-Core's page (form-deriving-value-importing.md). That page is an inspiration here and not a judge.

## Units come first
A drawing has no meter, second, kilogram or coulomb. So four measured values go in on every material before anything else: light's speed, Planck's constant, the electron's charge, gravity's strength. Everything else is a pure number.

## The material's own values
Each own value (spacing, stiffness, number of neighbors, capacitance of a wall and so on) gets one of these:
   - GEOMETRY FIXES IT: a count, an angle, a share.
   - MATCHED: it follows from measured SI numbers that we already have.
   - MATCHED ONCE A NEW NUMBER IS SET: like the capacitance of one wall, once the size is known.
   - NEW NUMBER: turn it, let the other settings follow, and no measured number moves. It needs a reading of its own. The box says which reading could tell it and what the limit is.
   - A NOUGHT TO KEEP: known physics gets it exactly nought or exactly one for free, and this material has to be trimmed to it.
   - A SUM NOBODY HAS DONE: everything it needs is on the list.

## The exact ones
Known physics has numbers that are exactly nought or one because of its geometry, such as an electron's top speed over light's. They stand next to the 26, because a material that breaks the symmetry behind them has to calibrate what smooth space calculates.

## Combinations
A set of calibrated numbers S gives a number k if no turning of the settings keeps all of S still and moves k. For every material this is asked for each number alone, and then for all 67,108,864 sets that can be made of the 26. Two methods have to agree: brute force over all sets, and the rank of the table of moves (which setting moves which number by how much).
HOW MANY numbers have to be calibrated is fixed by the material. WHICH ones is our choice.

## When does a setting count as moving a number?
Coarse grade: doubling the setting moves the number by more than 1 percent. Fine grade: it moves it at all. The page shows the coarse grade, the tests run both.

