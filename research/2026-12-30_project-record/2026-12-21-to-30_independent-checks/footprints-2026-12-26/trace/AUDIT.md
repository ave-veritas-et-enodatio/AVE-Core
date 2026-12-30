# Trace of figures and sources, 9PM (scripts not rerun; saved outputs, git objects and web pages read)

| id | sev | where | says | is | evidence |
|---|---|---|---|---|---|
| T1 | high | result s.7; living "how far the sums can be trusted" | corner: ring sums too high by 1-4 in 100 "as long as the piece is full of rings" | at the foam's own ratio (0.27) the corner has gone dark and ring sums miss by 16.1 and 18.0 in 100; 1-4 is at 0.03 and 0.10 only. Sign (against rings) does hold | out/fp_corner.txt |
| T2 | medium | result s.6 table, s.4 Q2129, s.11; living | level at 0.31; 0.2/0.6 at 1.5x; "not under 0.3", "not over 1.5" | the two ways of summing differ there by far more than the margin; by the test note's own yardstick these are not decided | balance_*.json ways_differ: 47/53 at inertia 0.25, 17/20 at 0.4, 2.8/3.1 at 1.5x |
| T3 | medium | result s.1, s.11; living | steps over 1.5x: 24 not enough; inertia not under 0.3; without quarks a string | each holds only with the other number at its assumed value (2x steps at inertia 2.5: rings win 1.66/1.90; 1.5x steps need 0.95/0.85) | balance_*_{1.5,2}_inertia |
| T4 | medium | result s.4; living | six hold | test note says four (Q2125, 26, 27, 32) could hardly fail; neither text says so | prereg s.5 |
| T5 | medium | result s.5, s.15; living | two and three kinds enough, one not (Assaad-Grover) | their N is one fermion state per site (flavor); a "kind" here is four (two particles x two states); not comparable. Cost is h per link, N h in the Hamiltonian | arXiv 1607.03912; fp_common.py, fp_small.py |
| T6 | medium | result s.15 | Wang-Wen-Witten quote and gloss | about 4d SU(2) with half-integer isospin fermions; holds only without the new anomaly (odd number of isospin 4r+3/2 multiplets blocks it) | arXiv 1810.00844 |
| T7 | low | s.6 table | 9.1; -1.3 | 9.0487 -> 9.0; -1.24996 -> -1.2 (double rounding) | balance json |
| T8 | low | s.15 | all 2,491 stored numbers came out the same | 2,491 is the count at 903a663a; 2,515 now; same to about 1e-13 only | git json |
| T9 | low | s.7 | lowers dark by 0.13 | 0.13 alike, 0.16 by area | dark_voxel |
| T10 | low | s.5 foams | (not said) | same method on Kelvin gives 3.03/3.99 against 2.83/3.43 | fp_foams_kelvin_*.txt |
| T11 | low | s.5 | half a step off raises kinds needed by under one | slope about 0.32 step a kind: half a step is 1.5 kinds, unless it shrinks with the number of kinds (not said) | balance kinds |
| T12 | low | s.11 | five leave, one joins | 9PL row "lines count odd or even, walls alike from both sides" is missing | 9PL s.7 |
| T13 | low | s.15, living | Gazit quote | cut before "with a negative coupling" | arXiv 1607.03892 |
| T14 | low | s.15, s.6 | Zache "optimal" sentence | about one space dimension only; paper says the simplicity is special to it | arXiv 1802.06704 |
| T15 | low | s.4 Q2129 | "takes less inertia" at half steps holds | rows start at 0.4, above the 0.31 found at full strength; inferred from trend | balance_*_.5 |
| T16 | low | s.8 | fourteen particles, "and so do neutrons and atoms" | neutron is one of the fourteen | 9CA Q413 |

Confirmed: Q2125-Q2132 quoted word for word (all eight compared by script); prereg = blob at 76f0e41a; result = blob at 07473e8b; balance table, kinds lists, joules of s.9.
