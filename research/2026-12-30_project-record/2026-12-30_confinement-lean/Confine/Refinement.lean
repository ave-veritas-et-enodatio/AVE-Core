import Confine.EveryPair
import Confine.Critical

/-!
# The step that is left, as a law about refining the grid once

A box that leaks at most 1 per cent leaks far less when its side is doubled at the same coupling.
The law asks how much of that gain survives when the coupling is raised at the same time, that is,
when the grid is made finer.  There are two forms of it, and they give different things.

* A fixed reach, however small, from zero coupling on: then color is held at every coupling
  (`color_at_every_coupling`).  This says nothing in meters.  For five or more phases simulations show a
  jump of this grid at one coupling, so there this form is false.
* A full halving of the grid step, from some fine grid on: then one tension and one mass gap in meters
  hold on all finer grids (`good_box_of_refinement`).  This needs a correction to the textbook step size
  that is large enough.

For the count of three alone the law is false.  For any group Lean proves it with a reach that
shrinks with the number of cells in the box.  For color a reach that does not shrink is open.
-/

open MeasureTheory Finset Filter

namespace Confine

set_option linter.unusedSectionVars false

/-- The size of one grid step at coupling `β`, in units of the one length that the smooth theory of
three-phase color has: the textbook two-loop formula of asymptotic freedom,
`(8 π² β / 33)^(51/121) · exp(-4 π² β / 33)`, `β = 6/g²`. -/
noncomputable def twoLoopStep (β : ℝ) : ℝ :=
  (8 * Real.pi ^ 2 * β / 33) ^ ((51:ℝ) / 121) * Real.exp (-(4 * Real.pi ^ 2 * β / 33))

lemma twoLoopStep_pos {β : ℝ} (hβ : 1 ≤ β) : 0 < twoLoopStep β := by
  unfold twoLoopStep
  have : 0 < β := by linarith
  positivity

/-- **What is left to show, and what follows from it.**  If a passing box of one fixed size exists on
every fine enough grid, then there are a tension `κ > 0` and a rate `μ > 0`, both in physical units
and the same for all fine grids, such that

* a lone phase and its return at any distance `R` have a correlation of at most
  `108 exp(-κ · distance · time)`, and
* in every box of side `2^(k+1) L` any two readings of the space links, each on one slice, lose touch at
  least as `exp(-μ · distance)`.

