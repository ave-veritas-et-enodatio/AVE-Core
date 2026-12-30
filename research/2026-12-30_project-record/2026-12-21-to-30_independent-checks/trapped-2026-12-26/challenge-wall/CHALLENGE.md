# Challenge of the wall check (9ZD, Q2244 to Q2256): what stands after trying to refute it

Own code: ties.py, ties2.py, chain.py, rest.py, hand_contact.py (outputs out_*.txt). Copies of saved scripts with changed settings: rerun/probe2.py (out_probe2.txt). Only levels of nets that stand still, sums, closed formulas.
r = part sent back at a wall, x = wall distance over the trap's depth, Delta = strength of the coat.

## ANSWER: partly upheld, medium
"No" stands. Shortest reason: what is held at a wall does not go across it, and our halves go every way.
Four parts of the rule are too wide.
1. "The junction's own trapped electron is held with a whole hand." Only in a contact that sends nothing back. At exactly half a turn with ANY part sent back its hand is nought, and so is its charge (closed form: T=0.994 gives 0.996 at 0.3 of a half turn, 0.896 at 0.9, 0.198 at 0.99, 0 at 1). The checker's own output has the noughts, the JSON leaves them out. And this "hand" is direction of travel times spin. Dirac's left/right, the note's word, is that times v/c: held levels at v/c = 0.9, 0.5, 0.2 give 0.900, 0.500, 0.200. Aluminium (v about 0.7 per cent of c, textbook) gives under 0.01. For a weightless half with a coat of pairs the hand is whole.
2. "One factor must be half/half." Only the product averages to nought; two factors can be nought at once (point 1).
3. "The other 8 hold nothing." True of a flip. A plain voltage trough (one of the 8) holds a left half that runs along it: hand 1, charge 1, over 0.97 of it (mostly over 0.998) within 4 depths, speed across 0.
4. "Mass tie: hand 0." True of a flip's level. A layer where the same tie is weaker, 0.3 inside and 1 outside, holds waves with a hand up to 0.80 when they run along it.
The dictionary (electron/missing electron there, left/right here) is fair for a wall in space.

## F1: partly upheld, medium
The sentences are there: result section 1; living document 4A, 9ZD, row 273, echo in 9XB. As a law it is false (left half with a flipping coat of pairs: hand 1, charge 0; voltage trough: hand 1 AND charge 1).
For the note: it says "for a spin that points across"; it gives the right reason itself one bullet earlier ("can not get off that wall"); it says that pairs would undo our halves; and its conclusion, that the holding must be along no direction in space, is true. So the middle step is wrong, not verdict or conclusion. Hence medium. The checker's own limit, "only for a tie that joins left with right", is not exact either (points 3, 4).

## TR-C1: partly upheld, medium
Same point, right. Script `hands` uses the one tie only. But the title need not change: with a coat of pairs the held wave has no charge and still does not run across, so it is no half of our electron.
## TR-C2: upheld, medium
Q2246 itself ran waves with motion along the wall (0.02 to 0.2), where the spin does not point across; the one line does not cover its own test. TR-C1 explains the half and half; the verdict needs the third reason, no motion across.
## TR-C3: partly upheld, low
x/sinh x is an identity (the note says "most are identities"). sqrt(6 x 3.7e-20) = 4.71e-10, 2.12 billion walls: right straight across. "Speed and weight part" is not so: no weight in any direction. Speed and HAND part, 3 to 1, with walls in three directions; then 0.60 billion by second order.

## F2: upheld, medium
Own sums over filled levels, twist over 3 and 10 depths: one line one spin -0.9999, -0.9998; flat wall both spins 0.0000; coat of pairs 0.0000. The test note says "in one direction" but not "one spin". The pair net is a coat whose phase turns along one line, not a drawn long junction; there the nought rests on electrons and holes being alike near the metal's level, a small part that is not whole may remain otherwise (by head).

