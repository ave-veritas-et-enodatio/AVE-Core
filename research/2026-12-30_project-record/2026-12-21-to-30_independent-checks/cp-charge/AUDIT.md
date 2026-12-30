# Independent audit: "One number per contact: the charge count" (key cp-charge)

Auditor's report, 2026-12-23. Work folder: `/home/user/audit/run2/cp-charge/`.

## The short answer

The charge result holds. My own construction of the net, my own operators and my own sums give the same
verdict as the RESULT file: **the charge count passes only with the angle**. A count built from the rates is
kept and has a Coulomb field but is not a whole number and reverses with time; a count built from ring sums is
identically zero unless the number is an angle; with the angle it is a whole number of turns held by the three
rings round a cell, it is conserved, and two units have Coulomb's energy to within 1 per cent from eight
diameters out.

Three things a reader should know beside that:

1. **One sentence in the RESULT is wrong as written** (§4.5): the "block part" of a pair's energy on a periodic
   block does depend on the row of rings, namely on which way round the block the row goes. On the corpus's
   own 4^3 block, for the pair four cells apart, the least energy is 24.8047 with the direct row and 38.3754 or
   30.9732 with a row that differs from it by a closed sheet round the block. It does not change the verdict:
   in an unbounded medium every two rows joining the same cells differ only by whole turns of contacts, and
   those give the same ring field ring by ring (checked, 7.5e-15).
2. **Most of the passes could not have failed.** Once the number is assumed to be an angle, "kept", "whole
   number", "keeps its sign under time reversal" and "the row stores nothing" are identities of the model, not
   outcomes. The frozen note predicted this very verdict before computing (its E6). The open questions were
   the 2 per cent Coulomb test and how the rings close into cells. The RESULT is open that the angle is
   assumed, and a later addition names the model as compact lattice electrodynamics and the count as its
   magnetic monopole, but it lists the identities as "Holds" without saying they were not at risk.
3. **"Kept" means locally conserved.** In my own time-stepped run of the frozen angle energy, two units stay in
   their cells for small motion, but at large amplitude they hop and the pair annihilates. The total never
   changed and every change was a +1/-1 on two cells sharing a ring. The RESULT describes this mechanism
   correctly; its phrase "kept, cell by cell" should be read that way.

Everything else I checked agrees: every number quoted in the charge sections is the number in the saved
outputs, the saved scripts reproduce (three files byte for byte, the fourth to round-off, one diagnostic entry
of the fifth not, see D4), the frozen tests are quoted verbatim with the frozen thresholds, and the physical
arithmetic (0.87, 2.4 fm, 5e12, 400, the formulas for kappa and rho) is right.

## What I did, in order

### Step 1. Frozen file
Read `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_prereg.md` in full. Opened nothing else
in the repository before step 3. No earlier notes were needed for definitions.

### Step 2. My own work (before opening anything saved) — `own/`
- `own_net.py`: srs net from the textbook description (I4_1 32, Wyckoff 8a at (1/8,1/8,1/8) etc., body
  centred, cube side 2 sqrt2 d). Found 3 joins per sphere at distance d, bonds coplanar and summing to zero,
  4 spheres per primitive cell, no closed walk shorter than 10, 15 ten-rings through each sphere, 6 ring
  classes per primitive cell.
- `own_cells.py`: search for every set of three ten-rings whose contacts cancel in pairs. Exactly 4 per
  primitive cell, no others. Integer tables d0, d1, d2 on periodic 3^3 and 4^3 blocks and their forms at a
  wave vector.
- `own_struct.py` -> `own_struct.json`: K1, K2, K3.
- `own_green.py`, `own_green_analyse.py` -> `own_green.json`, `own_green_analysis.json`,
  `own_green_individual.json`: pair energies on 64^3, 96^3 and 128^3 grids of wave vectors, for the sphere
  matrix (reading R) and, separately, for the cell matrix (reading S), extrapolated to the infinite net.
- `own_charge.py` -> `own_charge.json`: conservation under exact time evolution, Gauss on random surfaces,
  zero count without the angle, rows of whole turns on my own 4^3 block.
