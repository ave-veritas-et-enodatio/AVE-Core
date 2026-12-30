# Own verdicts, written before opening saved scripts/outputs/RESULT
Code: own.py, own2.py; logs own.log, own2.log. Net: maximal abelian cover of K4 (=srs), ten-rings enumerated in the infinite cover, wrapped on L^3 repeats (L=4,5,6 -> 256,500,864).
Controls: 384 rings, 10 rings/contact, overlaps 26/16/4/4, rank 126/248, costs 13.2623/13.2121/13.1899 kappa. OK. One-contact turn S=192.989 on 256 (frozen item says 193.5, block not stated).
- A2 PASS: least 13.262 (alone); with 1,2,3 neighbours 20.048, 23.477, 25.172 kappa. Near-trivial: cost zero needs e_r0+.. in range K; margin huge.
  A3 13.2623, r0 alone.
- B1 PASS, proven: integer elimination uses 126 (248) unit pivots with zero remainder, so torsion-free. Rank mod 2,3,5,7 = 126.
- C1 PASS: min cost k=8 6.2174 kappa, k=9 ~1e-13. k=9 half is by construction. k=0..8 real but margin wide.
- C2 PASS at all ten contacts (126 unit pivots). C3: S = 56.448..56.612, CLEAR. (Frozen guess 108 is off by ~2.)
- D1 PASS rank 117, torsion-free. D2 S=34.0349, hop 3.0454e-15 by formula (frozen quotes 3.0461e-15), AT THE BOUND, freed motions 126-117=9.
- E1 PASS min 10.9328 at rim (4 rings, share 5 with removed). E2 PASS (125).
- F1 PASS min 10.8727 (6 rings). F2 PASS (124).
- G1 PASS: 3.31557 both; next 13.339, 18.447, 21.009. I prove more: global minimum over ALL patterns up to whole turns (cell-charge bound: lambda_max=6). First half true by symmetry (declared).
- G2 PASS: max |P|/2=0.0820 turns; margin 0.418. Cannot fail: |P_rs|<=1/2 for r!=s of any projector, here <=1/3; so max 1/6 turn.
- G3 E=3.3156,3.3030,3.2975; S=6.6215,6.7694,6.8497; OVER.
- G4 k=0..9: S 6.62..56.61; k=8 max 25.199, k=9 min 56.448: NO member of 5120 lies in the 29.674-38.885 band (frozen expectation says some would).
- I1 S=6.6215 (same matrix element as G3, identity).
- S1: depends on reading. G gives two degenerate states, different, slip of r0 alone, exponent only alpha. But f=1/2 is itself a value put in by hand; it is symmetric value (a->-a maps f to -f = f mod 1 only at 0,1/2). FOUND IN FORM only if that counts as "by a symmetry". Detuning eps in f splits states by 26.52 kappa eps = 51 hbar c/d eps.
S formula derived by hand (Gaussian overlap = Agmon distance through the midpoint) and checked numerically on a double parabola (own2.log).
