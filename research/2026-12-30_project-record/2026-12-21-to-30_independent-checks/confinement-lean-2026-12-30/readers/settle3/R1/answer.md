SETTLED ONCE THESE ARE IN

The Lean statements hold, but "passive" does no work in the three "same thing" theorems. With "a straight line in the step" there, all three stay true (Lean). The gap one holds for any function that keeps a fixed share.

1. Top: "there's one mass gap in meters exactly when the signal's rate of dying off is at least a passive function"
Put: "In Lean, a passive floor under the rate loses at most half on finer grids. Every gap in meters has such a floor, because a straight line is passive."
Reason: one gap in meters means "at least a line in the step".

2. "It's the open step itself." and "This says exactly what is missing."
Put: "This is no new condition, even with one function for all grids (Lean). One gap or one pull in meters is also less than the open step: a passing box gives both, and no way back is shown."
Reason: "may differ from grid to grid" isn't the cause.

3. The names `open_step_is_passivity`, `gap_in_meters_iff_passive`, `pull_in_meters_iff_passive`
Put: `..._iff_floor`, and drop the last of the "five conditions".
Reason: it's a restatement.

4. "At least half of the gap in meters that is there at one grid step is left"
Put: "At least half of what the passive floor gives at one grid step is left". Same for "f(r)/r, the gap in meters at the step r".
Reason: the gap can lie far above its floor.

5. Evidence: "The signal's rate is passive in both solvable models, and color's passes the one test"
Put: "None. A rate that is itself passive is a stronger claim. With the textbook step it's false if the textbook's next term is right. Measured against the pull it's open, and there the masses pass."
Reason: that term, 1 + 1.14/β (hep-lat/9609025), holds rate over step further above its limit than a passive function may be on fine grids (Lean); your script shows 309 falling to 260, and the solvable models lack the term.

6. After "One gap in meters on every fine grid" add "in large enough boxes", and for the pull "from a time on that may depend on the grid".

Checked and right: `PullAtLeast` is the conclusion of `SU_pair_everywhere`; the square root; the quantifiers (any r works); no empty hypothesis; half is the best possible. Proofs: `R1/Words.lean`.
