# R1: the law of refinement

**Verdict.** The Lean implications STAND. The law is a fair open hypothesis for three-phase color, but false if the correction c is too small, or for five or more phases. It cuts the open problem into equal steps, not into a smaller problem.

**1. `good_box_of_refinement`: STANDS ONLY IF c is large enough.** With c = 0 the law is false, assuming ordinary scaling. Counter-case: every even L has a beta where its leak is exactly 1 percent. After one full two-loop step the "same size" box is really smaller:
- beta 5.7: 32% smaller, c = 29 needed
- beta 6.0: 16%, c = 13
- beta 6.3: 10%, c = 7
- beta 30: 0.07%, c from 1.14 to about 3

The leak then becomes about 8 percent at beta 6 and 1.008 percent at beta 30 (my level sum). Sources: Necco and Sommer's fit; the three-loop term 1.1376/beta (hep-ph/0502212). c = 30 should cover 5.7 upward.
- Replace "with any correction factor `exp (c/β)`" with "with a correction factor `exp (c/β)`; c must exceed 1.14, and be about 13 near β = 6, or the law is false".

**2. `color_at_every_coupling`: STANDS as an implication, empty for n of 5 or more.** Simulations (hep-lat/0502003) find a first-order jump, near beta 16.66 for n = 5. There large boxes leak about one half, which breaks every fixed reach. The note says so, the theorem's comment doesn't. For n = 2, 3, 4 there is only a crossover. For n = 3 the reach must stay below 0.58, and about 0.35 near 5.7.
- Add: "For n ≥ 5 simulations say this hypothesis is false; start the law above the jump."
- With a small reach the boxes grow in meters, so no tension in meters follows.

**3. The note calls two laws one.** `RefinementLaw` starts at 0, the law with c at β₁.
- Replace "The step that is left, as one law" with "The step that is left, in two forms: a fixed reach gives color at every coupling, a full halving gives it in meters."

**4. Strength.** At least as strong as the open statement; the converse is unproved. I proved in Lean (t1.lean) that the milder form, "if some box passes, some box passes a fixed reach later", equals "a box passes at every coupling". The gain is a clear target: one step, uniform in L.

**5. Attacks that failed.**
- Small boxes on fine grids: their leak tends to 1.
- Very large L: many states, but their share falls.
- Grid errors fade faster than the slack.
- Empty truth: a passing start box forces passing boxes at every later beta. That start is unproved (Lean reaches 1/250,000, the theorem needs 1).

**6. `count_of_three_breaks_the_law`: STANDS**, a short corollary of `count_of_three_lets_go`. Worth keeping: no proof can work for all groups. Light breaks the law too, near beta 1.01 (from memory).

**7. `law_with_shrinking_reach`: STANDS, no practical help.** From beta 0 and L = 2 all steps together reach 5e-8, less than the 4e-6 already proved.

**8. `twoLoopStep`, `slackStep`: STAND**, the second with the three-loop shape.

**9. `all_if_good_box_two_loop`: STANDS.** At beta 30 the lines' own energy alone meets its first bound up to about 4 meters (my estimate).
- Add: "This bounds the pull at very large distance."

**For a circuit builder:** "Take any box that leaks at most 1 percent, halve the grid step, double the count along each side, and show it still leaks at most 1 percent, however many cells it has. Nobody has proved this."

**Not checked:** simulations of the leak, beta below 5.7, lighter glueballs on coarse grids, imported proofs.
