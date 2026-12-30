# Challenge of S1 to S10, SH-C1 to SH-C6, NEXT (shell note, section 9XA, page)

Own code in own/: radial.py (exact transfer matrices along the radius), overlap.py, pipe.py, polar.py + holes.py + holes2.py (whole wave on an r-theta net with a
real hole in the wall), plane.py (flat wall), bent.py (one wall bent through a periodic space), hand.py, arith.py. axi_failed_axis.py is a first net that treated the axis wrongly and is not used.
Reruns in rerun/shell: sh_depths, sh_port, sh_sea, sh_leak give byte for byte the saved outputs. sh_net, sh_walls, sh_oneway: read, not rerun.

## S1 = SH-C1. Upheld, high (page)
Tried: is it disclosed? Note yes (section 1 "Light's own line does not do it", section 4 table row, Q1622). 9XA one full sentence under "Spin", and not under "Put in". Page: 1/137 only in the hydrogen row, nothing on the kind of line,
and "Two halves do appear when the end sits inside a closed wall" directly after the W, "a line ends on it too". Tried the dual reading (wave magnetic, line electric): then the wave is not an electron's. A uniform pull Z alpha/a on a face
shifts all levels alike, so one line gives alpha of a round and 137 lines one round: Q1622 stands. The note's "In this picture it is the charge" is a slip of the same kind.

## S2 (with SH-C4, SH-C5). Partly upheld, medium
- "Offered as the same result": not in the note or question 230. Both ask it: "does a line's end on it leave one left and one right wave, do they run". "By head" stands beside the forecasts. The page and 9XA only say that the halves can then run, which is right.
- Waves without a line on such a wall: disclosed in note section 4, last table row.
- Count on a flat wall: confirmed. Trapped at nought for N=0..5: 0,0,0,1,1,2. Lowest rate x size: 2.405; 1.574; 1.04, 0.72, 0.57. Not said anywhere in the texts.
- "One face, one hand, no partner, no weight": too strong. bent.py: one wall bent through a periodic space (gyroid, cubic P), kinds exactly balanced: D has two exact zeros, so four waves at nought, two of either sign of tau_y: a whole massless
  wave with two halves on ONE face, speed 0.85 to 0.68. An imbalance gives a rest rate in proportion: 0.0141, 0.0285, 0.0596 for 0.05, 0.1, 0.2. So the weight is there, but it is the imbalance and not a leak.
  This confirms the second reader's revision of SH-C4 by other code. Limits: exact only if the bias is odd about a point; four draws of 16 random cells give 0.005 to 0.036 rounds of the period, small and not nought (small net, 7 waves a side).
- What stays: the page says "the same wall" (two faces, a thickness) and then a wall between two kinds of cell (one face, no thickness needed). These are two different things.

## S3 = SH-C2. Upheld, medium
Direct levels of two species, each at its own step, joined only by a weak even bias: rate/m' = 0.09156, 0.017351, 0.0030199 at 4, 6, 8 depths, (1+x)e^-x = 0.09158, 0.017351, 0.0030192; e^-x = 0.0183, 0.00248, 0.000335.
15.54 depths (135 dB) for equal strengths, 16.22 for hard sides. The range is for sides at least as strong as the wall: sides a tenth as strong give 13.8. A bias that joins them only at one face would give about 12.7, but the note does not say that.

## S4. Partly upheld, medium
The note does limit it in section 3: "In a thin wall", then the pipe factor. Not limited: Q1620 "Holds", section 1, 9XA, section 6 row, for the four ports. A wall without thickness can not hold the halves at all, so the clause about the electron is empty.
Own: with exact decay along the pipe a hole of 0.76 to 0.86 depth (0.20 to 0.91 % of the radius) adds one electron weight behind walls of 0.1 to 0.5 radius. The true prefactor is 2.4 to 3 times larger near one depth, which lowers this to about 0.7 to 0.8.
9.1e-17 of the radius is 1e-14 of a depth. Four ports: 0.121, 0.045, 0.016 rounds of the inner face for walls of 0.1, 0.3, 0.5 of the inner radius.

## S5. Upheld, medium
tau_y anticommutes with the whole H; true left/right is tau_x. For any face direction and any run along it <tau_x> = 0, shares 0.500 / 0.500. The caveats (page, note section 11) say "not shown" of the weak force's label; for the left and right of the wave that was put in the answer is no.
On the bent wall the true shares are +-0.55 at weak and +-0.036 at strong bias.

