# Audit of the row of waves on voxels without a pattern (Q1430-Q1437, Q1441)

Order kept: test note -> own code and own verdict (own_verdict.md) -> saved scripts and outputs -> result note -> living document 9UC, 9DP.
Everything of mine is in /home/user/audit14/run/row/own, the one partial rerun in /home/user/audit14/run/row/rerun. Nothing outside this folder was written.

## The answer in plain words
The computed levels are right. My own nets, own noise and own solver give the same starts, the same decibels and the same pace.
What does not hold is the sentence that joins them to the electron. "28 places give 125 to 139 dB, where the electron asks for 110.6" compares two different measures.
The run measures decibels under ONE BEAT (4.9e21 eV) on 28 equal steps. The 110.6 is measured under 174 GeV (section 9DP: "110.6 dB under the coat's 174 GeV").
By the run's own measure 125 to 139 dB is a weight of 2.8e15 to 5.5e14 eV, a thousand million electron weights. The electron needs 319.6 dB under one beat, some 82 places.

## What I derived
Bare row, or any still net: the leak is A1 (B1/A1)^(N/2) sin((N+1)t)/sin t with cos t = x/0.808 (matrices agree to all digits).
- The envelope, 3.89 dB a place, does not depend on the shift x while |x| < 0.808. That part of "works by a ratio" is right: 14 places never give less than 59.0 dB, 28 never less than 112.6, up to a shift of 0.8. Just past it, it collapses: 34 and 51 dB at 0.85, though the reach is 0.891.
- Under the envelope the leak swings and passes through nought 14 times (N=14) or 28 times (N=28) between -0.808 and 0.808. For 28 places the first nought is at x = 0.0438.
- Light's noise shifts x to 0.043 on bubbles. So the 28-place row sits ON that nought by accident. This, and not better isolation, is the 139 dB.
- Per cent: 28 places, x = 0.02: -3 % for 0.001 beat; x = 0.05: +16 %; near 0.0438 without bound. One per cent on 1/137 changes the 28-place leak by about 20 %. One per cent on the ratio of the steps changes it by 14 %.

## What I ran
1. Own nets (scipy Voronoi and Delaunay, random fall), closing of areas and rooms to 1e-15.
2. Start of the odd waves (certified march: a level moves by no more than the reach). r = 0.81 by area, 0.70 by area over gap:
   bubbles, least distance 0.8 / 0.5 / 0.3 / none: area 2.37 / 2.14 / 2.14 / 2.16; gap 1.81 / 1.38 / 1.45 / no exact crossing under 0.891 on 4,800 cells (the march did not finish).
   four ports: area 2.49 / 2.52 / 2.46 / 2.34; gap (between centroids) 2.45 / 2.32 / 2.15 / 2.10.
   Cells pulled long up to 3 : 1: uneven nets keep 1.7 or more. ORDERED cubic net: under the reach from about 1.4 : 1 (gap) and 2.5 : 1 (area).
   One big bubble: gap tie 0.86-1.07 at room 7-8, 0.68-0.72 at room 10.5. Area tie never under 1.6.
   A patch of 20 cells of 8 times the room: 0.86 (gap), 1.70 (area).
3. What one odd wave does. One bubble of 10 times the room, gap tie, light's noise, 80 cells: 14, 28, 42, 56 places give 56-65, 64-75, 86-99, 109-122 dB, instead of 62, 122, 190-208, 230. So the leak nearly stops falling.
   A leak of this kind thins out with the number of voxels per odd one: about 0.05 beat over that number. The waves at the row's ends on that bubble lie at 0.08 to 0.8 beat, so it is not a second light electron.
