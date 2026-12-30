import Confine.OneBox

/-!
# Color: `SU(3)` (and every `SU(n)`) with Wilson's action
-/

open MeasureTheory Finset Matrix

namespace Confine

/-! ### Haar measure of a compact group is invariant under inversion -/

section Haar

open scoped Pointwise

variable {G : Type*} [Group G] [MeasurableSpace G] [MeasurableMul₂ G] [MeasurableInv G]

/-- A left invariant probability measure on a group is invariant under inversion. -/
theorem inv_invariant (μ : Measure G) [IsProbabilityMeasure μ] [μ.IsMulLeftInvariant] :
    μ.IsInvInvariant := by
  constructor
  ext A hA
  rw [Measure.inv_apply]
  have hm : Measurable fun p : G × G => A.indicator (fun _ => (1 : ENNReal)) (p.1⁻¹ * p.2) :=
    (measurable_const.indicator hA).comp ((measurable_fst.inv).mul measurable_snd)
  have e1 : μ A = ∫⁻ x, ∫⁻ y, A.indicator (fun _ => (1 : ENNReal)) (x⁻¹ * y) ∂μ ∂μ := by
    have : ∀ x, ∫⁻ y, A.indicator (fun _ => (1 : ENNReal)) (x⁻¹ * y) ∂μ = μ A := by
      intro x
      rw [lintegral_mul_left_eq_self (fun y => A.indicator (fun _ => (1 : ENNReal)) y) x⁻¹,
        lintegral_indicator hA]
      simp
    simp_rw [this]; simp
  have e2 : μ A⁻¹ = ∫⁻ y, ∫⁻ x, A.indicator (fun _ => (1 : ENNReal)) (x⁻¹ * y) ∂μ ∂μ := by
    have : ∀ y, ∫⁻ x, A.indicator (fun _ => (1 : ENNReal)) (x⁻¹ * y) ∂μ = μ A⁻¹ := by
      intro y
      rw [← lintegral_mul_left_eq_self
        (fun x => A.indicator (fun _ => (1 : ENNReal)) (x⁻¹ * y)) y]
      have : ∀ x, A.indicator (fun _ => (1 : ENNReal)) ((y * x)⁻¹ * y)
          = A⁻¹.indicator (fun _ => (1 : ENNReal)) x := by
        intro x
        rw [_root_.mul_inv_rev, inv_mul_cancel_right]
        by_cases h : x⁻¹ ∈ A
        · rw [Set.indicator_of_mem h, Set.indicator_of_mem (Set.mem_inv.mpr h)]
        · rw [Set.indicator_of_notMem h,
            Set.indicator_of_notMem (fun h' => h (Set.mem_inv.mp h'))]
      simp_rw [this]
      rw [lintegral_indicator hA.inv]
      simp
    simp_rw [this]; simp
  rw [e1, e2, lintegral_lintegral_swap]
  exact (hm.comp measurable_swap).aemeasurable

end Haar

/-- the special unitary group; `SU 3` is the group of color -/
abbrev SU (n : ℕ) := Matrix.specialUnitaryGroup (Fin n) ℂ

instance (n : ℕ) : SecondCountableTopology (Matrix (Fin n) (Fin n) ℂ) :=
  inferInstanceAs (SecondCountableTopology (Fin n → Fin n → ℂ))

instance (n : ℕ) : SecondCountableTopology (SU n) :=
  TopologicalSpace.Subtype.secondCountableTopology _

instance (n : ℕ) : ContinuousInv (SU n) where
  continuous_inv := by
    refine Continuous.subtype_mk ?_ _
    exact continuous_star.comp continuous_subtypeVal

instance (n : ℕ) : IsTopologicalGroup (SU n) where

/-- the invariant ("Haar") probability measure on `SU(n)` -/
noncomputable def haarSU (n : ℕ) : Measure (SU n) := Measure.haarMeasure ⊤

instance (n : ℕ) : IsProbabilityMeasure (haarSU n) :=
  ⟨by
    have := Measure.haarMeasure_self (K₀ := (⊤ : TopologicalSpace.PositiveCompacts (SU n)))
    simpa [haarSU] using this⟩

instance (n : ℕ) : (haarSU n).IsMulLeftInvariant := by unfold haarSU; infer_instance

instance (n : ℕ) : (haarSU n).IsInvInvariant := inv_invariant _

/-- The shift by one phase: `exp(2πi/n)` times the unit matrix. -/
noncomputable def phase (n : ℕ) [NeZero n] : SU n :=
  ⟨Complex.exp (2 * Real.pi * Complex.I / n) • (1 : Matrix (Fin n) (Fin n) ℂ), by
    have hn : (n : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne n)
    rw [Matrix.mem_specialUnitaryGroup_iff]
    constructor
    · rw [Matrix.mem_unitaryGroup_iff, star_smul, star_one, smul_mul_smul_comm, one_mul]
      have : Complex.exp (2 * Real.pi * Complex.I / n)
          * star (Complex.exp (2 * Real.pi * Complex.I / n)) = 1 := by
        have e : 2 * Real.pi * Complex.I / n = ((2 * Real.pi / n : ℝ) : ℂ) * Complex.I := by
          push_cast; ring
        rw [e, Complex.star_def, ← Complex.exp_conj, ← Complex.exp_add, map_mul,
          Complex.conj_ofReal, Complex.conj_I, mul_neg, add_neg_cancel, Complex.exp_zero]
      rw [this, one_smul]
    · rw [Matrix.det_smul, Matrix.det_one, mul_one, Fintype.card_fin, ← Complex.exp_natCast_mul]
      rw [mul_div_cancel₀ _ hn]
      exact Complex.exp_two_pi_mul_I⟩

