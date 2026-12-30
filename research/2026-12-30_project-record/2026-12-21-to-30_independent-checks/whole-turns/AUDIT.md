# Independent audit: "Whole turns and h" (key whole-turns)

Auditor's folder: /home/user/audit/run2/whole-turns/
Frozen note: research/2026-12-22_contact-pattern-medium-whole-turns-and-h_prereg.md (commit 306896f, 2026-12-22 10:26:13)
Result note: research/2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md (commit 716be53, 2026-12-22 10:35:17)
Saved material: /home/user/audit/saved/contact-pattern/whole-turns/ (wh_sums.py, lk_field.py, cp_bloch.py, corpus_loader.py, sums.json)

## 0. Bottom line

Every frozen test comes out in my own work as the result note says it does: H1 holds, H2 holds,
H3 fails, H4 holds, H5 fails, H6 fails. The overall lines follow: WHOLE AND TIED; cell count RULED
OUT, sphere count ADMITTED; NOT YET the electron's charge. Every number I checked in the result
note is the number in the saved output, and the saved script reruns byte for byte.

What does not hold up is one piece of wording, not a number. The two passes behind "WHOLE AND
TIED" are not findings about this medium. H1 is the assumption Q (with P and M2) restated. H2's
value of one quarter is forced for any angle-valued field of this kind on any net with any
constants; "the two units multiply to h" is 2 pi times hbar, the two assumptions multiplied. The
result note says h is put in and names Dirac's condition, but it also says the relation "comes
out of the medium" and that "what the medium adds is the tie". That overstates. Only the 2 per
cent closeness at 8 d and beyond is a property of the srs net, and it is a weak test.

One discrepancy of medium weight (wording), two of low weight. None changes a verdict.

## 1. Order of work

1. Read the frozen note in full. For definitions only: the two earlier frozen notes it names
   (wave-and-charge-count, lock-and-mass) and, in the 2026-12-21 boundary note, the table W1 to W6
   and the four items of its section 3.2 that define W3 to W6. Nothing else.
2. Wrote my own code and derivations, then own_verdict.md, before opening anything saved.
3. Copied the four saved scripts into rerun/, ran wh_sums.py 48 96 unmodified
   (python3 -B, PYTHONDONTWRITEBYTECODE=1, so nothing was written into the repository; the
   listing of the repository's byte-code folders is the same before and after:
   pycache_before.txt, pycache_after.txt).
4. Only then read the result note.

Nothing under the repository, /home/user/audit/saved, /home/user/audit/reported or
/mnt/project-files was created, changed or deleted. Git use: git log, git show, git diff only.
The simulation engine, its solvers and its tests were not run. No memory tool, no sub-agent.

## 2. What I built and derived myself (own/)

| file | what it is |
|---|---|
| own/aud_net.py | srs net from the textbook description (I4_1 32, positions 8a, cube side 2 sqrt2 d). Own search for ten-rings and for cells. Own wave-vector matrices: zero marks to contacts (6x4), contacts to rings (6x6), rings to cells (4x6). |
| own/aud_sums.py, aud_sums.log, aud_sums.json | long-wave speed; S and T on grids of 16, 24, 48, 96 cubed, through k = 0 and shifted; Green functions of both nets on 48, 96 and 192 cubed |
| own/aud_block.py, aud_block.json | own real-space block of 4x4x4 cubes: 512 spheres, 768 contacts, 768 ten-rings, whole-number matrices |
| own/aud_extra.log, aud_h2_ranges.log | long-wave limit of the net's Laplacian; the physical numbers; H2 ranges over all kinds of site |
| own_verdict.md | my verdict on H1 to H6, written before step 3 |

Own structure results: 4 spheres, 6 contacts, 6 ten-rings, 4 cells per repeating cell; no closed
path shorter than ten; every contact on 10 rings; every cell bounded by 3 rings, every ring shared
by 2 cells; rings of a zero-mark shift vanish (1e-14, and exactly 0 in whole numbers on the
block); ranks 4, 2, 4. Both waves have lambda/(kd)^2 -> 32.000000 in six directions, so
c^2 = 32 kappa d^2/rho. The two waves are equal at every wave vector, and equal to the closed form
the saved script uses (my matrices, 2000 random wave vectors, 6e-14). The net of cells has the
same Laplacian spectrum as the net of spheres (5e-15). The least ring energy at fixed whole
numbers is the Coulomb sum on the net of cells (projector identity, 9e-16). The lowest branch of
the net's Laplacian is 0.5000000 k^2 in every direction, which gives R G -> sqrt2 d/pi exactly.

