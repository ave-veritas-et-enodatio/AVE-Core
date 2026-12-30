# C1: the box, the leak, the phase

No theorem here is empty for color. The page overstates two of them, and one Lean definition is looser than the page says. I compiled nothing: no build was ready.

**What the code defines (bare files)**
- The grid closes on itself in all four directions (Torus 9 to 15). A link carries one group element. A cell's weight is the textbook exp(-β(1 - Re tr/n)).
- `torZ` (Torus 23) is the sum over all fields, with one stack of cells twisted by a phase.
- `boxDefect` (OneBox 45) is 1 - Z(2L,2L,2L,2L)/Z(L,2L,2L,2L)². The page describes it correctly.
- `loneShare` (OneBox 42) is the share of states in which a line of flux winds round the closed box. It has no sources.

**Marks**
- `one_box_confines`, `SU_one_box`: STANDS for n of 2 or more, at any real β, for even L and a leak below 2%. There are a σ and an ℓ₀ for that one β such that the share is at most exp(-σ·time·length). Lengths are 2^j ℓ₀, times 2^i lengths, widths 2^(j+4) lengths.
- `SU3_explicit`: STANDS for n = 3 and a leak of at most 1%, with ℓ₀ = 64L and σ = log 12/(64L)².
- `SU_strong_coupling`: STANDS for β from 0 to 1/250,000. It gives no size for σ.
- `SU_first_failure`: STANDS, for even sizes and β from 0 up. It doesn't say which alternative holds, and "no box passes" doesn't mean that color is let go.
- `physical_tension`: BY LABEL. It only changes units.
- `color_held_if_good_box`: STANDS as mathematics. The page's reading STANDS ONLY IF `step` is the true grid spacing.
- "At most 50 times its own square": STANDS once the leak is at most 2%. It is `D_double` in Scales, not Recursion.

**None of these says anything about:** the energy between two sources, an endless grid, every distance, the same pull at every distance (only a floor), or a fine-grid limit. Lean bounds a share; reading it as an energy means letting the time grow, by hand.

**Attacks**
- For n = 1 or a trivial phase the lone share is zero, so the theorem is true and empty.
- L = 2 and negative β do no harm.
- The bound starts at 1/(4n), against a ceiling of 1 - 1/n, so it isn't empty. Flux that spreads, as in free light, would break it.
- `step` is any function (Explicit 92). With step = |β| + 1 the open statement is false. With step = 1/(L + 1), L being the passing size at that β, it is true once every large β has some passing box, however large.
- The conclusion of `color_held_if_good_box` drops where the held range starts. As written, that distance may grow without end on finer grids. The proof does have the bound, 64ℓ.
- No fixed L in grid steps can serve every fine grid. By my free-gluon estimate (not a proof) the leak nears 1 at any fixed L as β grows.

**Sentences to change**
1. "color is held at every larger distance, and the pull never fades". FALLS as worded. Nothing is said below 64L or between doublings. Restarting from a doubled box gives the same distances. Replace with: "then, at that same coupling, holding color costs at least a fixed energy per meter at a starting distance and at each doubling of it, without end."
2. "The same with numbers: from 32 box widths on". FALLS. The numbers belong to the winding line, and `SU_pair_confines` has none. Replace with: "For a line of flux that winds round the closed box, with numbers: at 32 box widths and each doubling, the energy per length is at least log 12 / (32 widths)²."
3. "it guarantees about 15 newtons". I get 14.5. Add: "for the winding line, from about 74 femtometers on".
4. "The open question is exact ... everything after it is proved." Replace with: "Lean leaves the grid spacing as a free function, so the definition asks this only when the true spacing is put in. What follows is proved, but the Lean statement does not yet say where the held range starts."
5. "A passing box exists", `SU_strong_coupling`. The name should be `box_passes`.
6. "one passing sample is enough". Add: "for that one coupling; every finer grid needs its own."
7. "every box of every size fails". Replace with: "every box of even size fails the 2% test".
8. README "in proportion to distance at every larger scale", SU.lean and Strong.lean "at every length". Replace with: "at least σ times the length, at the lengths 2^j ℓ₀".

**Assumed:** one-cell energies with mirror symmetry, equal weight in all four directions, periodic boxes, even sizes. **Borrowed, not derived:** the group, Wilson's weight, the invariant measure, time as a fourth direction.

**Tests, uncompiled:** /home/user/audit72/tests/C1_box_and_step.lean. They should show the empty cases (1, 2), the silly steps (3, 4), a repaired theorem with the starting distance (5), a non-empty bound (6) and the passing box (7).

**Not checked:** the proofs inside Kernel, the SU(n) instances, whether a 2.3 femtometer box passes, and the pair and gap theorems beyond their statements.
