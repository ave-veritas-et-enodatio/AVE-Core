import Confine.Main
/- C1 tests. NOT compiled by C1 (no build was ready). What each should show is in the comment above it. -/
open MeasureTheory Finset
namespace Confine

/- 1. For n = 1 the lone share is nought, so SU_one_box is true but empty there. -/
example (β : ℝ) (a b c d : ℕ) :
    loneShare (haarSU 1) (wilson 1 β) 1 (phase 1) a b c d = 0 := by
  have h : ∀ k : ZMod 1, zp 1 (phase 1) k = 1 := fun k => by
    rw [Subsingleton.elim k 0, zp_zero]
  simp [loneShare, lone, h]

/- 2. one_box_confines accepts the trivial phase z = 1, and is empty there. -/
example (s : SU 3 → ℝ) (N : ℕ) [NeZero N] (a b c d : ℕ) :
    loneShare (haarSU 3) s N 1 a b c d = 0 := by
  have hN : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne N)
  have h : ∀ k : ZMod N, zp N (1 : SU 3) k = 1 := fun k => by simp [zp]
  simp [loneShare, lone, h, hN]

/- 3. A silly step makes the open statement FALSE. -/
theorem bad_step_false : ¬ GoodBoxOfFixedSize (fun β => |β| + 1) := by
  rintro ⟨l, b0, h⟩
  obtain ⟨L, -, hL, h1, -⟩ := h (max b0 (|l| + 1)) (le_max_left _ _)
  have h1' : (L : ℝ) * (|max b0 (|l| + 1)| + 1) ≤ l := h1
  have hL1 : (1 : ℝ) ≤ L := by exact_mod_cast hL
  have h2 : |l| + 1 ≤ |max b0 (|l| + 1)| := (le_max_right _ _).trans (le_abs_self _)
  have h3 := le_abs_self l
  have h4 : (0 : ℝ) ≤ |max b0 (|l| + 1)| + 1 := by positivity
  have h5 := mul_le_mul_of_nonneg_right hL1 h4
  linarith

/- 4. A silly step makes it TRUE as soon as every large β has some passing box, of any size. -/
theorem silly_step_true (b0 : ℝ)
    (h : ∀ β : ℝ, b0 ≤ β → ∃ L : ℕ, Even L ∧ 0 < L ∧
      boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100) :
    ∃ step : ℝ → ℝ, (∀ β, 0 < step β) ∧ GoodBoxOfFixedSize step := by
  classical
  choose! f h1 h2 h3 using h
  refine ⟨fun β => 1 / ((f β : ℝ) + 1), fun β => by positivity, 1, b0,
    fun β hβ => ⟨f β, h1 β hβ, h2 β hβ, ?_, h3 β hβ⟩⟩
  have h0 : (0 : ℝ) ≤ f β := Nat.cast_nonneg _
  show (f β : ℝ) * (1 / ((f β : ℝ) + 1)) ≤ 1
  rw [mul_one_div, div_le_one (by positivity)]
  linarith

/- 5. The repair: the same proof also bounds where the held range starts (R = 64 ℓ).
   If it compiles, color_held_if_good_box should be replaced by it. -/
theorem color_held_with_start {step : ℝ → ℝ} (hstep : ∀ β, 0 < step β)
    (h : GoodBoxOfFixedSize step) :
    ∃ κ β₀ R : ℝ, 0 < κ ∧ ∀ β : ℝ, β₀ ≤ β → ∃ l₀ : ℕ, 0 < l₀ ∧ (l₀ : ℝ) * step β ≤ R ∧
      ∀ i j : ℕ,
      loneShare (haarSU 3) (wilson 3 β) 3 (phase 3) (2 ^ i * (2 ^ j * l₀)) (2 ^ j * l₀)
          (2 ^ (j + 4) * (2 ^ j * l₀)) (2 ^ (j + 4) * (2 ^ j * l₀))
        ≤ Real.exp (-(κ * (((2 ^ i * (2 ^ j * l₀) : ℕ) : ℝ) * step β)
            * (((2 ^ j * l₀ : ℕ) : ℝ) * step β))) := by
  obtain ⟨ℓ, β₀, H⟩ := h
  have hℓ : 0 < ℓ := by
    obtain ⟨L, -, h2, h3, -⟩ := H β₀ le_rfl
    have : (0:ℝ) < L * step β₀ := mul_pos (Nat.cast_pos.mpr h2) (hstep β₀)
    linarith
  have hlog : 0 < Real.log 12 := Real.log_pos (by norm_num)
  refine ⟨Real.log 12 / (64 * ℓ) ^ 2, β₀, 64 * ℓ, by positivity, fun β hβ => ?_⟩
  obtain ⟨L, h1, h2, h3, h4⟩ := H β hβ
  refine ⟨64 * L, by positivity, by push_cast; nlinarith,
    fun i j => (SU3_explicit β h1 h2 h4 i j).trans ?_⟩
  apply Real.exp_le_exp.mpr
  have hp := physical_tension (hstep β) h2 h3
  rw [le_div_iff₀ (pow_pos (hstep β) 2)] at hp
  have hx : (0:ℝ) ≤ ((2 ^ i * (2 ^ j * (64 * L)) : ℕ) : ℝ) * ((2 ^ j * (64 * L) : ℕ) : ℝ) := by
    positivity
  have := mul_le_mul_of_nonneg_right hp hx
  nlinarith [this]

/- 6. The trivial ceiling 1 - 1/N against the claimed 1/(4N) at i = j = 0: the bound is not empty for N >= 2. -/
example : (1 : ℝ) / (4 * 3) < 1 - 1 / 3 := by norm_num

/- 7. A passing box for color with nothing left open: box_passes, not SU_strong_coupling, says this. -/
example : boxDefect (haarSU 3) (wilson 3 (1 / 250000)) 2 < 1 / 50 :=
  box_passes 3 (by norm_num) le_rfl

#print axioms bad_step_false
#print axioms silly_step_true
#print axioms color_held_with_start
end Confine
