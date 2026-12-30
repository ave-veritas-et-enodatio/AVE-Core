# Independent audit of derivation 3 (far field of a winding)

**Verdict: the FAIL holds.** I reached the same outcome, including the cancellation of the centre-of-twist field, with my own code before opening the saved scripts or the RESULT. The discrepancies are small and none changes the outcome.

## What I ran (all in /home/user/audit/run2/d3)
Before step 3: own_net.py (srs net from Wyckoff 8a, own contact operator), own1.py (rank, self-stress, strain map, re-seat moment, eta), own2.py and own5.py (energy of re-seated contacts in blocks), own3.py (hedgehog, Coulomb integrals, screening). Verdicts: own_verdict.md.
After reading the saved work: own6.py, own7.py, own8.py (tests of the "exact" statements). Outputs: ownN_out.txt.
Rerun: rerun/d3.py and rerun/d3b.py, unmodified. Output is byte-identical to the saved files (md5 equal). The scripts printed in the RESULT appendix are the saved ones. All six frozen test texts are quoted verbatim. Prereg commit e5b4f7b8 (21:39) precedes result commit 085df3c9 (21:59).

## Verified directly
- Rank 21 of 24, 3 zero-cost turns, 3 self-stress states = uniform S; B^T B = 0.5; one re-seat has moment 8 sqrt2 d p for all contacts and directions; a row gives flux 4p.
- eta = (2 sum n^4 - 1)^2/128 in 200 directions to 1e-9 (the RESULT checked ten).
- C1: curl = 0; G = -2 phi0 rhat/r^2; pair energy factor 3/64, 27/1024, 0.
- C2 on paper: kappa Phi^2/8 pi R and kappa Phi1 Phi2/4 pi R.
- The cancellation: with offset only, a turn exists with zero slip at generic k; phi_L k^2 tends to -S_L/a.
- Exactness of "no locked-in state except zero and four planes": |det C(k)| = 2^-22 times the product over the four body diagonals n of |sin(k.n a/2)|, for 500 random k across the zone, constant to 12 digits. This is stronger than the RESULT's 200 random k. (Numerical identity, not a symbolic proof.)
- Energy left: my values equal the saved ones at L = 8, 12, 16, 24. The limit E L -> 1/12: a plane average gives 0.08334, so the RESULT's extrapolated k_t p^2/12L is right.
- Line stresses, which the RESULT only inferred: at L = 16, 91% of the energy lies within 3 d of the body diagonals through the contact, a region with 8.6% of the contacts.

## Rests on rerun or reading only
The printed whole-turn sizes (4.44, 5.44, 3.86); the saved a(k) sign table (I have the sign from own3.py in three directions); the corpus quotations (read at the pinned commit, not evaluated); literature statements from memory were not checked. That a cube or an off-centre sphere sees a different hedgehog flux I only argued on paper.

## Were the PASSes real tests?
- F4 holds by construction: anything built from angles at rest is even under velocity reversal. The RESULT says so.
- F5 for C1 is close to trivial, since the field is smooth outside the core.
- F2/F1 for C2 "on paper" follow from choosing the energy kappa|S|^2/2. The RESULT says this is not the medium.
- The lattice step (c) could have failed (count, isotropy, kappa from statics). Real test.

## Discrepancies
- D1 (low): "one full turn of one gear leaves no field", tested on three axes to 2e-15, is an identity. The slip of any turn is C theta, in the range of C, and self-stress is defined as orthogonal to that range. The statement is true but could not have failed; the RESULT presents it as a found cancellation.
- D2 (low): F5 for C2 gets "not as stated in this medium", not a clean pass or fail, and no F5 verdict is given for C2 without re-seating.
- D3 (low): section 0 says two hedgehogs do not interact "at all" along a body diagonal. That is the leading 1/R term only, as section 3 says.

## Fairness notes
The self-check that was loosened (1e-9 to 1e-6) is disclosed and touches no frozen quantity. The decisive cancellation was not in the frozen method; this is disclosed, and it reverses the author's own expectation E3. The frozen overall rule gives FAIL either way: without it, C2 would still fail F3.

## Limits
Statics and linear response only: "relaxes to nothing" is the least-energy state in a loss-free model, not a computed history (the RESULT says this too).
