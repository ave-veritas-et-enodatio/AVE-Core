---
name: Color confinement in Lean, one box decides (result, 2026-12-30)
description: Read before work on confinement, the mass gap, or color as three-phase
---
# What "Prove color confinement in Lean 4" got (2026-12-30, 15:13Z to 20:40Z)

WHOSE: Grant asked for a swing at the open proof in Lean 4 (15:11Z, 15:12Z); no reaction yet. The audit thread checked all 31 files (last 20:17Z) and its corrections are taken over: `/mnt/project-files/independent-audit/confinement-lean-2026-12-30/`. `Passive.lean` got three more theorems since, read by nobody else. Claudes only.
Page: https://claude.ai/artifact/FWiNjU4FqdPGb7t2zc5yn9. Files: `/mnt/project-files/confinement-lean/` (31 files, README, zip; no `sorry`, standard axioms only).
SAY "a passing box implies that color is held". Never say that confinement is proved.

## Proved (pure SU(n), cubic grid, Wilson's action, one stiffness beta at a time)
- ONE BOX IS ENOUGH: one finite box leaks under 2 % (a heat test) -> a lone phase and its return cost at least sigma x R at every distance up to half the box, boxes as large as you like, and readings on two slices lose touch exponentially.
- A passing box exists up to beta = 1/250000. Nature needs near 6 at 0.1 fm, near 30 at 3.5e-29 m.
- POLES of the box's response: color is held at every beta, or poles close in on some beta (that doesn't mean that color lets go).
- HOW FAR THEY KEEP AWAY (`Rate.lean`): one mass gap in meters serves every fine grid, in large enough boxes; or poles close in on some beta; or on ever finer grids they come inside the line 1.313 (1 + 0.352/beta - kappa/beta^2), where the textbook's step has turned 90 degrees. The line is 't Hooft's (1979), not ours. Gap only, NOT the pull.
- COUNTING THIRDS ALONE lets go from beta 5 on.
- CIRCUITS (known math): resistors let go; a threshold holds, nothing weaker does; resistors hold if links carry whole units and the counts stand still.
- PASSIVITY (`Passive.lean`) is a WAY OF SPEAKING, no step forward (the audit's finding): a straight line in the grid step is passive, so "the rate has a passive floor" says only "one gap in meters". Don't sell it as a result. What has content: each energy level by itself is passive in beta (no battery), the gap between two levels isn't (one cell by numbers: turned 45 degrees for two phases, 30 for three). A useful reason would have to reach out to 't Hooft's line and no further; nobody has one.

## NOT proved
- That a passing box exists on fine grids (`GoodBoxOfFixedSize`): simulations of other quantities say 1.9 to 2.2 fm at 2 %, 2.0 to 2.4 at 1 %; nobody seems to have simulated the leak number.
- Where color's poles sit. REAL REASON TO DOUBT that they stay outside the line: a second resting state of the whole box turns sooner and could bring them in to 0.66 or 0.33 (Gross-Neveu does). The gap can still be there.
- Halve the step, double the count, still passes (`Refinement.lean`) would finish it.
- A proof needs: small turns mix; small turns add up to a whole third; not too many low-mass carriers of color.
- Tried and stopped, mechanism on the page: strong coupling, thirds only, series and parallel moves, slow turns, one coarse grid for all, a built-in twist, direct computing.

## Rung and assumptions
Consistency only. Borrowed: SU(3), Wilson's energy, quantum weights, time as a fourth direction, the textbook's grid step. A foam without order and parts that run in real time are NOT COVERED (says nothing against them). The floor on the pull is loose: 13 to 19 N against 157,000 N.

## Others had first
Gap from one box in Lean: JoseClaudioSJr, arhancanli, latticedefect. On paper: Tomboulis and Yaffe, Kanazawa 0808.3442, yang-mills-vortex. Pole-free region: Penrose and Lebowitz 1974; Meurice 0907.2980, 2612.06189. Fine-grid theory: yang-mills-group/YM, no mass gap. Twist, fixed cells: 2612.00849.

## Open
Grant's reading.
