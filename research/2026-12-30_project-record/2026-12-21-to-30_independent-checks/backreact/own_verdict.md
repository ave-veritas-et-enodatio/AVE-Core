# Own verdict, written before opening saved scripts, outputs or RESULT
Code: own.py, run_own.py, check_real.py, summ.py; outputs own_out.json, own_out2.json.
Net built from I4_132 8a textbook positions; six ten-rings per cell found by search; Coulomb gauge; second-order sums
checked by brute-force real-space sum on L=3 (agree to 1e-15).

Readings taken: inertia change by dm/m0=-r/(1+r) at each of the 3 shortest distinct block wave vectors, and also at k=0.02 (limit);
wave length = 2pi/|shortest image of q|; "longer than 10 d" read strictly (at L=10 the 12 waves at q=2pi/10 are EXACTLY 10 d long, edge case).
- V1 PASS 0.045702 turn at L=10 (limit 0.045704)
- V2 PASS 0.7605/0.7879/0.8042 alpha at L=6/8/10, linear fit 0.8699, (large-L limit 0.8688)
- V3 PASS omega/ck = 0.9549, 0.9745, 0.9836 (L=6 passes with only 0.5 point to spare)
- B1 PASS +0.2033 alpha*3t at L=10, same at every hop, because sent-and-returned term is zero identically at rest (transverse waves, uniform state)
- B2 PASS dm/m0 = 0.00154, 0.00174, 0.00227 (L=10); L=8 to 10 differ 0.6-1.2 per cent; limit 0.00156,0.00178,0.00234
- B3 PASS on allowed pairs (t=.005,.025,1/12 at U=1; only t=.005 at U=.25): ratio 47 or more. Decided by choice of U and t: 1/t vs U/2-3t. Equality is reachable by choice (U about 7).
- B4 FAIL as frozen: strict share L=10 0.093 (t=.005), 0.104 (t=.025), 0.120 (t=1/12). Counting the edge shell: 0.112, 0.123, 0.142.
  Fails at two of three hops strictly, all three inclusively. Large blocks (L=28-48): 0.11, 0.125, 0.15: fails at every hop.
- B5 PASS 9.3e15 or more electron weights at 5e-28 m; no real test (1/t at hbar c/d scale by construction)
- B6 PASS slope 1.27 alpha at L=10, = 1.19 x (4/3 still) with the block's still energy, limit 1.19; 1.09 x with 0.8688 alpha
Overall: B4 fails, so the joint verdict line is NOT available.
