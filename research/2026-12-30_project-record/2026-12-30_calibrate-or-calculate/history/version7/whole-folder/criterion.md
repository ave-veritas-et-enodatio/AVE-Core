# Calibrate or calculate: the criterion, version 7

Seven versions stand here one below the other, each word for word as it was written before it was run. The rule in force is version 1 with what versions 2 to 7 change. What came of every expectation is at the end.

Written 2026-12-30, 13:34 UTC, before any box was filled in. By the thread "Build calibrate-or-calculate sweep of materials" (Claude).
Whose: the sweep is Grant's. Typed 13:13 UTC: "We should be able to sweep all materials for each of the 26 as an input, by itself or with a combo of others, and it needs to be geometrically justified for a calibration vs calculation. Form vs value from Ave core for reference". Typed 13:15 UTC: "The values of the material itself need to be matched to what we expect our empirical SI numbers to match, vs what could be a new number. And each material type should get the same sweeps and unit tests, we should rebuild every time we modifying the sweep criterion". The rule below is mine, and Grant hasn't ruled on it.
Paper and scripts only. No try is spent, nothing changes in AVE-Core.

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

## The unit tests, the same for every material
T1 Same form: every field of the file is filled in, nothing is blank.
T2 Rulers: changing the meter, second, kilogram or coulomb moves no pure number.
T3 Schematic stays: turning each setting by a tenth leaves neighbors, loops, symmetry and counts as they were.
T4 It moves or it doesn't: every "calibrate" has a setting that moves it, every "calculate" has none, and its value is held against the measurement.
T5 All combinations: brute force and rank agree.
T6 Round trip: settings matched to SI give back the measured numbers, also those that weren't used.
T7 New is new: turning a new number, with the others following, moves nothing that has been measured.
T8 The map agrees: no number is calibrated on a line that the hardware map calls open or failing.
T9 Light's bench: two waves, one pace, alike in all directions, and the push of a charge falls as one over distance squared.
T10 Energy: what goes in is stored or comes out, and the file names who pays for any gap or says that nobody does.
T11 Local or bulk, put in or comes out: every number has both marks (they come from the map).
T12 No hidden picks: nothing called calculated rests on a number picked by hand.
T13 Fresh: every output carries the fingerprint of the criterion and the sources it was built from.
A test that can't be run on a material says why. That is a result, too.

## First the tester, then the vacuum
Before any kind of vacuum is graded, the same program grades real materials whose answers are known: water, rock salt and magnesium oxide, graphene, soap froth, a superconducting ring, a Hall bar, a copper wire. If it gets one wrong, nothing else counts.

## What I expect (written down before the run)
X1 The real materials come out right, magnesium oxide as a miss.
X2 Smooth space: all 26 have to be calibrated, and no set of them gives another one.
X3 No kind of vacuum that is written out calculates one of the 26 from its geometry.
X4 Strings are the only kind whose drawing leaves no setting free, so there all 26 would be calculated, and nobody can say to what.
X5 The kinds differ in the exact ones and in their new numbers, not in the 26.
X6 Our voxels have more new numbers than any other kind.
X7 The seven known claims come out as ties, each with a miss or with something picked by hand.

## What this can't do
It sees only settings that somebody has written down. A setting nobody thought of makes a "calculate" wrong. It can prove "calibrate" (one setting that moves the number is enough), but "calculate" only as far as the list of settings is complete. It doesn't look for new formulas, because a search for one would be a try.

## Said more exactly while building (2026-12-30, by 14:45 UTC, after the first boxes had been seen)
Nothing above this line has been changed. This is what the program does where the text left room, and none of it moved a verdict on one of the 26.
- FOLLOWS. A number follows if the units and the calibrated numbers together give it to better than 1 percent when any setting is doubled. The first version cut small moves off before it asked, and that made one derived number on neat rows look like one to calibrate. The full table is used since.
- WHAT IT FOLLOWS FROM: the calibrated numbers whose own doubling moves it by more than 1 percent. This is asked from number to number and not from setting to number, so the answer is the same on every kind.
- T3 on smooth space and on links laid on it, which have no net to draw: known physics is written out with all its 78 raw settings, and the count of numbers left has to be 26 at random settings and at the measured ones.
- T7 turns every new number that the law knows by about a third.
- T9 puts each net on the bench twice: light, and one held charge with the voltage at every other part.
- OWN VALUES whose line of the spec is open on a kind are marked as waiting for it, and where the line fails, as having no place.
- REAL MATERIALS: a hit is a value inside three errors, or inside the tolerance that the material's file names with its source.
- HOW DEEP A LIST GOES: new numbers are counted as far as a kind has been written out. A full list never ends, because every longer link or bent curve of a part brings a setting that nothing measured reads. So two counts stand side by side: as far as it's written out, and with all lists equally deep (how large a part is, what keeps unwanted copies of a wave heavy, how stiff the parts are if they can move, and whatever the kind can't be written down without).
- VERY LIKELY NEW: a number that a kind needs only if one of its open lines closes the way its best-worked candidate says. It isn't counted, and it's named.

---

# Version 2 (written 2026-12-30, 15:22 UTC, before the new build ran)

Why a new version. Four things came in on the same day:
- Grant, typed 14:33 UTC: "What assumptions are baked in that we should challenge? Universal speed of light vs local? Ect". 14:33: "And what about dark energy/matter being a BEMF type back reaction?" 14:35: "Dark energy might be more mutual inductance? And add/update the sweep and effort as you see fit."
- Grant, typed 15:03 UTC, on three words: "Those work, now review what we are doing, step back and apply your new framing lens". The words are CONSISTENCY, COMPRESSION and PREDICTION, below.
- Another Claude's check of the core (`/mnt/project-files/independent-audit/calibrate-or-calculate-2026-12-30/CHECK.md`, 15:11 UTC). No mark of the 26 moved by it, and most of its points are taken in here.
- The first draft of the particle circuits (`/mnt/project-files/ee-map/template/`, 15:12 UTC).
The rule is still mine and Grant still hasn't ruled on it.

