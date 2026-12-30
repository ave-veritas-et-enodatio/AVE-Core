import Confine.Area
import Confine.Facts

/-!
# One good box confines the lone phase

The main theorem for a general compact gauge group with a central element of order dividing `N`.
-/

open MeasureTheory Finset

namespace Confine

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]

/-- The boxes of a Wilson theory satisfy everything the scale-by-scale argument needs. -/
noncomputable def boxes (μG : Measure G) [IsProbabilityMeasure μG] [μG.IsMulLeftInvariant]
    [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s) (hsc : IsClass s)
    (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G} (hz : ∀ g, z * g = g * z)
    (hN : z ^ N = 1) : BoxFamily N where
  Z := fun k a b c d => torZ μG s (zp N z k) a b c d
  pos := fun k a b c d => torZ_pos hs _ a b c d
  swap01 := fun k a b c d => by rw [zp_neg N hN]; exact torZ_swap01 s _ a b c d
  swap23 := fun k a b c d => torZ_swap23 s _ a b c d
  swap12 := fun a b c d => by rw [zp_zero]; exact torZ_swap12 s a b c d
  twist_le := by
    rintro k a b c d ⟨m, rfl⟩
    rw [zp_zero]
    exact torZ_twist_le hs hsc hsi N hz hN m b c d k
  double_le := by
    rintro k a b c d ⟨m, rfl⟩
    exact torZ_double_le hs hsc hsi _ a b m d
  purity := by
    rintro k a b c d ⟨m, rfl⟩
    exact torZ_purity hs hsc hsi _ a b m d
  lone_nonneg := by
    rintro a b c d ⟨m, rfl⟩
    rw [zp_zero]
    exact (lone_doubling (μG := μG) hs hsc hsi N hz hN m b c d).1
  lone_dbl := by
    rintro a b c d ⟨m, rfl⟩
    rw [zp_zero]
    exact (lone_doubling (μG := μG) hs hsc hsi N hz hN m b c d).2
  bal_dbl := by
    rintro a b c d ⟨m, rfl⟩
    exact balanced_doubling (μG := μG) hs hsc hsi N hz hN m b c d

/-- The share of the lone-phase states in the box `a × b × c × d`: the part of the partition
function that is not carried by balanced states. -/
noncomputable def loneShare (μG : Measure G) (s : G → ℝ) (N : ℕ) [NeZero N] (z : G)
    (a b c d : ℕ) : ℝ := lone μG s N z a b c d / torZ μG s 1 a b c d

/-- The one-box test number `1 - Z(2L,2L,2L,2L) / Z(L,2L,2L,2L)²`.  It lies in `[0,1)` for even
`L > 0` and is small exactly when a single state dominates the box. -/
noncomputable def boxDefect (μG : Measure G) (s : G → ℝ) (L : ℕ) : ℝ :=
  1 - torZ μG s 1 (2 * L) (2 * L) (2 * L) (2 * L) / torZ μG s 1 L (2 * L) (2 * L) (2 * L) ^ 2

/-- **One good box confines the lone phase.**

