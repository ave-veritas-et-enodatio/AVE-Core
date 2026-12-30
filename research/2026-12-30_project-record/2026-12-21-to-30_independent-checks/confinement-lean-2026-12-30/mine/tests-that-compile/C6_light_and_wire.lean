import Confine.OneBox
import Confine.Network
import Mathlib.MeasureTheory.Group.Circle

/- What this file should show if it compiles:
   1. the one-box theorem holds for light (one phase that takes any angle), word for word, for every N;
   2. the "live wire" theorem holds for an ordinary real-valued current, so it does not say that a flow cannot be shared. -/

open MeasureTheory Finset Confine

noncomputable def lightS (β : ℝ) (g : Circle) : ℝ := -(β / 2) * (1 - (g : ℂ).re)

example (μG : Measure Circle) [IsProbabilityMeasure μG] [μG.IsMulLeftInvariant] [μG.IsInvInvariant]
    [SecondCountableTopology Circle] (β : ℝ) (N : ℕ) [NeZero N] {z : Circle} (hN : z ^ N = 1)
    {L : ℕ} (hL : Even L) (hL0 : 0 < L) (hbox : boxDefect μG (lightS β) L < 1 / 50) :
    ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ ∀ i j : ℕ,
      loneShare μG (lightS β) N z (2 ^ i * (2 ^ j * ℓ₀)) (2 ^ j * ℓ₀)
          (2 ^ (j + 4) * (2 ^ j * ℓ₀)) (2 ^ (j + 4) * (2 ^ j * ℓ₀))
        ≤ Real.exp (-(σ * ((2 ^ i * (2 ^ j * ℓ₀) : ℕ) : ℝ) * ((2 ^ j * ℓ₀ : ℕ) : ℝ))) :=
  one_box_confines μG (by unfold lightS; fun_prop)
    (by intro g h; rw [mul_comm h g, mul_inv_cancel_right])
    (by intro g; unfold lightS; simp [Circle.coe_inv_eq_conj]) N (fun g => mul_comm _ _) hN hL hL0 hbox

example {V D : Type*} [Fintype V] [Fintype D] [DecidableEq V] [DecidableEq D]
    (e : D → V ≃ V) (f : D → V → ℝ) (J : V → ℝ) [DecidablePred fun l : D × V => f l.1 l.2 ≠ 0]
    (hK : ∀ q, ∑ i, (f i (e i q) - f i q) = J q) {A : V} (hA : J A ≠ 0) (ht : V → ℕ)
    (h0 : ht A = 0) (hh : ∀ (d : D × Bool) (p : V), ht (stp e d p) ≤ ht p + 1) {R : ℕ}
    (hR : ∀ q, q ≠ A → J q ≠ 0 → R ≤ ht q) :
    R ≤ (Finset.univ.filter fun l : D × V => f l.1 l.2 ≠ 0).card :=
  lone_phase_needs_wire e f J hK hA ht h0 hh hR
