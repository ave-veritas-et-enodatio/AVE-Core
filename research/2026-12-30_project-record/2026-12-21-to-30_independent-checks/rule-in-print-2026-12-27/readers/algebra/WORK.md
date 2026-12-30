# WORK, blind second reader, parts 1-5 (algebra). 

## Guess first, Sun Dec 27 11:24:12 UTC 2026 (before any program or written sum; only recollection and head work while reading)
- P1: three steps sharing a corner: like spins t1t2t3 = - t3t2t1 (two flips each, three swaps of four give minus => odd in all). Both spins free: the printed equation fails as it stands, true is -P (P = spins traded): minus on triplet, plus on singlet. Ordinary electrons. Paper from memory only: Levin-Wen 2003 hopping algebra.
- P2: crossing = plain swap, over = under; ring magnitude 2 (-2 if ties are bent without sign); curl -1; knotted ring = plain ring times (-1)^curls, knot unseen. Kauffman bracket at A = +-1 = Penrose's binors.
- P3: aba = bab for equal turns iff tr(ab) = 1, so forward with forward (and back with back), not forward with back; cos g = cos phi/(1 - cos phi). 120 deg gives cos g = -1/3. Group: binary tetrahedral, 24. Four ports: no row of strands (no pair commutes), all four lie in the braids of THREE strands. Exclusion: tr(a^-1 b) = 0. Both only at 120 deg and tetrahedral. List: r = 6; golden r = 5 at 108 deg turn, ports 103.65 deg, never closes.
- P4: aba twice = ab three times = -1, the trefoil's group. But clicks at a corner alternate strictly forward, back, so aba is never run. Perhaps the trade itself is the loop ALONG the trefoil (longitude, winding number nought): to be checked.
- P5: two whole lines share no port: loose. Share one port: minus, but then it is a re-routing, not a crossing. Closed lines never lock.
- Fair: match of algebra, no evidence for an electron as a trefoil.

## Results (Sun Dec 27 11:28:10 UTC 2026); programs switches.py, clicks.py, lift.py, phases.py, more.py
**P1.** Hand: a step at the shared corner is (seam flip)(end flip). Two steps, like spins: four swaps, one of them end with itself = +, so 3 minus. Unlike: 4 minus = +. Computed on 5 corners x 8 switches, all 16 lit settings, all spins: t1t2t3 |s,s'> = - t3t2t1 |s',s>. Like spins: -1. Unlike: the two orders end in different states (d0 u2 against u0 d2), so no number; after trading labels -1. Double trade +1. Paper from memory only (Levin and Wen 2003), not opened.
**P2.** Swap of two half units P = 1 - Q, Q = singlet cup-cap, Q^2 = 2Q (computed). Kauffman A = 1: ring -2, curl -1, over = under; trefoil = curl^3 x ring. With the switches' own minus the swap is -P: A = -1, ring -2, curl +1, or in the other book-keeping ring +2, curl -1. Only (curl x sign of ring) means something: + for bare half units, - for ends on the switches. Bare lines: at one corner (g4->3)(g2->1) = -(g2->3)(g4->1) by one odd reordering: line with a loop = -(line)(ring).
**P3.** Hand: xy + (xy)^-1 = T = tr xy, so xyx = Tx - y^-1 and yxy = Ty - x^-1; equal traces: difference = (T-1)(x-y). So braid iff T = 1. Unequal turns never (aba = bab makes b a conjugate of a). cos g = cos phi/(1-cos phi), 60..300 deg, g <= 120. Trade = commutator of x = c^-1 a, y = a^-1 b; = -1 iff tr x = tr y = tr xy = 0, i.e. tr(a^-1 b) = 0 for all three pairs: cos g = -cot^2(phi/2). tr(ab)+tr(a^-1 b) = (tr a)^2, so both: tr a = +-1, phi = 120 or 240, cos g = -1/3. No other place.
Two forward clicks = one back click through a third port. Forward with back obeys abab = baba.
Row of strands: s1 and s3 must commute; two states, so same axis; no two ports commute. Two states carry at most s1,s2,s3 = s1 (a fifth strand would need s4 to be a mere sign).
On the curve the trade is -(back click)^6, half trace -cos(3 phi): r=4: 0, r=5: -0.809, r=6: -1, r=10: -0.309.
**P4.** See lift.py: with c = b^-1 a b the trade lifts to the braid (ab)^3 a^-6 up to conjugation (other way round: its inverse), the trefoil's longitude, winding nought. Phases: f (degree 4, zero at ports), h (degree 6, zero at edge directions): forward click f x third root of one, h unchanged. Turn about own direction by phi: 2 phi and 3 phi. About another axis: 2 - ports inside the circle, 3 - edges inside (400 of 400).
Literal paths (aba)^2, (ab)^3, trade on 400 random half units: windings scatter, NOT (2,3). So the group's word and the phases' curve are two different things.
Clicks alternate, 8 matrices reachable at even count, 8 at odd: aba is among them (= one line passing, in by a, out by a third port), ab only as ONE back click; three clicks of one sense never come in a row.
Slip: 1.63 deg per degree of turn, 4.0 deg per degree of port angle.
**P5.** 6 choices of a line at a corner. Orders: no port shared +, one shared -, both +. Clicks agree (24/96/24 with directions). Closed lines: every shared stretch has two ends, so minus times minus.
## Slips
- First recalled the braid condition as tr(a b^-1) = 1; right is tr(ab) = 1 (found before the guess was written).
- Guess for P2 said curl -1 flat; true only for one book-keeping.
- more.py stopped once (function not copied); fixed.
