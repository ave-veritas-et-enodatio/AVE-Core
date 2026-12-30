/- C7 test 3. SHOULD SHOW: everything compiles; no `False` without a hypothesis comes out.
   Each example shows how close a silly case comes, and which hypothesis stops it. -/
import Confine.Main
open MeasureTheory Finset Confine

/-- the empty box passes the test, so `0 < L` is needed in every headline theorem (and is there) -/
theorem t_empty_box {G : Type*} [Group G] [MeasurableSpace G] (μG : Measure G)
    [IsProbabilityMeasure μG] (s : G → ℝ) : boxDefect μG s 0 = 0 := by
  have h : torZ μG s 1 0 0 0 0 = 1 := by
    unfold torZ partZ act
    simp
  show 1 - torZ μG s 1 0 0 0 0 / torZ μG s 1 0 0 0 0 ^ 2 = 0
  rw [h]; norm_num

/-- with L = 0 allowed, `count_of_three_lets_go` would be false -/
example (h : ∀ L : ℕ, Even L → 1 / 50 ≤ boxDefect haarCount3 (wilson3 5) L) : False := by
  have := h 0 (by decide)
  rw [t_empty_box] at this
  norm_num at this

/-- a passing box for the count at beta = 5 would give False: the two halves do fight -/
example {L : ℕ} (hL : Even L) (h0 : 0 < L) (h : boxDefect haarCount3 (wilson3 5) L < 1 / 50) :
    False := absurd ((count_of_three_lets_go (β := 5) le_rfl).2 L hL h0) (not_le.mpr h)

/-- THE CONCLUSION OF THE HEADLINE THEOREM IS NOT TRUE FOR AN EMPTY REASON:
    the same sentence is false for the count of three at beta = 5 -/
theorem t_conclusion_can_fail : ¬ ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ ∀ i j : ℕ,
    loneShare haarCount3 (wilson3 5) 3 (Multiplicative.ofAdd (1 : ZMod 3))
        (2 ^ i * (2 ^ j * ℓ₀)) (2 ^ j * ℓ₀)
        (2 ^ (j + 4) * (2 ^ j * ℓ₀)) (2 ^ (j + 4) * (2 ^ j * ℓ₀))
      ≤ Real.exp (-(σ * ((2 ^ i * (2 ^ j * ℓ₀) : ℕ) : ℝ) * ((2 ^ j * ℓ₀ : ℕ) : ℝ))) := by
  rintro ⟨σ, hσ, l₀, hl₀, H⟩
  obtain ⟨j, hj⟩ := pow_unbounded_of_one_lt (2 / σ) (show (1:ℝ) < 2 by norm_num)
  have h1 := H 0 j
  rw [pow_zero, one_mul] at h1
  have hpos : 0 < 2 ^ j * l₀ := by positivity
  have h2 : 16 * (2 ^ j * l₀) ≤ 2 ^ (j + 4) * (2 ^ j * l₀) := by
    refine Nat.mul_le_mul_right _ ?_
    rw [pow_add]; have := Nat.one_le_two_pow (n := j); omega
  have h3 := (count_of_three_lets_go (β := 5) le_rfl).1 _ _ hpos h2
  have h4 : Real.exp (-(σ * ((2 ^ j * l₀ : ℕ) : ℝ) * ((2 ^ j * l₀ : ℕ) : ℝ))) ≤ 1 / 3 := by
    have a1 : (2:ℝ) ^ j ≤ ((2 ^ j * l₀ : ℕ) : ℝ) := by
      exact_mod_cast Nat.le_mul_of_pos_right _ hl₀
    have a2 : (1:ℝ) ≤ ((2 ^ j * l₀ : ℕ) : ℝ) := by exact_mod_cast hpos
    have a3 : 2 ≤ σ * ((2 ^ j * l₀ : ℕ) : ℝ) := by
      have : 2 < σ * 2 ^ j := by rwa [div_lt_iff₀' hσ] at hj
      nlinarith
    have a4 : 2 ≤ σ * ((2 ^ j * l₀ : ℕ) : ℝ) * ((2 ^ j * l₀ : ℕ) : ℝ) := by nlinarith
    have a5 : (3:ℝ) ≤ Real.exp 2 := by have := Real.add_one_le_exp (2:ℝ); linarith
    rw [Real.exp_neg, one_div]
    exact inv_anti₀ (by norm_num) (a5.trans (Real.exp_le_exp.mpr a4))
  linarith

/-- a grid step that grows with beta makes the open statement plainly false -/
theorem t_silly_step_false : ¬ GoodBoxOfFixedSize (fun β => |β| + 1) := by
  rintro ⟨ℓ, β₀, H⟩
  obtain ⟨L, -, h2, h3, -⟩ := H (max β₀ |ℓ|) (le_max_left _ _)
  have a1 : (1:ℝ) ≤ L := by exact_mod_cast h2
  have a2 : |ℓ| ≤ |max β₀ (|ℓ|)| := (le_max_right _ _).trans (le_abs_self _)
  have a3 : ℓ ≤ |ℓ| := le_abs_self ℓ
  have a4 := abs_nonneg (max β₀ |ℓ|)
  have h3' : (L:ℝ) * (|max β₀ (|ℓ|)| + 1) ≤ ℓ := h3
  nlinarith [mul_nonneg (sub_nonneg.mpr a1) (show (0:ℝ) ≤ |max β₀ (|ℓ|)| + 1 by linarith)]

/-- with the step free, the open statement for SOME positive step says only that every stiff grid
    has a passing box of whatever size. The meter comes in by hand, through `step`. -/
theorem t_free_step_iff :
    (∃ step : ℝ → ℝ, (∀ β, 0 < step β) ∧ GoodBoxOfFixedSize step) ↔
      ∃ β₀ : ℝ, ∀ β : ℝ, β₀ ≤ β → ∃ L : ℕ, Even L ∧ 0 < L ∧
        boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100 := by
  classical
  constructor
  · rintro ⟨step, -, ℓ, β₀, H⟩
    refine ⟨β₀, fun β hβ => ?_⟩
    obtain ⟨L, h1, h2, -, h4⟩ := H β hβ
    exact ⟨L, h1, h2, h4⟩
  · rintro ⟨β₀, H⟩
    choose! f hf using H
    refine ⟨fun β => if β₀ ≤ β then 1 / (f β : ℝ) else 1, fun β => ?_, 1, β₀, fun β hβ => ?_⟩
    · by_cases h : β₀ ≤ β
      · have h2 : (0:ℝ) < f β := by exact_mod_cast (hf β h).2.1
        simp only [h, ite_true]; positivity
      · simp only [h, ite_false]; norm_num
    · have h2 : (0:ℝ) < f β := by exact_mod_cast (hf β hβ).2.1
      refine ⟨f β, (hf β hβ).1, (hf β hβ).2.1, ?_, (hf β hβ).2.2⟩
      simp only [hβ, ite_true]
      rw [mul_one_div, div_self h2.ne']

/-- SHOULD FAIL, twice (that is the test): no automatic road to False from the headline theorems -/
example : True := by
  have a := count_of_three_lets_go (β := 5) le_rfl
  have b := SU_strong_coupling 3 (β := 1 / 250000) (by norm_num) le_rfl
  have c := count_of_three_melts
  have d := SU_first_failure 3
  fail_if_success (exfalso; linarith)
  fail_if_success (exfalso; simp_all; done)
  trivial