## What changes in the rule
1. WHOSE LAW ANSWERED. Every "calibrate" says who was asked: known physics itself (smooth space, links laid on it), known physics' law carried down to another drawing (BORROWED), or the kind's own drawing (its own parts were put on the bench, worked out on paper, or in print). Where the law is borrowed it brings its own free settings along, so "calibrate" could not have come out otherwise. Such a box is no finding about the kind.
2. "CALCULATE" NAMES WHAT FORBIDS ANYTHING ELSE. A part that is left out is a setting at nought, unless a likeness or a count forbids it. "Calculate" names the likeness or the count that forbids every part that could move the number by more than its reading's error. Without a name the box says "on this list only". The same goes for "follows". What fades for long waves is written beside it.
3. PICKS say how many were on offer and which reading chose it. A number that helped to choose is fitted. One that didn't may count, if all picks that pass the same readings agree on it. (Version 1 said that picks need no digits.)
4. DICE. If the same drawing with the same settings gives another number at each throw, geometry gives the spread and not the value. The box stays "calibrate", with the note "drawn by lot".
5. REACH. If all calibrated numbers can't be reached at once, it's a miss. Where only a limit is known, a value inside it will do.
6. THE NUMBER'S OWN SETTING. The box names the setting that a kind's file writes down for that number, not the one that moves it most. 1/137 has two, a coil against a capacitor.
7. FOLLOWS is asked with a real doubling (color's strength is halved, because twice as strong it runs off its end), not with a small step drawn out.
8. COLOR'S ANGLE is a 27th number, left off the list by choice. It isn't one of the exact ones.
9. THE 26 ARE SAID AS READINGS. Each has a reading of a meter next to its name in the theory: a weight, a life, a share, a swap distance, ohms. The 26 readings together give the 26 back, one for one.
10. THE LAW IS A PART THAT CAN BE SWAPPED ("law" in criterion.json): known physics carried down (known), the kind's own drawing only (own), or the particle circuits (circuits). Everything is graded again with each.

## Three words for every result (Grant's, 15:03 UTC)
- CONSISTENCY: unit tests pass and nothing clashes. That includes working out a number that somebody has measured, if the sum needed it or could not have gone wrong.
- COMPRESSION: a measured number comes out by itself and could have failed. It is still consistency, but it takes one input off the list.
- PREDICTION: a digit or an effect that nobody has measured, in a regime that is named beforehand and in which every unit test passes.
Compression is never called prediction.

## Nine assumptions that are baked in, each with a switch
They stand in `assumptions.md`, written at 14:50 UTC before anything was run: A1 one speed of light everywhere, A2 settings that never change, A3 the list of 26 is the whole list, A4 known physics' law holds down at the parts, A5 a part is 1e-31 m wide, A6 the quantum rule and one Planck's constant for all, A7 three directions, A8 nothing gets lost, A9 gravity reads a steady level. Each is turned off alone, the same way on every kind.

## The dark part
Dark energy and dark matter each get the question "is it a part's value, a value at the start, or a response?" on every kind. The forms of a response are circuit elements with no material behind them, fitted to public tables (`sky/`). A form that needs a number fitted is mapping, not a try.

## The unit tests, version 2
T1 to T13 stay, with these mends: T4 holds the real materials against what was written down for them beforehand, and asks every blue box for a setting of its own that moves it. T5 fails if a set of the 26 gives another one, unless the kind's file names the count or the likeness that ties them. T9 is run on a trick only if light runs on plain cubes there, and else says that it can't be run. T10 works the ledger's numbers out again. T12 fails if one of the 26 "follows" without a named tie, and asks every pick what was on offer. T13 looks at the end whether a source changed while the build ran.
New, the same for every material:
T14 Nature's exact ratios: light's weight, one top speed, light alike in all directions and for both hands, a proton's charge over an electron's, gravity's waves against light, two metals falling. Each comes out by itself, is set by hand to so many digits, or fails.
T15 Place to place: turn every setting the way a mass turns it (light slower by twice the depth, clocks slower and rulers shorter by one). No pure number may move. And say who keeps them in step.
T16 Whose law: every box that was "asked" has a bench that ran in this build and agrees with known physics, or a source in print.
T17 The dark part: the form that this kind gives dark energy is held against the sky.
A test can now end four ways: pass, by hand (it holds because something is set by hand), not run, fail.
WHAT A TEST GUARDS: some tests can't fail on any material, because they guard the program. And many runs on the tricks are the same run as on neat rows. Both are counted and printed beside the total.

## What I expect (written down before the new build. Y1, Y2 and Y4 had been seen in a trial run of the judge by then, so they are no forecasts)
Y1 None of the 26 moves: 97 to calibrate, 99 not shown, 12 no place, none calculated.
Y2 Of the 97, 52 are known physics itself, 27 borrowed, 18 asked. With each kind's own law only, 70 are left.
Y3 With the particle circuits in place of the borrowed law, the numbers that have a circuit come out "calibrate" again and the rest "not shown". None is calculated, because the circuits are known physics in other words.
Y4 Outside the 26 one box moves: how two metals fall, on our voxels and on the uneven foam, goes from "calculate" to "calibrate, 12 digits by hand", because the project's own gravity note says that it's put in by hand.
Y5 Every kind that has a law passes T15 in the sum. Who keeps the numbers in step differs: by itself, by hand, open.
Y6 The only kinds on which every line runs are known physics itself (smooth space, links laid on it), and those have nothing of their own to predict. On every kind that has something of its own, at least one test is open, by hand or failed. So nothing here is a prediction yet, and nothing is a compression of ours.

---

# Version 3 (written 2026-12-30, 15:51 UTC, before anything new in it was run)

Why a new version. Version 2 was tried twice and never kept. Then another Claude's hunt for baked-in assumptions came in (`/mnt/project-files/independent-audit/assumptions-2026-12-30/CHECK.md`, 15:43 UTC). No mark of the 26 moves by it. It found two questions that the rule never asked, and one hole: a find would have been booked as a failure of the sweep. The rule is still mine, and Grant still hasn't ruled on it.

## What changes in the rule
1. ON THIS DRAWING. "Calibrate" means "free on this drawing", and "calculate" means "nothing on this drawing moves it". Both are only as good as the list of settings. Version 2 said that of "calculate" alone.
2. OUR PICK. Where every particle's weight got a setting of its own, the box says that we put it there. It isn't the kind that says so.
3. DOES IT SETTLE? A drawing has no size, but a real crystal picks its own spacing, where its energy is lowest. So each reason for "free" gets a second question: if the material could change this setting by itself, where would its energy put it? If there's such a place, the setting comes off the list, and whatever shapes that energy goes on it. The answers are: it rests at a place, it runs to an end, nothing pulls it, there's no energy to settle by, not asked.
4. TIED. A mark of its own for one of the 26 that comes out of others by a count or a likeness that is named. It says whether it hits or misses, and it doesn't count as a failure of the sweep. Without a name it does, as before.
5. COUNTS ARE CHARGED. A whole count picked out of N buys no more than the log of N in digits. If the reading of a number chose its count, the number isn't calculated by it.
6. READ THROUGH. Each of the 26 names the law it was read through: nothing but a scale, nearly, a law, or not read yet.
7. Eleven switches. New are A10, one sort of part for all particles, and A11, a setting that the material moves by itself. Each switch now also says what it can't show.
8. T18 AT REST, the same for every material: is the size it was drawn with a place where it stays? Pass: it sits where its energy is lowest. By hand: something not named has to hold it. Not run: nobody has asked. A ninth real material goes in for it, a plain metal, because its spacing is known to come from the electron's weight.

## What I expect (written before the sums)
Z1 None of the 26 moves. 97, 99, 12, none calculated, none tied.
Z2 A metal's spacing follows from the electron's weight and the units, to some 10 percent. Rock salt sits at its lowest energy.
Z3 SIZE: on neat rows and on our voxels every part of the energy goes as one over the size, as long as only Planck's constant and light's speed are in it. So there is no lowest place, and the size is held by hand.
Z4 STRENGTH: the lowest energy of any quantum network bends down along every single component value. So a component value that could move by itself would run to one of its ends and never rest in between. This is a theorem in textbooks; the bench only checks that nothing was misread.
Z5 The trough: with nothing but its own noise it has no floor, because the top quark is too heavy. Without the top quark it would give a Higgs of some 10 GeV, and 125 is read.
Z6 ANGLE: an angle comes back after a full turn, so its energy always has a lowest place. Color's angle rests at nought, and nought is what's read. That is the one place where I expect settling to give a number of the list, and it's the 27th and an old idea (Peccei and Quinn, 1977).
Z7 One sort of part for all: 11 of the 12 weights are tied to the electron's, each lands within a factor of 1.4, and none hits.

---

# Version 4 (written 2026-12-30, 16:29 UTC, before anything in it was run)

Why a new version. The spec under the sweep has changed. Grant tapped "Yes, and add three new lines" at 15:40:31 UTC on the card "Make meter readings the pass marks for every kind of vacuum?", and the framings thread graded every box again at 16:27 UTC. So the spec now has 16 lines and not 13: 14 three directions, 15 the extra pull in galaxies, 16 more matter than antimatter. The pass marks are 56 readings with their errors. Its marks haven't been checked by anybody yet. Version 3 was tried and never kept, so this one stands on it.

## What changes
1. The marks are read from the 16 lines. Three old ones moved: line 13 on links with nothing under them (open to put in), and lines 7 and 11 on strings (both to by hand).
2. Whether a kind's three directions come by themselves, are told or are held by hand is read from line 14, and no longer from a note of my own. On three kinds my note said something else (our voxels, only readings, links with nothing under them), and on flashes too.
3. The 26 stay as they are. Lines 15 and 16 each bring a measured number that is none of the 26: a pull of 1.2e-10 m/s², and 6.04e-10 protons and neutrons for each grain of light. Grant hasn't ruled on whether they join, so they stand apart.
4. "Everything runs" is asked over the 16 lines.
5. Copies are taken of the map and of the particle circuits before a build starts, so that nothing moves under it.

## What I expect (written before the run)
V1 On links with nothing under them the 11 weights that hang on line 13 alone go from "not worked out" to "calibrate, borrowed law". The mixing angles stay open there, because line 11 is still open. So the boxes read 108, 88 and 12, and still none is calculated.
V2 No other box of the 26 moves. Strings have no law here, so their two new marks change nothing.
V3 No kind runs everything any more. Lines 15 and 16 are open on all of them, on smooth space, too. So known physics itself leaves two readings open, and those are the two places where a material could have something of its own to say.
V4 No test of the sweep fails.

---

# Version 5 (written 2026-12-30 16:58 UTC, before it was built)

Why a new version. The page said that a prediction needs a kind on which all of physics passes. That isn't what Grant agreed to at 15:03 UTC ("Those work"). There it reads: a prediction is a digit or an effect that nobody has measured, and it needs a DECLARED REGIME in which every unit test passes. At 15:00 UTC Grant had asked whether anything can be predicted "until we've made a model from a physical vacuum medium that subsumes all of known physics? Or some bulk of it with no clashes?" So the sweep now names that bulk for each kind.

## What changes
1. THE REGIME OF A KIND is what's left once every line of the spec is taken out that is open or fails there. The exact ratios and three of the tests stand under a line and take it out with them if they are open or fail: light's weight and a proton's charge under 4, the three about pace under 3, gravity's waves and two metals falling under 9, the look of things near a mass (T15) under 9, the dark part (T17) under 6. Whether a kind stays at its size (T18) stands under no line and is said beside it.
2. Three places lie outside on every kind: fields strong enough to make pairs, behind a black hole's edge, and waves as short as one part. Grant set them on December 28, 03:01 UTC, for one test, that no state of rest may show. That they lie outside for every line is Claude's choice.
3. WHAT A KIND COULD PREDICT. Each new number names the lines that its reading needs, or says that nothing we know of reads it. A kind could make a prediction if at least one of its new numbers has a reading inside its regime. The first readings are used up in setting the new numbers. Only what comes after them can fail, and that is the prediction. An effect without a digit needs no number first.
4. T1 also asks that every new number says where it can be read.
5. Nothing changes for the 26.

## What I expect
W1 No box of the 26 moves, and no test of the sweep fails.
W2 The regimes (seen beforehand in a printout, so this one couldn't surprise me): smooth space and links laid on it leave out lines 15 and 16 only; neat rows leave out 6, 9 and 11 besides; our voxels 11; only readings 1, 2, 3, 6, 8, 11 and 12; flashes all but 1, 3 and 14; links with nothing under them 6, 8, 11 and 12; strings 6.
W3 Two kinds could make a prediction: neat rows with both of their new numbers, our voxels with two of six. Smooth space has the widest regime and nothing of its own to say in it. On only readings and on flashes the new numbers show only in what's left out.
W4 One exact ratio moves, on one trick: on rows that never repeat, light's pace one way over another goes from "by itself, on this drawing only" to a trim of 18 digits. The one-tile thread has worked out since that such an order can slide against itself, and that an even slide skews the pace by 0.4 to 0.8 of itself. That's its result, and it's being checked.
W5 On the uneven foam that stands still, light's pace one way over another goes from "fails" to "by itself", and light's two hands from "fails" to "open". This one is a correction. I had written that light puts that kind out. The SPICE thread doubted it at 17:02 UTC, and tests 6 and 9 say so, too: it's an electron's own field that is pushed wherever voxels differ, and a bare wave gets by. My own bench shows light alike in all directions there, to 4e-8. So an exact ratio may now have a say of its own where its line fails for another reason.

---

## The bench gets sharper (written 17:44 UTC, before it was built)
The sphere packing thread found a fault that all eighteen tests let pass. On Kelvin's foam the seams come in two sorts, alike by symmetry. Give one sort twice the coil of the other, and scale all coils until the pace is right again: pace, voltage at home and light's noise look as before. I tried it on this bench, and it's so. Nothing watched the coils' shares.
That was the third fault that slipped past, and each time one more reading was added. So T9 asks two more things now, and the second one is meant to end that row:
- LIGHT'S LAG: the share of pace squared that a short wave loses, over (2 pi a / wavelength) squared, along an edge, a face's diagonal and a body's diagonal, a being the cube's edge (the pace itself falls by half of it). Exact: 1/12, 1/24, 1/36 on neat rows, by hand. 5/384 twice, then 5/384 and 7/384, then 19/1152 twice on Kelvin's foam. Those are that thread's fractions, and I worked them out again my own way, from the corners. The same.
- EACH WALL AND SEAM AGAINST ITS OWN SHAPE, on Kelvin's foam and on the random foam: area over gap for a wall, loop over length for a seam, worked out again from the voxels' places alone, by another program's cells (scipy's), and all of them there.
What I expect (seen beforehand: what the lag does with the coil fault, and what that thread wrote about the mended break):
B1 No box of the 26 moves and no test changes its mark, on any kind.
B2 The random foam's walls and seams are what the other program says, to one part in a million.
B3 The coil fault trips T9 by both new questions. A single coil of the 192 that's one percent off trips it by its shape only.
B4 My break "walls of the wrong share" was built wrong. It turned 57 of the 64 six-sided walls, because it told them apart by rounded values and every value is shaken a little. Mended, it still trips T9 and T10, and T18 no longer.

# Version 6 (written 2026-12-30 17:59 UTC, before it was built)

## Why
Grant picked meter readings as the pass marks for every kind of vacuum (15:40 UTC). The hardware map has been graded that way since: 70 readings on seven kinds, and a line of the spec can run in part. Up to version 5 a number stood or fell with its whole line here. That's too coarse now. On our voxels the W, the Z and the ripple have the right weights, by hand, and only one reading misses, how often the ripple is made. On neat rows nobody has shown neutrinos, and that says nothing about a muon.

## What changes
1. EACH NUMBER IS ASKED AT ITS OWN METER. For each of the 26, each exact ratio and each number that follows, `METER` in `thelist.py` names the readings that have to be met on a kind before the number can be read there. Met, whether it was put in, trimmed or came by itself: then the dial test decides, as before. Open, or waiting for another line: NOT WORKED OUT. Missed: NO PLACE. A miss at another reading of the same line isn't charged to the number.
2. ELEVEN OF THE 26 HAVE A READING OF THEIR OWN among the 70 (color's strength is set by the proton's weight, and the bursts will do as well, because what they read over the plain count is color's strength), FIFTEEN HAVE NONE: the six quarks' weights, the lightest neutrino's weight and the eight numbers of mixing. Those are asked at what their own meters lean on. That's my pick, not the map's:
   - five quarks at the proton's weight. Nobody can put a quark on a scale by itself, color has to bind it first
   - the top quark at the bursts and at the W's weight, because it's weighed by what it leaves
   - the lightest neutrino at either swap: there have to be neutrinos with a weight at all
   - quark mixing at a muon's life and at the proton: it's read from how often bound quarks end, against how often muons do
   - neutrino mixing at the swaps, the long one for the first angle, the short one for the other two, both for the twist
3. THE REGIME IS COUNTED IN READINGS and not only in lines: how many of the 70 are met, how many of those are trims, how many are missed and how many are open. A new number can be read where the readings are met that its own meter leans on.
4. A new number whose only reading is one of the 26 themselves can't predict anything. On only readings that's how strongly matter feels the grain of space: dark energy's level is matched by it, one for one, and used up.
5. The bench is sharper (above).
The dial test itself stays as it is, and so do the drawings. On neat rows the map now meets the top speeds by a rule, time in steps and treated like the three directions. My drawing keeps a clock that simply runs, and with it the trim of 19 digits. The map's thread calls that box its least sure one, and its marks are being checked. So the box says both, and the drawing waits.

## What I expect (worked out by hand from the map's two files, before the run)
M1 None of the 26 is calculated on any kind, and none is tied.
M2 Of the 208 boxes 74 say calibrate, 133 not worked out, 1 no place. Smooth space and links laid on it keep all 26. Neat rows go from 14 to 10 (the top quark and the three neutrinos leave). Our voxels go from 15 to 10 and change places: the bias, the weak force and the Higgs come in, five quarks and three neutrinos go out. Only readings go from 13 to 1 (dark energy's level), links with nothing under them from 13 to 1 (1/137), flashes from 1 to 0, strings stay at 0.
M3 "No place" nearly empties, from 12 boxes to 1: dark energy's level on links with nothing under them.
M4 Readings met: smooth space and links laid on it 68 of 70, our voxels 46, neat rows 41, flashes none. Those are the map's own counts, so they only test that I read its file right.
M5 Lines that run at least in part: the framings thread guessed 14, 12, 12, 10, 8, 5 and 0 for smooth space, strings, neat rows, our voxels, links with nothing under them, only readings and flashes. I expect the same.
M6 Still only neat rows and our voxels have a new number that could be read, two each.
M7 No test of the sweep fails. Against nature the same five misses as before.
M8 The exact ratios lose some passes: a proton's charge over an electron's waits for color on our voxels, on links with nothing under them and on only readings.

## The map's marks move once more (written 18:12 UTC, before the build with them)
The independent check of the map is through (18:06 UTC): 34 marks change, and the map's thread has taken all of them (18:10 UTC). By then I had two trial builds of version 6 with the marks from before, and M1 to M8 were held against those. The rule stays as it is. What moves is what other threads say that each kind has been shown to do: links with nothing under them lose 14 of the 33 readings they met, strings 12 of 43, only readings 2 of 9, flashes gain 4, and smooth space needs one trim less.
What I expect:
N1 One box of the 208 moves. Dark energy's level on only readings waits for light now, so nobody has worked it out. 73 say calibrate, 134 not worked out, 1 no place, none calculated, none tied.
N2 Readings met: smooth space and links laid on it 68, our voxels 46, neat rows 41, strings 31, links with nothing under them 19, only readings 7, flashes 4.
N3 Still only neat rows and our voxels have a new number that could be read, two each. No test of the sweep fails, and against nature the same five misses.

## One more way to count light's waves (written 18:12 UTC, before it was built)
The thread that reviewed the gas proof offers a count that needs no strength and no size: the coils that a slow wave drives, less the coils that a steady pattern drives (the rank of the table of seams at a slow wave, less its rank at none). That's how many waves start from nought. Its reason is a short proof of its own that nobody else has read (`/mnt/project-files/gas-proof/two_waves.md`).
Looking at my bench for it, I found that my own count was half a count: it could only say two or three, never one or none. So T9 counts by the wiring now, and the old reading stays as a second look at whether a third wave runs nearly as slowly.
What I expect:
B5 Two waves on cubes, on Kelvin's foam and on the random foam, and no pattern that rests besides the charges. No mark of any test changes.
B6 Cubes with coils on one sort of square only give one wave and one pattern that rests, and T9 says so. That's a new break, so there are twenty-two runs.

## Neat rows are drawn the way the map judges them (written 18:18 UTC, before it was built)
The drawing of neat rows waited for the check. The check is through, and the box that the map's thread called its least sure one stands: the law that runs the rows is taken from a grid of four like directions, a step of time being the fourth, and that likeness forbids two top speeds. So the drawing follows. Rows with a clock of their own and links to the neighbors only still need a trim of 19 digits. All fourteen tricks were worked out on such rows, and so were the parts that stretch, and they keep it.
What I expect:
D1 No box of the 26 moves. On neat rows an electron's top speed over light's goes from "set by hand to 19 digits" to "calculated, by a likeness that's named", and what is kept at nought or one by hand goes from one to none.
D2 T14 goes from "by hand" to "not run" on neat rows, because gravity's pace and falling alike are still open there. On the tricks and on parts that stretch nothing moves.

# Version 7 (written 2026-12-30 18:47 UTC, before it was built)

## Why
The independent check of version 5 came in at 18:33 UTC (`/mnt/project-files/independent-audit/sweep-v5-2026-12-30/CHECK.md`, nine readers and three skeptics, all Claudes). Its build repeats to the last box. Its first point: Grant asked about a material's PROPERTIES (typed 13:13 UTC: "how you're classifying what material properties we would logically need to calibrate, vs. calculate"), and the summary answered for known physics' 26 numbers. The other seven are sentences that give way, a circuit form that was missing, and tests that were too kind.

## What changes
1. THE ANSWER COMES FIRST. For every kind three lists, made by the program out of the kind's own file (`answer.py`), each line with its reason in the geometry:
   - measure it (calibrate): what the drawing leaves free. Sizes, strengths, angles, levels.
   - calculate it: what can be counted, what a likeness or a whole turn forbids, and what then follows.
   - trim it by hand: what known physics has exactly and this drawing leaves free.
   The rule in one sentence: GEOMETRY FIXES WHAT CAN BE COUNTED AND WHAT A SYMMETRY FORBIDS. IT LEAVES EVERY SIZE, STRENGTH, ANGLE AND LEVEL FREE.
2. T4 for the ten real materials names each miss and boxes it: within one point of what it was on December 30, and everything else has to hit. Up to now any miss would do. Sodium's 4.18 counts as a miss from now on, because the same 4.18 comes out for every plain metal, where 2 to 5.6 is read.
3. Two tests more, so twenty. T17 is called "Dark energy" now, because that's all it judged. T19 "Dark matter": by hand wherever a stuff can be put in and pulls, open where gravity is. If a kind promises to do without a stuff and that fails, the promise fails and not the kind. T20 "Its regime": the counts have to be the map's own (`counts.tsv`), and which new numbers can be read there has to be what was written down beforehand.
4. T16 and T18 want more than a typed word. Which of the 26 were put to a kind's own drawing is written down a second time (`ASKED` in `thelist.py`), and the two have to agree. A kind that's said to rest, or to be held by hand, needs a sum, a source or a holder with a name.
5. Dark energy gets five forms more: a second coil that remembers how fast space grew earlier (its current, and its own energy), the energy that two coils share (the textbook's mutual inductance), and the energy that the two dark parts share. I SAW TRIAL FITS OF THE FIRST THREE BEFORE WRITING THIS (18:36 UTC), so they are no forecasts.
6. A strength may rest in between once charged matter is on the net. The two ends are worked out on endless cubes to leading order (`engine/settle.py`). WHERE it would rest isn't worked out, because that would be held against 1/137, and that's a try.
7. A table of what the open boxes wait for, and one of effects with a pattern, which need no reading first.
8. `history/` and the builds are left out of the fingerprint.

## Sentences that give way
- "It decided most answers" (known physics' law at the parts). In version 6 it's 9 of the 21 boxes that say "calibrate" on kinds that aren't known physics itself. In 82 of the 134 open boxes it would say the same, if their meters ran.
- "Each time the drawing left a setting free." In 9 of the 12 we had put that setting in ourselves. What's left: 1/137 on neat rows and on our voxels, and color on neat rows.
- "Only rows and our voxels could make a prediction." They are the only ones with a new number that we know how to read inside their regime. An effect with a sign or a pattern needs no reading first, and smooth space owes one, too: two paces of light in a strong magnet.
- "A strength: never in between." True for one value alone, and for light alone at its own pace.
- "Dark matter as a response: told from a stuff in one place only." Better: a response to visible matter alone can't make a dark lump where none ever was.
- "With a memory it can fit." A delay alone isn't enough. It needs motion of its own and an amount set at the start, and then it moves like a stuff.
- "An electron on an uneven foam flies a third of a millimeter at the most." That was for voxels of 3.5e-29 m. At 1e-31 m the same sum gives 1 to 12 cm (the check's sum; mine by scaling gives 12 cm). Out at 1e-31 m. Smaller voxels are open.
- "46 more numbers" for top speeds: at least 46.
- "4e-7 of the depth's effect" is rounding. By algebra no pure number moves, if every setting turns the way its units say.

## What I expect
P1. No box of the 26 moves: 73 to calibrate, 134 not worked out, 1 without a place, none calculated and none tied.
P2. The three lists for our voxels say what the check's ten lines say: four units, the width, 1/137, five strengths of its own, color and the particles' weights, dark energy's level to measure. Walls, seams, pure shares, two waves without weight, one over distance squared and whole charge to calculate. Trims of 19, 15 and 12 digits.
P3. No test of the sweep fails. The same five results fail against nature, because T19 fails nowhere: it's by hand or open.
P4. The strength: one kind of matter runs to the strong end, two stay undecided at leading order, three have to rest in between.
P5. The breaks go from 22 to 31, and all come out as they should.
P6. The energy that the two dark parts share: its strength is nought within 2 errors, as the check's reader found.

## Added at 19:00 UTC, still before anything was built
A second check came in at 18:57 UTC, on which reading each number is asked at and on the bench (`/mnt/project-files/independent-audit/sweep-v6-meter-leans-2026-12-30/CHECK.md`, three readers, no second round). I tried each point in the code before taking it.

Taken:
9. WHAT THE OPEN BOXES ARE is said beside their count: how many would say "calibrate" if their meter ran, how many are strings, how many have no sum at all. All of them are gaps in our work, and none is a finding about a material.
10. THE TOP is asked at the proton's and the W's weight: no top is made at the 3 and 10.5 GeV where the two bursts are read, and what it leaves needs color to bind. CHARM is asked at both bursts and BOTTOM at the higher one: their weights are read from how such bursts grow (arXiv 0709.2020), and no proton is needed for that. None of these sets the weight, they only have to run first.
11. For the eight numbers of mixing the texts say now that none of the 70 reads them. A swap's length moves with the neutrinos' weights and not with the angles, and a muon's life and a proton don't move with the quarks' angles.
12. The Z's weight set the weak share, so it says that over again and checks nothing. The W stays a check. The proton checks something only where bursts set color.
13. THE CHOICE OF READINGS IS PART OF THE RULE. Its mark stands in `criterion.json`, and T12 fails if somebody changes a reading without changing the rule. T8 asks that the eleven numbers with a reading of their own sit one for one at the eleven readings that the map itself marks as setting a number. An entry without a reading counts as open.
14. TRIMS ARE TESTED. T6 asks that every exact number reads what it should, also where it's set by hand. Up to now a top speed typed as 1.01 passed.
15. CUBES are held against their own shape like the foams. Up to now their error was typed as nought.
16. "One top speed comes out on neat rows" gives way to: ONE TRIM GAVE WAY TO A RULE THAT IS PUT IN. The law treats a step of time like a step along the rows, for light and for an electron alike. Nothing in the rows makes that rule. T9 runs it now: two waves, lag 1/6, 1/8 and 1/9 of the squared share of a step (12 to 9 to 8), and an electron by the same rule falls short of light's top speed by a sixth of its own squared share of a step. Rows whose clock simply runs have 1/12, 1/24, 1/36 (6 to 3 to 2). I had run both on paper before writing this. Light's noise is 632,000 J a cube with time in steps, 755,000 J with a clock that runs.
17. Strings don't say "calculate if it ran" any more. The shape would be PICKED, by these very numbers, and a pick isn't calculated. The one sum in print of quarks' weights runs along a setting of the shape that's still free (arXiv 2402.01615).
18. Neat rows' dark part leaned on rows that rest by themselves, and test 18 says they don't. It says now "if something held them at rest".
19. With only one of light's two strengths left in, 1/137 does come out, on rows bound by a rule: near 0.08, eleven times too large (2009.04499, our sum). "None is calculated" holds as long as the second strength is allowed.

Not taken, or not that way:
- "Color on our voxels: not worked out." It's asked at the bursts there, and the map says that they run on our voxels, with color's push put in. So "calibrate" stands. The row's name says now that either a proton or bursts read it.
- "Give dark energy's level one mark on flashes and on bare links." Those marks are the map's: on flashes only the simplest wobbles were tried, on links the version worked out has the wrong sign. T17 says beside its "fails" that the map leaves the reading open on flashes. I've passed it on.

What I expect of this part:
P7. 74 to calibrate, 133 not worked out, 1 without a place (the checker's own trial says so, so it's no forecast of mine). Three boxes move, all on our voxels: charm and bottom open, the top shuts. This takes the place of P1.
P8. Of the 133, 82 would say calibrate if their meter ran, 26 are strings, 25 have no sum.
P9. Of the 74, 37 sit at a reading of their own and 37 at one that Claude picked.
P10. The new checks in T6, T8, T9 and T12 pass on every material.
P11. Six breaks more, so 37: trims typed as 1.01, all coils on cubes a hundred times too large and all capacitors a hundredth, one direction's capacitor off by 0.1 percent, all fifteen leaning numbers asked at the electron's weight, one number with no reading at all, and two neutrino readings marked as met on neat rows.

# What came of it (begun 2026-12-30, 16:41 UTC, after build 77f4968b24dd, and carried on after each build)

## Added while building versions 3 and 4 (none of it moves a mark of the 26)
- ARGON, thinned out, is a tenth real material. Another thread reviewed the proof that a gas's law comes out of its parts and offered it.
- T9 asks two more things on every net: that nothing drives itself when nothing is put in, and that the voltage at the charge's own place is the exact one (0.2527310 on cubes, 0.2842979 on Kelvin's foam). The sphere packing thread wired one link to the wrong voxel and gave the walls a wrong share, and both had slipped past.
- T1 refuses a mark on the map that it doesn't know.
- Where numbers are tied by a named count, all combinations are asked in terms of what is calibrated, with every mix rounded to a hundredth. Otherwise the two ways of counting trip over rounding.
- What follows from a named tie that misses may miss along with it, and that is no failure of the sweep.
- `trybreaks.py` breaks the sweep on purpose in seventeen ways, and `breaks.tsv` says what each one tripped. All seventeen came out as they should.

## Version 1
X1, X2, X3, X4 and X7 came. X5 came in part: the kinds also differ in how many of the 26 are worked out at all. X6 (ours has the most new numbers) came only because our list goes deepest.

## The assumptions (E1 to E9 stand in `assumptions.md`, written 14:50 UTC)
E1 came. Four ways of turning everything in step stay unseen on every kind that has a law, one for each unit.
E2 came in part. On smooth space, on both kinds of links, on strings and on only readings it comes with the drawing. On our voxels it's by hand. On neat rows and flashes nobody knows, and I had said "by hand".
E3 came: 28 with neutrinos that are their own twins, and at least five more for dark matter and the start.
E4 was WRONG for neat rows. They keep all 14 of their boxes with the bench alone, because each particle has a filter of its own there, and we put that filter in. Our voxels keep 2 of 15, as expected.
E5 came. E7 came. E9 came.
E6 came, but for one word: the form that goes with the vacuum's age needs no number besides the level, and I had said one.
E8 came. A response with a memory can be told from a stuff in one place only: who charged it.

## Version 2 (Y1, Y2 and Y4 had been seen in a trial run before they were written down)
Y1, Y2 and Y4 came. Y3 came: the circuits read 7 of the 26, all 7 "calibrate" again. Y5 came. Y6 came as long as the spec had 13 lines, and V3 takes its place.

## Version 3
Z1 came. Z3, Z4, Z5 and Z6 came.
Z2 came, and something came with it that I hadn't foreseen: sodium's spacing lands 4.7 percent high (4.18 against 3.99 Bohr radii), but its stiffness comes out at 1.48 GPa where 6.3 are read. The drawing leaves the metal's cores out. So sodium stands as a miss.
Z7 was WRONG in the count: ten weights are tied and not eleven, because two are used up, one for the loss at a stage and one for the size. Nine can be tested, and none hits. The worst is off by a factor of 1.38.

## Version 4
V1, V2, V3 and V4 came. 108 to calibrate, 88 not worked out, 12 without a place, none calculated, none tied. The eleven boxes that moved are all on links with nothing under them.
After that the map moved twice more, so it was built again at 16:52 UTC (build 1f91c3e4eaad), and no box and no test moved. The pass marks are 59 readings since 16:31 (the independent check had asked for three more). Lines 14 to 16 are sorted into local or bulk since 16:42, so T11 asks for all 16 lines now. It also says where the two tables of the map differ: on strings the map runs line 8 by hand and the sort leaves it open, because no version has both of the lines it's made of.

## Version 5
W1 came: no box of the 26 moved, and no test of the sweep fails. W2 came. W4 and W5 came, and those three boxes are all that moved.
W3 came only in part. Two kinds could make a prediction, with two numbers each, as I'd said. But I had written that smooth space has "nothing of its own to say" in its regime. Smooth space, and links laid on it, very likely have one number of their own: how strongly gravity minds sharp bends. Gravity at short distance would read it. Nobody has worked out its size, so it says where to look and gives no digit.
What else came with it:
- T1 caught something in the first trial. One new number of flashes, how the dice fell, had no word on where it can be read.
- `trybreaks.py` has two breaks more, a new number with no word on where it's read (T1 notices) and a line missing in the sort into local and bulk (T11 notices). All nineteen come out as they should.
- A kind that's out makes no prediction, even where one of its numbers could be read. A reading has already spoken against it.
- ARGON was wrong, and the thread that offered it found out through its own check (17:24 UTC). The "measured" heat conduction of 17.83 was worked out from the stickiness by theory. Read directly it's 17.61 (I've opened the paper, PMC4872688), and hard round parts miss it by 2.1 percent. At 500 K the stickiness misses by 13 percent. So argon is the fourth real material that has to show a miss, and 5/3 still holds.
- THE MAP'S MARKS were checked by another Claude at 16:57 UTC, and I read that only after the first two builds of version 5. It would change 21 of the 112 boxes, some only if the grading rule is read one way. I hadn't written down what I expect from it. Built twice more with its changes (`otherwise.py`): none of the 26 is calculated either way, no test of the sweep fails, only neat rows and our voxels could make a prediction, and eleven boxes move, all on links with nothing under them. The regimes shrink by a line or two (`result.md`).
- The Bullet Cluster thread has moved one of its numbers (17:09 UTC): a response with a memory has to pull with 1 to 4.1 times the threshold, and not 1 to 3.6. No mark hangs on it.

## The sharper bench
B1, B2 and B4 came. The random foam's walls and seams are what the other program says, to 2 parts in 10^11.
B3 came in one half. The coil fault trips T9 by both questions. But on Kelvin's foam a single coil that's one percent off is seen by the lag as well, and I had said by its shape only. On the random foam only the shape can see it, because nobody has an exact lag for a random foam.
B5 and B6 came. Two waves on all three nets and no pattern that rests. With coils on one sort of square only there's one wave and one pattern that rests, and T9 says so.
I WAS WRONG ABOUT THE LAG. When the sphere packing thread offered it, I left it out and told it that the lag catches nothing the other readings don't. It alone saw coils of the wrong share.
While breaking the sweep on purpose the breaks hung once, because four workers with four threads each got in each other's way. Each has one thread now.

## Version 6
M1, M2, M3, M4, M5, M6 and M8 came with the marks from before the check: 74 to calibrate, 133 not worked out, 1 without a place, and the regimes that the framings thread had guessed.
M7 was wrong at first. The first trial had eight misses against nature and not five. Three kinds of ours marked a whole line as missed, and readings they never touched went down with it. They name the reading now, and it's the same five as before.
One thing I wrote down late: that bursts of particles will do for color's strength went into the text after a first quick count. M2 had counted that way already.
N1, N2 and N3 came: 73, 134 and 1. One box followed the 34 marks.
D1 and D2 came.
What else came with it:
- T6, the round trip, tripped over a tie that has a name: with one sort of part for all, the top quark and the neutrinos are tied and miss, and their meters are open now, so T6 took them for failures. It leaves out what's tied by name now, whether its meter runs or not.
- T16 said "asked of its own drawing: 0 of the 26" where the one box that was asked has no meter that runs. It says that now.
- T8 asks more: a line's mark has to follow from the marks of its readings. T1 refuses a mark on a reading that it doesn't know.
- One sentence on the page went stale (ten of twelve weights tied) and the build noticed.
- The comparison with the first check's marks (`otherwise.py`) is over, because the map has moved. It lies in `history/version5/`.
- `trybreaks.py` has three breaks more, two on the coils and one with coils on one sort of square only. All twenty-two come out as they should.

## Version 7
Build 0654ce029eb1, 19:34 UTC (the first one for keeps was e8448101049b, 19:20 UTC, with the same boxes). P1 was taken back before the build, P7 stands in its place.
P2 came. The program's three lists for our voxels say what the check's ten lines say, and more: the 9, 19, 26 and 108 digits stand beside the 19, 15 and 12, and the weak force, the Higgs and the bias are to measure, because version 6 meets them by trims.
P3 came: 0 tests of the sweep fail, and the same five results fail against nature.
P4 came. One kind of matter runs to the strong end, two stay undecided at leading order, three have to rest in between.
P5 and P11 came only after a mend. There were 37 breaks. In the first run 36 behaved, and the last one, one sort of part for all particles, tripped T16: the second list of what was put to a kind's own drawing didn't know a kind's variants. It does now. With one more break, on the limit of the width (below), there are 38, and all behave.
P6 came: the coupling reads -0.04 to 0.00, each to 0.02, so at most 1.5 errors from nought.
P7 came: 74, 133, 1, none calculated and none tied. Three boxes moved on our voxels, and the same three on the uneven foam, which copies them.
P8 came: 82 would say calibrate, 26 are strings, 25 have no sum. P9 came: 37 and 37. P10 came.
What else came with it:
- A SLIP OF MINE in "Sentences that give way" above: "In 82 of the 134 open boxes it would say the same". By the program it's 77 of 134 in version 6 (the check had counted 77, too) and 76 of 133 now. The 82 count six more that a kind's own drawing would answer: the top quark and the three neutrinos on neat rows, and dark energy on only readings and on flashes.
- One sentence on the trial page had holes in it, where the program should have put numbers. The build stops now if a sentence has a hole.
- Real materials: the misses were written down by name and size from the run of version 6. So T4 asks whether they stay, and not whether I foresaw them.
- The headline of the page said for one trial build that every size, strength, angle and level "has to be measured". It says "so far" now. Nobody has shown one that comes out, and a strength with charged matter on the net may still come to rest by itself.
- TWO LIMITS ON A WIDTH WERE WRONG, in this version for its first half hour on the page and in version 6 before it. I found them while writing this up, against the one-tile thread's result.
  - For our voxels the page said that four gamma-ray bursts "leave voxels of up to some 4e-31 m". One burst can't limit that split, because light that swings along one of the two waves stays as it is over any distance (another Claude's check of the one-tile order). Six blazars in X-rays leave up to some 1e-26 m, if the foam keeps one direction all the way. So the check of version 5 was right to call the split far too small to see at 1e-31 m, and the page says so now.
  - For neat rows it said 3.7e-31 m. That's the limit for foams as they fell. By the same test rows whose clock simply runs have to be finer than 3.4e-31 m, and rows where time comes in steps like the rows finer than 2.0e-31 m, whatever an electron's hop. With the plainest hop it's 1.6e-32 m. The map's 4.5e-31 m asks for less: only that hard light doesn't fall apart, with the plainest hop.
  - The bench works that limit out now (`crab()` in `engine/nets.py`). A full balance of energy and push with 80 digits, light on rows and nothing left out, gives the same three numbers. T9 holds it against the four numbers that test 11 wrote down on 2026-12-27, and a new break takes it with half of light's lag. NO MARK OF THE 26 HANGS ON A WIDTH, so no box moved.
- Left out on purpose, as candidates for a next version: two orders without repeats that the one-tile thread built in the sweep's form (their marks are its own and nobody has read them), and its lead that a grid of four like directions with 24 links would move the limit on the rows' width from some 2e-31 to about 1.1e-26 m.

## What the rule leaves open
- Which readings the fifteen numbers lean on that have none of their own among the 70. That's my pick. `engine/readings.py` names a reading for each, with value and source, in case the spec wants them.
- Grant hasn't ruled on it.
- A third mark, "fixed by a question", is offered by the sphere packing thread: a number that geometry settles only after somebody says what is to be largest or smallest. It waits for Grant's word and isn't built in.
- Whether the two numbers of lines 15 and 16 join the 26 waits for Grant, too.
