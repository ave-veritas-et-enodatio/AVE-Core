import Confine.Critical

/-!
# The one-box theorem with numbers, and the step to the fine grid

The same proof as `one_box_confines`, but with the tension and the length written out.  With the
box size `L` and the grid step `a` this gives a lower bound on the tension in physical units, which
is what has to stay fixed when the grid is made fine.
-/

open MeasureTheory Finset

namespace Confine

/-- **One good box confines, with numbers.**  If `(50 D)^(2^m) ≤ 1/(4·3¹²·N²)` for the box defect
`D ≤ 1/50` of the box of size `L`, the tension `σ = log(4N) / (2^(m+1) L)²` works from the length
`2^(m+1) L` on. -/
theorem one_box_explicit {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
    [CompactSpace G] [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
    (μG : Measure G) [IsProbabilityMeasure μG] [μG.IsMulLeftInvariant]
    [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s) (hsc : IsClass s)
    (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G} (hz : ∀ g, z * g = g * z)
    (hN : z ^ N = 1) {L : ℕ} (hL : Even L) (hL0 : 0 < L) (hbox : boxDefect μG s L ≤ 1 / 50)
    (m : ℕ) (hm : (50 * boxDefect μG s L) ^ 2 ^ m ≤ 1 / (4 * 3 ^ 12 * N ^ 2)) (i j : ℕ) :
    loneShare μG s N z (2 ^ i * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ j * (2 * (2 ^ m * L)))
        (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L))))
      ≤ Real.exp (-(Real.log (4 * N) / ((2 * (2 ^ m * L) : ℕ) : ℝ) ^ 2
          * ((2 ^ i * (2 ^ j * (2 * (2 ^ m * L))) : ℕ) : ℝ)
          * ((2 ^ j * (2 * (2 ^ m * L)) : ℕ) : ℝ))) := by
  classical
  set F := boxes μG hs hsc hsi N hz hN with hF
  have hev : Ev L := by
    obtain ⟨m, rfl⟩ := hL
    exact ⟨m - 1, by omega⟩
  have hD : F.D L = boxDefect μG s L := by
    simp only [BoxFamily.D, BoxFamily.x, hF, boxes, boxDefect, zp_zero]
  have hN1 : (1:ℝ) ≤ N := BoxFamily.N_one_le
  have hD0 : 0 ≤ F.D L := F.D_nonneg hev
  have hS : F.Small (2 ^ m * L) ((50 * F.D L) ^ 2 ^ m) :=
    { ev := hev.pow m
      pos := by positivity
      le := by rw [hD]; exact hm
      dec := by
        intro j
        have h1 := F.D_pow hev (by rw [hD]; exact hbox) (j + m)
        have h2 : 0 ≤ F.D (2 ^ (j + m) * L) := F.D_nonneg (hev.pow _)
        rw [← mul_assoc, ← pow_add, ← pow_mul, ← pow_add, add_comm m j]
        linarith }
  have hlam : 0 < 2 * (2 ^ m * L) := by positivity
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

/-- **Color with numbers.**  `SU(3)`, Wilson's action, any coupling `β`: if one box of even size `L`
has test number at most `1/100`, then the share of one lone line of flux round the closed box falls with
at least `log 12 / (64 L)²` per unit of length and time, at the length `64 L` and all its doublings.  The
same number for a pair at every distance is `SU3_pair_explicit`. -/
theorem SU3_explicit (β : ℝ) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (hbox : boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100) (i j : ℕ) :
    loneShare (haarSU 3) (wilson 3 β) 3 (phase 3) (2 ^ i * (2 ^ j * (64 * L))) (2 ^ j * (64 * L))
        (2 ^ (j + 4) * (2 ^ j * (64 * L))) (2 ^ (j + 4) * (2 ^ j * (64 * L)))
      ≤ Real.exp (-(Real.log 12 / ((64 * L : ℕ) : ℝ) ^ 2
          * ((2 ^ i * (2 ^ j * (64 * L)) : ℕ) : ℝ) * ((2 ^ j * (64 * L) : ℕ) : ℝ))) := by
  have h0 : 0 ≤ boxDefect (haarSU 3) (wilson 3 β) L :=
    (boxDefect_pow (haarSU 3) (wilson_cont 3 β) (wilson_class 3 β) (wilson_inv 3 β) hL hL0
      (by linarith) 0).1
  have hm : (50 * boxDefect (haarSU 3) (wilson 3 β) L) ^ 2 ^ 5
      ≤ 1 / (4 * 3 ^ 12 * ((3 : ℕ) : ℝ) ^ 2) := by
    calc (50 * boxDefect (haarSU 3) (wilson 3 β) L) ^ 2 ^ 5 ≤ (1 / 2 : ℝ) ^ 2 ^ 5 :=
          pow_le_pow_left₀ (by positivity) (by linarith) _
      _ ≤ _ := by norm_num
  have key := one_box_explicit (haarSU 3) (wilson_cont 3 β) (wilson_class 3 β) (wilson_inv 3 β) 3
    (phase_central 3) (phase_pow 3) hL hL0 (by linarith) 5 hm i j
  have e : 2 * (2 ^ 5 * L) = 64 * L := by ring
  rw [e] at key
  have e2 : (4 * ((3 : ℕ) : ℝ)) = 12 := by norm_num
  rw [e2] at key
  exact key

