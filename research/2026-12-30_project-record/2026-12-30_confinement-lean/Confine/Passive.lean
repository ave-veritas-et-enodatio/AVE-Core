import Confine.Rate
import Confine.Explicit

/-!
# The open step in the words of network theory: a way of speaking, and no step forward

Take the grid step `s` as a complex number, and let `f s` be a rate of dying off per grid step.  In network
theory a one-port whose impedance is analytic with a positive real part in the right half-plane is called
passive (positive-real, Brune 1931).  `PassiveIn f r` asks this in the disc `|s - r| < r` only, which is
weaker.  That disc touches the imaginary axis at `s = 0`, where the grid is infinitely fine.

* `passive_monotone`: then `f s (2r - s) / s` can only grow as `s` gets smaller.
* `half_is_kept`: on every finer grid at least half of `f r / r` is left.  If a rate stays above a passive
  function, that is half of what this floor gives in meters.  The rate itself can lie far above its floor and
  drop to it.
* `passive_everywhere_never_falls`: if `f` is passive in the whole right half-plane, nothing is lost.
* `gap_in_meters_tfae`, `pull_in_meters_tfae`, `open_step_tfae`: for color, one mass gap in meters for all fine
  grids is the same thing as a passive floor under the rates.  The same goes for the square root of the pull,
  and for one over the side of a passing box, which is the open statement of this folder.  **This says nothing
  new about the open step.**  A straight line in the step is passive, and it will always do.
* `true_rate_not_passive`: that the rate itself is passive is a stronger claim.  In the textbook's step it is
  false if the textbook's next term is right (`textbook_rate_not_passive`).

Is there a reason for passivity, as a network without a battery has one?

* `level_passive`: for each energy level by itself there is, in the coupling `β`.  With continuous time the
  electric energy of the grid goes like `1/β` and the magnetic energy like `β` (Kogut and Susskind 1975), as
  capacitors and inductors go with the frequency.  Then every level is passive in `β` in the whole right
  half-plane.
* `splitting_not_passive`: a rate of dying off is the difference of two levels, and there the reason stops.  Two
  coupled modes without a battery can have a splitting that is not passive.  By numbers that already happens in
  one cell of the grid, for two phases and for three (`checks/one_cell.py`).
* `rate_not_passive_in_stiffness`: for color it has to stop, if the textbook's step is right.  A rate that is
  passive in `β` in the whole right half-plane cannot fall faster than `1/β`.

So what is missing is a reason that reaches out to the line of `Rate` and no further.  That line, on which the
textbook's step has turned by 90 degrees, is 't Hooft's (1979).  Here it is the imaginary axis of `s`.

The extra energy of a second resting state goes like a higher power of the step, and no such power is passive
(`power_not_passive`).  That alone says nothing about the signal.

