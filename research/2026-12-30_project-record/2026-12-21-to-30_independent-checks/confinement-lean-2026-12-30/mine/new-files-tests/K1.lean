import Confine.EveryPair
import Confine.Strong
open MeasureTheory Finset
namespace Confine
/- the leak at 1/250000 is at most 4096/250000 -/
theorem K1_leak : boxDefect (haarSU 3) (wilson 3 (1/250000)) 2 ≤ 4096/250000 := by
  unfold boxDefect
  have hβ : (0:ℝ) ≤ 1/250000 := by norm_num
  have h1 := le_torZ 3 hβ 1 (2 * 2) (2 * 2) (2 * 2) (2 * 2)
  have h2 := torZ_le_one 3 hβ 1 2 (2 * 2) (2 * 2) (2 * 2)
  have h3 : 0 < torZ (haarSU 3) (wilson 3 (1/250000)) 1 2 (2 * 2) (2 * 2) (2 * 2) :=
    torZ_pos (wilson_cont 3 _) _ _ _ _ _
  set P := torZ (haarSU 3) (wilson 3 (1/250000)) 1 (2 * 2) (2 * 2) (2 * 2) (2 * 2)
  set Q := torZ (haarSU 3) (wilson 3 (1/250000)) 1 2 (2 * 2) (2 * 2) (2 * 2)
  have h4 : 1 - (1/250000:ℝ) * 4096 ≤ P := by
    refine le_trans ?_ h1
    have := Real.add_one_le_exp (-((1/250000:ℝ) * (((2 * 2 : ℕ) : ℝ) * ((2 * 2 : ℕ) : ℝ) * ((2 * 2 : ℕ) : ℝ)
      * ((2 * 2 : ℕ) : ℝ) * 16)))
    push_cast at this ⊢
    linarith
  have h5 : P ≤ P / Q ^ 2 := by
    rw [le_div_iff₀ (by positivity)]
    have hP : 0 < P := lt_of_lt_of_le (Real.exp_pos _) h1
    have : Q ^ 2 ≤ 1 := by nlinarith
    nlinarith
  linarith
/- numbers at 1/250000, with m = 7: first time side 512 steps -/
theorem K1_numbers (i j : ℕ) {ℓ w a R : ℕ} (hℓ : ℓ = 2 ^ j * (2 * (2 ^ 7 * 2)))
    (hw : w = 2 ^ (j + 4) * ℓ) (ha : a = 2 ^ (i + 2) * ℓ) (hR0 : 0 < R) (hR : 2 * R ≤ a)
    (h0 : 0 < a) (h1 : R < a) (y y' w₁ w₂ : Fin w) :
    ‖pairCorr 3 (1/250000) a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂‖
      ≤ 12 * ((3:ℕ):ℝ) ^ 2 *
        Real.exp (-(Real.log (4 * (3:ℕ)) / ((2 * (2 ^ 7 * 2) : ℕ) : ℝ) ^ 2 * R * ℓ)) := by
  have hl := K1_leak
  refine SU_pair_explicit 3 (by norm_num) _ (by decide) (by norm_num) (hl.trans (by norm_num)) 7 ?_
    i j hℓ hw ha hR0 hR h0 h1 y y' w₁ w₂
  have hD : 0 ≤ 50 * boxDefect (haarSU 3) (wilson 3 (1/250000)) 2 := by
    have := (boxDefect_pow (haarSU 3) (wilson_cont 3 (1/250000)) (wilson_class 3 _) (wilson_inv 3 _)
      (L := 2) (by decide) (by norm_num) (lt_of_le_of_lt hl (by norm_num)) 0).1
    linarith
  calc _ ≤ (50 * (4096/250000:ℝ)) ^ 2 ^ 7 := pow_le_pow_left₀ hD (by linarith) _
    _ ≤ _ := by norm_num
#print axioms K1_numbers
end Confine
