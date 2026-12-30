import Confine.SU

/-!
# The box test passes at strong coupling, so the theorem is not empty
-/

open MeasureTheory Finset Matrix

namespace Confine

lemma trace_re_bound (n : ℕ) (g : SU n) :
    |(Matrix.trace (g : Matrix (Fin n) (Fin n) ℂ)).re| ≤ n := by
  refine (Complex.abs_re_le_norm _).trans ?_
  unfold Matrix.trace
  refine (norm_sum_le _ _).trans ?_
  have hg : (g : Matrix (Fin n) (Fin n) ℂ) ∈ Matrix.unitaryGroup (Fin n) ℂ :=
    (Matrix.mem_specialUnitaryGroup_iff.mp g.2).1
  calc ∑ i, ‖Matrix.diag (g : Matrix (Fin n) (Fin n) ℂ) i‖ ≤ ∑ _i : Fin n, (1:ℝ) :=
        Finset.sum_le_sum fun i _ => entry_norm_bound_of_unitary hg i i
    _ = n := by simp

lemma wilson_bounds (n : ℕ) [NeZero n] {β : ℝ} (hβ : 0 ≤ β) (g : SU n) :
    -β ≤ wilson n β g ∧ wilson n β g ≤ 0 := by
  have hn : (0:ℝ) < n := Nat.cast_pos.mpr (NeZero.pos n)
  have h := abs_le.mp (trace_re_bound n g)
  set t := (Matrix.trace (g : Matrix (Fin n) (Fin n) ℂ)).re
  have h1 : t / n ≤ 1 := by rw [div_le_one hn]; exact h.2
  have h2 : -1 ≤ t / n := by rw [le_div_iff₀ hn]; linarith [h.1]
  unfold wilson
  constructor <;> nlinarith

/-- `Z ≤ 1` when the action is never positive -/
lemma torZ_le_one (n : ℕ) [NeZero n] {β : ℝ} (hβ : 0 ≤ β) (z : SU n) (a b c d : ℕ) :
    torZ (haarSU n) (wilson n β) z a b c d ≤ 1 := by
  unfold torZ partZ
  have hc : Continuous fun U : Site a b c d × Fin 4 → SU n =>
      Real.exp (act (tsh a b c d) (wilson n β) (ttw a b c d z) U) := by
    have := wilson_cont n β
    unfold act plaq; fun_prop
  calc ∫ U, Real.exp (act (tsh a b c d) (wilson n β) (ttw a b c d z) U)
        ∂(Measure.pi fun _ => haarSU n)
      ≤ ∫ _U : Site a b c d × Fin 4 → SU n, (1:ℝ) ∂(Measure.pi fun _ => haarSU n) := by
        apply integral_mono (integrable_of_cont hc) (integrable_const _)
        intro U
        rw [Real.exp_le_one_iff]
        exact Finset.sum_nonpos fun x _ => Finset.sum_nonpos fun μ _ =>
          Finset.sum_nonpos fun ν _ => (wilson_bounds n hβ _).2
    _ = 1 := by simp

/-- a lower bound for the partition function -/
lemma le_torZ (n : ℕ) [NeZero n] {β : ℝ} (hβ : 0 ≤ β) (z : SU n) (a b c d : ℕ) :
    Real.exp (-(β * (a * b * c * d * 16))) ≤ torZ (haarSU n) (wilson n β) z a b c d := by
  unfold torZ partZ
  have hc : Continuous fun U : Site a b c d × Fin 4 → SU n =>
      Real.exp (act (tsh a b c d) (wilson n β) (ttw a b c d z) U) := by
    have := wilson_cont n β
    unfold act plaq; fun_prop
  calc Real.exp (-(β * (a * b * c * d * 16)))
      = ∫ _U : Site a b c d × Fin 4 → SU n, Real.exp (-(β * (a * b * c * d * 16)))
          ∂(Measure.pi fun _ => haarSU n) := by simp
    _ ≤ _ := by
        apply integral_mono (integrable_const _) (integrable_of_cont hc)
        intro U
        apply Real.exp_le_exp.mpr
        unfold act
        calc -(β * (a * b * c * d * 16))
            = ∑ _x : Site a b c d, ∑ _μ : Fin 4, ∑ _ν : Fin 4, (-β) := by
              simp only [Finset.sum_const, Finset.card_univ, Fintype.card_prod, Fintype.card_fin,
                nsmul_eq_mul]
              push_cast; ring
          _ ≤ _ := Finset.sum_le_sum fun x _ => Finset.sum_le_sum fun μ _ =>
              Finset.sum_le_sum fun ν _ => (wilson_bounds n hβ _).1

/-- **The box of size 2 passes the test at strong coupling.**  This is the passing box that keeps the
theorems from being empty.  In simulations the box of size 2 passes up to `β` of about 3.7. -/
theorem box_passes (n : ℕ) [NeZero n] {β : ℝ} (hβ : 0 ≤ β) (hβ2 : β ≤ 1 / 250000) :
    boxDefect (haarSU n) (wilson n β) 2 < 1 / 50 := by
  unfold boxDefect
  have h1 := le_torZ n hβ 1 (2 * 2) (2 * 2) (2 * 2) (2 * 2)
  have h2 := torZ_le_one n hβ 1 2 (2 * 2) (2 * 2) (2 * 2)
  have h3 : 0 < torZ (haarSU n) (wilson n β) 1 2 (2 * 2) (2 * 2) (2 * 2) :=
    torZ_pos (wilson_cont n β) _ _ _ _ _
  set P := torZ (haarSU n) (wilson n β) 1 (2 * 2) (2 * 2) (2 * 2) (2 * 2)
  set Q := torZ (haarSU n) (wilson n β) 1 2 (2 * 2) (2 * 2) (2 * 2)
  have h4 : 1 - β * 4096 ≤ P := by
    refine le_trans ?_ h1
    have := Real.add_one_le_exp (-(β * (((2 * 2 : ℕ) : ℝ) * ((2 * 2 : ℕ) : ℝ) * ((2 * 2 : ℕ) : ℝ)
      * ((2 * 2 : ℕ) : ℝ) * 16)))
    push_cast at this ⊢
    linarith
  have h5 : P ≤ P / Q ^ 2 := by
    rw [le_div_iff₀ (by positivity)]
    have hP : 0 < P := lt_of_lt_of_le (Real.exp_pos _) h1
    have : Q ^ 2 ≤ 1 := by nlinarith
    nlinarith
  linarith

/-- **Color is held at strong coupling, with no assumption left.**  For Wilson's `SU(n)` theory on
the four-dimensional grid with `0 ≤ β ≤ 1/250000` the share of a lone line of flux round the closed box
falls as `exp(-σ · length · time)`, at a first length `ℓ₀` and all its doublings. -/
theorem SU_strong_coupling (n : ℕ) [NeZero n] {β : ℝ} (hβ : 0 ≤ β) (hβ2 : β ≤ 1 / 250000) :
    ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ ∀ i j : ℕ,
      loneShare (haarSU n) (wilson n β) n (phase n) (2 ^ i * (2 ^ j * ℓ₀)) (2 ^ j * ℓ₀)
          (2 ^ (j + 4) * (2 ^ j * ℓ₀)) (2 ^ (j + 4) * (2 ^ j * ℓ₀))
        ≤ Real.exp (-(σ * ((2 ^ i * (2 ^ j * ℓ₀) : ℕ) : ℝ) * ((2 ^ j * ℓ₀ : ℕ) : ℝ))) :=
  SU_one_box n β (by decide) (by norm_num) (box_passes n hβ hβ2)

end Confine
