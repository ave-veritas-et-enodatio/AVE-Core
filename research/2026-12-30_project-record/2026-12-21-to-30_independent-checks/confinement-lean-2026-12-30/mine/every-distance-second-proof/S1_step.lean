import Confine.Main
open Confine

/-- The textbook two-loop length of one grid step for SU(3) glue, up to a constant factor (which the
free size `ℓ` in `GoodBoxOfFixedSize` absorbs): with it the open question has no free function left. -/
noncomputable def twoLoopStep (β : ℝ) : ℝ :=
  (8 * Real.pi ^ 2 * max β 1 / 33) ^ ((51:ℝ) / 121) * Real.exp (-(4 * Real.pi ^ 2 * β / 33))

theorem twoLoopStep_pos (β : ℝ) : 0 < twoLoopStep β := by
  have : (0:ℝ) < max β 1 := lt_of_lt_of_le one_pos (le_max_right _ _)
  unfold twoLoopStep
  positivity

/-- A constant factor in the step changes nothing in the open statement. -/
theorem good_box_scale {step : ℝ → ℝ} {k : ℝ} (hk : 0 < k) (h : GoodBoxOfFixedSize step) :
    GoodBoxOfFixedSize (fun β => k * step β) := by
  obtain ⟨ℓ, β₀, H⟩ := h
  refine ⟨k * ℓ, β₀, fun β hβ => ?_⟩
  obtain ⟨L, h1, h2, h3, h4⟩ := H β hβ
  refine ⟨L, h1, h2, ?_, h4⟩
  show (L:ℝ) * (k * step β) ≤ k * ℓ
  have := mul_le_mul_of_nonneg_left h3 hk.le
  linarith

#print axioms twoLoopStep_pos
#print axioms good_box_scale
