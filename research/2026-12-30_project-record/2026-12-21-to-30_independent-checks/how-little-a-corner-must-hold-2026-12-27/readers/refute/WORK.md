# WORK, skeptic (refute). Started Sun Dec 27 21:46 UTC 2026
Read: QUESTION.md, FLIP_RULE_SETTING.md, both readers' WORK.md. Nothing else of the asker. Now Sun Dec 27 21:50:26 UTC 2026.
## GUESSES before any sum of my own
- Five corners: (C) lower stands; (C) may go below -1.909 with better axes or another class.
- Closed Kelvin voxel (6): (D) stays lower; (C) best about -1.373.
- (B): lone electron at price 3 does not go to nought in any box; the "sums" say ">1.6", the "hand" boxes 1.45: I expect a 12-corner box between.
  At price about 1 the even class crosses nought (hand) -> then "only (D) can be light" (sums) is too strong.
- (A) K=2,3 never nought at price >= 0.
- (C) long pattern: cost of a lone end at a turned wave (k not 0) was looked at by nobody. Guess: least near k=0, stays > 1. No pile-up.
## Sun Dec 27 21:53:48 UTC 2026 checks and five corners (base.py, cc.cpp, t1.py, k5c.py/out)
Own programs. (D): five corners -1.765147, Kelvin endless -1.33026 (8^3), voxel of 6 -1.434712. Switch program against plain matrices on 3 corners with random axes: same to 1e-13.
SLIP: k5c.py ran without the one-thread setting (about 2.5 minutes on several threads). Set in every call since.
Five corners, all 14 classes (7 sign classes x 2 positron signs), 3 axis starts each: (C) best in (D)'s own best class: -1.9056 (one start in full), next class -1.471. So the class of the two readers is right.
## Sun Dec 27 21:58:13 UTC 2026 five corners in full (k5d.out)
8 axis starts, price 3: (C) -1.9056 .. -1.8975, all up -1.8681; (D) -1.7651. (C) LOWER by 0.140 (reader 2 has -1.9090, a bit better axes than mine). Also lower at price 1, 2, 6, 12. Stands.
One more end there: (C) 1.85, (D) 3.37. Two more: 3.64 = not quite twice (1.97 x).
## Sun Dec 27 22:08:35 UTC 2026 Kelvin's voxel closed on itself, 6 corners (vox.out, voxf.out)
All 28 classes cut at 6 ends (2 starts), best three in full (8 cut starts, then full): (C) -1.3714 (class of 4 sets, whose (D) is -1.2720), -1.3495, -1.3393 (on (D)'s best class); (D) -1.4347. (D) LOWER by 0.063. Stands. The 4th class did not finish in time.
## Sun Dec 27 22:09:49 UTC 2026 one-seat solver (seat.cpp, seat.py, ts.py) checks
Meets the voxel numbers of both (levels -1.0149, -0.7988 even; lone 3.754, 1.236, price 1: -0.260) and one seam sqrt(x^2+4K)-t for K=1,2,3 at price 0,1,3.
Seen: at price 0 my start (empty foam) misses a lower level with another symmetry (-1.4303 against reader 1's -1.5223). So low prices need a second start.
SLIP: ts.py (seconds) ran beside twist.py. From now one at a time.
## Sun Dec 27 22:14:40 UTC 2026 (C) on Kelvin's endless foam by another road (twist.py/out)
Voxel of 6 with the wave turned over the glued faces, all seam signs alike, mean over 8 turns (+-quarter turn): (D) -1.3333 (true -1.3304, so the road is good to 0.003), (C) -1.2336 (axes only roughly settled: maybe 0.01 lower). Fits the sums over pieces (-1.243). (D) LOWER by 0.09 +- 0.01. I stopped the rest of the run (by id).
## Sun Dec 27 22:22:17 UTC 2026 (B), minus, one kind, Kelvin's cubic cell of 12 corners, all seam signs alike (b12.py, b12b.out; 31 million states)
 price 3 / 2 / 1.5 / 1 / 0.5 / 0: level -0.9153 -1.1025 -1.2185 -1.3527 -1.5081 -1.6879 ; lone electron 1.542 0.862 0.559 0.286 0.050 -0.142
 Reader 1's boxes: 6 corners 1.236 .454 .087 -.26 ; 8: 1.431 .704 .372 .066 -.205 ; 10: 1.452 .735 - .112. So the cost GROWS with the box, and the crossing of nought
 slides from price 1.4 (6) to 0.9 (8) to 0.4 (12). Reader 2's endless sums (1.62-1.66, 1.03) lie above all boxes. "Crosses nought near price 0.9" is a small-box number.
## Sun Dec 27 22:28:17 UTC 2026 more boxes (d12.py; d12b.out, d12a.out)
(B) minus, four ports, my box of 12: price 3/2/1/0: 1.449 .730 .104 -.383. So there NO growth from 10 to 12 (reader 1: 1.452 .735 .112). Mend my note above: growth is clear on Kelvin (6 to 12), not on four ports.
Endless sums of reader 2, meaned again by me: Kelvin price 3 1.66, 2 1.04, 1.4 about .7, 1 about .5 (rough); Kelvin box of 12: 1.54 .86 .50 .29. Both nets at price 3: endless above the boxes by 0.1-0.17.
More kinds, one seat, even signs, minus, price 0/1/3: K=2 voxel .417 .978 2.332, four ports 8 .925 1.403 2.624 ; K=3 voxel 1.300 1.860 3.167, four ports 8 1.857 2.338 3.514. GROWS with the box. (A) with 2 or 3 kinds never near nought.
## Sun Dec 27 22:37:47 UTC 2026 (C), one more end as a turned wave, endless Kelvin (lk.py, lk2.py/out; pieces to 3 seams, fourfold axes)
Price 3: even wave .772 1.535 1.589 (reader 2: .772 1.535 1.592, met). LEAST over 1728 waves: 1.569 at a turned wave: the band is nearly flat. So a lone end costs at least about 1.5 at any wave: no gentle pile-up at price 3.
Price 2: even wave 1.12, least 0.74-1.1 at a wave turned by a third to a half a turn a cell (rough, states hard to follow). So the even wave is NOT the cheapest there: neither reader looked. Price 30: 27.137 (27+4/30).
## Sun Dec 27 22:46:29 UTC 2026 last sums
tower.out: (C) on the voxel, even signs, price 3: 1..4 more ends cost 2.12 4.26 6.76 9.58: they push apart, no clumping. (The other three runs did not finish in time.)
b12t.out: (B) at price 3 on Kelvin's 12 corners, mean over 8 boundary signs: minus -0.9442, plus -0.9252. Same as both readers' endless numbers (-0.944/-0.942, -0.927/-0.925). Minus lower by 0.019. Stands.
## Sun Dec 27 22:50:05 UTC 2026 settled
p1v.out: one kind, voxel, price 0, minus: lone end 2.069 (vacuum's signs), 1.240 (own ring signs, same positron rule), 0.967 (own ring signs AND own positron rule). So reader 1's .967 changes the positron rule as well, reader 2's 1.24 does not. The setting keeps ring signs for good: 2.069 is the fair one.
b12p.out: (B) plus, Kelvin 12 even signs: lone 1.363 (price 1), 1.007 (price 0). Never light.
Not tested by me: Weaire-Phelan, Part 4's three axis ways, price 1 or lower on endless nets, a jump of (C) into a dense pattern far from the flicker state, (B) crossing point in the endless foam.
My guesses: five corners held for the sign, but I did not get below -1.909; voxel -1.371 (guess -1.373); wave guess wrong: least is not at the even wave at price 2, and hardly at 3.
No answer of the asker seen.
