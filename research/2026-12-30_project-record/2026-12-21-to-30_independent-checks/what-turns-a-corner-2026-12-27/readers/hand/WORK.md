# WORK (blind second reader, by hand: parts 1, 6, 7, fairness)

## 0. Guess before any sum, Sun Dec 27 09:45:55 UTC 2026
(read so far: the three sheets in src only)

- Part 1. Time run backward leaves four real numbers for each port: a strength times a turn (quaternion q0 + i q.tau, all real). At fixed
  strength a turn of any angle about any axis is allowed, nothing else (no measuring, no pull on the half unit).
  Best for four seams pulled alike: four turns any two of which differ by a HALF TURN (four 4-arrows at right angles). 120 deg about the
  four seams is one of them; "no turn + three half turns about three square axes" is another; all the same up to renaming the half unit.
  Any other rest: at ONE corner with fixed good partners I guess none (only edges from which it is pushed off). On a net: yes, wrong ring signs,
  and saddles.
  Special about the seams: the only ones that look alike from all four sides; perhaps also the smallest largest angle. Left/right: same level,
  the mirror one differs only by a sign that the free seam sign swallows; no wall between left and right corners.
- Part 6. Plus: dials run the other way, to NO turn between ports; half unit drops out; ends are then plain "plus" particles, no exclusion.
  Level: guess lower than exclusion for one kind (say 2 to 5 percent on the box).
- Part 7. Winding up sets free ~0.3 to 0.5 Pair a corner and kind (500 to 900 J). Must go out; downhill rule hides where to. Taking the corner
  away again costs the same. Nothing unpaid if the outlet is named.
- Fairness (a) strength: falls slowly -> still winds, but angle ends short of 120 so exclusion is no longer exact, only at a distance;
  falls below about 0.7 (one corner, 120 deg) -> stays unwound. Rises a lot (>10 percent from 120 to 180) -> ends in half turns, a different vacuum.
  So: it does decide the exactness, and for strong dependence the outcome.
- Fairness (b) rival without half unit: yes: signs hung on which OTHER seams of the corner are lit (each crossing counts a minus for each lit
  seam before it in some order). With time symmetric and fixed strength the sign can only jump, no way there; with a phase it can slide, but
  then prefers a time direction half way; or the strength goes through nought.
- (c) dials' flicker: end place is exact so only a zero point shift, helps nothing/harms little if dials heavy; for very light dials
  the turn averages out and it fails.
- (d) 24: end place exact for any number of kinds; only the way there and the no-turn level have 1/number corrections. Probably safe.

## 1. Check of my own one-kind program (ed.py, box of four corners), Sun Dec 27 09:48:47 UTC 2026
120 deg about the seams, all kept signs plus, tp=+0.75, all ends: -6.28751118. Hits the given test number at the first try.
Slip: my scan over all 32 ring-sign patterns was too slow (more than 120 s), stopped by me, replaced by the many-kinds program below.

## 2. Hand work, part 1 (Sun Dec 27 09:57:41 UTC 2026)
Notation: U = q0 + i q.tau, q = (q0,q) a real four-arrow, |q| = strength, q0 = cos(half angle). P = +1/-1 for an even/odd number of ends.
Port p does V_p = q0 + i q.tau P with the end op c. V_p c V_q c' = V_p V_q^+ c c' ; other order = -(V_p V_q^+)^+ c c' (minus at one corner).
(a) Time backward: tau -> -tau, i -> -i. General 2x2 table W = w0 + w.tau goes to w0* - w*.tau; same only if w0 real, w = i(real):
    W = strength x turn. Nothing else. PROVED. (Loophole: if running backward may also flip kept signs of seams, a phase i for a whole port
    is allowed, too; it does not give more than four either: 2x2 complex tables, at most FOUR can be pairwise "square" (Radon-Hurwitz),
    without half unit (1x1) at most TWO. So two states are the least that serves four seams (or three), none is needed for two.)
(b) Two crossings of ports p,q in the other order differ by a clean minus (as free ends need) iff V_pV_q^+ + V_qV_p^+ = 0 iff q_p.q_q = 0
    iff U_p U_q^+ is a half turn. Four arrows in four-space can just all be square to each other.
