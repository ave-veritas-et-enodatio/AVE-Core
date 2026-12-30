# Own verdict on the frozen tests (wave part) — written BEFORE opening the saved scripts, saved outputs or the RESULT file

Auditor's independent work. Item: "One number per contact: the waves" (cp-waves).
Frozen file read: `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_prereg.md` (whole file).
Also read, for definitions only: the Model, Method and Pass-test sections of
`research/2026-12-21_derivation-01-small-signal-wave-equation_prereg.md` (how T1 to T5 were worded there).
Nothing else. No saved script, saved output or result note has been opened at the time of writing.

All code is mine and is in `/home/user/audit/run2/cp-waves/own/`:

| File | What it does |
|---|---|
| `srs_own.py` | srs net from the textbook Laves-graph description: points (0,0,0),(1,2,3),(2,3,1),(3,1,2) + body-centred lattice, joined at distance sqrt 2; ring search on the infinite net; both hands (hand -1 is the mirror image) |
| `k_struct.py` -> `k_struct_out.json` | K1, K2, K3 on the infinite net, by translation class |
| `chir.py` | handedness of the net and of the net of cells |
| `block_ranks.py` -> `block_ranks_out.json`, `block_L3.npz`, `block_L4.npz` | my own periodic blocks of 3^3 and 4^3 cubes: counts, exact ranks, cells by the "edges cancel in pairs" search |
| `bloch_own.py` | my own 6x4, 6x6, 4x6 matrices at a wave vector |
| `exact_sym.py` -> `exact_sym_stdout.txt`, `exact_sym_out.json` | sympy, exact: the matrices as Laurent polynomials in exp(i k.a_i) |
| `waves_own.py` -> `waves_own_out.json`, `waves_own_stdout.txt` | T1 to T5 as frozen (16^3 grid, 1,000 random k, 25 long-wave directions at kd = 1e-3 and 2e-3, 40-digit arithmetic for the long waves) |
| `byconstruction.py`, `mechanism.py` | controls: which tests could have failed, and why the two waves coincide |

Units d = kappa = rho = 1 throughout.

## Ambiguities in the frozen text and the reading taken

1. "The srs net of the hand used throughout this branch": the frozen file gives no coordinates. I computed everything for both hands. Every number below is identical for the two hands, so the reading does not matter for the wave tests.
2. "16 by 16 by 16 grid over the repeating cell of wave vectors, shifted off zero": the shift is not stated. I used the primitive reciprocal cell with shifts of 1/2, 1/4 and 0.314159 of a grid step. Same verdict for all three.
3. "nonzero frequency": no threshold is frozen. I counted omega^2 > 1e-9. The gap is enormous (smallest of the two live branches 0.30, largest of the other four 3e-14), so no reasonable threshold changes the count.
4. K1 "the same set of distances between its spheres": read as the multiset of all 45 sphere-to-sphere distances in a ring.
5. T5 does not say at which k the coefficient g is read. I report it at kd = 1e-3 and 2e-3.
6. T2 "the vector fitted": least squares of the six contact numbers of an eigenvector on A.(contact vector) exp(i k.midpoint). When two branches coincide the eigenvectors are any pair in the two-dimensional space; I report whichever pair the solver returns, and separately show the result does not depend on that choice.
7. The 1,000 random wave vectors and 20 random directions are seeded samples; mine are not the saved script's.

## Structure

**Counts per repeating unit (mine).** Per primitive body-centred cell: 4 spheres, 6 contacts, 6 ten-rings, 4 cells. Per cube of side 2 sqrt2 d: 8, 12, 12, 8. Every sphere has 3 contacts. No closed path shorter than 10 exists (checked lengths 3 to 9). 15 ten-rings pass through each sphere. Primitive cell volume 8 sqrt2 d^3.

**K1 alike — PASS.** Each of the 6 contact classes lies on exactly 10 ten-rings (on the blocks: all 324 and all 768 contacts). All 6 ring classes have the same multiset of 45 squared distances, in units of d^2: 1 (x10), 3 (x10), 5 (x6), 6 (x6), 7 (x8), 8 (x2), 9 (x3). Also every ring has vector area of size 4 sqrt2 d^2, along a <110> direction. (`k_struct_out.json`)

