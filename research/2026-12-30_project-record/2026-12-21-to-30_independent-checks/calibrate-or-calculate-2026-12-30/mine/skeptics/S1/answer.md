# S1: D0 to D4

Scripts here: recount.py, cmp.py, bench.py (output in stack_out.txt), ice.py, last.py. "File": I read it. "Sum": I ran it. "Memory": unchecked.

| Claim | Verdict |
|---|---|
| D0 | HOLDS WITH A CHANGE |
| D1 | HOLDS WITH A CHANGE |
| D2 | HOLDS |
| D3 | HOLDS WITH A CHANGE (the split isn't fair) |
| D4 | WRONG as worded. The ninth claim is right |

## D0
Right (sums): 208 boxes, 97, 99, 12, 0. Two reruns give the same boxes.tsv, byte for byte. Both blind graders agree in all 208 boxes, not only in the totals.

But they had the 13 marks. A plain lookup (put in or by hand: calibrate, open: not shown, fails: no place) fills 184 boxes the same. The other 24 are strings. The graders called 53 and 45 boxes toss-ups.

True: "Both graders filled in all 208 boxes the same. They had the map's marks, and those alone settle 184. So this checks that the rule was applied rightly, and not the marks."

## D1
"Nobody has shown one" and the quoted title are right. "For 111 the drawing hasn't answered" is off: "no place" is an answer. Unanswered are 99. For 48 of them the file says "calibrate" if the line ran, for 26 (strings) "calculate", for 25 (flashes) nothing. On smooth space and links laid on it all 52 are answered, so there "geometry fixes none" stands, as far as the list of settings goes.

## D2
Holds (file). Smooth space has 31 settings for 31 readings (the 26, four units, color's angle), worked backwards. In fairness: the author expected this in writing (X2).

## D3
**Neat rows: the core is right.**
- Light (sum): on cubes and Kelvin's foam I made coils 1.1 times larger and capacitors 1.1 times smaller. Same drawing, same pace, and the push grew by 1.100. So 1/137 is free on both.
- Weights (sum): yes, stack.py shows it. The lowest wave weighs (1 - w²) times w to the number of stages, where w is the share kept at each stage. It checks this for all twelve shares, on 12 stages. I did 61 stages with 60 digits: all twelve weights are reached, with shares from 0.36 to 0.61.
- Limits: T7 never looks at that check. The wave is alone, without light or color. Nothing here runs color on cubes, that rests on the map and a paper (1406.4088). The values at one part still come from known physics' law, carried down.
- Three of the 14 are weaker. The map says "Neutrinos with left halves only fall under line 11", and that's open on rows. So 11 are solid.

**Our voxels.** 1/137 is shown. The electron's weight isn't plainly borrowed: the datasheet lists its own setting (a step next to the making of a pair), and the map marks it by hand. Nothing in src3 shows it.

**Readings 0 of 13, links 0 of 2.** Right by the code (`smooth_law`). The page says that this law stands in only "where a line is open". It also does so on these 15, whose lines run. Add that.

**Flashes 1 of 1.** Too kind. The panel's setting is how the dice fell, and the draft's R5 says nobody can turn that. The middle is put at nought by hand.

**The marks don't draw this line.** 67 of the 97 rest on "put in", 30 lean on "by hand", none on "itself". Links' two are "put in" just as rows' are. The split comes from reading the code. Say so.

**A fairer split.** 52 of the 68 are known physics on its own drawing, which D2 calls put in. That makes 68 look like evidence.

| What the box rests on | Boxes |
|---|---|
| Known physics on its own drawing (26 + 26) | 52 |
| The kind's own parts show the free setting (rows 11, voxels 1) | 12 |
| Its own setting, with a condition or by hand (rows' 3 neutrinos, voxels' electron, flashes) | 5 |
| Known physics' law on another drawing (voxels 13, readings 13, links 2) | 28 |

True: "Of the 45 blue boxes off smooth space, 12 are shown free by the kind's own parts, 5 with a condition, and 28 are borrowed."

Credit the author: assumptions.md (A4, E4) already plans this switch and expects rows and voxels to keep "only a few".

**A fault the draft misses.** The panel prints one reason for a weight on every kind: "tied through the bias". On rows, readings and links the bias' line is open, on voxels it fails. That's 37 boxes (12 + 12 + 1 + 12). So D18's "Neat rows are right already" holds for the setting's name, not for the reason.

## D4
The file says: "came out by itself, at 0.06 to 0.2 ... In most of them it's a setting." It's no counterexample:
1. The page means a count "the way a Hall bar ties its ohms". A Hall step stays when parts change. This doesn't. My sum (flat net, 32 yes-or-no links, not a vacuum): the second step over the first is 2.64 with one rule. With a second rule at a tenth, on the same links and with the same likenesses, it's 3.12.
2. By the draft's own R1 a part left out is a setting at nought. So it's "calibrate".
3. Memory, fairly sure: the paper itself says that the number can be tuned.
4. The program never graded this model. Trick 12's box uses plain rows' law.

True: "'We know of no such count' stands, but trick 12's 'came out by itself' clashes with result 1. List it as a ninth claim: 0.06 to 0.2, 8 to 27 times too large, picked by hand: every other rule at nought. A miss." Write 0.06 to 0.2, not "about 1/10".

## How sure
Counts and code: very sure. The split: sure, but 75 percent on the voxels' electron and the neutrinos. D4: 85 percent.
