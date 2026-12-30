# Attempt to refute BI-1 to BI-6 (section 9KA, result and test note on the vacuum's bias)

Own code: own/four.py, own/four_more.py, own/arith.py. Copies of bi_edge.py and bi_pull.py rerun in rerun/: 102 and 515 stored numbers come back exactly.
Papers: read through a fetch tool that summarizes and quotes only briefly, not in full text. hep-ph/0403116 (summary of the pdf), 2512.22916, hep-ph/0610324. The container itself may not reach arxiv.org.

## BI-1: partly upheld, medium
For the note.
- Prereg section 4 tests a way by "stands with what is measured" and section 4 also bars a plain number above 1,000. Lines need 2e-19 m / 3.5e-29 m = 6e9, so they fail that rule too.
- Living document, line 5765: "Of the ways looked at only that push is left"; question 160: "the only way found so far". Both are right. Line 8 says "is left", without "looked at".
- Result section 14 keeps one other way open (ice water, a balance held for nothing).
- Merging fixed points, the checkers' one worked counterexample, falls inside the test note's own definition of a push that feeds itself ("one that grows as one looks at longer lengths"). Trim, own: 1 in 506 at 5e-28 m, 718 at 3.5e-29 m, but 2,957 at Planck's length, where it breaks the rule. The factor pi in the exponent is model dependent.
- Supersymmetry, relaxation and many species do not by themselves make the small number under the rule (a soft level, a tiny slope or some 1e32 kinds are put in). By head.
Against the note.
- Title: "Only a push that feeds itself can". No list there and no "of the ways looked at".
- Q1113 word for word: only that push "gives a level under 1e-8 ... with nothing trimmed closer than 1 part in 1,000". Q1102 of the same note: the crowd gives it at 1 in 21 (own 21, 24, 39 at the three spacings). So "Holds" needs the clause "and stands with what is measured".
- None of the left-out ways is named; searched in both notes and the living document.

## BI-2: partly upheld, medium
Own net: the 8 by 8 matrix with separate hops; 0.281 and 1.6937 come back at equal hops.
- Crossing hop 0.5, 1, 2, 4: 0.106, 0.281, 0.552, 0.925, one light wave each time (least half gap elsewhere 0.74 to 1.15). The sign turns at a crossing hop of 1.94 (5e-28 m), 2.06 (3.5e-29 m), 3.16 (Planck). So at the hops of section 9HA's voxel the square term does hold the bias off, with a factor of two to spare. "Not on the net" is too strong: the hops are part of the net's make, and the note says the make decides.
- First-order term: 3 x 1.6937 x y phi/sqrt2 against (G I - G'I') phi^2/4. At 174 GeV the ratio is 6e10 at 5e-28 m and 8.5e11 at 3.5e-29 m (checkers: 7e11, a stray 0.75). With it kept the energy falls without a stop for one sign, to -20 at a level of 20 in voxel units. So as the matrix stands noise pushes the bias on.
- The swap of the two doublets is the hand. The crossing hop keeps it exactly. The voxel's level, the straight hops and the weight term all break it. Without level and straight hops the net has more light waves. So a net with this one light wave cannot carry a label on one hand.
- Disclosure: "stand-ins" in result section 13 and test note section 8. Neither says that a first-order term was dropped; section 9 gives 1.694 without linking it to section 3. The living document has neither.
- "Switch and no dial" does not move.

## BI-3: upheld, medium
- hep-ph/0403116: the TT figure is "a very weak bound of 4e-13", from antiproton against hydrogen-ion cyclotron rates, carried to the Higgs field's kinetic term by redefining fields; observability "is nothing but a matter of convention". No W or Z measured for it.
- Best reading for the note: that coefficient is indeed the one that sets the speed of the bias's slides, so the subject is right. But the limit is not one on that speed when everything else shares light's: then the cyclotron comparison sees nothing.
- "1 part in 1e9" is not sourced. By the threshold for light to fall apart into W pairs, (2 M_W/E)^2/2 = 2e-9 at 2.5 PeV, slower W's only (arithmetic). Published in that way for the W: about 1e-5, one-sided (hep-ph/0610324, characteristic size). In a crowd such pairs lie far above the gap, so I would not lean on it.
- The replacement: a long W of a top decay at 67.6 GeV would show 58 GeV at 0.577. With energy kept in the decay the momentum is 80 GeV and the weight 47. So "47 to 59 GeV" and not just 59. The crowd is out either way.

## BI-4: upheld, medium (nothing else hangs on it)
- bi_edge.py: 1.8214 is the mean of 2/sqrt(s^2+m^2), the sea's answer per unit of weight. Shift = push x 1.8214 x weight. A push of 0.01 hop: factor 1.0182.
- The living document's row 160 (line 730) names the push of a hundredth of a hop and then says "the push multiplies the weight that is there by 1.82". That is wrong by any reading. The result's section 9 and Q1112 call 1.8212 to 1.8214 "the factor". I found no unit in which it is a factor on the weight.
- What stands: the factor is the same from 1e-2 to 1e-4 hop, and none is added.

## BI-5: partly upheld, low
- "Trim" is defined on one number. The bias goes as f at a fixed ratio, so a change of 1 in 27 in the push's stiffness moves the bias as well by 2.7. "1 in 27" is therefore right for that dial, and for the bias too.
- 1 in 19 is a second dial. It is milder, so "nothing set closer than 1 part in 27" (question 160) is true word for word. Result section 5 names it and its price. Question 160 names "a level some four times above the bias" as put in.
- What is missing: the price of 1 in 19 in section 9KA, row 160, question 136 and in the result's section 1. Own: (1067/246.22)^2 = 18.8; both together 507, 789 at Planck's length; at f = 2,000 GeV 1,781.

## BI-6: refuted, low
- The sentence is marked "by head" in both places, and section 8 of the result spells out what it rests on: no weight, one more charge costs nothing, and the charge does not keep its size. That is the checkers' own list (gap, rest frame, a charge that stops wearing down).
- "Locked" is defined as "each more count costs energy". Without a weight it costs nothing, so "not locked" follows from the definition.
- Neither place says that the count would stop being whole. A weightless load's count is whole, its field far out is not kept: with one kind of load 1/137 falls to 0.96 of itself at 1 m, and on without end.
- Quark pairs: own 0.001 to 0.0015 eV. It comes through the bias's own field, tilted to some 500 to 700 eV. That is a small bias, not none. It does not go against "only because".
- Worth adding, not a fault: that charges come in whole counts does not hang on the bias.
