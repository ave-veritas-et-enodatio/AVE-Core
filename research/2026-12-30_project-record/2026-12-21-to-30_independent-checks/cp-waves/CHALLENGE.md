# Challenge of the auditor's findings on "One number per contact: the waves" (cp-waves)

Second, independent checker. Aim: refute D1 and C1 if they can be refuted. Result: neither could be refuted. Both stand.
All work is in this folder. Nothing outside it was created or changed (checked with a file-time search after the runs).
The repository engine, solvers and tests were not run; only the two static builders were called through a copy of the saved loader.

## What the two findings say

D1 and C1 are one point seen twice. The result note's one-screen summary (item 2) and its table in section 3.5 say the medium
has no handedness and that the bound on the grain therefore relaxes from about 1e-50 m to about 5e-28 m. The note's own
sections 3.4 and 7 say this was shown for the nearest-term energy only and not tested beyond it. The auditor added a term of
the kind the frozen model M3 says it left out (a coupling between two different rings) and reports that handedness returns at
first order: g/eps = 4.246, 4.245, 1.414 for rings sharing 1, 2, 3 contacts, and 0 for rings sharing 5.

## Ways I tried to break it

1. **Misquote?** Read the result note. Lines 34-38 (item 2) and 214-217 (table) are as quoted and carry no caveat. The caveat
   is at lines 196-198 (section 3.4), 414 and 425-426 (section 7). Item 5 of the one-screen summary ("What it rests on") lists
   two assumptions, M2 and P, and not the truncation of the energy. The quote is fair.

2. **Is the added term a legitimate member of what M3 left out?** Frozen M3: "Left out, and said: terms that couple two
   different rings or two different contacts, and all higher powers." The auditor's term is eps * sigma * Phi_r * Phi_r' for
   two rings sharing exactly n contacts. It is built from ring sums, so M2 holds. The sign sigma is fixed by whether the two
   rings run the same way along the shared contacts, so the product does not depend on how either ring is written down. The
   rule is purely combinatorial, so every symmetry of the net carries the term into itself. I checked on the corpus's own
   4-cube table that no pair of rings has mixed sense on its shared contacts (0 of 768 x 767) and that every ring has 26, 16,
   4, 4 partners sharing 1, 2, 3, 5 contacts. Legitimate.

3. **A bug in the auditor's net or wave-vector matrices?** I used none of the auditor's code. Three separate constructions:

   - `chal_block.py`: real space, the corpus's whole-number table D2 only, no wave-vector phases. Overlap S = D2^T D2,
     coupling A_n = sign(S) where |S| = n, energy matrix D2 (1 + eps A_n) D2^T on the 768 contacts. With eps = 0.01 the lowest
     level of the frozen spectrum (12-fold: six wave vectors, two waves each) splits into 6 + 6 for n = 1, 2, 3
     (8.4275 / 8.7949, 8.4978 / 8.8652, 9.0094 / 9.1318) and stays 12-fold for n = 5 (9.2100). 12 distinct nonzero levels
     become 24 for n = 1, 2, 3 and stay 12 for n = 5. Both hands of the net.
   - `chal_bloch.py`: the note author's own repeating-cell builder (saved `cp_bloch.py`, copied here) for contacts-to-rings,
     and my own construction of A_n(k). Its 768 values at the block's wave vectors agree with the real-space block to
     1.7e-13 for the frozen energy and for all eight coupled cases, for both hands.
   - `chal_loops.py`: no sign rule at all. Energy = frozen + kp * sum over ALL simple closed loops of m contacts of
     (loop sum)^2. This is a sum of squares, uses loop sums only, and the set of all m-loops is symmetric by construction.
     There are no 12-loops; there are 6 fourteen-loops and 42 sixteen-loops per repeating cell.

4. **Wrong quantity?** g is computed as frozen: (w_plus - w_minus)/w_mean = g k d, at the frozen kd = 1e-3 and 2e-3, on the
   frozen directions [100] and [111] and on others. Frequencies are taken as singular values of sqrt(1 + eps A) C, which keeps
   relative accuracy at long wavelength.

5. **Is it really handedness, or some other splitting?** For each split pair I fitted the vector of the frozen method and
   took its sense of rotation about k. The two modes are circular (helicity +1.0000 and -1.0000), sideways (along-k
   fraction below 1e-17), the split is the same in every direction tried including random ones, the same for k and -k, and
   the faster sense swaps when the net is replaced by its mirror image (corpus builder, enantiomorph "left"). That is
   handedness in the plain sense: the two circular waves travel at different speeds, by an amount tied to the hand of the net.

6. **Normalisation trick?** "Relative size eps" is per pair of rings. Each ring has many partners, so I also expressed the
   result against the change in c^2 the same term causes: c^2 = 32 (1 - 8 eps) for n = 1, 32 (1 - 6 eps) for n = 2,
   32 exactly for n = 3, 32 (1 + 2 eps) for n = 5. So for n = 1 and 2 the handedness coefficient is 0.5 to 0.7 times the
   fractional change of c^2, and for n = 3 handedness appears with no change of speed at all. The normalisation does not
   rescue the claim.

