import Confine.Refinement

/-!
# Color can only begin to let go where zeros close in

The partition function of a finite box is an analytic function of the coupling, and it has zeros at
complex couplings.  The mean energy per plaquette is the derivative of its logarithm, so a zero of
the partition function is a pole of that response.  (The coupling is a setting, not a frequency.  No
zero of a finite box sits on a real coupling.)

* `good_box_spreads`: a passing box spreads.  If a box passes at one coupling, and the zeros for its
  doubled sizes keep a fixed distance from the real couplings up to `b`, then one of the doubled
  sizes passes all the way up to `b`.  The leak of a large box is tiny on a stretch where a smaller
  box passes; being analytic with a moderate bound, it cannot grow back to one per cent on the next
  stretch.
* `lets_go_only_where_zeros_close_in`: so a material that passes at one coupling and fails at a higher
  one has a first failing coupling, and zeros close in on it as the box grows.
* `color_held_or_zeros_close_in`: for `SU(n)`, with no hypothesis, color is held at every coupling, or
  there is a coupling where zeros close in and below which it is held.
* `color_first_zeros`: the same with the first coupling at which zeros close in.
* `count_of_three_zeros_close_in`: for the count of three alone the second case is what happens.

Whether zeros close in for color is open, and both cases can hold at once: zeros may close in while color
is held on both sides.

A known idea in a new setting: Penrose and Lebowitz (1974) spread a gap through a zero-free region for
lattice gases, Dobrushin and Shlosman (1987) tied zeros to dying off for classical spins, and Meurice
(arXiv 2612.06189, December 2026) proposes this road for color.
-/

open MeasureTheory Finset Metric ProbabilityTheory

namespace Confine

set_option linter.unusedSectionVars false

section Extrapolate

/-- repeated differences of a bounded analytic function shrink -/
lemma diff_small {f : ℂ → ℂ} {c : ℂ} {R A h δ : ℝ} (hf : DifferentiableOn ℂ f (ball c R))
    (hA : ∀ z ∈ ball c R, ‖f z‖ ≤ A) (hh : 0 < h) (hhδ : h < δ) : ∀ k : ℕ,
    DifferentiableOn ℂ ((fwdDiff (h:ℂ))^[k] f) (ball c (R - k * δ)) ∧
    ∀ z ∈ ball c (R - k * δ), ‖(fwdDiff (h:ℂ))^[k] f z‖ ≤ A * (2 * h / δ) ^ k := by
  intro k
  induction k with
  | zero => simpa using ⟨hf, fun z hz => hA z hz⟩
  | succ k ih =>
    obtain ⟨ih1, ih2⟩ := ih
    have hδ : 0 < δ := hh.trans hhδ
    have sub : ∀ z ∈ ball c (R - (k + 1 : ℕ) * δ), ball z δ ⊆ ball c (R - k * δ) := by
      intro z hz w hw
      rw [mem_ball] at hz hw ⊢
      have := dist_triangle w z c
      push_cast at hz
      linarith
    have sub1 : ball c (R - (k + 1 : ℕ) * δ) ⊆ ball c (R - k * δ) :=
      ball_subset_ball (by push_cast; linarith)
    have hd : ∀ z : ℂ, dist (z + h) z = h := fun z => by
      rw [dist_eq_norm]; simp [abs_of_pos hh]
    have shift : ∀ z : ℂ, z + h ∈ ball z δ := fun z => by rw [mem_ball, hd]; exact hhδ
    rw [Function.iterate_succ_apply']
    refine ⟨?_, ?_⟩
    · have h1 : DifferentiableOn ℂ (fun z => (fwdDiff (h:ℂ))^[k] f (z + h))
          (ball c (R - (k + 1 : ℕ) * δ)) :=
        ih1.comp ((differentiable_id.add_const _).differentiableOn) fun z hz => sub z hz (shift z)
      exact h1.sub (ih1.mono sub1)
    · intro z hz
      have maps : Set.MapsTo ((fwdDiff (h:ℂ))^[k] f) (ball z δ)
          (closedBall ((fwdDiff (h:ℂ))^[k] f z) (2 * (A * (2 * h / δ) ^ k))) := by
        intro w hw
        rw [mem_closedBall, dist_eq_norm]
        calc _ ≤ ‖(fwdDiff (h:ℂ))^[k] f w‖ + ‖(fwdDiff (h:ℂ))^[k] f z‖ := norm_sub_le _ _
          _ ≤ _ := by linarith [ih2 w (sub z hz hw), ih2 z (sub1 hz)]
      have := Complex.dist_le_div_mul_dist_of_mapsTo_ball (ih1.mono (sub z hz)) maps (shift z)
      rw [hd, dist_eq_norm] at this
      show ‖(fwdDiff (h:ℂ))^[k] f (z + h) - (fwdDiff (h:ℂ))^[k] f z‖ ≤ _
      refine this.trans (le_of_eq ?_)
      rw [pow_succ]; field_simp

/-- **From one stretch to the next.**  An analytic function bounded by `A` near `x₀`, whose real part
is at most `ε` on the real stretch from `x₀` to `x₀ + s`, has a real part of at most
`9ⁿ ε + A / 2ⁿ` at `x₀ + 2 s`, for any `n`. -/
lemma extrapolate {f : ℂ → ℂ} {x₀ R A s ε : ℝ} (hf : DifferentiableOn ℂ f (ball (x₀:ℂ) R))
    (hA : ∀ z ∈ ball (x₀:ℂ) R, ‖f z‖ ≤ A) (hs : 0 < s) (hsR : 32 * s < R) {n : ℕ} (hn : 0 < n)
    (hε : ∀ x : ℝ, x₀ ≤ x → x ≤ x₀ + s → |(f x).re| ≤ ε) :
    |(f ((x₀ + 2 * s : ℝ) : ℂ)).re| ≤ 9 ^ n * ε + A / 2 ^ n := by
  have hn' : (0:ℝ) < n := Nat.cast_pos.mpr hn
  set h : ℝ := s / n with hh
  have hh0 : 0 < h := by rw [hh]; positivity
  have hnh : n * h = s := by rw [hh]; field_simp
  set g : ℝ → ℝ := fun x => (f x).re with hg
  have hR : 0 < R := by linarith
  have hx0 : (x₀:ℂ) ∈ ball (x₀:ℂ) R := mem_ball_self hR
  have hA0 : 0 ≤ A := (norm_nonneg _).trans (hA _ hx0)
  have hε0 : 0 ≤ ε := (abs_nonneg _).trans (hε x₀ le_rfl (by linarith))
  have hd : ∀ (k : ℕ) (x : ℝ), (fwdDiff h)^[k] g x = ((fwdDiff (h:ℂ))^[k] f x).re := by
    intro k
    induction k with
    | zero => intro x; rfl
    | succ k ih =>
      intro x
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
      show (fwdDiff h)^[k] g (x + h) - (fwdDiff h)^[k] g x
        = ((fwdDiff (h:ℂ))^[k] f (x + h) - (fwdDiff (h:ℂ))^[k] f x).re
      rw [ih, ih, Complex.sub_re, Complex.ofReal_add]
  have newton := shift_eq_sum_fwdDiff_iter h g (2 * n) x₀
  have hx : x₀ + (2 * n) • h = x₀ + 2 * s := by
    rw [nsmul_eq_mul]; push_cast; rw [mul_assoc, hnh]
  rw [hx] at newton
  -- every difference is small
  have small : ∀ k ∈ range (2 * n + 1), |(fwdDiff h)^[k] g x₀| ≤ 2 ^ k * ε + A / 8 ^ n := by
    intro k hk
    have hk2 : k ≤ 2 * n := by simpa [Nat.lt_succ_iff] using hk
    rcases lt_or_ge k n with hkn | hkn
    · rw [fwdDiff_iter_eq_sum_shift]
      have h1 : ∀ j ∈ range (k + 1), |((-1 : ℤ) ^ (k - j) * k.choose j) • g (x₀ + j • h)|
          ≤ (k.choose j : ℝ) * ε := by
        intro j hj
        have hjk : j ≤ k := by simpa [Nat.lt_succ_iff] using hj
        rw [zsmul_eq_mul, abs_mul]
        push_cast
        rw [abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul, Nat.abs_cast]
        refine mul_le_mul_of_nonneg_left (hε _ ?_ ?_) (Nat.cast_nonneg _)
        · have : 0 ≤ (j:ℝ) * h := by positivity
          rw [nsmul_eq_mul]; linarith
        · have : (j:ℝ) * h ≤ n * h :=
            mul_le_mul_of_nonneg_right (by exact_mod_cast (hjk.trans hkn.le)) hh0.le
          rw [nsmul_eq_mul]; linarith
      calc _ ≤ ∑ j ∈ range (k + 1), |((-1 : ℤ) ^ (k - j) * k.choose j) • g (x₀ + j • h)| :=
            abs_sum_le_sum_abs _ _
        _ ≤ ∑ j ∈ range (k + 1), (k.choose j : ℝ) * ε := sum_le_sum h1
        _ = 2 ^ k * ε := by
            rw [← sum_mul]; congr 1; exact_mod_cast Nat.sum_range_choose k
        _ ≤ _ := le_add_of_nonneg_right (by positivity)
    · have hball : (x₀:ℂ) ∈ ball (x₀:ℂ) (R - k * (16 * h)) := by
        apply mem_ball_self
        have : (k:ℝ) * (16 * h) ≤ (2 * n) * (16 * h) :=
          mul_le_mul_of_nonneg_right (by exact_mod_cast hk2) (by positivity)
        nlinarith
      have h2 := (diff_small hf hA hh0 (δ := 16 * h) (by linarith) k).2 _ hball
      rw [hd]
      refine (Complex.abs_re_le_norm _).trans (h2.trans ?_)
      have e : 2 * h / (16 * h) = 1 / 8 := by field_simp; norm_num
      rw [e, one_div, inv_pow, ← div_eq_mul_inv]
      have : A / 8 ^ k ≤ A / 8 ^ n :=
        div_le_div_of_nonneg_left hA0 (by positivity) (pow_le_pow_right₀ (by norm_num) hkn)
      exact this.trans (le_add_of_nonneg_left (by positivity))
  show |g (x₀ + 2 * s)| ≤ _
  rw [newton]
  calc _ ≤ ∑ k ∈ range (2 * n + 1), |(2 * n).choose k • (fwdDiff h)^[k] g x₀| :=
        abs_sum_le_sum_abs _ _
    _ ≤ ∑ k ∈ range (2 * n + 1), ((2 ^ k * 1 ^ (2 * n - k) * ((2 * n).choose k : ℝ)) * ε
          + ((2 * n).choose k : ℝ) * (A / 8 ^ n)) := by
        refine sum_le_sum fun k hk => ?_
        rw [nsmul_eq_mul, abs_mul, Nat.abs_cast]
        refine (mul_le_mul_of_nonneg_left (small k hk) (Nat.cast_nonneg _)).trans (le_of_eq ?_)
        rw [one_pow]; ring
    _ = 9 ^ n * ε + A / 2 ^ n := by
        rw [sum_add_distrib, ← sum_mul, ← sum_mul, ← add_pow]
        have h3 : ∑ k ∈ range (2 * n + 1), ((2 * n).choose k : ℝ) = 4 ^ n := by
          have := Nat.sum_range_choose (2 * n)
          rw [pow_mul] at this
          exact_mod_cast this
        rw [h3, pow_mul]
        have h8 : (8:ℝ) ^ n = 4 ^ n * 2 ^ n := by rw [← mul_pow]; norm_num
        rw [h8]
        have h4 : (4:ℝ) ^ n ≠ 0 := by positivity
        have h9 : ((2:ℝ) + 1) ^ 2 = 9 := by norm_num
        rw [h9]
        field_simp

end Extrapolate

section Logarithm

variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ] {X : Ω → ℝ}
  {P : ℝ}