4. Noise: own light state on contacts; row solved place by place. Bubbles 125: +3.1 dB (1/137), +6.2 (0.0213) for 14 places. Four ports +0.6, +3.7. Twisted row -13.8 and -3.8 dB. With 250 cells the shift is 10 % larger.
5. Rerun of the saved noise set (24 nets, tie by area) with the sign kept: 63.4 / 138.9 and 65.7 / 125.0 as saved. The sign of the 28-place leak differs between draws: 4 of 24 against the rest at 1/137, 23 of 24 turned over at 0.0213.
6. 28 places with a weak joint in the middle. Joint of 174 GeV and nothing done about the partner waves: 60 dB under a beat, 4.9e18 eV; the electron's half pairs with the partner wave, and the other 14 places do nothing. With the partners simply taken out the weight is nought when still and grows with the noise as sin^2(14 d), sin d = x/0.808.
7. Still against moving noise (cubic net, second order): shift 0.0252 still, 0.0212 moving. Charge on charge, which the draw leaves out, adds 0.0070.
8. Load of the row's own charges on light's line (cubic net): 0.043 per place and unit charge squared. 28 places x 8 = 9.5 against 137/(4 pi) = 10.9.
9. In flight: under 0.1 dB at 0.1 rad when still. With noise 28 places change by 9 dB at 0.1 rad. At 2.3 PeV the wave number is 5e-7 rad a voxel, so nothing changes.
10. Pace b: 0.25-0.26 (bubbles), 0.27 (four ports, small nets). Limit 3 b k^2 s^2 < (m/E)^2 gives 1.9-2.3e-32 m.
11. New bubble by own power cells, three corners, widths 0.03 to 1.06: least level 0.69.
12. Tie by area without a row: pull 1.11 and 1.03, no slow states. Fog on bubbles about 59 times that with area over gap in the unrest of the k^2 part (theirs 31-35), four ports 1.4 (theirs 5-6).
   My first fog figure in own_verdict.md (ratio 1.1) was at waves only six voxels long and is not the long-wave limit. It is withdrawn.

## Lines
Q1430 holds, identity. Q1431 fails in its figures, conclusion holds. Q1432 half. Q1433 even row holds, twisted only on bubbles. Q1434 holds on three of four sets. Q1435 holds (second half arithmetic). Q1436 holds but for b = 0.347. Q1437 holds (by scaling it could hardly fail). Q1441 holds but for the fog on bubbles.
The result note reports all of these as they came out, misses included.

## Faults
- R1 high. 110.6 dB is under 174 GeV, the run is under one beat with 28 equal steps. The note never names 174 GeV. Its picture draws the 110.6 line over dB under a beat.
- R2 medium. "Needs no trim", "leaves the losses alone": true for the upper bound, not for the weight.
- R3 medium. "125 to 139 dB", "all on the good side": mean of dB beside a nought of the leak in boxes of 125 cells; the sign is thrown away by the code. An electron averages the shift over 1e48 voxels and has one value.
- R4 medium. "Needs no pattern / pattern: none" is said without a condition. With area over gap it is a statement about this even set (least distance 0.8). Without a least distance a cell of 7.6 times the room has a chance of about 2e-13 per voxel and one of 10 times about 1e-18, so 1e30 to 1e35 lie under one electron. With the tie by area it is robust in all I tried.
- R5 medium. None in 768,000 means under 3.9e-6 per voxel, up to 4e42 under one electron. The boxes hold 64 bubbles or 27 corners, so wide patches can not occur in them. "More often than one in 1e6" is enough for 110 dB under a beat (leak about 5e-8 beat) and not for the electron's 320 dB (needs under about 2e-15 per voxel).
- R6 medium. The voxel size used all through (4.0e-29 m, beat 4.9e21 eV, 1e48 voxels) is some 1,700 to 2,100 times over the note's own limit of 1.9-2.3e-32 m. "Does not allow larger voxels" does not say that.
- R7 medium. Left out of the noise and not named: charge on charge, and the row's own load on light's line.
- R8 low. "Harsher" for noise held still, by head: by the note's own measure still noise looks better, not worse, and the left-out part is as large as the difference.
- R9 low. "A bubble of some 8 times the room would hold a second light wave": not shown; at that room none is there, at 10-15 times it lies at 0.08-0.8 beat.
- R10 low. The fixed rule gives neither yes nor no; the title and the status line of 9UC say a flat "none", and 9UC does not mention the rule's answer.

## Direct, inferred, not checked
Direct: all numbers above. Inferred: 1e30 to 1e35 (volume law of random cells, from memory: gamma law with shape 5.59), e^-256 for a hole in the even set, thinning of an odd bubble's leak with the number of voxels.
Not checked: "gap" start for Poisson bubbles by the march, start against r, the added 256,000-bubble noise set, table entries "at the best strength", the push (Q1438-Q1440), whether 9DQ's partner waves can be hidden.
