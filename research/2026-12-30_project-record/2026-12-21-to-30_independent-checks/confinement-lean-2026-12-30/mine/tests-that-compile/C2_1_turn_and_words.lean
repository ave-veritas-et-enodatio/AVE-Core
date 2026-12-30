import Confine.Main
/- C2_1. Expected: all compile. Not run by C2 (no Mathlib build yet); only the first was checked in core Lean with a hand-made group class. -/
open Confine
/-- One loop, first link turned on the LEFT by ANY v: the loop turns by v for every field. v need not commute with anything.
So the doc comment of `uniform_turn_is_central` ("multiply the four links by fixed elements ... then w commutes") is wrong for left turns. -/
example {G : Type*} [Group G] (v u₁ u₂ u₃ u₄ : G) :
    (v * u₁) * u₂ * u₃⁻¹ * u₄⁻¹ = v * (u₁ * u₂ * u₃⁻¹ * u₄⁻¹) := by group
/-- The three averaged turns of the UNIT loop read zero on average, though the loop itself reads 3: "mean reading zero" is not "balanced". -/
example : ∑ k : ZMod 3, tr (zp 3 (phase 3) k * (1 : SU 3)) = 0 := tr_balanced 3 (by norm_num) 1
example : tr (1 : SU 3) = 3 := by simp [tr]
/-- `lone_phase_needs_wire` holds word for word for ordinary real currents, so it isn't special to a count of three. -/
example {V D : Type*} [Fintype V] [Fintype D] [DecidableEq V] [DecidableEq D]
    (e : D → V ≃ V) (f : D → V → ℝ) (J : V → ℝ) [DecidablePred fun l : D × V => f l.1 l.2 ≠ 0]
    (hK : ∀ q, ∑ i, (f i (e i q) - f i q) = J q) {A : V} (hA : J A ≠ 0) (ht : V → ℕ) (h0 : ht A = 0)
    (hh : ∀ (d : D × Bool) (p : V), ht (stp e d p) ≤ ht p + 1) {R : ℕ}
    (hR : ∀ q, q ≠ A → J q ≠ 0 → R ≤ ht q) :
    R ≤ (Finset.univ.filter fun l : D × V => f l.1 l.2 ≠ 0).card :=
  lone_phase_needs_wire e f J hK hA ht h0 hh hR
/-- `linear_circuit_spreads` with a = 1: no net and no choice of current is in it, only the sum. -/
example (R : ℕ) : ∑ _l : Fin R, ∑ _k : Fin 1, ((1:ℝ) / (1:ℕ)) ^ 2 = R / (1:ℕ) := linear_circuit_spreads R 1 one_pos
