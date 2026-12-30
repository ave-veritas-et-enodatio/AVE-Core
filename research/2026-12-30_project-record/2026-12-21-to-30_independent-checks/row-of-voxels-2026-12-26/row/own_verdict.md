# Own verdict, written before opening any note, script or output (only QUESTION.md and te_common/fn_common read)

Time stamp: see file date. Code: WORK/own/ (rows.py = two-site DMRG with own MPO; scan.py, moving.py, tree.py, cross.py, dense.py, mixed.py, tail.py, second.py).

## Main question
"Does a row of voxels along a second-kind line, one whole unit on each, leave half a unit loose at its end that goes along with the end, on a foam?"

YES for a single row, under FIVE conditions, all needed:
1. SIGN. The contact L1.T L2 must stand in the energy with a PLUS sign. If "resists sliding" is read as "sliding costs energy", E=+J/2 |slip|^2, one gets E = const - J L1.T L2, the opposite sign: in the turned frames a magnet with all units parallel, moment N units, no gap, no half unit. The plus sign follows only if the contact adds inertia to the slip (then slipping states are LOWER). A text that says only "resists" has not fixed it.
2. EVENNESS. With twist as firm as slide and rolling free, all bends and turns drop out exactly (T is a proper rotation, an open row is the plain spin-one chain with uneven strengths). Then half a unit sits at the end: rows of 40 through foams, 8 of 8, moment 96-100 % on the far half, backward film twice = -1.
   Flat walls: no. Twist/slide on a row is only 0.28 (Kelvin's 8 larger walls), 0.08 (6 smaller), 0.37 (no order, area weighted). Result on bent random rows: the moment is smeared over the row (33-83 % in the right half, sign -1 in 6 of 8 but with a second value 0.24-0.52 of the first, i.e. not settled at 40 voxels). A straight flat row is clean the other way (sign +1 in 6 of 6, half unit stays at the cap).
   Interpolating linearly in both (e=0 flat, 1 even): e=0.3: 5-6 of 8; e>=0.5: 8 of 8 (>=83 %). So the threshold is somewhere at e = 0.3 to 0.5, depending on the row.
   Cause: the weak twist. Full twist + flat rolling: 6 of 6 good. Rolling made free, twist flat: as bad as flat. Bends HELP (straight flat rows are worse). The on-voxel squares of the contact (L.n)^2 matter: they come with every uneven contact and drive the row to the large-D side; a calculation that leaves them out answers an easier question.
3. NO WALL ANYWHERE NEAR NOUGHT. The kind stays, but the gap of a long row is about 1.1 x its weakest contact. On rows drawn by area the weakest 1 % of walls has 0.20 of the mean, 0.1 % has 0.06. So a long row has no gap of its own; near a weak wall sits a further pair of half units.
4. ONE UNIT EXACTLY, held by hand. For a rotor the contact L1.T L2 keeps every L; so the lowest pattern can be computed. Rows of ones are never the lowest for any contact strength: below 0.63 U everything goes to nought, above to two (or more). At 0.7135 U (row of ones pays for itself) an all-two row lies 3 - 3.397 = -0.40 U a voxel below. To save the ones a voxel's second unit must cost E(2) > 3.40 U (rotor: 3 U), three etc. likewise, AND nought must be forbidden on a line voxel (an empty row ties exactly with a free row).
5. LINES MUST BE FEW. See (e).

## Scales (c)
J = 903/1.4015 = 644 J. Gap 0.4105 J = 264 J. Light's speed needs p = 903/(14/3) = 193.6 J on each of 14 walls. Sum over walls 2710 J, ten times the gap: the row is NOT in its lowest state while the end moves.
Hand-over from lowest row to lowest row: amplitude 0.53 (weight 0.28), purely one kind (plain in the lab-read frame) for even contacts. So 72 % of every step's strength leads to excited rows.
Units in full on a bent way of 9 voxels: share in lowest rows 0.98 at t=0.3 J, 0.89 at 1.09 J, 0.79 at 2.1 J; energy gained by the step up to 1.5 times what the lowest rows alone give. On a tree with Kelvin's 14 directions, 3 voxels deep: 0.91 at 194 J.
What survives: all levels stay twofold, the half unit goes with the end (it must as long as the row far behind is gapped and in its lowest state; a stretch of arrows not yet relaxed costs 903 J a voxel, so the end drags at most a few). What does not: every number that uses lowest-row overlaps for the step and the pair (factor up to about 2 in amplitude).

## Lines cost nothing (e)
In a vacuum full of lines, seven on each voxel, there is no row. One unit where two rows cross: exact lowest level is THREEFOLD (a loose whole unit; Lieb and Mattis: k arms leave |k/2 - 1| units): 1 arm 1/2, 2 arms 0, 3 arms 1/2, 4 arms 1, 5 arms 3/2 (all computed). So a crossing is not quiet and an end on five or seven lines has 3/2 or 5/2.
Five voxels all touching, even contacts with real directions, all 64 closed patterns: the more lines the lower, all ten lines at -2761 J against 0 for none. With J set so that a lone row is free, crossings make lines strongly negative in cost: the vacuum fills up, as a magnet-like net of whole units. The row picture and the free-running line exclude each other unless a crossing is given other rules.

## Ledger (f)
903 J a voxel, 644 J a wall: right. Ring of three round a seam: the three half turns multiply to a half turn; exact lowest -1.4574 J a wall: 3*903 - 3*1.4574*644.3 = -108 J. (Hand-made L1.L2: +776 J.) So "long row free" and "ring of three free" exclude each other: right for the even contact.
Is "exactly nought" needed? No: an inequality. A line runs free while its cost a wall is below about 4 times the strength of the seam flips (second-order estimate on Kelvin's net), and on Kelvin's net the same with negative cost (all-lines pattern is a mirror). A range, not a tuned point.
"Nobody pays" holds only for the lowest level of a lone long even row; it is the contact that pays, i.e. an assumed 644 J contact; and the numbers rest on inertia = hbar d/c.

## Not known from the question
Whether the squares were included, which sign, what "evenness" means in the notes, how steps/pairs were computed.
