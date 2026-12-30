import Confine.Main
open Confine MeasureTheory Finset

lemma tr_inv' {n : ℕ} (g : SU n) : tr g⁻¹ = (starRingEnd ℂ) (tr g) := by
  have e : ((g⁻¹ : SU n) : Matrix (Fin n) (Fin n) ℂ) = star (g : Matrix (Fin n) (Fin n) ℂ) := rfl
  unfold tr
  rw [e, Matrix.star_eq_conjTranspose, Matrix.trace_conjTranspose]; rfl

/-- a fixed matrix that only rescales every trace is a whole n-th of a turn -/
theorem trace_turn {n : ℕ} (hn : 0 < n) {X : SU n} {c : ℂ} (h : ∀ g : SU n, tr (X * g) = c * tr g) :
    c ^ n = 1 ∧ (X : Matrix (Fin n) (Fin n) ℂ) = c • 1 := by
  have hn' : (n:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hn.ne'
  have t1 : tr (1 : SU n) = n := by simp [tr, Matrix.trace_one]
  have h1 : tr X = c * n := by simpa [t1] using h 1
  have h2 : (n:ℂ) = c * (starRingEnd ℂ) (tr X) := by
    have := h X⁻¹; rwa [mul_inv_cancel, t1, tr_inv'] at this
  have hc : c * (starRingEnd ℂ) c = 1 := by
    rw [h1, map_mul, Complex.conj_natCast, ← mul_assoc] at h2
    exact mul_right_cancel₀ hn' (by rw [one_mul]; exact h2.symm)
  have hX : (X : Matrix (Fin n) (Fin n) ℂ) = c • 1 := by
    set M := (X : Matrix (Fin n) (Fin n) ℂ) with hM
    have u : M * M.conjTranspose = 1 := by
      have := (Matrix.mem_specialUnitaryGroup_iff.mp X.2).1
      rw [Matrix.mem_unitaryGroup_iff] at this; exact this
    have hT : Matrix.trace M = c * n := h1
    have hT' : Matrix.trace M.conjTranspose = (starRingEnd ℂ) c * n := by
      rw [Matrix.trace_conjTranspose, hT]; simp
    have z : Matrix.trace ((M - c • 1) * (M - c • 1).conjTranspose) = 0 := by
      rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_smul, Matrix.conjTranspose_one,
        sub_mul, mul_sub, mul_sub, u]
      simp only [Matrix.mul_smul, Matrix.smul_mul, mul_one, one_mul, Matrix.trace_sub,
        Matrix.trace_smul, Matrix.trace_one, Fintype.card_fin, hT, hT', smul_eq_mul]
      have : star c = (starRingEnd ℂ) c := rfl
      rw [this]
      linear_combination (-(n:ℂ)) * hc
    open ComplexOrder in
    have := Matrix.trace_mul_conjTranspose_self_eq_zero_iff.mp z
    exact sub_eq_zero.mp this
  refine ⟨?_, hX⟩
  have d := (Matrix.mem_specialUnitaryGroup_iff.mp X.2).2
  rw [hX, Matrix.det_smul, Matrix.det_one, mul_one, Fintype.card_fin] at d
  exact d

/-- whole grid, any fixed turn on either side of any link, one reading, light's reading (the trace):
if a cell's reading is only multiplied by a fixed number c, then c is a whole n-th of a turn -/
theorem grid_turn {n : ℕ} (hn : 0 < n) {V D : Type*} [DecidableEq V] [DecidableEq D]
    (sh : D → V → V) (a b : V × D → SU n) (c : V → D → D → ℂ)
    (h : ∀ (U : V × D → SU n) x μ ν,
      tr (plaq sh (fun l => a l * U l * b l) x μ ν) = c x μ ν * tr (plaq sh U x μ ν))
    (x : V) {μ ν : D} (hμν : μ ≠ ν) (hx : sh ν x ≠ x) : c x μ ν ^ n = 1 := by
  refine (trace_turn hn (X := b (x, μ) * (a (sh μ x, ν) * b (sh μ x, ν))
    * (a (sh ν x, μ) * b (sh ν x, μ))⁻¹ * (a (x, ν) * b (x, ν))⁻¹ * a (x, μ)) fun g => ?_).1
  have k := h (Function.update 1 (x, μ) g) x μ ν
  have n1 : ((sh μ x, ν) : V × D) ≠ (x, μ) := fun e => hμν (Prod.ext_iff.mp e).2.symm
  have n2 : ((sh ν x, μ) : V × D) ≠ (x, μ) := fun e => hx (Prod.ext_iff.mp e).1
  have n3 : ((x, ν) : V × D) ≠ (x, μ) := fun e => hμν (Prod.ext_iff.mp e).2.symm
  simp only [plaq, Function.update_self, Function.update_of_ne n1, Function.update_of_ne n2,
    Function.update_of_ne n3, Pi.one_apply, mul_one, inv_one] at k
  rw [← k]
  have cyc : ∀ p q : SU n, tr (p * q) = tr (q * p) := fun p q => by
    unfold tr; exact Matrix.trace_mul_comm _ _
  set K := (a (sh μ x, ν) * b (sh μ x, ν)) * (a (sh ν x, μ) * b (sh ν x, μ))⁻¹
    * (a (x, ν) * b (x, ν))⁻¹ with hK
  have e1 : b (x, μ) * (a (sh μ x, ν) * b (sh μ x, ν)) * (a (sh ν x, μ) * b (sh ν x, μ))⁻¹
      * (a (x, ν) * b (x, ν))⁻¹ * a (x, μ) * g = (b (x, μ) * K) * (a (x, μ) * g) := by
    rw [hK]; group
  have e2 : a (x, μ) * g * b (x, μ) * (a (sh μ x, ν) * b (sh μ x, ν))
      * (a (sh ν x, μ) * b (sh ν x, μ))⁻¹ * (a (x, ν) * b (x, ν))⁻¹
      = (a (x, μ) * g) * (b (x, μ) * K) := by rw [hK]; group
  rw [e1, e2, cyc]

/-- at every fixed distance the free energy per step of time is at least sigma R, up to any eps, once
the time (and with it the cross-section) is long -/
theorem energy_in_growing_boxes (n : ℕ) [NeZero n] (hn : 2 ≤ n) (β : ℝ) {L : ℕ} (hL : Even L)
    (hL0 : 0 < L) (hbox : boxDefect (haarSU n) (wilson n β) L < 1 / 50) :
    ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ ∀ ε : ℝ, 0 < ε → ∃ J : ℕ, ∀ (i j ℓ w a R : ℕ), J ≤ j →
      ℓ = 2 ^ j * ℓ₀ → w = 2 ^ (j + 4) * ℓ → a = 2 ^ (i + 2) * ℓ → 0 < R → 2 * R ≤ a →
      ∀ (h0 : 0 < a) (h1 : R < a) (y y' w₁ w₂ : Fin w),
        0 < ‖pairCorr n β a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂‖ →
        σ * R - ε ≤ -Real.log ‖pairCorr n β a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂‖ / ℓ := by
  obtain ⟨σ, hσ, ℓ₀, hℓ₀, H⟩ := SU_pair_everywhere n hn β hL hL0 hbox
  refine ⟨σ, hσ, ℓ₀, hℓ₀, fun ε hε => ?_⟩
  have hn2 : (2:ℝ) ≤ n := by exact_mod_cast hn
  set C : ℝ := 12 * (n:ℝ) ^ 2 with hC
  have hC0 : 0 < C := by positivity
  obtain ⟨J, hJ⟩ := exists_nat_ge (Real.log C / ε)
  refine ⟨J, fun i j ℓ w a R hj hℓ hw ha hR0 hR h0 h1 y y' w₁ w₂ hx => ?_⟩
  have hℓ0 : 0 < ℓ := by rw [hℓ]; positivity
  have key := pair_energy hx hC0 hℓ0 (H i j ℓ w a R hℓ hw ha hR0 hR h0 h1 y y' w₁ w₂)
  have hJℓ : (J:ℝ) ≤ ℓ := by
    have : J ≤ ℓ := calc J ≤ j := hj
      _ ≤ 2 ^ j := Nat.lt_two_pow_self.le
      _ ≤ 2 ^ j * ℓ₀ := Nat.le_mul_of_pos_right _ hℓ₀
      _ = ℓ := hℓ.symm
    exact_mod_cast this
  have : Real.log C / ℓ ≤ ε := by
    rw [div_le_iff₀ (Nat.cast_pos.mpr hℓ0)]
    have h2 := (div_le_iff₀ hε).mp (hJ.trans hJℓ)
    linarith
  linarith

#print axioms grid_turn
#print axioms energy_in_growing_boxes
