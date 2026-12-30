# WORK, blind second reader who tries to refute (157k)

## 0. Guess, written BEFORE any sum
Sun Dec 27 12:46:39 UTC 2026
(I had the three readers' answers in front of me in the task, so this is a guess about them, not a blind one.)
(1) One corner, partners held: right angles are the only rest. I expect this to be right (a matrix whose rows are the pulls; best = sum of its singular values).
    On a net it should NOT be the only rest: wrong ring signs, and for one kind other places. "Only place" is overstated outside one corner.
(2) Very many kinds: every seam at full strength, 95% sure. Left over: ring signs. But I expect that for very many kinds "the ends exclude" is true for ANY dials,
    because each end only sees a mean number on each seam. Then the limit of many kinds cannot test the rule, only the strength of the seams.
(3) One kind, all ends, five corners, start from nearly no turn (nobody ran it): 55% ends square or within 0.02 of it, 45% hangs or ends tilted.
(4) Cost: tilt = k/A, strength 1-(3/4)(k/A)^2: I expect it to be right. Limits from "nearly no turn" go like eps^2: right.
(5) Equal strength: any slope moves the rest off square in first order. But a turn is a turn: a and -a are the same turn, so strength should depend on the
    size of cos(half) only. Then for rising strength square with three half turns may be exact. The readers may have mixed this up.
(6) Rival: "time-symmetric means signs only, so no slide" - I doubt it. The end's OWN half unit can be turned at each lit seam: a full turn is a minus. 70% that a time-symmetric slide without a half unit at the corner exists.
(7) Plus: all four alike: right for one corner.

## 1. Very many kinds, own program (mk.py, t0.py, t1.py)
By hand first: four anticommuting operators at each corner; a crossing = a.eta, a = (cos half angle, axis x sin half angle); each seam = i(a.eta_u)(b.eta_v) x (end step or pair).
Test levels hit at once: box -6.287511, K44 -1.424429, 16-corner net -1.301669. tp=-: K44 -1.332233, 16 corners -1.302430.
200 downhill runs (120 from half angle .05 rad, 80 by lot; box, K5 with random seam directions x2, octahedron x2, K44, own random nets of 8, 10, 12 corners, 16-corner net; both tp):
ALL end with every seam at full strength (>.999) and, except box (double seams), overlaps < .001. Left over: ring signs. Box tp=- from nearly no turn, all seam signs alike: 6 of 6 end .34 a corner (22 %) above the best.
The seam directions in my nets are random, NOT tetrahedral: result does not need the tetrahedron.

## 2. One kind, own program (ok.c, onek.py), Sun Dec 27 (see date lines)
Box: -6.28751118 (all ends), -5.70150356 (at most 4), both tp: all four met. Five corners, right angles, sheet's own setting (steps with strength t, no extra factor): -6.21425 / -6.15518 by the product of seam signs (tp=+.75).
FOUND: reader "one" has -6.70355 / -6.23933 there. His net.py puts an extra factor i on every crossing ("quarter=True"). The sheet has no such factor. On nets of even and odd corners it only turns the sign of tp,
on five corners (rings of three) it is ANOTHER problem. Reader "many" has -6.214255 / -6.42889 = mine. So all five-corner numbers of "one" with more than 2 ends are for a changed setting.

## 3. Strength that changes with the turn (str1.py), one corner, partners held
Reader "hand" used 1-c(1-|cos half angle|). That law has a KINK at a half turn, and the kink holds "one port unturned + three half turns" exactly square when the strength rises.
With a smooth law of the same size, 1-c(1-cos^2 half angle) (straight in the cosine of the turn), rising by 5/10/30 percent ends at 125/128/138 deg on all four ports, overlap .045/.080/.163: NOT square, all ports alike.
Falling by 10/30: 108/82 deg, overlap .123/.42 (his law: 110/93 deg, .103/.298). By hand: overlap = 4 r c_i c_j to first order, r at 120 deg, either sign.
So "rising strength gives exclusion again, one seam weaker" is an accident of the law. "Any slope shifts the rest in first order" stands, and is even wider.
SLIP: I meant to pause my long run meanwhile, the pause command found no number; for some 10 s two of my programs ran at once.

## 4. Five corners, one kind, ALL ends (5.9 million states), sheet's own setting, start with nearly no turn (half angle .1 rad), tp=+.75 (k5all_p.out)
-5.50 -> hangs for a while near one axis (-6.06..-6.10, singular values 1.6 1.1 .4 .04) -> comes loose by itself -> passes the right-angle level -6.214253 -> -6.22237 and still falling,
largest overlap of two dials .14 -> .153, growing. So: from nearly no turn it does NOT hang (good), but it does not go to right angles either: it ends in a slightly tilted place BELOW exclusion. (Levels from full sums are upper bounds, so "below" is safe.)
With at most 4 ends, tp=+: every start, also from beside right angles, slides to turns about one axis, -5.78506, .19 below right angles (-5.59308). tp=-: -5.74996 against -5.74464, tilted too.

## 5. Rival without half unit at the corner (riv.py, r0.py, r1.py), very many kinds, six corners with three ports (K33, random seam directions)
A crossing end turns its OWN half unit, by a dial, at every other LIT seam of the corner. A full turn = a minus. Real quaternions only: same strength always, same with time run backward, no half unit at the corner.
Full turn (one of each two ports): exact exclusion, level -1.00374 (free ends, some ring signs). One common number from 0 to a full turn, tp=+: -.34326 -.34343 -.34876 -.36724 -.41776 -.55247 -.7465 -.91113 -1.00374: downhill ALL the way.
So "time-symmetric at full strength: only signs, no slide exists" (reader hand, called proved) is WRONG. All dials free from nearly none: sticks (-.343 five times, -.59 three times; 2-3 live seams). By lot and one port of each two: -.809 and -1.0346.
(sec. 4, more) tp=-.75, same start: -4.88 -> no hang -> -6.42997, below right angles (-6.42889) by .0011, overlap .039, still growing slowly when stopped.
Slip: the machine's memory guard killed one program (not mine as far as I can see: all of mine ended by themselves). Network lines in the log about arxiv are not mine, I opened no web page.

## 6. Turning cost
(a) Very many kinds, own net of 12 corners with random seam directions (tilt.py): overlap/half angle/|G|/level at k=.03,.1 as by hand to 1e-4..1e-3 (k/A, 60-49.6 k/A deg, 1-.75(k/A)^2, 2k-1.5k^2/A). Hand derivation repeated: loss A/4 per pair s^2, gain k/2 per pair s. Holds without the tetrahedron.
(b) From nearly no turn, own nets of 10 and 12 corners (thr.py): all seams live at k = 1 to 3 eps^2, about half of them at 10 eps^2, both tp, eps .05 .1 .2. So the eps^2 law is right, for both signs of tp.
(c) ONE kind, box, all ends (k1.py): no turn -1.302165 (= reader hand), wound -1.571878. With cost: gain .175 .090 .013 -.056 a corner at k=.05 .1 .15 .2. So wound is lowest only to k about .16 pair (280 J), four times less than for very many kinds. Nobody gave a limit for one kind.
SLIPS: first k1.py run used too large a step for the dials (it swung) and a wrong set of ring signs (no turn -1.173); both mended. First tilt.py run sat on the flat place where every seam is dead (level 0, no pull at all): that is also a "rest", though not a floor.

## 7. By hand: is right angles always a rest, and a floor?
At right angles every seam's i(a.eta)(b.eta) is kept. Tilting dial i toward dial j brings in a term that turns the kept signs of seams i and j. It has no mean in the old state: so right angles are a REST for any number of kinds (nets without double seams; proved).
Floor or not: second order = cost of the lost strength minus what the mixing with the other ring signs brings. Very many kinds: + A/4 a pair of ports and s^2 (floor, proved with partners held at right angles, computed on nets). One kind: the other ring signs lie only
some tenths of a pair away, the second term can win: five corners, all ends: it does. For many kinds the special part of the mixing dies out like (overlap of two ends' states)^(2 x kinds), so 24 should be on the safe side: argued, not shown.
And: for very many kinds each end sees only a NUMBER on each seam, so the ends exclude like free electrons for ANY dials, also with no turn at all. That limit cannot test "the rule", only the strength of the seams.

## 8. Two dials (pos.py): positron sign of its own at each port, free ends: box -1.9388 (tp=+), -1.7286 (tp=-) a corner against -1.5719; 16 corners -1.3751 or lower against -1.3017 (two tries only; reader many has -1.40085). So two dials DO lie lower, on the box by 23 percent.

## 9. Last runs (to Sun Dec 27 14:33 UTC)
Five corners, all ends, tp=+: third leg -6.22536, overlap .168, still creeping down. Start BESIDE right angles (best seam signs, kick .03, k5all_sq.out): -6.2088 at step 0, below the right-angle level -6.21425 by step 5 (-6.21886), -6.22081 at step 40, tilt growing (.127), stopped by me by process id.
So on five corners right angles are a saddle for one kind with ALL ends, .011 (0.2 %) above the lowest seen. Reader "one" says the dials go back to right angles there: true only with his extra factor i.
PLUS (pl.out): box, all ends: -5.971879 = -1.492970 a corner, all dials alike (= reader hand's no-turn number, other program); tp=- from nearly no turn hangs at -5.58578 (one axis, overlap .75), by lot goes to all alike.
Five corners, plus, tp=+: all alike, -6.44306 (at most 4 ends), -7.29470 (at most 6). Minus there: -5.78506 (4), about -6.0968 (6), -6.2254 (all). So on five corners with tp=+ the PLUS vacuum lies more than 1.07 LOWER than the minus one. tp=-: -5.47888 (4), -5.88212 (6) against -5.74996, -6.28348: minus lower.
"Best level with plus lies above best with minus on all three nets" (reader one) is wrong in the sheet's own setting: rings of three turn it over for tp=+.

## 10. Guesses against results
(1) right. (2) right. (3) between my two guesses: it does not hang, it ends tilted, below. (4) right. (5) right. (6) right (the slide exists), but it does not find its way with free dials. (7) right for one corner; I did not foresee that plus can lie lower.
Program of the other readers opened: only the K5 part of many/lib.py, and one/net.py, fast.py, mv.c (part), t1.py, and the three WORK.md. Nothing of the asker's own answers seen; process lists showed names only.
