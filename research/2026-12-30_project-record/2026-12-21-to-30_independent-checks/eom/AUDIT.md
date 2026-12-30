# Independent audit: "Equations of motion, inputs and the map to known physics" (key eom)

Note audited: `/home/user/ave-veritas-et-enodatio/ave-core/research/2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md`
Saved script and output: `/home/user/audit/saved/contact-pattern/eom/eom_check.py`, `eom_check.json`
Work folder: `/home/user/audit/run2/eom/`
Date of audit: 2026-12-23. No frozen file exists for this item (it is a summary note).

## Bottom line

Every checkable statement of the note that I could test by my own work holds. The net, the two
tables, the ranks, the layer equations, the long-wavelength limit, the element values and the
quoted constants all reproduce from an independent construction. One result is stronger than
the note says: the two light waves are exactly degenerate at every wave vector, with a closed
form for the dispersion. Four points of wording or evidence strength are recorded as
discrepancies (one medium, three low). None changes a number.

## What I did, in order

1. Read the note only; listed 27 checkable statements in `claims.md`.
2. Built the srs net myself from the textbook description (I4_1 32, Wyckoff 8a, four spheres per
   primitive body-centred cell, neighbours at sqrt(2)/4 of the cubic edge): `own/srs_own.py`.
   Did the work for questions (a) to (f) with my own code (`own/*.py`, outputs `own/*.json`,
   logs `own/*.log`).
3. Wrote `own_verdict.md`, including a prediction of what the saved script would print.
4. Only then copied `eom_check.py` and its helper `br_dress.py` into `rerun/`, ran it
   unmodified, compared with the saved output, and read the code.

Nothing was written outside the work folder. In the repository I used only `git log`,
`git diff --name-only`, `git branch`, `git merge-base --is-ancestor`, and read-only `grep`/`sed`
on files. The repository engine, solvers and tests were not run. The saved script turned out
not to import the repository at all (its net builder is inside `br_dress.py`).

## A. Verified directly (my own construction and code)

### A1. The net and its counts (`own/srs_own.py`, `own/a_blocks.json`)
- Every sphere has 3 contacts. No closed path shorter than 10. 15 ten-rings through each sphere.
- Per repeat: 4 spheres, 6 contacts, 6 ten-rings, 4 cells.
- Every ring has 10 contacts; every contact lies in 10 rings; every cell is three rings whose
  signed rows add to zero; every ring lies in exactly 2 cells, with opposite sense.
- On the 4^3 and 5^3 closed blocks a direct search in the block finds the same 15 ten-cycles
  per sphere, so the blocks have no extra rings that wrap round them.

### A2. Question (a): the identity, the ranks, the difference
| block | spheres | contacts | rings | max abs(D K^T) | rank D | rank K | contacts - ranks |
|---|---|---|---|---|---|---|---|
| 2^3 | 32 | 48 | 48 | 0 | 31 | 14 | 3 |
| 3^3 | 108 | 162 | 162 | 0 | 107 | 52 | 3 |
| 4^3 | 256 | 384 | 384 | 0 | 255 | 126 | 3 |
| 5^3 | 500 | 750 | 750 | 0 | 499 | 248 | 3 |
| 6^3 | 864 | 1296 | 1296 | 0 | 863 | 430 | 3 |
| 3x4x5 | 240 | 360 | 360 | 0 | 239 | 118 | 3 |

Ranks are exact: Gaussian elimination modulo two primes and a singular-value count agree in
every case. The tables are integer, so the product is literally zero.
Wave-vector form: rank D(k) = 4 and rank K(k) = 2 for k not 0; rank D(0) = 3, rank K(0) = 0.
So 126 = 2 x 63 and 248 = 2 x 124, and "4 fixed by the node law, 2 free" holds at every k not 0.
Left null space of K has dimension (cells - 1) + 3 on the 3^3, 4^3 and 5^3 blocks.

### A3. Question (b): a mathematical identity, not a finding about this medium
- D K^T = 0 says that a closed path enters each sphere as often as it leaves. It is true of any
  net and any set of closed paths. I get zero for a simple cubic block with square rings and for
  a random 3-regular graph with a cycle basis (`own/a_blocks.json`, entries "other: ...").
- rank D = spheres - 1 is true of any connected net.
- The 3 is the number of independent ways round a closed three-dimensional block. The simple
  cubic 4^3 block gives 192 - 63 - 126 = 3 as well. A random graph with all its cycles as rings
  gives 0.
- What is specific to this net: the counts in A1, and the fact that the ten-rings alone span
  every closed path that does not wrap round the block. That second fact is what the numbers 126
  and 248 test, and it holds.
