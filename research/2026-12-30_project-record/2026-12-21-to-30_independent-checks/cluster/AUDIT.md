# Audit: exact levels of three small clusters

All paths are relative to /home/user/audit/run2/cluster/ unless absolute.

## Bottom line
The numbers are right. All 13 frozen tests were redone with independently written code, and every quoted level, spacing
and ratio agrees. By the frozen letter TWO tests fail, R1 and R8, not one. R1 fails only because the frozen note printed
a rounded target (miss 2.8e-9, allowed 1e-9). The frozen overall rule requires R1 to R5, Y1, Y2 and M1 to M3 all to hold,
so applied as written it returns "NOT ALL STAND". The RESULT headline says "THE EARLIER NUMBERS STAND". It discloses the
miss openly, in the title, section 1 and section 5, but it overrides its own rule. In substance R1 holds to 1e-14.

## Order of work, and an interruption
The work was done in two sittings; the first was interrupted before this report.
1. Frozen file read, own code written and run (own_small.py, own_hop.py, own_lock.py, own_lock_full.py).
2. own_verdict.md written 02:39:08 (own_verdict.time); saved scripts copied in the same second, reruns 02:41 to 02:55.
3. RESULT read. After that: own_after.py, the 3-pair run (own_hop_c.out), larger count cuts (own_lock_b.out, and
   own_lock_big.py/.out in the second sitting). These are convergence checks and changed no verdict on R2 to M3.
The second sitting did not see the first happen; the order is taken from file times. It read all code and outputs again.

CORRECTION to own_verdict.md: it lists R1 as "pass", judged against the formula. It did not notice that the printed figure
0.2795085 is missed by 2.81e-9. By the letter R1 FAILS. own_verdict.md is left as written; this is the correction. The slip was
noticed only in own_after.py, after RESULT was opened, so this point was not found independently.

## Frozen tests, own work
| test | by the letter | own numbers | could it have failed? |
|---|---|---|---|
| R1 | FAIL (drafting) | E0 0.279508497187, minus formula -6e-15 (40 digits); rms 0.060602806 turn | weak: harmonic well with exp(-34) corrections |
| R2 | pass | slip 1.218e-14 at 40 digits; double precision shows only round-off | weak: fixed by exp(-34) |
| R3 | pass | weight 0.9999999999977; gap 380.52171 | weak: diagonal term about 380 against tiny kappa |
| R4 | pass | largest 2.39e-4 J | real, but too loose to see F (D3) |
| R5 | pass | 0.224, 0.289, 0.248, 0.219 J^2/U; pair ratio at most 0.0201 | real, loose (limit 2; second-order theory gives about 0.25) |
| R6 | pass | 2.78e-5 and 3.121e-5; converged 3.1216e-5 | real, large margin |
| R7 | pass | 3.1e-5, 0.0989, 0.5319, 0.7204 | real |
| R8 | FAIL | 0.02965 at cut 2; converged 0.0207 | real, and it failed |
| Y1 | pass | same state exactly | no: raising operators commute, sign +1 is put in |
| Y2 | pass | 10 states, 6 at U, 4 at 2U | no: counting, and U/2 n^2 is put in |
| M1 | pass | 0.6846532019 and 0.6846531969 | weak: harmonic |
| M2 | pass | split 4e-16; 0.482969; 0.286462 | follows from 1+w+w^2=0, but a check of the net's geometry |
| M3 | pass | splits below 2e-12 t; ratios 0.999195, 0.999132, 0.998943 | twofoldness by symmetry; the 1 per cent spacing is real, but predictable from the small jitter |

Own net: the srs net was built as the K4 crystal, not with the repository builder. It gave 15 ten-rings per sphere and
a cell of 14 spheres and 15 contacts.
Derived by hand: at the pole the cell splits into two 5-site chains with first bond sqrt(3), so the lowest level is
-sqrt(3+sqrt 2) t = -2.101003 t, twice, and the third is minus the golden ratio.

## Convergence in the cut-offs
Locking (own_lock_a.out, own_lock_b.out, own_lock_big.out). S = largest allowed sum of n^2, with |n| up to 5.
| J/U | R, cut 2 (quoted) | R converged | slip, cut 2 (quoted) | slip converged |
|---|---|---|---|---|
| 1/6 | 3.121e-5 | 3.1216e-5 | 2.767e5 | 2.766e5 |
| 1/2 | 0.0989 | 0.0997 | 12.64 | 12.49 |
| 1 | 0.5319 | 0.5432 | 0.396 | 0.370 |
| 2 | 0.7204 | 0.752 | 0.0297 | 0.0207 |
At J/U=2, S=20, 28, 34, 40 give R 0.7347, 0.7496, 0.7515, 0.7519 and slip 0.0243, 0.0211, 0.0208, 0.0207. The largest space had
18.9 million states. Quoted figures at 1/6 are converged; at 1/2 within 1 per cent; at 1 low by 2 per cent (slip high by 7);
at 2 R is low by 4 per cent and the slip ratio high by 43 per cent. RESULT says not converged at J/U of 1 and 2 and calls them a floor and a
ceiling. That is correct. No verdict changes; R8 fails by more.

