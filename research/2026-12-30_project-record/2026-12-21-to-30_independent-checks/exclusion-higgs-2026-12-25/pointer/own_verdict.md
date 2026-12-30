# Own verdict from the test note alone (written before opening saved scripts, outputs, result note)
Written after own code in WORK/own (alg.py, model.py, opt.py, pair.py, q481.py, gen.py, gopt.py, jw.py, place.py, q486.py, q487.py). I had seen the file NAME of the
research result note (it carries a title) while listing a folder; nothing else.

Translation: voxel = 4 orbitals (tau x sigma), fermionic on site, commuting between sites; pointer = 4-dim site variable; click W_a = signed permutation
(3-cycle about port a, -1 on port a), used n even->odd, W_a^T odd->even. W_a^T W_b + W_b^T W_a = 2 delta_ab (4 Clifford generators on 4+4 states);
commutant 4-dim = one spin-1/2 factor S' of SO(4)=SU2xSU2/Z2 untouched; seat factor S carries the 9CG notch. So the pointer model = 9CH model x a free spin-1/2 per voxel.
SAME HAMILTONIAN; the half unit is re-expressed (1/2 x 1/2 = 0+1), not removed; four signs are put in instead. W covariant under all 12 turns with NO sign (err 0);
under a mirror W_a -> W_a^T (handed).

Q479 HOLDS. Pair 1..7 charges: all levels equal exclusion over 4 of 8 patterns, x4, <= 2e-13. Half with sign product -1 for odd, +1 for even count (mirror voxels); the other half if both turn the same way round.
   Closed block of 4: 1 charge all 4096 levels 2e-13 (x16), lowest of 2: -16, of 3: -21.55633808. Could it fail: only by a slip (algebra).
Q480 HOLDS. star 10 charges: click -44.184169; third alone -43.430244; minus alone -43.430244; none -43.430244. minus alone cannot fail (sign gauge on a tree); third alone could.
Q481 HOLDS: U_{a,i}=L_a R_i is a signed permutation once the still way is counted with the other sign at one parity; hard-core charges without on-site sign; pair 1..7 same levels x4, 1e-13. Algebra.
Q482 HOLDS so far (alike, 6 of 12 own starts done: -44.184152..-44.184168, none lower). Family = U(2)xU(1)xU(1) per count.
Q483 HOLDS (free, 10 own starts: all within 3e-7 above, none lower).  The optimum obeys W_b(n+1)W_a(n) = -W_a(n+1)W_b(n) to 1e-3; W_a^+W_b+h.c. need not vanish (free phase per contact).
   BUT: other counts go lower than exclusion: 5 charges -0.0187 (alike) / -0.0769 (free); 9 charges -0.0668 (free). 4: equal.
   BUT: if the move may depend also on the PLACE taken on the middle voxel (as Q481 itself needs) the best is NOT exclusion: -44.643895, 0.460 below, from random starts, without any pointer (phases only).
   Tree of 5 with two joined middle voxels (3 and 2 contacts), 10 charges: best found 3e-4 above exclusion, none below; 5 charges 0.026 below.
Q484 HOLDS so far: three ways of one whole unit, alike: best -43.8999, 0.284 above (3 starts).
Q485 FIRST HALF FAILS: pair, 4 charges, ports alike: -21.43749 against -21.16601 for exclusion with best signs (0.2715 LOWER), checked by dense diagonalization; free likewise. 3 and 5 charges: 1.94 lower.
   SECOND HALF: none lower found with own d=1, d=2 searches with every voxel free (-42.33202 each), so likely holds, but the closed block cannot tell exclusion from NO pointer:
   it is a ring of four voxels, so by Jordan-Wigner a sign that depends on one voxel's own count reproduces exclusion exactly (d=1: -42.33202098, both halves of patterns). Same on the pair (-21.16601 without pointer).
   This touches 9CH/9CI: levels of the closed block of 4 say nothing on exclusion as such.
Q486 HOLDS: mirror pair, 20 degrees: opposite (singlet) -21.16601, next alike -21.04206, 0.124 gap; same way round: lowest has S'.S' = +0.24 (alike). Singlet part is exact by symmetry (total S' conserved kills the turn).
Q487: projective classes (even,odd counts) of the seat: (1/2,1/2),(1/2,0),(0,1/2): three kinds; as actions modulo even port signs I count FOUR (two of kind (1/2,1/2)). Charge with 1/2: only (0,1/2) makes all whole. Charge without: none.
   With the pointer's other half added (64 states): charge 1/2: two ways whole; charge without: one. T^2 = (-1)^n from the charges against a constant for the voxel: never all +1. Bookkeeping of one and the same H.
   In the ways that make the voxel whole the POINTER is no longer whole at every count (it carries 1/2 at odd counts): so "pointer has whole units only" and "all states of voxel whole" are not true together.
   H itself is time-reversal symmetric (W real, T_c invariant under i sigma_y K) with T^2=(-1)^n.
Exchange: all 24 ordered port triples, start shut or open: six crossings give -1 x identity, same hops by one charge alone +1 (Levin-Wen order test). Handled below for "every choice of ports".
Hurwitz-Radon: real n positions serve n ports only n=1,2,4,8; for COMPLEX moves two positions serve four ports (1, i sigma) - that IS the half unit. So "as many ports as positions" needs "all moves real".
