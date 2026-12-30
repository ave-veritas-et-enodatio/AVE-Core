# What changed after the check of 20:16Z, 2026-12-30

This folder and `confinement-lean/` hold the same 31 Lean files.

| File | Change |
| --- | --- |
| `Passive.lean` | The check found that the word "passive" does no work in the three restatements, because a straight line in the step is passive and always does. They are now lists of statements that say the same thing, and have honest names: `gap_in_meters_tfae`, `pull_in_meters_tfae`, `open_step_tfae` (were `..._iff_passive` and `open_step_is_passivity`). From the reader: one function for all grids adds nothing either, and with the textbook's next term the rate itself is not passive in the textbook's step (`textbook_rate_not_passive`). New, read by nobody else: is there a reason for passivity? For each energy level by itself, yes (`level_passive`). For the gap between two levels, no (`splitting_not_passive`), and a reason that covered the whole right half-plane would prove too much (`rate_not_passive_in_stiffness`) |
| `Rate.lean` | one comment |
| `Main.lean` | prints 58 headline theorems |
| `checks/one_cell.py` | new. The two lowest levels of one cell, with continuous time, meet when the coupling is turned by 45 degrees for two phases and by 30 for three |
| `checks/passive.py` | comments only: the two solvable models share one formula, so they are one check, and against the textbook's step the root of the pull fails in the disc centered on the coarsest step |

All ten wordings of `readers/settle3/SETTLED.md` are taken over, in the files or on the page.

---

# What changed between the checks of 19:29Z and 20:16Z

| File | Change |
| --- | --- |
| `Passive.lean` | new |
| `Rate.lean` | comments only. The line is 't Hooft's of 1979 (the page of 19:37Z still called its value for color new). It is the place where Im 1/g^2 = pi b0, as Bellon and Clavier (arXiv 1806.08254) retell it, and with beta = 6/g^2 and b0 = 11/(16 pi^2) that is 33/(8 pi) |
| `checks/passive.py` | new |

---

# What changed between the 29 files of 18:25Z and the check

| File | Change |
| --- | --- |
| `Rate.lean` | new, about 1,750 lines. How far the poles keep away puts a floor under the mass gap: `leak_rate`, `gap_everywhere_of_margin`, `gap_rate_of_late_margin`, `gap_outgrows_textbook`, `poles_come_this_near`, `gap_in_meters_of_poles`, `gap_in_meters_or_poles_inside` |
| `Margin.lean` | `color_first_zeros` and what it needs added, a reader's theorem; comments corrected; earlier work named |
| `Circuit.lean` | `threshold_needed` and `resistors_no_pull` added, a reader's theorems; "and the counts stand still" |
| `Refinement.lean` | comments only |
| `Main.lean` | imports `Rate` and prints 47 headline theorems |
| `checks/large_n.py` | new. In a model that can be solved, the edge of the endless box lies on that model's own line (known since Meurice 2009, arXiv 0907.2980) |
| `checks/gross_neveu.py` | new. In a second one the poles head for half of its line |

All eighteen wordings of `readers/settle/SETTLED.md` are taken over, in the files or on the page.

## What the check of `Rate.lean` found (19:29Z, `readers/settle2/SETTLED.md`)

The statements hold: all 30 files compile and replay, a second proof checker accepts all 47 headline names, and
three fresh readers could not break them. The words round them changed, and are taken over:

1. `PolesOutside` and `CloseIn` speak of the sizes 2, 4, 8, ... from some size on, and that size may depend on
   the stretch `[a, b]` of couplings. So: at each coupling, once the box is large enough.
2. `quarterLine kappa x = 33/(8 pi) (1 + 153/(44 pi^2 x) - kappa/x^2)`. The first two terms are the place
   where `twoLoopStep`, continued to complex couplings, has turned by 90 degrees. The third is a correction
   of any size, and it covers the textbook's next term. The condition that poles stay outside is not empty by
   its wording. Whether it is true for color is open. It holds only if no second resting state of the whole box
   takes over first: its extra energy goes with a higher power of the grid step and turns sooner.
3. `gap_in_meters_of_poles` gives the gap in meters and no pull in meters. This proof puts no limit in meters
   on the passing box.
4. `GapAtLeast` lets the box size `L` depend on the coupling.
5. `twoLoopStep`: the constants 51/121 and 4 pi^2/33 are borrowed from the textbook.

After the check only comments in `Rate.lean` were changed.
