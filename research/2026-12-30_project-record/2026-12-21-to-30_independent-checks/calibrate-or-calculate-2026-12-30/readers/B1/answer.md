# Attack on the rule (reader B1)

From the files: RULE.md and NUMBERS.md. All physics examples are from memory. My sums are in sums.py (toy tables only). "Sure" means I would bet on it.

**In one line:** the test is sound at saying "not calculated". It is weak at saying "calculated", because that verdict depends on a list of settings that nobody checks.

## 1. Drawing or setting?

One vacuum alone has no settings. Only a family of vacuums has them. So the verdict belongs to the family that the grader allows. (Sure.)

If two writings allow the same family, the verdict can't differ. Only the reason can. A ladder of coils and capacitors can be written as coil and capacitor, or as pace and impedance. In my toy table, rewriting left every verdict alone. But number 1 was moved by one setting before and by three after.

If one writing leaves a part out, the verdict flips:

| Ordinary thing | Calculate | Calibrate | What was left out |
|---|---|---|---|
| Two equal halves of a voltage divider | exactly 1/2 | a load of ten times one half gives 0.476 | the load |
| How much a bar thins when pulled (Poisson's ratio) | 1/4, straight springs only | free, steel some 0.29 | springs that resist bending |
| Height over width of a hexagonal crystal | 1.633, touching balls | magnesium 1.62, zinc 1.86 | unequal bonds |
| Electron's magnet, before small corrections | 2, smallest wiring | free, an extra magnet term breaks no symmetry | the extra term |

So the rule's own showcase, "whatever parts you solder in", holds only for equal parts with no load. **A missing wire is a strength set to nought.**

## 2. Where one moving setting doesn't prove "calibrate"

| Case | Example | Right box |
|---|---|---|
| It dies away for long waves | waves on a square net of equal coils and capacitors get one pace in all directions, whatever the spacing | calculate, with the leftover |
| It's only a name | the phase of a whole wave; a choice of bookkeeping | not a setting |
| Balance holds it | three equal soap films meet at 120 degrees | calculate, if balance rests on alikeness |
| It moves but can't reach | Poisson's ratio can't pass 1/2 in an evenly alike solid | a miss |

The last row is a real hole. As written, a "calibrate" box can never fail.

Bookkeeping matters here too. The weak share is 0.2312 in one common bookkeeping and some 0.223 in another. Quark weights also depend on the scale where they are read. NUMBERS.md states neither.

## 3. The 67 million sets

With one setting for each number, a set gives only its own members. That was put in by hand. Trying all sets proves that the program adds up. It doesn't prove that the material has those settings, that the law is right, or that the vacuum needs 26.

The two methods read the same table, so their agreement checks arithmetic only. The search finds only relations that are already in the table. One true relation among three numbers would show up as 25,165,824 hits (formula checked by brute force on ten numbers).

Two more traps:
- A yes/no table hides relations. Two numbers can share the same pattern and be tied or not. Real strengths are needed.
- An unknown entry stored as nought becomes a false "nothing moves it".

## 4. Picks

A net picked out of very many so that numbers come out is fitted, not calculated. Point 4 lets in by the back door what point 5 throws out. "They need no digits" is true only for short lists.

Fractions with bottoms up to 100 are 3,044 picks. They hit any target that I drew between 0.1 and 1 to within 1 percent, some 33 times each. Ten thousand random picks spread over a factor of ten give some 87 lucky hits at 1 percent.

A good pick is made by one reading and then tested on others. Three colors is such a pick.

## 5. NEW NUMBER

Two people would not list the same settings. One writes spacing, stiffness and mass. Another adds bending and next neighbors. If two readings pin three settings, one blind direction is left, and any of the three can get the blame.

So the label on a single setting isn't well defined. The count is: settings minus rank. (Rank is how many settings the readings really pin.) But that count grows with detail, so a vague kind looks better than a well-described one.

## 6. The five reasons

They're not complete, and two are shaky.

- **AMOUNT is missing:** how full, how dense, how warm. Doping in a chip is one.
- **Dice are missing.** Orbit sizes of planets are an example. The same drawing with the same settings gives another number. Geometry then gives the odds, not the value.
- **SIZE is used up.** The four unit values already make a length. Any later size is a ratio, so it's STRENGTH or SHAPE.
- **LEVEL contradicts itself.** If only differences count, turning it moves nothing. It needs a named reader, such as gravity.

## 7. The coarse grade

It's not harmless.

- Doubling 1/137 moves the electron's magnet by 0.116 percent. Coarse says "calculate". The reading is some nine billion times finer.
- Doubling nought gives nought, so every missing wire passes.
- Doubling a level has no meaning, because its nought isn't marked.
- Doubling 120 degrees leaves the cosine unchanged.
- One percent of an exact nought is nought.
- Coarse breaks "how many is fixed by the material". In my three-number toy, one number was enough on one route, and another route needed two.

## What to add

| No. | Sentence |
|---|---|
| 1 | List every part that the drawing's symmetries and whole counts allow, also when it is set to nought. |
| 2 | CALCULATE must name the count or symmetry that stops every mover. Without a name, write NOT SHOWN. |
| 3 | Grade a reading: state wavelength, bookkeeping and what counts as a hit. If a move dies away, write the leftover beside the measured limit. |
| 4 | If the material pushes a setting back, it isn't free. Grade what sets the balance. |
| 5 | CALIBRATE must show that the measured value can be reached with the others still matched. Otherwise it's a miss. |
| 6 | Write the settings from the parts before opening the 26. Mark each entry yes, no or unknown, and plant one known relation as a test. |
| 7 | For each pick, state how many were on offer and which other reading chose it. Otherwise it counts as fitted, unless it gives clearly more right digits than the choice cost. |
| 8 | Count blind directions, not names, with equal detail for every kind and for known physics. |
| 9 | Add AMOUNT and DRAWN BY LOT. |
| 10 | Use small turns against the reading's own error. Keep 1 percent for display only, never for CALCULATE or for sets. |

## Errors in the lists

"Color's angle" stands under the exact ones. Known physics does not get it from geometry. It's a free angle that happens to read below 1 in 10^10. On that line known physics has to trim too. (Sure.)

Also, the lightest neutrino's weight has only an upper limit, so no hit or miss is possible there. (Sure.)

Line 2's 377 ohm, with the electron's charge and Planck's constant given, is 1/137 in other clothes. Count it once. (Sure.)

## What is good

- One free setting is enough to refuse "calculated", once section 2 is ruled out.
- Form and value side by side.
- Units first.
- Misses count, and fits don't.
- NOT SHOWN has its own box.
- "How many is fixed, which is our choice" is right at the fine grade, away from special points.
