# R2. Every distance, every signal, the turn

**Verdict.** The pair and signal theorems are true, not empty, and a real step; two comments overstate them. The turn theorem assumes its conclusion; I proved a better one.

**1. `SU_pair_everywhere`, `SU3_pair_explicit`: STAND.**
- **Box** a × T × w × w. For n = 3 at 1 percent: l0 = 64 L, T = 2^j l0, w = 16 T²/l0, and a is any doubling of 4T.
- **Distances:** every whole R from 1 to a/2, along the long axis only.
- **Tied:** width to time; R and T are free of each other. The constants are right.
- **Reach:** no pair exceeds 9 anyway, so the bound bites only when R·T > (64 L)². With C3's L of 1.1 fm, R = 1 fm needs a box 18 nanometers wide.

**2. "For large times `ℓ` this says: their energy is at least `σ R`": STANDS ONLY IF the box grows with the time.** One box gives a free energy of at least σR minus log(12 n²)/T. I proved the limit in Lean (`energy_in_growing_boxes`) for a correlation that isn't zero, which for β > 0 holds on paper only.

Replace: "As time and box grow together, the free energy per step of time is at least σR at every distance R along the axis."

Missing for an endless grid: infinite width at a fixed time, rectangular loops (these lines close round the box), and fine grids.

**3. `SU_gap_everywhere`, `SU3_gap_explicit`: STAND.** The box is M⁴, M = 2^(k+1) L, with t from 1 to M/2. F and H are any continuous functions of one slice's space links, without time links. Rate and constant don't depend on M. The bound beats the trivial ceiling MF·MH only after 2L steps.

**4. "every signal ... loses at least half its strength every `L` steps": FALLS.** Counter-case: two signals far apart sideways lose almost nothing in the first L steps.

Replace: "The ceiling on every signal between two time slices halves every L steps, and it starts to bite after 2L steps."

**5. Empty truth: no.** In Lean with no hypothesis left (`R2test.lean`), n = 3, β = 1/409600, L = 2:
- the leak is at most 1/100;
- lines 512 steps apart at time 128 correlate by at most 1/192;
- signals of size 1 in a 64⁴ box, 32 steps apart, correlate by at most 1/16384.

**If color were free:** a pair above 1/192 there forces a leak above 1/100 (Lean, `free_breaks`). In my small Monte Carlo (8×2×4×4) the pair stays near 6 from R = 1 to 4 at β = 12; at β = 2 it is 0.015 at R = 1.

**6. `uniform_turn_is_central`: STANDS in Lean, BY LABEL for the page.** It covers one cell. The left side of h' is the inverse of the left side of h, so h' already says "w is central" (Lean, `turns_do_no_work`). Counter-case: h alone allows any w. "One of the three phases" isn't in Lean.

Use my `grid_turn` (`R2turn.lean`): fixed turns on both sides of every link, whole grid, one reading, by the trace.

Page: "If fixed turns on the links only multiply what each cell reads by a fixed number, that number is a whole third of a turn."

**7. One plain sentence.** "If one box of color, of any even size, leaks under 2 percent, then at that stiffness one pull σ > 0 and one length l0 serve every distance R: a lone color and its partner R steps apart, watched for a time T of l0, 2 l0, 4 l0 and so on, in a long enough box 16 T²/l0 wide, cost at least σR minus log(12 n²)/T."

**Not checked:** the proofs inside LongChain and EverySignal line by line (they compile and replay).
