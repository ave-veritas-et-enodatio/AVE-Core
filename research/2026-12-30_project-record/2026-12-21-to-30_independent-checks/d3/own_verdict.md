# Own verdict on derivation 3 (written before opening the saved scripts or the RESULT)
Code: own_net.py, own1.py, own2.py, own3.py, own5.py (all mine). Units d = 1, k_t = 1, I = 1.
Ambiguity A: M1 writes the energy as kappa|curl phi|^2/2 plus a separate fourth-order term. On the net both are parts of one slip
pattern, slip = B(curl phi + a(k) grad div phi). Without an offset the cross term vanishes (transverse x along-k). With a re-seated line it does not.
Ambiguity B: a re-seat of arbitrary size fails F3, so strictly the rule gives FAIL, not WAY-OUT ONLY; only an ADDED whole-period rule would give all five.
Ambiguity C: "C2" may be tested as defined (flux given by hand) or as realisable under M4 (no re-seat).

## Lattice (c)
24x24, rank 21, 3 states of self-stress, 3 zero modes (the alternating turns). Long waves at kd=1e-3: slip lies in those three to 1.4e-4..3.5e-4 (order kd); two waves
w^2=k^2/16. Slip=B S, B^T B = 0.5 I = kappa V. One re-seat s gives integral S dV = 8 sqrt2 d s (11.3137), parallel to s, same for every contact and direction.
eta(k) = (2 sum khat_i^4 - 1)^2/128 (fits 200 directions to 1e-9): 0.0078125 [100], 0.000868 [111], zero on four planes.

## C1
F1 FAIL (curl phi0 rhat = 0, S = 0). F2 FAIL (for S no field; for G=-2phi0 rhat/r^2 the energy ~1/r^4 but pair coefficient depends on direction:
0.00293 [100], 0.00165 [110], 0 [111], times 1/R). F3 FAIL (phi0 free; the direction wrap is whole but does not set the field). F4 pass (angles). F5 pass outside core for S (trivially).
## C2
F1 pass by definition only; under M4 (smooth single-valued phi) flux = 0: FAIL / object does not exist.
F2 pass for energy kappa|S|^2/2 alone: E(>R)=kappa Phi^2/8piR, pair kappa Phi1 Phi2/4piR, isotropic, likes repel.
   BUT in the actual net FAIL if all turns may relax: C(k) is invertible except on planes of k, so any finite set of re-seats relaxes to zero slip in an infinite net.
   One re-seat: E*L = 0.0693,0.0736,0.0759,0.0773,0.0783 for L=8..24 cells, so E->0 as 1/L; same for a 4-long string. The soft third branch
   takes up the field: phi_L k^2 -> -S_L/a(k) (own3.py), i.e. a hedgehog-like phi (~r^0) cancels the 1/r^2 field. Coulomb survives only if the third branch is held or on short times.
F3 FAIL (re-seat s continuous in rolling; Phi proportional to s).
F4 pass, true by construction (S made of angles). Mirror: phi axial, S polar, Phi unchanged (net changes hand). All turns reversed: Phi -> -Phi.
F5 no re-seat: FAIL (string flux costs energy ~ length). With re-seat: line costs nothing in the full relaxation (goes to 0 as 1/L).
(d) rolling: nothing fixes s. Marked points: configuration repeats after a full turn of a sphere (2 pi), natural whole period of slip pi d.
## Overall: FAIL under the frozen rule, no added law. The whole-period way out needs an added law and in addition needs the third branch stopped.
