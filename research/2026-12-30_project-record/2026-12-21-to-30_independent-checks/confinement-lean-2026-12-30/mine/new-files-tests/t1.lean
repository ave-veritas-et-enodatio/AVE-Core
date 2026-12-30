import Confine.Main
open Confine MeasureTheory
#check @good_box_of_refinement
#print axioms good_box_of_refinement
#print axioms count_of_three_breaks_the_law
#print axioms law_with_shrinking_reach
section
variable {G : Type*} [Group G] [TopologicalSpace G] [MeasurableSpace G]
-- the "some box" form of the law says the same as "a box passes at every coupling"
theorem exists_form_iff (μG : Measure G) (s : ℝ → G → ℝ) {Δ : ℝ} (hΔ : 0 < Δ)
    (h0 : boxDefect μG (s 0) 2 ≤ 1/100) :
    (∀ β, 0 ≤ β → (∃ L, Even L ∧ 0 < L ∧ boxDefect μG (s β) L ≤ 1/100) →
      ∀ β', β ≤ β' → β' ≤ β + Δ → ∃ L, Even L ∧ 0 < L ∧ boxDefect μG (s β') L ≤ 1/100) ↔
    ∀ β, 0 ≤ β → ∃ L, Even L ∧ 0 < L ∧ boxDefect μG (s β) L ≤ 1/100 := by
  constructor
  · intro law
    have key : ∀ n : ℕ, ∀ β, 0 ≤ β → β ≤ n * Δ → ∃ L, Even L ∧ 0 < L ∧ boxDefect μG (s β) L ≤ 1/100 := by
      intro n
      induction n with
      | zero =>
        intro β h1 h2
        have : β = 0 := le_antisymm (by simpa using h2) h1
        subst this; exact ⟨2, by decide, by norm_num, h0⟩
      | succ n ih =>
        intro β h1 h2
        push_cast at h2
        by_cases h : β ≤ n * Δ
        · exact ih β h1 h
        · push Not at h
          exact law (n * Δ) (by positivity) (ih _ (by positivity) le_rfl) β h.le (by linarith)
    intro β hβ
    obtain ⟨n, hn⟩ := exists_nat_ge (β / Δ)
    exact key n β hβ ((div_le_iff₀ hΔ).mp hn)
  · intro h β hβ _ β' h1 _
    exact h β' (hβ.trans h1)
end
-- one coupling with no passing box kills every fixed reach, any group
theorem bad_point_breaks {G : Type*} [Group G] [TopologicalSpace G] [MeasurableSpace G]
    {μG : Measure G} {s : ℝ → G → ℝ} (h00 : ∀ L, boxDefect μG (s 0) L ≤ 1 / 100)
    {b : ℝ} (hb : 0 ≤ b) (hbad : ∀ L, Even L → 0 < L → 1/100 < boxDefect μG (s b) L)
    {Δ : ℝ} (hΔ : 0 < Δ) : ¬ RefinementLaw μG s (fun β => β + Δ) := fun law => by
  obtain ⟨L, h1, h2, h3⟩ := good_box_at_every_coupling hΔ h00 law b hb
  exact absurd h3 (not_le.mpr (hbad L h1 h2))
-- the slack in one step is exactly c (1/b - 1/b')
example (c β β' : ℝ) : slackStep c β ≤ 2 * slackStep c β' ↔
    twoLoopStep β * Real.exp (c / β - c / β') ≤ 2 * twoLoopStep β' := by
  unfold slackStep
  rw [Real.exp_sub, mul_div_assoc', div_le_iff₀ (Real.exp_pos _), mul_assoc 2]
