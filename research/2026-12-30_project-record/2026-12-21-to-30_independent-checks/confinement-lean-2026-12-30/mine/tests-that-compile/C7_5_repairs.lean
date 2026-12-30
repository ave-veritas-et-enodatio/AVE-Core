/- C7 test 5. SHOULD SHOW: compiles. Two sentences of the page go further than the Lean text;
   these are the missing lines. If they compile, the author can take them over. -/
import Confine.Main
open MeasureTheory Finset Confine

/-- `color_held_if_good_box` WITH the starting distance bounded in meters.
    The author's version says "there is l0 > 0" and gives no bound on l0 * step. -/
theorem t_held_from_fixed_distance {step : ℝ → ℝ} (hstep : ∀ β, 0 < step β)
    (h : GoodBoxOfFixedSize step) :
    ∃ κ β₀ r₀ : ℝ, 0 < κ ∧ ∀ β : ℝ, β₀ ≤ β → ∃ l₀ : ℕ, 0 < l₀ ∧ (l₀ : ℝ) * step β ≤ r₀ ∧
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

theorem t_pairCorr_le (n : ℕ) [NeZero n] (hn : 2 ≤ n) (β : ℝ) {R b : ℕ} (hR : 0 < R)
    (hb : 0 < b) (c d : ℕ) (y y' : Fin c) (w w' : Fin d) :
    ‖pairCorr n β (2 * R) b c d ⟨0, by omega⟩ ⟨R, by omega⟩ y y' w w'‖
      ≤ 12 * (n:ℝ) ^ 2 * √(loneShare (haarSU n) (wilson n β) n (phase n) (2 * R) b c d) := by
  have hre : Continuous fun g : SU n => (tr g).re := Complex.continuous_re.comp (tr_cont n)
  have him : Continuous fun g : SU n => (tr g).im := Complex.continuous_im.comp (tr_cont n)
  have bre : ∀ g : SU n, |(tr g).re| ≤ n := fun g => (Complex.abs_re_le_norm _).trans (tr_norm n g)
  have bim : ∀ g : SU n, |(tr g).im| ≤ n := fun g => (Complex.abs_im_le_norm _).trans (tr_norm n g)
  have sre : ∀ u : SU n, ∑ k : ZMod n, (tr (zp n (phase n) k * u)).re = 0 := by
    intro u; rw [← Complex.re_sum, tr_balanced n hn u]; rfl
  have sim : ∀ u : SU n, ∑ k : ZMod n, (tr (zp n (phase n) k * u)).im = 0 := by
    intro u; rw [← Complex.im_sum, tr_balanced n hn u]; rfl
  have H : ∀ {g h : SU n → ℝ}, Continuous g → Continuous h → (∀ x, |g x| ≤ n) →
      (∀ x, |h x| ≤ n) → (∀ u, ∑ k : ZMod n, h (zp n (phase n) k * u) = 0) →
      |pairMean (haarSU n) (wilson n β) g h (2 * R) b c d ⟨0, by omega⟩ ⟨R, by omega⟩ y y' w w'|
        ≤ 3 * n * n * √(loneShare (haarSU n) (wilson n β) n (phase n) (2 * R) b c d) :=
    fun hg hh bg bh sh => pair_le (wilson_cont n β) (wilson_class n β) (wilson_inv n β) n
      (phase_central n) (phase_pow n) hg hh bg bh sh hR hb c d y y' w w'
  have h1 := H hre hre bre bre sre
  have h2 := H him him bim bim sim
  have h3 := H him hre bim bre sre
  have h4 := H hre him bre bim sim
  rw [pairCorr_eq]
  refine (norm_add_le _ _).trans ?_
  rw [norm_mul, Complex.norm_I, mul_one, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs,
    Real.norm_eq_abs]
  refine (add_le_add (abs_add_le _ _) (abs_sub _ _)).trans ?_
  nlinarith [h1, h2, h3, h4]

/-- "The same with numbers" for the PAIR. `SU3_explicit` itself speaks of the twist share only. -/
theorem t_SU3_pair_explicit (β : ℝ) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (hbox : boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100) (i j : ℕ)
    (y y' w w' : Fin (2 ^ (j + 1 + 4) * (2 ^ (j + 1) * (64 * L)))) :
    ‖pairCorr 3 β (2 * (2 ^ j * (64 * L))) (2 ^ i * (2 ^ (j + 1) * (64 * L))) _ _
        ⟨0, by positivity⟩
        ⟨2 ^ j * (64 * L), by have : 0 < 2 ^ j * (64 * L) := by positivity
                              omega⟩ y y' w w'‖
      ≤ 108 * Real.exp (-(Real.log 12 / ((64 * L : ℕ) : ℝ) ^ 2
          * ((2 ^ j * (64 * L) : ℕ) : ℝ) * ((2 ^ i * (2 ^ (j + 1) * (64 * L)) : ℕ) : ℝ))) := by
  have h := t_pairCorr_le 3 (by norm_num) β (R := 2 ^ j * (64 * L))
    (b := 2 ^ i * (2 ^ (j + 1) * (64 * L))) (by positivity) (by positivity) _ _ y y' w w'
  refine h.trans ?_
  have k := SU3_explicit β hL hL0 hbox i (j + 1)
  have e : 2 * (2 ^ j * (64 * L)) = 2 ^ (j + 1) * (64 * L) := by ring
  rw [loneShare_swap (haarSU 3) 3 (phase_pow 3), e]
  have k2 := Real.sqrt_le_sqrt k
  rw [← Real.exp_half] at k2
  have e2 : -(Real.log 12 / ((64 * L : ℕ) : ℝ) ^ 2
        * ((2 ^ i * (2 ^ (j + 1) * (64 * L)) : ℕ) : ℝ) * ((2 ^ (j + 1) * (64 * L) : ℕ) : ℝ)) / 2
      = -(Real.log 12 / ((64 * L : ℕ) : ℝ) ^ 2
          * ((2 ^ j * (64 * L) : ℕ) : ℝ) * ((2 ^ i * (2 ^ (j + 1) * (64 * L)) : ℕ) : ℝ)) := by
    push_cast; ring
  rw [e2] at k2
  have e3 : (12 * ((3 : ℕ) : ℝ) ^ 2) = 108 := by norm_num
  rw [e3]
  exact mul_le_mul_of_nonneg_left k2 (by norm_num)