lemma exp_integrable (hX : AEMeasurable X μ) (hP : ∀ ω, |X ω| ≤ P) (t : ℝ) :
    Integrable (fun ω => Real.exp (t * X ω)) μ := by
  refine Integrable.of_bound (by fun_prop) (Real.exp (|t| * P)) (Filter.Eventually.of_forall ?_)
  intro ω
  rw [Real.norm_eq_abs, Real.abs_exp]
  apply Real.exp_le_exp.mpr
  calc t * X ω ≤ |t * X ω| := le_abs_self _
    _ = |t| * |X ω| := abs_mul _ _
    _ ≤ |t| * P := mul_le_mul_of_nonneg_left (hP ω) (abs_nonneg _)

lemma cmgf_diff (hX : AEMeasurable X μ) (hP : ∀ ω, |X ω| ≤ P) :
    Differentiable ℂ (complexMGF X μ) := by
  have huniv : integrableExpSet X μ = Set.univ :=
    Set.eq_univ_of_forall fun t => exp_integrable hX hP t
  have h := differentiableOn_complexMGF (X := X) (μ := μ)
  rw [huniv, interior_univ] at h
  exact differentiableOn_univ.mp (by simpa using h)

/-- shifting the parameter by `t - β` changes the function by at most `exp (|t - β| P)` -/
lemma mgf_shift (hX : AEMeasurable X μ) (hP : ∀ ω, |X ω| ≤ P) (β t : ℝ) :
    mgf X μ t ≤ Real.exp (|t - β| * P) * mgf X μ β := by
  unfold mgf
  rw [← integral_const_mul]
  refine integral_mono (exp_integrable hX hP t) ((exp_integrable hX hP β).const_mul _) fun ω => ?_
  simp only
  rw [← Real.exp_add]
  apply Real.exp_le_exp.mpr
  have : (t - β) * X ω ≤ |t - β| * P := by
    calc (t - β) * X ω ≤ |(t - β) * X ω| := le_abs_self _
      _ = |t - β| * |X ω| := abs_mul _ _
      _ ≤ _ := mul_le_mul_of_nonneg_left (hP ω) (abs_nonneg _)
  linarith