**K2 cells — PASS.** Searching all triples of rings that share contacts: the only sets of three rings whose contacts cancel in pairs are theta-shaped (two spheres joined by three 5-contact paths; 14 spheres, 15 contacts). Every ring lies in exactly 2 such sets; every such set has exactly 3 rings; there are 4 per primitive cell = as many as spheres. On my blocks: 216 cells at 216 spheres, 512 at 512; rings per cell 3 for all, cells per ring 2 for all; signed sums cancel exactly (rings->cells times contacts->rings = 0 as integer matrices). No set of two rings cancels (distinct rings have distinct contact sets). (`k_struct_out.json`, `block_ranks_out.json`)

**K3 mirror — PASS.** Put each cell at the mean of its 14 spheres and join two cells that share a ring. The result has 3 joins per cell, all of length exactly d, and the joins are exactly the nearest-neighbour pairs; the point set is the inversion image of the original sphere set plus a translation (hand +1: translation (-1,-1,-1) in my integer units). It is an improper image for all 24 cube rotations and a proper image for none. A handedness pseudoscalar (signed triple product over three-step paths, split by end-to-end distance) is (-48, +48) for the net and (+48, -48) for the net of cells. So the cells form the srs net of the opposite hand, with the same contact length. (`chir.py` output, `k_struct_out.json`)

**Ranks on my own periodic blocks (exact; float SVD, and mod-p elimination at 3^3).**

| Block | spheres | contacts | rings | cells | rank shifts->contacts | rank contacts->rings | rank rings->cells | ring surplus | b0,b1,b2,b3 |
|---|---|---|---|---|---|---|---|---|---|
| 3^3 | 216 | 324 | 324 | 216 | 215 | 106 | 215 | 218 | 1,3,3,1 |
| 4^3 | 512 | 768 | 768 | 512 | 511 | 254 | 511 | 514 | 1,3,3,1 |

These agree with the three corpus figures quoted in the frozen file (216/324/324, 10 rings per contact, 324-215-106 = 3) and with the surplus 218 and 514 quoted in E3.

## Waves

**Exact result (sympy, both hands).** With H = (contacts->rings)^dagger (contacts->rings) at wave vector k:

- (contacts->rings)(shifts->contacts) = 0 and (rings->cells)(contacts->rings) = 0 identically in k.
- H^2 = (tr H / 2) H identically, and tr(H)^2 - 4 e_2(H) = 0 identically. So H has eigenvalues 0 (four times) and tr H / 2 (twice) at every k: **the two waves have exactly the same frequency at every wave vector, not only along the axes and not only at long wavelength.**
- omega^2 = (kappa/rho) [ 30 - 24 cos(sqrt2 kx d) cos(sqrt2 ky d) cos(sqrt2 kz d) - 2 (cos(2 sqrt2 kx d) + cos(2 sqrt2 ky d) + cos(2 sqrt2 kz d)) ].
- This vanishes only at reciprocal-lattice points. Long waves: omega^2 = 32 k^2 - (28/3) k^4 - (16/3)(kx^2 ky^2 + ky^2 kz^2 + kz^2 kx^2) + ..., so **c^2 = 32 kappa d^2 / rho, c = 4 sqrt2 d sqrt(kappa/rho)**, and omega/(c k) = 1 - (7/48 + q/12)(kd)^2 with q = (kx^2 ky^2 + ky^2 kz^2 + kz^2 kx^2)/k^4, between 0 on [100] and 1/3 on [111]. The first correction is the same for both waves; its direction-dependent part is (kd)^2/36 between [100] and [111].
- Cross-check of c^2 by Stokes: c^2 = kappa (1/3) sum over the 6 rings of |area|^2 / (2 rho d^2) = (6 x 32 / 3) / 2 = 32.
- Mechanism (mine, `mechanism.py`): pairing each ring with the one contact that threads it (contact direction = +/- ring normal), the 6x6 matrix becomes a diagonal phase times a complex antisymmetric matrix at every k (residual 6e-14 over 200 random k). Singular values of an antisymmetric matrix come in equal pairs.

