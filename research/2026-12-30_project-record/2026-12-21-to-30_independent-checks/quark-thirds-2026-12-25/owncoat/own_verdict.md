# Own verdict, written from the test note alone (before opening the result note, the saved scripts or outputs)

Physics translation used: diamond net, voxel = (load places) x (latch x seat) with the 120-degree notch = one of four anticommuting 4x4
matrices K^k (checked, 2e-16). H = -t T^+T - p P^+P - s K K on contacts, T_al = B_al K^k, P_al = B_al (simple) or B_al(-1)^N (mixed).
K^k = i b^k c. Then u = i b b are fixed signs (static Z2 gauge field) and T = i b^k psi, psi = B c.  One kind = spin-orbital (Yao-Lee type) model:
t = XY-coupled Kitaev term, p = plain XY spin exchange, s = bare Kitaev term.

- Q763 HOLDS, exact and an operator identity (algebra; could fail only if the notch or a sign rule were mis-set). Own matrices: 1024/1536 (one kind, 1 and 2 loads),
  4096 (1+1), 6144 (2+1), both rules, uneven settings incl. negative p and s: worst 2e-13, each level twice, all 32 patterns. BUT: with psi and c' genuine fermions
  the voxel's own turn is s K K = i s u c'c' (-1)^(N_a+N_b): it is NOT a free run of the bare twist; it flips sign on a voxel that holds a load. Without that sign the levels miss by 1 to 5 t.
  The map is not limited to trees: V+1 independent rings all free because the latch leaves one idle Majorana d per voxel (absorbs the parity constraint). That gives degeneracy 2^(V/2-1), "each twice" at V=4;
  on the endless net half a bit per voxel is left over (idle halves). Note does not say so in the test note.
  Coat = <B_a> = <psi_a c_a>: both factors carry the same ring (Z2) charge, so the product is gauge invariant; Elitzur does not forbid it. What breaks is the load-number U(1) (one kind) or O(2N) (mixed rule).
- Q764 HOLDS by averages: own Landau expansion gives p_c/t = 1/(8<1/|g|>-3F) = 0.170 (F=0.4498, <1/|g|>=0.9027); lowest state continuous; m = <i eta c'> = 0.09,0.138,0.247,0.339,0.477,0.737 at 0.19,0.20,0.225,0.25,0.30,0.50.
  at p=t/2: |m| = 0.737, m^2 = 0.544 of full. Unrestricted 16-voxel cell with random starts finds nothing lower. Could have failed (first order). It is an average, not a proof of order.
- Q765: numbers plausible: own exact 16-block: lowest pattern overall is the one with every four-ring turned (-1.0000 t/voxel at p=0; hexagons then carry half turns), W 0 (or 8.0 at p->0+) to 60.0;
  half-way 0.51 if the start is 0, 0.58 if the start is the p->0+ value. step per 0.05 max 5 per cent. Steepness limit 25 per cent could hardly fail on a closed block. Energy vs averages on the same block at p=t/2: 4.9 per cent
  (all turned), 4.8 per cent (rings at rest, best boundary); against the ENDLESS averages the all-turned block is 11-13 per cent off. "Half-way" says nothing about order: the block's own averages threshold is 0.40 (all-turned) or 0.29 (rest), not 0.17.
  size comparison 8 vs 16: W/V^2 falls 0.105->0.055 at p=0.2, 0.168->0.115 at 0.5, i.e. no sign of order below ~0.4 from these sizes.
- Q766 HOLDS (algebra + arithmetic): s_c/t = 1/(16 F <1/|g|> - 4F^2) = 0.176; ratio to p_c 1.035. Follows because s is an interaction (six halves), see Q763.
- Q767 thresholds HOLD: 1/(8J-(2N+1)F) = 0.170,0.201,0.246,0.315,0.440,0.73,2.1, N=8 negative. "One kind goes in, the others stay out" is symmetry: mixed rule is O(2N) symmetric in the load halves, order parameter one 2N-vector,
  so exactly one half pairs, 2N-1 stay massless. It is any mixture of kinds, not "one kind".
- Q768: thresholds HOLD: 1/(F^(2N-2)((2N-1)8J-(4N-1)F)) = 0.170,0.267,0.78,2.75. Second kind enters between p=0.5 and 0.6 for N=2 (own lowest state). In the simple rule <B> itself vanishes while only one kind is paired; ordered is B(-1)^(other).
- Q769 HOLDS, algebra; own voxel matrices with a second seat: difference 2e-11 with and without s.
- Q770 expected FAIL for the mixed rule: own 8-block half-way (start p->0+): 0.42, 0.31, 0.23 for 1,2,3 kinds: earlier, not later. Simple rule: ~0.42, ~0.57, ~0.6: factor about 1.45 (start p->0+) or 2.2 (start 0): depends on the definition.
  The measure is per-block short-range running in step (contact pairs dominate), symmetric in the kinds; it is not a coat threshold.
- Q771 HOLDS by averages: other kind E = t_eff|g|, zero at |g|=0; the two others 0.54 t at |g|=0 (p=0.35,N=2). First half is symmetry, cannot fail.