/-- **A zero-free moment function has a logarithm of moderate size.** -/
lemma log_on_ball (hX : AEMeasurable X μ) (hP : ∀ ω, |X ω| ≤ P) (hP0 : 0 < P) {β r : ℝ}
    (hr : 0 < r) (hz : ∀ z ∈ ball (β:ℂ) r, complexMGF X μ z ≠ 0) :
    ∃ g : ℂ → ℂ, DifferentiableOn ℂ g (ball (β:ℂ) r) ∧
      (∀ z ∈ ball (β:ℂ) r, Real.exp (g z).re = ‖complexMGF X μ z‖ / mgf X μ β) ∧
      ∀ z ∈ ball (β:ℂ) (r / 2), ‖g z‖ ≤ 2 * r * P := by
  set F := complexMGF X μ with hF
  have hd : Differentiable ℂ F := cmgf_diff hX hP
  have hβ : (β:ℂ) ∈ ball (β:ℂ) r := mem_ball_self hr
  have hFβ : F β = (mgf X μ β : ℝ) := complexMGF_ofReal β
  have hmβ : 0 < mgf X μ β := mgf_pos (exp_integrable hX hP β)
  have hq : DifferentiableOn ℂ (fun z => deriv F z / F z) (ball (β:ℂ) r) :=
    (hd.contDiff.differentiable_deriv_two.differentiableOn).div hd.differentiableOn hz
  obtain ⟨G, hG⟩ := hq.isExactOn_ball
  set g : ℂ → ℂ := fun z => G z - G β with hg
  have hgd : ∀ z ∈ ball (β:ℂ) r, HasDerivAt g (deriv F z / F z) z := fun z hz' =>
    (hG z hz').sub_const _
  have hgdiff : DifferentiableOn ℂ g (ball (β:ℂ) r) := fun z hz' =>
    (hgd z hz').differentiableAt.differentiableWithinAt
  -- `F exp (-g)` is constant
  have hconst : ∀ z ∈ ball (β:ℂ) r, F z * Complex.exp (-g z) = F β := by
    intro z hz'
    have hder : ∀ w ∈ ball (β:ℂ) r, HasDerivAt (fun w => F w * Complex.exp (-g w)) 0 w := by
      intro w hw
      have h1 := (hd w).hasDerivAt.mul ((hgd w hw).neg.cexp)
      have e : deriv F w * Complex.exp (-g w)
          + F w * (Complex.exp (-g w) * -(deriv F w / F w)) = 0 := by
        have := hz w hw
        field_simp
        ring
      simp only [Pi.neg_apply] at h1
      rw [e] at h1
      exact h1
    have h0 := (convex_ball (β:ℂ) r).is_const_of_fderivWithin_eq_zero (𝕜 := ℂ)
      (f := fun w => F w * Complex.exp (-g w))
      (fun w hw => (hder w hw).differentiableAt.differentiableWithinAt)
      (fun w hw => by
        rw [fderivWithin_of_isOpen isOpen_ball hw]
        ext
        simp [(hder w hw).hasFDerivAt.fderiv]) hz' hβ
    simpa [hg] using h0
  have hexp : ∀ z ∈ ball (β:ℂ) r, Real.exp (g z).re = ‖F z‖ / mgf X μ β := by
    intro z hz'
    have h1 := hconst z hz'
    rw [Complex.exp_neg, ← div_eq_mul_inv, div_eq_iff (Complex.exp_ne_zero _)] at h1
    rw [h1, norm_mul, hFβ, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hmβ, Complex.norm_exp]
    field_simp
  refine ⟨g, hgdiff, hexp, ?_⟩
  -- the real part is bounded above, so the whole function is bounded
  have hre : ∀ z ∈ ball (β:ℂ) r, (g z).re ≤ r * P := by
    intro z hz'
    have h1 : ‖F z‖ ≤ Real.exp (r * P) * mgf X μ β := by
      refine norm_complexMGF_le_mgf.trans ((mgf_shift hX hP β z.re).trans ?_)
      refine mul_le_mul_of_nonneg_right (Real.exp_le_exp.mpr ?_) hmβ.le
      refine mul_le_mul_of_nonneg_right ?_ hP0.le
      rw [mem_ball, dist_eq_norm] at hz'
      have := Complex.abs_re_le_norm (z - β)
      simp only [Complex.sub_re, Complex.ofReal_re] at this
      linarith
    have h2 := hexp z hz'
    have h3 : Real.exp (g z).re ≤ Real.exp (r * P) := by
      rw [h2, div_le_iff₀ hmβ]; exact h1
    exact Real.exp_le_exp.mp h3
  intro z hz'
  have hmem : ∀ w ∈ ball (0:ℂ) r, (β:ℂ) + w ∈ ball (β:ℂ) r := fun w hw => by
    simpa [mem_ball, dist_eq_norm] using hw
  have hz2 : ‖z - β‖ < r / 2 := by simpa [mem_ball, dist_eq_norm] using hz'
  have bc := Complex.borelCaratheodory_zero (f := fun w => g (β + w)) (R := r) (M := r * P)
    (z := z - β) (by positivity)
    (hgdiff.comp ((differentiable_id.const_add _).differentiableOn) hmem)
    (fun w hw => hre _ (hmem w hw)) hr (by simpa [mem_ball, dist_eq_norm] using by linarith)
    (by simp [hg])
  simp only [add_sub_cancel] at bc
  refine bc.trans ?_
  rw [div_le_iff₀ (by linarith)]
  have h5 : 0 < r * P := by positivity
  nlinarith [norm_nonneg (z - β)]

end Logarithm

section Margin

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
  [CompactSpace G] [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  (μG : Measure G) [IsProbabilityMeasure μG]

/-- The partition function of a periodic box at a complex coupling `z`.  At a real coupling it is the
usual one (`complexZ_real`). -/
noncomputable def complexZ (μG : Measure G) (s : G → ℝ) (a b c d : ℕ) (z : ℂ) : ℂ :=
  ∫ U : Site a b c d × Fin 4 → G, Complex.exp (z * (act (tsh a b c d) s (ttw a b c d 1) U : ℝ))
    ∂(Measure.pi fun _ => μG)

lemma complexZ_eq (s : G → ℝ) (a b c d : ℕ) (z : ℂ) :
    complexZ μG s a b c d z = complexMGF (act (tsh a b c d) s (ttw a b c d 1))
      (Measure.pi fun _ : Site a b c d × Fin 4 => μG) z := rfl

lemma torZ_mgf (s : G → ℝ) (a b c d : ℕ) (β : ℝ) :
    torZ μG (fun g => β * s g) 1 a b c d = mgf (act (tsh a b c d) s (ttw a b c d 1))
      (Measure.pi fun _ : Site a b c d × Fin 4 => μG) β := by
  unfold torZ partZ mgf
  refine integral_congr_ae (Filter.Eventually.of_forall fun U => ?_)
  simp only [act, Finset.mul_sum]

lemma complexZ_real (s : G → ℝ) (a b c d : ℕ) (β : ℝ) :
    complexZ μG s a b c d β = (torZ μG (fun g => β * s g) 1 a b c d : ℝ) := by
  rw [complexZ_eq, torZ_mgf, complexMGF_ofReal]

lemma act_bound {s : G → ℝ} {B : ℝ} (hB : ∀ g, |s g| ≤ B) (a b c d : ℕ)
    (U : Site a b c d × Fin 4 → G) :
    |act (tsh a b c d) s (ttw a b c d 1) U| ≤ B * (a * b * c * d * 16) := by
  have hcard : ∑ _x : Site a b c d, ∑ _μ : Fin 4, ∑ _ν : Fin 4, B = B * (a * b * c * d * 16) := by
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_prod, Fintype.card_fin, nsmul_eq_mul]
    push_cast; ring
  rw [← hcard]
  unfold act
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun x _ => ?_)
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun μ _ => ?_)
  exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun ν _ => hB _)

/-- the logarithm of a zero-free box -/
lemma box_log {s : G → ℝ} (hs : Continuous s) {B : ℝ} (hB0 : 0 < B) (hB : ∀ g, |s g| ≤ B)
    {a b c d : ℕ} (hpos : 0 < a * b * c * d) {β r : ℝ} (hr : 0 < r)
    (hz : ∀ z ∈ ball (β:ℂ) r, complexZ μG s a b c d z ≠ 0) :
    ∃ g : ℂ → ℂ, DifferentiableOn ℂ g (ball (β:ℂ) r) ∧
      (∀ x : ℝ, (x:ℂ) ∈ ball (β:ℂ) r → (g x).re = Real.log (torZ μG (fun g => x * s g) 1 a b c d)
        - Real.log (torZ μG (fun g => β * s g) 1 a b c d)) ∧
      ∀ z ∈ ball (β:ℂ) (r / 2), ‖g z‖ ≤ 2 * r * (B * (a * b * c * d * 16)) := by
  have hAc : Continuous (act (tsh a b c d) s (ttw a b c d 1) : (Site a b c d × Fin 4 → G) → ℝ) := by
    unfold act plaq; fun_prop
  have hpos' : (0:ℝ) < a * b * c * d := by exact_mod_cast hpos
  obtain ⟨g, h1, h2, h3⟩ := log_on_ball (μ := Measure.pi fun _ : Site a b c d × Fin 4 => μG)
    hAc.measurable.aemeasurable (act_bound hB a b c d) (by positivity) hr hz
  refine ⟨g, h1, fun x hx => ?_, h3⟩
  have e := h2 x hx
  rw [← complexZ_eq, complexZ_real, ← torZ_mgf, Complex.norm_real, Real.norm_eq_abs] at e
  have p1 : 0 < torZ μG (fun g => x * s g) 1 a b c d :=
    torZ_pos (continuous_const.mul hs) _ _ _ _ _
  have p2 : 0 < torZ μG (fun g => β * s g) 1 a b c d :=
    torZ_pos (continuous_const.mul hs) _ _ _ _ _
  rw [abs_of_pos p1] at e
  rw [← Real.log_div p1.ne' p2.ne', ← e, Real.log_exp]