7. **Unstable model at eps = 0.05?** 1 + eps A_n stays positive over the whole cell of wave vectors up to eps = 0.098 (n = 1),
   0.124 (2), 0.252 (3), 0.251 (5). The auditor's eps = 0.05 cases are stable.

## Numbers (mine)

| Coupling | g at eps = 0.05 | g/eps at eps = 1e-4 | limit eps -> 0 | auditor |
|---|---|---|---|---|
| rings sharing 1 contact | 0.353553 | 4.24604 | 3 sqrt2 = 4.24264 | 0.35, 4.246 |
| rings sharing 2 contacts | 0.303045 | 4.24519 | 3 sqrt2, opposite sense | 0.30, 4.245 |
| rings sharing 3 contacts | 0.0707107 | 1.41421 | sqrt2 = 1.41421 | 0.071, 1.414 |
| rings sharing 5 contacts | below 1e-12 | 0 | 0 | 0 |
| all 14-loops, strength kp | 0.0069324 at kp = 0.01 | | kp / sqrt2 = 0.7071 kp | not done |
| all 16-loops, strength kp | 0.029219 at kp = 0.01 | | 3.5355 kp | not done |

Same value on [100], [111], [110], [321], [-1,0,0] and random directions, and at kd = 1e-3 and 2e-3.
Count of waves stays two (1,728 grid wave vectors and 300 random). Third frequency of order 1e-17 at long wavelength.

Closed form that fits every case I ran, at long wavelength:
g = sqrt2 (3 eps1 - 3 eps2 + eps3) / (1 - 8 eps1 - 6 eps2 + 2 eps5).
Checks: all four equal to 1e-3 gives 1.4314e-3 (formula: 1.4314e-3); eps_n in proportion to n gives g below 2e-13, as it must,
since that combination is C C^dagger - 10 and makes the energy matrix a function of the frozen one.
The 14-loop value follows from the n = 3 value (each 14-loop is two rings sharing three contacts, counted from two pairs):
(1/2) sqrt2 kp / (1 + 2 kp) = 0.0069324 at kp = 0.01, as measured.

Frozen model, for the record: largest relative split of the two waves over 500 random wave vectors 1.6e-15;
saved `waves.json` has |g| 3.1e-13 on [100], [111]. So frozen T5 passes, as the auditor says.

## Verdicts

**D1: upheld.** The summary and the table omit a caveat the body carries, and the caveat is material: three of the four
families of ring-to-ring coupling, and the next longer loops, each bring handedness back at first order in k and in the
coupling. The frozen mark |g| < 1e-6 is kept only for eps below 2.4e-7 (rings sharing 1 or 2 contacts), 7.1e-7 (3),
or a 14-loop strength below 1.4e-6. Frozen T5 itself is untouched.

**C1: upheld.** Same evidence, reproduced to the digits quoted. Two points of wording I would correct before it goes to
the owner:

- The auditor's evidence line says "Count, speed and isotropy unaffected". The count and the isotropy are unaffected, and the
  two waves still share one speed in the limit of long waves. The value of the speed does change: c^2 = 19.2 against 32 at
  eps = 0.05 for rings sharing one contact.
- The arrival-time bound d below about 5e-28 m is not wrong and still holds as a necessary bound. What does not hold without
  the caveat is that the polarization bound no longer applies. Rotation of polarization scales as g times d. Taking the note's
  figure of about 1e-50 m to mean g d below about 1e-50 m for a medium with g of order one (I did not check that figure or
  the gear medium's g; other notes were out of bounds), the relaxed bound survives only if the couplings are below about
  5e-24 at d = 5e-28 m, or about 1e-16 at the Planck length. This is an order-of-magnitude estimate of mine.

Not every left-out term breaks the equality: coupling of cell-mates (n = 5), any coupling in proportion to the number of
shared contacts, and more generally 3 eps1 - 3 eps2 + eps3 = 0 leave long waves unhanded. So the accurate wording is
"not protected: lost for a generic coupling", which is what the auditor's report says in its body.

## What I verified and what I did not

Verified by running: every number in the table above; the block/wave-vector agreement; the helicity and mirror tests;
stability; the quotes and line numbers in the result note; the saved T5 figure.
Not verified: the gear medium's bound of 1e-50 m and its g (from another note); the LHAASO figure; anything in the charge part.
Not run: `cp_struct.py`, `cp_waves.py`, `cp_waves2.py`. I copied all three, read the two wave scripts and `cp_bloch.py`, and did
not read `cp_struct.py`. The auditor's rerun of them is not in dispute, and I did not repeat it.
The auditor's own code was read (`probe_coupling.py`, `bloch_own.py`, `srs_own.py`) and not run or imported.

## Files

- `chal_block.py`, `block_L4_right.json`, `block_L4_left.json` (real-space block from the corpus table)
- `chal_bloch.py`, `bloch_right.json`, `bloch_left.json` (wave-vector form on the author's cell)
- `chal_loops.py`, `loops_right.json` (longer loops)
- `chal_extra.py`, `extra_stdout.txt` (frozen T5 as saved, combinations, sizes)
