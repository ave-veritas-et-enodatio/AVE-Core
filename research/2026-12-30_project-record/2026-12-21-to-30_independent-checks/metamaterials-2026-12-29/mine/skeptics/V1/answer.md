# V1: last look, first half

## 1. Q2: HOLDS, two sentences to change
Counted three ways: one copy at the center, one at each of two corners, same hand, nothing elsewhere. Still so with time reversal broken. Other windows gave 1, 2, 6, 8, 11 or 14 copies.
- **MUST.** "a wall carries exactly three copies of one hand" -> "a wall CAN carry exactly three copies of one hand, in a finite window of settings". The second-neighbor hop needs the opposite sign and less than half the first one's strength. With the same sign the corners have the other hand.
- **MUST.** "All twelve turns of the cube keep each of them in place, so no skew is allowed, light's force included" -> "Twelve of the cube's 24 turns keep each of them in place (the others swap the corners). That's enough: no skew is allowed at lowest order in the wave's turn, light's force included." At the next order the corners have one: 7e-10 at 1e-31 m and 2e15 eV, where 3e-20 already makes electrons shed light. So the electron has to be the center's copy, unless that's trimmed, too.
- **SHOULD** add: "Copies at different places in the zone don't mix, and quarks and neutrinos do."
- Unlike weights: HOLDS.
- "About 1e-3" for three faces: HOLDS (1.3e-3 to 1.4e-3, faster along the axis). 17 or 18 digits: HOLDS.

## 2. Q1: HOLDS
Uneven second plus third neighbors set every skew to nought for any three weights. What's left is some 1e-30. Digits: 20 or 21; 4.7 or 5.7; 1.2 or 2.2. All three sizes are right.
- **SHOULD** add: two more settings are enough only if the longer hops are uneven in the ports' own pattern.

## 3. Line 7: both marks HOLD, two sentences to change
Right: 0.540 and 0.469; 69 stages on one half, 66 on the other (there light's own tie makes the whole weight); 18 stages; 42 against 35.
- **MUST.** "In the loss per stage that's 13 percent" reads as if the loss may be off by 13 percent. That would change the weight 250 times. -> "If the loss per stage (in dB) is off by 3 in 1000, the weight changes by 13 percent. For a quarter it may be off by 5 in 1000."
- **MUST.** "The stack still needs some 70 stages" -> "some 82 to 85 stages at 6 dB, some 92 at a share of 0.54, as long as the far halves stay light". The left neutrino has the same label and gets the same tie: 1.3 keV at 70 stages, against a limit of 0.45 eV (from memory). At 0.54 the electron's own is 0.26 MeV.
- **SHOULD.** The map's README never defines the marks, and says "by hand" of rules, too ("three rules by hand"). Add to your Words: "or an extra rule is needed". And to the case: "next stage only is no extra rule, because rows are tied to nearest neighbors anyway."

## 4. Q3: numbers HOLD, the condition doesn't
9.2e-35 m, 2.9e-40 m, 54,000 times, fourth power, 6.2 million J: right.
- **MUST** (headline 3 and Q3). "out only if the parts' settings stay put" -> "out unless all settings move in step". Out of step is out, too: 1/137 holds to 1 part in 10^8 of the growth.
- **SHOULD.** "at least five dials" -> "at least six": on the rows empty space's level has to rise as the fourth power of size.

## Whole draft
- **MUST.** Headline 2: "without any skew" -> "without any skew at lowest order, in a window of settings".
- **SHOULD.** "light's own line is closed but for what gravity does" goes against Q9. Add "and a slow twist".
- **SHOULD.** "0.1 to 0.2 to its stiffness": say of what (some 11 in the same units).
- **SHOULD.** Box: "one share" is for one weight. Each further weight is one more setting.

Sure: 1's count, 2, 4. Likely: 66 stages (first order only). Not settled: whether light's force brings next-order skew to the center's copy once time reversal is broken (`bcc5.py` didn't converge).