(c) One corner, partners outside wound and pulled with g_p: level = -(sum of singular values of (g_p q_p)). Alike: sum s_i with sum s_i^2 = 4
    -> at most 4 (all s=1, square) ; all alike 2 ; best with a missing direction 2*sqrt3 = 3.464. PROVED.
(d) Other rests: if all four directions are in use the gradient is O=QG(GQ'QG)^(-1/2); rest needs O_p || q_p -> GQ'QG diagonal -> square.
    If a direction is missing: take c with sum c_p g_p q_p = 0 and w square to all q_p; tilt q_p by eps*c_p*w: level falls LINEARLY in eps.
    So no other rest at one corner, for any four pulls. PROVED (one corner, partners held).
(e) All best settings: one, up to renaming the half unit's two states, one way for odd and another for even corners (6 numbers),
    times a sign for each port (360 more), which the free kept sign of the seam swallows. "Left" (-120) and "right" (+120): product
    U1 U2^+ U3 U4^+ = -1 or +1; exactly the same levels, for any number of kinds, corner by corner. PROVED (kept-sign swap Z_e).
(f) Seams: sum of q0^2 = 1 over four square arrows -> sum of q0 <= 2, smallest possible largest angle is 120 deg, only with all four at 120;
    their axes then have cos = -1/3: a regular tetrahedron, i.e. up to one common turn just the seams. And the only setting that looks alike
    from all four seams if the half unit is carried along like an ordinary one: axis must be n_p, angle tan^2(phi/2)=3. PROVED.
    Needs the exact tetrahedral corner of a foam at rest; at a bent corner the four best turns are not about the seams.
(g) Level for one angle phi about all seams, one corner: -(2 cos + 2 sqrt3 sin)(phi/2): 0 deg 2, 120 deg 4, 180 deg 3.464, 240 deg (=-120, minus sign) 4.
    From right to left the lowest pass is half turns (180), 0.536 g high, not the unwound corner (2 g).

### Part 6 by hand
With plus: V_p b V_q b' and the other order agree iff V_pV_q^+ = its own mirror iff q_p = +- q_q. One corner, partners held (commuting):
level = -|sum +-q_p|: best 4 with all four alike, 2 when square: the two roles just swap. All rests: all alike. Then the common turn is a renaming,
the half unit drops out. No minus for a trade at different corners.
Also: "two different ends" must include ends of two KINDS. With plus between kinds the pull between kinds runs to "all alike".

## 3. Many kinds, half unit (mf.py), Sun Dec 27 10:12:40 UTC 2026
Exact way of counting used: with very many kinds the corner's four arrows follow the mean of the ends, level = min over (ends, Gamma), Gamma an
orthogonal table between even and odd corners, u_e = a_e.Gamma.b_e = strength that is left on seam e, |u|<=1.
PROVED for many kinds: level is concave in every u_e, so its lowest value over the box |u_e|<=1 lies at all |u_e|=1; that is free ends with the
best kept signs; reached iff the four arrows at each corner are square (net without double seams). So nothing lies lower.
Free levels: box -1.571878 (x4 = -6.287511), K44 -1.424429 (both hit the given test numbers), 16-corner net: my random search only -1.266475
(given: -1.30167): many wrong ring-sign patterns are rests.
No turn at all: box -0.831301, K44 -0.343258 (= pairs of corners locked two by two, one live seam a corner, the others dead).
Downhill from nearly no turn (small steps, never uphill >1e-14): K44 6/6, K33 15/15, cube 15/15, box 12/12 end with all |u|=1, but often with
wrong ring signs (K44: 1 of 6 best; K33 11 of 15; cube 2 of 15).
Slip: box ends "not square" (0.99) although |u|=1: two seams between the same two corners may share an arrow. Not a counterexample, double seams only.
One kind, no turn, box (t4.py): minus/minus -1.302165, plus/plus -1.492970, minus within charge & plus between -1.449707 a corner. (4th sort and
tp=-0.75 stopped by me, too slow.) Wound with minus: -1.571878. So wound exclusion lies lower than no turn with minus by 0.269713 a corner
(one kind) and lower than plus/no turn by 0.0789.

## 4. Rival without half unit (rival.py)
Seams' own dark/lit does the job of the half unit: an end crossing port p counts a minus for each lit seam before p at that corner (any order).
Then two crossings at a corner anticommute by themselves; all face fluxes of the corner's 4-cube of lit patterns = half a turn. Exact exclusion.
Checked: chi=pi gives all |u|=1 and a free level (K33 -0.94242).
Slip 1: first solver (eigsh) 0.7 s a step, too slow; own Lanczos. Slip 2: that one stuck in excited states (level went UP 0.04 in "downhill");
results of that run thrown away; fixed by a small random admixture each step; since then no uphill step.
Phases free (32 a corner at 4 ports, 12 at 3), K33: downhill from nearly none: -0.5448, -0.5548, -0.6546, -0.6595, -0.7586, never -0.956; 2 to 4 of 9 seams
end DEAD (u=0); random knocks of 0.15 help some up to -0.7586, not to the end. Only two-seam phases: 11 of 11 end at -0.5448/-0.5548 (a tree of live
seams, no closed ring alive). Real factors only (time symmetric, strength may fall to nought and turn over): 8 of 8 stay at the no-turn level -0.343258,
all factors go back to +1.

## 5. 24 against very many (toysym.py, toyN.py, toyinf.py), Sun Dec 27 10:21:37 UTC 2026
Toy: ring of 4 corners, each kind = one electron and one positron sort without spin, no turn, minus between any two ends at a corner. Exact for N kinds.
Level a corner and kind, one ring sign: N=1 -0.316831, 2 -0.295558, 3 -0.280253, 4 -0.268513, 5 -0.259130, 6 -0.251413, very many -0.175024.
1/(difference to very many) is a straight line in N (7.05 8.30 9.50 10.70 11.89 13.09): read on to 24: 0.029 above, i.e. about -0.204 (ESTIMATE).
Wound: -0.356107 for ANY number (exact). So gain of winding: 0.024 (one kind) ... about 0.15 (24, estimate) ... 0.181 (very many): same sign, 24 is
some 15 percent off in the gain. Two programs agree on N=1,2 to 6 digits.
Reason by hand: corner's arrows are "fast" only if N x pull(0.3..0.9) >> 2x = 6. At 24 that is 7 to 20 against 6: not very many yet on the no-turn side.
Also seen here and in 3: rival path with ONE common number chi for the whole net (K33) falls all the way: chi/pi 0 -0.343258, .1 -0.344235, .25 -0.374290,
.4 -0.481132, .5 -0.574028, .6 -0.673385, .75 -0.828867, .9 -0.933812, 1 -0.956122.
Slip: rival on the cube (65,536 states) ran 10 min without one line, killed by me (13991); no result for the cube.

## 6. Rival, one number chi per corner (r6.py), Sun Dec 27 10:24:29 UTC 2026
Two-line hand check, one corner, two ports, partners held: H = X1 e1 + X2 D(chi) e2 (e = partners' arrows, anticommuting):
H^2 = 2 + (1-e^{i chi}) terms: level -sqrt(2+2 sin(chi/2)): -1.414 at 0, -2 at half a turn; falls linearly at once, same for +chi and -chi.
Real factor r instead: top of [[2,1-r],[1-r,1+r^2]]: falls at once, too, at ONE corner with held partners (r=0: 1.618; r=-1: 2).
But on a whole net (K33) the real one does not move (section 4).

## 7. By hand: the dials' own flicker (fairness c), Sun Dec 27 10:28:16 UTC 2026
One corner, partners held, pull g on each port (g ~ number of kinds x 0.3..0.9 Pair), each dial a point on the unit three-sphere with inertia I (hbar = 1).
Near the square setting q_p -> q_p + sum S_pq q_q: level = -4g + g sum_(p<q) S_pq^2, kinetic sum_(p<q) I S'_pq^2.
12 numbers = 6 stiff (S_pq), frequency sqrt(g/I) each, + 6 soft (common renaming, one for odd one for even).
Zero point: 3 sqrt(g/I) per corner against the gain 2g: harmless if g I >> 2; spread of the angle between two arrows <(q_p.q_q)^2> = 1/sqrt(gI).
Soft six: turning all four dials of ONE corner together with that corner's half unit changes nothing in the level: exact symmetry corner by corner.
So they may flicker freely, the ends only feel q_p.gamma (goes along). Exact. So "no place to rest" there is no harm.
Very light dials (g I << 1): each dial sits in its round state, mean turn-arrow = nought, first power of every crossing gone: ends stuck, no exclusion vacuum.
A flicker also lets one dial go round by 360 deg: changes the seam's sign, i.e. ring signs are then not kept for good. Pass height at one corner:
4 - (2+sqrt2) = 0.586 g per end of the seam. So wrong ring signs (where downhill gets stuck) can leak away. That is something the sheet hides.
ESTIMATES except the symmetry and the formulas for one corner.
Slip: s1.py on K44 lost its first runs (time limit hit inside a run, crash on an empty list); repeated with one line a run.

## 8. Strength that depends on the turn (fairness a), Sun Dec 27 10:43:07 UTC 2026
s = 1 - c (1-|q0|): 1 at no turn, 1-c/2 at 120, 1-c at 180. Many kinds, downhill.
By hand, one corner, partners held: F = s(q0)(2 q0 + 2 sqrt3 sqrt(1-q0^2)); slope of s at 120 shifts the rest at FIRST order: q0 = 1/2 + 0.75 c;
arrows off square by about (4/3) 0.75 c = c. Square exactly only where s stands still, i.e. at 0 and at 180 deg.
Turning cost k in place of it: tan(phi/2) = sqrt3/(1+2k/g): the same first-order shift. So exact exclusion needs both: no cost, no fall.
Falling: K33 c=.1/.3/.5/.9: turns 99-103/82-88/67-76/23-80 deg, off square .117/.33/.50/.72, always below no turn (-0.343); K44 c=.1: off square .112, c=.3: .31-.32,
|u| .68-.80. Continuous, no sudden end.
Rising: K44 c=-.05, -.1: ends at ONE port with no turn + THREE half turns (|u| 1.00 and 1.10 / 1.21), square within .01: exclusion again, but one seam
in four is weaker: the corner no longer looks alike from its four seams. By hand (one corner): 1+3s beats the not-square 3.464 s up to s(180)=2.15 s(0).
My guess (rises by 10 percent -> other vacuum) was WRONG: square with unequal seams, not lost.
K33 (three ports), rising: all three near 180, square within .02.
K44 c=-.30: 0-5 deg + three near 180, off square .06-.08, but this run went uphill by up to .05 between steps (steps too large): not at rest, read as "same kind".
K44 c=.6,.9 not done (stopped by me for time).

## 9. Part 6 and two kinds, by sums (toybox.py, p6.py), Sun Dec 27 10:56:08 UTC 2026
Slip: scipy's eigsh was up to 100 times slower than my own short Lanczos (rival.low) here; p6.py runs with it cut off by me; p6a (spin, plus, start
near square): stays near square, -1.2538 a corner after 9 steps, against -1.492970 for all alike (t4).
Toy kind (one electron + one positron sort, no spin), box, half unit in, dials free, one kind:
 minus: 6 of 6 starts (nearly none, near square, any) end square, -1.406116 (all alike: -1.226771).
 plus: ends differ with the start: all alike -1.133379 (1), alike at odd + two pairs square at even corners -1.1411 (2), square -1.070855 (3).
 So with plus square is still a REST, only a higher one. My guess ("the dials simply run back") holds for one corner with held unwound partners, not for the net.
(Note: killed two of my own p6 programs through their parent's process number.)
Slip: from about 09:49Z to 11:04Z my programs ran with more than one thread (the setting OMP_NUM_THREADS=1 does not carry over between my calls).
Results not touched, but it broke the one-thread rule and slowed everything (also my own). From here on set in every call. Part of the "eigsh is slow" is this.

## 10. More on one kind and on plus between kinds, Sun Dec 27 11:14:30 UTC 2026
mix2.py (toy kind, box, half unit): TWO kinds, minus within a kind, PLUS between kinds: all alike -1.226771 a kind (exactly the one-kind level, hand proof below),
 square -1.121193 a kind. One kind: square -1.406116. So with plus between kinds winding up COSTS 0.106 already for two kinds.
 (downhill runs of two kinds: too slow, no result; only the two end levels.)
 Proof for plus between kinds: H = sum over kinds; at no turn the kinds do not notice each other -> N x one-kind level.
toymix.py (ring of four, two ports, dial angle 0,15..90 between the two arrows, same at all corners; toy kind):
 one kind minus: .332121 .329194 .339092 .352492 .358006 .357331 .356107 (all below nought) -> lowest at ~60, NOT at 90 (square).
 two kinds minus: .306715 .306024 .318783 .335701 .347820 .354219 .356107 -> lowest at 90.
 two kinds, plus between: .332121 .328255 .327405 .331242 .328900 .323253 .320313 -> lowest at 0.
ring4.py: same ring, one toy kind, all dials free, half unit in: 14 of 14 runs end at 64.1-64.2 deg, level -0.358216, i.e. BELOW exact exclusion -0.356107.
 So "one kind alone always ends in exact exclusion" is FALSE on a bare ring of four with ends without spin. The proof holds for very many kinds only.
ring4s.py: with spin (full ends) on the same ring: 90 deg -0.685028, 80 -0.682054, 65 -0.668074, 45 -0.640945, 0 -0.605561: square is lowest there (one common angle only).
Note there is a hill at 15 deg for one kind and two kinds on that ring (no turn is a shallow rest along this one common angle), but free dials left it (5 of 5 from "nearly none").

## 11. One toy kind (no spin) on K33 (three ports, no double seams, half unit in) (k33one.py, freetoy.py), Sun Dec 27 11:24:00 UTC 2026
Exact exclusion, best of all ring signs: -0.532019 a corner. Start near square: stays (-0.532019). Start nearly none (1 run, 32 steps, cut by time):
-0.548410, arrows 31-74 deg apart, not square, LOWER than exclusion. Start any (1 run, 17 steps, cut): -0.543492, lower too, not square.
So for one kind WITHOUT spin exclusion is a rest but not the lowest vacuum. With spin this is not shown either way on K33 (too large for me).
Slip: calls sent together run at the same time; some of my waits overlapped (times in the log jump).
One kind with spin, box, from nearly no turn (p6c): -1.304777 -> -1.305957 -> -1.307987 in 3 steps of 45 s, falling; stopped by me, too slow. End not reached.

## 12. Part 7 (e7.py, many kinds, K44, best ring signs), Sun Dec 27 11:28:37 UTC 2026
Whole net from no turn to wound, a corner and kind: many kinds K44 1.0812 Pair = 1,914 J; 16-corner net (given level) 0.9584 = 1,696 J; one kind, box 0.2697 = 477 J.
ONE unwound corner in a wound K44: 2.3090 Pair a kind = 4,087 J above; free downhill gives back 2.30539, work of the pull 2.30537 (added up step by step).
Cheapest single end in the wound K44 2.50, pair of ends 5.0 above the vacuum: one kind's share alone cannot leave as a real pair there; many kinds together can.
Earlier run on a net with WRONG ring signs (-1.315068): the one corner went to 0.875 BELOW the start net: re-winding one corner can change ring signs to better ones.
Stored if turning costs k: k sum(1-q0) = 2k a corner and kind at 120 about the seams (least of all square settings; no turn + three half turns 3k).
So wound is lowest only if about k < 0.54 (K44), 0.48 (16-corner net) with the dials held square (bound from below, the dials may give way).
Ledger: in = nothing from the dials at fixed strength; out = fall of the level; to unwind or take the corner away = pay it back. Unpaid in the sheet: "downhill" has no outlet;
with dials that have inertia and no outlet they would swing for ever.

## 13. Guesses against results
Part 1 right. Part 6: "plus lies lower" WRONG (box, one kind with spin: -1.493 against -1.572; toy -1.141 against -1.406); "dials run back" only from some starts.
Part 7: right for one kind roughly (.27), too low by two for very many. Fairness a: falling right, rising WRONG. Rival: exists, right; "phase can slide" only with one number a corner
and not on the box. c: hand estimate only. d: end place exact right; but one kind without spin does NOT take exclusion as lowest (did not guess that).
No answer of the other side was seen. No process list showed any (I looked only for my own programs).
