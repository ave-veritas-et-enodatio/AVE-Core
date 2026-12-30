# WORK, skeptic over the draft list W1 to W8 (question 157m)
Start Sun Dec 27 14:54:38 UTC 2026. Read: draft, author's note, question, setting, F-list, checker's sealed answer and txt files, three WORK.md, co_five.py, co_signs.py, co_settle.py (top), table_five.txt.

## 0. Guess before any sum of my own
- W2: holds (co_five.py takes the quarter off only where the first sign is a plus: class Bare; the flip rule goes through exclude()/free() untouched). By hand: at each corner of a ring the flip rule's part gives X X' with (X X')^2 = -1, so a quarter a corner; the footprint a quarter a crossing; together real. Take one away: +-i on odd rings.
- W3: numbers hold, straight carrying goes over (folding is a turn of the closed space into itself). Headline change: too much asked, since one voxel with rings of three is no foam.
- W4: 0.209 holds; the last sentence ("0.238 is off") looks WRONG: the checker's own tq_3.txt has that very row (positrons s = -1 in his words) at -1.0786 with 21 states, not -1.1165.
- W6: holds with an assumption or two. W8: "for a costly end" wrong as worded (1/x^4 loses against 1/x^3 for any fixed step once the price is high enough).

## 1. By hand
- W2. co_five.py: only class Bare drops the quarter, and table_of/"wall"/"carried" use it only if the first sign is a plus. (- - -) goes through exclude()/free(), untouched. So the author's "without the quarter" = plain signs for all, the flip rule's as before. Other reading: at a corner of a ring the flip rule leaves X X' with X X' = -X' X, (X X')^2 = -1, eigenvalues +-i; n corners bring (+-i)^n, n crossings with a quarter i^n: together real. Quarter gone: +-i on odd rings. Proved for a ring on dark ground.
- W3. Folding = turning the closed space from the left, a motion of the space; it keeps lengths, straight carrying and (one spin structure only) the spin's sign. So nothing can break. Checked in lift.py: table on 600 corners times a repeated pattern = pattern times table on 5 corners, to 1e-15.
- W6. For fixed seam signs H = sum of H_k. Lowest level of a sum >= sum of the lowest levels. If kinds trade by a minus at one corner, the other kinds only bring a sign (-1)^(number there) at each corner to H_k, which a change of sign of its states takes away; so H_k's lowest level is that of the kind alone. Needs: same seam signs felt by all; flip rule's best signs the same for all kinds (sure if kinds have the same step and price); no rule that lets fewer ends in at a corner because of another kind.
- W8. 1.2|A t^3 - B t|/x^4 against 6/x^3: for any fixed step the corners win once x > 1.09 t^3 - 1.22 t. "Costly end" = x large, so the sentence is wrong as worded. There is a window 4t < x < 1.09 t^3 - 1.22 t only for t > 2.19 (4t: where an electron costs nothing), and there first order in t/x is not to be trusted.

## 2. Programs (geo.py own 120-cell, own fold; ed5.py own table of all states)
- voxel_straight.txt, five corners, straight, all sets of signs, both positrons. Price 3: scripts' reading -1.38698 against -1.13060; nobody a quarter -1.26801 against -1.37730; plain for all -1.38698 against -1.37730. Price 6: -0.72500/-0.63495; -0.65778/-0.72552; -0.72500/-0.72552. ALL of W3's numbers hold.
- half trace round a wall 0.99794 = cos(3.68 deg) for straight carrying, the other hand 0.98293: author's U is the right hand.
- simplex_straight.txt, simp2.txt: THE SMALLEST WHOLE FOAM (five voxels, three-sided walls; Q2413, F4). In the frame from the left my program meets the old numbers: -1.34071, -1.32830, -0.69728, -0.70767, -1.28578. CARRIED STRAIGHT: flip rule -1.76515 (price 6 -0.85191). Next one with the quarter -1.16553 (-0.64479): lead 0.600, 1,061 J, not 0.212. Plain for all: -1.57450 (-0.82787): flip rule leads by 0.191 and 0.024 (and at price 12, 24), where F4 had 0.012 and "the rival lies lower". Nobody a quarter: -1.32343 against -1.57450, rival lower by 0.251 (price 6 by 0.162).
  There each wall holds 148.4 deg of bending (half trace 0.27217, met), so this foam is no stand-in for a flat one in either frame.
- smooth.txt: how good is smoothing? Flip rule on the endless tree, positrons other sign (exact -1.20482): raw sums to 5 seams -1.373 -1.144 -1.231 -1.191 -1.213, smoothed -1.2051 / -1.2047. Good to 0.0003. The rival's two rows: -1.1118 (second row) and -1.0829 / -1.0822 (FIRST row). The checker's own tree has the first row at -1.07864 with 21 states (tq_3.txt), where the second row's tree with 21 states misses 0.004: so -1.083. Lead of the first row 0.238 to 0.239. The author's 0.238, 420 J is RIGHT; what is off in that row is the raw 0.205, 362 J.
- nq3.txt: flip rule, quarter counted against it, 150 corners, own search, 17 starts: -1.2597 to -1.2604. Meets -1.2603.
- bits.txt: one wall in an endless tree, sign part 0.0453 (price 6 0.00447), times 1.2 = 0.0543. W5 holds. Ledger 3.1767 - 0.3404 - 6.1023 = -3.2660.
- kinds.txt: two kinds, three corners. Flip rule: exactly twice one kind. (+ - +): twice one kind if kinds don't trade, 0.10 to 0.30 higher if they do. W6 holds.
- costly.py: 6, 12, 18 and 7 (one electron and one positron at most) over x^3. Hold, steps 0.75 and 1.5.

## 3. Slips of mine
- First table builder made a full empty table for each seam (minutes lost; g1.py stopped, pid 19713, mine; lift.py ran out of time once). Mended.
- smooth.py first forgot that a piece hangs on which directions its seams take: tree came to -1.2565 in place of -1.2551. Found against the exact level, mended.
- g1.txt line "hand 0" means nothing (carry with hand 0 is no turning).
- Guess against result: W2, W3, W4, W6, W8 as guessed. Not guessed: the smallest whole foam.

## 4. Not checked
The picture (not opened); W7's old number -0.620 and Kelvin's sums (9CX's note not on my list); the rival's trips round several walls with +-i (nobody has them); (- - +), (+ - -) beyond the readers' numbers.
End Sun Dec 27 15:39:59 UTC 2026
