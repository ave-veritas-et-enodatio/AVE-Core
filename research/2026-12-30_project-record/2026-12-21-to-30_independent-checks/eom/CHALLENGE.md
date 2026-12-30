# Challenge of D1, C1, C2 (eom)

## D1 / C1: upheld
- Note section 7 says "the same theory, with charge e in place of 2e". H3 contains kappa/2 (Phi - 2 pi j)^2 (sections 3, 4).
- Ring energy at Phi = 2 pi + 1: 0.5 for H3, 26.5 for an ordinary inductor (units of kappa, ring.py). With div B = 0 a cell cannot hold M; in H3 it can (ring.py example, M = 1).
- Attempts to refute: (a) "its own light" could mean layer 2's compact light. Section 4 does say compact electrodynamics two sentences later, but the section 7 row carries no such qualifier. (b) Bench loops do have a whole number (fluxoid) and phase slips. That comes from the junction phases, already in cos b, and does not make the inductor term periodic. So it does not rescue "same".
- Narrowings: section 4 itself does not use the words "same theory"; its paragraph discloses compactness. "Agree below half a turn" is a classical statement (this checker, by reasoning).

## C2: partly upheld
- Own net and Green function (coul.py, grids 48 and 96, box constant and background removed). G(0) = 0.782197, as the auditor.
- Auditor's [111] ratios reproduce: 0.800, 0.954, 0.981. But that is the source sphere's own threefold axis, the worst of the directions sampled. The other three <111> axes give 1.113, 1.055, 1.020.
- Mean over all spheres in a shell of potential/Coulomb: 1.0005 at 4-6 d, 0.9999 at 6-8 d (range 0.972-1.047, 0.986-1.015). The departure is direction-dependent, either sign, not a general shortfall.
- Auditor's label error: rows "along [011]" use primitive integers (0,1,1), which are cartesian [100].
- The qualifier is still missing from the note's row: the law is exact only at long range.