/-- **One stretch further.**  A box of side `M` leaks at most `ε` on the stretch of couplings from
`x₀` to `x₀ + σ`, and neither of the two partition functions of the test has a zero within `r` of
`x₀`, `r > 64 σ`.  Then its leak at `x₀ + 2 σ` is bounded as stated, for any `n`. -/
lemma margin_step [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {B : ℝ} (hB0 : 0 < B) (hB : ∀ g, |s g| ≤ B)
    {M : ℕ} (hM : Even M) (hM0 : 0 < M) {x₀ r σ ε : ℝ} (hσ : 0 < σ) (hσr : 64 * σ < r)
    (hz2 : ∀ z ∈ ball (x₀:ℂ) r, complexZ μG s M (2 * M) (2 * M) (2 * M) z ≠ 0)
    (hz4 : ∀ z ∈ ball (x₀:ℂ) r, complexZ μG s (2 * M) (2 * M) (2 * M) (2 * M) z ≠ 0)
    (hε : ε < 1 / 50) {n : ℕ} (hn : 0 < n)
    (hpass : ∀ x, x₀ ≤ x → x ≤ x₀ + σ → boxDefect μG (fun g => x * s g) M ≤ ε) :
    boxDefect μG (fun g => (x₀ + 2 * σ) * s g) M
      ≤ 9 ^ n * (2 * ε) + (1024 * r * B + 1) * M ^ 4 / 2 ^ n := by
  have hr : 0 < r := by linarith
  have hM1 : (1:ℝ) ≤ M := by exact_mod_cast hM0
  have hM4 : (1:ℝ) ≤ (M:ℝ) ^ 4 := one_le_pow₀ hM1
  have hsx : ∀ x : ℝ, Continuous fun g => x * s g := fun x => continuous_const.mul hs
  obtain ⟨g₂, a1, a2, a3⟩ := box_log μG hs hB0 hB (a := M) (b := 2 * M) (c := 2 * M) (d := 2 * M)
    (by positivity) hr hz2
  obtain ⟨g₄, b1, b2, b3⟩ := box_log μG hs hB0 hB (a := 2 * M) (b := 2 * M) (c := 2 * M)
    (d := 2 * M) (by positivity) hr hz4
  set Z₂ : ℝ → ℝ := fun x => torZ μG (fun g => x * s g) 1 M (2 * M) (2 * M) (2 * M) with hZ2
  set Z₄ : ℝ → ℝ := fun x => torZ μG (fun g => x * s g) 1 (2 * M) (2 * M) (2 * M) (2 * M) with hZ4
  have p2 : ∀ x, 0 < Z₂ x := fun x => torZ_pos (hsx x) _ _ _ _ _
  have p4 : ∀ x, 0 < Z₄ x := fun x => torZ_pos (hsx x) _ _ _ _ _
  set F : ℝ → ℝ := fun x => 2 * Real.log (Z₂ x) - Real.log (Z₄ x) with hF
  have hDF : ∀ x, boxDefect μG (fun g => x * s g) M = 1 - Real.exp (-F x) := by
    intro x
    unfold boxDefect
    show 1 - Z₄ x / Z₂ x ^ 2 = _
    congr 1
    rw [hF]
    simp only
    rw [neg_sub, Real.exp_sub, Real.exp_log (p4 x), two_mul, Real.exp_add, Real.exp_log (p2 x), sq]
  -- small on the first stretch
  have hFs : ∀ x, x₀ ≤ x → x ≤ x₀ + σ → |F x| ≤ 2 * ε := by
    intro x h1 h2
    have hD := hpass x h1 h2
    have hD0 := (boxDefect_pow μG (hsx x) (fun g h => by rw [hsc g h]) (fun g => by rw [hsi g])
      hM hM0 (by linarith) 0).1
    rw [hDF x] at hD hD0
    have hF0 : 0 ≤ F x := by
      have : Real.exp (-F x) ≤ 1 := by linarith
      rw [Real.exp_le_one_iff] at this; linarith
    rw [abs_of_nonneg hF0]
    have h3 : 1 - ε ≤ Real.exp (-F x) := by linarith
    have h4 : Real.exp (-F x) * (1 + F x) ≤ 1 := by
      have := Real.add_one_le_exp (F x)
      calc Real.exp (-F x) * (1 + F x) ≤ Real.exp (-F x) * Real.exp (F x) :=
            mul_le_mul_of_nonneg_left (by linarith) (Real.exp_pos _).le
        _ = 1 := by rw [← Real.exp_add, neg_add_cancel, Real.exp_zero]
    have hε0 : 0 ≤ ε := by linarith
    nlinarith
  have hε0 : 0 ≤ 2 * ε := (abs_nonneg _).trans (hFs x₀ le_rfl (by linarith))
  -- the analytic function
  set ψ : ℂ → ℂ := fun z => 2 * g₂ z - g₄ z + (F x₀ : ℝ) with hψ
  have hsub : ball (x₀:ℂ) (r / 2) ⊆ ball (x₀:ℂ) r := ball_subset_ball (by linarith)
  have hψd : DifferentiableOn ℂ ψ (ball (x₀:ℂ) (r / 2)) :=
    (((a1.mono hsub).const_mul 2).sub (b1.mono hsub)).add_const _
  set A : ℝ := (1024 * r * B + 1) * M ^ 4 with hA
  have hψA : ∀ z ∈ ball (x₀:ℂ) (r / 2), ‖ψ z‖ ≤ A := by
    intro z hz
    have c1 := a3 z hz
    have c2 := b3 z hz
    have c3 : ‖((F x₀ : ℝ) : ℂ)‖ ≤ 1 := by
      rw [Complex.norm_real, Real.norm_eq_abs]
      linarith [hFs x₀ le_rfl (by linarith)]
    push_cast at c1 c2
    calc ‖ψ z‖ ≤ ‖2 * g₂ z - g₄ z‖ + ‖((F x₀ : ℝ) : ℂ)‖ := norm_add_le _ _
      _ ≤ (‖2 * g₂ z‖ + ‖g₄ z‖) + 1 := add_le_add (norm_sub_le _ _) c3
      _ = 2 * ‖g₂ z‖ + ‖g₄ z‖ + 1 := by rw [norm_mul]; simp
      _ ≤ 1024 * r * B * M ^ 4 + 1 := by nlinarith
      _ ≤ A := by rw [hA]; nlinarith
  have hψF : ∀ x : ℝ, (x:ℂ) ∈ ball (x₀:ℂ) r → (ψ x).re = F x := by
    intro x hx
    simp only [hψ, Complex.add_re, Complex.sub_re, Complex.ofReal_re]
    have : (2 * g₂ x).re = 2 * (g₂ x).re := by simp
    rw [this, a2 x hx, b2 x hx, hF]
    ring
  have hreal : ∀ x : ℝ, |x - x₀| < r → (x:ℂ) ∈ ball (x₀:ℂ) r := fun x hx => by
    rw [mem_ball, dist_eq_norm, ← Complex.ofReal_sub, Complex.norm_real]; exact hx
  have key := extrapolate hψd hψA hσ (by linarith) hn (ε := 2 * ε) fun x h1 h2 => by
    rw [hψF x (hreal x (by rw [abs_of_nonneg (by linarith)]; linarith))]
    exact hFs x h1 h2
  rw [hψF _ (hreal _ (by rw [abs_of_nonneg (by linarith)]; linarith))] at key
  rw [hDF]
  have h5 := Real.add_one_le_exp (-F (x₀ + 2 * σ))
  linarith [le_abs_self (F (x₀ + 2 * σ))]

end Margin

section Chain

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
  [CompactSpace G] [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  (μG : Measure G) [IsProbabilityMeasure μG]

/-- Neither of the two partition functions of the box test of size `L` has a zero closer than `r` to
the real coupling `x`. -/
def ClearOfZeros (μG : Measure G) (s : G → ℝ) (L : ℕ) (r x : ℝ) : Prop :=
  ∀ z ∈ ball (x:ℂ) r, complexZ μG s L (2 * L) (2 * L) (2 * L) z ≠ 0 ∧
    complexZ μG s (2 * L) (2 * L) (2 * L) (2 * L) z ≠ 0

/-- **The margin.**  Up to the coupling `b` no zero comes closer than `r` to a real coupling, whatever
the size of the box. -/
def ZerosKeepAway (μG : Measure G) (s : G → ℝ) (b r : ℝ) : Prop :=
  ∀ L : ℕ, Even L → 0 < L → ∀ x : ℝ, 0 ≤ x → x ≤ b → ClearOfZeros μG s L r x

/-- **A passing box spreads as far as the zeros keep away.**  Any compact group.  The box of size `L₀`
passes at the coupling `x₁`.  For the sizes `2^k L₀` from `k₀` on, no zero comes closer than a fixed
distance `r` to a real coupling between `x₁` and `b`.  Then one of these sizes leaks at most 1 per
cent at every coupling between `x₁` and `b`. -/
theorem good_box_spreads [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ}
    (hs : Continuous s) (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {L₀ : ℕ} (hL : Even L₀)
    (hL0 : 0 < L₀) {x₁ b r : ℝ} (hr : 0 < r)
    (h0 : boxDefect μG (fun g => x₁ * s g) L₀ < 1 / 50) (k₀ : ℕ)
    (hz : ∀ k, k₀ ≤ k → ∀ x : ℝ, x₁ ≤ x → x ≤ b → ClearOfZeros μG s (2 ^ k * L₀) r x) :
    ∃ k, k₀ ≤ k ∧ ∀ x : ℝ, x₁ ≤ x → x ≤ b →
      boxDefect μG (fun g => x * s g) (2 ^ k * L₀) ≤ 1 / 100 := by
  -- a bound on one plaquette
  obtain ⟨B, hB0, hB⟩ : ∃ B : ℝ, 0 < B ∧ ∀ g, |s g| ≤ B := by
    obtain ⟨B, hB⟩ := (isCompact_range (continuous_abs.comp hs)).bddAbove
    exact ⟨max B 1, lt_of_lt_of_le one_pos (le_max_right _ _), fun g =>
      (hB ⟨g, rfl⟩).trans (le_max_left _ _)⟩
  have hsx : ∀ x : ℝ, Continuous fun g => x * s g := fun x => continuous_const.mul hs
  have hEv : ∀ k, Even (2 ^ k * L₀) := fun k => hL.mul_left _
  have hPos : ∀ k, 0 < 2 ^ k * L₀ := fun k => by positivity
  have hDk := fun (x : ℝ) (L : ℕ) (h1 : Even L) (h2 : 0 < L)
      (h3 : boxDefect μG (fun g => x * s g) L < 1 / 50) (k : ℕ) =>
    boxDefect_pow μG (hsx x) (fun g h => by rw [hsc g h]) (fun g => by rw [hsi g]) h1 h2 h3 k
  -- one of the sizes from `k₀` on passes with room to spare at `x₁`
  obtain ⟨K, hK0, hK⟩ : ∃ K, k₀ ≤ K ∧
      boxDefect μG (fun g => x₁ * s g) (2 ^ K * L₀) < 1 / 100 := by
    set q := 50 * boxDefect μG (fun g => x₁ * s g) L₀ with hq
    have q0 : 0 ≤ q := by have := (hDk x₁ L₀ hL hL0 h0 0).1; rw [hq]; linarith
    have q1 : q < 1 := by rw [hq]; linarith
    obtain ⟨m, hm⟩ := exists_pow_lt_of_lt_one (show (0:ℝ) < 1 / 2 by norm_num) q1
    refine ⟨m + k₀, by omega, ?_⟩
    have h1 := (hDk x₁ L₀ hL hL0 h0 (m + k₀)).2.2
    have h2 : q ^ 2 ^ (m + k₀) ≤ q ^ m := by
      refine pow_le_pow_of_le_one q0 q1.le ?_
      have a1 : m < 2 ^ m := Nat.lt_two_pow_self
      have a2 : 2 ^ m ≤ 2 ^ (m + k₀) := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega
    linarith
  -- and on a short stretch from there
  obtain ⟨η, hη0, hη⟩ : ∃ η : ℝ, 0 < η ∧ ∀ x, x₁ ≤ x → x < x₁ + η →
      boxDefect μG (fun g => x * s g) (2 ^ K * L₀) ≤ 1 / 100 := by
    have := (boxDefect_coupling_cont μG hs (2 ^ K * L₀)).continuousAt.eventually (gt_mem_nhds hK)
    obtain ⟨η, h1, h2⟩ := Metric.eventually_nhds_iff.mp this
    refine ⟨η, h1, fun x hx hx' => (h2 ?_).le⟩
    rw [Real.dist_eq, abs_of_nonneg (by linarith)]
    linarith
  set σ : ℝ := min (r / 65) (η / 3) with hσ
  have hσ0 : 0 < σ := lt_min (by positivity) (by positivity)
  have hσr : 64 * σ < r := by
    have : σ ≤ r / 65 := min_le_left _ _
    linarith
  have hση : 2 * σ < η := by
    have : σ ≤ η / 3 := min_le_right _ _
    linarith
  have chain : ∀ m : ℕ, ∃ j, k₀ ≤ j ∧ ∀ x : ℝ, x₁ ≤ x → x ≤ x₁ + (m + 2) * σ → x ≤ b →
      boxDefect μG (fun g => x * s g) (2 ^ j * L₀) ≤ 1 / 100 := by
    intro m
    induction m with
    | zero =>
      refine ⟨K, hK0, fun x h1 h2 _ => hη x h1 ?_⟩
      push_cast at h2; linarith
    | succ m ih =>
      obtain ⟨j, hj, hpass⟩ := ih
      set L := 2 ^ j * L₀ with hLdef
      have hL1 : (1:ℝ) ≤ L := by exact_mod_cast hPos j
      -- the sizes
      obtain ⟨c, hc⟩ := pow_unbounded_of_one_lt (200 * ((1024 * r * B + 1) * (L:ℝ) ^ 4))
        (one_lt_two : (1:ℝ) < 2)
      set k := c + 8 with hk
      set n := 4 * k + c with hn
      have hn0 : 0 < n := by omega
      set M := 2 ^ k * L with hM
      have hMj : M = 2 ^ (k + j) * L₀ := by rw [hM, hLdef, pow_add]; ring
      have hME : Even M := (hEv j).mul_left _
      have hM0 : 0 < M := by have := hPos j; positivity
      set ε : ℝ := (1 / 2) ^ 2 ^ k / 50 with hε
      have hεM : ∀ x, x₁ ≤ x → x ≤ x₁ + (m + 2) * σ → x ≤ b →
          boxDefect μG (fun g => x * s g) M ≤ ε := by
        intro x h1 h2 h3
        have hD := hpass x h1 h2 h3
        obtain ⟨d0, -, d1⟩ := hDk x L (hEv j) (hPos j) (by linarith) k
        rw [hε, le_div_iff₀ (by norm_num), mul_comm]
        exact d1.trans (pow_le_pow_left₀ (by positivity) (by linarith) _)
      have hhalf : ((1:ℝ) / 2) ^ 2 ^ k ≤ 1 / 2 := by
        calc ((1:ℝ) / 2) ^ 2 ^ k ≤ (1 / 2) ^ 1 :=
              pow_le_pow_of_le_one (by norm_num) (by norm_num) Nat.one_le_two_pow
          _ = _ := pow_one _
      have hε1 : ε ≤ 1 / 100 := by rw [hε]; linarith
      -- `2^k` beats `4 n`
      have hkn : 4 * n + 3 ≤ 2 ^ k := by
        have h1 : c + 1 ≤ 2 ^ c := Nat.lt_two_pow_self
        have h2 : 2 ^ k = 256 * 2 ^ c := by rw [hk, pow_add]; ring
        omega
      have t1 : 9 ^ n * (2 * ε) ≤ 1 / 200 := by
        have h1 : (9:ℝ) ^ n ≤ 2 ^ (4 * n) := by
          rw [pow_mul]; exact pow_le_pow_left₀ (by norm_num) (by norm_num) _
        have h2 : (2:ℝ) ^ (4 * n) * 8 ≤ 2 ^ 2 ^ k := by
          have : (2:ℝ) ^ (4 * n + 3) ≤ 2 ^ 2 ^ k := pow_le_pow_right₀ (by norm_num) hkn
          rw [pow_add] at this; linarith
        have h3 : (0:ℝ) < 2 ^ 2 ^ k := by positivity
        have h4 : (9:ℝ) ^ n * ((1 / 2) ^ 2 ^ k) ≤ 1 / 8 := by
          rw [one_div, inv_pow, ← div_eq_mul_inv, div_le_iff₀ h3]
          linarith
        rw [hε]; linarith
      have t2 : (1024 * r * B + 1) * (M:ℝ) ^ 4 / 2 ^ n ≤ 1 / 200 := by
        rw [div_le_iff₀ (by positivity)]
        have h1 : (M:ℝ) ^ 4 = (2:ℝ) ^ (4 * k) * (L:ℝ) ^ 4 := by
          rw [hM]; push_cast; rw [mul_pow, ← pow_mul, mul_comm k 4]
        rw [h1, hn, pow_add]
        have h2 : (0:ℝ) < 2 ^ (4 * k) := by positivity
        nlinarith
      refine ⟨k + j, by omega, fun x h1 h2 h3 => ?_⟩
      rw [← hMj]
      rcases le_or_gt x (x₁ + (m + 2) * σ) with hx | hx
      · exact (hεM x h1 hx h3).trans hε1
      · -- one stretch further
        push_cast at h2
        have hm0 : (0:ℝ) ≤ m := Nat.cast_nonneg m
        have hx0 : x₁ ≤ x - 2 * σ := by nlinarith
        have hxb : x - 2 * σ ≤ b := by linarith
        have hz' := hz (k + j) (by omega) _ hx0 hxb
        rw [← hMj] at hz'
        have key := margin_step μG hs hsc hsi hB0 hB hME hM0 (x₀ := x - 2 * σ) hσ0 hσr
          (fun z h => (hz' z h).1) (fun z h => (hz' z h).2) (ε := ε) (by linarith) hn0
          (fun y h4 h5 => hεM y (hx0.trans h4) (by linarith) (by linarith))
        rw [sub_add_cancel] at key
        linarith
  obtain ⟨m, hm⟩ := exists_nat_gt ((b - x₁) / σ)
  obtain ⟨j, h1, h2⟩ := chain m
  refine ⟨j, h1, fun x hx hxb => h2 x hx ?_ hxb⟩
  rw [div_lt_iff₀ hσ0] at hm
  nlinarith

/-- **Zeros that keep a fixed distance are enough.**  Any compact group.  If up to the coupling `b` no
zero of the two partition functions of the box test comes closer than a fixed distance `r > 0` to a
real coupling, whatever the size of the box, then there is one box size that leaks at most 1 per cent
at every coupling from `0` to `b`. -/
theorem good_box_of_margin [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ}
    (hs : Continuous s) (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {b r : ℝ} (hr : 0 < r)
    (hz : ZerosKeepAway μG s b r) :
    ∃ L : ℕ, Even L ∧ 0 < L ∧ ∀ x : ℝ, 0 ≤ x → x ≤ b →
      boxDefect μG (fun g => x * s g) L ≤ 1 / 100 := by
  obtain ⟨k, -, h⟩ := good_box_spreads μG hs hsc hsi (L₀ := 2) (by decide) (by norm_num)
    (x₁ := 0) (b := b) hr (by rw [boxDefect_zero]; norm_num) 0
    (fun k _ x h1 h2 => hz _ (Even.mul_left (by decide) _) (by positivity) x h1 h2)
  exact ⟨2 ^ k * 2, Even.mul_left (by decide) _, by positivity, h⟩

/-- **A material can only let go where zeros close in.**  Any compact group.  The box of size `L₀`
passes at the coupling `x₁`, and at some higher coupling `b` none of the sizes `2^k L₀` passes.  Then
there is a first coupling `βc` at which none of them passes, one of them passes at every coupling
between `x₁` and `βc`, and at `βc` zeros close in: within any distance `r` of `βc`, for sizes as large
as you like, one of the two partition functions of the test has a zero. -/
theorem lets_go_only_where_zeros_close_in [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ}
    (hs : Continuous s) (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {L₀ : ℕ} (hL : Even L₀)
    (hL0 : 0 < L₀) {x₁ b : ℝ} (hxb : x₁ ≤ b)
    (h0 : boxDefect μG (fun g => x₁ * s g) L₀ < 1 / 50)
    (hb : ∀ k : ℕ, 1 / 50 ≤ boxDefect μG (fun g => b * s g) (2 ^ k * L₀)) :
    ∃ βc : ℝ, x₁ < βc ∧ βc ≤ b ∧
      (∀ x, x₁ ≤ x → x < βc → ∃ k : ℕ, boxDefect μG (fun g => x * s g) (2 ^ k * L₀) < 1 / 50) ∧
      (∀ k : ℕ, 1 / 50 ≤ boxDefect μG (fun g => βc * s g) (2 ^ k * L₀)) ∧
      ∀ r : ℝ, 0 < r → ∀ k₀ : ℕ, ∃ k, k₀ ≤ k ∧ ¬ ClearOfZeros μG s (2 ^ k * L₀) r βc := by
  set S : Set ℝ := {x | x₁ ≤ x ∧ ∀ k : ℕ, 1 / 50 ≤ boxDefect μG (fun g => x * s g) (2 ^ k * L₀)}
    with hS
  have hne : S.Nonempty := ⟨b, hxb, hb⟩
  have hbd : BddBelow S := ⟨x₁, fun x hx => hx.1⟩
  have hcl : IsClosed S := by
    have : S = Set.Ici x₁ ∩ ⋂ k : ℕ,
        {x | 1 / 50 ≤ boxDefect μG (fun g => x * s g) (2 ^ k * L₀)} := by
      ext x; simp [hS]
    rw [this]
    exact isClosed_Ici.inter (isClosed_iInter fun k =>
      isClosed_le continuous_const (boxDefect_coupling_cont μG hs _))
  have hmem : sInf S ∈ S := hcl.csInf_mem hne hbd
  set βc := sInf S with hβc
  have hlt : x₁ < βc := by
    refine lt_of_le_of_ne hmem.1 fun h => ?_
    have := hmem.2 0
    rw [← h, pow_zero, one_mul] at this
    linarith
  have hbelow : ∀ x, x₁ ≤ x → x < βc →
      ∃ k : ℕ, boxDefect μG (fun g => x * s g) (2 ^ k * L₀) < 1 / 50 := by
    intro x h1 h2
    by_contra hcon
    push Not at hcon
    exact absurd (csInf_le hbd ⟨h1, hcon⟩) (not_le.mpr h2)
  refine ⟨βc, hlt, csInf_le hbd ⟨hxb, hb⟩, hbelow, hmem.2, fun r hr k₀ => ?_⟩
  by_contra hcon
  push Not at hcon
  -- a coupling just below, where some size passes
  set x₂ := max x₁ (βc - r / 2) with hx₂
  have h1 : x₁ ≤ x₂ := le_max_left _ _
  have h2 : x₂ < βc := max_lt hlt (by linarith)
  have h3 : βc - r / 2 ≤ x₂ := le_max_right _ _
  obtain ⟨k₂, hk₂⟩ := hbelow x₂ h1 h2
  obtain ⟨k, -, hk⟩ := good_box_spreads μG hs hsc hsi (L₀ := 2 ^ k₂ * L₀) (hL.mul_left _)
    (by positivity) (x₁ := x₂) (b := βc) (r := r / 2) (by linarith) hk₂ k₀ (by
      intro k hk x a1 a2 z hz
      rw [← mul_assoc, ← pow_add]
      refine hcon (k + k₂) (by omega) z ?_
      rw [mem_ball] at hz ⊢
      have : dist (x:ℂ) (βc:ℂ) ≤ r / 2 := by
        rw [Complex.dist_eq, ← Complex.ofReal_sub, Complex.norm_real, Real.norm_eq_abs, abs_le]
        constructor <;> linarith
      linarith [dist_triangle z (x:ℂ) (βc:ℂ)])
  have h5 := hk βc h2.le le_rfl
  have h6 := hmem.2 (k + k₂)
  rw [← mul_assoc, ← pow_add] at h5
  linarith

end Chain

/-- What one good box of size `L` gives for `SU(n)` at the coupling `β`: the pull at every distance,
and the gap in every large box. -/
def HeldAt (n : ℕ) [NeZero n] (β : ℝ) (L : ℕ) : Prop :=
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
        ≤ 4 * MF * MH * Real.exp (-(m * t)))

theorem heldAt_of_box (n : ℕ) [NeZero n] (hn : 2 ≤ n) {β : ℝ} {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (h : boxDefect (haarSU n) (wilson n β) L < 1 / 50) : HeldAt n β L :=
  ⟨SU_pair_everywhere n hn β hL hL0 h, SU_gap_everywhere n β hL hL0 h⟩

lemma wilson_mul (n : ℕ) [NeZero n] (β : ℝ) : wilson n β = fun g => β * wilson n 1 g := by
  funext g; unfold wilson; ring

/-- **Color with a margin is held.**  `SU(n)`, Wilson's action.  If up to the coupling `b` no zero of
the box partition functions comes closer than a fixed distance to a real coupling, whatever the size
of the box, then one box size `L` serves for all couplings from `0` to `b`: at each of them static
phases are held at every distance, and any two readings of the space links, each on one slice, lose
touch in every box of side `2^(k+1) L`. -/
theorem color_held_of_margin (n : ℕ) [NeZero n] (hn : 2 ≤ n) {b r : ℝ} (hr : 0 < r)
    (hz : ZerosKeepAway (haarSU n) (wilson n 1) b r) :
    ∃ L : ℕ, 0 < L ∧ ∀ β : ℝ, 0 ≤ β → β ≤ b → HeldAt n β L := by
  obtain ⟨L, h1, h2, h3⟩ := good_box_of_margin (haarSU n) (wilson_cont n 1) (wilson_class n 1)
    (wilson_inv n 1) hr hz
  refine ⟨L, h2, fun β hβ hb => heldAt_of_box n hn h1 h2 ?_⟩
  have := h3 β hβ hb
  rw [wilson_mul]; linarith

/-- **Color is held at every coupling, or zeros close in on a coupling below which it is held.**  `SU(n)`,
Wilson's action, no hypothesis.  Either there is a box size for every coupling at which color is held
(`HeldAt`); or there is a coupling `βc > 0` with that true at every coupling below it, and within any
distance of `βc`, for boxes as large as you like, a box partition function has a zero.  Both can be true
at once, and zeros may close in lower down as well. -/
theorem color_held_or_zeros_close_in (n : ℕ) [NeZero n] (hn : 2 ≤ n) :
    (∀ β : ℝ, 0 ≤ β → ∃ L : ℕ, 0 < L ∧ HeldAt n β L) ∨
    ∃ βc : ℝ, 0 < βc ∧ (∀ β : ℝ, 0 ≤ β → β < βc → ∃ L : ℕ, 0 < L ∧ HeldAt n β L) ∧
      ∀ r : ℝ, 0 < r → ∀ N : ℕ, ∃ L : ℕ, N ≤ L ∧
        ¬ ClearOfZeros (haarSU n) (wilson n 1) L r βc := by
  by_cases hall : ∀ β : ℝ, 0 ≤ β →
      ∃ k : ℕ, boxDefect (haarSU n) (fun g => β * wilson n 1 g) (2 ^ k * 2) < 1 / 50
  · left
    intro β hβ
    obtain ⟨k, hk⟩ := hall β hβ
    exact ⟨2 ^ k * 2, by positivity,
      heldAt_of_box n hn (Even.mul_left (by decide) _) (by positivity) (by rw [wilson_mul]; exact hk)⟩
  · right
    push Not at hall
    obtain ⟨b, hb0, hb⟩ := hall
    obtain ⟨βc, h1, -, h2, -, h3⟩ := lets_go_only_where_zeros_close_in (haarSU n) (wilson_cont n 1)
      (wilson_class n 1) (wilson_inv n 1) (L₀ := 2) (by decide) (by norm_num) (x₁ := 0) hb0
      (by rw [boxDefect_zero]; norm_num) hb
    refine ⟨βc, h1, fun β hβ hlt => ?_, fun r hr N => ?_⟩
    · obtain ⟨k, hk⟩ := h2 β hβ hlt
      exact ⟨2 ^ k * 2, by positivity, heldAt_of_box n hn (Even.mul_left (by decide) _)
        (by positivity) (by rw [wilson_mul]; exact hk)⟩
    · obtain ⟨k, hk, h⟩ := h3 r hr N
      refine ⟨2 ^ k * 2, ?_, h⟩
      have : k < 2 ^ k := Nat.lt_two_pow_self
      omega

/-- **For the count of three alone the zeros do close in.**  There is a coupling `βc` between `0` and
`5` such that, within any distance of `βc` and for boxes as large as you like, a box partition
function has a zero.  Below `βc` some box passes; at `βc` none of the sizes `2, 4, 8, ...` does. -/
theorem count_of_three_zeros_close_in :
    ∃ βc : ℝ, 0 < βc ∧ βc ≤ 5 ∧
      (∀ β : ℝ, 0 ≤ β → β < βc → ∃ k : ℕ, boxDefect haarCount3 (wilson3 β) (2 ^ k * 2) < 1 / 50) ∧
      (∀ k : ℕ, 1 / 50 ≤ boxDefect haarCount3 (wilson3 βc) (2 ^ k * 2)) ∧
      ∀ r : ℝ, 0 < r → ∀ N : ℕ, ∃ L : ℕ, N ≤ L ∧
        ¬ ClearOfZeros haarCount3 (wilson3 1) L r βc := by
  have := inv_invariant haarCount3
  have e : ∀ β, wilson3 β = fun g => β * wilson3 1 g := by
    intro β; funext g; unfold wilson3; ring
  obtain ⟨βc, h1, h2, h3, h4, h5⟩ := lets_go_only_where_zeros_close_in haarCount3 (s := wilson3 1)
    continuous_of_discreteTopology (fun g h => by rw [mul_comm h g, mul_inv_cancel_right])
    (fun g => by rw [wilson3_eq]; unfold bend; simp) (L₀ := 2) (by decide) (by norm_num)
    (x₁ := 0) (b := 5) (by norm_num) (by rw [boxDefect_zero]; norm_num) (fun k => by
      rw [← e]
      exact (count_of_three_lets_go (β := 5) le_rfl).2 _ (Even.mul_left (by decide) _)
        (by positivity))
  refine ⟨βc, h1, h2, fun β hβ hlt => ?_, fun k => ?_, fun r hr N => ?_⟩
  · rw [e]; exact h3 β hβ hlt
  · rw [e]; exact h4 k
  · obtain ⟨k, hk, h⟩ := h5 r hr N
    refine ⟨2 ^ k * 2, ?_, h⟩
    have : k < 2 ^ k := Nat.lt_two_pow_self
    omega

/-! ## The first coupling at which zeros close in

By a reader of the audit thread, also Claude (`independent-audit/confinement-lean-2026-12-30`). -/

section First

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
  [CompactSpace G] [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  (μG : Measure G) [IsProbabilityMeasure μG]

/-- Zeros close in on the coupling `x` along the sizes `2^k L₀`: within any distance of it there are zeros
for boxes as large as you like. -/
def CloseIn (s : G → ℝ) (L₀ : ℕ) (x : ℝ) : Prop :=
  ∀ r : ℝ, 0 < r → ∀ k₀ : ℕ, ∃ k, k₀ ≤ k ∧ ¬ ClearOfZeros μG s (2 ^ k * L₀) r x

lemma clear_near {s : G → ℝ} {L : ℕ} {r x y : ℝ} (h : ClearOfZeros μG s L r x)
    (hy : |y - x| < r / 2) : ClearOfZeros μG s L (r / 2) y := by
  intro z hz
  refine h z ?_
  rw [mem_ball] at hz ⊢
  have : dist (y:ℂ) (x:ℂ) < r / 2 := by
    rw [Complex.dist_eq, ← Complex.ofReal_sub, Complex.norm_real]; exact hy
  linarith [dist_triangle z (y:ℂ) (x:ℂ)]

lemma closeIn_closed (s : G → ℝ) (L₀ : ℕ) : IsClosed {x | CloseIn μG s L₀ x} := by
  rw [← isOpen_compl_iff, Metric.isOpen_iff]
  intro x hx
  simp only [Set.mem_compl_iff, Set.mem_ofPred_eq, CloseIn] at hx
  push Not at hx
  obtain ⟨r, hr, k₀, h⟩ := hx
  refine ⟨r / 2, by linarith, fun y hy hc => ?_⟩
  obtain ⟨k, hk, hn⟩ := hc (r / 2) (by linarith) k₀
  exact hn (clear_near μG (h k hk) (by rwa [mem_ball, Real.dist_eq] at hy))

/-- where zeros close in nowhere on a closed stretch, one distance serves for all of it -/
lemma uniform_margin {s : G → ℝ} {L₀ : ℕ} {a b : ℝ}
    (h : ∀ x, a ≤ x → x ≤ b → ¬ CloseIn μG s L₀ x) :
    ∃ r : ℝ, 0 < r ∧ ∃ k₀ : ℕ, ∀ k, k₀ ≤ k → ∀ x : ℝ, a ≤ x → x ≤ b →
      ClearOfZeros μG s (2 ^ k * L₀) r x := by
  have key : ∃ r : ℝ, 0 < r ∧ ∃ k₀ : ℕ, ∀ k, k₀ ≤ k → ∀ x ∈ Set.Icc a b,
      ClearOfZeros μG s (2 ^ k * L₀) r x := by
    refine (isCompact_Icc (a := a) (b := b)).induction_on
      (p := fun S => ∃ r : ℝ, 0 < r ∧ ∃ k₀ : ℕ, ∀ k, k₀ ≤ k → ∀ x ∈ S,
        ClearOfZeros μG s (2 ^ k * L₀) r x) ?_ ?_ ?_ ?_
    · exact ⟨1, one_pos, 0, fun _ _ x hx => hx.elim⟩
    · rintro S T hST ⟨r, hr, k₀, H⟩
      exact ⟨r, hr, k₀, fun k hk x hx => H k hk x (hST hx)⟩
    · rintro S T ⟨r, hr, k₀, H⟩ ⟨r', hr', k₀', H'⟩
      refine ⟨min r r', lt_min hr hr', max k₀ k₀', fun k hk x hx z hz => ?_⟩
      rcases hx with hx | hx
      · exact H k ((le_max_left _ _).trans hk) x hx z (ball_subset_ball (min_le_left _ _) hz)
      · exact H' k ((le_max_right _ _).trans hk) x hx z (ball_subset_ball (min_le_right _ _) hz)
    · intro x hx
      have h1 := h x hx.1 hx.2
      simp only [CloseIn] at h1
      push Not at h1
      obtain ⟨r, hr, k₀, H⟩ := h1
      refine ⟨ball x (r / 2), mem_nhdsWithin_of_mem_nhds (ball_mem_nhds x (by linarith)),
        r / 2, by linarith, k₀, fun k hk y hy => clear_near μG (H k hk) ?_⟩
      rwa [mem_ball, Real.dist_eq] at hy
  obtain ⟨r, hr, k₀, H⟩ := key
  exact ⟨r, hr, k₀, fun k hk x h1 h2 => H k hk x ⟨h1, h2⟩⟩

/-- **The first coupling at which zeros close in.**  Any compact group, a box that passes at `x₁`.
Either zeros close in nowhere from `x₁` on, and up to every `b` one size passes on the whole stretch;
or there is a FIRST coupling at which zeros close in, and up to every `b` below it one size passes. -/
theorem first_zeros [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ}
    (hs : Continuous s) (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {L₀ : ℕ} (hL : Even L₀)
    (hL0 : 0 < L₀) {x₁ : ℝ} (h0 : boxDefect μG (fun g => x₁ * s g) L₀ < 1 / 50) :
    ((∀ x, x₁ ≤ x → ¬ CloseIn μG s L₀ x) ∧ ∀ b, ∃ k : ℕ, ∀ x, x₁ ≤ x → x ≤ b →
        boxDefect μG (fun g => x * s g) (2 ^ k * L₀) ≤ 1 / 100) ∨
    ∃ βz : ℝ, x₁ ≤ βz ∧ CloseIn μG s L₀ βz ∧ (∀ x, x₁ ≤ x → x < βz → ¬ CloseIn μG s L₀ x) ∧
      ∀ b, b < βz → ∃ k : ℕ, ∀ x, x₁ ≤ x → x ≤ b →
        boxDefect μG (fun g => x * s g) (2 ^ k * L₀) ≤ 1 / 100 := by
  have go : ∀ b, (∀ x, x₁ ≤ x → x ≤ b → ¬ CloseIn μG s L₀ x) → ∃ k : ℕ, ∀ x, x₁ ≤ x → x ≤ b →
      boxDefect μG (fun g => x * s g) (2 ^ k * L₀) ≤ 1 / 100 := by
    intro b hb
    obtain ⟨r, hr, k₀, H⟩ := uniform_margin μG hb
    obtain ⟨k, -, hk⟩ := good_box_spreads μG hs hsc hsi hL hL0 hr h0 k₀ H
    exact ⟨k, hk⟩
  by_cases hall : ∀ x, x₁ ≤ x → ¬ CloseIn μG s L₀ x
  · exact Or.inl ⟨hall, fun b => go b fun x h1 _ => hall x h1⟩
  · right
    push Not at hall
    obtain ⟨c, hc1, hc2⟩ := hall
    set S : Set ℝ := Set.Ici x₁ ∩ {x | CloseIn μG s L₀ x} with hS
    have hbd : BddBelow S := ⟨x₁, fun x hx => hx.1⟩
    have hmem : sInf S ∈ S := (isClosed_Ici.inter (closeIn_closed μG s L₀)).csInf_mem
      ⟨c, hc1, hc2⟩ hbd
    have below : ∀ x, x₁ ≤ x → x < sInf S → ¬ CloseIn μG s L₀ x := fun x h1 h2 h3 =>
      absurd (csInf_le hbd ⟨h1, h3⟩) (not_le.mpr h2)
    exact ⟨sInf S, hmem.1, hmem.2, below, fun b hb => go b fun x h1 h2 =>
      below x h1 (h2.trans_lt hb)⟩

end First

/-- **The first coupling at which zeros close in, for color.**  `SU(n)`, Wilson's action, no hypothesis.
Color is held at every coupling, or there is a first coupling at which zeros close in, and below it color
is held.  Lean does not exclude that this coupling is `0`, though on paper it is not. -/
theorem color_first_zeros (n : ℕ) [NeZero n] (hn : 2 ≤ n) :
    (∀ β : ℝ, 0 ≤ β → ∃ L : ℕ, 0 < L ∧ HeldAt n β L) ∨
    ∃ βz : ℝ, 0 ≤ βz ∧ (∀ β : ℝ, 0 ≤ β → β < βz → ∃ L : ℕ, 0 < L ∧ HeldAt n β L) ∧
      CloseIn (haarSU n) (wilson n 1) 2 βz ∧
      ∀ β : ℝ, 0 ≤ β → β < βz → ¬ CloseIn (haarSU n) (wilson n 1) 2 β := by
  have hp : ∀ (β : ℝ) (k : ℕ), boxDefect (haarSU n) (fun g => β * wilson n 1 g) (2 ^ k * 2) ≤ 1 / 100 →
      ∃ L : ℕ, 0 < L ∧ HeldAt n β L := fun β k h =>
    ⟨2 ^ k * 2, by positivity, heldAt_of_box n hn (Even.mul_left (by decide) _) (by positivity)
      (by rw [wilson_mul]; linarith)⟩
  rcases first_zeros (haarSU n) (wilson_cont n 1) (wilson_class n 1) (wilson_inv n 1)
    (L₀ := 2) (by decide) (by norm_num) (x₁ := 0) (by rw [boxDefect_zero]; norm_num) with
    ⟨-, h⟩ | ⟨βz, h1, h2, h3, h4⟩
  · left
    intro β hβ
    obtain ⟨k, hk⟩ := h β
    exact hp β k (hk β hβ le_rfl)
  · right
    refine ⟨βz, h1, fun β hβ hlt => ?_, h2, h3⟩
    obtain ⟨k, hk⟩ := h4 β hlt
    exact hp β k (hk β hβ le_rfl)

end Confine