**T1 count — PASS.** 16^3 grid (three shifts): 4,096 of 4,096 points have exactly 2 nonzero branches; smallest omega^2 of the two 0.613 (shift 1/2), 0.460 (1/4), 0.412 (0.314); largest |omega^2| of the other four 2.7e-14. 1,000 random k: 1,000 of 1,000 with exactly 2; smallest 0.295. 25 long-wave directions: omega(2e-3)/omega(1e-3) = 1.99999896 to 1.99999913 for both branches, i.e. 2 less 6|alpha|e-6 as the closed form requires. Zone-boundary points (not in the frozen sample, for information): omega^2 = 48, 32, 36 at H, N, P, both branches.

**T2 sideways — PASS.** Squared along-k fraction at kd = 1e-3, worst of 25 directions and both waves: 5.0e-18 (threshold 1e-6). Fit residual (fraction of the pattern not described by a single vector): at most 3.1e-8.

**T3 nothing else — PASS.** Same data as T1: no third nonzero branch at any of 3 x 4,096 + 1,000 wave vectors; largest |omega^2| among the four still branches 2.7e-14 (grid), below 2e-45 in 40-digit arithmetic at kd = 1e-3.

**T4 isotropy — PASS.** Leading-order c^2 by extrapolating kd = 1e-3 and 2e-3 (40-digit arithmetic), 25 directions x 2 waves: largest relative departure from 32 is 2.5e-13, spread 6.8e-14 (threshold 1e-9). What is left is the k^4 term of the extrapolation. Exactly, c^2 = 32 in every direction.

**T5 handedness — PASS.** |g| at kd = 1e-3: at most 1.7e-36 over all 25 directions including [100] and [111] (40-digit arithmetic; threshold 1e-6). Exactly, g = 0, and the difference between the two waves is zero at every order in k.

**Overall for my scope: WAVES PASS** (K1 and T1 to T5 hold under M0 to M3 with no added law).

## Could each test have failed? (my reading, before seeing the result note)

- T3 ("no third branch") cannot fail in this model on this net: six numbers per cell less four zero marks leaves at most two, for any energy built from loop sums. Control: random unequal ring weights still give exactly two (`byconstruction.py` (b)). The frozen file says as much in E1.
- T1 ("exactly two, linear in k") adds one real fact: the ten-rings span everything that loop sums can see at every k, so neither of the two is lost anywhere away from k = 0.
- T2 ("sideways") follows from M2 alone, with no energy at all: 200 random patterns orthogonal to the zero-mark shifts have along-k fraction below 5.1e-18 (`byconstruction.py` (a)). It is the assumption restated, not a test of the dynamics.
- T4 (one speed, all directions, leading order) follows from cubic symmetry plus one stiffness for all rings (K1): the long-wave theory has only second-rank tensors. It does depend on the rings being alike: with unequal ring weights the two speeds differ and depend on direction (`byconstruction.py` (c)). So it is real only as a test of "all rings alike and all used".
- T5 is the real test. The net is handed, a term linear in k is allowed by its symmetry, and derivation 1's medium on the same net had one. It is zero here because of the cell structure (K2, K3), and it fails as soon as the ring weights are made unequal or one ring class is dropped (`byconstruction.py` (c), (d)).
- A cost mu per contact number adds mu to all six omega^2: the two waves get a rest frequency sqrt(mu/rho) and the four still patterns oscillate at that same frequency at every k (`byconstruction.py` (e)). An identity.

## What I expect to compare in step 3 and 4

The hand of the corpus builder's net against mine; its counts and ranks against the table above; the saved long-wave numbers against omega^2 closed form; whether the result note states the exact coincidence of the two waves (the frozen E5 expected a difference at relative order (kd)^2 away from the axes; my work says there is none); c^2 = 32; first correction -(7/48 + q/12)(kd)^2; and whatever bound on d it draws.