## S6. Partly upheld, medium
9DL does find one light half on each side of its wall, so "yes, one on each face" is a true report of 9DL. The note calls it a candidate and leaves the comparison open. But 9DL's wave has three wave numbers on every sheet (Shamir's form): each face fills space.
There one line traps nothing (Q1623 itself). The page puts the row under "Candidate for the wall" of the closed shield without saying that. 9DL's sheets are described as copies of the boundary reaching into voxel and gap, so in the picture the depth is a direction in space; in the sum it is an extra one.

## S7 = SH-C6. Upheld, low (headline and page say "one on each face", which stays)
Exact levels at a=w=6: d pinned +-0.0024788; u pinned 0 and +-0.0042935 (sqrt3 e^-6 = 0.0042933). Mixing ends: two, shifted. The script knows it (kept_levels: "so that the end binds no wave itself"), the note does not say it; and the note's "holds if the line's end keeps the two hands apart"
is false for the second hand-keeping end. One wave on each FACE stays right in both cases, and that is what the page says. Net with the centre turned over: 0.00027 (box) and 0.0041, half of the wave inside half the inner radius. The cited arXiv 2304.13954 speaks of just this term and the wall it makes round a pole.

## S8. Upheld, medium; SH-C3 upheld, medium
1/(8 alpha) = 17.13 rounds, 3.78e17 electron weights at 1.75e-29 m, 32.3 times the seas (0.530 rounds, 1.17e16). Page and 9XA do say WHERE the 1.2e16 sits (filled vacuum, seas), but call it the weight of end and shield. The verdict only gets stronger.
For the forecast it matters more: at the electron's own length the same field is 17 electron weights against "about half". On an open flat wall the sea itself is pi N^2/(128 h) = 0.025 N^2 per face by second order (own derivation), not 0.265.

## S9. Mostly refuted, low
Whole wave with a real hole, inner radius 40, wall 12.74 depths, net steps 0.2 and 0.1 alike: a hole of 2 depths adds 6.5 times the wall, a hole of 1 depth 10 per cent. For two faces of radius 40, as the note's formula has it: 8.6 times and 13 per cent (note 9 and 18; S9 5.4 and 4).
Equal to the wall at 9.8 depths by the same count (hole/wall 1.06 at 9.8). The decay is faster, as S9 says, but the prefactor is larger (1.6 at d=2, 2.4 to 2.9 at d=1) and nearly makes up for it. Only the 18 per cent is too high. The note states "good to a factor of two" for narrow pipes (section 10).

## S10. Upheld, low
Exact flat wall: 0.1816, 0.02443, 0.000447 (note 0.16, 0.02, 0.00029, coarse net with an added stiffness). alpha/2 at 1.75e-29 m 8.05e13, at 3.5e-29 m 4.03e13. The row names "3.5e-29 m" but not that it is a radius there and a width in the other row.

## SH-C4. As first written refuted; as revised upheld. See S2.
## NEXT. Partly upheld
1 yes. 2 yes, for a flat wall. 3 no as worded (see S2): one bent face can carry both halves, weight from the imbalance. 4 yes. 5 yes, for sides at least as strong as the wall; 13.8 for weak ones. 6 yes: with m5 = 0.01 and 0.1 the pair goes to 0.01030 and 0.10003 = sqrt(e^-12 + m5^2). 7 yes.

## New
- NEW1, low. "On which side of its way a wave carries its spin": for this wave (bias a plain number, run tau_x sigma.p) the net spin across the way is nought on every face: P sigma P = 0. Its two parts carry it to opposite sides. What is locked is tau_z sigma, the wave's magnet: exactly -1 or +1. The one hand per face and the lack of turning back stand.
- NEW2, medium. The page asks the owner for a depth in the boundary as the word this step needs. The foam form (two kinds of cell, one step of the bias) needs no depth; there the weight comes from the imbalance of the kinds. The depth is needed only for the layer with two faces. The two proposals should be asked separately.
- NEW3, low. "Nothing is near nought" with four ports: by the note's own meaning (a hundredth of M, a tenth of the next rate) a wall of 0.1 radius gives 0.121/1.414 = 0.086, so the two still count as near nought. They are far from an electron's rate all the same.
