# Challenge of the auditor's findings D1 and C1 (key cp-charge)

Second checker, 2026-12-23. Folder: `/home/user/audit/run2/cp-charge/challenge/`.
Aim: refute the two findings if possible. Outcome: both stand. I could not refute either.

## What the findings say

D1 / C1: RESULT section 4.5, third bullet, says the block part of a pair's energy "depends on where
the two counts are and not on the row". The auditor says that on a periodic block it depends on
which way round the block the row goes, that the saved pair-10 rows are of different classes and tie
only by symmetry, and that F5 in an unbounded medium is not affected.

## What I checked, and how

1. **Quote.** Read the frozen file first, then RESULT lines 314 to 345. The sentence is at lines
   333 to 335 and is quoted correctly. The next bullet of the RESULT itself says the pair-10 rows
   "go opposite ways round the periodic block", so the RESULT's statement is offered as covering
   rows of different classes.
2. **Saved script reruns.** `cp_angle.py` copied here and run unmodified: all six pairs reproduce
   the saved `angle.json` (`fresh_angle.json`).
3. **My own computation, built differently from the auditor's** (`challenge_rows.py`, `.log`,
   `.json`). Same corpus block matrices, but:
   - energies from projectors, not from a least-squares solve;
   - the closed rows that go round the block are not taken from the pair-10 rows. I took the 257
     fundamental cycles of a spanning tree of the cell net and sorted them by their uniform part.
   Results:
   - ring space 768 = 254 (ring sums of contact numbers) + 511 (cell-net part) + 3 (uniform part);
   - 92 of the 257 cycles go round the block; three generators, mutually orthogonal, each with
     squared uniform part 0.5; every cycle is a whole-number combination of them (2e-15);
   - block part = pi^2 |x + n|^2, x fixed by the two cells, n three whole numbers fixed by the row.
     Pair 4 apart: x = (-0.125, 0.0625, -0.1875). n = 0 gives 0.539744 (E 24.804712);
     n = (0,0,1) gives 6.708247 (E 30.973214); n = (0,0,-1) gives 14.110450 (E 38.375418).
     These are the auditor's three numbers to all printed digits. 21 distinct block parts among the
     27 classes nearest the saved row.
   - Pair 10 apart: row 1 has x = (0, 0.25, -0.5), row 2 has (0, 0.25, +0.5). Block part
     pi^2 (0.0625 + 0.25) = 3.084251 for both. The tie is because the pair sits exactly half-way
     round the block in one direction. The two relaxed ring fields differ by up to 0.19635 rad
     (1/32 turn); largest ring field 0.3493 against 0.3612 turns. As the auditor reports.
   - Pairs 2 to 8: the saved two rows have identical x and identical relaxed fields. Twenty random
     whole-turn changes of contacts leave the relaxed field unchanged to 2.5e-13. So for those
     five lines equal energy is an identity, and none of them varies the class.
4. **Are the wound rows real states of the frozen angle energy?** (`challenge_states.py`, `.log`).
   Judged from the contact numbers alone, with m the nearest whole number on each ring as M5 says:
   for the pair 4 apart the three states have counts +1 and -1 in the same two cells (0 and 13),
   zero force (1e-13), every ring field under half a turn (0.375, 0.401, 0.375), energy rising
   under 200 small random moves, and energies 24.804712, 38.375418, 30.973214. Their ring fields
   differ by 1/32 turn, so they are not relabellings of one another. Same for pairs 6 and 8.
   This closes the one defence I could think of for the RESULT (that the wound rows are not
   states of least energy under P): they are.
5. **Auditor's own block.** `own_net.py`, `own_cells.py`, `own_charge.py` copied to `own_rerun/`
   and rerun: 28.709659 for rows 1 and 2, 34.878162 for row 3, Coulomb part 26.782002 in all
   three, counts +1 and -1 in cells 0 and 5 each time, largest ring field of row 3 0.372 turns.
   Reproduces. The uniform parts 1.927657 and 8.096160 are pi^2 x 0.1953125 and pi^2 x 0.8203125,
   which differ by pi^2 x 0.625, the same lattice rule as on the corpus block (one coordinate
   -0.1875 going to +0.8125).
6. **Unbounded medium.** The complex has ranks 511, 254, 511 and three uniform classes, which is a
   three-torus. In the unbounded net there is no such class, so two rows joining the same two cells
   differ by whole turns of contacts, which leave every ring field unchanged (item 3). F5 is not
   affected. Agreed.

## Attempts to refute, and why each failed

- *Misquote?* No. The sentence is as quoted, and the RESULT applies it knowing two of its rows go
  opposite ways.
- *Bug in the auditor's wrap script?* My numbers come from different formulas and different closed
  rows and agree to every printed digit. They also follow the closed form pi^2 |x + n|^2.
- *Wrong quantities compared?* The counts are in the same two cells in every compared state
  (asserted in my code and checked from the contact numbers alone).
- *Stricter test than the frozen one?* The finding is about a sentence of the RESULT, not about a
  frozen test. The auditor leaves F5 and the overall verdict as they are.
- *Wound states not valid under P?* They are valid local minima with all ring fields below half a
  turn (item 4).

## Points of wording (not changing the verdicts)

- The auditor calls what is added "a closed sheet round the block". It is a closed row of 20 rings
  through 20 cells, two rings at each cell: a loop of the cell net that goes once round the block.
  The uniform field it leaves is what the saved script calls the sheet. Substance unchanged.
- "0.196" in the evidence is in radians; it is 1/32 of a turn.
- "One of the six lines does not test the claim" understates it slightly. The other five compare
  rows of one class, where equal energy is an identity. No line of the table could have shown the
  dependence on the class.
- Severity "medium" is the auditor's judgement. The error is in one explanatory sentence. No table
  entry, no frozen test and no verdict changes.

## Verdicts

- D1: upheld.
- C1: upheld.

Corrected sentence for the RESULT: the block part depends on where the two counts are and on which
way round the block the row goes (a whole number for each of the three block directions); two rows
that differ only by whole turns of contacts give the same field and the same energy.

Nothing was written outside this folder. All runs used PYTHONDONTWRITEBYTECODE=1; the repository's
cache files still carry the time 01:08:17. No git command was run. No repository engine, solver or
test was run; only the static builder `build_srs_dec` through `corpus_loader.py`.