The note labels the statement "Exact" (algebra or counting), which is the right label. It
should not be read as evidence for the medium.

### A4. Question (c): the long-wavelength limit (`own/c_waves.json`, `own/c2_exact.json`)
Exact algebra, K(k) as a 6x6 matrix of Laurent polynomials with integer coefficients:
- The elementary symmetric functions e3, e4, e5, e6 of the eigenvalues of K^T K vanish
  identically. At most two non-zero eigenvalues at every wave vector.
- e1^2 - 4 e2 vanishes identically. The two eigenvalues are equal at every wave vector.
- Closed form, with cubic edge a = 2 sqrt2 d:
  lambda(k) = 30 - 24 cos(kx a/2) cos(ky a/2) cos(kz a/2) - 2 [cos kx a + cos ky a + cos kz a],
  omega^2 = (kappa/rho) lambda(k).
  Against numerical eigenvalues at 20000 random wave vectors: largest deviation 6e-14. The four
  other eigenvalues are zero to the same accuracy. Top of the band: lambda = 48.
- Both waves obey D(k) p = 0 to rounding at every k (transverse in the net's own sense). The
  long-wave polarisation vector is perpendicular to k.
- Expansion: lambda = 32 (kd)^2 [1 - beta (kd)^2 + ...], beta = 3/8 - (1/12)(kx^4+ky^4+kz^4)/k^4.
  beta = 7/24 along [100], 1/3 along [110], 25/72 along [111].
So:
- two polarisations: yes, exactly, at every k;
- both transverse: yes;
- one speed in every direction: yes at leading order, c^2 = 32 kappa d^2 / rho exactly;
- no handedness at any wavelength: yes, in the strongest sense (no splitting of any kind);
- first correction: omega^2 falls by a fraction 0.292 to 0.347 times (kd)^2, depending on
  direction. Phase speed falls by 0.146 to 0.174 times (kd)^2; group speed by three times that.
  The spread with direction is about 0.03 (kd)^2 in speed. The note gives no size.

### A5. Question (d): element values (`own/d_elements.json`)
Derived from energy densities, with a = (e/hbar) x line sum of the vector potential:
- sum over the six contacts of a repeat of (unit vector)(unit vector)^T = 2 x identity;
- the three bond vectors at each sphere add to zero, so there is no internal correction at
  leading order;
- every ten-ring has vector area of magnitude sqrt(32) d^2; the sum over the six rings of
  (area)(area)^T = 64 d^4 x identity; cell volume 8 sqrt2 d^3;
- C/(eps0 d) = 5.656854249 and L/(mu0 d) = 5.656854249, each equal to sqrt(32), obtained
  separately (electric and magnetic energy), not from their product;
- hence sqrt(L/C) = Z0 and c^2 = 32 d^2/(LC) = 32 kappa d^2/rho, the same 32 as in A4.
Constants (CODATA 2022 alpha, exact h, e, c): kappa = 1.927746031 and hbar^2/rho = 0.016210641601
in units hbar c/d; product 0.03125; hbar/sqrt(kappa rho) = 4 pi alpha = 0.0917012368;
4 pi alpha hbar/e^2 = 376.7303134 ohm. C/eps0 d and L/mu0 d do not move when alpha is replaced
by 1/10 or 1/1000. m_e c d/hbar at d = 5e-28 m is 1.2948e-15. 0.869 alpha / 1.2948e-15 = 4.90e12.
15.44 x 1.927746 = 29.76.

### A6. Question (e): the layer equations (`own/e_layers.json`)
On a 108-sphere block, at a random point with 88 rings at a non-zero whole number:
- finite-difference gradients of H1, H2, H3 agree with the note's right-hand sides to 3e-7
  (the size of the step error);
- H2 is unchanged (difference exactly 0.0) when contacts gain whole turns, and when
  a -> a - D^T chi; H3 is unchanged under the joint move of the sphere angles and contact angles;
- D pdot - pidot = 5e-15: summing the contact equation over a sphere gives the sphere equation;
- a 4000-step integration of layer 3 (my own stepper) keeps D p - pi to 8e-15, energy to 5e-10.
Angles in step, linearised, four wave vectors: a doubly degenerate omega^2 = (kappa lambda(k) + J)/rho.
That is a rest frequency sqrt(J/rho) at every wave vector, as the note says. The other four
modes sit at J(1/rho + mu/I), mu a Laplacian eigenvalue.
Hopping unit: all energies within [-3t, 3t]; (3 - top)/(kd)^2 -> 1/2, so inertia hbar^2/(t d^2).

### A7. Quoted unit energies (`own/g_green.json`, `own/h_coulomb.json`)
- Lattice Green function of the net at the origin: G(0) = 0.782197 (grid 16 to 96, extrapolated;
  last two extrapolations agree to 5e-7).
- One charge: (pi/(2 sqrt2)) G(0) = 0.8688 alpha hbar c/d. Note: 0.869.
- One pole: 2 pi^2 G(0) = 15.4400 kappa = 29.764 hbar c/d. Note: 15.44 and 29.8.
  The cells, joined through shared rings, form a net whose Laplacian has the same spectrum as
  the srs net (checked on 3^3 and 4^3 blocks to 1e-14), so the same G(0) applies.
- Long range: G(R) tends to sqrt2 d/(pi r), which is energy alpha hbar c/r, the Coulomb value
  with the measured alpha. The approach is slow. Potential difference between r and 2r, as a
  fraction of the Coulomb value: along [111] 0.800 (r = 2.45 d), 0.953 (4.9 d), 0.980 (7.35 d);
  along [011] 0.981 (2.83 d), 0.991 (5.66 d), 0.993 (8.49 d).

### A8. Small facts
- alpha^-1 = 137.035999177 is the CODATA 2022 value.
- All seven corpus quotations in Sources are present at the stated file and line.
- 73e324b5ab is an ancestor of the checked-out branch `analysis/voxel-pitch-kill-tests`.
- The word count of section 9 ("about forty lines of ten notes"): a count-only search of the
  branch's notes dated before 12-23 gives 35 lines in 10 files for "saturation" and 48 lines in
  12 files for the stem "saturat" (`own/saturation_word_count.txt`). Same order.

## B. Rerun of the saved script (`rerun/`)

- `eom_check.py` (sha256 dd1f9070...) run unmodified with helper `br_dress.py`
  (sha256 6ec95e97..., identical in all five saved copies). Exit 0, 1.3 s.
- Fresh `eom_check.json` is byte-identical to the saved one. Every value matched my prediction
  written beforehand.
- My addition `rerun/compare_tables.py` (clearly marked as mine): the saved script's ring sets
  equal mine as sets of sphere positions on both blocks, and the spectra of K^T K and D D^T
  agree to 7e-14. So its tables are the tables I built.

Reading the code:
- The table part does what the note says: builds D from tail and head (+1 leaves, -1 arrives),
  takes K from the helper, computes D K^T, the two ranks (floating-point rank; my exact ranks
  agree), ring length and rings per contact, on blocks of 256 and 500 spheres.
- D K^T = 0 cannot fail for a correctly built ring table (see A3). The ranks can fail and do not.
- The constants part cannot fail. `C_over_eps0_d = 4 pi alpha / h2rho` with
  `h2rho = pi alpha / sqrt2` is 4 sqrt2 for any alpha; `L_over_mu0_d = 1/(4 pi alpha kappa)` with
  `kappa = 1/(16 sqrt2 pi alpha)` is 4 sqrt2 for any alpha. It checks the algebra of section 3,
  not that these element values give eps0 and mu0 on the net. My A5 does that second thing.
- hbar is entered to ten digits, so the script prints 376.73031318 where the full value is
  376.73031341. The note quotes four decimals; no effect.
- The script does not test: cells (3 rings, 2 cells per ring, 4 per repeat), the wave
  statements, any layer-2 or layer-3 equation, the unit energies. The note does not say it does
  ("two cross-checks of fixed tables and one of constants").

## C. Question (f): each named known model

| Note's identification | My finding |
|---|---|
| Layer 1 = Maxwell's equations in empty space, exact at long wavelength | Same. Exact limit, with A4's correction away from it. On the net it is the ordinary lattice form of the source-free equations. |
| a = line sum of vector potential, p = electric flux, Phi = magnetic flux, node law = Gauss, loop law = Faraday | Same, up to a sign convention the table leaves implicit (with E = -dA/dt, p is minus the flux). |
| Charge unit e, pole unit h/e, product h = Dirac's relation | Same. |
| Layer 2 = compact electrodynamics on a lattice, parabola about the nearest whole turn | Same family. Same variables, same symmetry, same whole charges and poles. Not literally Wilson's cosine form nor the Euclidean form where the whole number is summed over; here it is minimised, and the net is not cubic. The note states the form, so I count this as correct. |
| Layer 3, field language = charged field of fixed size and free phase coupled to compact electrodynamics | Same model (the frozen-modulus Abelian Higgs model with unit charge), with the same variant remarks as layer 2. |
| Layer 3 = array of superconducting islands joined through weak places, with its own field; "the same theory, with charge e in place of 2e" | Only similar. See D1. |
| A whole count and its field = a point charge and Coulomb's law, "exact, given P" | The count is exact. The 1/r^2 law holds only far from the sphere. See D2. |

## D. Discrepancies

- **D1 (medium).** Sections 4 and 7 call layer 3 "the same theory" as a bench array of
  superconducting islands, differing only in e for 2e. A bench array's field is not compact: the
  energy of a ring's inductor is not periodic in its flux, so there is no step of j and no pole.
  Layer 3 has both, and the note itself treats the ring step as the one nonlinear thing in the
  bulk (section 3) and the pole as an unwanted unit (section 7). The two agree for ring sums
  below half a turn. Beyond that they differ. A bench array also has full capacitance and
  inductance matrices. The field-language identification in section 4 is the exact one.
- **D2 (low).** Section 7 marks "a point charge and Coulomb's law" as "exact, given P". Gauss's
  count is exact. The force law is the lattice one and reaches the Coulomb value only
  asymptotically: the potential difference between r and 2r is 20 per cent below the Coulomb
  value at r = 2.45 d, 5 per cent at 4.9 d and 2 per cent at 7.35 d along [111], and 1 to 2 per
  cent below along [011] (`own/h_coulomb.json`). The Maxwell row of the same table carries the qualifier
  "exact at long wavelength"; this row does not.
- **D3 (low).** Section 2 says "one speed in every direction" in a sentence whose other clauses
  are stated for every wave vector. It holds at leading order only. The first correction depends
  on direction (A4) and the note gives no size for it. Section 7 does say "departs near the grain".
- **D4 (low).** The constants cross-check of C and L (section 2, "Exact (cross-check)") is an
  identity of the section-3 formulas and cannot fail; alpha cancels by construction. The values
  are right (A5 obtains them separately from the net), but the saved script is not evidence
  for them.

## E. Not checked, and why

- "Light alone bounds the grain below about 5e-28 m": rests on an earlier note and on an
  observational bound. With my beta = 1/3 a grain of 5e-28 m corresponds to a quadratic
  dispersion scale hbar c/(d sqrt(beta)) of about 6.8e11 GeV, which is the order of the strongest
  published time-of-flight bounds as I remember them. Plausible; not verified against a source.
- Insulating state "J below about U/6", hop t = JF/2, "slowed a little, and slowed more in a
  strong field": results of the one-angle note, not derivable from this note alone.
- Section 5 (layer 4 options), section 8 rows other than the two numbers checked in A5, the
  "who chose what" attributions and dates, and the statement that the note adds no assumption:
  these are reports of other notes and of the owner's choices.
- Section 9: I checked the generic rule (a store that fills lowers the small-signal store and
  speeds waves; one that gives way raises it and slows them) by reasoning only, the weak-link
  ceiling e J/hbar by algebra, the corpus quotations by lookup, and the word count by a
  count-only search. The classification of each corpus element was not checked.
- Section 10: "a lone slip changes M in two cells" follows from A1 (each ring lies in two cells).
  The other bullets are interpretive.

## F. Verified directly versus inferred

Verified directly (own construction, own code): A1 to A7; the corpus quotations; alpha.
Inferred from the rerun or from reading: that the saved output is what the saved script
produces (rerun, byte-identical); that the script tests only tables and section-3 algebra
(reading); the model identifications in C (reasoning from the stated energy functions and
standard definitions recalled from memory, no literature consulted); the plausibility of the
5e-28 m bound.

## G. Limits of this audit

- My net starts from the same textbook coordinates as the saved helper. That was the
  instruction, but it means an error in the textbook description itself would be shared. The
  girth, degree and ring counts I get match the known properties of the net.
- Known-model identifications rest on my recall of standard definitions.
- I did not read the earlier notes, so every "as found" value that I could not derive from
  this note's own equations is unchecked.
- Unit energies were checked under the natural definitions (minimum energy for one unit in an
  unbounded net). The earlier notes may define them with details I did not see; the agreement
  to three and four digits suggests not.

## Files

- `claims.md`, `own_verdict.md` (written before the saved script was opened), `AUDIT.md`
- `own/srs_own.py`, `own/a_blocks.py|json|log`, `own/c_waves.py|json|log`, `own/c2_exact.py|json`,
  `own/d_elements.py|json`, `own/e_layers.py|json|log`, `own/g_green.py|json|log`,
  `own/h_coulomb.py|json`, `own/saturation_word_count.txt`
- `rerun/eom_check.py`, `rerun/br_dress.py` (copies, unmodified), `rerun/eom_check.json` (fresh),
  `rerun/saved_output/eom_check.json` (copy of saved), `rerun/rerun_stdout.txt`,
  `rerun/compare_tables.py|json` (mine)