`G` is a compact group, `s` the action of one plaquette (a continuous class function with
`s g⁻¹ = s g`), `z` a central element with `z ^ N = 1` (for `SU(3)`: `N = 3`, a shift by one phase).
If for one even size `L` the box test number is below `1/50`, then there are a tension `σ > 0` and
a length `ℓ₀ > 0` such that for every length `ℓ = 2^j ℓ₀` and every time `t = 2^i ℓ`, in a box of
that length and time and with cross-section `w × w`, `w = 2^(j+4) ℓ`, the lone-phase states have at
most the share `exp (- σ t ℓ)`: their energy grows at least like `σ ℓ`. -/
theorem one_box_confines (μG : Measure G) [IsProbabilityMeasure μG] [μG.IsMulLeftInvariant]
    [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s) (hsc : IsClass s)
    (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G} (hz : ∀ g, z * g = g * z)
    (hN : z ^ N = 1) {L : ℕ} (hL : Even L) (hL0 : 0 < L) (hbox : boxDefect μG s L < 1 / 50) :
    ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ ∀ i j : ℕ,
      loneShare μG s N z (2 ^ i * (2 ^ j * ℓ₀)) (2 ^ j * ℓ₀)
          (2 ^ (j + 4) * (2 ^ j * ℓ₀)) (2 ^ (j + 4) * (2 ^ j * ℓ₀))
        ≤ Real.exp (-(σ * ((2 ^ i * (2 ^ j * ℓ₀) : ℕ) : ℝ) * ((2 ^ j * ℓ₀ : ℕ) : ℝ))) := by
  classical
  set F := boxes μG hs hsc hsi N hz hN with hF
  have hev : Ev L := by
    obtain ⟨m, rfl⟩ := hL
    exact ⟨m - 1, by omega⟩
  have hD : F.D L = boxDefect μG s L := by
    simp only [BoxFamily.D, BoxFamily.x, hF, boxes, boxDefect, zp_zero]
  have hN1 : (1:ℝ) ≤ N := BoxFamily.N_one_le
  have hD0 : 0 ≤ F.D L := F.D_nonneg hev
  have hD1 : F.D L ≤ 1 / 50 := by rw [hD]; exact hbox.le
  set ρ := 50 * F.D L with hρ
  have hρ0 : 0 ≤ ρ := by positivity
  have hρ1 : ρ < 1 := by rw [hρ, hD]; linarith
  -- go to a scale where the defect is tiny
  obtain ⟨m, hm⟩ := exists_pow_lt_of_lt_one
    (show (0:ℝ) < 1 / (4 * 3 ^ 12 * N ^ 2) by positivity) hρ1
  have hsmall : ρ ^ 2 ^ m ≤ 1 / (4 * 3 ^ 12 * N ^ 2) :=
    (pow_le_pow_of_le_one hρ0 hρ1.le (Nat.lt_two_pow_self).le).trans hm.le
  have hS : F.Small (2 ^ m * L) (ρ ^ 2 ^ m) :=
    { ev := hev.pow m
      pos := by positivity
      le := hsmall
      dec := by
        intro j
        have h1 := F.D_pow hev hD1 (j + m)
        have h2 : 0 ≤ F.D (2 ^ (j + m) * L) := F.D_nonneg (hev.pow _)
        rw [← mul_assoc, ← pow_add, ← pow_mul, ← pow_add, add_comm m j]
        linarith }
  have hl : (0:ℝ) < Real.log (4 * N) := Real.log_pos (by linarith)
  have hlam : 0 < 2 * (2 ^ m * L) := by positivity
  refine ⟨Real.log (4 * N) / ((2 * (2 ^ m * L) : ℕ) : ℝ) ^ 2, by positivity,
    2 * (2 ^ m * L), hlam, fun i j => ?_⟩
  have key := hS.lone j i
  have e1 : 2 * (2 ^ j * (2 ^ m * L)) = 2 ^ j * (2 * (2 ^ m * L)) := by ring
  rw [e1] at key
  have hq : loneShare μG s N z (2 ^ i * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ j * (2 * (2 ^ m * L)))
      (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L))))
      = F.q (2 ^ i * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ j * (2 * (2 ^ m * L)))
      (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L)))) := by
    simp only [loneShare, lone, BoxFamily.q, hF, boxes, zp_zero]
  rw [hq]
  refine key.trans (le_of_eq ?_)
  have hθ : BoxFamily.θ N = Real.exp (-Real.log (4 * N)) := by
    rw [Real.exp_neg, Real.exp_log (by linarith)]; unfold BoxFamily.θ; rw [one_div]
  rw [hθ, ← Real.exp_natCast_mul]
  congr 1
  have hne : ((2 * (2 ^ m * L) : ℕ) : ℝ) ≠ 0 := by exact_mod_cast hlam.ne'
  have h4 : (4:ℝ) ^ j = 2 ^ j * 2 ^ j := by rw [← mul_pow]; norm_num
  push_cast at hne ⊢
  rw [h4]
  field_simp

end Confine
