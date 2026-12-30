# Walls with five sides, blind reader "walls" (parts 1, 2, 6, 7, fairness)

## 0. Guess, written 2026-12-27 11:15Z before any computer sum
Said openly: while reading the sheets I already went through the hand sum of part 1 in my head, so the part 1
lines are a hand result not yet checked, not a naive guess. Everything on parts 2, 6, 7 is a guess.

Part 1. A wall of five shows at 1/x^4 (five crossings, four waits). On one round trip each corner of the wall is used twice
 (filled, emptied), so never two ends at one corner: signs (b) and (c) cannot matter, only (a).
 - Kept phase +-i round the wall: forward and back cancel, nothing at 1/x^4, for any way and either positron step.
 - Positron with the other sign (s=-1): electron<->positron exchange turns t into -t, so odd walls give nothing, any way.
 - Plain signs, s=+1: one pair made, three steps: A t^3, A = 5/4 phi^3 = 5.295; two pairs, one step: B t, B = 15/4 phi = 6.068.
   Minus between corners: they add, (A t^3 + B t)/x^4. Plus between corners: they SUBTRACT, |A t^3 - B t|/x^4.
   So "without the quarter all win the same", true for three sides (3t/x^2), should FAIL for five.
 - So scripts' reading: only the two ways with minus between corners win; without the quarter: only the two with plus win,
   and less; all plain: exclusion wins more. The 6/x^3 lead cannot turn at large x in any reading.
Part 2 (guess). Price 3, best sign: five-wall brings exclusion about -0.04, plus-ways about -0.01; price 6: -0.004 and -0.0015.
 Three-wall about -0.15 (all ways nearly alike), four-wall about -0.05, six-wall about -0.02.
Part 6 (guess). Corners carry the lead, walls add some 10 to 20 percent of it.
Part 7 (guess). Nothing unpaid: fixed H, comparison of two lowest levels, no flow.
Fairness (guess). Four and two are not all (one-electron-one-positron corners, spin-tied c, kept phases in between). Golden ratio: only cos 72.

## Log
- t0.py: box of four, exclusion -1.571878 a corner, by the quadratic way and in full. Agrees with the test number.
- t1.py/t1.txt: hand formula of part 1 right to all digits on rings of 3 and 5, all four ways, both s, plain signs and +-i.
- SLIP 11:19Z: started t2.py and t3.py in one go; t2 went to the background after 2 min and t3 ran beside it for some
  minutes, so two of my programs at once against the one-at-a-time rule. Stopped t2 (pid 17636, mine) at 11:21Z, redo later in the quicker flat basis.
- 11:35Z t3 (part 2, all rings to six sides) done; 11:41Z t4 to t8 done. All runs one thread. Written up 11:42Z.

## 1. By hand (checked to all digits by t1.py)
One trip round the wall crosses each of 5 seams once: every corner is filled once and emptied once, so never two ends at a corner
and (b), (c) drop out. Waits: price of 2 or 4 ends.
One pair, three steps: all waits 2x -> 1/(16x^4); orders 1,3,3,1; spin sum 2 n.n' -> 20(3 phi - 1/phi)/16 = 5/4 phi^3 = 5.295 times t^3.
Two pairs, one step: 20 pictures, sum over orders of 1/waits = 4/64+4/32 = 3/16, spin sum 2cos 144 = -phi -> 15/4 phi = 6.068 times t.
Between "minus" and "plus" at two corners the two-pair part turns its sign (one more closed line of positrons).
  minus: -W(5.295 t^3 + 6.068 t)/x^4      plus: -W(5.295 t^3 - 6.068 t)/x^4 ; nought at t = sqrt3/phi = 1.0705
Phase W = +-i: forward plus back = 2 Re W = 0 (turning time round). s = -1: electron<->positron gives E(t,W)=E(-t,W*) -> no odd power of t -> 0.
Three sides: 3t/x^2 for all four (only one pair ever). Four sides: minus -W(4 s t^2+2)/x^3, plus -W(4 s t^2-2)/x^3.
Per corner 6/5 walls. Best signs can always be had: u=-1 on every seam gives -1 on odd walls and +1 on even ones.
Corners (t4): E4 = 7,13,19,25 less 8t^2 (s=+1) or 4t^2 (s=-1), over x^3. Leads 6,12,18 confirmed.
Turning the lead without the quarter: x < 0.2 |5.295 t^3 - 6.068 t|: x < 0.46 at t=0.75. Leading terms only.
Seams at tetrahedral angles (turn 70.5 not 72), spin carried straight, small turn left out: 5.0 and 5.83 for 5.295 and 6.068. Estimate.

## 2. Rings: t3.txt. Subtracted: every open piece of the ring = n[E(chain n-1) - E(chain n-2)], chains bent like the wall.
## Form of the pair term (t2.txt, t6.txt)
"charge" form: electron a->b U, positron a->b s U*, pair (e at a, p at b) U*, (e at b, p at a) U: same level whichever way drawn.
"literal" form (a pair carries i whichever end has the electron): level of one pentagon moves by up to 0.10 with the drawing (- - -: -3.153 to -3.194;
+ - + with s=-1: -3.228 to -3.126). Not a sound form where walls are odd. Nothing at 1/x^4 in it either.
## 6. Corners: t5_4.txt (open pieces up to 4 seams; exclusion -1.25489 against exact -1.25512). Walls hung with trees: t7.txt, t8.txt.
## 7. Budget and phases in between: t6.txt
