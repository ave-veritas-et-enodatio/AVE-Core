# WORK (refuter, question 157n)

## 0. Guess, written Sun Dec 27 11:33:02 UTC 2026 before any sum, program or search

Honest note: I am not blind to the two readers. Their answers stood in my task text, so this guess is made after seeing them. Not blind-independent. I have opened only the three sheets so far.

G1 (three-step test). Holds for like spins: three crossings that all share one end switch at the middle corner anticommute pairwise, three minus signs. Both spins free: bare equation fails, holds with a swap of spins. Expect both readers right. Expect they left out positrons / pair making.
   I also expect a nearer rule in print than Levin-Wen: encodings of fermions with one two-valued switch per edge (Bravyi-Kitaev "superfast", and its later generalisation with d anticommuting operators at a corner of d edges). Neither names it.
G2 (lines). Ring -2, curl -1, knots not seen: right for singlet pairs with swap. But the ring value 2 belongs to the tied pairs, not to the clicks: the clicks act on each corner by itself, and a closed line of clicks is a sign, not a 2.
G3 (braid rule). tr(ab)=1, 120 degrees at tetrahedral ports, forward/forward only. Right. Level 4, 24 elements. Golden 108 / 103.65. Clicks alternate, so never run. I guess even stronger: no two moves that a corner really makes obey the braid rule.
G4 ((2,3)). As a relation yes. The 2phi / 3phi of reader "algebra" is only the overall phase of the half unit, so nothing at a lone corner moves. "print" says plain circle: different space, no clash. I guess both missed: the clicks, each with a phase of 60 degrees, are the order-3 complex reflection group with invariants of degree 4 and 6 (Shephard-Todd no. 4), and the states that point along a port make a trefoil in the space of states with click-related ones called the same. That is a set of states, not a path run.
G5 (lock). I expect print's "12 of 15 leave a full turn" to be wrong for whole lines: sharing a port means sharing a seam, and the far corner of that seam counts a second minus. So two whole lines never leave a minus; only two like ENDS at one corner do. Also: the sheets use "voxel" for a cell, four round a corner; both readers silently read it as a corner.
G6. No evidence for an electron as a trefoil. Four clean ports force 120 degrees, the tetrahedral angle and the braid rule, so the braid rule is no second hit.
G7. References: I expect most right; suspects are "Eq. 4", "Eq. 33", "four kinds of Dirac electron", the exceptions at level 8 (three or four strands), and "only solutions in three dimensions".

## 1. Own programs (all one thread, one at a time; written before I opened the two readers' folders)
mine1.py clicks, trades, groups. mine2.py / mine3.py all moves (electron, positron, pair made or gone) of the eight switches against plain fermions. mine4.py whole lines on a random net, encoding in print, degree 4 and 6 numbers, trade as a braid. mine5.py four strands at r = 10.

## 2. Hand
- xyx - yxy = (tr(xy) - 1)(x - y) for equal traces. Forward/back: same formula with b^-1, so it needs cos g with the other sign (+1/3 at 120 deg; at 90 deg both work).
- Trade = -1 iff a, b, c are three orthogonal unit quaternions. FOUR clean ports: four orthogonal quaternions with equal real part cos h, so 4 cos^2 h = 1: turn 120 or 240, cos g = -1/3, tr(ab) = (tr a)^2 = 1. Four clean ports alone force the braid rule.
- Lines: at one corner two sets A, B of switches, both even in number, trade with (-1)^|A and B shared|. Whole line: shared seams count at both corners, so only shared END switches are left. Two whole lines leave a minus only if like ends stand at one corner. A port shared at one corner is a seam shared, and the other corner undoes it.
- One corner passage squares to -1. Ring of L corners: square (-1)^L. Odd rings (walls with five sides) have ring product +i or -i, not +1 or -1.
- 2phi / 3phi of reader "algebra" = overall phase of the half unit times 4 and 6. Nothing turns that a lone corner could show.

## 3. Computed
- mine3: K5 (odd rings), 5000 states, 31543 closed ways: 1032 contradictions with a plain sign per crossing, 0 with one factor i per crossing. K4,4 (even rings only): 0 of 16021. So all moves, positrons and pairs too, are plain electrons with spin. "Counts what stands strictly between in some fixed order" (sheet of question 157): comes out right with the seams in one block and the ends in the other (four cases tested: two nets, seams first or ends first, with the factor i on K5); with the eight mixed in a random order both draws in mine3 failed.
- mine4: 20000 pairs of whole lines on a random net of 14 corners: minus 332, every one with like ends at one corner; 8777 pairs that share a port and have no like ends: all plus.
- mine4: click with phase 60 deg = turn of order 3 that leaves the state along the port alone. Two make a group of 24 with 8 such turns, invariants of degree 4 and 6 only (Molien, 1e-14), f4^3 - c f6^2 = (product of four port zeros)^3. So: count click-related states as one; the space is again C^2 with (f4, f6), the states along a port are the curve f4^3 = c f6^2, on the sphere a trefoil. Forward click = once round it, back click = once round the other way.
- mine4: trade = braid (ab)^3 a^-6 or inverse, checked by matrix and exponent sum.
- mine1: no two even-to-even moves of a corner obey xyx = yxy (0 pairs of 8 x 8); in the whole group of 24 there are 48.
- mine5: r = 10, four strands: two-state part 60 elements, three-state part still growing at 69000 (r = 6: 12 and 216, closed).

## 4. Slips and failures
- mine2 showed contradictions on K5; cause found by hand: missing factor i per crossing, matters on odd rings only.
- mine5: at r = 4 the three-state block I wrote is not the right one (one state must be divided out), so its "still growing" there means nothing. r = 6 and 10 are not touched by this.
- Four strands at r = 10: the two-state part finite, three-state part endless; endless by classification from memory (order of a primitive group in 3 states at most 360 up to a phase), by program only a cap.
- Page tool truncated long pages; one paper (massless electrons) needed three tries.
- Not blind to the readers' answers: they were in the task text.