Own derivations on paper (in own_verdict.md):
- H1: p = n hbar on each contact from the single-valued wave function of an angle; the sphere
  count generates the zero-mark shift and commutes with both parts of the energy.
- H2: alpha_sphere = hbar R G_s/(rho c) -> g^2/4pi; alpha_cell = (2 pi)^2 kappa R G_c/(hbar c)
  -> pi/g^2; product (2 pi)^2 (R G)^2/32 -> 1/4. Also the general argument: with any eps and mu,
  the strengths are hbar/(4 pi eps c) and pi/(mu hbar c), product 1/(4 eps mu c^2) = 1/4. Checked
  by hand on the simple cubic net as a second example: R G = d/4pi, c^2 = kappa d^2/rho, product
  again 1/4.
- H3/H4: sigma^2 = (g^2/2) S from the zero-point spread of each moving pattern; on the block the
  768 rings all have the same swing to 14 digits.
- H5: overlap of the two resting Gaussians = exp(-pi^2 T/g^2); checked by direct matrix algebra
  on the block for one ring.
- H6: energy of a unit = pi G(0)/(2 sqrt2) times its own strength times hbar c/d.
- The step pi^2 kappa/6 quoted from the lock result: each ring's share in the moving patterns is
  2/6, so the stiffness is 3 kappa and the step is (3/2)(pi/3)^2 kappa. Agrees.

## 3. My numbers against the saved output and the result note

| quantity | mine (independent) | saved sums.json | result note |
|---|---|---|---|
| G(0), 48 / 96 / extrapolated | 0.7701282 / 0.7761632 / 0.7821983 (0.7821970 from 96,192) | same to 10 digits | 0.782198 |
| R G pi/sqrt2, spheres, three directions, 8 to 16 d, site kind 0 | 0.99274 to 0.99644 | 0.99274 to 0.99642 | 0.9927 to 0.9964 |
| same, all four kinds of site | 0.99274 to 1.00537 | (not computed) | (not given) |
| product along the three directions, 48/96 | 0.2464 to 0.2527 over all kinds of site | 0.2470 to 0.2504 (kind 0 of each net) | 0.2470 to 0.2504 |
| product, with a 192 grid added | 0.2470 to 0.2530 | - | - |
| product at long distance | 0.25 (analytic; numerics 1.0002 to 1.0006 of sqrt2/pi at 16 d) | 0.25 (by formula) | 0.25 exactly |
| S, 48 and 96 | 1.79853516, 1.79853540 (shifted: 1.79853547, 1.79853542) | 1.79853516, 1.79853540 | 1.798535 |
| S, 768-contact block | 1.7963523324950443 (own block) | 1.7963523324950443 (corpus block) | 1.7964 |
| T, 48 and 96 through zero | 0.06530861, 0.06532841 | same | 0.065309, 0.065328 |
| T, limit | 0.065335 (shifted 96: 0.0653334) | 0.06533501 | 0.065335 |
| T, block | 0.062964413 | 0.062964413 | 0.0630 |
| swing, cell unit as charge | 3.13153 turns | 3.131532 | 3.13 turns |
| swing, sphere unit as charge | 0.045704 turn | 0.045704 | 0.0457 turn |
| lowest excitation, g^2 = 430.5 | 380.52 hbar c/d | 380.52 | 380.5 |
| exponent at g^2 = 0.0917 | 7.032 | 7.0319 | 7.03 |
| mass number | 0.868802 | 0.868804 | 0.8688 |
| d for the electron | 2.4482 fm, 4.90e12 times 5e-28 m | - | 2.448 fm, 4.9e12 |

Rerun: rerun/sums.json is byte-identical to the saved sums.json (cmp), run time 14 s. The script
printed in the result note's appendix is identical to the saved wh_sums.py, and all 105 numbers
of sums.json appear in the appendix listing at 10 significant digits. cp_bloch.py run on its own
prints 6 contacts, 6 rings, 4 cells and closure to 6e-15; it has no saved output to compare.
lk_field.py was only imported (its main part belongs to the lock result).

## 4. Reading of the saved code

- It computes what the frozen tests ask. No tolerance is loosened, no branch is skipped, nothing
  is caught and hidden, no test is swapped.
- H2: the "exact long-distance value" 0.25 in sums.json is a formula, (2 pi)^2 (sqrt2/pi)^2/32,
  not a computed limit. The 32 and the sqrt2/pi are taken from the earlier result. I confirmed
  both independently (section 2), so the entry is right, but the script by itself does not show
  it.