/-- **What the fine grid needs.**  Let the grid step be `a` meters.  If the box that passes has a
size `L a` of at most `ℓ` meters, the tension of `SU3_explicit` in physical units is at least
`log 12 / (64 ℓ)²`, however fine the grid is. -/
theorem physical_tension {a ℓ : ℝ} (ha : 0 < a) {L : ℕ} (hL0 : 0 < L) (h : L * a ≤ ℓ) :
    Real.log 12 / (64 * ℓ) ^ 2 ≤ Real.log 12 / ((64 * L : ℕ) : ℝ) ^ 2 / a ^ 2 := by
  have hL : (0:ℝ) < L := Nat.cast_pos.mpr hL0
  have hlog : 0 ≤ Real.log 12 := Real.log_nonneg (by norm_num)
  rw [div_div]
  push_cast
  refine div_le_div_of_nonneg_left hlog (by positivity) ?_
  rw [← mul_pow]
  refine pow_le_pow_left₀ (by positivity) ?_ 2
  nlinarith

/-- **The open statement.**  `step β` is the length of one grid step in meters at coupling `β`.
Is there one size `ℓ` in meters such that at every fine enough grid (every large `β`) a box no larger
than `ℓ` has a test number of at most `1/100`?  This is a definition, not a theorem.  Here `step` is any
function, and with a silly one the statement is false or trivial; `twoLoopStep` in `Refinement.lean` is
the textbook step for three-phase color. -/
def GoodBoxOfFixedSize (step : ℝ → ℝ) : Prop :=
  ∃ ℓ β₀ : ℝ, ∀ β : ℝ, β₀ ≤ β → ∃ L : ℕ, Even L ∧ 0 < L ∧ L * step β ≤ ℓ ∧
    boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100

/-- **If the open statement holds, color is held on every fine grid with one and the same tension.**
There is a tension `κ > 0` in physical units such that at every large `β` a lone color phase of
length `ℓ'` (in grid steps, `ℓ' = 2^j · 64 L`) costs at least `κ` per meter. -/
theorem color_held_if_good_box {step : ℝ → ℝ} (hstep : ∀ β, 0 < step β)
    (h : GoodBoxOfFixedSize step) :
    ∃ κ β₀ : ℝ, 0 < κ ∧ ∀ β : ℝ, β₀ ≤ β → ∃ l₀ : ℕ, 0 < l₀ ∧ ∀ i j : ℕ,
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
  refine ⟨Real.log 12 / (64 * ℓ) ^ 2, β₀, by positivity, fun β hβ => ?_⟩
  obtain ⟨L, h1, h2, h3, h4⟩ := H β hβ
  refine ⟨64 * L, by positivity, fun i j => (SU3_explicit β h1 h2 h4 i j).trans ?_⟩
  apply Real.exp_le_exp.mpr
  have hp := physical_tension (hstep β) h2 h3
  rw [le_div_iff₀ (pow_pos (hstep β) 2)] at hp
  have hx : (0:ℝ) ≤ ((2 ^ i * (2 ^ j * (64 * L)) : ℕ) : ℝ) * ((2 ^ j * (64 * L) : ℕ) : ℝ) := by
    positivity
  have := mul_le_mul_of_nonneg_right hp hx
  nlinarith [this]

end Confine
