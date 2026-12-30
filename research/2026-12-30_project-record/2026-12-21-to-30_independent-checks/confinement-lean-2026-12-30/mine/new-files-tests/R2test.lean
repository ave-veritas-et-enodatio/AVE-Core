import Confine.Main
open Confine MeasureTheory Finset

/-- the box test really passes: beta = 1/409600, L = 2, at exactly one percent -/
theorem passes : boxDefect (haarSU 3) (wilson 3 (1/409600)) 2 ≤ 1 / 100 := by
  have hβ : (0:ℝ) ≤ 1/409600 := by norm_num
  unfold boxDefect
  have h1 := le_torZ 3 hβ 1 (2 * 2) (2 * 2) (2 * 2) (2 * 2)
  have h2 := torZ_le_one 3 hβ 1 2 (2 * 2) (2 * 2) (2 * 2)
  have h3 : 0 < torZ (haarSU 3) (wilson 3 (1/409600)) 1 2 (2 * 2) (2 * 2) (2 * 2) :=
    torZ_pos (wilson_cont 3 _) _ _ _ _ _
  set P := torZ (haarSU 3) (wilson 3 (1/409600)) 1 (2 * 2) (2 * 2) (2 * 2) (2 * 2)
  set Q := torZ (haarSU 3) (wilson 3 (1/409600)) 1 2 (2 * 2) (2 * 2) (2 * 2)
  have h4 : 1 - 1 / 100 ≤ P := by
    refine le_trans ?_ h1
    have := Real.add_one_le_exp (-((1/409600:ℝ) * (((2 * 2 : ℕ) : ℝ) * ((2 * 2 : ℕ) : ℝ)
      * ((2 * 2 : ℕ) : ℝ) * ((2 * 2 : ℕ) : ℝ) * 16)))
    push_cast at this ⊢
    linarith
  have h5 : P ≤ P / Q ^ 2 := by
    rw [le_div_iff₀ (by positivity)]
    have : Q ^ 2 ≤ 1 := by nlinarith
    nlinarith
  linarith

lemma num4 : 108 * Real.exp (-(Real.log 12 / ((64 * 2 : ℕ) : ℝ) ^ 2 * (512:ℕ) * (128:ℕ))) = 1/192 := by
  have : -(Real.log 12 / ((64 * 2 : ℕ) : ℝ) ^ 2 * (512:ℕ) * (128:ℕ)) = -(4 * Real.log 12) := by
    push_cast; ring
  rw [this, Real.exp_neg, show (4:ℝ) * Real.log 12 = ((4:ℕ):ℝ) * Real.log 12 by norm_num,
    Real.exp_nat_mul, Real.exp_log (by norm_num)]
  norm_num

/-- any stiffness: two lines 512 steps apart, time 128, box 1024 x 128 x 2048 x 2048 -/
theorem pair_any (β : ℝ) (h : boxDefect (haarSU 3) (wilson 3 β) 2 ≤ 1/100)
    (y y' w₁ w₂ : Fin 2048) :
    ‖pairCorr 3 β 1024 128 2048 2048 ⟨0, by norm_num⟩ ⟨512, by norm_num⟩ y y' w₁ w₂‖ ≤ 1/192 := by
  have := SU3_pair_explicit β (L := 2) (by decide) (by norm_num) h 1 0 (ℓ := 128) (w := 2048)
    (a := 1024) (R := 512) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) y y' w₁ w₂
  rwa [num4] at this

