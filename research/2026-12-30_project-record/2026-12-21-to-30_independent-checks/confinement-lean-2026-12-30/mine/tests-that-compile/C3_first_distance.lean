import Confine.Explicit
open Confine
/- C3. What SU3_explicit gives for a passing box with L = 6 (12 steps wide), at i = j = 0:
the first distance is 64 * 6 = 384 steps, and the two side directions are 16 * 384 = 6144 steps.
Expected: compiles. It shows that nothing is said about distances below 32 box widths. -/
example (β : ℝ) (h : boxDefect (haarSU 3) (wilson 3 β) 6 ≤ 1 / 100) :
    loneShare (haarSU 3) (wilson 3 β) 3 (phase 3) (2 ^ 0 * (2 ^ 0 * (64 * 6))) (2 ^ 0 * (64 * 6))
        (2 ^ (0 + 4) * (2 ^ 0 * (64 * 6))) (2 ^ (0 + 4) * (2 ^ 0 * (64 * 6)))
      ≤ Real.exp (-(Real.log 12 / ((64 * 6 : ℕ) : ℝ) ^ 2
          * ((2 ^ 0 * (2 ^ 0 * (64 * 6)) : ℕ) : ℝ) * ((2 ^ 0 * (64 * 6) : ℕ) : ℝ))) :=
  SU3_explicit β (by decide) (by norm_num) h 0 0
example : 2 ^ 0 * (64 * 6) = 384 ∧ 2 ^ (0 + 4) * (2 ^ 0 * (64 * 6)) = 6144 := by norm_num
