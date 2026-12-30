# Challenge of D1, D2, C1, C2 (key cluster)
D1/C1 UPHELD. r1.py (40 digits): E0 = 0.2795084971874675 at both cuts; minus printed 0.2795085 = -2.813e-9 (allowed 1e-9);
minus formula -6e-15. Frozen section 4: "Each is decided as written"; Numbers needs R1. So the rule returns NOT ALL STAND.
Best defence: frozen section 3 gives the formula beside the figure, and RESULT discloses the miss in title, 0, 1, 5. That bears on
severity (wording/bookkeeping), not on the finding. RESULT title counts one failed test plus one "miswritten figure".
D2/C2 UPHELD. The one-angle RESULT gives J=U/6 only as an estimate; the cluster RESULT drops "mean-field" in the sentence at issue.
I tested the direction with my own Monte Carlo (mc.c: rotors U n^2/2 - J cos on the srs net, field at rest, beta=2L, Wolff):
mc1.out, mc2.out. Binder ratio at J/U=1/6 is about 2 (disordered) for L=3,4,6; curves for L=4,6,8 cross near J/U 0.235-0.24
(dt 0.125; dt 0.25 similar). So the bulk edge is about 0.24, not 0.167, and 1 to 2 over it is about 4 to 8, not 6 to 12.
Rough estimate: small sizes, one seed, no extrapolation. Check: J=0 gives m2 0.00190 against 0.00195 by hand.
The qualitative conclusion (ring needs several times the bulk coupling) survives: R is only 0.099 at J/U=1/2.
