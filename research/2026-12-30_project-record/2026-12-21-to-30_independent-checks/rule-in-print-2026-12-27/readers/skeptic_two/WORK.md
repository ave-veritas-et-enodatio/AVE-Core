# Work of the second skeptic. Started 2026-12-27

## Guess, written after reading the author's note, section, question sheet, program, and before opening the draft
Weak places I see in the author's note by myself:
1. a b a = b a b is about three FORWARD clicks. The setting says forward out of an even corner, back out of an odd one, so clicks at one corner always take turns (forward, back, forward). "Through port A, then B, then A" of a real electron is a b^-1 a, not a b a. I guess a b^-1 a is not b a^-1 b. If so the sentence in section 1 is wrong as said, and the braid rule is about clicks as turns, never about a run in the net.
2. x^2 = y^3 = -1 holds for ANY half turn and ANY third of a turn, whatever the axes: 2 x 180 = 3 x 120. In that form it is arithmetic. Only aba = bab knows of the angle.
3. The 120 degree click is a symmetry of the four seams, so it carries port onto port. The braid rule then follows. "Belong together" is right and not deep.
4. The trefoil needs the half unit within 45 degrees of the ONE axis that this pair of ports turns about. Nothing makes it point there (a random way: about 29 percent). Said in the note under "can they slip", not in the short part.
5. The dials multiply the half unit's OWN overall phase by 8 and 12. An overall phase of one state is not seen by itself. Only one path beside another shows it.
6. The space with clicks taken out has a finite group of loops (24), so no whole number of rounds is protected there. 2 and 3 are not fixed by the ends of the run. The author has half of this ("only in one go").
7. In and out click by click: is it (1,1) + (1,1), or can it be (1,1) + (-1,-1) = nought? To compute.
8. "SU(2) at level 4": one matrix pair of two rows fits, not the whole theory. A match of one table entry.
9. a^3 = -1, but "crossings of the third order" in print is a^3 = 1. Same group, after a sign.
10. Section 5: one or three lit seams means an odd number of ends, so it may be three ends, not one electron or positron.
11. Section 7: "theirs" column has to be read in print. Section 8: 285 to 375 J a corner is a number from elsewhere.
Guess on the draft: it is right in the main and too hard on the trefoil; it may leave out part 5 (locks) and part 6.

## Log
- quotes.py: quotations of the draft against note, section, sheet. Several stand in quotation marks but are shortened (see answer).
- Papers read by the page tool only (it paraphrases long passages): 1810.05274, cond-mat/0302460 so far.
- checks.py: a b- a = -b (12 pairs); x x = y y y for ANY half turn and third turn; each direction of the half unit counts a minus against four of six seam pairs, for even AND odd counts (T5 holds); one click from a half unit pointing any way.
- stop.py: with a stop "2 and 2" is sure only within 15.8 degrees of the axis (by hand: half way through a click the way of pointing passes 15.8 degrees from a seam and 19.5 from a halfway place). Beyond that it scatters. Pointing any way: 2 and 3 in 28 of 100 in one go, 17 of 100 WITH a stop. after.py saw only 2 and 2 at 20 degrees because it tried one sideways direction.
- threads.py, trades.py: states that clicks connect counted as one, the states along a port are a trefoil; a trade of two electrons, turned steadily, goes once along it in all 171 (with 60 degrees of phase a click) and 187 (without) clean cases, with 0 or 3 turns round it. So "nothing in this net runs along it" is too strong. It is a drawing: any minus of the half unit does that.
- Papers through the page tool: 1810.05274, cond-mat/0302460 (sec. VI has the corner algebra already), cond-mat/0407140 (VII.A, IX: quotes stand), hep-th/0507118, 1603.07827, 1801.08530 (first 100,000 characters), 0811.2036 (cut), 2509.17900, 0810.5441, cond-mat/0404617 (cut before the wanted place).
- NOT done: no paper read whole; section 7's lead; the energy figure only against our own earlier list (0.165 to 0.21 of 1770 J = 292 to 372 J).
## Slips
- checks.py ran past the two-minute limit (slow loop) and went on in the background by itself; finished, nothing left running.
- My guess 10 (three ends at one corner) is no objection: charge stays plus or minus one, as at most two of each charge fit.
- My guess that the draft leaves out part 5 was wrong (T12); part 6 and the slip question are thin, as guessed.
- A refuter's line "a forward click goes once round the trefoil" is not always so for steady turns: 37 of 60 once, 23 of 60 four times.