Hopping (own_hop_*.out). Ring number cut 10 against 14: no change (tested at P=0 and 1). Pairs P=3 (1.1 million states):
J/U=0.01 and 0.05 unchanged to 4 digits. J/U=1/6: 0.4174 becomes 0.4219 (U=1), 0.3295 becomes 0.3328 (U=0.25).
RESULT says that row is unconverged and the true departure is larger: correct, by about 1 per cent.
Empty ring: converged at 12. Empty cell: 5e-9 off at 10, converged at 14. Quantum pole: converged at 4 levels per vibration.

## Rerun of the saved code (rerun/)
cl_cell, cl_lock, cl_ring were run unmodified and reproduce the saved JSON files (compare.out): same keys, 540 numbers,
differences at round-off except derived ratios of tiny differences (slip ratio about 3e5 differs by 2e-4).
cl_hub.py hard-codes /tmp/calc. Only its copy cl_hub_repointed.py was changed, two lines: the sys.path entry and the open()
of cl_cell.py now point to rerun/. It has no saved output; hub.out matches the weights quoted in RESULT 2.5.
cl_cell.py also puts /mnt/project-files/contact-pattern on the import path, so cp_bloch.py may have been read from there; it
is byte-identical to the audited copy. Nothing was written there: its __pycache__ dates from 22 December.
Reading the code: it computes what the frozen text asks. No loosened tolerance, skipped branch, hard-coded answer or hidden
failure. It contains no pass/fail logic; verdicts were made by hand in RESULT.
All 13 test quotes and both verdict rules in RESULT are verbatim. Neither note was edited after its commit. The commits are 9
minutes apart (16:35:19, 16:44:15), so git cannot show that nothing was computed before freezing.

## Discrepancies
- D1 (medium) The frozen Numbers rule returns NOT ALL STAND, since R1 misses; RESULT headlines THE EARLIER NUMBERS STAND and
  "one test failed" where two did. Rated medium, not high: the miss is a rounding slip, fully disclosed, and the substance holds.
- D2 (medium) "A ring alone needs six to twelve times the coupling at which the bulk locks" and "the bulk has locked long before"
  rest on the mean-field estimate J=U/6. I rederived that (J = U/(2z), z = 3), but the bulk's true edge was not computed.
  Mean field puts the edge too low for a net with three neighbours, so the factor is an upper estimate. A ring of ten also has
  no sharp locking point; 1 and 2 are just grid values.
- D3 (low) R4 cannot test the factor F. With F=1 the largest difference is 6.0e-4 J, still under 1e-3. The raw data do favour the
  frozen F (at J/U=0.01, U=1: 8.4e-6 against 1.15e-4), but the PASS alone does not support "the hop is JF/2".
- D4 (low) RESULT does not say which passes were true by construction. It calls Y1 and Y2 "the earlier statement made explicit",
  which is half way, but still lists them among numbers that "stand".
- D5 (low) The frozen note says M3 leaves out the unit's own line of push and pairs. RESULT omits this, while section 3
  concludes the field can be held fixed while a unit moves. M3 shows that only for the two cell vibrations about the pole.
- D6 (low) Section 0 gives a quarter of a per cent (J/U=0.01) and five per cent (0.05) as "on the ring"; these are for U=1 only.
  For U=0.25 they are 0.08 and 1.5 per cent (table 2.2 has both).
- D7 (low) Section 3 gives a winding's flux as about J/(10 kappa) of a unit; the frozen note and my derivation give
  J/(10 kappa + J). Section 4 calls R4 "as expected (1e-4 J or less)" while quoting 2.4e-4 J.

## Physical arithmetic redone
kappa 1.927746; hbar^2/rho 0.0162106; product 1/32; F 0.9992753; barrier 1.5855; exponent 34.03; hop phase jitter
0.0397 rad; 376.73 ohm over hbar/e^2 = 0.0917 = 4 pi alpha.

## Verified directly / only inferred
Verified by own code or derivation: all numbers in the test table, the convergence tables, the arithmetic above; also that
a second-order two-step hop J^2/(4U) explains the sign and size of the departure (0.225 against 0.224 at J/U=0.01, U=1).
Only from rerunning: neighbour correlation, mean square count, the independence from which ring carries the whole turn.
Not checked: the magnetic moment "10^15 too small", the full-medium figures (0.0457 turn, 0.9985), the claim that light is
not free in the locked bulk, and the bulk's true locking point.
