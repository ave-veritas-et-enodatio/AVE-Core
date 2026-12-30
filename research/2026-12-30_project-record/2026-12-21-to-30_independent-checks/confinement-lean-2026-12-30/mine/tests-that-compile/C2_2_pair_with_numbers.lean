import Confine.Main
/- C2_2. The PAIR with numbers, which the page's second table row suggests but no theorem states.
Expected: compiles, perhaps after small repairs (written blind). Shows that a pair at R = 2^j * 32 L (16 box widths and doublings)
is bounded with sigma = log 12 / (64 L)^2, here for the real part of the reading. -/
open Confine
example (β : ℝ) {L : ℕ} (hL : Even L) (hL0 : 0 < L) (hbox : boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100) (i j : ℕ)
    (y y' w w' : Fin (2 ^ (j + 4) * (2 ^ j * (64 * L)))) :
    |pairMean (haarSU 3) (wilson 3 β) (fun g => (tr g).re) (fun g => (tr g).re) (2 * (2 ^ j * (32 * L)))
        (2 ^ i * (2 ^ j * (64 * L))) (2 ^ (j + 4) * (2 ^ j * (64 * L))) (2 ^ (j + 4) * (2 ^ j * (64 * L)))
        ⟨0, by positivity⟩ ⟨2 ^ j * (32 * L), by have : 0 < 2 ^ j * (32 * L) := by positivity
                                                 omega⟩ y y' w w'|
      ≤ 3 * 3 * 3 * √(Real.exp (-(Real.log 12 / ((64 * L : ℕ) : ℝ) ^ 2
          * ((2 ^ i * (2 ^ j * (64 * L)) : ℕ) : ℝ) * ((2 ^ j * (64 * L) : ℕ) : ℝ)))) := by
  have hre : Continuous fun g : SU 3 => (tr g).re := Complex.continuous_re.comp (tr_cont 3)
  have bre : ∀ g : SU 3, |(tr g).re| ≤ (3:ℝ) := fun g => by
    simpa using (Complex.abs_re_le_norm _).trans (tr_norm 3 g)
  have sre : ∀ u : SU 3, ∑ k : ZMod 3, (tr (zp 3 (phase 3) k * u)).re = 0 := by
    intro u; rw [← Complex.re_sum, tr_balanced 3 (by norm_num) u]; rfl
  refine (pair_le (μG := haarSU 3) (wilson_cont 3 β) (wilson_class 3 β) (wilson_inv 3 β) 3
    (phase_central 3) (phase_pow 3) hre hre bre bre sre (R := 2 ^ j * (32 * L)) (by positivity)
    (by positivity) _ _ y y' w w').trans ?_
  refine mul_le_mul_of_nonneg_left (Real.sqrt_le_sqrt ?_) (by norm_num)
  have e : 2 * (2 ^ j * (32 * L)) = 2 ^ j * (64 * L) := by ring
  rw [loneShare_swap (haarSU 3) 3 (phase_pow 3), e]
  exact SU3_explicit β hL hL0 hbox i j
