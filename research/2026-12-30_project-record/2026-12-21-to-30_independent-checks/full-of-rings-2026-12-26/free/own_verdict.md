# Own verdict, written before the test note, scripts, outputs and result note were opened

Read so far: QUESTION.md and te_common.py only. Own code in own/.

**Main answer.** Yes, conditionally. An end of an odd/even line on Kelvin's foam runs free as soon as K > 0.254 e
(K = hold a seam, e = cost of a lit wall, same e everywhere). The change is a strong jump. It needs a filling (pairs of ends in step)
that makes the lines odd/even at all; contacts alone do not do it (one fine-tuned case aside, and that only if no voxel carries more
than two lit walls). Nobody "pays": the liquid is the lowest state of that hardware. But that hardware's lowest state is some +4.7 kJ a voxel
above a vacuum without the strands when field energies are counted from nought.

**(a) The change.** Sampling at rest, Kelvin boxes of 54 and 128 voxels, checked against a full table of one corner; both branches followed:
- dark side E/voxel = -4K^2 - 6.444K^4 (own sums, closed corners give -4 of the 6.444), liquid side -12K+3.5-0.17708/K-4.77e-4/K^3 (e=1).
- branches cross at K = 0.254 +- 0.002 (two sums of second order: 0.2558; both to fourth order 0.2556).
- jump: lit share 0.043 -> 0.265, ring move 0.19 -> 0.70. Both sides overshoot (dark lives to 0.30, liquid down to 0.245).
- leash (two held ends 0..4 steps): 0.91 e a step at K=.15, 0.74 e at K=.24; at K=.26, .27, .30 nought within 0.06 e a step. Gone at once.
- with the foam's own walls (h/A, squares three times the six-sided) the change is at K = 0.40 e(six-sided) = 0.21 of the mean e.
- three foams of 16 without order: change at 0.7-0.8 of the common factor against 1.06 for Kelvin (they go liquid more easily; strong hysteresis).

**(b) Strength.** 1/alpha=35.5: g^2=0.354. Wrong ring: (2/g^2)(s/T)*3.5 ; K = 3.5 (s/T)/g^2 = 9.13 hbar c/d = 8.2 kJ. Lit wall:
(g^2/2)(h/A)*15/8 = 0.817 (six-sided) and 2.45 (square) hbar c/d = 0.74 and 2.2 kJ. K/e = 11.2 and 3.7. Margin over the change 28 on Kelvin with own
walls (24 with mean e and 0.254; 15 if every wall were a square one). Goes as (1/alpha)^2. Adding the turning of two halves (about 0.75-1 hbar c/d a lit wall)
lowers it to roughly 15-18. Softness of the ring (zero-point) some 15-20 %. I find no honest single change that gets it under about 5, except a weak filling:
then the wrong ring is not local, "K" is not the hold of a seam, and the table with two states a wall is not the right table at the voxel.
- Filling: has to be of the order of the voxel's own level (pair-hopping a wall >~ cost of a line) for odd/even to count at one voxel.
  Weak filling (0.05 hop a wall): new photon's mass ~0.3 hbar c/d, odd/even counts only beyond some 3-4 voxels. Still no leash for a U(1)-like line.
- No filling: whole-number U(1) lines at this coupling are in the Coulomb phase: no leash, but a new long-range force. SU(4) lines without filling: leash
  at the length where that push grows strong (order 1e-20 m). So "whole numbers leave a leash" is true for SU(4), false for U(1).

**(c) Ledger a voxel** (Kelvin, own walls): field never below nought: dark 12K = 99 kJ, liquid +4.7 kJ. With -K R: dark 0, liquid -94 kJ. Same difference, physical
(two states of one hardware). The sign of the total is a choice of zero. Against no such lines: +4.7 kJ (positive), and it is a zero-point energy. Against bare lines
(K=0): dark is lowest, 0; liquid is an extra 3.5 e. "In, out, stored less" is a statement about a difference, not a payer; a lowest state needs none.

**(d) Contacts alone.** Rings/rows with two lit walls a voxel: row -1.4038 J (known -1.4015), triangle -1.4574, ring of four untwisted -1.5000, longer between. So rings come at J=0.667 U
and the row still costs 0.064 U a voxel there; in units of J the gap is 0.096 J at every J beyond. Gap closes at g=1/3 exactly (all bonds at their floor -2/3, twist or not).
- BUT voxels may have 4..14 lit walls. With arrows of one unit (product state = upper bound) 12 lit walls a voxel give -4.667 J a voxel: lines come at J <= 0.214 U, far before rings.
  Leash in that vacuum ~0.5 J a step. At g=1/3 the octahedron (4 lit at each voxel) gives -0.843 J a voxel, below -2/3: g=1/3 is then not leash-free by the ring argument.
- Storing contacts: H = 1/2 L M^-1 L > 0 always, dark = 0: row costs >= U/(1+4r) a voxel; r=15: 0.0275 U = 25 J. Never free. Theorem.
- More than one unit a voxel, plain contact: positive for J < U/|lowest eigenvalue|: row U/2, foam with 12 lit U/9.33 = 97 J; beyond it no floor at all (units run away).
**(e) Ends' own pairs:** third order K_e = 4 (sum cos) t/28^2 = 0.0076 t = 1.5 J a seam. It would free a row only if a lit wall cost below ~6 J. Against 740 J or 903 J: no.

(Own mistake on the way: a sparse-table bug gave rings below the floor at g=1/3; found by the floor, fixed, numbers above are after the fix.)