/-- down to numbers, no hypothesis left -/
theorem pair_real (y y' w₁ w₂ : Fin 2048) :
    ‖pairCorr 3 (1/409600) 1024 128 2048 2048 ⟨0, by norm_num⟩ ⟨512, by norm_num⟩ y y' w₁ w₂‖
      ≤ 1/192 := pair_any _ passes y y' w₁ w₂

/-- what free color would do: a pair that keeps more than 1/192 makes the small box leak -/
theorem free_breaks (β : ℝ) (y y' w₁ w₂ : Fin 2048)
    (h : 1/192 < ‖pairCorr 3 β 1024 128 2048 2048 ⟨0, by norm_num⟩ ⟨512, by norm_num⟩ y y' w₁ w₂‖) :
    1/100 < boxDefect (haarSU 3) (wilson 3 β) 2 := by
  by_contra hc
  exact absurd (pair_any β (not_lt.mp hc) y y' w₁ w₂) (not_le.mpr h)

/-- the frozen field (all links 1) gives the pair its full 9 -/
theorem frozen (y : Fin 2048) :
    ‖tr (line (fun _ => (1 : SU 3) : Site 1024 128 2048 2048 × Fin 4 → SU 3) ⟨0, by norm_num⟩ y y) *
      (starRingEnd ℂ) (tr (line (fun _ => (1 : SU 3) : Site 1024 128 2048 2048 × Fin 4 → SU 3)
        ⟨512, by norm_num⟩ y y))‖ = 9 := by
  have : tr (1 : SU 3) = 3 := by simp [tr, Matrix.trace_one]
  simp [line, this]; norm_num

/-- the signal: L = 2, box 64^4, 32 steps -/
theorem gap_real {F H : ((Fin 64 × Fin 64 × Fin 64) × Fin 3 → SU 3) → ℝ} (hF : Continuous F)
    (hH : Continuous H) (h1 : ∀ x, |F x| ≤ 1) (h2 : ∀ x, |H x| ≤ 1) :
    |boxMean (haarSU 3) (wilson 3 (1/409600)) 64 64 64 64
          (fun U => F (slice U ⟨0, by norm_num⟩) * H (slice U ⟨32, by norm_num⟩))
        - boxMean (haarSU 3) (wilson 3 (1/409600)) 64 64 64 64 (fun U => F (slice U ⟨0, by norm_num⟩))
          * boxMean (haarSU 3) (wilson 3 (1/409600)) 64 64 64 64
              (fun U => H (slice U ⟨32, by norm_num⟩))| ≤ 1/16384 := by
  have := SU3_gap_explicit (1/409600) (L := 2) (by decide) (by norm_num) passes (k := 4) (M := 64)
    (by norm_num) (t := 32) (by norm_num) (by norm_num) (by norm_num) (by norm_num) hF hH h1 h2
  refine this.trans (le_of_eq ?_)
  rw [show (((32:ℕ):ℝ) / ((2:ℕ):ℝ)) = ((16:ℕ):ℝ) by norm_num, Real.rpow_natCast]
  norm_num

/-- the second hypothesis of `uniform_turn_is_central` is the inverse of the first.  The turned cell
may be anything (T): the fixed turns on the links do no work. -/
theorem turns_do_no_work {G I : Type*} [Group G] {T P : I → G} (hP : ∀ g, ∃ u, P u = g) {w w' : G}
    (h : ∀ u, T u = w * P u) (h' : ∀ u, (T u)⁻¹ = w' * (P u)⁻¹) (g : G) : g * w = w * g := by
  obtain ⟨u, rfl⟩ := hP g
  obtain ⟨u₁, h1⟩ := hP 1
  have a := h' u; have b := h' u₁
  rw [h u] at a; rw [h u₁, h1] at b
  simp only [mul_one, inv_one, mul_inv_rev] at a b
  rw [← b] at a
  have : (P u)⁻¹ * w⁻¹ = w⁻¹ * (P u)⁻¹ := a
  have := congrArg (·⁻¹) this
  simpa using this.symm

/-- one reading alone allows any factor -/
theorem one_reading_any {G : Type*} [Group G] (w u₁ u₂ u₃ u₄ : G) :
    (w * u₁ * 1) * (1 * u₂ * 1) * (1 * u₃ * 1)⁻¹ * (1 * u₄ * 1)⁻¹ = w * (u₁ * u₂ * u₃⁻¹ * u₄⁻¹) := by
  group

lemma conj_tr {n : ℕ} (g : SU n) : tr g⁻¹ = (starRingEnd ℂ) (tr g) := by
  have e : ((g⁻¹ : SU n) : Matrix (Fin n) (Fin n) ℂ) = star (g : Matrix (Fin n) (Fin n) ℂ) := rfl
  unfold tr
  rw [e, Matrix.star_eq_conjTranspose, Matrix.trace_conjTranspose]; rfl

#print axioms pair_real
#print axioms gap_real
#print axioms free_breaks
#print axioms turns_do_no_work
#print axioms SU_pair_everywhere
#print axioms SU_gap_everywhere
#print axioms uniform_turn_is_central
