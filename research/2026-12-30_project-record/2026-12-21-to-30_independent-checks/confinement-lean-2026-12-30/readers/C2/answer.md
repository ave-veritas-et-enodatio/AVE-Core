# C2. The pair, the gap, the count of three

No theorem in my section is true for an empty reason. But the page's pair and signal rows say more than Lean checked. The stronger claims do follow on paper, as shown below.

## Marks

1. **`SU_pair_confines`: STANDS** (n at least 2, any beta, L even, leak under 1/50). The box closes on itself in all four directions and is 2R long along the separation, so the pair sits half a box apart. R = 2^j l0, time T = 2^i 2R, other sides 64·2^j·R. The bound is 12n² exp(-sigma R T), with one sigma, but sigma and l0 get no number. "Store at least sigma R" STANDS ONLY IF T grows without end (allowed) and the pair is in that closed box. Reading the exponent as energy is borrowed, not in Lean.
2. **`SU_one_box_gap`: STANDS. Its page row FALLS as a report of Lean.** Covered: continuous functions of the space links of one time slice each, exactly half the time period apart, t = 2^j L/2, box 2t by (4t)³.
3. **`SU3_explicit` isn't "the same with numbers".** It bounds `loneShare` (one line of flux round the box), not a pair.
4. **Count of three: STANDS at beta 5 or more**, for boxes l, l, w, w with w at least 16 l, and test boxes of even L. `count_of_three_melts` says nothing between its first failure and 5. Below that failure the count does pass.
5. **"So the phases have to mix", "must use both facts": BY LABEL, and not enough.** Counter-case: a finite group that mixes and has the three thirds as center, such as the 1080-element subgroup of SU(3). In any fixed box its leak tends to at least 26/27 at large beta (my count on paper).
6. **`uniform_turn_is_central`: STANDS ONLY for links turned on the right.** Turn the first link on the left by any v, and the loop turns by v, for every field (checked in core Lean). So its comment in Critical.lean is false. For fixed turns on both sides of every link in the whole grid I do get "central" on paper, so the page's conclusion survives.
7. **`lone_phase_needs_wire`: STANDS**, equally for ordinary current. It counts live links and holds no energy. The comment "A counted phase cannot be shared, which is what `lone_phase_needs_wire` says" FALLS. `linear_circuit_spreads` is BY LABEL: only the sum of R·a terms (1/a)². `balanced_three_free` is 0 = 0 at one node.
8. **`reads_zero_iff_balanced`: STANDS** for one loop in one field history, not for averages.
9. **`act_is_wilson`: STANDS.** Each cell counts once, the factor two is right, and beta is the usual 2n/g², 6/g² for color (g isn't in Lean). It covers the untwisted boxes of `boxDefect`, `pairCorr` and `boxMean`, not the twisted ones in `loneShare`.
10. **`SU_pair_strong_coupling`: STANDS.** Known since Osterwalder and Seiler, 1978 (from memory).

## What follows on paper, not in Lean

**Every distance.** Let the box in `SU_one_box` grow endlessly along the separation. The largest lone eigenvalue of the slice-to-slice matrix is then at most exp(-sigma T) times the top one. So a pair at any whole R costs at least sigma R minus (2 log n)/T, for T = 2^j l0 and sides 16·2^j·T. For beta from 0 up, each further step costs at least sigma.

**Every time.** `boxDefect_pow` keeps the second eigenvalue at most rho^(1/L) times the first, rho = max(50·leak, 1/2), in space boxes 2^(j+1) L wide for every j. So signals die at one rate at every time distance.

An exact count-of-three model in three dimensions agreed with the first step and both Lean bounds, up to rounding.

## Sentences to change

- "color is held at every larger distance, and the pull never fades" becomes "color is held at a first length and at every doubling of it, in boxes that close on themselves, with one least pull. Distances in between follow on paper only."
- Row 1: add "in a closed box 2R long, over long times".
- Row 2: "The share of one lone line round the box: from 32 box widths on, sigma is at least log 12 / (32 widths)²".
- Row 3: "Two signals half a box apart in time are linked by at most exp(-m t), at t = L/2, L, 2L and so on". Same for the README's "every connected correlation".
- "Proved not to be enough" becomes "Proved not to be enough at every coupling: at beta 5 the count lets go, at small beta it holds."
- "So the proof must use both facts" becomes "So the proof must use at least these facts, and that color can turn by arbitrarily small amounts."
- "a balanced three needs none" becomes "three at the same spot need none".
- After "a third of a turn apart" add "in one loop at one moment. A mean reading of zero doesn't mean balanced."

## Not checked

Mathlib wasn't ready, so I compiled none of the author's files. My tests C2_1, C2_2 (the pair with numbers) and C2_3 in /home/user/audit72/tests/ should compile, C2_2 perhaps after repairs. I read `Kernel` and `Chain` mostly by statement, not `Scales` and `Area`, and looked up no literature.
