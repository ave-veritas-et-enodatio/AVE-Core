# Refuter (blind second reader), 157j

## Guess, before any sum and before opening the readers' folders. Sun Dec 27 08:01:15 UTC 2026

(I have read the three sheets and the readers' printed answers, not their folders.)

G1 Kept for good. With strings body to body: F_tot (all bodies one full turn). Also flipping ALL seams with bodies and ends left alone (D). I expect D to hold trivially: a crossing flips a seam and acts on ends and bodies only, never asks if a seam is lit. Ties break F_tot, not D. I expect D = product of all wall signs (each seam has 3 walls = odd), so wrong D = an odd closed loop of wrong walls; smallest loop: the 3 walls round one seam. So its price is LOCAL and stays finite in a big foam, and it's a second leftover of the same kind as the wrong corner. Guess.
G1b A price on lit seams breaks D. Does something else break it? 3-seam or 5-seam corners would.
G2 Counts: V = W - C right for a closed foam, 4 seams a corner. Wall 0, seam +2, corner +3, swap +-1. Kelvin +6. Guess: all right. Doubt: does a voxel in Kelvin's foam made by dividing really come as +6, or by odd steps?
G3 I guess the claim 'no strings give both' is NOT provable and is false in general: near a smooth onset of order the count is still near -1 and the leftover is free (as a magnet in a cross field). Only a jump kills it. So the outcome hangs on jump or no jump. I guess the cosine jump is weak or doubtful; mean field exaggerates or misses.
G4 First way: exact doublet at start by D. Sort of corner still comes out right in both halves, only ring signs wrong. So 'not clean' is about rings, not sorts. With a price on lit seams: clean.
G5 exp(-pi T0 te/hbar) with te the e-fold time of the splitting: 72 hbar: 7.6e-33 J s. The law for smooth is Demkov's. A power law for sharp start. Guess: right, but the tie of a real ground isn't still: soft waves of a locked foam lie below T0, so 'gap = T0' is only for an ideal fixed holder.
G6 3 hbar^2/(8 I), /N. Right. 

## Hand work, before opening the readers' folders

H1 (proved). A crossing over seam e = X_e (flip) x (left turn of the two bodies, sense by parity of ends) x (move of ends). Nothing in it asks whether a seam is lit, except the parity rule, which is about 4 seams a corner. So the product X_s over any set s of seams that meets every corner in an even number commutes with every crossing, string, tie (bodies are not touched). s = one ring shifts the 'dark position' of the corners on it by a half turn from the right (other sector, same spectrum). s = all seams stays in the sector of rest: that is D. Without cost also R_i(u), any turn from the right at each corner: ring sign W = X_ring x prod R_i(h_ab), h_ab half turn about the axis between seams a,b; h^2 = full turn, so W^2 = prod F on the ring; h_ab, h_ac anticommute if F=-1.
H2 (proved). Each seam has 3 walls. Product of the ring signs of ALL walls = D x (sign fixed by the sorts and the order). At every corner the 6 walls give each axis twice. So with all corners right D is the product of all wall signs. In a voxel each seam lies in 2 of its walls: product fixed. So wrong wall signs form closed loops through voxels, and wrong D = odd length in all. Smallest odd loop: the 3 walls round ONE seam. So wrong D is a thing of finite size: 'one seam with the wrong sign'. Two seams a,b at one corner changed together is a loop of 4; wrong seam a + that loop = wrong seam b. A cost at a corner (tie or string) turns p by h in second order, so it can carry the wrong seam on to a neighbor seam. So wrong D walks and meets a second one, just as a wrong corner does.
H3 (hand, to be tested). With all corners right the ends keep apart, H is quadratic in them, so the level at all ends is that of free fermions with a sign u_e on each seam: a 4V x 4V matrix. D = prod u_e (each corner has 4 seams, so the product does not hang on the choice of signs). So the price of a wrong D can be had for a BIG foam at all ends, no cut. 
H4. Way in, start: new seams dark is no state of definite D; D commutes with H(lam) for all lam. So 1/2 : 1/2 for good. But that is about rings. Sorts: to look at the gap inside each half.
H5. Two levels, tie T0, splitting D ~ exp(t/te): Bessel functions of order 1/2 +- i T0 te/2hbar, wrong share = 1/(1+exp(pi T0 te/hbar)). 98 ln10/pi = 71.83. hbar*71.83 = 7.575e-33 J s; /1770 = 4.28e-36 pair s. Age 4.35e17 s: 1.74e-50 J. The readers' figure is right for this model.
H6. Strict bound -(1-2/N) in the leftover's own state: N=4 gives -0.5, N=5 -0.6, N->infinity -1. So on box and five corners 'no' is forced by counting for EVERY law. Small pieces can say nothing about part 3.
H7. p (4 numbers, a unit vector) anticommutes with F: <F>^2+|<p>|^2 <= 1. With |<p>| = 0.3 <F> may be -0.95. An order that sets in smoothly always gives a window (as an Ising magnet in a cross field: just past the onset <F> is near its full size, leftover free). So part 3 is only a question of jump or no jump, no principle.
H8. A sharp STOP of the strengths at the end: at full strength F is kept but for the tie, so the stop shakes up pairs (gap about 1 pair or more), not sorts; wrong-sort amplitude has a further factor T0/price. To check what the reader's 4e-72 counts.

## Results 1 (Sun Dec 27 08:06:11 UTC 2026)
- box.py (own, exact, bodies on 16 places): at most 4 ends, all right -5.70150356 (test met); D=- : -5.18676994 / -5.10002582 (hand reader's numbers met); one wrong corner costs 0.6710 / 0.7717, same for both D. D commutes to rounding.
- NEW: at most 4 ends, TWO wrong corners side by side cost 0.660 / 0.836, all four wrong 0.686 / 0.686. So prices don't add on the box: two wrong neighbors cost no more than one. 'Two that meet give back twice the price' is not so on the box.
- ff.py: free fermions with a sign on each seam give the box at all ends -6.28751118 (test met) and D wrong -5.59033823 / -5.46865742 (0.697 / 0.819). So H3 holds: price of a wrong D can be done for a big foam.

## Results 2 (Sun Dec 27 08:09:49 UTC 2026), foam.py flux.py (free fermions, all ends, best of all sign patterns that repeat every cube cell)
ff eta=+1 is the positron step for which the box has 1.113 (its D price is 0.819), eta=-1 the one with 0.995 (0.697).
- Kelvin's foam: vacuum per corner -1.330 (step of 1.113) / -1.216 (other). ONE seam with the wrong sign = wrong D: 0.366 (324 corners; 0.291 in 96) / 0.041 (0.065 in 96).
- net of four ports: vacuum -1.290 / -1.204; one wrong seam 0.20 (216 corners; .089 in 64) / -0.014: there the best signs aren't found, D not settled.
=> wrong D stays a finite, local thing in a big foam; the box's 0.5 to 0.8 doesn't carry over; also the '1.57 pair a corner' is the box's own: Kelvin 1.33 or 1.22, so 8.0 or 7.3 pair a voxel, not 9.4.
- First bash use of the reader's notes now: wayin/WORK.md read at this point.

## Results 3 (Sun Dec 27 08:12:11 UTC 2026)
- strings1.py (own, exact, box, at most 4 ends): every number checked of the strings reader's box table is met (cos T .2 .4 .7 1; angle .5 1; slack .9 2.5). Price of D- too (hand reader's).
- hand/WORK.md and strings/WORK.md read after that, before mf.py.
- Contradiction seen between readers: hand says one wrong corner stops costing at T ~ price/(4m^2) = 0.2-0.3 pair, smoothly; strings says for the cosine a jump at 0.41, unordered vacuum gives way by itself only at 0.92. Both 'middle field'. To test with mf.py.
- H9 (hand): with very many weak strings a corner (T/z each, z large, between far pieces) the mean field isn't a guess but exact. So a 'foam of boxes joined by many weak strings' is a real counter-example if mean field shows a smooth onset for some law.
- FAILURE: first mf.py run (slack .7 .8 .9) did not settle (miss 0.2-0.3, swings to and fro): both sides renewed at once, and the slack law's part that is blind to a full turn, T|cos|/2, pushes neighbors AWAY from sitting alike. Thrown away. Damped in mf2.py, with more starts, also with even and odd corners started a half turn apart. Sun Dec 27 08:21:34 UTC 2026

## Results 4 (Sun Dec 27 08:32:05 UTC 2026), mean field (mf2.py mf3.py mf4.py), box flickers exactly, at most 4 ends, D=+, step of 1.113
- cosine T .45: e -1.00549, M .848 : the strings reader's number (-1.0055, .849) met.
- slack law (cost -T cos past half a turn): there's a better state WITHOUT binding than the one the strings reader compared with: places stay blind to a full turn (M = 0, <F> = -1) but the two sides pick half-turn places unevenly. T .9: e -1.13745 (his unordered: -1.1053), ordered -1.14587, M .447, <F> -.647.
  T .8: ordered -1.16420 (M .330, <F> -.806), no order -1.16284. T .77: level (-1.17074 / -1.17070), M .27, <F> -.873. T .74, .72: ordered dies out (M .06, .02 and still falling), no order lower or level.
  A small lean dies out on the state without order at every T tried. So it's a small JUMP at T = 0.77, from -1 to -0.87, not a smooth change. The window is there all the same: T .77 to about .85, trade -.87 to -.73, leftover free.
- His row T = 0.7 (M .11 plain, 'its 24' = loop ran out; M .02 half exact) isn't settled: with more rounds M goes to nought. So 0.7 isn't in the window (plain mean field).

## Results 5 (Sun Dec 27 08:38:16 UTC 2026), way.py: box, at most 4 ends, corner 0's four seams at strength lam, step of 1.113
- No tie: wrong minus right for corner 0. Half D=+: .035 .137 .300 .514 .772 at lam .2 .4 .6 .8 1 (as lam^2). Half D=-: .00046 .0068 .031 .083 .170 (as lam^4 at first), always > 0.
- Tie .02 everywhere: D=+ half: least distance 0.316 T0 at lam .10 (wayin's .316 met). D=- half: starts .5 T0, then falls all the way: .44 .35 .23 .08 .023 T0 at lam .3 .4 .5 .7 1. At lam 1 that is 4.6e-4 = 1.2 T0^2.
  Meaning: in the lost half the corner's OWN SORT comes out right too (<F0> -.997), but the wrong seam has several places with the same level (split only as T0^2), so WHERE it sits is left to chance too.
  So 'at most one corner in 10^98 of the wrong sort' can be had in the first way; what goes wrong half the time is a ring sign. The two have to be kept apart.

## Results 6 (Sun Dec 27 08:41:07 UTC 2026), allends.py (T=0, all ends, box)
- 1.11344 / 0.99483 for one wrong corner: tests met. Two wrong NEIGHBORS 1.228 / 0.995, two not joined 1.867 / 1.719, three 1.622 / 1.522, all four 1.079 / 1.079.
- So two leftovers pull on each other strongly: side by side they cost about what one does. Prices add only far apart.

## Results 7 and end (Sun Dec 27 08:45:19 UTC 2026)
- yway.py: price y=4 on lit new seams, strengths up, y off; tie .02 on the new corner: least distance over all states .995 T0 (first at the start), <D> 0 -> 1.000, <F0> 0 -> -.9999. Clean way confirmed.
- cosine, M = chi h: the unordered state gives way by itself at T = .92 (strings reader's .920 met). So overlap at one corner m^2 = .772/(4*.92) = .21, m = .46, not near 1: the hand reader's '0.2 to 0.3 pair, smooth' is wrong; on the box at T=.3 the wrong corner still costs .38 (4 ends) / .76 (all ends).
- big.py: Kelvin, 324 corners: one wrong seam .366, two far apart .734 (= 2x), two at one corner .286. Other step .041, .082, .021. So wrong D is a thing at a place. Ports 512 corners: .228 .457 .308; other step: signs not found (flux2.py: 12 single flips in a row each lower the level, D flips each time), so which D is 'right' there is open.
- First big.py run stopped on an index slip (cell of 24 seams), mended.
- lock.py: voxel held by a lock BLIND to a full turn, K(1-cos th): odd minus even .375 (K=0), .162, .054, .0058, .00003 hbar^2/I at K I/hbar^2 = .5, 1, 2, 5. So the lock between voxels need not feel a full turn; only the string from corner to voxel must.
- dfree.py: slack window T .8: wrong corner free, but one box with wrong D still costs .327 (T .9: .229; cosine T .45: .012). So 'the leftover is free' there is only half true: the second leftover isn't.
- Slowness by hand: 71.83 hbar = 7.57e-33 J s met. Whole way in one second: by the best shape 2 ln(2e49) = 227 hbar in all = 1.4e-35 pair, 60 times less than the wayin reader's 8e-34 (he says his shape isn't the best).
- The 4e-72 of a sharp stop at the end goes into WRONG RING SIGNS (distance .17 on five corners), as the strengths and y keep every sort at the end; a wrong sort has a further factor (T0/price)^2, nought.
- By hand, order only, a guess: if the .2-1.1 pair of a wrong corner can go into waves or light, a tie T heals it afterwards at a rate T^2/(hbar pair): within the age for T ~ 4e-28 pair; one in 10^98 left for T ~ 6e-27 pair = 1e-23 J, however roughly the corner came in. A tie that keeps D kept doesn't heal D.
- T0 as warmth: 7.6e-33 J = 5.5e-10 K, 1.7e-50 J = 1.2e-27 K.
- 'Whole Kelvin voxel +6' is a mean over a crystal; one voxel added alone to Kelvin's foam can't leave it regular, its parity is that of the steps taken.

Guess check: G1 yes incl. local (but the price hangs strongly on net and step). G2 yes, doubt on +6 stands. G3: yes, window; my 'smooth onset' wrong for the slack law (small jump). 'Cosine jump weak' wrong: strong. G4 yes. G5 yes. G6: right, lock may be blind.
Not done: K5; mean field with all ends; a wrong corner in a big foam (sorts wrong are not free fermions); D and order together in a real foam net. I opened only the three sheets and the three readers' folders. I read the readers' printed answers before my guess (they stood in the task).
