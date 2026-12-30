# Rerun audit: shell, lineend, lines (fieldlines)

Scripts were copied to WORK/rerun (with halfunit, onekind, notch, which fieldlines imports) and run there, one process at a time,
OMP/OPENBLAS threads 1, numpy 2.5.3, scipy 1.18.1. 128 runs, 45 minutes of run time, every exit code 0. Note-making, picture and
prereg-making scripts were not run. Untouched copies of the saved outputs: rerun/<set>/out_saved. Field-by-field log: cmp.txt.
Timings: logs/times.txt.

## Reruns

| set | script and arguments | outputs | result |
|---|---|---|---|
| shell | sh_leak, sh_port, sh_sea, sh_oneway, sh_walls, sh_depths | 6 json | byte identical |
| shell | sh_net shells 0 2 / 2 4 / 4 6 / 6 8; round -1,0,1,2; open 2,3,4; slice 3 | 12 json | byte identical |
| lineend | le_plain, le_answer, le_phase, le_twins, le_hole 1,2,6, le_twist four | 8 json | byte identical |
| lineend | le_bill | bill.json | match but one noise number (trapped rate at half filling, 6.4e-15 vs 7.2e-15; treated as zero) |
| lineend | le_pass | pass.json | DIFFERS: share of the left half at a tenth of W, saved 0.9456, rerun 0.9404. Two other differences are rates ~1e-16 (noise) |
| lineend | le_twist three | twist_three.json | DIFFERS: the six "share of the wave in the inner half" values (e.g. saved 0.760, rerun 0.998). Six rates ~1e-22 are noise |
| lineend | le_twist plain | twist_plain.json | match within 1e-6 (5 numbers not bit-identical) |
| fieldlines | fl_run pointer, block, strength, both x4, jitter x2, cage x9, light, match x5; fl_whole; fl_foam | 26 json | byte identical |
| fieldlines | fl_run search, all 72 argument sets | 72 json | byte identical |

Repeats in WORK/rerun/lineend_repeat: six runs of le_pass gave 0.837, 0.946, 0.945, 0.719, 0.742, 0.923 for the left share at a tenth of W.
Three runs of le_twist three gave different inner-half shares each time (0.75 to 1.00). The left-half shares stayed 0.500.
Cause, as far as the code shows: le_sector.grid_levels calls scipy eigsh without a fixed start vector. That near-equal levels near
nought mix is my inference.

## Figures against outputs: shell.md

| item | status |
|---|---|
| "In short" numbers (8 shields, 0.2 of a round, 1.2e16) | agree |
| Section 5 table (0.16, 0.02, 0.00029; 0.91; half as many) | agree; "0.91 however thick" is 0.918, 0.912, 0.911 (low) |
| Section 6 and 7 tables | agree (4.0e13 comes from lineend bill.json) |
| Section 3: 12.7, 111 dB, 42, 365 dB, 9.5e14 GeV, 9.1e-17 | agree |
| Section 3: 40 depths, wall of 9.8 depths, 9 times, 18 per cent | NOT in any saved output. Reproduced by hand (9.84, 8.6, 17.9 %) from d/2a e^{-w/2d}, one round = strength/40 (medium) |
| Section 9: Q1615 "1.434 rounds" | NOT in any saved output; typed into sh_mknote.py line 95. radial_levels(6,6,sqrt2) gives 1.4338, so the value is right (medium) |
| Section 9: all other figures | agree |
| Section 10 "good to a factor of two" for holes | net/formula 0.45, 0.79, 0.76: the smallest hole is off by 2.2 (low) |
| Published figures (0.265, 0.673, graphene, 15 per cent) | 0.265/0.673 match the "in print" field; sources not opened |

## Figures against outputs: lineend.md

| item | status |
|---|---|
| "In short" | all agree |
| Section 3 ledger table | agree; "about 13 per cent with magnetic part" is carried from section 9HG, not in these outputs |
| Section 4, 6, 7 tables; section 5 hole table | agree |
| Section 5: "95 per cent at a tenth of W's weight" | saved 0.9456, NOT reproducible (0.72 to 0.95 on repeats) (medium) |
| Section 3: stretching rule "to 1 part in 1,000" | up to 1.4 in 1,000 (hole_1, grip 10 to 12) (low) |
| Sections 8 to 10 | agree |

## Figures against outputs: lines.md

| item | status |
|---|---|
| "In short" (24 starts, 8 lines) | agree |
| Section 6 table (room at a port) | agree |
| Section 7 tables (phases, swap, charges, strength) | agree; 0.306 is from halfunit/search_one_*.json (section 9CJ), not a fieldlines output |
| Section 3 and other text | agree; Q1804 "within 1e-11 hop": largest is 1.4e-11 (low) |
| "All 98 outputs ... same to the last digit" | confirmed: 98 of 98 byte identical |

## Fixed lines: word for word, and could each have failed

All 33 quoted lines (10 shell, 15 lineend, 8 lines) are word for word those in the test notes.
"Could it have failed" is my reading of the notes' own statements of what was known beforehand, not a physics check.

| line | outcome as noted | could it have failed |
|---|---|---|
| Q1615 | holds | hardly (sums known in print) |
| Q1616 | holds | yes (rough net) |
| Q1617 | holds | hardly (print) |
| Q1618 | fails in one clause | yes, and did |
| Q1619 | holds | hardly (print) |
| Q1620 | holds | yes (formula by head) |
| Q1621 | holds | hardly (0.265/0.673 in print; the rest arithmetic) |
| Q1622 | holds | only the range 120 to 150 |
| Q1623 | holds | hardly (standard) |
| Q1624 | holds | hardly (a summary of the others) |
| Q1600 | holds | hardly (textbook; tests the solver) |
| Q1601 | holds | hardly (textbook) |
| Q1602 | holds | hardly (arithmetic) |
| Q1603 | holds | yes, though estimated by head beforehand |
| Q1604 | holds | yes |
| Q1605 | fails in last clause | yes, and did |
| Q1606 | holds | hardly (a matter of counting) |
| Q1607 | fails in the size | yes, and did |
| Q1608 | holds | height hardly (print); width yes |
| Q1609 | holds with a catch | mostly standard counting; last clause yes |
| Q1610 | holds | cosine hardly (standard); ladder's 1 per cent could |
| Q1611 | holds | hardly (published closed form) |
| Q1612 | holds | hardly (published formula) |
| Q1613 | holds | hardly (arithmetic) |
| Q1614 | holds | hardly (follows from the others) |
| Q1800 | holds | hardly (known by hand) |
| Q1801 | holds | hardly (known by hand) |
| Q1802 | holds | exact exclusion hardly (algebra); jitter guessed by head; "less than 15 per cent" could |
| Q1803 | holds | first half hardly; "0.8 to 1.2 higher" could |
| Q1804 | holds | yes |
| Q1805 | holds | yes |
| Q1806 | holds | yes, weakly (0.754 at zero strength was known) |
| Q1807 | holds | hardly (known by hand) |

## Faults

High: none. Medium: (1) lineend 95 per cent not reproducible; (2) shell 1.434 untraceable; (3) shell 9.8 depths / 9 times / 18 per cent untraceable.
Low: twist_three inner-half shares not reproducible (not quoted); 0.91; factor of two; 1 in 1,000; 1e-11.

## Not checked
Picture and note-making scripts; whether the physics is right; published sources (none opened); figures outside "In short", tables and
the section 9 / section 3 text I compared; figures cited from the living document; commit hashes and times.
