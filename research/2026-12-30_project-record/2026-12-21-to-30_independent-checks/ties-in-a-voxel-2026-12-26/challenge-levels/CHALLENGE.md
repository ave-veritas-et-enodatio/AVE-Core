# Challenge of the levels check of section 9CV. Own third code: net.py and the scripts beside it. Nothing stepped in time; no engine.

## Rerun with own code
- q1863.py, levels read by the z part of the spin so that no copy can hide. "One and three": make A 59 of 60 on five voxels (+: 30 of 30, -: 29 of 30) and 8 of 8 on six; B 17 of 60 (13 + 4) and 8 of 16 (7 + 1). C 57 of 60 and 6 of 16, both as saved. Saved for A: 0 of 60 and 4 of 8. One saved gap of A on six voxels is wrong as well (draw 1, minus: 0.0996, true 0.0380).
- crowd_own.py same: the notes' own draws of Q1866. B 7, 8, 4 of 20, no spin differs. A 10 of 10; lowest levels equal those of the empty piece to 1.3e-13.
- crowdB4.txt, fresh ports each draw, steps +10, 200 draws, both conditions met: 200, 8, 80, 7, 64, 13, 56, 18 for 0 to 7 more lit walls a voxel.
- parity_own.txt, like_own.txt, A with odd numbers of standing lit walls: spin 0 lowest 140 of 140, spin 1 with the minus 136 of 140 at +10, gap 3 to 4 times smaller. BUT the like-spin level does not fall with the minus: 0 of 270 at steps 0.3 to 3, 38 of 90 at 10 (empty piece: 117 of 120). By the checker's second measure that is no excluding.
- steps_own.txt: with steps nought, spin 0 is lowest always: a contact effect. Spin 1 with the minus in all draws from 2 ring moves on (4 and 5 voxels). At +0.3 the like-spin level already falls with the minus (40 of 40 and 20 of 20), so weak positive steps do say something.
- yard_own.txt: bare ends that exclude pass the yardstick 30 of 30 and 8 of 8 at +10, 24 of 30 and 6 of 8 at -10. At -0.3 to -3 they have spin 0 lowest in only 10 of 30 and 2 of 8.

## New: three and four electrons (many_own.txt, many2_own.txt, k6.py)
Things that exclude become things that share when a minus is put in for each trade. With positive steps all spins alike must then lie lowest (all entries of one sign; control on bare lines 12 of 12). For two electrons A and B do so. For three and four electrons they never do: 0 of 110 runs (53 of them with four electrons), B on 4, 5, 6 voxels, A on 4 and 5 (and on five voxels that all meet each other), steps 3 to 300, the miss growing with the steps, so no contact effect. The pieces with four electrons have no standing lit wall. So the excluding order of A and B is a matter of two electrons. This is the hidden label of the note's section 4, or its three-wall identity, seen in levels.

## New: the one-voxel average (trade_state.txt)
Make A, random single states of the voxel's level: the trade is S^2-1 of the others for each wall b, all moves have one size, and the mean over the walls b is 0, 1/5, 2/7 for EVERY state. By hand: sum over b of (S_tot-S_b)^2 needs only S_tot = 1/2. So no assumption about filling the states alike is needed for the mean; only the spread from wall to wall hangs on the state.
Make B (pairs_B.txt): the mean of the real trade over the six pairs is not fixed (-0.53 to +0.37), so "whatever the ties" holds for the plain exchange in one voxel state, not for the table's trade. None of 233 voxels had all six pairs minus.

## The author's own points
- AU-2: X_p X_r^+ = -H_p H_r^+ for all pairs means XX^+ + HH^+ is block diagonal with rank 4 at most, so 4 walls at most, for any 2 by 2 tables. Search: 4 walls 6e-13, 5 walls miss by 0.38.
- AU-3: rings that read, steps that do not (ring_reads.txt): on 4 and 5 voxels no excluding order at steps 10 (0 of 24). Not a proof.
- AU-4: sum of real parts = half the squares, plus in 4000 of 4000.
- AU-5: density.txt, make A, voxels that all meet: trade -0.27 and -0.15 with the true weights, -0.25 and -0.12 at random.
- AU-6: B, every choice alike: -0.068, +0.107, +0.186 against -0.107, +0.122, +0.215 by size; single choices run from -1 to +1.
- AU-7: a conference matrix of order 14 gives 14 moves on 8 states with trade 2/13 - 1 = -0.846 for every pair of walls.
