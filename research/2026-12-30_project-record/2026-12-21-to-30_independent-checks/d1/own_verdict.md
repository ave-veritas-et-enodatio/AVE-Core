# Own verdict, written before opening saved scripts or RESULT
Code: own/net.py, t1.py, t2.py, t5.py, sym.py, more.py (outputs *.out).
Ambiguities: (a) "k to 0": the zero-cost gear state of a two-colourable net sits at a zone-corner point, not at Gamma, in the
primitive cell. I ran both the primitive cell and the doubled cell. Read strictly (primitive cell), srs variant R has NO gapless branch.
(b) M4 ties k_w=k_r=kappa k_t d^2; Overall speaks of any k>=0. I did the frozen sweep plus corners and 150 random stiffness sets per net.
(c) a branch with w ~ k^2 neither "travels" nor "sits at zero"; I count it as not travelling, and report it.

Centres free, k_n>0 (5 nets, 9 k_t/k_n, 3 kappa, 2 beta, 203 directions):
- T1 FAIL: 3 travelling branches in the generic case (all random sets too). srs with kappa=0: ONE (push-pull, v^2=0.184783 at beta .1). diamond kappa=0: 3-6. k_t=0: 1-3.
- T2: lower pair not exactly transverse except k_t=k_n (sc,bcc,fcc,dia); worst fractions 1e-3..1.
- T3 FAIL everywhere. Proof: relaxed energy is monotone in stiffness, and with k_n alone the [100] push-pull wave
  already has positive relaxed energy on all five nets (1/6 srs, 2/9 dia, 1 sc, 4/9 bcc, 1 fcc), so for any k_n>0, others >=0, a travelling branch with an along-k part exists.
- T4 passes only at k_t=k_n on sc,bcc,fcc (any kappa), dia (kappa>0): v_T^2 = 1/2,2/3,1,1/3 (k d^2/m), v_L^2 = 2 v_T^2. srs: never in the sweep.
- T5: |g| zero to round-off on dia, sc, bcc, fcc; srs non-zero (0.1186 [111] kappa .01; 0.0070 kappa 1; [100] ->0 as k^2, below about 2e-5).
- srs/dia corners (k_n=1,k_w=1,k_t=k_r=0) have exactly two travelling branches, but one is the push wave, T2 T3 fail.
M7 (k_n=-2/3 k_t): negative w^2 in most directions on every net; v_L not 0. FAIL.
Variant R: Gamma cell: no gapless branch except diamond. Doubled cell, kappa=0: srs exactly TWO, transverse, isotropic:
  exact D_eff = (k_t/(4 beta m)) (1/4)(k^2 - k k^T) d^2..., v^2 = k_t/(16 beta m) = k_t d^4/(16 I); sympy exact.
  T1 T2 T3 T4 pass; third branch w ~ k^2 (0.0884/sqrt(beta) [100], 0.0295 [111], 0 on [110]).
  T5 FAIL: g = sqrt2/8 = 0.1767767 on [100], 5 sqrt2/24 = 0.2946278 on [111], independent of beta.
  kappa>0: gapped, w0^2 = 6 kappa k_t/(beta m). dia: 2-3 branches anisotropic; sc 4-6 (2-3 per gear point x2), bcc 3; fcc gapped.
OVERALL: FAIL. (srs variant R also not way-out: T5 fails.) Nothing passes even with fixed centres.
