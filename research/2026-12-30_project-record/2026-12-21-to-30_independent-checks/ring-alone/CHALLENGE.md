# Challenge of D1 and C1 (ring-alone)
Code: ch1.py/ch1.log (auditor's net, SVD route), ch2.py/ch2.log (saved br_dress.py builder, fresh random sets, seed 77),
own6r.log (auditor's own6 rerun, unchanged apart from the import name). br_dress.py was copied, not edited.

Attempts to refute, all failed on the numbers:
- Auditor's 40-dead set: S=35.3671, 0.50443 kappa per state, path margin 0.4489, whole table torsion-free. Same by SVD.
- Distinctness: slip cost 2.018 kappa > 0, so the slip is not in the range of K' and cannot be a whole-turn pattern.
- Second half of G1 (not run by the auditor): up to 3 live neighbours, or any 2 rings, slipped: nothing below 0.50443 kappa.
  Exact ties exist. They are free slips, or a neighbour whose slip equals that of r0 up to whole turns; torsion-free, so
  no third state.
- A faster whole-turn image: 400 random-start descents find none below 35.367 for this set.
- The 42.3 set (not saved by the auditor) reproduces from seed 0: S=42.312, 0.548 kappa, 40 dead. But another image of the
  same slip has S=37.60, so 42.3 overstates that member's leak exponent. Still above 34.28.
- Saved builder, 60 fresh chains, 2,687 gripped members: 341 in band, 34 at S>=34.2794; fewest dead 26 (band), 33 (>=34.28).
  Energy at S>=34.28: 0.79 to 1.76 hbar c/d.

Reading of the note: the figures 25 and "next step" are correct for the frozen family (k of nine rings through one contact);
section 0 point 3 and G4 state that scope. The section 5 sentence drops it and speaks of loosening the grip in general.
So the defect is one of scope in one interpretive sentence. No frozen line, table or S1 outcome changes. I would call it
low to medium. D1 and C1 are the same defect and should be counted once.
