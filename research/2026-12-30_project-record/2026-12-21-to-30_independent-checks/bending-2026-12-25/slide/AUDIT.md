# Check of the sliding half (Q1446 to Q1451) and of what the result builds on it

Order kept: test note, own code and own verdict (own_verdict.md), then scripts, then result note, then sections 9UD and 9WC.

## What holds
The numbers are right for the motion that was worked: every voxel carried along evenly. Own code on own foams gives sliding 3.5 (their 3.34 to 3.44, by the cut) and bending 1.53 to 1.7 (their 1.70),
ratio about 0.44 to 0.5. On the same corners the two codes agree to about 5 per cent (cut).

## The main point: the half belongs to one way of moving
A slide fixes the mean flow, not how each voxel moves. In this model a voxel has no other inertia than the noise. So the cost is a quadratic form in the 3N speeds, and even motion is one choice.
- Least cost at the same mean slide: 0.288 +- 0.002 (8 foams of 125), 0.29 (64). Twelve times under even motion. Extra speeds are only 0.5 (spacing times rate). Nearly shut walls then carry 0.02.
- Checked three ways: the quadratic form, the pair formula for that very motion (same to four digits), and THE SAVED CODE fed with that motion (0.27, against 2.90 for even motion on the same 4 foams).
- Bending over sliding is then 1.70/0.29 = 5.9. Gravity's waves would come EARLY: +7.6e-12, 11,000 times the allowed 7e-16, some 9 hours before the light.
- One third of the way from even to easiest motion the match is exact. So how voxels move is a third dial, not named, and it does pass through one.
- The other way: bending was worked on foams thrown anew. A foam that stays "as it fell" while space slides must move its voxels apart where they would come nearer than 0.8.
  With a pair-by-pair flow that does this (approximate: it removes 71 per cent of the closing speed at contact) sliding is 1.38 times larger, and the ratio is about 0.35 to 0.4.
  So the two halves of the title are worked for two different motions.
- Which motion is the true one follows from the forces on the voxels. Nobody has worked that. 0.29 is a floor, not a forecast. The result says in section 11 "In sliding they were carried along evenly";
  the title, "In short", the tables and section 9UD do not.

## Plain springs, whole lines, cuts, 1/137
- Plain springs: no mean. One wall of width w costs about 0.05 to 0.07 / w^1.5 and walls lie evenly in w. Tail index 2/3 (measured 0.65 to 0.69). Means over 1, 5, 20, 40 foams: 44, 32,000, 8,200, 4,100.
- Whole lines on the wall alone make the cost go to nought at w = 0. The mean exists. Two small walls on one triangle, solved together: 1.074 against 1.067 one by one. Fine.
- The cut: 3.0, 3.3, 3.4, 3.4 still climbs; every wall corrected gives some 3.5. The error of 0.04 is counting error only; the cut is worth some 3 to 5 per cent.
- 1/137: sliding goes nearly as its inverse root. At 1/4, 1/2, 1, 2, 4, 8 times 1/137 the ratio is 0.25, 0.34, 0.44, 0.58, 0.77, 1.00. The result does not say that its half hangs on 1/137.

## Swaps
Whole-lines noise is the same just before and just after a swap (1094.5059 and 1094.5059 beats in a foam of 64, 1e-7 from the swap); the cost of the motion jumps by 0.2 per cent or less.
Plain springs run off there (1,339 to 6,705). So the change in the count costs nothing by itself. A price of 2.3 to 3.3 beats on every contact, one of the two dials, would make every swap cost that much at one blow; not said.

## Ticks
- Cubic net, own four-axis sum: along an axis equal (identity), 0.0288 both; smooth time 1.54. Holds.
- Slanted, a wave along a face diagonal, equal ticks: 0.84 for one polarization, 0.91 for the other (own rule for slanted stretches). So equal ticks match only along the axes. The result says it has not worked this; it is now worked, and it does not match.
- Foams: own 0.207 and 0.83 at a tick of one, ratio 4.0 (theirs 0.186, 0.864, 4.6). Turnover near a quarter. Holds.
- The place of the match, 0.21, rests on a choice nowhere stated: how states are counted from tick to tick. With an even counting weight and a cosine rule the bending number grows by 2.6 at a tick of 1/4 and 0.37 at 1. The cubic check can not see this.

## Arithmetic
Shares 3.58e-11 and 1.83e-11, lag 6.1 to 8.7e-12, 2,000 to 2,900 times, 6.9 to 10.0 hours, 1 in 5,960, contact price 2.30 to 3.32, 1.9e-27 m: all right, for even motion. "No spacing passes" is one number and the law 1/s^2.
It needs gravity's own two terms to be equal before the noise is added. The result says so only as a way out in section 7.

## What forces a match
No state of rest is enough (identity). It is not shown to be the only way, and the title's "only a setting" leaves out the motion of the voxels. If gravity were nothing but this noise (no own terms), its waves would run at 0.71 c (even) or 2.4 c (easiest),
at 13 or 4 Planck lengths. Section 9WC gives the 13 without that.

## Energy table
Numbers right (15,300 to 19,200 J; 5.29e-12 J/m3; 4 and 2 in 1e11; 9.06e9 J/m3). "A mismatch loses nothing" and "no gap" hold only if voxels find their new places without loss. The last row says that is not worked.
By head: if they settle with any friction of the order of one beat per voxel for one beat, the damping rate of a gravity wave is 16 pi G eta/c^2, some 1e26 per second. The wave would be gone at once.

## Verified directly / inferred / not checked
Direct: all numbers above with own code; the saved cost code on copies. Inferred: that voxels have no other inertia (the model's own word), as-fell flow by pairs only, friction by head.
Not checked: hold time N/2, full reruns, sources Kleinert and Zaanen; Nesterov and Solodukhin and Collins and others by abstract only.
