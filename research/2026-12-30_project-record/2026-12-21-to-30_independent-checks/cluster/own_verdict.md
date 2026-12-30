# Own verdict, written before opening the saved scripts, outputs or RESULT
Scripts: own_small.py, own_hop.py, own_lock.py, own_lock_full.py (outputs own_*.out).

| Test | Verdict | Numbers |
|---|---|---|
| R1 | pass | E0 0.279508497187 (off formula -6.2e-15, 40-digit check); rms 0.060602806 turn, |l|<=12 and 16 (also 24) |
| R2 | pass | slip 1.218e-14 (40 digits), analytic e^-34 scale |
| R3 | pass | weight 0.9999999999977; gap 380.52171 (380.52192 for the second) vs 380.52181 |
| R4 | pass | largest spacing difference 2.39e-4 J (U=1, J/U=1/6), limit 1e-3 |
| R5 | pass | difference 0.224-0.289 J^2/U, limit 2; P1->P2 change / P0->P1 change at most 0.0202, limit 0.2 |
| R6 | pass | R=2.78e-5 (cut 1), 3.121036e-5 (cut 2); converged 3.12159e-5 |
| R7 | pass | R rises 3.1e-5, 0.0989, 0.5318, 0.7204 at cut 2; larger space 0.7347+ |
| R8 | **FAIL** | slip ratio 0.02965 at J/U=2, cut 2 (limit: above 0.1); larger space 0.0243. A winding IS a rather sharp level at J/U=2. (Cut 1 would give 0.153: a truncation artefact) |
| Y1 | pass, by construction | the raising operators commute |
| Y2 | pass, by construction | C(5,2)=10; capacitor energies 2U and U. Field energy ignored in the frozen wording |
| M1 | pass | 0.6846532019 (off 5.1e-9) at 10; 1.3e-14 at 14 |
| M2 | pass | split 4e-16, third 0.482969 t above; no pole second 0.286462 t above. Exact: two 5-chains with first bond sqrt3, decoupled by 1+w+w^2=0 |
| M3 | pass | splits below 2e-12 t; spacing ratio 0.999195, 0.999132, 0.998943, converged by N=4 |

Overall rule: numbers verdict = STAND. Locking: DOES NOT LOCK at the edge (R6); HOLDS STEP at large coupling (R7); the third clause may NOT be stated (R8 fails), and claim part 5's last clause is contradicted at J/U=2.
Readings taken: "eight pairs" = 2 U x 4 J/U. R4 uses the first-order model with the frozen harmonic sigma^2. E1(pi) = second level over all momenta (I checked the full space at cuts 1 and 2; it lies at zero momentum).