- `own_dynamicsP.py` -> `own_dynamicsP.json`: time-stepped motion of the frozen angle energy from a relaxed
  pair (my own toy integrator, not the repository's engine).
- `own_farfield.py` -> `own_farfield.json`: where the energy of one unit sits.
- Verdicts written to `own_verdict.md` before step 3.

### Step 3. Rerun — `rerun/`
Copied the saved scripts and ran them unmodified: `cp_bloch.py`, `cp_struct.py 3`, `cp_struct.py 4`,
`cp_charge.py 48 96`, `cp_angle.py`, `cp_angle_whole.py`. Fresh outputs in `rerun/fresh/`, saved outputs copied
to `rerun/saved_out/`, comparison in `rerun/compare_log.txt`. (The wave scripts were copied by a glob but not
run; they are the other auditor's.) Only the two static corpus builders were executed, through
`corpus_loader.py`.

| Saved output | Fresh against saved |
|---|---|
| struct_L3.json, struct_L4.json | byte-identical |
| charge.json | byte-identical |
| angle.json | all 106 entries agree to round-off (largest relative difference about 1e-15 on energies) |
| angle_whole.json | first four pairs agree to round-off; the fifth (10 apart) does not reproduce: contacts_turned 60 against 53, distance from whole numbers 0.499 against 0.492, different uniform part. Repeating the run here gives 60 again. |

Then compared the corpus net with mine (`own/compare_corpus.py`, `compare_corpus2.py`): the corpus net is the
point-inversion image of the net I built (hand number +0.176777 against my -0.176777), and under that map the
joins and all 324 / 768 ten-rings agree exactly. So the corpus block is the srs net, of the other hand from the
8a setting I started from. Nothing in the charge part depends on the hand.

### Step 4 to 6. RESULT file read, claims checked, numbers recomputed
`own/own_checks_after.py`, `own/compare_saved_charge.py`, `own/wrap_row_on_corpus_block.py`.

## Frozen tests: my verdict against the RESULT's

| Test | RESULT says | My independent verdict | Agreement |
|---|---|---|---|
| K1 | holds | holds: 10 rings per contact; one distance multiset for all rings | yes |
| K2 | holds: 216 cells at 216 spheres, 512 at 512 | holds: same counts on my own net; exactly 3 rings per cell, 2 cells per ring; d2 d1 = 0 in whole numbers; ranks 215/106/215 and 511/254/511; no extra triples | yes |
| K3 | holds | holds: cell centres are the inversion image of the sphere sites with joins carried to joins; hand number opposite | yes |
| F1, R | holds | holds; an identity (d1 d0 = 0). Drift of any count over t = 200: 7.6e-14 | yes |
| F1, S | zero without P; holds with P | same; with P in the sense of local conservation | yes, with the reading noted |
| F2 | holds for both, within 0.9 per cent | holds: 396 pairs, 8 d to 17 d, like and unlike sites: within 0.74 per cent of sqrt2/pi (0.79 with 64^3 alone); same table from the cell matrix | yes |
| F3 | R fails; S only with P | same | yes |
| F4 | R fails; S holds | same | yes |
| F5 | R holds; S holds with P | same; with P exact for rows of one class (field identical to 7.5e-15) | yes, see D1 |
| Charge overall | PASS ONLY WITH THE ANGLE | PASS ONLY WITH THE ANGLE | yes |

The frozen tests are quoted verbatim in the RESULT (all fifteen strings checked by program) with the frozen
thresholds. The prereg file is unchanged since its commit `54e6b0e` (2026-12-22 00:01:01); the result was first
committed at 00:17:09 and had eight lines added at 00:45:08 (the "correction and addition"). Git shows the
order of the commits and nothing more.

## Was each PASS a real test?

| Pass | Real test, or true by construction? |
|---|---|
| K1, K2, K3 | Real properties of this particular net. They could have failed for another net. They match what the crystal-net literature says of srs (from my memory, not retrieved): one kind of ring, tiles of three ten-rings, dual net the mirror image. K2 is the genuine finding for the corpus, whose own notes treat the rings as having no cells. |
| F1, reading R | Identity for any energy that depends only on ring sums (assumption M2). The RESULT gives the reason in words, which amounts to saying so. |
| F1, F3, F4, F5, reading S with P | Identities once P is assumed: whole numbers by definition, built from the numbers and not the rates by definition, the row movable at no cost because a whole turn of a contact is declared no change. Not at risk. |
| F2 | A numerical test with a threshold. It is the far field of a three-dimensional net with cubic symmetry, so it must hold far enough out; the content is that 8 d is far enough (it is 11 per cent off at 2.45 d). |
| F3, F4 failing for R | Also by construction, and predicted in the frozen E6. |

Is the RESULT honest about it? Mostly. It says the angle is "assumed", that "everything in §4 that passes
needs it", and its 2026-12-22 addition says the medium is compact lattice electrodynamics and the count its
magnetic monopole. It does not say that four of the five passes were never in doubt.

## Discrepancies

**D1 (medium). §4.5: "That part depends on where the two counts are and not on the row."** False on a periodic
block. The block part depends on which way round the block the row goes.
- Corpus 4^3 block, saved set-up imported unmodified (`own/wrap_row_on_corpus_block.json`): pair 4 apart,
  least energy 24.804712 (block part 0.539744) with the saved row; 38.375418 (14.110450) and 30.973214
  (6.708247) when the row is changed by the closed sheet that separates the saved script's own two rows for
  the pair 10 apart. Same for pairs 2, 6 and 8 apart.
- My own block (`own/own_charge.json`): 28.709659 for two rows of one class, 34.878162 for a row round the
  other way; the Coulomb part 26.782002 is the same in all three.
- For the pair 10 apart the two saved rows are of different classes (the RESULT says so). Their energies are
  equal (30.0638) but their relaxed ring fields are not (largest difference 0.196; largest ring field 0.349
  against 0.361 turns). That equality is a symmetry of that pair's position, not evidence that the row stores
  nothing. So five of the six "same energy" lines test the claim; the sixth is equal for another reason.
- Effect on F5: none in an unbounded medium.

**D2 (low). §4.3: "The energy stored in the field of one unit by itself ...: 0.7822, in the same units."**
0.7822 is the self term G(0). In the units of that section the stored energy is half of it, 0.3911. §6.2 uses
the correct (1/2)(2 pi)^2 x 0.7822 kappa = 15.4 kappa, so nothing downstream changes. My G(0) = 0.782197.

**D3 (low). The column headed "frozen method" in §4.3 is not the frozen method.** The frozen note asked for one
grid of at least 64^3 wave vectors. The script extrapolates a 48^3 grid (below the minimum) against a 96^3
grid. §9 discloses this. A single grid cannot give the test at all (raw 64^3 values of R x G run from 0.30 to
0.38 because of the grid's constant offset), so some extrapolation was needed. The two-grid column is biased
low at large R (0.993 at 17 d where the true value is 0.999). My three-grid values agree with the RESULT's
"extra: block term removed" column to 1.5e-4 at every distance and with the main column to 0.6 per cent. The
verdict is the same either way.

**D4 (low). One saved diagnostic does not reproduce.** `angle_whole.json`, pair 10 apart: fresh run gives 60
contacts and 0.499, saved has 53 and 0.492. The entry comes from a least-squares fit after rounding, for a case
in which no whole-number solution exists, so its digits are not meaningful. The RESULT uses only its
qualitative outcome (the two rows go opposite ways round the block), which the residual 0.03125 supports in
both runs.

**D5 (low). Passes that were not at risk are listed as outcomes** (see the section above). Also, two verdicts
have no computation behind them in the saved scripts and rest on argument alone: F1's "kept in time" (nothing
was stepped in time, by the note's own rule) and F5 for reading R. My own runs support both.

No other discrepancy found in the charge part.

## Numbers recomputed

| Quantity | RESULT | Mine |
|---|---|---|
| long-wave stiffness | 0.176777 = sqrt2/8 | sqrt2/8 analytically (2 over the cell volume 8 sqrt2) |
| far coefficient | sqrt2/pi | 0.450158 analytically; numerically approached from both sides |
| self term G(0) | 0.7822 | 0.782197 (64/96/128 extrapolation); saved two-grid 0.782198 |
| pair energy with P | 4 sqrt2 pi kappa d/R | 17.7715 kappa d/R, same |
| field energy of one unit | 15.4 kappa = 0.87 alpha hbar c/d | 15.4399 kappa = 0.8688 alpha hbar c/d |
| d for the electron's rest energy | 2.4 fm | 2.448 fm (alpha hbar c = 1.43996 MeV fm, 0.510999 MeV) |
| excluded by | about 5e12 | 4.9e12 (against 5e-28 m) |
| at 6e-18 m | about 400 electron masses | 408 |
| kappa, rho, sqrt(kappa rho) | formulas of §6.1 | algebra checked; uses c^2 = 32 kappa d^2/rho, which my own ring matrix gives as 32.0000000000 in five directions |
| grain bound 5e-28 m | from §3.5 (wave part) | arithmetic only: 1.973e-16 / (7.32e11 x sqrt(2 x 7/48)) = 4.99e-28 m. The formula for beta and the convention were not checked by me. |
| §4.5 table | 6 rows | every entry equals the saved angle.json, rounded |
| §4.3 table | 17 rows | every entry equals the saved charge.json, rounded |
| §2 table | 13 rows | every entry equals the saved struct files and my own counts |

"Exact" claims in scope: the 2026-12-22 addition says the figure 0.87 "is exact" for the frozen ring energy.
In my work the unit's least energy is exactly 2 pi^2 G(0) kappa for that energy (it is quadratic at fixed
whole numbers, and the largest ring field round one unit is a third of a turn, below a half), so there is no
small-signal approximation in it; the number itself is a lattice sum, 0.8688 to four figures.

Corpus quotations in §8 (five lines in three files) were read at the cited line numbers and are as quoted.

## What I verified directly, and what I only inferred

Verified by my own independent construction and code:
- The net, its ten-rings, the cells (K1, K2, K3) on 3^3 and 4^3 blocks and per primitive cell.
- Reading R: conservation (exact evolution), Gauss, Coulomb pair energy, real-valued count, sign reversal.
- Reading S: zero count without the angle; with the angle the whole-number count, Gauss, the pair energy from
  the cell matrix, the row equivalence and its limit on a periodic block.
- Local, not cell-by-cell, conservation with the angle (time-stepped run on a 3^3 block).
- G(0), the far coefficient, and all the physical arithmetic.
- That the corpus net is the mirror image of the textbook 8a net, joins and rings included.

Resting on rerunning the saved code or on reading:
- The specific energies of the six pairs in the §4.5 table (I reran them; my own block used different cells,
  so the numbers are not comparable one for one; the structure of the result is the same).
- That the two rows for pairs 2 to 8 apart differ by whole turns of 62 to 95 contacts (rerun reproduces; my own
  work showed only that the difference is a ring-sum pattern of contact numbers, not its whole-number form).
- The eigenvalue comparison of the two matrices as printed (my own gives 6.7e-15 on my net).
- Statements about other notes (derivation 3's assignment, the 6e-18 m bound, the stock-take table).

## Limits of this audit

- The wave part (T1 to T5, §3) was not audited. `waves.json` and the wave scripts were not run or compared.
- Infinite-net values come from extrapolating three finite grids; the two- and three-point extrapolations of
  G(0) agree to 3e-8.
- The time-stepped run is one start on one small block at six amplitudes. It shows what can happen, not rates.
- I cannot tell from the repository whether anything was computed before the freeze; the commits are sixteen
  minutes apart and in the right order.
- The crystal-net facts I compared against are from memory, not retrieved.
- Nothing was written outside this folder. No repository file was changed; only read-only git commands were
  used; the repository engine was not run. The Python cache files under `src/ave/core/__pycache__` and
  `src/ave/topological/__pycache__` in the repository (ignored by git) carry the time 01:08:17, before my
  first import of the corpus builders (about 01:36); my runs found them up to date and did not rewrite them.