Not new: the first part is the Schwarz lemma (Harnack's inequality), and for networks Richards' theorem of 1947.
`in_meters_tfae` (its second line), `true_rate_not_passive` and `textbook_rate_not_passive` are due to a reader
of the independent check, who found that the word "passive" does no work in the restatements.  No color grid is
run at a complex step: "passive" is a property of the function, and not of a device.
-/

open Metric Filter
open scoped Topology

namespace Confine

section Harnack

/-- **Harnack's inequality from below.**  An analytic function with a real part `≥ 0` in a disc keeps at
least the share `(R - d) / (R + d)` of its value at the center, `d` away from it. -/
lemma harnack_low {f : ℂ → ℂ} {c : ℂ} {R : ℝ} (hf : DifferentiableOn ℂ f (ball c R))
    (hp : ∀ z ∈ ball c R, 0 ≤ (f z).re) {z : ℂ} (hz : z ∈ ball c R) :
    (R - dist z c) / (R + dist z c) * (f c).re ≤ (f z).re := by
  have hd : dist z c < R := hz
  have hR : 0 < R := dist_nonneg.trans_lt hd
  have hc : c ∈ ball c R := mem_ball_self hR
  have hd0 : 0 ≤ dist z c := dist_nonneg
  rcases (hp c hc).eq_or_lt with h0 | hA
  · rw [← h0, mul_zero]; exact hp z hz
  set A : ℝ := (f c).re with hAdef
  -- the quotient that the Schwarz lemma is about
  set g : ℂ → ℂ := fun w => (f w - f c) / (f w + (starRingEnd ℂ) (f c)) with hg
  have den : ∀ w ∈ ball c R, f w + (starRingEnd ℂ) (f c) ≠ 0 := by
    intro w hw h
    have := congrArg Complex.re h
    simp only [Complex.add_re, Complex.conj_re, Complex.zero_re] at this
    linarith [hp w hw]
  have sq : ∀ w : ℂ, ‖f w + (starRingEnd ℂ) (f c)‖ ^ 2 - ‖f w - f c‖ ^ 2 = 4 * (f w).re * A := by
    intro w
    rw [← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq, Complex.normSq_apply,
      Complex.normSq_apply]
    simp only [Complex.add_re, Complex.add_im, Complex.sub_re, Complex.sub_im, Complex.conj_re,
      Complex.conj_im, hAdef]
    ring
  have hgc : g c = 0 := by simp [hg]
  have maps : Set.MapsTo g (ball c R) (closedBall (g c) 1) := by
    intro w hw
    rw [hgc, mem_closedBall, dist_zero_right, hg]
    simp only
    rw [norm_div, div_le_one (norm_pos_iff.mpr (den w hw))]
    have h1 := sq w
    have h2 : 0 ≤ 4 * (f w).re * A := by have := hp w hw; positivity
    exact le_of_sq_le_sq (by linarith) (norm_nonneg _)
  have hgd : DifferentiableOn ℂ g (ball c R) :=
    (hf.sub_const _).div (hf.add_const _) den
  have key := Complex.dist_le_div_mul_dist_of_mapsTo_ball hgd maps hz
  rw [hgc, dist_zero_right, hg] at key
  simp only at key
  rw [norm_div, div_le_iff₀ (norm_pos_iff.mpr (den z hz))] at key
  set k : ℝ := 1 / R * dist z c with hk
  have hk0 : 0 ≤ k := by positivity
  have hk1 : k < 1 := by rw [hk, one_div, inv_mul_lt_one₀ hR]; exact hd
  -- drop the imaginary part
  have h1 := sq z
  have h2 : ‖f z - f c‖ ^ 2 ≤ k ^ 2 * ‖f z + (starRingEnd ℂ) (f c)‖ ^ 2 := by
    rw [← mul_pow]; exact pow_le_pow_left₀ (norm_nonneg _) key 2
  have h3 : ((f z).re + A) ^ 2 ≤ ‖f z + (starRingEnd ℂ) (f c)‖ ^ 2 := by
    rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
    simp only [Complex.add_re, Complex.add_im, Complex.conj_re, Complex.conj_im]
    nlinarith [mul_self_nonneg ((f z).im + -(f c).im)]
  have h4 : ((f z).re - A) ^ 2 ≤ (k * ((f z).re + A)) ^ 2 := by
    have e : (1 - k ^ 2) * ((f z).re + A) ^ 2 ≤ (1 - k ^ 2) * ‖f z + (starRingEnd ℂ) (f c)‖ ^ 2 :=
      mul_le_mul_of_nonneg_left h3 (by nlinarith)
    nlinarith
  have hu := hp z hz
  have h5 : A - (f z).re ≤ k * ((f z).re + A) := by
    have := abs_le.mp (abs_le_of_sq_le_sq h4 (by positivity))
    linarith [this.1]
  have h6 : (1 - k) * A ≤ (f z).re * (1 + k) := by nlinarith
  have e1 : (R - dist z c) / (R + dist z c) = (1 - k) / (1 + k) := by
    rw [hk]; field_simp
  rw [e1, div_mul_eq_mul_div, div_le_iff₀ (by linarith)]
  exact h6

end Harnack

section Passive

/-- `f`, read as a function of the complex grid step `s`, is **passive** in the disc `|s - r| < r`: it is
analytic there, and its real part is never negative.  The disc touches the imaginary axis at `s = 0`. -/
def PassiveIn (f : ℂ → ℂ) (r : ℝ) : Prop :=
  DifferentiableOn ℂ f (ball (r : ℂ) r) ∧ ∀ s ∈ ball (r : ℂ) r, 0 ≤ (f s).re

lemma mem_disc {r : ℝ} (hr : 0 < r) {s : ℂ} :
    s ∈ ball (r : ℂ) r ↔ Complex.normSq s < 2 * r * s.re := by
  rw [mem_ball, dist_eq_norm, ← sq_lt_sq₀ (norm_nonneg _) hr.le, ← Complex.normSq_eq_norm_sq,
    Complex.normSq_apply, Complex.normSq_apply]
  simp only [Complex.sub_re, Complex.ofReal_re, Complex.sub_im, Complex.ofReal_im, sub_zero]
  constructor <;> intro h <;> nlinarith

/-- **As the grid gets finer, `f s (2r - s) / s` can only grow.**  This is the sharp form for the disc. -/
theorem passive_monotone {f : ℂ → ℂ} {r : ℝ} (hf : PassiveIn f r) {s t : ℝ} (hs : 0 < s) (hst : s ≤ t)
    (ht : t < 2 * r) : (f t).re * ((2 * r - t) / t) ≤ (f s).re * ((2 * r - s) / s) := by
  have ht0 : 0 < t := hs.trans_le hst
  have hr : 0 < r := by linarith
  have hs2 : s < 2 * r := hst.trans_lt ht
  -- in the variable `1/s` the disc is a half-plane
  set q : ℝ := (2 * r - t) / (2 * r * t) with hq
  set p : ℝ := (2 * r - s) / (2 * r * s) with hp
  have hq0 : 0 < q := div_pos (by linarith) (by positivity)
  have hp0 : 0 < p := div_pos (by linarith) (by positivity)
  have hqp : q ≤ p := by
    rw [hq, hp, div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith [mul_le_mul_of_nonneg_left hst (by positivity : 0 ≤ 4 * r ^ 2)]
  have et : 1 / (2 * r) + q = 1 / t := by rw [hq]; field_simp; ring
  have es : 1 / (2 * r) + p = 1 / s := by rw [hp]; field_simp; ring
  set u : ℂ → ℂ := fun z => ((1 / (2 * r) : ℝ) : ℂ) + (q : ℂ) * ((1 + z) / (1 - z)) with hu
  have den : ∀ z ∈ ball (0 : ℂ) 1, (1 : ℂ) - z ≠ 0 := by
    intro z hz h
    have h1 : z = 1 := (sub_eq_zero.mp h).symm
    rw [h1, mem_ball, dist_zero_right] at hz
    simp at hz
  have ure : ∀ z ∈ ball (0 : ℂ) 1, 1 / (2 * r) < (u z).re := by
    intro z hz
    have hz1 : ‖z‖ < 1 := by simpa using hz
    have hn : 0 < Complex.normSq (1 - z) := Complex.normSq_pos.mpr (den z hz)
    have h1 : Complex.normSq z < 1 := by
      rw [Complex.normSq_eq_norm_sq]; nlinarith [norm_nonneg z]
    have h2 : ((1 + z) / (1 - z)).re = (1 - Complex.normSq z) / Complex.normSq (1 - z) := by
      rw [Complex.div_re, ← add_div]
      congr 1
      rw [Complex.normSq_apply]
      simp only [Complex.add_re, Complex.one_re, Complex.sub_re, Complex.add_im, Complex.one_im,
        Complex.sub_im]
      ring
    simp only [hu, Complex.add_re, Complex.ofReal_re, Complex.re_ofReal_mul]
    rw [h2]
    have : 0 < q * ((1 - Complex.normSq z) / Complex.normSq (1 - z)) :=
      mul_pos hq0 (div_pos (by linarith) hn)
    linarith
  have une : ∀ z ∈ ball (0 : ℂ) 1, u z ≠ 0 := by
    intro z hz h
    have h1 := ure z hz
    rw [h, Complex.zero_re] at h1
    have : 0 < 1 / (2 * r) := by positivity
    linarith
  have maps : ∀ z ∈ ball (0 : ℂ) 1, (u z)⁻¹ ∈ ball (r : ℂ) r := by
    intro z hz
    have hn : 0 < Complex.normSq (u z) := Complex.normSq_pos.mpr (une z hz)
    rw [mem_disc hr, Complex.normSq_inv, Complex.inv_re, ← mul_div_assoc, inv_eq_one_div]
    refine div_lt_div_of_pos_right ?_ hn
    have := ure z hz
    rw [div_lt_iff₀ (by positivity)] at this
    linarith
  have ud : DifferentiableOn ℂ (fun z => (u z)⁻¹) (ball 0 1) := by
    intro z hz
    refine DifferentiableAt.differentiableWithinAt ?_
    refine DifferentiableAt.inv ?_ (une z hz)
    have := den z hz
    simp only [hu]
    fun_prop (disch := assumption)
  set x : ℝ := (p - q) / (p + q) with hx
  have hx0 : 0 ≤ x := div_nonneg (by linarith) (by positivity)
  have hx1 : x < 1 := by rw [hx, div_lt_one (by positivity)]; linarith
  have xm : (x : ℂ) ∈ ball (0 : ℂ) 1 := by
    rw [mem_ball, dist_zero_right, Complex.norm_real, Real.norm_of_nonneg hx0]; exact hx1
  have key := harnack_low (f := fun z => f (u z)⁻¹) (hf.1.comp ud maps)
    (fun z hz => hf.2 _ (maps z hz)) xm
  have e0 : (u 0)⁻¹ = (t : ℂ) := by
    simp only [hu, add_zero, sub_zero, div_one, mul_one]
    rw [← Complex.ofReal_add, et, ← Complex.ofReal_inv, one_div, inv_inv]
  have ex : (1 + x) / (1 - x) = p / q := by
    have h1 : 1 - x ≠ 0 := by linarith
    rw [div_eq_div_iff h1 hq0.ne', hx]
    field_simp
    ring
  have e1 : (u x)⁻¹ = (s : ℂ) := by
    simp only [hu]
    rw [show ((1 : ℂ) + (x : ℂ)) / (1 - (x : ℂ)) = (((1 + x) / (1 - x) : ℝ) : ℂ) by push_cast; ring, ex,
      ← Complex.ofReal_mul, ← Complex.ofReal_add, mul_div_cancel₀ _ hq0.ne', es, ← Complex.ofReal_inv,
      one_div, inv_inv]
  rw [e0, e1, dist_zero_right, Complex.norm_real, Real.norm_of_nonneg hx0] at key
  have e2 : (1 - x) / (1 + x) = q / p := by
    have h1 : 1 + x ≠ 0 := by linarith
    rw [div_eq_div_iff h1 hp0.ne', hx]
    field_simp
    ring
  rw [e2, div_mul_eq_mul_div, div_le_iff₀ hp0] at key
  have f1 : (2 * r - t) / t = 2 * r * q := by rw [hq]; field_simp
  have f2 : (2 * r - s) / s = 2 * r * p := by rw [hp]; field_simp
  rw [f1, f2]
  nlinarith

/-- **At least half of it is kept.**  Let `f` be passive in the disc `|s - r| < r`.  Then on every finer
grid, `0 < s ≤ r`, `f s` is at least half of `f r / r`, what `f` gives in meters at the step `r`, times the
step `s`. -/
theorem half_is_kept {f : ℂ → ℂ} {r : ℝ} (hf : PassiveIn f r) {s : ℝ} (hs : 0 < s) (hsr : s ≤ r) :
    (f r).re / (2 * r) * s ≤ (f s).re := by
  have hr : 0 < r := hs.trans_le hsr
  have h := passive_monotone hf hs hsr (by linarith)
  have e : (2 * r - r) / r = 1 := by field_simp; ring
  rw [e, mul_one] at h
  have hfs : 0 ≤ (f s).re := hf.2 _ (by
    rw [mem_disc hr, Complex.normSq_ofReal, Complex.ofReal_re]; nlinarith)
  rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
  rw [← mul_div_assoc, le_div_iff₀ hs] at h
  nlinarith

/-- **Passive in the whole right half-plane: nothing is lost.**  Then `f s / s`, what `f` gives in meters,
never falls as the grid gets finer. -/
theorem passive_everywhere_never_falls {f : ℂ → ℂ} (hd : DifferentiableOn ℂ f {s | 0 < s.re})
    (hp : ∀ s : ℂ, 0 < s.re → 0 ≤ (f s).re) {s t : ℝ} (hs : 0 < s) (hst : s ≤ t) :
    (f t).re / t ≤ (f s).re / s := by
  have ht0 : 0 < t := hs.trans_le hst
  have all : ∀ r : ℝ, 0 < r → PassiveIn f r := by
    intro r hr
    have sub : ∀ z ∈ ball (r : ℂ) r, 0 < z.re := by
      intro z hz
      rw [mem_disc hr] at hz
      have := Complex.normSq_nonneg z
      by_contra h
      push Not at h
      nlinarith
    exact ⟨hd.mono sub, fun z hz => hp z (sub z hz)⟩
  have hfs : 0 ≤ (f s).re := hp s (by simpa using hs)
  -- for every larger disc
  have h1 : ∀ r : ℝ, t < r → (f t).re / t * (1 - t / (2 * r)) ≤ (f s).re / s := by
    intro r hr
    have hr0 : 0 < r := ht0.trans hr
    have h := passive_monotone (all r hr0) hs hst (by linarith)
    have e1 : (f t).re * ((2 * r - t) / t) = 2 * r * ((f t).re / t * (1 - t / (2 * r))) := by field_simp
    have e2 : (f s).re * ((2 * r - s) / s) = 2 * r * ((f s).re / s * (1 - s / (2 * r))) := by field_simp
    rw [e1, e2] at h
    refine (le_of_mul_le_mul_left h (by positivity)).trans ?_
    exact mul_le_of_le_one_right (by positivity) (by
      have : 0 ≤ s / (2 * r) := by positivity
      linarith)
  have lim : Tendsto (fun r : ℝ => (f t).re / t * (1 - t / (2 * r))) atTop (𝓝 ((f t).re / t)) := by
    have h2 : Tendsto (fun r : ℝ => t / (2 * r)) atTop (𝓝 0) :=
      tendsto_const_nhds.div_atTop (tendsto_id.const_mul_atTop (by norm_num))
    simpa using (h2.const_sub 1).const_mul ((f t).re / t)
  exact le_of_tendsto lim ((eventually_gt_atTop t).mono h1)

/-- the textbook's law, a rate of `m × step`, is passive in every such disc: an inductor -/
lemma inductor_passive {m : ℝ} (hm : 0 ≤ m) (r : ℝ) : PassiveIn (fun s => m * s) r := by
  refine ⟨by fun_prop, fun z hz => ?_⟩
  have hr : 0 < r := by
    by_contra h
    push Not at h
    rw [ball_eq_empty.mpr h] at hz
    exact hz
  rw [mem_disc hr] at hz
  rw [Complex.re_ofReal_mul]
  have h1 := Complex.normSq_nonneg z
  refine mul_nonneg hm ?_
  by_contra h
  push Not at h
  nlinarith

/-- **No higher power is passive.**  An energy that goes like `s ^ k`, `k ≥ 2`, turns by more than a quarter
turn inside every such disc.  With `k = 4` this is the extra energy of a second resting state of the box. -/
theorem power_not_passive {k : ℕ} (hk : 2 ≤ k) {c r : ℝ} (hc : 0 < c) (hr : 0 < r) :
    ¬ PassiveIn (fun s => c * s ^ k) r := by
  intro h
  have hpi := Real.pi_pos
  have hk' : (2:ℝ) ≤ k := by exact_mod_cast hk
  have hk0 : (0:ℝ) < k := by linarith
  set θ : ℝ := 3 * Real.pi / (4 * k) with hθ
  have hθ0 : 0 < θ := by positivity
  have hθ1 : θ < Real.pi / 2 := by
    rw [hθ, div_lt_div_iff₀ (by positivity) (by norm_num)]
    nlinarith
  have hcos : 0 < Real.cos θ := Real.cos_pos_of_mem_Ioo ⟨by linarith, hθ1⟩
  have hcos1 : Real.cos θ ≤ 1 := Real.cos_le_one θ
  set ε : ℝ := r * Real.cos θ with hε
  have hε0 : 0 < ε := mul_pos hr hcos
  have hmem : (ε : ℂ) * Complex.exp (θ * Complex.I) ∈ ball (r : ℂ) r := by
    rw [mem_disc hr, Complex.normSq_mul, Complex.normSq_ofReal, Complex.normSq_eq_norm_sq,
      Complex.norm_exp_ofReal_mul_I, Complex.re_ofReal_mul, Complex.exp_ofReal_mul_I_re]
    have : ε * ε < 2 * (ε * ε) := by nlinarith [mul_pos hε0 hε0]
    calc ε * ε * 1 ^ 2 = ε * ε := by ring
      _ < 2 * (ε * ε) := this
      _ = 2 * r * (ε * Real.cos θ) := by rw [hε]; ring
  have h1 := h.2 _ hmem
  have e : ((ε : ℂ) * Complex.exp (θ * Complex.I)) ^ k
      = ((ε ^ k : ℝ) : ℂ) * Complex.exp (((3 * Real.pi / 4 : ℝ) : ℂ) * Complex.I) := by
    rw [mul_pow, ← Complex.exp_natCast_mul]
    congr 1
    · push_cast; ring
    · congr 1
      rw [hθ]; push_cast
      have : (k:ℂ) ≠ 0 := by exact_mod_cast hk0.ne'
      field_simp
  simp only at h1
  rw [e, Complex.re_ofReal_mul, Complex.re_ofReal_mul, Complex.exp_ofReal_mul_I_re] at h1
  have h2 : Real.cos (3 * Real.pi / 4) < 0 :=
    Real.cos_neg_of_pi_div_two_lt_of_lt (by linarith) (by linarith)
  have h3 : 0 < c * ε ^ k := by positivity
  nlinarith

end Passive

section Color

/-- `SU(n)`, Wilson's action at the coupling `β`: a static lone phase and its return at any distance `R` up to
half the box cost at least the pull `σ` times `R`, in boxes that grow with the time, from the time `ℓ₀` on.
This is the bound of `SU_pair_everywhere`. -/
def PullAtLeast (n : ℕ) [NeZero n] (β σ : ℝ) (ℓ₀ : ℕ) : Prop :=
  ∀ (i j ℓ w a R : ℕ), ℓ = 2 ^ j * ℓ₀ → w = 2 ^ (j + 4) * ℓ → a = 2 ^ (i + 2) * ℓ → 0 < R → 2 * R ≤ a →
    ∀ (h0 : 0 < a) (h1 : R < a) (y y' w₁ w₂ : Fin w),
      ‖pairCorr n β a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂‖
        ≤ 12 * (n:ℝ) ^ 2 * Real.exp (-(σ * R * ℓ))

lemma PullAtLeast.mono {n : ℕ} [NeZero n] {β σ σ' : ℝ} {ℓ₀ : ℕ} (h : PullAtLeast n β σ ℓ₀)
    (hσ : σ' ≤ σ) : PullAtLeast n β σ' ℓ₀ := by
  intro i j ℓ w a R hℓ hw ha hR0 hR h0 h1 y y' w₁ w₂
  refine (h i j ℓ w a R hℓ hw ha hR0 hR h0 h1 y y' w₁ w₂).trans ?_
  refine mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (neg_le_neg ?_)) (by positivity)
  exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hσ (Nat.cast_nonneg R))
    (Nat.cast_nonneg ℓ)

variable {step : ℝ → ℝ}

/-- **Half of the floor is kept.**  Three phases.  `step β` is the size of a grid step in meters.  From the
coupling `a` on, any two readings lose touch at least at the rate `f (step β)` per grid step, with one `f`
passive in the disc `|s - r| < r`.  Then at every coupling from `a` on whose step is `r` or less, one mass gap
in meters serves: half of `f r / r`. -/
theorem gap_in_meters_of_passive {f : ℂ → ℂ} {r a : ℝ} (hstep : ∀ β, a ≤ β → 0 < step β)
    (hf : PassiveIn f r)
    (h : ∀ β, a ≤ β → ∃ L : ℕ, 0 < L ∧ GapAtLeast 3 β (f (step β)).re L) :
    ∀ β, a ≤ β → step β ≤ r → ∃ L : ℕ, 0 < L ∧ GapAtLeast 3 β ((f r).re / (2 * r) * step β) L := by
  intro β hβ hr
  obtain ⟨L, hL, hgap⟩ := h β hβ
  exact ⟨L, hL, hgap.mono (half_is_kept hf (hstep β hβ) hr)⟩

/-- **"Passive" does no work here.**  `Q β x` says that some quantity of the fine grid at the coupling `β` is at
least `x`, and it stays true for smaller `x`.  Three ways to say one thing, on every fine grid:

1. it is at least a straight line in the grid step, the same line for all grids;
2. it is at least a passive function of the grid step, the same one for all grids;
3. it is at least a passive function of the grid step, which may differ from grid to grid, as long as it starts,
   at the step `r`, from at least one fixed value `m₀ > 0`.

The second line is due to a reader. -/
theorem in_meters_tfae (hstep : ∀ β, 1 ≤ β → 0 < step β) (hlim : Tendsto step atTop (𝓝 0))
    {Q : ℝ → ℝ → Prop} (hQ : ∀ β x y, 0 < y → y ≤ x → Q β x → Q β y) :
    [∃ m : ℝ, 0 < m ∧ ∃ a : ℝ, ∀ β, a ≤ β → Q β (m * step β),
     ∃ r : ℝ, 0 < r ∧ ∃ f : ℂ → ℂ, PassiveIn f r ∧ 0 < (f r).re ∧
       ∃ a : ℝ, ∀ β, a ≤ β → Q β (f (step β)).re,
     ∃ r m₀ : ℝ, 0 < r ∧ 0 < m₀ ∧ ∃ a : ℝ, ∀ β, a ≤ β →
       ∃ f : ℂ → ℂ, PassiveIn f r ∧ m₀ ≤ (f r).re ∧ Q β (f (step β)).re].TFAE := by
  tfae_have 1 → 2 := by
    rintro ⟨m, hm, a, h⟩
    refine ⟨1, one_pos, fun s => m * s, inductor_passive hm.le 1, by simpa using hm, a, fun β hβ => ?_⟩
    simp only
    rw [← Complex.ofReal_mul, Complex.ofReal_re]
    exact h β hβ
  tfae_have 2 → 3 := by
    rintro ⟨r, hr, f, hf, h0, a, h⟩
    exact ⟨r, (f r).re, hr, h0, a, fun β hβ => ⟨f, hf, le_rfl, h β hβ⟩⟩
  tfae_have 3 → 1 := by
    rintro ⟨r, m₀, hr, hm₀, a, h⟩
    obtain ⟨b, hb⟩ := eventually_atTop.mp (hlim.eventually (gt_mem_nhds hr))
    refine ⟨m₀ / (2 * r), by positivity, max (max a b) 1, fun β hβ => ?_⟩
    have h1 : a ≤ β := (le_max_left a b).trans ((le_max_left _ _).trans hβ)
    have h2 : b ≤ β := (le_max_right a b).trans ((le_max_left _ _).trans hβ)
    have hs := hstep β ((le_max_right _ _).trans hβ)
    obtain ⟨f, hf, hf0, hq⟩ := h β h1
    refine hQ β _ _ (by positivity) ?_ hq
    refine le_trans ?_ (half_is_kept hf hs (hb β h2).le)
    exact mul_le_mul_of_nonneg_right (div_le_div_of_nonneg_right hf0 (by positivity)) hs.le
  tfae_finish

/-- **One mass gap in meters, in network words.**  Three phases, and any size `step β > 0` of the grid step that
goes to zero as `β` grows.  One mass gap in meters serves all fine grids, in large enough boxes, if and only if
the rates of dying off have a passive floor, and then they have a straight one. -/
theorem gap_in_meters_tfae (hstep : ∀ β, 1 ≤ β → 0 < step β) (hlim : Tendsto step atTop (𝓝 0)) :
    [∃ m : ℝ, 0 < m ∧ ∃ a : ℝ, ∀ β, a ≤ β → ∃ L : ℕ, 0 < L ∧ GapAtLeast 3 β (m * step β) L,
     ∃ r : ℝ, 0 < r ∧ ∃ f : ℂ → ℂ, PassiveIn f r ∧ 0 < (f r).re ∧
       ∃ a : ℝ, ∀ β, a ≤ β → ∃ L : ℕ, 0 < L ∧ GapAtLeast 3 β (f (step β)).re L,
     ∃ r m₀ : ℝ, 0 < r ∧ 0 < m₀ ∧ ∃ a : ℝ, ∀ β, a ≤ β →
       ∃ f : ℂ → ℂ, PassiveIn f r ∧ m₀ ≤ (f r).re ∧
         ∃ L : ℕ, 0 < L ∧ GapAtLeast 3 β (f (step β)).re L].TFAE :=
  in_meters_tfae hstep hlim (Q := fun β x => ∃ L : ℕ, 0 < L ∧ GapAtLeast 3 β x L)
    fun _ _ _ _ hyx ⟨L, hL, h⟩ => ⟨L, hL, h.mono hyx⟩

/-- **One pull in meters, in network words.**  The pull goes with the square of the grid step, so it is its
square root that has the floor. -/
theorem pull_in_meters_tfae (hstep : ∀ β, 1 ≤ β → 0 < step β) (hlim : Tendsto step atTop (𝓝 0)) :
    [∃ m : ℝ, 0 < m ∧ ∃ a : ℝ, ∀ β, a ≤ β →
       ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ PullAtLeast 3 β ((m * step β) ^ 2) ℓ₀,
     ∃ r : ℝ, 0 < r ∧ ∃ f : ℂ → ℂ, PassiveIn f r ∧ 0 < (f r).re ∧
       ∃ a : ℝ, ∀ β, a ≤ β → ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ PullAtLeast 3 β ((f (step β)).re ^ 2) ℓ₀,
     ∃ r m₀ : ℝ, 0 < r ∧ 0 < m₀ ∧ ∃ a : ℝ, ∀ β, a ≤ β →
       ∃ f : ℂ → ℂ, PassiveIn f r ∧ m₀ ≤ (f r).re ∧
         ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ PullAtLeast 3 β ((f (step β)).re ^ 2) ℓ₀].TFAE :=
  in_meters_tfae hstep hlim (Q := fun β x => ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ PullAtLeast 3 β (x ^ 2) ℓ₀)
    fun _ _ _ hy hyx ⟨ℓ₀, hℓ, h⟩ => ⟨ℓ₀, hℓ, h.mono (pow_le_pow_left₀ hy.le hyx 2)⟩

/-- **The open step, in network words.**  Is there one box size in meters that leaks at most 1 per cent on every
fine grid (`GoodBoxOfFixedSize`)?  That is the same thing as a floor under one over the side of such a box, in
grid steps: a straight one, or a passive one, it makes no difference.  By `all_if_good_box` it gives one pull
and one mass gap, both in meters.  Nothing here shows the way back from those two to the box. -/
theorem open_step_tfae :
    [GoodBoxOfFixedSize twoLoopStep,
     ∃ m : ℝ, 0 < m ∧ ∃ a : ℝ, ∀ β, a ≤ β → ∃ L : ℕ, Even L ∧ 0 < L ∧
       m * twoLoopStep β ≤ 1 / L ∧ boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100,
     ∃ r : ℝ, 0 < r ∧ ∃ f : ℂ → ℂ, PassiveIn f r ∧ 0 < (f r).re ∧
       ∃ a : ℝ, ∀ β, a ≤ β → ∃ L : ℕ, Even L ∧ 0 < L ∧
         (f (twoLoopStep β)).re ≤ 1 / L ∧ boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100,
     ∃ r m₀ : ℝ, 0 < r ∧ 0 < m₀ ∧ ∃ a : ℝ, ∀ β, a ≤ β →
       ∃ f : ℂ → ℂ, PassiveIn f r ∧ m₀ ≤ (f r).re ∧ ∃ L : ℕ, Even L ∧ 0 < L ∧
         (f (twoLoopStep β)).re ≤ 1 / L ∧ boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100].TFAE := by
  have hstep : ∀ β, 1 ≤ β → 0 < twoLoopStep β := fun _ hβ => twoLoopStep_pos hβ
  have key := in_meters_tfae hstep twoLoopStep_lim (Q := fun β x => ∃ L : ℕ, Even L ∧ 0 < L ∧ x ≤ 1 / L ∧
      boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100)
    fun _ _ _ _ hyx ⟨L, h1, h2, h3, h4⟩ => ⟨L, h1, h2, hyx.trans h3, h4⟩
  tfae_have 1 → 2 := by
    rintro ⟨ℓ, β₀, H⟩
    have hℓ : 0 < ℓ := by
      obtain ⟨L, -, h2, h3, -⟩ := H (max β₀ 1) (le_max_left _ _)
      have : (0:ℝ) < L * twoLoopStep (max β₀ 1) :=
        mul_pos (Nat.cast_pos.mpr h2) (hstep _ (le_max_right _ _))
      linarith
    refine ⟨1 / ℓ, by positivity, β₀, fun β hβ => ?_⟩
    obtain ⟨L, h1, h2, h3, h4⟩ := H β hβ
    have hL : (0:ℝ) < L := Nat.cast_pos.mpr h2
    refine ⟨L, h1, h2, ?_, h4⟩
    rw [div_mul_eq_mul_div, one_mul, div_le_div_iff₀ hℓ hL]
    linarith
  tfae_have 2 → 1 := by
    rintro ⟨m, hm, a, H⟩
    refine ⟨1 / m, a, fun β hβ => ?_⟩
    obtain ⟨L, h1, h2, h3, h4⟩ := H β hβ
    have hL : (0:ℝ) < L := Nat.cast_pos.mpr h2
    refine ⟨L, h1, h2, ?_, h4⟩
    rw [le_div_iff₀ hL] at h3
    rw [le_div_iff₀ hm]
    linarith
  tfae_have 2 ↔ 3 := key.out 1 2
  tfae_have 3 ↔ 4 := key.out 2 3
  tfae_finish

end Color

section TheRateItself

variable {step : ℝ → ℝ}

/-- **The rate itself is a stronger claim.**  Let the rate per grid step be `M (1 + c/β + ...)` textbook steps
with `c > 0`.  Then no function that is passive in any disc, however small, agrees with it on the fine grids: a
passive function can lie above its limit only by a share that goes with the step itself, and `c/β` is far more.
Due to a reader. -/
theorem true_rate_not_passive {rate : ℝ → ℝ} {M c : ℝ} (hM : 0 < M) (hc : 0 < c)
    (hstep : ∀ β, 1 ≤ β → 0 < step β) (hlim : Tendsto step atTop (𝓝 0))
    (hfast : Tendsto (fun β => β * step β) atTop (𝓝 0))
    (h : Tendsto (fun β => β * (rate β / step β / M - 1)) atTop (𝓝 c)) :
    ¬ ∃ r : ℝ, 0 < r ∧ ∃ f : ℂ → ℂ, PassiveIn f r ∧ ∃ a : ℝ, ∀ β, a ≤ β → (f (step β)).re = rate β := by
  rintro ⟨r, hr, f, hf, a, hfa⟩
  -- the ratio goes to `M`
  have g1 : Tendsto (fun β => rate β / step β / M - 1) atTop (𝓝 0) := by
    have := h.mul tendsto_inv_atTop_zero
    rw [mul_zero] at this
    refine this.congr' ?_
    filter_upwards [eventually_gt_atTop 0] with β hβ
    field_simp
  -- on a fine grid it is above `M`, by `c/β`, and the slack of the disc is far smaller
  have g3 : Tendsto (fun β => β * (rate β / step β / M * (1 - step β / (2 * r)) - 1)) atTop (𝓝 c) := by
    have a1 : Tendsto (fun β => rate β / step β / M) atTop (𝓝 1) := by
      simpa using g1.add_const 1
    have := h.sub ((a1.mul hfast).mul_const (1 / (2 * r)))
    simp only [mul_zero, zero_mul, sub_zero] at this
    refine this.congr fun β => ?_
    ring
  have g2 : Tendsto (fun β => rate β / step β / M * (1 - step β / (2 * r))) atTop (𝓝 1) := by
    have a1 : Tendsto (fun β => rate β / step β / M) atTop (𝓝 1) := by
      simpa using g1.add_const 1
    have a2 : Tendsto (fun β => 1 - step β / (2 * r)) atTop (𝓝 1) := by
      simpa using (hlim.div_const (2 * r)).const_sub 1
    simpa using a1.mul a2
  have ev : ∀ᶠ β in atTop, a ≤ β ∧ 1 ≤ β ∧ step β < r ∧
      1 < rate β / step β / M * (1 - step β / (2 * r)) := by
    filter_upwards [eventually_ge_atTop a, eventually_ge_atTop 1, hlim.eventually (gt_mem_nhds hr),
      g3.eventually (lt_mem_nhds hc)] with β b1 b2 b3 b4
    refine ⟨b1, b2, b3, ?_⟩
    have := (mul_pos_iff_of_pos_left (by linarith : (0:ℝ) < β)).mp b4
    linarith
  obtain ⟨β, h1, h2, h3, h4⟩ := ev.exists
  have hs := hstep β h2
  -- finer grids can only have more, and in the limit they have `1`
  have ev2 : ∀ᶠ β' in atTop, rate β / step β / M * (1 - step β / (2 * r))
      ≤ rate β' / step β' / M * (1 - step β' / (2 * r)) := by
    filter_upwards [eventually_ge_atTop a, eventually_ge_atTop 1,
      hlim.eventually (gt_mem_nhds hs)] with β' b1 b2 b3
    have hs' := hstep β' b2
    have k := passive_monotone hf hs' b3.le (by linarith)
    rw [hfa β h1, hfa β' b1] at k
    have e : ∀ x y : ℝ, 0 < y → x / y / M * (1 - y / (2 * r))
        = 1 / (2 * r * M) * (x * ((2 * r - y) / y)) := by
      intro x y hy; field_simp
    rw [e _ _ hs, e _ _ hs']
    exact mul_le_mul_of_nonneg_left k (by positivity)
  have := ge_of_tendsto g2 ev2
  linarith

/-- the textbook's step falls faster than `1/β` -/
lemma twoLoopStep_fast : Tendsto (fun β => β * twoLoopStep β) atTop (𝓝 0) := by
  have hpi := Real.pi_pos
  have k : 0 < 4 * Real.pi ^ 2 / 33 := by positivity
  have h := (tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero ((51:ℝ) / 121 + 1) _ k).const_mul
    ((8 * Real.pi ^ 2 / 33) ^ ((51:ℝ) / 121))
  rw [mul_zero] at h
  refine h.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with β hβ
  unfold twoLoopStep
  have e1 : (8 * Real.pi ^ 2 * β / 33) ^ ((51:ℝ) / 121)
      = (8 * Real.pi ^ 2 / 33) ^ ((51:ℝ) / 121) * β ^ ((51:ℝ) / 121) := by
    rw [← Real.mul_rpow (by positivity) hβ.le]; congr 1; ring
  rw [e1, Real.rpow_add_one hβ.ne', show -(4 * Real.pi ^ 2 / 33) * β = -(4 * Real.pi ^ 2 * β / 33) by ring]
  ring

/-- **With the textbook's next term the rate itself is not passive in the textbook's step.**  The rates
`twoLoopStep β (1 + c/β)`, `c > 0`, have one gap in meters on every fine grid, and no function that is passive
in any disc agrees with them.  The textbook has `c = 1.14` for color.  Due to a reader. -/
theorem textbook_rate_not_passive {c : ℝ} (hc : 0 < c) :
    (∀ β, 1 ≤ β → 1 * twoLoopStep β ≤ twoLoopStep β * (1 + c / β)) ∧
    ¬ ∃ r : ℝ, 0 < r ∧ ∃ f : ℂ → ℂ, PassiveIn f r ∧
      ∃ a : ℝ, ∀ β, a ≤ β → (f (twoLoopStep β)).re = twoLoopStep β * (1 + c / β) := by
  refine ⟨fun β hβ => ?_, true_rate_not_passive one_pos hc (fun _ h => twoLoopStep_pos h)
    twoLoopStep_lim twoLoopStep_fast ?_⟩
  · have h1 := twoLoopStep_pos hβ
    have h2 : 0 < c / β := by positivity
    nlinarith
  · refine (tendsto_const_nhds (x := c)).congr' ?_
    filter_upwards [eventually_ge_atTop 1] with β hβ
    have h1 := twoLoopStep_pos hβ
    have : β ≠ 0 := by linarith
    field_simp
    ring

end TheRateItself

section Reason

open scoped ComplexOrder InnerProductSpace

/-- **Every energy level by itself is passive in the coupling.**  Let the energy be `K/β + β V`, with `K` and
`V` never negative.  With continuous time the grid's energy has this form: `K` is the electric part and `V` the
magnetic part.  It is the impedance of a network of capacitors and inductors, with `β` in the place of the
complex frequency.  Then at every complex `β` with a positive real part, no level has a negative real part. -/
theorem level_passive {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] {K V : H →ₗ[ℂ] H}
    (hK : ∀ x, 0 ≤ ⟪x, K x⟫_ℂ) (hV : ∀ x, 0 ≤ ⟪x, V x⟫_ℂ) {β E : ℂ} (hβ : 0 < β.re) {ψ : H} (hψ : ψ ≠ 0)
    (h : β⁻¹ • K ψ + β • V ψ = E • ψ) : 0 ≤ E.re := by
  have h1 : β⁻¹ * ⟪ψ, K ψ⟫_ℂ + β * ⟪ψ, V ψ⟫_ℂ = E * ⟪ψ, ψ⟫_ℂ := by
    rw [← inner_smul_right, ← inner_smul_right, ← inner_smul_right, ← inner_add_right, h]
  have hk := Complex.nonneg_iff.mp (hK ψ)
  have hv := Complex.nonneg_iff.mp (hV ψ)
  have hn : 0 < ‖ψ‖ ^ 2 := by positivity
  have h2 := congrArg Complex.re h1
  rw [inner_self_eq_norm_sq_to_K] at h2
  have e : (E * ((‖ψ‖ : ℂ)) ^ 2).re = E.re * ‖ψ‖ ^ 2 := by
    rw [← Complex.ofReal_pow, Complex.re_mul_ofReal]
  rw [Complex.add_re, Complex.mul_re, Complex.mul_re, ← hk.2, ← hv.2, mul_zero, mul_zero, sub_zero, sub_zero,
    Complex.inv_re] at h2
  have hb : 0 < Complex.normSq β := Complex.normSq_pos.mpr (by rintro rfl; simp at hβ)
  have h3 : 0 ≤ β.re / Complex.normSq β * (⟪ψ, K ψ⟫_ℂ).re + β.re * (⟪ψ, V ψ⟫_ℂ).re :=
    add_nonneg (mul_nonneg (by positivity) hk.1) (mul_nonneg hβ.le hv.1)
  have h4 : 0 ≤ E.re * ‖ψ‖ ^ 2 := by
    rw [h2] at h3
    exact h3.trans_eq e
  exact nonneg_of_mul_nonneg_left h4 hn

/-- **The difference of two levels need not be.**  Two coupled modes, `K/β + β V` with two by two matrices `K`
and `V` that are never negative.  The square of the splitting between the two levels is `trace² - 4 det`.  It is
positive at every real `β > 0`, so the splitting never closes there.  Still no analytic function on the right
half-plane is that splitting, so it is not passive there: the two levels meet at `β = 1 + i`. -/
theorem splitting_not_passive :
    ∃ K V : Matrix (Fin 2) (Fin 2) ℂ, K.PosSemidef ∧ V.PosSemidef ∧
      (∀ β : ℝ, 0 < β → 0 < ((((β : ℂ)⁻¹ • K + (β : ℂ) • V).trace ^ 2
        - 4 * ((β : ℂ)⁻¹ • K + (β : ℂ) • V).det).re)) ∧
      ¬ ∃ D : ℂ → ℂ, DifferentiableOn ℂ D {β | 0 < β.re} ∧
        ∀ β : ℂ, 0 < β.re → D β ^ 2 = (β⁻¹ • K + β • V).trace ^ 2 - 4 * (β⁻¹ • K + β • V).det := by
  have eK : !![(0:ℂ), 0; 0, 4] = (!![(0:ℂ), 0; 0, 2]).conjTranspose * !![(0:ℂ), 0; 0, 2] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
    rw [show (starRingEnd ℂ) 2 = 2 from map_ofNat _ 2]; norm_num
  have eV : !![(1:ℂ), 1; 1, 1] = (!![(1:ℂ), 1; 0, 0]).conjTranspose * !![(1:ℂ), 1; 0, 0] := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
  have key : ∀ β : ℂ, β ≠ 0 → (β⁻¹ • !![(0:ℂ), 0; 0, 4] + β • !![(1:ℂ), 1; 1, 1]).trace ^ 2
      - 4 * (β⁻¹ • !![(0:ℂ), 0; 0, 4] + β • !![(1:ℂ), 1; 1, 1]).det = 16 * β⁻¹ ^ 2 + 4 * β ^ 2 := by
    intro β hβ
    simp [Matrix.trace_fin_two, Matrix.det_fin_two]
    field_simp
    ring
  refine ⟨!![0, 0; 0, 4], !![1, 1; 1, 1], eK ▸ Matrix.posSemidef_conjTranspose_mul_self _,
    eV ▸ Matrix.posSemidef_conjTranspose_mul_self _, fun β hβ => ?_, ?_⟩
  · rw [key β (by exact_mod_cast hβ.ne')]
    have : (16 * (β : ℂ)⁻¹ ^ 2 + 4 * (β : ℂ) ^ 2) = ((16 * β⁻¹ ^ 2 + 4 * β ^ 2 : ℝ) : ℂ) := by push_cast; ring
    rw [this, Complex.ofReal_re]
    positivity
  · rintro ⟨D, hD, h⟩
    -- the two levels meet at `1 + i`
    set b : ℂ := 1 + Complex.I with hb
    have hbre : 0 < b.re := by simp [hb]
    have hb0 : b ≠ 0 := by rintro h0; rw [h0] at hbre; simp at hbre
    have hopen : {β : ℂ | 0 < β.re} ∈ 𝓝 b := (isOpen_lt continuous_const Complex.continuous_re).mem_nhds hbre
    have I2 : Complex.I ^ 2 = -1 := Complex.I_sq
    have b2 : b ^ 2 = 2 * Complex.I := by rw [hb]; linear_combination I2
    have binv : b⁻¹ = (1 - Complex.I) / 2 :=
      inv_eq_of_mul_eq_one_right (by rw [hb]; linear_combination (-1/2) * I2)
    have hb1 : D b ^ 2 = 0 := by
      rw [h b hbre, key b hb0, binv, b2]
      linear_combination 4 * I2
    have hb2 : D b = 0 := by simpa using hb1
    have d1 : HasDerivAt (fun β => D β ^ 2) (2 * D b ^ 1 * deriv D b) b := by
      simpa using ((hD.differentiableAt hopen).hasDerivAt).fun_pow 2
    have d2 : HasDerivAt (fun β : ℂ => 16 * β⁻¹ ^ 2 + 4 * β ^ 2)
        (16 * (2 * b⁻¹ ^ 1 * (-(b ^ 2)⁻¹)) + 4 * (2 * b ^ 1 * 1)) b := by
      simpa using ((((hasDerivAt_inv hb0).fun_pow 2).const_mul 16).fun_add
        (((hasDerivAt_id' b).fun_pow 2).const_mul 4))
    have d3 : HasDerivAt (fun β => D β ^ 2) (16 * (2 * b⁻¹ ^ 1 * (-(b ^ 2)⁻¹)) + 4 * (2 * b ^ 1 * 1)) b := by
      refine d2.congr_of_eventuallyEq ?_
      filter_upwards [hopen] with β hβ
      rw [h β hβ, key β (by rintro rfl; simp at hβ)]
    have e := d1.unique d3
    rw [hb2, ← inv_pow, binv] at e
    have e2 : (0:ℂ) = 16 + 16 * Complex.I := by
      have : (0:ℂ) ^ 1 = 0 := by simp
      rw [this, mul_zero, zero_mul] at e
      rw [e, hb]
      linear_combination (-12 + 4 * Complex.I) * I2
    have := congrArg Complex.re e2
    simp at this

/-- **A reason that covers the whole right half-plane would prove too much.**  Let a rate of dying off be
passive in the coupling `β` in the whole right half-plane, as every level by itself is.  Then it cannot fall
faster than `1/β`, and in the textbook's meters it outgrows every bound.  So if the textbook's step is right, the
signal's rate has no such reason. -/
theorem rate_not_passive_in_stiffness {f : ℂ → ℂ} (hd : DifferentiableOn ℂ f {β | 0 < β.re})
    (hp : ∀ β : ℂ, 0 < β.re → 0 ≤ (f β).re) {a : ℝ} (ha : 0 < a) (h0 : 0 < (f a).re) (C : ℝ) :
    ¬ ∀ β : ℝ, a ≤ β → (f β).re ≤ C * twoLoopStep β := by
  intro h
  have hinv : ∀ s : ℂ, 0 < s.re → 0 < (s⁻¹).re := by
    intro s hs
    rw [Complex.inv_re]
    exact div_pos hs (Complex.normSq_pos.mpr (by rintro rfl; simp at hs))
  -- in the variable `1/β`
  have g1 : DifferentiableOn ℂ (fun s => f s⁻¹) {s | 0 < s.re} := by
    refine hd.comp (fun s hs => ?_) fun s hs => hinv s hs
    exact (differentiableAt_inv (by rintro rfl; simp at hs)).differentiableWithinAt
  have key : ∀ β : ℝ, a ≤ β → (f a).re * a ≤ (f β).re * β := by
    intro β hβ
    have hβ0 : 0 < β := ha.trans_le hβ
    have k := passive_everywhere_never_falls g1 (fun s hs => hp _ (hinv s hs)) (s := β⁻¹) (t := a⁻¹)
      (inv_pos.mpr hβ0) (inv_anti₀ ha hβ)
    simpa [div_inv_eq_mul] using k
  have ev : ∀ᶠ β in atTop, (f a).re * a ≤ C * (β * twoLoopStep β) := by
    filter_upwards [eventually_ge_atTop a] with β hβ
    have hβ0 : 0 < β := ha.trans_le hβ
    calc (f a).re * a ≤ (f β).re * β := key β hβ
      _ ≤ C * twoLoopStep β * β := mul_le_mul_of_nonneg_right (h β hβ) hβ0.le
      _ = C * (β * twoLoopStep β) := by ring
  have lim := ge_of_tendsto (twoLoopStep_fast.const_mul C) ev
  rw [mul_zero] at lim
  exact absurd lim (not_le.mpr (mul_pos h0 ha))

end Reason

end Confine
