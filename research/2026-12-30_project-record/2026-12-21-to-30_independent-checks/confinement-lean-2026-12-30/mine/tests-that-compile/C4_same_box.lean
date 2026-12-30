import Confine.Explicit
/- C4 (not compiled by its author: READY did not exist).
   Purpose: the page's leak number and the test in the two mass-gap repositories are one quantity,
   D = 2 log Z(L,2L,2L,2L) - log Z(2L,2L,2L,2L), leak = 1 - exp(-D).
   Expected: compiles. Then "leave the same box test open" is right about the box and the quantity;
   only the threshold differs (D <= 0.058 is a leak of 5.6 percent, page: 2 percent). -/
open Confine
noncomputable section
example (n : ℕ) [NeZero n] (β : ℝ) (L : ℕ)
    (h1 : 0 < torZ (haarSU n) (wilson n β) 1 L (2 * L) (2 * L) (2 * L))
    (h2 : 0 < torZ (haarSU n) (wilson n β) 1 (2 * L) (2 * L) (2 * L) (2 * L)) :
    boxDefect (haarSU n) (wilson n β) L
      = 1 - Real.exp (-(2 * Real.log (torZ (haarSU n) (wilson n β) 1 L (2 * L) (2 * L) (2 * L))
          - Real.log (torZ (haarSU n) (wilson n β) 1 (2 * L) (2 * L) (2 * L) (2 * L)))) := by
  unfold boxDefect
  have e : Real.exp (2 * Real.log (torZ (haarSU n) (wilson n β) 1 L (2 * L) (2 * L) (2 * L)))
      = torZ (haarSU n) (wilson n β) 1 L (2 * L) (2 * L) (2 * L) ^ 2 := by
    rw [two_mul (Real.log _), Real.exp_add, Real.exp_log h1, sq]
  rw [neg_sub, Real.exp_sub, Real.exp_log h2, e]
end