The box `L` that all this starts from is at most `ℓm` long, also one number for all fine grids: the
first time extent in the first part is `64 L`, the first box in the second part is `2 L`. -/
theorem all_if_good_box {step : ℝ → ℝ} (hstep : ∀ β, 1 ≤ β → 0 < step β)
    (h : GoodBoxOfFixedSize step) :
    ∃ κ μ ℓm β₀ : ℝ, 0 < κ ∧ 0 < μ ∧ 0 < ℓm ∧ ∀ β : ℝ, β₀ ≤ β → ∃ L : ℕ, 0 < L ∧
      L * step β ≤ ℓm ∧
      (∀ (i j ℓ w a R : ℕ), ℓ = 2 ^ j * (64 * L) → w = 2 ^ (j + 4) * ℓ → a = 2 ^ (i + 2) * ℓ →
        0 < R → 2 * R ≤ a → ∀ (h0 : 0 < a) (h1 : R < a) (y y' w₁ w₂ : Fin w),
          ‖pairCorr 3 β a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂‖
            ≤ 108 * Real.exp (-(κ * (R * step β) * (ℓ * step β)))) ∧
      (∀ (k M : ℕ) (_ : M = 2 ^ (k + 1) * L) (t : ℕ) (_ : 0 < t) (_ : 2 * t ≤ M)
        (h0 : 0 < M) (h1 : t < M)
        {F H : ((Fin M × Fin M × Fin M) × Fin 3 → SU 3) → ℝ}, Continuous F → Continuous H →
        ∀ {MF MH : ℝ}, (∀ x, |F x| ≤ MF) → (∀ x, |H x| ≤ MH) →
        |boxMean (haarSU 3) (wilson 3 β) M M M M
              (fun U => F (slice U ⟨0, h0⟩) * H (slice U ⟨t, h1⟩))
            - boxMean (haarSU 3) (wilson 3 β) M M M M (fun U => F (slice U ⟨0, h0⟩))
              * boxMean (haarSU 3) (wilson 3 β) M M M M (fun U => H (slice U ⟨t, h1⟩))|
          ≤ 4 * MF * MH * Real.exp (-(μ * (t * step β)))) := by
  obtain ⟨ℓm, β₀, H⟩ := h
  have hm0 : 0 < ℓm := by
    obtain ⟨L, -, h2, h3, -⟩ := H (max β₀ 1) (le_max_left _ _)
    have : (0:ℝ) < L * step (max β₀ 1) :=
      mul_pos (Nat.cast_pos.mpr h2) (hstep _ (le_max_right _ _))
    linarith
  have hlog : 0 < Real.log 12 := Real.log_pos (by norm_num)
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  refine ⟨Real.log 12 / (64 * ℓm) ^ 2, Real.log 2 / ℓm, ℓm, max β₀ 1, by positivity, by positivity,
    hm0, fun β hβ => ?_⟩
  obtain ⟨L, h1, h2, h3, h4⟩ := H β ((le_max_left _ _).trans hβ)
  have hs := hstep β ((le_max_right _ _).trans hβ)
  have hL' : (0:ℝ) < L := Nat.cast_pos.mpr h2
  refine ⟨L, h2, h3, ?_, ?_⟩
  · intro i j ℓ w a R hℓ hw ha hR0 hR k0 k1 y y' w₁ w₂
    refine (SU3_pair_explicit β h1 h2 h4 i j hℓ hw ha hR0 hR k0 k1 y y' w₁ w₂).trans ?_
    refine mul_le_mul_of_nonneg_left ?_ (by norm_num)
    apply Real.exp_le_exp.mpr
    have hp := physical_tension hs h2 h3
    rw [le_div_iff₀ (pow_pos hs 2)] at hp
    have hx : (0:ℝ) ≤ (R:ℝ) * ℓ := by positivity
    have := mul_le_mul_of_nonneg_right hp hx
    nlinarith [this]
  · intro k M hM t ht0 ht k0 k1 F H' hF hH MF MH hMF hMH
    have hMF0 : 0 ≤ MF := (abs_nonneg _).trans (hMF 1)
    have hMH0 : 0 ≤ MH := (abs_nonneg _).trans (hMH 1)
    refine (SU3_gap_explicit β h1 h2 h4 hM ht0 ht k0 k1 hF hH hMF hMH).trans ?_
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    rw [Real.rpow_def_of_pos (by norm_num)]
    apply Real.exp_le_exp.mpr
    rw [show Real.log (1 / 2 : ℝ) = -Real.log 2 by rw [one_div, Real.log_inv]]
    have ht' : (0:ℝ) ≤ t := Nat.cast_nonneg t
    have : t * step β / ℓm ≤ t / L := by
      rw [div_le_div_iff₀ hm0 hL']
      nlinarith
    have h5 := mul_le_mul_of_nonneg_left this hlog2.le
    calc -Real.log 2 * (t / L) = -(Real.log 2 * (t / L)) := by ring
      _ ≤ -(Real.log 2 * (t * step β / ℓm)) := by linarith
      _ = -(Real.log 2 / ℓm * (t * step β)) := by ring

/-- The same with the textbook step size: nothing in the hypothesis is left to choose. -/
theorem all_if_good_box_two_loop (h : GoodBoxOfFixedSize twoLoopStep) :
    ∃ κ μ ℓm β₀ : ℝ, 0 < κ ∧ 0 < μ ∧ 0 < ℓm ∧ ∀ β : ℝ, β₀ ≤ β → ∃ L : ℕ, 0 < L ∧
      L * twoLoopStep β ≤ ℓm ∧
      (∀ (i j ℓ w a R : ℕ), ℓ = 2 ^ j * (64 * L) → w = 2 ^ (j + 4) * ℓ → a = 2 ^ (i + 2) * ℓ →
        0 < R → 2 * R ≤ a → ∀ (h0 : 0 < a) (h1 : R < a) (y y' w₁ w₂ : Fin w),
          ‖pairCorr 3 β a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂‖
            ≤ 108 * Real.exp (-(κ * (R * twoLoopStep β) * (ℓ * twoLoopStep β)))) ∧
      (∀ (k M : ℕ) (_ : M = 2 ^ (k + 1) * L) (t : ℕ) (_ : 0 < t) (_ : 2 * t ≤ M)
        (h0 : 0 < M) (h1 : t < M)
        {F H : ((Fin M × Fin M × Fin M) × Fin 3 → SU 3) → ℝ}, Continuous F → Continuous H →
        ∀ {MF MH : ℝ}, (∀ x, |F x| ≤ MF) → (∀ x, |H x| ≤ MH) →
        |boxMean (haarSU 3) (wilson 3 β) M M M M
              (fun U => F (slice U ⟨0, h0⟩) * H (slice U ⟨t, h1⟩))
            - boxMean (haarSU 3) (wilson 3 β) M M M M (fun U => F (slice U ⟨0, h0⟩))
              * boxMean (haarSU 3) (wilson 3 β) M M M M (fun U => H (slice U ⟨t, h1⟩))|
          ≤ 4 * MF * MH * Real.exp (-(μ * (t * twoLoopStep β)))) :=
  all_if_good_box (fun _ hβ => twoLoopStep_pos hβ) h

section Law

variable {G : Type*} [Group G] [TopologicalSpace G] [MeasurableSpace G]

/-- **The refinement law** for a family `s β` of plaquette actions.  `reach β` is the coupling up to
which one refinement goes.  A box that leaks at most 1 per cent still does so, with twice as many
steps along each side, at every coupling between `β` and `reach β`. -/
def RefinementLaw (μG : Measure G) (s : ℝ → G → ℝ) (reach : ℝ → ℝ) : Prop :=
  ∀ β : ℝ, 0 ≤ β → ∀ L : ℕ, Even L → 0 < L → boxDefect μG (s β) L ≤ 1 / 100 →
    ∀ β' : ℝ, β ≤ β' → β' ≤ reach β → boxDefect μG (s β') (2 * L) ≤ 1 / 100

/-- a chain of refinements reaches every coupling: `n` refinements, a box `2^n` times larger -/
theorem refine_chain {μG : Measure G} {s : ℝ → G → ℝ} {reach : ℝ → ℝ}
    (law : RefinementLaw μG s reach) {β₀ : ℝ} (h0 : 0 ≤ β₀) {L₀ : ℕ} (hL : Even L₀) (hL0 : 0 < L₀)
    (hbox : boxDefect μG (s β₀) L₀ ≤ 1 / 100) {b : ℕ → ℝ} (hb0 : b 0 = β₀)
    (hmono : ∀ n, b n ≤ b (n + 1)) (hreach : ∀ n, b (n + 1) ≤ reach (b n)) (n : ℕ) :
    ∀ β' : ℝ, b n ≤ β' → β' ≤ b (n + 1) →
      boxDefect μG (s β') (2 ^ (n + 1) * L₀) ≤ 1 / 100 := by
  have hpos : ∀ n, 0 ≤ b n := by
    intro n
    induction n with
    | zero => rw [hb0]; exact h0
    | succ n ih => exact ih.trans (hmono n)
  have hgrid : ∀ n, boxDefect μG (s (b n)) (2 ^ n * L₀) ≤ 1 / 100 := by
    intro n
    induction n with
    | zero => rw [hb0]; simpa using hbox
    | succ n ih =>
      have := law (b n) (hpos n) (2 ^ n * L₀) (hL.mul_left _) (by positivity) ih (b (n + 1))
        (hmono n) (hreach n)
      rwa [show 2 * (2 ^ n * L₀) = 2 ^ (n + 1) * L₀ by ring] at this
  intro β' h1 h2
  have := law (b n) (hpos n) (2 ^ n * L₀) (hL.mul_left _) (by positivity) (hgrid n) β' h1
    (h2.trans (hreach n))
  rwa [show 2 * (2 ^ n * L₀) = 2 ^ (n + 1) * L₀ by ring] at this

/-- **Any fixed reach is enough for every coupling.**  If the law holds with a reach of some fixed
amount `Δ > 0` (however small), then at every coupling some box leaks at most 1 per cent. -/
theorem good_box_at_every_coupling {μG : Measure G} {s : ℝ → G → ℝ} {Δ : ℝ} (hΔ : 0 < Δ)
    (h00 : ∀ L, boxDefect μG (s 0) L ≤ 1 / 100)
    (law : RefinementLaw μG s fun β => β + Δ) :
    ∀ β : ℝ, 0 ≤ β → ∃ L : ℕ, Even L ∧ 0 < L ∧ boxDefect μG (s β) L ≤ 1 / 100 := by
  intro β hβ
  obtain ⟨n, hn1, hn2⟩ : ∃ n : ℕ, (n:ℝ) * Δ ≤ β ∧ β ≤ ((n + 1 : ℕ):ℝ) * Δ := by
    refine ⟨⌊β / Δ⌋₊, ?_, ?_⟩
    · rw [← le_div_iff₀ hΔ]; exact Nat.floor_le (by positivity)
    · rw [← div_le_iff₀ hΔ]; push_cast; exact (Nat.lt_floor_add_one _).le
  have := refine_chain law (β₀ := 0) le_rfl (L₀ := 2) (by decide) (by norm_num) (h00 2)
    (b := fun n => (n:ℝ) * Δ) (by simp) (fun n => by push_cast; nlinarith)
    (fun n => by push_cast; nlinarith) n β hn1 hn2
  exact ⟨2 ^ (n + 1) * 2, by simp, by positivity, this⟩

end Law

/-- **From one refinement to all fine grids, in meters.**  `step β` is the length of a grid step;
it falls to zero as `β` grows.  Suppose one box passes at `β₁`, and from `β₁` on every box that
passes still passes, with twice as many steps along each side, on every grid that is at most twice
as fine.  Then at every finer grid a box of at most twice the first box's length in meters passes. -/
theorem fixed_size_of_refinement {D : ℕ → ℝ → ℝ} {step : ℝ → ℝ} {β₁ : ℝ}
    (hpos : ∀ β, β₁ ≤ β → 0 < step β) (hcont : ContinuousOn step (Set.Ici β₁))
    (hanti : StrictAntiOn step (Set.Ici β₁)) (hlim : Tendsto step atTop (nhds 0))
    {L₁ : ℕ} (hL : Even L₁) (hL1 : 0 < L₁) (hbox : D L₁ β₁ ≤ 1 / 100)
    (law : ∀ β, β₁ ≤ β → ∀ L : ℕ, Even L → 0 < L → D L β ≤ 1 / 100 →
      ∀ β', β ≤ β' → step β ≤ 2 * step β' → D (2 * L) β' ≤ 1 / 100) :
    ∀ β, β₁ ≤ β → ∃ L : ℕ, Even L ∧ 0 < L ∧ L * step β ≤ 2 * (L₁ * step β₁) ∧
      D L β ≤ 1 / 100 := by
  -- a finer grid with exactly half the step exists
  have half : ∀ β, β₁ ≤ β → ∃ β', β ≤ β' ∧ step β' = step β / 2 := by
    intro β hβ
    have hp := hpos β hβ
    obtain ⟨T, hT⟩ := (eventually_atTop.mp (hlim.eventually (gt_mem_nhds (half_pos hp))))
    set t := max T β with ht
    have ht1 : step t < step β / 2 := hT t (le_max_left _ _)
    have hsub : Set.Icc β t ⊆ Set.Ici β₁ := fun x hx => hβ.trans hx.1
    have hivt := intermediate_value_Icc' (le_max_right T β) (hcont.mono hsub)
    obtain ⟨β', h1, h2⟩ := hivt ⟨ht1.le, by linarith⟩
    exact ⟨β', h1.1, h2⟩
  choose! nxt hn1 hn2 using half
  set b : ℕ → ℝ := fun n => nxt^[n] β₁ with hb
  have bs : ∀ n, b (n + 1) = nxt (b n) := fun n => by
    simp only [hb, Function.iterate_succ_apply']
  have b1 : ∀ n, β₁ ≤ b n := by
    intro n
    induction n with
    | zero => exact le_rfl
    | succ n ih => rw [bs]; exact ih.trans (hn1 _ ih)
  have bstep : ∀ n, step (b n) = step β₁ / 2 ^ n := by
    intro n
    induction n with
    | zero => simp [hb]
    | succ n ih => rw [bs, hn2 _ (b1 n), ih, pow_succ]; field_simp
  have bpass : ∀ n, D (2 ^ n * L₁) (b n) ≤ 1 / 100 := by
    intro n
    induction n with
    | zero => simpa [hb] using hbox
    | succ n ih =>
      have := law (b n) (b1 n) (2 ^ n * L₁) (hL.mul_left _) (by positivity) ih (b (n + 1))
        (by rw [bs]; exact hn1 _ (b1 n)) (by rw [bs, hn2 _ (b1 n)]; linarith)
      rwa [show 2 * (2 ^ n * L₁) = 2 ^ (n + 1) * L₁ by ring] at this
  intro β hβ
  -- the last `n` with `step β ≤ step (b n)`
  have hp1 := hpos β₁ le_rfl
  have hp := hpos β hβ
  obtain ⟨n, hn⟩ : ∃ n : ℕ, step β₁ / 2 ^ (n + 1) < step β ∧ step β ≤ step β₁ / 2 ^ n := by
    have hle : step β ≤ step β₁ := hanti.antitoneOn (Set.mem_Ici.mpr le_rfl) (Set.mem_Ici.mpr hβ) hβ
    have hex : ∃ n : ℕ, step β₁ / 2 ^ (n + 1) < step β := by
      obtain ⟨n, hn⟩ := exists_nat_gt (step β₁ / step β)
      refine ⟨n, ?_⟩
      rw [div_lt_iff₀ (by positivity)]
      have h2 : (n:ℝ) < 2 ^ (n + 1) := by
        have : n < 2 ^ (n + 1) := (Nat.lt_two_pow_self).trans (Nat.pow_lt_pow_right (by norm_num)
          (Nat.lt_succ_self n))
        exact_mod_cast this
      rw [div_lt_iff₀ hp] at hn
      nlinarith
    classical
    refine ⟨Nat.find hex, Nat.find_spec hex, ?_⟩
    rcases Nat.eq_zero_or_pos (Nat.find hex) with h0 | h0
    · rw [h0]; simpa using hle
    · have := Nat.find_min hex (m := Nat.find hex - 1) (by omega)
      rw [not_lt, Nat.sub_add_cancel h0] at this
      exact this
  have hbn : b n ≤ β := by
    by_contra hcon
    push Not at hcon
    have h1 : step (b n) < step β := hanti (Set.mem_Ici.mpr hβ) (Set.mem_Ici.mpr (b1 n)) hcon
    rw [bstep] at h1
    exact absurd hn.2 (not_le.mpr h1)
  refine ⟨2 ^ (n + 1) * L₁, hL.mul_left _, by positivity, ?_, ?_⟩
  · have : step β ≤ step β₁ / 2 ^ n := hn.2
    push_cast
    calc (2:ℝ) ^ (n + 1) * L₁ * step β ≤ 2 ^ (n + 1) * L₁ * (step β₁ / 2 ^ n) :=
          mul_le_mul_of_nonneg_left this (by positivity)
      _ = 2 * (L₁ * step β₁) := by rw [pow_succ]; field_simp
  · have := law (b n) (b1 n) (2 ^ n * L₁) (hL.mul_left _) (by positivity) (bpass n) β hbn
      (by rw [bstep]; have := hn.1; rw [pow_succ] at this
          have h3 : step β₁ / (2 ^ n * 2) = (step β₁ / 2 ^ n) / 2 := by field_simp
          rw [h3] at this; linarith)
    rwa [show 2 * (2 ^ n * L₁) = 2 ^ (n + 1) * L₁ by ring] at this

/-- the textbook step size with a correction factor `exp (c/β)`, which tends to one on fine grids -/
noncomputable def slackStep (c β : ℝ) : ℝ := twoLoopStep β * Real.exp (c / β)

lemma slackStep_pos (c : ℝ) {β : ℝ} (hβ : 1 ≤ β) : 0 < slackStep c β :=
  mul_pos (twoLoopStep_pos hβ) (Real.exp_pos _)

lemma twoLoop_le_slack {c β : ℝ} (hc : 0 ≤ c) (hβ : 1 ≤ β) : twoLoopStep β ≤ slackStep c β := by
  have : 1 ≤ Real.exp (c / β) := Real.one_le_exp (div_nonneg hc (by linarith))
  exact le_mul_of_one_le_right (twoLoopStep_pos hβ).le this

lemma k_gt_one : 1 < 4 * Real.pi ^ 2 / 33 := by
  have := Real.pi_gt_three
  rw [lt_div_iff₀ (by norm_num)]
  nlinarith

/-- the textbook step falls as the coupling number grows -/
lemma twoLoopStep_anti : StrictAntiOn twoLoopStep (Set.Ici 1) := by
  intro x hx y hy hxy
  have hx1 : (1:ℝ) ≤ x := hx
  have hx0 : 0 < x := by linarith
  have hy0 : 0 < y := by linarith
  have hk := k_gt_one
  have hpi : 0 < Real.pi ^ 2 := by positivity
  unfold twoLoopStep
  have e1 : (8 * Real.pi ^ 2 * y / 33) = (y / x) * (8 * Real.pi ^ 2 * x / 33) := by
    field_simp
  have hq : 1 ≤ y / x := (one_le_div hx0).mpr hxy.le
  have h1 : (y / x) ^ ((51:ℝ) / 121) ≤ y / x := by
    calc (y / x) ^ ((51:ℝ) / 121) ≤ (y / x) ^ (1:ℝ) :=
          Real.rpow_le_rpow_of_exponent_le hq (by norm_num)
      _ = y / x := Real.rpow_one _
  have h2 : y / x ≤ Real.exp (y - x) := by
    have h3 := Real.add_one_le_exp (y / x - 1)
    have h4 : y / x - 1 ≤ y - x := by
      rw [div_sub_one hx0.ne', div_le_iff₀ hx0]
      nlinarith
    linarith [Real.exp_le_exp.mpr h4]
  have h5 : Real.exp (y - x) * Real.exp (-(4 * Real.pi ^ 2 * y / 33))
      < Real.exp (-(4 * Real.pi ^ 2 * x / 33)) := by
    rw [← Real.exp_add]
    apply Real.exp_lt_exp.mpr
    have e : 4 * Real.pi ^ 2 * y / 33 - 4 * Real.pi ^ 2 * x / 33
        = 4 * Real.pi ^ 2 / 33 * (y - x) := by ring
    nlinarith
  rw [e1, Real.mul_rpow (by positivity) (by positivity)]
  have hA : 0 < (8 * Real.pi ^ 2 * x / 33) ^ ((51:ℝ) / 121) := by positivity
  calc (y / x) ^ ((51:ℝ) / 121) * (8 * Real.pi ^ 2 * x / 33) ^ ((51:ℝ) / 121)
        * Real.exp (-(4 * Real.pi ^ 2 * y / 33))
      ≤ Real.exp (y - x) * (8 * Real.pi ^ 2 * x / 33) ^ ((51:ℝ) / 121)
        * Real.exp (-(4 * Real.pi ^ 2 * y / 33)) := by
        have := h1.trans h2
        gcongr
    _ = (8 * Real.pi ^ 2 * x / 33) ^ ((51:ℝ) / 121)
        * (Real.exp (y - x) * Real.exp (-(4 * Real.pi ^ 2 * y / 33))) := by ring
    _ < _ := mul_lt_mul_of_pos_left h5 hA

lemma slackStep_anti {c : ℝ} (hc : 0 ≤ c) : StrictAntiOn (slackStep c) (Set.Ici 1) := by
  intro x hx y hy hxy
  have hx1 : (1:ℝ) ≤ x := hx
  have h1 := twoLoopStep_anti hx hy hxy
  have h2 : Real.exp (c / y) ≤ Real.exp (c / x) :=
    Real.exp_le_exp.mpr (div_le_div_of_nonneg_left hc (by linarith) hxy.le)
  unfold slackStep
  exact mul_lt_mul h1 h2 (Real.exp_pos _) (twoLoopStep_pos hx1).le

lemma twoLoopStep_cont : Continuous twoLoopStep := by
  unfold twoLoopStep
  refine Continuous.mul ?_ (by fun_prop)
  exact Continuous.rpow_const (by fun_prop) fun _ => Or.inr (by norm_num)

lemma slackStep_cont (c : ℝ) : ContinuousOn (slackStep c) (Set.Ici 1) := by
  unfold slackStep
  refine twoLoopStep_cont.continuousOn.mul (Real.continuous_exp.comp_continuousOn ?_)
  exact continuousOn_const.div continuousOn_id fun x hx => by
    have h1 : (1:ℝ) ≤ x := hx
    exact (lt_of_lt_of_le one_pos h1).ne'

lemma twoLoopStep_lim : Tendsto twoLoopStep atTop (nhds 0) := by
  have hk : 0 < 4 * Real.pi ^ 2 / 33 := by linarith [k_gt_one]
  have h := (tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero ((51:ℝ) / 121)
    (4 * Real.pi ^ 2 / 33) hk).const_mul ((8 * Real.pi ^ 2 / 33) ^ ((51:ℝ) / 121))
  rw [mul_zero] at h
  refine h.congr' ?_
  filter_upwards [eventually_ge_atTop (0:ℝ)] with β hβ
  unfold twoLoopStep
  rw [show 8 * Real.pi ^ 2 * β / 33 = 8 * Real.pi ^ 2 / 33 * β by ring,
    Real.mul_rpow (by positivity) hβ,
    show -(4 * Real.pi ^ 2 * β / 33) = -(4 * Real.pi ^ 2 / 33) * β by ring]
  ring

lemma slackStep_lim (c : ℝ) : Tendsto (slackStep c) atTop (nhds 0) := by
  have h1 : Tendsto (fun β : ℝ => c / β) atTop (nhds 0) := tendsto_const_nhds.div_atTop tendsto_id
  have h2 := twoLoopStep_lim.mul ((Real.continuous_exp.tendsto 0).comp h1)
  have e : slackStep c = fun β => twoLoopStep β * Real.exp (c / β) := rfl
  rw [e]
  simpa using h2

/-- **One passing box and one law are enough for every finer grid.**  Three-phase color, Wilson's
action, the textbook step size with a correction factor `exp (c/β)`.  Suppose a box passes at one
coupling `β₁ ≥ 1`, and from there on a box that passes still passes when its grid is made up to twice
as fine at the same or a larger size in meters.  Then the open statement `GoodBoxOfFixedSize` holds.

The theorem is true for every `c ≥ 0`, but its hypothesis is not.  The true step shrinks faster than the
two-loop formula, so with `c = 0` a box right at 1 per cent would get smaller in meters and leak more.
From the published scale fit and the three-loop term `c` has to be above 1.14 on the finest grids, about
13 near `β = 6` and about 29 near `β = 5.7`; `c = 35` covers all tested refinements from 5.69 on. -/
theorem good_box_of_refinement {c β₁ : ℝ} (hc : 0 ≤ c) (hβ₁ : 1 ≤ β₁) {L₁ : ℕ} (hL : Even L₁)
    (hL1 : 0 < L₁) (hbox : boxDefect (haarSU 3) (wilson 3 β₁) L₁ ≤ 1 / 100)
    (law : ∀ β, β₁ ≤ β → ∀ L : ℕ, Even L → 0 < L →
      boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100 → ∀ β', β ≤ β' →
        slackStep c β ≤ 2 * slackStep c β' →
        boxDefect (haarSU 3) (wilson 3 β') (2 * L) ≤ 1 / 100) :
    GoodBoxOfFixedSize twoLoopStep := by
  have hsub : Set.Ici β₁ ⊆ Set.Ici (1:ℝ) := Set.Ici_subset_Ici.mpr hβ₁
  have key := fixed_size_of_refinement (D := fun L β => boxDefect (haarSU 3) (wilson 3 β) L)
    (step := slackStep c) (β₁ := β₁) (fun β hβ => slackStep_pos c (hβ₁.trans hβ))
    ((slackStep_cont c).mono hsub) ((slackStep_anti hc).mono hsub) (slackStep_lim c) hL hL1 hbox law
  refine ⟨2 * (L₁ * slackStep c β₁), β₁, fun β hβ => ?_⟩
  obtain ⟨L, h1, h2, h3, h4⟩ := key β hβ
  refine ⟨L, h1, h2, le_trans ?_ h3, h4⟩
  exact mul_le_mul_of_nonneg_left (twoLoop_le_slack hc (hβ₁.trans hβ)) (Nat.cast_nonneg _)

/-- **The law can fail, and it does for the count of three alone.**  Whatever the fixed reach
`Δ > 0`, counting thirds without mixing breaks the refinement law: if it held, some box would pass at
the coupling 5, and there every box fails. -/
theorem count_of_three_breaks_the_law {Δ : ℝ} (hΔ : 0 < Δ) :
    ¬ RefinementLaw haarCount3 wilson3 (fun β => β + Δ) := by
  intro law
  have h0 : ∀ L, boxDefect haarCount3 (wilson3 0) L ≤ 1 / 100 := by
    intro L
    have e : wilson3 0 = fun g => 0 * wilson3 1 g := by funext g; unfold wilson3; ring
    rw [e, boxDefect_zero]; norm_num
  obtain ⟨L, h1, h2, h3⟩ := good_box_at_every_coupling hΔ h0 law 5 (by norm_num)
  have := (count_of_three_lets_go (β := 5) le_rfl).2 L h1 h2
  linarith

/-- **Color at every coupling.**  If the refinement law holds for `SU(n)` with some fixed reach
`Δ > 0`, however small, then at every coupling there are a tension `σ > 0` and a rate `m > 0`: static
phases are held at every distance, and any two readings of the space links, each on one slice, lose touch
in every box of side `2^(k+1) L`.

For `n ≥ 5` simulations show a jump of this grid at one coupling, where every large box leaks about one
half.  So for them the hypothesis is false, and the law can only be asked for above the jump. -/
theorem color_at_every_coupling (n : ℕ) [NeZero n] (hn : 2 ≤ n) {Δ : ℝ} (hΔ : 0 < Δ)
    (law : RefinementLaw (haarSU n) (wilson n) (fun β => β + Δ)) (β : ℝ) (hβ : 0 ≤ β) :
    ∃ L : ℕ, 0 < L ∧
    (∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ ∀ (i j ℓ w a R : ℕ), ℓ = 2 ^ j * ℓ₀ →
      w = 2 ^ (j + 4) * ℓ → a = 2 ^ (i + 2) * ℓ → 0 < R → 2 * R ≤ a →
      ∀ (h0 : 0 < a) (h1 : R < a) (y y' w₁ w₂ : Fin w),
        ‖pairCorr n β a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂‖
          ≤ 12 * (n:ℝ) ^ 2 * Real.exp (-(σ * R * ℓ))) ∧
    (∃ m : ℝ, 0 < m ∧ ∀ (k M : ℕ) (_ : M = 2 ^ (k + 1) * L) (t : ℕ) (_ : 0 < t) (_ : 2 * t ≤ M)
      (h0 : 0 < M) (h1 : t < M)
      {F H : ((Fin M × Fin M × Fin M) × Fin 3 → SU n) → ℝ}, Continuous F → Continuous H →
      ∀ {MF MH : ℝ}, (∀ x, |F x| ≤ MF) → (∀ x, |H x| ≤ MH) →
      |boxMean (haarSU n) (wilson n β) M M M M
            (fun U => F (slice U ⟨0, h0⟩) * H (slice U ⟨t, h1⟩))
          - boxMean (haarSU n) (wilson n β) M M M M (fun U => F (slice U ⟨0, h0⟩))
            * boxMean (haarSU n) (wilson n β) M M M M (fun U => H (slice U ⟨t, h1⟩))|
        ≤ 4 * MF * MH * Real.exp (-(m * t))) := by
  have h0 : ∀ L, boxDefect (haarSU n) (wilson n 0) L ≤ 1 / 100 := by
    intro L
    have e : wilson n 0 = fun g => 0 * wilson n 1 g := by funext g; unfold wilson; ring
    rw [e, boxDefect_zero]; norm_num
  obtain ⟨L, h1, h2, h3⟩ := good_box_at_every_coupling hΔ h0 law β hβ
  have h4 : boxDefect (haarSU n) (wilson n β) L < 1 / 50 := by linarith
  exact ⟨L, h2, SU_pair_everywhere n hn β h1 h2 h4, SU_gap_everywhere n β h1 h2 h4⟩

section Reach

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
  [CompactSpace G] [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  (μG : Measure G) [IsProbabilityMeasure μG]

/-- raising the coupling by `δ` changes a partition function by at most `exp (± δ B · 16 abcd)` -/
lemma torZ_reach {s : G → ℝ} (hs : Continuous s) {B : ℝ} (hB : ∀ g, |s g| ≤ B) {β β' : ℝ}
    (hββ : β ≤ β') (a b c d : ℕ) :
    torZ μG (fun g => β * s g) 1 a b c d * Real.exp (-((β' - β) * (B * (a * b * c * d * 16))))
        ≤ torZ μG (fun g => β' * s g) 1 a b c d ∧
      torZ μG (fun g => β' * s g) 1 a b c d
        ≤ torZ μG (fun g => β * s g) 1 a b c d
          * Real.exp ((β' - β) * (B * (a * b * c * d * 16))) := by
  set A : (Site a b c d × Fin 4 → G) → ℝ := fun U => act (tsh a b c d) s (ttw a b c d 1) U with hA
  have hAc : Continuous A := by
    simp only [hA]; unfold act plaq; fun_prop
  have hlin : ∀ (γ : ℝ) U, act (tsh a b c d) (fun g => γ * s g) (ttw a b c d 1) U = γ * A U := by
    intro γ U; simp only [hA, act, Finset.mul_sum]
  have hcard : ∑ _x : Site a b c d, ∑ _μ : Fin 4, ∑ _ν : Fin 4, B = B * (a * b * c * d * 16) := by
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_prod, Fintype.card_fin, nsmul_eq_mul]
    push_cast; ring
  have hup : ∀ U, A U ≤ B * (a * b * c * d * 16) := fun U => by
    rw [← hcard]
    exact Finset.sum_le_sum fun x _ => Finset.sum_le_sum fun μ _ => Finset.sum_le_sum fun ν _ =>
      (abs_le.mp (hB _)).2
  have hdn : ∀ U, -(B * (a * b * c * d * 16)) ≤ A U := fun U => by
    rw [← hcard]
    simp only [← Finset.sum_neg_distrib]
    exact Finset.sum_le_sum fun x _ => Finset.sum_le_sum fun μ _ => Finset.sum_le_sum fun ν _ =>
      (abs_le.mp (hB _)).1
  have hc : ∀ γ : ℝ, Continuous fun U => Real.exp (γ * A U) := fun γ => by fun_prop
  have hδ : 0 ≤ β' - β := by linarith
  unfold torZ partZ
  simp_rw [hlin]
  constructor
  · rw [← integral_mul_const]
    refine integral_mono ((integrable_of_cont (hc β)).mul_const _) (integrable_of_cont (hc β'))
      fun U => ?_
    simp only
    rw [← Real.exp_add]
    apply Real.exp_le_exp.mpr
    nlinarith [mul_le_mul_of_nonneg_left (hdn U) hδ]
  · rw [← integral_mul_const]
    refine integral_mono (integrable_of_cont (hc β')) ((integrable_of_cont (hc β)).mul_const _)
      fun U => ?_
    simp only
    rw [← Real.exp_add]
    apply Real.exp_le_exp.mpr
    nlinarith [mul_le_mul_of_nonneg_left (hup U) hδ]

/-- **What Lean proves of the law today.**  (From zero coupling this gets less far than `box_passes`.)  For any compact group: a box that leaks at most 1 per
cent passes again with twice as many steps along each side, as long as the coupling is raised by no
more than `1 / (1700000 B L⁴)`, `B` a bound on one plaquette's action.  This reach shrinks with the
number of cells in the box.  The open part of the law is a reach that does not shrink. -/
theorem law_with_shrinking_reach [μG.IsMulLeftInvariant] [μG.IsInvInvariant]
    {s : G → ℝ} (hs : Continuous s) (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {B : ℝ}
    (hB : ∀ g, |s g| ≤ B) {β β' : ℝ} (hββ : β ≤ β') {L : ℕ} (hL : Even L)
    (hL0 : 0 < L) (hbox : boxDefect μG (fun g => β * s g) L ≤ 1 / 100)
    (hreach : (β' - β) * (B * L ^ 4) ≤ 1 / 1700000) :
    boxDefect μG (fun g => β' * s g) (2 * L) ≤ 1 / 100 := by
  have hsβ : Continuous fun g => β * s g := continuous_const.mul hs
  have hsβ' : Continuous fun g => β' * s g := continuous_const.mul hs
  -- doubling at the same coupling
  obtain ⟨hD00, -, hD2⟩ := boxDefect_pow μG hsβ (fun g h => by rw [hsc g h])
    (fun g => by rw [hsi g]) hL hL0 (by linarith) 1
  rw [pow_one] at hD2
  have hdbl : boxDefect μG (fun g => β * s g) (2 * L) ≤ 1 / 200 := by nlinarith
  -- raising the coupling
  have P1 := (torZ_reach μG hs hB hββ (2 * (2 * L)) (2 * (2 * L)) (2 * (2 * L)) (2 * (2 * L))).1
  have Q1 := (torZ_reach μG hs hB hββ (2 * L) (2 * (2 * L)) (2 * (2 * L)) (2 * (2 * L))).2
  unfold boxDefect at hdbl ⊢
  set P := torZ μG (fun g => β * s g) 1 (2 * (2 * L)) (2 * (2 * L)) (2 * (2 * L)) (2 * (2 * L))
  set P' := torZ μG (fun g => β' * s g) 1 (2 * (2 * L)) (2 * (2 * L)) (2 * (2 * L)) (2 * (2 * L))
  have hQ : 0 < torZ μG (fun g => β * s g) 1 (2 * L) (2 * (2 * L)) (2 * (2 * L)) (2 * (2 * L)) :=
    torZ_pos hsβ _ _ _ _ _
  have hQ' : 0 < torZ μG (fun g => β' * s g) 1 (2 * L) (2 * (2 * L)) (2 * (2 * L)) (2 * (2 * L)) :=
    torZ_pos hsβ' _ _ _ _ _
  set Q := torZ μG (fun g => β * s g) 1 (2 * L) (2 * (2 * L)) (2 * (2 * L)) (2 * (2 * L))
  set Q' := torZ μG (fun g => β' * s g) 1 (2 * L) (2 * (2 * L)) (2 * (2 * L)) (2 * (2 * L))
  set y : ℝ := (β' - β) * (B * L ^ 4) with hy
  have e1 : (β' - β) * (B * (((2 * (2 * L) : ℕ) : ℝ) * ((2 * (2 * L) : ℕ) : ℝ)
      * ((2 * (2 * L) : ℕ) : ℝ) * ((2 * (2 * L) : ℕ) : ℝ) * 16)) = 4096 * y := by
    rw [hy]; push_cast; ring
  have e2 : (β' - β) * (B * (((2 * L : ℕ) : ℝ) * ((2 * (2 * L) : ℕ) : ℝ)
      * ((2 * (2 * L) : ℕ) : ℝ) * ((2 * (2 * L) : ℕ) : ℝ) * 16)) = 2048 * y := by
    rw [hy]; push_cast; ring
  rw [e1] at P1
  rw [e2] at Q1
  have h1 : 199 / 200 * Q ^ 2 ≤ P := by
    have : 199 / 200 ≤ P / Q ^ 2 := by linarith
    rwa [le_div_iff₀ (pow_pos hQ 2)] at this
  have h2 : Q' ^ 2 ≤ Q ^ 2 * Real.exp (4096 * y) := by
    calc Q' ^ 2 ≤ (Q * Real.exp (2048 * y)) ^ 2 := pow_le_pow_left₀ hQ'.le Q1 2
      _ = Q ^ 2 * Real.exp (4096 * y) := by
          rw [mul_pow, ← Real.exp_natCast_mul]; congr 2; push_cast; ring
  have h3 : 1 - 8192 * y ≤ Real.exp (-(4096 * y)) * Real.exp (-(4096 * y)) := by
    rw [← Real.exp_add]
    have := Real.add_one_le_exp (-(4096 * y) + -(4096 * y))
    linarith
  have h4 : 99 / 100 ≤ 199 / 200 * (Real.exp (-(4096 * y)) * Real.exp (-(4096 * y))) := by
    nlinarith
  have h5 : 99 / 100 * Q' ^ 2 ≤ P' := by
    have hE : 0 < Real.exp (4096 * y) := Real.exp_pos _
    have hE' : 0 < Real.exp (-(4096 * y)) := Real.exp_pos _
    have hEE : Real.exp (4096 * y) * Real.exp (-(4096 * y)) = 1 := by
      rw [← Real.exp_add, add_neg_cancel, Real.exp_zero]
    have hq : 0 < Q ^ 2 := pow_pos hQ 2
    calc 99 / 100 * Q' ^ 2 ≤ 99 / 100 * (Q ^ 2 * Real.exp (4096 * y)) := by gcongr
      _ ≤ 199 / 200 * (Real.exp (-(4096 * y)) * Real.exp (-(4096 * y)))
            * (Q ^ 2 * Real.exp (4096 * y)) := by gcongr
      _ = 199 / 200 * Q ^ 2 * Real.exp (-(4096 * y))
            * (Real.exp (4096 * y) * Real.exp (-(4096 * y))) := by ring
      _ = 199 / 200 * Q ^ 2 * Real.exp (-(4096 * y)) := by rw [hEE, mul_one]
      _ ≤ P * Real.exp (-(4096 * y)) := by gcongr
      _ ≤ P' := P1
  have h6 : 99 / 100 ≤ P' / Q' ^ 2 := by
    rwa [le_div_iff₀ (pow_pos hQ' 2)]
  linarith

end Reach

end Confine
