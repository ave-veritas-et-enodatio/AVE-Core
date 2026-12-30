# Own verdict, written from QUESTION.md alone (before the test note, scripts, outputs, results were opened)
Written Dec 26 2026, about 12:37 UTC.

## The trade in one voxel (lev.py, t1.py, t2.py, t4.py)
Reduction: a step carries the spin along unchanged (make A, B: everything inside a voxel is a turning-invariant number
or matrix), so a trade is a product of three overlap matrices (Racah algebra).
Make A, wall b lit, a and c dark, m times two other lines: both ways leave the SAME voxel state but for halves a and c
being swapped. So trade = <swap of halves a and c> in a state whose halves cancel: exact, no fit.
 - averaged over all lowest states: (m-1)/(2m+1) = -1, 0, 1/5, 2/7, 1/3 ... -> 1/2. Checked by exact numbers, m=0..4. Size of the moves does
   not depend on m or on the state (every step 1/2 -> 1/64).
 - state by state it runs from -1 to +1 for every m>=1 (already at m=1: two states, -1 and +1).
 - spins opposite (single state of two electrons): exactly minus the like-spin value. So a mean 0 at m=1 is "no preference", and
   (m-1)/(2m+1) is 3/4*(+1)+1/4*(-1) in the limit: the two halves met at the voxel are simply unrelated.
SUM RULE: 2n halves that cancel: S^2=0 -> mean over all pairs of the swap = (n-2)/(2n-1), whatever the ties (n=m+1). It says only
   the mean over ALL PAIRS OF HALVES of a voxel's state; for A that is the trade averaged over which two halves are the electrons'. It is no
   statement on one chosen pair, nor on B's trade (that is a product of overlaps, not a swap mean).
IMPORTANT: -1 in the empty voxel holds only if the wall b between the two electrons is LIT (they are the two ends of one line).
   With b dark and a lit the empty voxel gives +1 (geometric size; +0.8 against the mean size); with a,b,c all dark and one other line, or a,b,c all lit: +1/2.
   So even in an empty voxel "exclude" is a property of two ends of one and the same line.
Make B (14 ports of Kelvin's foam): lowest level unique for nearly all port sets (26 of 1001 four-sets twofold), hence the normalised trade of a
   single port choice is +1 or -1, nothing between (0.93 to 1.0 of the live cases); only the SHARE of each changes with the crowd.
   b lit: m=1 -0.114 weighted by size, -0.073 plain mean, 18 in 100 port choices have zero size; m=2 +0.115 (+0.140); m=3 +0.220 (+0.197).
   other starts +0.33..+0.50. Weighted (sum of overlaps / sum of sizes) is right for anything that enters an energy or an amplitude sum; plain mean over-counts rare/dead moves.
   Among sets of 10 halves a few have a lowest level with S=1, not 0 (1 of 251 looked at): "even lit -> cancels" is not guaranteed for B when crowded.
## Whole vacuum (o4.c, exact mapping)
Make A's loop state sum over closed lines of z^(lit/2) P|ties> has norm = integral over a unit 4-vector on each voxel of prod over walls (1+z n.n').
   Sampled without sign at z<=1. All weights equal (z=1): 38.4 in 100 walls lit. Swap mean over lit pairs +0.206 (independent walls: +0.200). At share .27: +0.094
   (.073); .164: -0.105 (-.194); .09: -.35. So loops change the crowd estimate by 0.01 to 0.02 at the shares in question, up to 0.1 when dilute. Zero crossing near 0.22-0.25.
   The 4-vectors order from z about 0.33, share about 3 to 5 in 100, smoothly: in this family ends are free from there on. 27 in 100 belongs to another table and is not the number here.
   Best member of the family for ring moves only: z about 1.2, share 0.44 (flat 0.38-0.5), ring energy kept 0.085 of bare (a bound from one side: at least 0.085).
   Small pieces exact: kept 0.165 (4 voxels), 0.149/0.145 (5, A/B), 0.137/0.125 (6, A/B), lit share .39/.38/.39 (A), .35 (B, 6).
## What it means
 - three long legs that meet at a voxel with no other lines: -1 at any length. That is one line with two ends, not a free vacuum.
 - make A: the turning at each voxel is a full local SU(2) symmetry, so each end carries, beside its spin, a hidden partner label (which way its
   half is tied into the net). Trade = +1 if the two hidden labels are alike-symmetric, -1 if they cancel. In a free vacuum both are to be had, so two like
   spins always have a state with a plus: Pauli's rule fails. For the loop state with two electrons and their two far partners the overlap of the two
   ways with each other, and of each with the clean end state, is +(size) pointwise, exact group integral: PLUS. No number between is a "statistic".
 - make B: the hidden label is frozen, so ends are plain Z2 ends of a net of ordinary parts; the network state N(x,y) has no string attached to its ends and is symmetric, so
   any vacuum of that form gives PLUS. What is not proved: that B's ring moves (with signs that differ from place to place) really choose such a vacuum.
 - A one-voxel number between -1 and +1 cannot by itself decide. What decides: do like spins have a sign-free wave.
## Price
Corner of 4 voxels with finite inside tie J (firm.py): ties across and inside are even at J/g about 2 to 3 (g = one ring move); crowd estimate J about 4 g
   (12 g*(1-0.085) against 2.6 J a voxel). In J: only through g, i.e. through the ring current of 92-99 kJ a voxel (withdrawn): g about 8 kJ, J about 34 kJ, about 37 units of 903 J. That number falls with the withdrawn one; the ratio J/g stays.
