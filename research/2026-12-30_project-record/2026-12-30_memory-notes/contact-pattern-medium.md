---
name: Contact-pattern medium (one number per contact): wave and charge count result
description: Read before any work on the one-number-per-contact medium, its cells, charge as whole turns, or mass
---
# One number per contact on srs (2026-12-21/22): WAVES PASS; CHARGE PASSES ONLY WITH THE ANGLE

Grant chose "Pattern at each contact" (decision card tap, 2026-12-21 23:51Z). Card text: paper redo of the wave count and charge count with one number per contact, starting from the corpus's own operators, frozen note first, no runs. Not a GO for a run, the engine, existing-file edits, a PR or a merge.

On AVE-Core branch `analysis/voxel-pitch-kill-tests`, head `5a96f21` (no PR; 28 new files, none on main edited):
- `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_prereg.md` (frozen at `54e6b0e` BEFORE computing)
- `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md` (scripts and outputs in its appendix)
Scripts and outputs: `/mnt/project-files/contact-pattern/`. Mine, un-audited. Paper and small-matrix algebra only.

## Model (my choices, Grant's to overrule)
One real number a per contact (reversing the direction reverses the sign). M2: no sphere has a preferred zero for its pattern (a_ij → a_ij + χ_j − χ_i changes nothing). Energy: (ρ/2)Σ ȧ² over contacts − (κ/2)Σ (sum of a round each ten-ring)². Optional P: the number is an angle (ring energy (κ/2)(ring sum − 2πm)², m a whole number). The rigid turn of a sphere is NOT in this model.

## Results
- Structure: ten-rings close into cells, one per sphere, three rings each, every ring in two cells, 14 spheres per cell; cell centres lie in the gaps (1.2247 d from sphere centres, 1.0000 d apart) and form the mirror-image srs net. Resolves the corpus's "over-complete" surplus: 218 = 215 cells + 3 sheets, 514 = 511 + 3.
- Waves: exactly two at all 5,096 sampled wave vectors, nothing else (no flat branches, so no ring vibration). ω² = (κ/ρ)[30 − 24 cosX cosY cosZ − 2(cos2X + cos2Y + cos2Z)], X = √2 k_x d. c² = 32 κd²/ρ, isotropic to 3e-14, sideways, no rest frequency. The two waves are EQUAL at every wave vector (1e-15): no handedness, no birefringence, in a one-handed net. My frozen expectation that they differ off-axis was WRONG. Reason (mine, unchecked): fields swap + point inversion + time reversal is a symmetry that squares to −1.
- Long waves: ω = ck[1 − β(kd)²], β = 3/16 − (1/24)Σn⁴. LHAASO GRB 221009A (PRL 133, 071501; E_QG,2 > 6e-8 E_Planck) gives d < about 5e-28 m (gear medium needed 1e-50 m).
- A cost for the number itself gives light a rest frequency: M2 must hold exactly.
- Charge, rate reading (count on a sphere = sum of ρȧ): kept exactly, Coulomb energy, but not a whole number and reverses with time: fails.
- Charge, ring-sum reading (count in a cell = sum of its three ring sums): identically zero unless P. With P: whole turns per cell, kept, Coulomb energy (R·U within 0.9% beyond 8 d; coefficient 4√2π κ d/R), even under time reversal, the row of rings joining two counts stores nothing (two rows same energy to 1e-15). A single unit is stable (1/3 turn per ring); a ± pair one or two cells apart falls together.
- Bookkeeping: if unit count = unit charge, κ = αħc/(4√2πd), √(κρ) = αħ/π. Not a derivation of α.
- NEXT DIFFICULTY, the mass: field energy of one unit = 0.87 αħc/d (small-signal form, good to a factor of order one). Equals m_e c² only at d = 2.4 fm; at d = 5e-28 m it is about 5e12 electron masses; at 6e-18 m about 400.

## Debts (Grant's to rule on)
M2 (no zero mark); P (angle); what the number is physically; only nearest terms kept (equality of the two waves shown for that energy only); the mass; centres do not enter. Not attempted: bend and 7:4, lock, inertia, why one unit, cost of a pair.

## Corpus point (not edited)
`src/ave/topological/srs_dec_punctured.py`:34-38 concluded a ball puncture opens no enclosed-flux freedom because the complex has "NO 3-cells". The cells exist and are forced by the rings. Flagged for Grant; effect on that earlier line of work not examined.

## How it was run
Corpus package will not import here (needs jax); `chiral_lattice.py` and `srs_dec.py` were loaded directly (`corpus_loader.py` in the scripts folder), scipy installed outside the repo.

## Card with Grant
[id left out] (posted 2026-12-22 about 00:15Z, thread "Build spherical-voxel investigation branch"). ANSWERED 2026-12-22 00:19Z: Grant chose "The lock and its mass". Card text: "On paper I take one unit of count as the lock and work out its energy, its stability and how it moves, keeping my two assumptions as provisional. Frozen note first, no runs." Covers that paper step only, with P as frozen (ring energy (κ/2)(ring sum − 2πm)²). A smooth (cosine) ring energy would be a changed assumption and needs a static relaxation that is not a linear solve: not covered, put it to him first. DONE 2026-12-22 (branch head `52d6a90`): LOCK STANDS; NOT YET A PARTICLE (stuck in its cell, far too heavy, no spin, no heavier state), and the medium is compact lattice electrodynamics. Corrections to this file's results: the medium has NO bend with the frozen ring energy, and the figure 0.87 αħc/d is exact for it. Details and the next card: `/contact-pattern-lock.md`.

## Added 2026-12-30 (thread "Review the geometric Langlands proof", checked by nobody else)
The reason for the two equal waves, marked "unchecked" above, now holds in whole numbers: point inversion sends the 6 contacts onto the 6 rings and the ring-contact table M obeys M(e',e) = −M(e,e'), so its strengths come in equal pairs at every wavelength. It stops holding if the store on the contacts is not the mirror image of the store on the rings, or if charges sit on the spheres' net only (far over the burst limit): `/geometric-langlands-review.md`.
