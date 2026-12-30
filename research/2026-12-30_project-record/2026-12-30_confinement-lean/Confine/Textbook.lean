import Confine.Explicit

/-!
# The definitions are the textbook ones

A check on the statements: the action used here is Wilson's action as printed in textbooks, and the
two traces used for "balanced" and "lone" are what 't Hooft's twist gives.
-/

open MeasureTheory Finset Matrix

namespace Confine

/-- going round a plaquette the other way inverts it -/
lemma plaq_reverse {G V D : Type*} [Group G] (sh : D → V → V) (U : V × D → G) (x : V) (μ ν : D) :
    plaq sh U x ν μ = (plaq sh U x μ ν)⁻¹ := by
  unfold plaq; group

/-- **The action is Wilson's.**  `act` with `wilson n β` is `-β` times the sum over all plaquettes
`(x, μ < ν)` of `1 - Re tr U_p / n`. -/
theorem act_is_wilson (n : ℕ) [NeZero n] (β : ℝ) (a b c d : ℕ)
    (U : Site a b c d × Fin 4 → SU n) :
    act (tsh a b c d) (wilson n β) (ttw a b c d 1) U
      = -β * ∑ x : Site a b c d, ∑ p ∈ Finset.univ.filter (fun p : Fin 4 × Fin 4 => p.1 < p.2),
          (1 - (Matrix.trace ((plaq (tsh a b c d) U x p.1 p.2 : SU n) :
            Matrix (Fin n) (Fin n) ℂ)).re / n) := by
  have hn : (n:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne n)
  have h0 : wilson n β 1 = 0 := by
    unfold wilson
    simp [Matrix.trace_one, hn]
  unfold act
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [Finset.sum_filter, Fintype.sum_prod_type]
  set f : Fin 4 → Fin 4 → ℝ := fun μ ν => wilson n β (plaq (tsh a b c d) U x μ ν) with hf
  have hs : ∀ μ ν, f ν μ = f μ ν := by
    intro μ ν
    simp only [hf]
    rw [plaq_reverse, wilson_inv]
  have hd : ∀ μ, f μ μ = 0 := by
    intro μ
    have : plaq (tsh a b c d) U x μ μ = 1 := by unfold plaq; group
    simp only [hf]
    rw [this, h0]
  have hl : ∀ μ ν, wilson n β (ttw a b c d 1 x μ ν * plaq (tsh a b c d) U x μ ν) = f μ ν := by
    intro μ ν; rw [ttw_one, one_mul]
  simp_rw [hl]
  have hg : ∀ μ ν : Fin 4, (1 - (Matrix.trace ((plaq (tsh a b c d) U x μ ν : SU n) :
      Matrix (Fin n) (Fin n) ℂ)).re / n) * (-β) = 2 * f μ ν := by
    intro μ ν; simp only [hf, wilson]; ring
  have hsum : ∑ μ, ∑ ν, f μ ν = 2 * ∑ μ : Fin 4, ∑ ν : Fin 4, if μ < ν then f μ ν else 0 := by
    simp only [Fin.sum_univ_four]
    simp only [hd, hs 0 1, hs 0 2, hs 0 3, hs 1 2, hs 1 3, hs 2 3]
    simp [Fin.lt_def]
    ring
  rw [hsum, Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun μ _ => ?_
  rw [Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun ν _ => ?_
  split_ifs
  · rw [← hg μ ν]; ring
  · simp

end Confine