- H2 "three frozen directions" uses only the first kind of site of each net. The four kinds are
  not alike along [110] and [111] (spread about 1 per cent at 8 d). See D2.
- R is read from 8 d to 16 d. The frozen text says "R >= 8 d" with no upper end. Some upper end is
  unavoidable, and the choice is sensible: with only the 48 and 96 grids the periodic block bends
  the result at large R (my 48/96 products at 17 d: 0.2466, 0.2472). With a 192 grid added the
  product tends steadily to 0.25. Not listed as a discrepancy.
- S and T use the closed form of lambda, checked in the script against the matrices at 200 wave
  vectors and by me against my own matrices at 2000.
- ALPHA is 1/137.035999 in the script, 1/137.036 in the frozen text. Changes the eighth digit.
- The "size of the addition" in the opposite limit is taken as 2 kappa (the cosine coefficient);
  I took kappa (the coefficient of one sense). 2e-6 against 1e-6. Either way the limit applies.

## 5. Each claim of the result note

| claim | my verdict |
|---|---|
| H1 holds (sphere count whole multiples of hbar, kept at each sphere) | confirmed, on paper and by the whole-number check d1 d0 = 0. Built in: see section 6 |
| H2 holds: product 0.2470 to 0.2504 along the frozen directions, within 1.2 per cent | confirmed as a pass (inside 2 per cent). The quoted range is for one kind of site; over all four kinds it is 0.2464 to 0.2527, 1.45 per cent (D2) |
| product exactly 1/4 at long distance; alpha_cell = pi/g^2, alpha_sphere = g^2/4pi | confirmed analytically and numerically |
| "one unit of each multiplied is h ... here it comes out of the medium" | overstated (D1) |
| H3 fails: 3.13 turns | confirmed |
| H4 holds: 0.0457 turn | confirmed |
| lowest excitation 380.5 hbar c/d; limit applies (2e-6); 311 times the top of the band | confirmed (380.52; 310.7; band top lambda = 48 in my grids) |
| 12.5 TeV at 6e-18 m, 1.5e14 GeV at 5e-28 m, 31 GeV at 2.45 fm | arithmetic confirmed (12 514 GeV, 1.502e14 GeV, 30.7 GeV). The lengths 6e-18 m and 5e-28 m are from earlier notes, not checked here |
| chance of a ring beyond half a turn 0.87 and 7e-28 | arithmetic confirmed. It is a Gaussian tail 11 standard deviations out, an estimate inside the wave theory, not a frozen test |
| "1/137 is about five inside the frozen limit and about nine inside that estimate"; 0.14 turn on cubic grids | confirmed: 4.79 and 9.38; 0.1403 |
| H5 fails for the sphere count | confirmed; built in |
| cell unit: T = 0.06533, exponent 7.03, overlap 9e-4 | confirmed (derivation and numbers) |
| H6 fails: 0.8688 alpha hbar c/d, 2.448 fm, 4.9e12 | confirmed |
| lock = 15.44 kappa = 29.8 hbar c/d = about 1e13 GeV at the bound; 68.5 charges | confirmed: 15.440; 29.764; 1.17e13 GeV; 68.518 |
| kappa, rho and sqrt(kappa rho) = 10.9 hbar with the sphere unit as charge | algebra confirmed (10.905) |
| time-reversal table | confirmed; same as my own table |
| strong reading of M2 leaves light and the cell units only | confirmed |
| W2 cap: more than 1e18 tesla below 6e-18 m; ring area at most 7.96 d^2 | arithmetic confirmed (7.2e18 T; 7.958) |
| W1 to W6 "all follow" under Q | W1, W2, W5 agree; W3 as qualified in the note; W4 and W6 overstated (D3) |
| block: S within 0.12 per cent, T 3.6 per cent low | confirmed (0.121, 3.63) |
| every frozen expectation right | confirmed against the frozen X1 to X7 |
| no frozen test changed | confirmed: all nine quoted lines are verbatim in the frozen note, which is identical to its commit 306896f |

## 6. Were the passes real tests?

- **H1: built in.** Whole values come from two clauses that were assumed: the number is an angle
  (P) and a state is unchanged by a whole turn (Q). Keeping comes from M2. It holds on any net
  and could not have failed. The result note is open that it follows from Q and says "h is put
  in", but it does not say in so many words that H1 was not a test. One reading it depends on:
  the wave function must come back to itself with no phase. If only the state up to a phase is
  required, each sphere's count is offset by a fixed non-whole amount. The frozen wording can be
  read either way; the result takes the strict one without saying so.