lemma phase_central (n : ℕ) [NeZero n] (g : SU n) : phase n * g = g * phase n := by
  ext1; simp [phase]

lemma phase_pow (n : ℕ) [NeZero n] : phase n ^ n = 1 := by
  have hn : (n : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne n)
  ext1
  simp only [phase, SubmonoidClass.mk_pow, smul_pow, one_pow, OneMemClass.coe_one]
  rw [← Complex.exp_natCast_mul, mul_div_cancel₀ _ hn, Complex.exp_two_pi_mul_I, one_smul]

/-- Wilson's action of one oriented plaquette with product `g`: `-(β/2)(1 - Re tr g / n)`.
Every plaquette is counted in both orientations, which gives the usual `-β (1 - Re tr U_p / n)`. -/
noncomputable def wilson (n : ℕ) (β : ℝ) (g : SU n) : ℝ :=
  -(β / 2) * (1 - (Matrix.trace (g : Matrix (Fin n) (Fin n) ℂ)).re / n)

lemma wilson_cont (n : ℕ) (β : ℝ) : Continuous (wilson n β) := by
  unfold wilson
  have : Continuous fun g : SU n => Matrix.trace (g : Matrix (Fin n) (Fin n) ℂ) :=
    Continuous.matrix_trace continuous_subtypeVal
  fun_prop

lemma wilson_class (n : ℕ) (β : ℝ) : IsClass (wilson n β) := by
  intro g h
  unfold wilson
  have : Matrix.trace ((h * g * h⁻¹ : SU n) : Matrix (Fin n) (Fin n) ℂ)
      = Matrix.trace (g : Matrix (Fin n) (Fin n) ℂ) := by
    have e : ((h * g * h⁻¹ : SU n) : Matrix (Fin n) (Fin n) ℂ)
        = (h : Matrix (Fin n) (Fin n) ℂ) * (g : Matrix (Fin n) (Fin n) ℂ)
          * ((h⁻¹ : SU n) : Matrix (Fin n) (Fin n) ℂ) := rfl
    rw [e, Matrix.trace_mul_comm, ← Matrix.mul_assoc]
    have e2 : ((h⁻¹ : SU n) : Matrix (Fin n) (Fin n) ℂ) * (h : Matrix (Fin n) (Fin n) ℂ)
        = ((h⁻¹ * h : SU n) : Matrix (Fin n) (Fin n) ℂ) := rfl
    rw [e2, inv_mul_cancel]; simp
  rw [this]

lemma wilson_inv (n : ℕ) (β : ℝ) (g : SU n) : wilson n β g⁻¹ = wilson n β g := by
  unfold wilson
  have : (Matrix.trace ((g⁻¹ : SU n) : Matrix (Fin n) (Fin n) ℂ)).re
      = (Matrix.trace (g : Matrix (Fin n) (Fin n) ℂ)).re := by
    have e : ((g⁻¹ : SU n) : Matrix (Fin n) (Fin n) ℂ)
        = star (g : Matrix (Fin n) (Fin n) ℂ) := rfl
    rw [e, Matrix.star_eq_conjTranspose, Matrix.trace_conjTranspose]
    simp
  rw [this]

/-- **Color: one good box confines.**  Wilson's lattice theory with gauge group `SU(n)` in four
dimensions, at any coupling `β`.  If for one even size `L` the box test number is below `1/50`,
the lone phase has an energy that grows at least like `σ` times its length, at a first length `ℓ₀` and all its doublings. -/
theorem SU_one_box (n : ℕ) [NeZero n] (β : ℝ) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (hbox : boxDefect (haarSU n) (wilson n β) L < 1 / 50) :
    ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ ∀ i j : ℕ,
      loneShare (haarSU n) (wilson n β) n (phase n) (2 ^ i * (2 ^ j * ℓ₀)) (2 ^ j * ℓ₀)
          (2 ^ (j + 4) * (2 ^ j * ℓ₀)) (2 ^ (j + 4) * (2 ^ j * ℓ₀))
        ≤ Real.exp (-(σ * ((2 ^ i * (2 ^ j * ℓ₀) : ℕ) : ℝ) * ((2 ^ j * ℓ₀ : ℕ) : ℝ))) :=
  one_box_confines (haarSU n) (wilson_cont n β) (wilson_class n β) (wilson_inv n β) n
    (phase_central n) (phase_pow n) hL hL0 hbox

end Confine
