# Own verdict on Q1430-Q1437, Q1441, written from the test note alone (before opening scripts, outputs, results, living document)

Own code: /home/user/audit14/run/row/own (nets by scipy.spatial, own light state, own block elimination of the row, own power cells).
Conventions I had to choose: gap of a four-port contact = distance of centroids; wave normalised per room; leak = coupling of the two exact end waves (profile), all else worked in at E=0.

## Closed form (bare row, or any net at rest)
leak = (B/A)^(N/2) * U_N(x/(2 sqrt(AB))) * A  [corner], U_N = sin((N+1)t)/sin t, cos t = x/0.8082. Checked with matrices to all digits.
- per place 3.898 dB, 14 places 54.57 dB. Still: 58.54 dB (corner), 60.12 dB (normalised end waves), 28 places 113.1 / 114.7 dB.
- zeros of the leak in |x|<0.891: 14 for N=14 (first 0.0845), 28 for N=28 (first 0.0438). ODD number of places: leak exactly 0 at x=0.
- x=0 is a (near) local MAXIMUM of the leak: any small shift lowers it. So "noise takes nothing" is a property of the cosine, not of isolation.
- sensitivity N=28: at x=0.02 -3.2 % per 0.001 beat, at 0.05 +15.7 % per 0.001 beat; near a zero without bound. 1 % in B/A -> 14 % in the leak at N=28.
- |x| 0.808..0.891: still "held light" for an endless row, but 14 places give only ~13-35 dB at 0.85.
- twisted row: hyperbolic instead of cosine -> noise always hurts.

## Lines
- Q1430 HOLDS, identity (could not fail; only rounding: the first pivot of a block elimination is singular at rest). 9.86338e-4 on all my nets, both ties.
- Q1431: numbers of the start FAIL as fixed (mine 2.37-2.40 on bubbles, 2.49-2.60 on four ports; line said 1.0-1.6, 1.1-2.2) - but on the good side; "one light electron and no second" HOLDS on 12,000 and 6,500 voxels. Could have failed.
- Q1432: start FAILS as fixed on bubbles (1.81-1.87; line 1.0-1.6), four ports 2.45-2.57 (inside 1.1-3.0). In step with r: not run by me.
- Q1433: even row HOLDS: mean gain +3.1 dB (1/137) and +6.2 dB (0.0213) on bubbles, +0.6 / +3.7 on four ports. All explained by a shift x = 0.042-0.046 / 0.117-0.129 (bubbles), 0.015 / 0.043 (four ports) in the closed form.
  Twisted at 0.0213: -13.8 to -15.7 dB on bubbles (in 5-25), -3.8 dB on four ports (OUTSIDE 5-25 in my small box).
- Q1434 HOLDS: at 0.0213 from 14 to 28: 54.6 + about 0..13 dB (bubbles), + 17 (four ports). But the leak of 28 places changes SIGN between draws of light alone (-0.13 ... +0.19 of the still value): it sits on a zero.
- Q1435 first half HOLDS (<0.1 dB at 0.1 rad, still row). WITH noise and 28 places it is not so: 0.019 -> 0.055 of the still leak at 0.1 rad (9 dB). At 2.3 PeV k = 4e-7 rad: nothing changes. Second half arithmetic, holds (540 MeV needs curvature 1.15; 199.1, 162.9 at 71 TeV, 138.6 dB).
- Q1436 HOLDS: b = 0.25-0.27 on bubbles, 0.21-0.32 on small four-port nets; cubic 0.11-0.33 by direction; 3 b k^2 < (m/E)^2 gives 1.9-2.35e-32 m. The pull is bounded by leak * (N+1)/0.808, so "gone" is trivially tied to the small leak.
- Q1437 HOLDS: lowest level >= 0.69 at every width 0.03-1.05; scaling law (tie on a small cell grows as 1/width), hardly could fail.
- Q1441 HOLDS: pull at r=1 1.11 (bubbles) 1.03 (four ports); no slow states (first level at 0.94-1.02 of 2 pi/L); fog area/gap 1.1 in both. For r=0.5 the fog of area is 0.5-1.5 times.

## Main question
(a) see closed form. "Works by a ratio, needs no trim" is true for "is it small", false for "how large": the weight hangs on x, i.e. on 1/137, r, the net, N and the least of A,B.
(b) 319.6 dB under one beat are needed for 0.511 MeV; 209 dB for 174 GeV; 110.6 dB = 174 GeV over 0.511 MeV. 28 places with uniform steps (= a joint of one beat) at 110 dB leave 1.5e16 eV = 3e10 electron weights. 82 places would be needed. With a joint of 174 GeV 28 places give the right size.
(c) odd waves: least distance 0.8/0.5/0.3/none: bubbles, area 2.37/2.14/2.14/2.16; gap 1.81/1.38/1.45/not converged (no real root under 0.891 on 4,800); four ports area 2.49/2.52/2.46/2.34, gap 2.45/2.32/2.15/2.10. So the least distance does NOT do the work. Cells pulled long: on uneven nets no harm to 3:1. On the ORDERED cubic net long cells break it: tie by area over gap at length:width 1.4, tie by area at 2.4. So order with long cells is the danger, not disorder.
   Under the reach with the tie by area over gap: a patch of 20 cells of room 8 (radius 3.4). By area alone: none up to there.
(d) none in 768,000 -> < 3.9e-6 per voxel (95 %), in 264,000 -> < 1.1e-5: up to 4e42 / 1e43 under one electron. The count alone says nothing at 1e48. What one does: a small patch does not make a second electron (row-end waves of the patch at 0.6-0.7 beat), at rest it can not touch the even wave, with noise it leaves a leak that no longer falls with N (density x noise^2 / N).
(e) still noise: shift 0.0252, moving 0.0212 on the cubic net; charge on charge (left out) +0.007. "Harsher" = 19 % more shift, but by the measure used (dB) still noise looks BETTER. Left out and large: the row's own charges as a load on light's line: 0.0426 per place and unit charge against 1/e^2 = 10.9: 28 places x 8 = +88 %.
(f) in flight fine. (g) fine.
Fri Dec 25 23:56:12 UTC 2026