- **H2: the value is built in; only the closeness at 8 d is a test, and a weak one.** One quarter
  is Dirac's condition and holds for any such field. kappa, rho, d and hbar cancel by algebra, so
  "whatever kappa, rho and d are" tests nothing. The only thing that could have failed is the
  net's short-range correction exceeding 2 per cent at 8 d; it is about 1.5 per cent at worst.
  The result note is honest that this is Dirac's condition and that h is put in. It is not honest
  enough in the phrases "here it comes out of the medium", "8 over 32 is the two Coulomb numbers
  of the net against the number in its speed of light" and "what the medium adds is the tie".
  The same 1/4 comes from 1 over 4 on a cubic net.
- **H4: a real comparison, with a foreseeable outcome.** Counting alone (10 rings per contact)
  bounds S by (2/6) sqrt 30 = 1.826, so the swing could not exceed 0.0461 turn at g^2 = 0.0917
  whatever the sums gave. The limit of 0.1 turn was set by the author in the same frozen note
  that wrote down the expected 0.045. The result is frank that the srs net's own change-over is
  not known. The margin is real: a factor 4.8 in strength to the frozen limit, 9.4 to the
  cubic-grid scale.
- H3, H5, H6 are failures, reported as failures. H5 is built in (the model has nothing that
  carries a sphere count). H3 was certain once g^2 = 430 was known. H6 is a real number against a
  real bound and misses by 4.9e12.
- The frozen note itself says the strengths, their product and the two values of g^2 were in
  hand before freezing, and it lists the outcome of every test in advance. All seven expectations
  came out right. The tests were therefore not blind; the note does not pretend they were. The
  frozen note and the result were committed nine minutes apart; I cannot tell from here what had
  been run before the freeze.

## 7. Discrepancies

- **D1 (medium, wording).** "WHOLE AND TIED" rests on two passes that are true by construction.
  The result says the tie "comes out of the medium" (section 0 item 1) and that "what the medium
  adds is the tie" (section 8). The units multiply to h because one is 2 pi by P and the other is
  hbar by Q. The strengths multiply to 1/4 on any net. Nothing about the srs medium is shown by
  it beyond a 2 per cent convergence at 8 d.
- **D2 (low).** The H2 range "0.2470 to 0.2504 ... within 1.2 per cent along the frozen
  directions" is for the first kind of site on each net only. Over all four kinds, same grids,
  same directions, same 8 to 16 d: 0.2464 to 0.2527, that is 1.45 per cent. Still a pass, and
  inside the note's own all-pairs bound 0.2457 to 0.2541.
- **D3 (low).** In the W table, W4 (whole units through the near field) is marked "follows" with
  no reason, and W6 "follows, because Q includes the standard rule for what a measurement finds".
  The frozen Q is the commutator and the whole-turn clause, "No other rule is added", and the
  frozen question was what follows "from Q alone". W4 and the counting half of W6 are facts about
  the thing that absorbs, which this model does not contain. The note's own closing line ("bought
  with the assumption, not explained") limits the harm.

## 8. Verified directly, and only inferred

Verified directly (own code or own derivation, independent of the saved scripts):
the structure of the net, rings and cells; c^2 = 32; the closed form of lambda; S, T, G(0) and
R G(R) on both nets; the block values of S and T; the formulas sigma^2 = g^2 S/2, exp(-pi^2 T/g^2),
the two strengths and their product; the far-field value 1/4; the verdict on each of H1 to H6;
the time-reversal table; all arithmetic with physical constants listed in section 5.

Inferred or by rerun only:
the all-pairs bound 0.2457 to 0.2541 over 5,288 and 5,286 pairs (rerun only; my own sample was
same-kind pairs along the three directions); that the corpus's block and net builders give the
same net as mine (inferred from identical S and T to 16 digits and the same closed form); that a
swing of 0.046 turn means light is in fact free on the srs net (the frozen rule defines it so;
the net's own change-over is not computed by anyone here); that the overlap 9e-4 means the cell
unit actually moves (no rate was worked out, as the note says).

Not checked:
the bound 5e-28 m and the weaker bound 6e-18 m (earlier notes); what the earlier results assumed
about time reversal beyond what their frozen notes say; the three literature citations; the
value 1/g^2 = 0.643 for cubic grids (I only reproduced the 0.14 turn from it).

## 9. Limitations

- H1 and the reported items are paper arguments; I re-derived them, and checked the one
  whole-number identity they rest on, but there is no numerical experiment that could test them.
- My Green functions use the same kind of sum as the saved script (a periodic grid of wave
  vectors), though with my own matrices and a third, larger grid.
- I did not rerun lk_field.py's main part; it belongs to the lock result.