## F3: partly upheld, low
Rerun: at 70 degrees 0.0086, 0.0172, 0.0343, 0.0681 for coats of 0.0025, 0.005, 0.01, 0.02 hops. So it goes with coat over the electrons' own energy, and the note leaves that out. But 0.005 hops is 0.0042 of that energy; aluminium has about 1.5e-5 (0.17 meV by 11.7 eV, textbook), some 280 times less. The setting was hard on the claim, not kind to it.

## F4 and TR-C7: partly upheld / upheld, low
Source opened: F = 1 + Q^2 r^2/6, r_e < 2.8e-19 m at 95 per cent, e+e- to e+e- at 183 and 189 GeV. Arithmetic right: 8.01e-19 m, 498 GeV. As "suppose the electron were what one wall holds" the comparison is fair, and the note gives the way out (498 GeV or more). It is idle, not wrong. The checker's 0.511 MeV example cuts the other way: 2.7e-13 m is a million times over the bound.

## F5: partly upheld, medium
Right that the mean with sign makes the weight, and that no coat is needed (coat off: 1.0001 r hbar c/d; coat on: 1.0009). The note says "in turn no weight" in the same document, and the test note says "equal part". But the checker's replacement is not enough, see NEW-1.

## NEW-1, medium: parts sent back in turn are not free
In the note's own chain, parts in turn leave the plain mean at nought but move the rest point by r Delta (0.010005, 0.010151, 0.011753 for r = 0.01 at x = 0.05, 0.3, 1; formula arcsin(sinh g sinh x)/x, tanh g = r). The script's `least` asks only whether SOME wave runs at level nought, not at which wave number. For an electron with its own weight m the two spins at rest then lie at m - r Delta and m + r Delta (m = 0.05, r = 0.02: 0.0306 and 0.0693). In general the shift is r Delta times the mean of the parts counted with the coat's sign (random draw, weighted mean -0.2: shift 0.1976 r Delta). With balance on both kinds of wall it is gone (0.0006).
Condition: the part sent back is of the other kind than the coat, as in the note's tables; walls face one way. Published bound on a fixed push on the electron's spin: 1.5e-22 eV (Heckel and others 2008, abstract as read through a page-reading tool). With 174 GeV and walls that all face one way that asks for a coat-weighted mean under 1e-33 (inferred).

## F6: upheld, low
4A says "is the same thing as each half of ours" with no word on charge; 9ZD and the result note say that charge fails.
## F7: upheld, low
Exact: half trace of the double cell at level nought is 1 - 2 sinh^2 g sinh^2 x, so no gap if and only if r <= 1/cosh x. x=6, r=0.01: 0.504 r Delta; x=8, r=0.001: 0.336.
## F8: partly upheld, low
Second order for any still pattern: lag of the hand = sum of the lags of speed in three directions. Checkerboard 0.04034 x^2 against 0.01345 x^2, ratio 3.000. Along flat walls full speed (algebra). But the note says "across a wall" and "my chain is that mix in one direction".
## F9: partly upheld, low
Shift not told in the note: true (script and output file tell it). But the "best of eleven" is 1.0 times the bumps' plain mean all three times, what one would set without choosing. Third value: the net is coarse; twice as many places give 0.1102 against 0.1094, 0.75 per cent; own table gives 0.10946.
## F10: upheld, low
Own running-angle method: 0.92931 and 0.85185 at 20 depths, stored 0.9518 and 0.8779. Quoted nowhere in the note; the values at 3 and 10 depths and nought at 2.1251 come back.

## NEXT: partly upheld, medium
1 right. 2 right for a wall in space only: "a coat makes half/half exactly what it joins" is false along the row, where the tie joins left with right and the end wave is still of one hand (own net: hand 1, 1), because motion along the row joins them too. 3 not enough: two means must vanish (NEW-1). 4, 5, 6 right.

## Not checked
Source of 3.7e-20; Q2249 to Q2253, Q2255; a drawn long junction with a flux; the textbook figures for aluminium.
