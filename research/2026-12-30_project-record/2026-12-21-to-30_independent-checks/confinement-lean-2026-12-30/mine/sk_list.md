# Draft list: "Color confinement: one box decides" (Lean 4)
Break it from both sides: too hard on the author, or too soft. The page: page/PAGE.md. The code: src/Confine/*.lean. Readers' reports: run/C1..C7/answer.md. Tests that compile: testfix/*.lean (output in testout/). To compile your own: lean/READY.

## The build (done here, 17:20 to 17:26 UTC)
B1. All 23 files compile from source with Lean 4.37.1 and Mathlib 4.37.1 (compiled Mathlib from the public Nix cache, 101 s), no gaps, no added axiom.
B2. leanchecker replays all 23. A second, separately written kernel (nanoda, in another language) checked the 20 headline theorems with everything they rest on down to the axioms: 43,666 declarations, no error, only propext, Classical.choice, Quot.sound. With one axiom taken off the allowed list it refuses, so it does look.
B3. The readers' own tests compile: gauge invariance of a cell and of the twisted box, the twist can be moved, leak 0 at beta 0, the share lies between 0 and 1 - 1/N, no automatic road to False.

## What the theorems say, and what the page says
M1. The mathematics is right, and none of it is true for an empty reason (n = 1 and a trivial phase are empty; color isn't).
M2. "If one finite box of vacuum passes a leak test, color is held at every larger distance, and the pull never fades" says more than Lean: it's for one coupling, glue without quarks, in boxes that close on themselves in all four directions, at a first length (64 L with numbers, some 70 fm) and at every doubling. A pair sits half a box apart, and the box grows with the distance. The reading as an energy needs time without end (allowed by the theorem, done by hand). Between the doublings and in one endless box it follows on paper only; the author is writing that now.
M3. "Every signal dies off exponentially along the grid" (SU_one_box_gap): only two readings of space links on one slice of time each, half a box apart in time, at t = L/2, L, 2L and so on, in one shape of box.
M4. SU3_explicit isn't "the same with numbers": it bounds one winding line, not a pair. The pair with numbers does follow; two tests of ours prove it (testfix/C7_5_repairs, C2_2).
M5. GoodBoxOfFixedSize takes any function as the grid step. With step = |beta| + 1 it's false (proved in testfix/C1), with a step that shrinks fast enough it's no more than "every stiff grid has some passing box". So "the open question is exact" holds only with the true step put in by hand. color_held_if_good_box doesn't say from which distance in meters the pull starts; the version that does is proved in C1 and C7_5.
M6. "A passing box exists": the theorem that says it is box_passes, not SU_strong_coupling. It gives a leak of at most 4096 beta, so 1.64 percent at 1/250,000; the version with numbers needs 1 percent and beta up to 1/409,600.
M7. linear_circuit_spreads is one sum, no network. lone_phase_needs_wire holds word for word for ordinary current, so it can't tell held from free. balanced_three_free says 1+1+1 = 0 modulo 3.
M8. uniform_turn_is_central is true, but its comment is false: a turn on the left of the first link turns the loop by any v for every field. The conclusion survives on paper for turns over the whole grid.

## The words
M9. "Hi-pot test" is the wrong instrument: no voltage and no charge is put on. It's a heat test: does the box take up heat at the temperature that belongs to L. A failed test doesn't show that color is free.
M10. The theorem doesn't say WHY color is held, only that holding at one size spreads to all larger ones. It also covers light word for word: light on a coarse grid passes the test, on a fine grid no box does. "Nothing here derives what keeps the vacuum shut to a weak color field" is the page's own honest line; it belongs at the top.
M11. "Like an insulator below breakdown": a field spreads through an insulator. A part with a threshold holds; a cell here has no threshold.
M12. "Kept by averaging, like the zero-sequence filter": the wrong way round.
M13. "So the proof must use both facts, the phases mix and nothing else carries color" falls: a finite group with 1,080 members inside SU(3) mixes, holds the three thirds, and at any fixed box its leak tends to at least 26/27 on a stiff grid. A third fact is needed: turns can be as small as you like. For a vacuum of parts: links with finitely many settings should let go on fine grids under this energy.
M14. It says nothing about voxels: no result here shows that a vacuum of parts holds color. A step at the proved coupling would be some 1.8 fm wide.

## The numbers (reader C3; own Monte Carlo)
M15. A box about 2 fm wide: 2 percent at 1.9 to 2.2 fm, 1 percent at 2.0 to 2.3 fm, from pressure tables plus winding lines, and from glueballs. 15 N against 160,000 N holds (14.5 to 19). beta 6 at 0.1 fm, 30 at 3.5e-29 m, 35 at 1e-31 m.
M16. The box L = 2 really passes up to beta about 3.7, a million times beyond what's proved. Finest grids simulated start at about 5.7.

## Before this
M17. The fine-grid theory was built in Lean this autumn (OpenAI's models, October 27 and 28, 2026; working group's assessment of November 10): for every simple compact group, four dimensions, limit from Wilson's grid along subsequences, not shown to be unique, no mass gap, no Wilson loops, and the group "does not claim to fully understand the proof yet". So the page's line holds with these limits named.
M18. Credits: "One box is enough, on paper: Tomboulis and Yaffe, Kanazawa" falls. They bound a loop by the twist of the SAME box. One box for all larger ones is from this autumn (OpenAI's two-dimensional preprints, Grover 2611.07400, the yang-mills-vortex notes for the pull). Missing on the page: github latticedefect/unified-field-lean (same leak number, a week earlier, gap from one box for SU(N), a passing box for SU(3) up to beta 3/20), and Srivats (area law below 1/12). "New here" shrinks to: in Lean, one passing box gives color a pull in boxes that grow in all four directions, and the count of three fails the test.
M19. The cousin in two dimensions has an analog of the open step that IS proved (O(4), "Sharp mass bounds"), by going down in stiffness to one reference grid. The page's table misses this road.

## S1. The author's side
M1 to M14. Where is the list too hard? What does the page or the README already say? Which stronger sentence is allowed after all (try to prove the "every distance in one large box" and "every time" versions, on paper or in Lean, from the files' own lemmas)? Is M10 fair to the result? What is this proof really worth, in two honest sentences?
## S2. Prior work and the fine-grid theory
M17 to M19 by opening the sources yourself: 0808.3442, 0805.2742, 2611.07400, hep-lat/0108017, the four repositories in run/C4/repos (more by codeload), the assessment (run/C4/assess.txt), the O(4) preprint (run/C5/o4.txt). Is each credit right, each date, each number (3/20, 1/12, 5.6 percent, 1/80)? Does the fine-grid theorem say what M17 says; read its statement in Lean word for word and look for a hypothesis or a definition that would empty it.
## S3. The numbers and the opposite
M13, M15, M16 with your own sums: the 1,080-member group (count commuting quadruples; is "26/27" right; does it fail for ALL boxes at some finite stiffness, or only at each fixed box?), light on fine grids, the box in fm by a road of your own, the pull in newtons, beta at 1e-31 m. Then: what would show that a box passes at beta = 6 with certainty (how far are interval methods, 5 million numbers)? And what in all this bears on a vacuum made of voxels: which property must a link have (continuous turns? mixing?), which is put in by hand, and which "no" on the page would you attack next?
Each point: HOLDS / HOLDS IF / FALLS, with one exact sentence for the page. Limits, style and paper rules as in sheets/SHEET.md; write only in run/skeptics/<letter>/. At most 35 minutes, answer.md at most 850 words; return it whole.
