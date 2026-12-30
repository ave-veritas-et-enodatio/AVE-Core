import Confine.Margin

/-!
# How far the poles keep away sets the size of the mass gap

`Margin` says: where no zeros of the box partition functions close in, one box size passes.  Here the
distance of the zeros gives numbers.  A zero of a partition function is a pole of the box's response, the
mean energy as a function of the coupling; the comments say "pole".

* `leak_rate`: one box of side `L`, and only its own zeros.  Its leak falls like `exp (-(L - 1) reach)`, and
  `reach` is a formula in the distance the zeros keep.
* `gap_everywhere_of_margin`: if the poles of ever larger boxes keep the distance `R` from every coupling
  from zero up, then at the coupling `β` every rate below `(2/π) exp (-π β / 2R)` per grid step is a mass gap.
* `gap_rate_of_late_margin`: the distance on fine grids alone sets how fast that falls.
* `gap_outgrows_textbook`, `poles_come_this_near`: for three phases, poles further away by a fixed amount than
  `33/(8π) = 1.313` would make the gap outgrow the textbook's grid step.  So if the textbook is right, poles
  close in on some coupling, or on ever finer grids they come nearer than any distance greater than that.
* `gap_in_meters_of_poles`: poles that stay outside the line `33/(8π) (1 + 0.352/β - κ/β²)` leave one mass gap
  in meters for all fine grids.
* `gap_in_meters_or_poles_inside`: the same with no hypothesis, as a list of three cases.

The idea.  At coupling zero the leak of a box of side `L` starts with a power of the coupling at least as
high as `L`: it is exponentially small in `L` on a small disc.  An analytic function that is bounded on a
region carries such smallness along the region, and what is left at the point `β` is a matter of the shape
of the region alone (harmonic measure).  On the line the textbook's grid step, continued to complex
couplings, has turned by a quarter turn: there a signal that dies off has become one that runs.

Not new: that a zero-free region bounds the decay from below in this way is Penrose and Lebowitz (1974),
for lattice gases.  The line is 't Hooft's (1979), found from the other side: if the textbook formula holds and
signals die off, the first poles of a signal's response lie on it.  Meurice (2009) found it for the endless box
of a model that can be solved.  New, as far as a short search shows: the leak number as what is carried, and
Lean.

What this does not say: where the poles are.  There is a real reason to doubt that color's stay outside the
line.  If the whole box has a second resting state, its extra energy goes with a higher power of the grid
step, so it turns by a quarter turn sooner than the signal, and it can bring the poles in to a half or a
quarter of the line's distance.  Then this road gives no gap in meters, and the gap can still be there.
`Passive` puts the question in the words of network theory, which is a way of speaking and no step forward.

The gap holds in large enough boxes.  How large may depend on the coupling, without limit in meters, so there
is no pull in meters here.  The textbook's step (`twoLoopStep`) is borrowed.
-/

open MeasureTheory Finset Metric ProbabilityTheory Filter
open scoped Topology

namespace Confine

set_option linter.unusedSectionVars false

section Strip

/-- the profile across the strip: `t exp ((2/π) cos (π t / 2)) ≤ 1` for `0 ≤ t ≤ 1` -/
lemma profile {t : ℝ} (h1 : t ≤ 1) :
    t * Real.exp (2 / Real.pi * Real.cos (Real.pi / 2 * t)) ≤ 1 := by
  have hpi := Real.pi_pos
  have e : Real.cos (Real.pi / 2 * t) = Real.sin (Real.pi / 2 * (1 - t)) := by
    rw [← Real.cos_pi_div_two_sub]; congr 1; ring
  have h2 : Real.sin (Real.pi / 2 * (1 - t)) ≤ Real.pi / 2 * (1 - t) :=
    Real.sin_le (by have : 0 ≤ 1 - t := by linarith
                    positivity)
  have h3 : 2 / Real.pi * Real.cos (Real.pi / 2 * t) ≤ 1 - t := by
    rw [e]
    calc 2 / Real.pi * Real.sin (Real.pi / 2 * (1 - t))
        ≤ 2 / Real.pi * (Real.pi / 2 * (1 - t)) := mul_le_mul_of_nonneg_left h2 (by positivity)
      _ = 1 - t := by field_simp
  have h4 := Real.add_one_le_exp (t - 1)
  calc t * Real.exp (2 / Real.pi * Real.cos (Real.pi / 2 * t))
      ≤ Real.exp (t - 1) * Real.exp (1 - t) :=
        mul_le_mul (by linarith) (Real.exp_le_exp.mpr h3) (Real.exp_pos _).le (Real.exp_pos _).le
    _ = 1 := by rw [← Real.exp_add]; simp

/-- **Smallness travels along a strip.**  An analytic function on the rectangle of length `c` and
half-width `r` is bounded by `M` there, and on the short side at `0` by `M exp (-Λ cos (π y / 2r))`.
Then at the point `x + i y` it is at most `M exp (-Λ cos (π y / 2r) sinh (π (c - x) / 2r) / sinh (π c / 2r))`. -/
lemma strip_decay {f : ℂ → ℂ} {r c M Lam : ℝ} (hr : 0 < r) (hc : 0 < c)
    (hf : DiffContOnCl ℂ f (Set.Ioo 0 c ×ℂ Set.Ioo (-r) r))
    (hb : ∀ x y : ℝ, 0 ≤ x → x ≤ c → |y| ≤ r → ‖f (x + y * Complex.I)‖ ≤ M)
    (h0 : ∀ y : ℝ, |y| ≤ r →
      ‖f (y * Complex.I)‖ ≤ M * Real.exp (-(Lam * Real.cos (Real.pi / (2 * r) * y))))
    {x y : ℝ} (hx0 : 0 ≤ x) (hxc : x ≤ c) (hy : |y| ≤ r) :
    ‖f (x + y * Complex.I)‖ ≤ M * Real.exp (-(Lam * (Real.cos (Real.pi / (2 * r) * y)
      * (Real.sinh (Real.pi / (2 * r) * (c - x)) / Real.sinh (Real.pi / (2 * r) * c))))) := by
  have hpi := Real.pi_pos
  set k : ℝ := Real.pi / (2 * r) with hk
  have hk0 : 0 < k := by positivity
  have hS : 0 < Real.sinh (k * c) := Real.sinh_pos_iff.mpr (by positivity)
  set lam : ℝ := Lam / Real.sinh (k * c) with hlam
  set G : ℂ → ℂ := fun z => f z * Complex.exp (lam * Complex.sinh (k * (c - z))) with hG
  -- the size of the helper
  have hre : ∀ x y : ℝ, (Complex.sinh (k * (c - (x + y * Complex.I)))).re
      = Real.sinh (k * (c - x)) * Real.cos (k * y) := by
    intro x y
    have e : (k:ℂ) * (c - (x + y * Complex.I)) = ((k * (c - x) : ℝ) : ℂ) + ((-(k * y) : ℝ) : ℂ)
        * Complex.I := by push_cast; ring
    rw [e, Complex.sinh_add, Complex.sinh_mul_I, Complex.cosh_mul_I, ← Complex.ofReal_sinh,
      ← Complex.ofReal_cosh, ← Complex.ofReal_cos, ← Complex.ofReal_sin]
    simp only [Complex.add_re, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
      Complex.I_re, Complex.I_im, Real.cos_neg]
    ring
  have hn : ∀ x y : ℝ, ‖G (x + y * Complex.I)‖ = ‖f (x + y * Complex.I)‖
      * Real.exp (lam * (Real.sinh (k * (c - x)) * Real.cos (k * y))) := by
    intro x y
    simp only [hG]
    rw [norm_mul, Complex.norm_exp]
    congr 2
    rw [Complex.re_ofReal_mul, hre]
  have hdiff : DiffContOnCl ℂ G (Set.Ioo 0 c ×ℂ Set.Ioo (-r) r) := by
    have h1 : Differentiable ℂ fun z : ℂ => Complex.exp (lam * Complex.sinh (k * (c - z))) := by
      fun_prop
    exact hf.smul h1.diffContOnCl
  have hbdd : Bornology.IsBounded (Set.Ioo 0 c ×ℂ Set.Ioo (-r) r) :=
    (Metric.isBounded_Ioo _ _).reProdIm (Metric.isBounded_Ioo _ _)
  have key : ‖G (x + y * Complex.I)‖ ≤ M := by
    refine Complex.norm_le_of_forall_mem_frontier_norm_le hbdd hdiff (C := M) ?_ ?_
    · intro z hz
      rw [Complex.frontier_reProdIm, closure_Ioo hc.ne, frontier_Ioo hc,
        closure_Ioo (by linarith : -r ≠ r), frontier_Ioo (by linarith : -r < r)] at hz
      have ez : z = (z.re : ℂ) + (z.im : ℂ) * Complex.I := (Complex.re_add_im z).symm
      rw [ez, hn]
      rcases hz with ⟨h1, h2⟩ | ⟨h1, h2⟩
      · -- the two long sides: the helper is one
        simp only [Set.mem_preimage, Set.mem_Icc, Set.mem_insert_iff, Set.mem_singleton_iff] at h1 h2
        have hcos : Real.cos (k * z.im) = 0 := by
          have e : k * r = Real.pi / 2 := by rw [hk]; field_simp
          rcases h2 with h2 | h2
          · rw [h2, mul_neg, Real.cos_neg, e, Real.cos_pi_div_two]
          · rw [h2, e, Real.cos_pi_div_two]
        rw [hcos, mul_zero, mul_zero, Real.exp_zero, mul_one]
        exact hb _ _ h1.1 h1.2 (by rcases h2 with h2 | h2 <;> rw [h2] <;> simp [abs_of_pos hr])
      · simp only [Set.mem_preimage, Set.mem_Icc, Set.mem_insert_iff, Set.mem_singleton_iff] at h1 h2
        have hy : |z.im| ≤ r := abs_le.mpr h2
        rcases h1 with h1 | h1
        · -- the short side at `0`
          rw [h1]
          have hf0 : ‖f (((0:ℝ):ℂ) + z.im * Complex.I)‖
              ≤ M * Real.exp (-(Lam * Real.cos (k * z.im))) := by simpa using h0 z.im hy
          have e1 : lam * (Real.sinh (k * (c - 0)) * Real.cos (k * z.im))
              = Lam * Real.cos (k * z.im) := by
            rw [sub_zero, hlam]; field_simp
          rw [e1]
          calc _ ≤ M * Real.exp (-(Lam * Real.cos (k * z.im)))
                * Real.exp (Lam * Real.cos (k * z.im)) :=
                mul_le_mul_of_nonneg_right hf0 (Real.exp_pos _).le
            _ = M := by rw [mul_assoc, ← Real.exp_add]; simp
        · -- the short side at `c`: the helper is one again
          rw [h1, sub_self, mul_zero, Real.sinh_zero, zero_mul, mul_zero, Real.exp_zero, mul_one]
          exact hb _ _ hc.le le_rfl hy
    · rw [Complex.closure_reProdIm, closure_Ioo hc.ne, closure_Ioo (by linarith : -r ≠ r)]
      have hy' := abs_le.mp hy
      simp only [Complex.mem_reProdIm, Set.mem_Icc, Complex.add_re, Complex.add_im, Complex.mul_re,
        Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im]
      refine ⟨⟨by linarith, by linarith⟩, by linarith, by linarith⟩
  rw [hn] at key
  have e3 : lam * (Real.sinh (k * (c - x)) * Real.cos (k * y))
      = Lam * (Real.cos (k * y) * (Real.sinh (k * (c - x)) / Real.sinh (k * c))) := by
    rw [hlam]; field_simp
  rw [e3] at key
  rw [Real.exp_neg, ← div_eq_mul_inv, le_div_iff₀ (Real.exp_pos _)]
  exact key

/-- a high power near `0` is small enough on the short side -/
lemma edge_of_power {r M a y : ℝ} {m : ℕ} (hr : 0 < r) (hM : 0 ≤ M) (hy : |y| ≤ r)
    (h : a ≤ M * (|y| / r) ^ m) :
    a ≤ M * Real.exp (-(m * (2 / Real.pi) * Real.cos (Real.pi / (2 * r) * y))) := by
  have hpi := Real.pi_pos
  have ht1 : |y| / r ≤ 1 := (div_le_one hr).mpr hy
  have e2 : Real.cos (Real.pi / (2 * r) * y) = Real.cos (Real.pi / 2 * (|y| / r)) := by
    rw [← Real.cos_abs (Real.pi / (2 * r) * y), abs_mul,
      abs_of_pos (by positivity : 0 < Real.pi / (2 * r))]
    congr 1; field_simp
  refine h.trans (mul_le_mul_of_nonneg_left ?_ hM)
  have e3 : Real.exp (-(m * (2 / Real.pi) * Real.cos (Real.pi / (2 * r) * y)))
      = Real.exp (-(2 / Real.pi * Real.cos (Real.pi / 2 * (|y| / r)))) ^ m := by
    rw [← Real.exp_natCast_mul, e2]; congr 1; ring
  rw [e3]
  refine pow_le_pow_left₀ (by positivity) ?_ m
  rw [Real.exp_neg, ← one_div, le_div_iff₀ (Real.exp_pos _)]
  exact profile ht1

/-- **Smallness spreads from a small disc to a larger one** (three circles). -/
lemma disc_spread {f : ℂ → ℂ} {a : ℂ} {r₁ r r₂ M Lam : ℝ} (h1 : 0 < r₁) (h1r : r₁ ≤ r) (hr2 : r < r₂)
    (hM : 0 < M) (hLam : 0 ≤ Lam) (hf : DifferentiableOn ℂ f (closedBall a r₂))
    (hb : ∀ z ∈ closedBall a r₂, ‖f z‖ ≤ M)
    (hs : ∀ z ∈ closedBall a r₁, ‖f z‖ ≤ M * Real.exp (-Lam)) :
    ∀ z ∈ closedBall a r, ‖f z‖ ≤ M * Real.exp (-(Lam * (Real.log (r₂ / r) / Real.log (r₂ / r₁)))) := by
  intro z hz
  have hr0 : 0 < r := h1.trans_le h1r
  have hr20 : 0 < r₂ := hr0.trans hr2
  have h12 : r₁ < r₂ := h1r.trans_lt hr2
  have hD : 0 < Real.log (r₂ / r₁) := Real.log_pos ((one_lt_div h1).mpr h12)
  have mono : ∀ t : ℝ, Real.log (r₂ / r) / Real.log (r₂ / r₁) ≤ t →
      M * Real.exp (-(Lam * t))
        ≤ M * Real.exp (-(Lam * (Real.log (r₂ / r) / Real.log (r₂ / r₁)))) := fun t ht =>
    mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (neg_le_neg (mul_le_mul_of_nonneg_left ht hLam)))
      hM.le
  rcases le_or_gt (dist z a) r₁ with hin | hout
  · refine (hs z hin).trans ?_
    have := mono 1 ((div_le_one hD).mpr (Real.log_le_log (by positivity)
      (div_le_div_of_nonneg_left hr20.le h1 h1r)))
    rwa [mul_one] at this
  · -- in the ring between: straighten it with the exponential
    have hd0 : 0 < dist z a := h1.trans hout
    have hne : z - a ≠ 0 := by rw [← norm_pos_iff, ← dist_eq_norm]; exact hd0
    have hzr : dist z a ≤ r := hz
    set l := Real.log r₁ with hl
    set u := Real.log r₂ with hu
    have hlu : l < u := Real.log_lt_log h1 h12
    have dw : ∀ w : ℂ, dist (a + Complex.exp w) a = Real.exp w.re := fun w => by
      rw [dist_eq_norm, add_sub_cancel_left, Complex.norm_exp]
    have hmaps : ∀ w : ℂ, w.re ≤ u → a + Complex.exp w ∈ closedBall a r₂ := fun w hw => by
      rw [mem_closedBall, dw, ← Real.exp_log hr20]
      exact Real.exp_le_exp.mpr hw
    have hgd : DifferentiableOn ℂ (fun w => f (a + Complex.exp w))
        (closure (Complex.HadamardThreeLines.verticalStrip l u)) := by
      have e : closure (Complex.HadamardThreeLines.verticalStrip l u) = Complex.re ⁻¹' Set.Icc l u := by
        unfold Complex.HadamardThreeLines.verticalStrip
        rw [Complex.closure_preimage_re, closure_Ioo hlu.ne]
      rw [e]
      refine hf.comp (g := f) (f := fun w => a + Complex.exp w) ?_ fun w hw => hmaps w hw.2
      exact (Complex.differentiable_exp.const_add a).differentiableOn
    have hw : Complex.log (z - a) ∈ Complex.HadamardThreeLines.verticalClosedStrip l u := by
      show (Complex.log (z - a)).re ∈ Set.Icc l u
      rw [Complex.log_re, ← dist_eq_norm]
      exact ⟨Real.log_le_log h1 hout.le, Real.log_le_log hd0 (hzr.trans hr2.le)⟩
    have key := Complex.HadamardThreeLines.norm_le_interp_of_mem_verticalClosedStrip'
      (f := fun w => f (a + Complex.exp w)) (a := M * Real.exp (-Lam)) (b := M) hlu hw
      hgd.diffContOnCl ⟨M, by
        rintro _ ⟨w, hw, rfl⟩
        exact hb _ (hmaps w hw.2)⟩
      (fun w hw => hs _ (by
        rw [mem_closedBall, dw, show w.re = l from hw, hl, Real.exp_log h1]))
      (fun w hw => hb _ (hmaps w (le_of_eq hw)))
    simp only [Complex.exp_log hne, add_sub_cancel] at key
    rw [Complex.log_re, ← dist_eq_norm] at key
    set q := (Real.log (dist z a) - l) / (u - l) with hq
    have e1 : (M * Real.exp (-Lam)) ^ (1 - q) * M ^ q = M * Real.exp (-(Lam * (1 - q))) := by
      rw [Real.mul_rpow hM.le (Real.exp_pos _).le, ← Real.exp_mul]
      have : M ^ (1 - q) * M ^ q = M := by rw [← Real.rpow_add hM]; simp
      calc _ = M ^ (1 - q) * M ^ q * Real.exp (-Lam * (1 - q)) := by ring
        _ = _ := by rw [this]; congr 2; ring
    rw [e1] at key
    refine key.trans (mono _ ?_)
    have e2 : 1 - q = Real.log (r₂ / dist z a) / Real.log (r₂ / r₁) := by
      rw [hq, Real.log_div hr20.ne' hd0.ne', Real.log_div hr20.ne' h1.ne', ← hu, ← hl]
      have : u - l ≠ 0 := by linarith
      field_simp
      ring
    rw [e2]
    refine div_le_div_of_nonneg_right (Real.log_le_log (by positivity) ?_) hD.le
    exact div_le_div_of_nonneg_left hr20.le hd0 hzr

/-- **Smallness travels under a curve.**  The region lies between the short sides `Re z = x₀` and
`Re z = x₁` and under the curve `|Im z| = Y (Re z)`.  There `f` is analytic and bounded by `M`, and on the
short side at `x₀` by `M exp (-Λ)`.  A helper `g` has no positive real part on the curve, at most `η` on
the far side and at most `G₀` on the near side.  Then at a real point `b`
`|f b| ≤ M exp (-(Λ/G₀) (Re (g b) - η))`. -/
lemma graph_decay {f g : ℂ → ℂ} {Y : ℝ → ℝ} {x₀ x₁ M Lam G₀ η : ℝ} (hx : x₀ < x₁) (hY : Continuous Y)
    (hY0 : ∀ x, 0 < Y x)
    (hf : ∀ z : ℂ, x₀ ≤ z.re → z.re ≤ x₁ → |z.im| ≤ Y z.re → DifferentiableAt ℂ f z)
    (hg : ∀ z : ℂ, x₀ ≤ z.re → z.re ≤ x₁ → |z.im| ≤ Y z.re → DifferentiableAt ℂ g z)
    (hM : ∀ z : ℂ, x₀ ≤ z.re → z.re ≤ x₁ → |z.im| ≤ Y z.re → ‖f z‖ ≤ M)
    (hleft : ∀ z : ℂ, z.re = x₀ → |z.im| ≤ Y x₀ → ‖f z‖ ≤ M * Real.exp (-Lam))
    (hG₀ : 0 < G₀) (hη : 0 ≤ η) (hLam : 0 ≤ Lam)
    (gleft : ∀ z : ℂ, z.re = x₀ → |z.im| ≤ Y x₀ → (g z).re ≤ G₀)
    (gright : ∀ z : ℂ, z.re = x₁ → |z.im| ≤ Y x₁ → (g z).re ≤ η)
    (gcurve : ∀ z : ℂ, x₀ ≤ z.re → z.re ≤ x₁ → |z.im| = Y z.re → (g z).re ≤ 0)
    {b : ℝ} (hb0 : x₀ ≤ b) (hb1 : b ≤ x₁) :
    ‖f b‖ ≤ M * Real.exp (-(Lam / G₀ * ((g b).re - η))) := by
  set U : Set ℂ := {z | x₀ < z.re ∧ z.re < x₁ ∧ |z.im| < Y z.re} with hU
  set V : Set ℂ := {z | x₀ ≤ z.re ∧ z.re ≤ x₁ ∧ |z.im| ≤ Y z.re} with hV
  have cY : Continuous fun z : ℂ => Y z.re := hY.comp Complex.continuous_re
  have cI : Continuous fun z : ℂ => |z.im| := Complex.continuous_im.abs
  have oU : IsOpen U := (isOpen_lt continuous_const Complex.continuous_re).inter
    ((isOpen_lt Complex.continuous_re continuous_const).inter (isOpen_lt cI cY))
  have cV : IsClosed V := (isClosed_le continuous_const Complex.continuous_re).inter
    ((isClosed_le Complex.continuous_re continuous_const).inter (isClosed_le cI cY))
  have hUV : closure U ⊆ V := closure_minimal (fun z hz => ⟨hz.1.le, hz.2.1.le, hz.2.2.le⟩) cV
  have bU : Bornology.IsBounded U := by
    obtain ⟨H, hH⟩ := (isCompact_Icc (a := x₀) (b := x₁)).bddAbove_image hY.continuousOn
    refine ((Metric.isBounded_Icc x₀ x₁).reProdIm (Metric.isBounded_Icc (-H) H)).subset ?_
    intro z hz
    have h1 : Y z.re ≤ H := hH ⟨z.re, ⟨hz.1.le, hz.2.1.le⟩, rfl⟩
    exact ⟨⟨hz.1.le, hz.2.1.le⟩, abs_le.mp (hz.2.2.le.trans h1)⟩
  set lam : ℝ := Lam / G₀ with hlam
  have hlam0 : 0 ≤ lam := by positivity
  set F : ℂ → ℂ := fun z => f z * Complex.exp (lam * (g z - η)) with hF
  have nF : ∀ z, ‖F z‖ = ‖f z‖ * Real.exp (lam * ((g z).re - η)) := by
    intro z
    simp only [hF]
    rw [norm_mul, Complex.norm_exp, Complex.re_ofReal_mul]
    simp
  have dF : DiffContOnCl ℂ F U := by
    refine DifferentiableOn.diffContOnCl fun z hz => ?_
    obtain ⟨h1, h2, h3⟩ := hUV hz
    exact ((hf z h1 h2 h3).mul (((hg z h1 h2 h3).sub_const _).const_mul _).cexp).differentiableWithinAt
  -- on the real stretch, inside
  have hbU : (b:ℂ) ∈ closure U := by
    have hc : Tendsto (fun t : ℝ => ((b + t * ((x₀ + x₁) / 2 - b) : ℝ) : ℂ)) (𝓝[>] 0) (𝓝 b) := by
      have : Continuous fun t : ℝ => ((b + t * ((x₀ + x₁) / 2 - b) : ℝ) : ℂ) := by fun_prop
      simpa using (this.tendsto 0).mono_left nhdsWithin_le_nhds
    refine mem_closure_of_tendsto hc ?_
    filter_upwards [Ioo_mem_nhdsGT (show (0:ℝ) < 1 by norm_num)] with t ht
    refine ⟨?_, ?_, ?_⟩
    · rw [Complex.ofReal_re]; nlinarith [ht.1, ht.2]
    · rw [Complex.ofReal_re]; nlinarith [ht.1, ht.2]
    · rw [Complex.ofReal_im, abs_zero]; exact hY0 _
  have key : ‖F b‖ ≤ M := by
    refine Complex.norm_le_of_forall_mem_frontier_norm_le bU dF (C := M) ?_ hbU
    intro z hz
    obtain ⟨h1, h2, h3⟩ := hUV (frontier_subset_closure hz)
    have hnot : z ∉ U := by
      rw [frontier, oU.interior_eq] at hz; exact hz.2
    have hfM := hM z h1 h2 h3
    have hM0 : 0 ≤ M := (norm_nonneg _).trans hfM
    rw [nF]
    have small : (g z).re ≤ η → ‖f z‖ * Real.exp (lam * ((g z).re - η)) ≤ M := by
      intro hle
      have : Real.exp (lam * ((g z).re - η)) ≤ 1 := by
        rw [Real.exp_le_one_iff]; exact mul_nonpos_of_nonneg_of_nonpos hlam0 (by linarith)
      calc _ ≤ M * 1 := mul_le_mul hfM this (Real.exp_pos _).le hM0
        _ = M := mul_one M
    rcases h1.eq_or_lt with e1 | l1
    · -- the near side
      have h3' : |z.im| ≤ Y x₀ := by rw [e1]; exact h3
      have k1 := hleft z e1.symm h3'
      have k2 := gleft z e1.symm h3'
      have k3 : lam * ((g z).re - η) ≤ Lam := by
        calc lam * ((g z).re - η) ≤ lam * G₀ := mul_le_mul_of_nonneg_left (by linarith) hlam0
          _ = Lam := by rw [hlam]; field_simp
      calc _ ≤ M * Real.exp (-Lam) * Real.exp Lam :=
            mul_le_mul k1 (Real.exp_le_exp.mpr k3) (Real.exp_pos _).le (by positivity)
        _ = M := by rw [mul_assoc, ← Real.exp_add]; simp
    · rcases h2.eq_or_lt with e2 | l2
      · exact small (gright z e2 (by rw [← e2]; exact h3))
      · rcases h3.eq_or_lt with e3 | l3
        · exact small ((gcurve z h1 h2 e3).trans hη)
        · exact absurd ⟨l1, l2, l3⟩ hnot
  rw [nF] at key
  rw [Real.exp_neg, ← div_eq_mul_inv, le_div_iff₀ (Real.exp_pos _)]
  exact key

end Strip

section QuarterTurn

/-- the textbook's grid step at a complex coupling, up to a constant factor, with the correction
`exp (c / z)` -/
noncomputable def stepZ (c : ℝ) (z : ℂ) : ℂ :=
  Complex.exp (((51 / 121 : ℝ) : ℂ) * Complex.log z - ((4 * Real.pi ^ 2 / 33 : ℝ) : ℂ) * z + (c : ℂ) * z⁻¹)

/-- **The quarter-turn line.**  At this distance from the real coupling `x` the textbook's grid step has
turned by a quarter turn in the complex plane, up to terms of the order `1/x²`: `33/(8π)`, that is `1.313`,
times `1 + 0.352/x - κ/x²`. -/
noncomputable def quarterLine (κ x : ℝ) : ℝ :=
  33 / (8 * Real.pi) * (1 + 153 / (44 * Real.pi ^ 2 * x) - κ / x ^ 2)

/-- the correction that goes with it -/
noncomputable def quarterSlack (κ : ℝ) : ℝ := 16 * Real.pi ^ 2 * (κ + 1) / 33

lemma stepZ_diff {c : ℝ} {z : ℂ} (hz : 0 < z.re) : DifferentiableAt ℂ (stepZ c) z := by
  have h1 : z ∈ Complex.slitPlane := Or.inl hz
  have h2 : z ≠ 0 := by rintro rfl; simp at hz
  unfold stepZ
  exact ((((Complex.differentiableAt_log h1).const_mul _).sub (differentiableAt_id.const_mul _)).add
    ((differentiableAt_inv h2).const_mul _)).cexp

lemma stepZ_parts (c : ℝ) (z : ℂ) :
    ‖stepZ c z‖ = Real.exp (51 / 121 * Real.log ‖z‖ - 4 * Real.pi ^ 2 / 33 * z.re
        + c * (z.re / Complex.normSq z)) ∧
    (stepZ c z).re = ‖stepZ c z‖ * Real.cos (51 / 121 * z.arg - 4 * Real.pi ^ 2 / 33 * z.im
        - c * (z.im / Complex.normSq z)) := by
  set w : ℂ := ((51 / 121 : ℝ) : ℂ) * Complex.log z - ((4 * Real.pi ^ 2 / 33 : ℝ) : ℂ) * z
    + (c : ℂ) * z⁻¹ with hw
  have e1 : w.re = 51 / 121 * Real.log ‖z‖ - 4 * Real.pi ^ 2 / 33 * z.re
      + c * (z.re / Complex.normSq z) := by
    rw [hw, Complex.add_re, Complex.sub_re, Complex.re_ofReal_mul, Complex.re_ofReal_mul,
      Complex.re_ofReal_mul, Complex.log_re, Complex.inv_re]
  have e2 : w.im = 51 / 121 * z.arg - 4 * Real.pi ^ 2 / 33 * z.im - c * (z.im / Complex.normSq z) := by
    rw [hw, Complex.add_im, Complex.sub_im, Complex.im_ofReal_mul, Complex.im_ofReal_mul,
      Complex.im_ofReal_mul, Complex.log_im, Complex.inv_im]
    ring
  have h : stepZ c z = Complex.exp w := rfl
  rw [h, Complex.norm_exp, Complex.exp_re, e1, e2]
  exact ⟨rfl, rfl⟩

lemma stepZ_real {c b : ℝ} (hb : 0 < b) : (stepZ c b).re
    = Real.exp (51 / 121 * Real.log b - 4 * Real.pi ^ 2 / 33 * b + c / b) := by
  obtain ⟨h1, h2⟩ := stepZ_parts c b
  rw [h2, h1, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hb, Complex.ofReal_re, Complex.ofReal_im,
    Complex.arg_ofReal_of_nonneg hb.le, Complex.normSq_ofReal]
  simp only [mul_zero, zero_div, sub_zero, Real.cos_zero, mul_one]
  congr 2
  field_simp

/-- how the pieces of the line fit -/
lemma quarterLine_bounds {κ x : ℝ} (hκ : 0 ≤ κ) (hx : quarterSlack κ ≤ x) :
    4 ≤ x ∧ 33 / (16 * Real.pi) ≤ quarterLine κ x ∧ quarterLine κ x ≤ 2 := by
  have hpi := Real.pi_gt_three
  have h9 : 9 < Real.pi ^ 2 := by nlinarith
  have hx4 : 4 * (κ + 1) ≤ x := by
    refine le_trans ?_ hx
    unfold quarterSlack
    rw [le_div_iff₀ (by norm_num)]
    nlinarith
  have x4 : 4 ≤ x := by linarith
  have x0 : 0 < x := by linarith
  have a1 : κ / x ^ 2 ≤ 1 / 2 := by
    rw [div_le_iff₀ (by positivity)]; nlinarith
  have a2 : 0 ≤ 153 / (44 * Real.pi ^ 2 * x) := by positivity
  have a3 : 153 / (44 * Real.pi ^ 2 * x) ≤ 1 / 8 := by
    rw [div_le_iff₀ (by positivity)]; nlinarith
  have a4 : 0 ≤ κ / x ^ 2 := by positivity
  have a5 : 33 / (8 * Real.pi) ≤ 33 / 24 := by
    refine div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
  have a6 : 0 < 33 / (8 * Real.pi) := by positivity
  refine ⟨x4, ?_, ?_⟩
  · calc 33 / (16 * Real.pi) = 33 / (8 * Real.pi) * (1 / 2) := by field_simp; norm_num
      _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith) a6.le
  · calc quarterLine κ x ≤ 33 / (8 * Real.pi) * (9 / 8) :=
          mul_le_mul_of_nonneg_left (by linarith) a6.le
      _ ≤ 33 / 24 * (9 / 8) := mul_le_mul_of_nonneg_right a5 (by norm_num)
      _ ≤ 2 := by norm_num

lemma abs_arg_le {z : ℂ} (hz : 0 < z.re) : |z.arg| ≤ |z.im| / z.re := by
  have h1 : |z.arg| < Real.pi / 2 := Complex.abs_arg_lt_pi_div_two_iff.mpr (Or.inl hz)
  have h2 := Real.le_tan (abs_nonneg _) h1
  have h3 : Real.tan |z.arg| = |z.im| / z.re := by
    rcases le_or_gt 0 z.im with h | h
    · rw [abs_of_nonneg (Complex.arg_nonneg_iff.mpr h), Complex.tan_arg, abs_of_nonneg h]
    · rw [abs_of_neg (Complex.arg_neg_iff.mpr h), Real.tan_neg, Complex.tan_arg, abs_of_neg h, neg_div]
  linarith

/-- **On the line the step has turned by at least a quarter turn.** -/
lemma stepZ_curve {κ : ℝ} (hκ : 0 ≤ κ) {z : ℂ} (hx : quarterSlack κ ≤ z.re)
    (hy : |z.im| = quarterLine κ z.re) : (stepZ (quarterSlack κ) z).re ≤ 0 := by
  have hpi := Real.pi_gt_three
  have h9 : 9 < Real.pi ^ 2 := by nlinarith
  obtain ⟨x4, b1, b2⟩ := quarterLine_bounds hκ hx
  set x := z.re with hxdef
  set y := |z.im| with hydef
  have x0 : 0 < x := by linarith
  rw [← hy] at b1 b2
  have y0 : 0 < y := lt_of_lt_of_le (by positivity) b1
  set c := quarterSlack κ with hc
  have c0 : 0 < c := by rw [hc]; unfold quarterSlack; positivity
  have hN : Complex.normSq z = x ^ 2 + y ^ 2 := by
    rw [Complex.normSq_apply, hydef, sq_abs, hxdef]; ring
  have hN0 : 0 < x ^ 2 + y ^ 2 := by positivity
  set s : ℝ := 4 * Real.pi ^ 2 / 33 * y + c * (y / (x ^ 2 + y ^ 2)) - 51 / 121 * |z.arg| with hs
  have harg : |z.arg| ≤ y / x := abs_arg_le x0
  -- the sign of the imaginary part does not matter
  have hcos : Real.cos (51 / 121 * z.arg - 4 * Real.pi ^ 2 / 33 * z.im - c * (z.im / Complex.normSq z))
      = Real.cos s := by
    rw [hN, hs]
    rcases le_or_gt 0 z.im with h | h
    · rw [abs_of_nonneg (Complex.arg_nonneg_iff.mpr h), hydef, abs_of_nonneg h, ← Real.cos_neg]
      congr 1; ring
    · rw [abs_of_neg (Complex.arg_neg_iff.mpr h), hydef, abs_of_neg h]
      congr 1; ring
  rw [(stepZ_parts c z).2, hcos]
  refine mul_nonpos_of_nonneg_of_nonpos (norm_nonneg _) (Real.cos_nonpos_of_pi_div_two_le_of_le ?_ ?_)
  · -- at least a quarter turn
    have e1 : 4 * Real.pi ^ 2 / 33 * y
        = Real.pi / 2 + 153 / (88 * Real.pi) / x - Real.pi / 2 * κ / x ^ 2 := by
      rw [hy]; unfold quarterLine; field_simp; ring
    have e2 : 51 / 121 * |z.arg| ≤ 153 / (88 * Real.pi) / x + 1 / x ^ 2 := by
      have k1 : y ≤ 33 / (8 * Real.pi) * (1 + 153 / (44 * Real.pi ^ 2 * x)) := by
        rw [hy]; unfold quarterLine
        refine mul_le_mul_of_nonneg_left ?_ (by positivity)
        have : 0 ≤ κ / x ^ 2 := by positivity
        linarith
      have k2 : (51:ℝ) / 121 * |z.arg|
          ≤ 51 / 121 * (33 / (8 * Real.pi) * (1 + 153 / (44 * Real.pi ^ 2 * x)) / x) :=
        mul_le_mul_of_nonneg_left (harg.trans (div_le_div_of_nonneg_right k1 x0.le)) (by norm_num)
      have k3 : (51:ℝ) / 121 * (33 / (8 * Real.pi) * (1 + 153 / (44 * Real.pi ^ 2 * x)) / x)
          = 153 / (88 * Real.pi) / x + 153 * 153 / (88 * 44 * Real.pi ^ 3) / x ^ 2 := by
        field_simp; ring
      have k4 : 153 * 153 / (88 * 44 * Real.pi ^ 3) ≤ 1 := by
        rw [div_le_one (by positivity)]
        have : 27 < Real.pi ^ 3 := by nlinarith
        nlinarith
      rw [k3] at k2
      exact k2.trans (by gcongr)
    have e3 : Real.pi / 2 * (κ + 1) / x ^ 2 ≤ c * (y / (x ^ 2 + y ^ 2)) := by
      have k1 : 33 / (16 * Real.pi) / (2 * x ^ 2) ≤ y / (x ^ 2 + y ^ 2) := by
        refine div_le_div₀ y0.le b1 hN0 ?_
        nlinarith
      calc Real.pi / 2 * (κ + 1) / x ^ 2 = c * (33 / (16 * Real.pi) / (2 * x ^ 2)) := by
            rw [hc]; unfold quarterSlack; field_simp
        _ ≤ _ := mul_le_mul_of_nonneg_left k1 c0.le
    have e4 : Real.pi / 2 * (κ + 1) / x ^ 2 = Real.pi / 2 * κ / x ^ 2 + Real.pi / 2 / x ^ 2 := by ring
    have e5 : 1 / x ^ 2 ≤ Real.pi / 2 / x ^ 2 := by gcongr; linarith
    rw [hs]; linarith
  · -- at most three
    have e1 : 4 * Real.pi ^ 2 / 33 * y
        = Real.pi / 2 + 153 / (88 * Real.pi) / x - Real.pi / 2 * κ / x ^ 2 := by
      rw [hy]; unfold quarterLine; field_simp; ring
    have e2 : 153 / (88 * Real.pi) / x ≤ 1 := by
      rw [div_div, div_le_one (by positivity)]; nlinarith
    have e3 : c * (y / (x ^ 2 + y ^ 2)) ≤ 1 := by
      rw [mul_div_assoc', div_le_one hN0]
      nlinarith
    have e4 : 0 ≤ Real.pi / 2 * κ / x ^ 2 := by positivity
    have e5 : 0 ≤ 51 / 121 * |z.arg| := by positivity
    rw [hs]; linarith

lemma norm_le_of_line {κ : ℝ} (hκ : 0 ≤ κ) {z : ℂ} (hx : quarterSlack κ ≤ z.re)
    (hy : |z.im| ≤ quarterLine κ z.re) : z.re ≤ ‖z‖ ∧ ‖z‖ ≤ 2 * z.re := by
  obtain ⟨x4, -, b2⟩ := quarterLine_bounds hκ hx
  refine ⟨Complex.re_le_norm z, (Complex.norm_le_abs_re_add_abs_im z).trans ?_⟩
  rw [abs_of_pos (by linarith)]
  linarith

/-- on the near side the helper is bounded -/
lemma stepZ_left {κ : ℝ} (hκ : 0 ≤ κ) {z : ℂ} (hx : quarterSlack κ ≤ z.re)
    (hy : |z.im| ≤ quarterLine κ z.re) : (stepZ (quarterSlack κ) z).re
      ≤ Real.exp (51 / 121 * Real.log (2 * z.re) - 4 * Real.pi ^ 2 / 33 * z.re
        + quarterSlack κ / z.re) := by
  obtain ⟨x4, -, -⟩ := quarterLine_bounds hκ hx
  obtain ⟨n1, n2⟩ := norm_le_of_line hκ hx hy
  have x0 : 0 < z.re := by linarith
  have c0 : 0 < quarterSlack κ := by unfold quarterSlack; have := Real.pi_pos; positivity
  refine (Complex.re_le_norm _).trans ?_
  rw [(stepZ_parts _ z).1]
  refine Real.exp_le_exp.mpr ?_
  have h1 : Real.log ‖z‖ ≤ Real.log (2 * z.re) := Real.log_le_log (by linarith) n2
  have n0 : 0 < ‖z‖ := by linarith
  have h2 : z.re / Complex.normSq z ≤ 1 / z.re := by
    rw [Complex.normSq_eq_norm_sq, div_le_div_iff₀ (by positivity) x0]
    nlinarith
  have h3 := mul_le_mul_of_nonneg_left h2 c0.le
  rw [mul_one_div] at h3
  linarith

/-- two units further on the helper has lost more than half -/
lemma stepZ_right {κ b : ℝ} (hκ : 0 ≤ κ) (hb : quarterSlack κ ≤ b) {z : ℂ} (hz : z.re = b + 2)
    (hy : |z.im| ≤ quarterLine κ z.re) :
    (stepZ (quarterSlack κ) z).re ≤ (stepZ (quarterSlack κ) b).re / 2 := by
  have hpi := Real.pi_gt_three
  have h9 : 9 < Real.pi ^ 2 := by nlinarith
  obtain ⟨b4, -, -⟩ := quarterLine_bounds hκ hb
  have b0 : 0 < b := by linarith
  have c0 : 0 < quarterSlack κ := by unfold quarterSlack; positivity
  refine (stepZ_left hκ (by rw [hz]; linarith) hy).trans ?_
  rw [stepZ_real b0, hz]
  have l2 := Real.log_two_lt_d9
  have l0 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h1 : Real.log (2 * (b + 2)) ≤ Real.log b + 2 * Real.log 2 := by
    have : Real.log b + 2 * Real.log 2 = Real.log (4 * b) := by
      rw [show (4:ℝ) * b = 2 * 2 * b by ring, Real.log_mul (by norm_num) b0.ne',
        Real.log_mul (by norm_num) (by norm_num)]; ring
    rw [this]
    exact Real.log_le_log (by positivity) (by linarith)
  have h2 : quarterSlack κ / (b + 2) ≤ quarterSlack κ / b :=
    div_le_div_of_nonneg_left c0.le b0 (by linarith)
  have h3 : (1:ℝ) ≤ 4 * Real.pi ^ 2 / 33 := by rw [le_div_iff₀ (by norm_num)]; linarith
  have e : ∀ t : ℝ, Real.exp t / 2 = Real.exp (t - Real.log 2) := fun t => by
    rw [Real.exp_sub, Real.exp_log (by norm_num)]
  rw [e]
  refine Real.exp_le_exp.mpr ?_
  nlinarith

/-- the helper is at least the textbook step, up to a constant -/
lemma step_le_stepZ {c b : ℝ} (hc : 0 ≤ c) (hb : 0 < b) :
    twoLoopStep b ≤ (8 * Real.pi ^ 2 / 33) ^ ((51:ℝ) / 121) * (stepZ c b).re := by
  have hpi := Real.pi_pos
  rw [stepZ_real hb]
  unfold twoLoopStep
  have e1 : (8 * Real.pi ^ 2 * b / 33) ^ ((51:ℝ) / 121)
      = (8 * Real.pi ^ 2 / 33) ^ ((51:ℝ) / 121) * Real.exp (51 / 121 * Real.log b) := by
    rw [mul_comm (51 / 121) (Real.log b), ← Real.rpow_def_of_pos hb, ← Real.mul_rpow (by positivity) hb.le]
    congr 1; ring
  rw [e1, mul_assoc, ← Real.exp_add]
  refine mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr ?_) (by positivity)
  have : 0 ≤ c / b := by positivity
  have e2 : 4 * Real.pi ^ 2 * b / 33 = 4 * Real.pi ^ 2 / 33 * b := by ring
  linarith

end QuarterTurn

section LogDeriv

variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ] {X : Ω → ℝ}
  {P : ℝ}

/-- **The response of a zero-free box is moderate.**  If the moment function `F` has no zero closer than
`R` to the real coupling `β`, then `F' / F` is at most `8 R² P / (R - r)²` up to the distance `r`. -/
lemma log_deriv_bound (hX : AEMeasurable X μ) (hP : ∀ ω, |X ω| ≤ P) (hP0 : 0 < P) {β r R : ℝ}
    (hr : 0 ≤ r) (hrR : r < R) (hz : ∀ z ∈ ball (β:ℂ) R, complexMGF X μ z ≠ 0) :
    ∀ z ∈ closedBall (β:ℂ) r,
      ‖deriv (complexMGF X μ) z / complexMGF X μ z‖ ≤ 8 * R ^ 2 * P / (R - r) ^ 2 := by
  set F := complexMGF X μ with hF
  have hR : 0 < R := by linarith
  have hd : Differentiable ℂ F := cmgf_diff hX hP
  have hβ : (β:ℂ) ∈ ball (β:ℂ) R := mem_ball_self hR
  have hFβ : F β = (mgf X μ β : ℝ) := complexMGF_ofReal β
  have hmβ : 0 < mgf X μ β := mgf_pos (exp_integrable hX hP β)
  have hq : DifferentiableOn ℂ (fun z => deriv F z / F z) (ball (β:ℂ) R) :=
    (hd.contDiff.differentiable_deriv_two.differentiableOn).div hd.differentiableOn hz
  obtain ⟨G, hG⟩ := hq.isExactOn_ball
  set g : ℂ → ℂ := fun z => G z - G β with hg
  have hgd : ∀ z ∈ ball (β:ℂ) R, HasDerivAt g (deriv F z / F z) z := fun z hz' =>
    (hG z hz').sub_const _
  have hgdiff : DifferentiableOn ℂ g (ball (β:ℂ) R) := fun z hz' =>
    (hgd z hz').differentiableAt.differentiableWithinAt
  -- `F exp (-g)` is constant
  have hconst : ∀ z ∈ ball (β:ℂ) R, F z * Complex.exp (-g z) = F β := by
    intro z hz'
    have hder : ∀ w ∈ ball (β:ℂ) R, HasDerivAt (fun w => F w * Complex.exp (-g w)) 0 w := by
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
    have h0 := (convex_ball (β:ℂ) R).is_const_of_fderivWithin_eq_zero (𝕜 := ℂ)
      (f := fun w => F w * Complex.exp (-g w))
      (fun w hw => (hder w hw).differentiableAt.differentiableWithinAt)
      (fun w hw => by
        rw [fderivWithin_of_isOpen isOpen_ball hw]
        ext
        simp [(hder w hw).hasFDerivAt.fderiv]) hz' hβ
    simpa [hg] using h0
  have hre : ∀ z ∈ ball (β:ℂ) R, (g z).re ≤ R * P := by
    intro z hz'
    have h1 : ‖F z‖ ≤ Real.exp (R * P) * mgf X μ β := by
      refine norm_complexMGF_le_mgf.trans ((mgf_shift hX hP β z.re).trans ?_)
      refine mul_le_mul_of_nonneg_right (Real.exp_le_exp.mpr ?_) hmβ.le
      refine mul_le_mul_of_nonneg_right ?_ hP0.le
      rw [mem_ball, dist_eq_norm] at hz'
      have := Complex.abs_re_le_norm (z - β)
      simp only [Complex.sub_re, Complex.ofReal_re] at this
      linarith
    have h2 : Real.exp (g z).re = ‖F z‖ / mgf X μ β := by
      have h1 := hconst z hz'
      rw [Complex.exp_neg, ← div_eq_mul_inv, div_eq_iff (Complex.exp_ne_zero _)] at h1
      rw [h1, norm_mul, hFβ, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hmβ, Complex.norm_exp]
      field_simp
    have h3 : Real.exp (g z).re ≤ Real.exp (R * P) := by
      rw [h2, div_le_iff₀ hmβ]; exact h1
    exact Real.exp_le_exp.mp h3
  have hmem : ∀ w ∈ ball (0:ℂ) R, (β:ℂ) + w ∈ ball (β:ℂ) R := fun w hw => by
    simpa [mem_ball, dist_eq_norm] using hw
  -- a bound on the logarithm out to half way between `r` and `R`
  have hg2 : ∀ z : ℂ, ‖z - β‖ ≤ (r + R) / 2 → ‖g z‖ ≤ 4 * R ^ 2 * P / (R - r) := by
    intro z hz2
    have bc := Complex.borelCaratheodory_zero (f := fun w => g (β + w)) (R := R) (M := R * P)
      (z := z - β) (by positivity)
      (hgdiff.comp ((differentiable_id.const_add _).differentiableOn) hmem)
      (fun w hw => hre _ (hmem w hw)) hR (by simpa [mem_ball, dist_eq_norm] using by linarith)
      (by simp [hg])
    simp only [add_sub_cancel] at bc
    refine bc.trans ?_
    have h5 : 0 < R * P := by positivity
    rw [div_le_div_iff₀ (by linarith) (by linarith)]
    have h6 : 0 ≤ ‖z - β‖ := norm_nonneg _
    nlinarith [mul_nonneg h5.le h6, mul_le_mul_of_nonneg_left hz2 h5.le,
      mul_nonneg h5.le (by linarith : 0 ≤ R - r)]
  intro z hz'
  have hz2 : ‖z - β‖ ≤ r := by simpa [mem_closedBall, dist_eq_norm] using hz'
  have hz3 : z ∈ ball (β:ℂ) R := by rw [mem_ball, dist_eq_norm]; linarith
  rw [← (hgd z hz3).deriv]
  have hρ : 0 < (R - r) / 2 := by linarith
  have hsub : closedBall z ((R - r) / 2) ⊆ ball (β:ℂ) R := fun w hw => by
    rw [mem_closedBall, dist_eq_norm] at hw
    rw [mem_ball, dist_eq_norm]
    calc ‖w - β‖ = ‖(w - z) + (z - β)‖ := by congr 1; ring
      _ ≤ ‖w - z‖ + ‖z - β‖ := norm_add_le _ _
      _ < R := by linarith
  have cauchy := Complex.norm_deriv_le_of_forall_mem_sphere_norm_le (f := g) (c := z) (R := (R - r) / 2)
    (C := 4 * R ^ 2 * P / (R - r)) hρ
    (hgdiff.diffContOnCl_ball hsub) fun w hw => by
      refine hg2 w ?_
      rw [mem_sphere, dist_eq_norm] at hw
      calc ‖w - β‖ = ‖(w - z) + (z - β)‖ := by congr 1; ring
        _ ≤ ‖w - z‖ + ‖z - β‖ := norm_add_le _ _
        _ ≤ (r + R) / 2 := by linarith
  refine cauchy.trans (le_of_eq ?_)
  have : R - r ≠ 0 := by linarith
  field_simp
  ring

end LogDeriv

section Order

/-- An analytic function that is at most `C xⁿ` at the real points just above `0` has a zero of order at
least `n` there. -/
lemma order_of_real_bound {f : ℂ → ℂ} (hf : AnalyticAt ℂ f 0) {n : ℕ} {C : ℝ}
    (h : ∀ᶠ x : ℝ in 𝓝[>] 0, ‖f x‖ ≤ C * x ^ n) : (n : ℕ∞) ≤ analyticOrderAt f 0 := by
  by_contra hlt
  push Not at hlt
  obtain ⟨m, hm⟩ : ∃ m : ℕ, analyticOrderAt f 0 = m := ⟨_, (ENat.natCast_toNat hlt.ne_top).symm⟩
  rw [hm] at hlt
  have hmn : m < n := by exact_mod_cast hlt
  obtain ⟨g, hg, hg0, hfg⟩ := (hf.analyticOrderAt_eq_natCast).1 hm
  have t1 : Tendsto (fun x : ℝ => (x:ℂ)) (𝓝[>] 0) (𝓝 0) := by
    have : Tendsto (fun x : ℝ => (x:ℂ)) (𝓝 0) (𝓝 ((0:ℝ):ℂ)) := Complex.continuous_ofReal.tendsto 0
    simpa using this.mono_left nhdsWithin_le_nhds
  have e1 : ∀ᶠ x : ℝ in 𝓝[>] 0, ‖g x‖ ≤ C * x ^ (n - m) := by
    filter_upwards [h, t1.eventually hfg, self_mem_nhdsWithin] with x hx1 hx2 hx3
    have hx3' : 0 < x := hx3
    rw [hx2, sub_zero, norm_smul, norm_pow, Complex.norm_real, Real.norm_eq_abs,
      abs_of_pos hx3'] at hx1
    have : C * x ^ n = x ^ m * (C * x ^ (n - m)) := by
      rw [mul_left_comm, ← pow_add]; congr 2; omega
    rw [this] at hx1
    exact le_of_mul_le_mul_left hx1 (pow_pos hx3' m)
  have t2 : Tendsto (fun x : ℝ => ‖g x‖) (𝓝[>] 0) (𝓝 ‖g 0‖) :=
    (hg.continuousAt.tendsto.comp t1).norm
  have t3 : Tendsto (fun x : ℝ => C * x ^ (n - m)) (𝓝[>] 0) (𝓝 0) := by
    have hc : Continuous fun x : ℝ => C * x ^ (n - m) := by fun_prop
    have := hc.tendsto 0
    rw [zero_pow (by omega), mul_zero] at this
    exact this.mono_left nhdsWithin_le_nhds
  exact hg0 (norm_le_zero_iff.1 (le_of_tendsto_of_tendsto t2 t3 e1))

/-- An analytic function that is real and at least zero on the real points near `0`, and zero at `0`,
has a zero of order at least two there. -/
lemma order_two {f : ℂ → ℂ} (hf : AnalyticAt ℂ f 0) {d : ℝ → ℝ} (hd : ∀ x : ℝ, f x = (d x : ℂ))
    (h0 : d 0 = 0) (hpos : ∀ᶠ x in 𝓝 (0:ℝ), 0 ≤ d x) : (2 : ℕ∞) ≤ analyticOrderAt f 0 := by
  have hq : HasDerivAt f (deriv f 0) ((0:ℝ):ℂ) := by simpa using hf.differentiableAt.hasDerivAt
  have h1 : HasDerivAt d (deriv f 0).re 0 := by
    have := hq.real_of_complex
    simpa [hd] using this
  have hmin : IsLocalMin d 0 := by
    filter_upwards [hpos] with x hx
    rw [h0]; exact hx
  have h2 : (deriv f 0).re = 0 := hmin.hasDerivAt_eq_zero h1
  have h3 : HasDerivAt (fun x : ℝ => f x) (deriv f 0) 0 := hq.comp_ofReal
  have h4 : HasDerivAt (fun x : ℝ => f x) (((0:ℝ):ℂ)) 0 := by
    rw [h2] at h1
    simpa [hd] using h1.ofReal_comp
  have h5 : deriv f 0 = 0 := by simpa using h3.unique h4
  have h6 : f 0 = 0 := by simpa [h0] using hd 0
  have := (natCast_le_analyticOrderAt_iff_iteratedDeriv_eq_zero hf (n := 2)).2 (by
    intro i hi
    interval_cases i
    · simpa using h6
    · simpa [iteratedDeriv_one] using h5)
  exact_mod_cast this

/-- the other way round: a zero of order `n` gives a bound by a power near `0` -/
lemma bound_of_order {f : ℂ → ℂ} (hf : AnalyticAt ℂ f 0) {n : ℕ}
    (h : (n : ℕ∞) ≤ analyticOrderAt f 0) : ∃ C : ℝ, 0 < C ∧ ∀ᶠ z in 𝓝 (0:ℂ), ‖f z‖ ≤ C * ‖z‖ ^ n := by
  obtain ⟨g, hg, hfg⟩ := (natCast_le_analyticOrderAt hf).1 h
  refine ⟨‖g 0‖ + 1, by positivity, ?_⟩
  have h1 : ∀ᶠ z in 𝓝 (0:ℂ), ‖g z‖ < ‖g 0‖ + 1 :=
    (hg.continuousAt.norm).eventually (gt_mem_nhds (by linarith))
  filter_upwards [h1, hfg] with z h2 h3
  rw [h3, sub_zero, norm_smul, norm_pow, mul_comm]
  exact mul_le_mul_of_nonneg_right h2.le (by positivity)

end Order

section Boxes

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
  [CompactSpace G] [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  (μG : Measure G) [IsProbabilityMeasure μG]

/-- the ratio of box sums whose distance from one is the leak number, at a complex coupling -/
noncomputable def ratioZ (μG : Measure G) (s : G → ℝ) (L : ℕ) (z : ℂ) : ℂ :=
  complexZ μG s (2 * L) (2 * L) (2 * L) (2 * L) z / complexZ μG s L (2 * L) (2 * L) (2 * L) z ^ 2

/-- **The response.**  The mean energy in two copies of the small box minus the mean energy in the
doubled box, at a complex coupling.  Its poles are the zeros of the two partition functions. -/
noncomputable def respZ (μG : Measure G) (s : G → ℝ) (L : ℕ) (z : ℂ) : ℂ :=
  2 * (deriv (complexZ μG s L (2 * L) (2 * L) (2 * L)) z / complexZ μG s L (2 * L) (2 * L) (2 * L) z)
    - deriv (complexZ μG s (2 * L) (2 * L) (2 * L) (2 * L)) z
      / complexZ μG s (2 * L) (2 * L) (2 * L) (2 * L) z

lemma act_meas {s : G → ℝ} (hs : Continuous s) (a b c d : ℕ) :
    AEMeasurable (act (tsh a b c d) s (ttw a b c d 1) : (Site a b c d × Fin 4 → G) → ℝ)
      (Measure.pi fun _ : Site a b c d × Fin 4 => μG) := by
  have hAc : Continuous (act (tsh a b c d) s (ttw a b c d 1) : (Site a b c d × Fin 4 → G) → ℝ) := by
    unfold act plaq; fun_prop
  exact hAc.measurable.aemeasurable

lemma complexZ_diff {s : G → ℝ} (hs : Continuous s) (a b c d : ℕ) :
    Differentiable ℂ (complexZ μG s a b c d) := by
  obtain ⟨B, hB⟩ : ∃ B : ℝ, ∀ g, |s g| ≤ B := by
    obtain ⟨B, hB⟩ := (isCompact_range (continuous_abs.comp hs)).bddAbove
    exact ⟨B, fun g => hB ⟨g, rfl⟩⟩
  exact cmgf_diff (act_meas μG hs a b c d) (act_bound hB a b c d)

lemma complexZ_ne {s : G → ℝ} (hs : Continuous s) (a b c d : ℕ) (x : ℝ) :
    complexZ μG s a b c d x ≠ 0 := by
  rw [complexZ_real]
  exact_mod_cast (torZ_pos (continuous_const.mul hs) _ _ _ _ _).ne'

lemma ratioZ_real (s : G → ℝ) (L : ℕ) (x : ℝ) :
    ratioZ μG s L x = ((1 - boxDefect μG (fun g => x * s g) L : ℝ) : ℂ) := by
  unfold ratioZ boxDefect
  rw [complexZ_real, complexZ_real]
  push_cast
  ring

lemma ratioZ_deriv {s : G → ℝ} (hs : Continuous s) {L : ℕ} {z : ℂ}
    (h2 : complexZ μG s L (2 * L) (2 * L) (2 * L) z ≠ 0)
    (h4 : complexZ μG s (2 * L) (2 * L) (2 * L) (2 * L) z ≠ 0) :
    HasDerivAt (ratioZ μG s L) (-(respZ μG s L z * ratioZ μG s L z)) z := by
  have d2 := (complexZ_diff μG hs L (2 * L) (2 * L) (2 * L) z).hasDerivAt
  have d4 := (complexZ_diff μG hs (2 * L) (2 * L) (2 * L) (2 * L) z).hasDerivAt
  have := d4.div (d2.pow 2) (pow_ne_zero 2 h2)
  refine this.congr_deriv ?_
  unfold respZ ratioZ
  simp only [Pi.pow_apply]
  field_simp
  ring

lemma respZ_diff {s : G → ℝ} (hs : Continuous s) {L : ℕ} {z : ℂ}
    (h2 : complexZ μG s L (2 * L) (2 * L) (2 * L) z ≠ 0)
    (h4 : complexZ μG s (2 * L) (2 * L) (2 * L) (2 * L) z ≠ 0) :
    DifferentiableAt ℂ (respZ μG s L) z := by
  have d2 := complexZ_diff μG hs L (2 * L) (2 * L) (2 * L)
  have d4 := complexZ_diff μG hs (2 * L) (2 * L) (2 * L) (2 * L)
  have e2 : DifferentiableAt ℂ (deriv (complexZ μG s L (2 * L) (2 * L) (2 * L))) z :=
    d2.contDiff.differentiable_deriv_two z
  have e4 : DifferentiableAt ℂ (deriv (complexZ μG s (2 * L) (2 * L) (2 * L) (2 * L))) z :=
    d4.contDiff.differentiable_deriv_two z
  exact ((e2.div (d2 z) h2).const_mul 2).sub (e4.div (d4 z) h4)

/-- the response is moderate as far as the poles keep away -/
lemma respZ_bound {s : G → ℝ} (hs : Continuous s) {B : ℝ} (hB0 : 0 < B) (hB : ∀ g, |s g| ≤ B)
    {L : ℕ} (hL0 : 0 < L) {x r R : ℝ} (hr : 0 ≤ r) (hrR : r < R) (hz : ClearOfZeros μG s L R x) :
    ∀ z ∈ closedBall (x:ℂ) r, ‖respZ μG s L z‖ ≤ 4096 * R ^ 2 * B * L ^ 4 / (R - r) ^ 2 := by
  intro z hz'
  have hL1 : (0:ℝ) < L := Nat.cast_pos.mpr hL0
  have h2 := log_deriv_bound (μ := Measure.pi fun _ : Site L (2 * L) (2 * L) (2 * L) × Fin 4 => μG)
    (act_meas μG hs _ _ _ _) (act_bound hB L (2 * L) (2 * L) (2 * L)) (by positivity) hr hrR
    (fun w hw => (hz w hw).1) z hz'
  have h4 := log_deriv_bound
    (μ := Measure.pi fun _ : Site (2 * L) (2 * L) (2 * L) (2 * L) × Fin 4 => μG)
    (act_meas μG hs _ _ _ _) (act_bound hB (2 * L) (2 * L) (2 * L) (2 * L)) (by positivity) hr hrR
    (fun w hw => (hz w hw).2) z hz'
  have e2 : ∀ w, complexMGF (act (tsh L (2 * L) (2 * L) (2 * L)) s (ttw L (2 * L) (2 * L) (2 * L) 1))
      (Measure.pi fun _ : Site L (2 * L) (2 * L) (2 * L) × Fin 4 => μG) w
        = complexZ μG s L (2 * L) (2 * L) (2 * L) w := fun w => (complexZ_eq μG s _ _ _ _ w).symm
  have e4 : ∀ w, complexMGF
      (act (tsh (2 * L) (2 * L) (2 * L) (2 * L)) s (ttw (2 * L) (2 * L) (2 * L) (2 * L) 1))
      (Measure.pi fun _ : Site (2 * L) (2 * L) (2 * L) (2 * L) × Fin 4 => μG) w
        = complexZ μG s (2 * L) (2 * L) (2 * L) (2 * L) w := fun w => (complexZ_eq μG s _ _ _ _ w).symm
  rw [show complexMGF _ _ = complexZ μG s L (2 * L) (2 * L) (2 * L) from funext e2] at h2
  rw [show complexMGF _ _ = complexZ μG s (2 * L) (2 * L) (2 * L) (2 * L) from funext e4] at h4
  unfold respZ
  refine (norm_sub_le _ _).trans ?_
  rw [norm_mul, Complex.norm_ofNat]
  push_cast at h2 h4
  calc _ ≤ 2 * (8 * R ^ 2 * (B * (L * (2 * L) * (2 * L) * (2 * L) * 16)) / (R - r) ^ 2)
        + 8 * R ^ 2 * (B * (2 * L * (2 * L) * (2 * L) * (2 * L) * 16)) / (R - r) ^ 2 := by linarith
    _ = 4096 * R ^ 2 * B * L ^ 4 / (R - r) ^ 2 := by ring

lemma ratioZ_analytic {s : G → ℝ} (hs : Continuous s) (L : ℕ) : AnalyticAt ℂ (ratioZ μG s L) 0 := by
  have h2 := (complexZ_diff μG hs L (2 * L) (2 * L) (2 * L)).analyticAt 0
  have h4 := (complexZ_diff μG hs (2 * L) (2 * L) (2 * L) (2 * L)).analyticAt 0
  have hne : complexZ μG s L (2 * L) (2 * L) (2 * L) 0 ≠ 0 := by
    simpa using complexZ_ne μG hs L (2 * L) (2 * L) (2 * L) 0
  exact h4.div (h2.pow 2) (pow_ne_zero 2 hne)

/-- **The leak starts late.**  As a function of the coupling, the leak number of a box of side
`2, 4, 8, ...` starts no earlier than with the power that equals its side. -/
lemma leak_order [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) (k : ℕ) :
    ((2 ^ k * 2 : ℕ) : ℕ∞) ≤ analyticOrderAt (fun z => 1 - ratioZ μG s (2 ^ k * 2) z) 0 := by
  have an : ∀ L, AnalyticAt ℂ (fun z => 1 - ratioZ μG s L z) 0 := fun L =>
    analyticAt_const.sub (ratioZ_analytic μG hs L)
  have hreal : ∀ (L : ℕ) (x : ℝ), 1 - ratioZ μG s L x
      = ((boxDefect μG (fun g => x * s g) L : ℝ) : ℂ) := by
    intro L x; rw [ratioZ_real]; push_cast; ring
  have hpow := fun (x : ℝ) (h : boxDefect μG (fun g => x * s g) 2 < 1 / 50) (j : ℕ) =>
    boxDefect_pow μG (s := fun g => x * s g) (continuous_const.mul hs)
      (fun g h => by show x * s _ = x * s _; rw [hsc g h])
      (fun g => by show x * s _ = x * s _; rw [hsi g]) (by decide : Even 2) (by norm_num) h j
  have hsmall : ∀ᶠ x in 𝓝 (0:ℝ), boxDefect μG (fun g => x * s g) 2 < 1 / 50 := by
    refine (boxDefect_coupling_cont μG hs 2).continuousAt.eventually (gt_mem_nhds ?_)
    show boxDefect μG (fun g => 0 * s g) 2 < 1 / 50
    rw [boxDefect_zero]; norm_num
  have o2 := order_two (an 2) (d := fun x => boxDefect μG (fun g => x * s g) 2) (hreal 2)
    (boxDefect_zero μG s 2) (hsmall.mono fun x hx => (hpow x hx 0).1)
  obtain ⟨C, hC, hb⟩ := bound_of_order (an 2) (n := 2) (by exact_mod_cast o2)
  have t1 : Tendsto (fun x : ℝ => (x:ℂ)) (𝓝 0) (𝓝 0) := by
    simpa using Complex.continuous_ofReal.tendsto 0
  refine order_of_real_bound (an _) (C := (50 * C) ^ 2 ^ k / 50) ?_
  filter_upwards [nhdsWithin_le_nhds hsmall, nhdsWithin_le_nhds (t1.eventually hb),
    self_mem_nhdsWithin] with x h1 h2 h3
  have hx : 0 < x := h3
  obtain ⟨p0, p1, p2⟩ := hpow x h1 k
  rw [hreal, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg p0, Complex.norm_real,
    Real.norm_eq_abs, abs_of_pos hx] at h2
  rw [hreal, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg p1]
  have h4 : (50 * boxDefect μG (fun g => x * s g) 2) ^ 2 ^ k ≤ (50 * (C * x ^ 2)) ^ 2 ^ k :=
    pow_le_pow_left₀ (by positivity) (by linarith) _
  have e : (50 * (C * x ^ 2)) ^ 2 ^ k = (50 * C) ^ 2 ^ k * x ^ (2 ^ k * 2) := by
    rw [← mul_assoc, mul_pow, ← pow_mul, mul_comm 2 (2 ^ k)]
  rw [e] at h4
  rw [div_mul_eq_mul_div, le_div_iff₀ (by norm_num)]
  linarith

/-- the response of that box starts one power earlier -/
lemma resp_small_o [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {k L : ℕ} (hL : L = 2 ^ k * 2) :
    respZ μG s L 0 = 0 ∧
      (fun w => respZ μG s L w - respZ μG s L 0) =o[𝓝 0] fun w : ℂ => ‖w - 0‖ ^ (L - 2) := by
  have hL2 : 2 ≤ L := by rw [hL]; have := Nat.one_le_two_pow (n := k); omega
  set Q : ℂ → ℂ := fun z => 1 - ratioZ μG s L z with hQ
  have anE := ratioZ_analytic μG hs L
  have anQ : AnalyticAt ℂ Q 0 := analyticAt_const.sub anE
  have oQ : ((L : ℕ) : ℕ∞) ≤ analyticOrderAt Q 0 := by
    have := leak_order μG hs hsc hsi k
    rw [← hL] at this; exact this
  have hE0 : ratioZ μG s L 0 = 1 := by
    have := ratioZ_real μG s L 0
    rw [boxDefect_zero] at this
    simpa using this
  have hQ0 : Q 0 = 0 := by simp [hQ, hE0]
  have od : ((L - 1 : ℕ) : ℕ∞) ≤ analyticOrderAt (deriv Q) 0 := by
    have h1 := anQ.analyticOrderAt_deriv_add_one
    simp only [hQ0, sub_zero] at h1
    have h2 : ((L - 1 : ℕ) : ℕ∞) + 1 ≤ analyticOrderAt (deriv Q) 0 + 1 := by
      rw [h1]
      have : ((L - 1 : ℕ) : ℕ∞) + 1 = (L : ℕ∞) := by
        have : L - 1 + 1 = L := by omega
        exact_mod_cast congrArg (Nat.cast : ℕ → ℕ∞) this
      rw [this]; exact oQ
    exact (ENat.add_le_add_iff_right ENat.one_ne_top).1 h2
  obtain ⟨C, hC, hb⟩ := bound_of_order anQ.deriv od
  -- near `0` no zeros, and the ratio is near one
  have n2 : ∀ᶠ z in 𝓝 (0:ℂ), complexZ μG s L (2 * L) (2 * L) (2 * L) z ≠ 0 :=
    (complexZ_diff μG hs L (2 * L) (2 * L) (2 * L)).continuous.continuousAt.eventually_ne
      (by simpa using complexZ_ne μG hs L (2 * L) (2 * L) (2 * L) 0)
  have n4 : ∀ᶠ z in 𝓝 (0:ℂ), complexZ μG s (2 * L) (2 * L) (2 * L) (2 * L) z ≠ 0 :=
    (complexZ_diff μG hs (2 * L) (2 * L) (2 * L) (2 * L)).continuous.continuousAt.eventually_ne
      (by simpa using complexZ_ne μG hs (2 * L) (2 * L) (2 * L) (2 * L) 0)
  have nE : ∀ᶠ z in 𝓝 (0:ℂ), 1 / 2 < ‖ratioZ μG s L z‖ :=
    (anE.continuousAt.norm).eventually
      (lt_mem_nhds (by show 1 / 2 < ‖ratioZ μG s L 0‖; rw [hE0]; norm_num))
  have bd : ∀ᶠ z in 𝓝 (0:ℂ), ‖respZ μG s L z‖ ≤ 2 * C * ‖z‖ ^ (L - 1) := by
    filter_upwards [hb, n2, n4, nE] with z h1 h2 h3 h4
    have e : deriv Q z = respZ μG s L z * ratioZ μG s L z := by
      have := (ratioZ_deriv μG hs h2 h3).const_sub 1
      rw [neg_neg] at this
      exact this.deriv
    rw [e, norm_mul] at h1
    have := mul_le_mul_of_nonneg_left h4.le (norm_nonneg (respZ μG s L z))
    linarith
  have r0 : respZ μG s L 0 = 0 := by
    have := bd.self_of_nhds
    rw [norm_zero, zero_pow (by omega), mul_zero] at this
    exact norm_le_zero_iff.1 this
  refine ⟨r0, ?_⟩
  have h1 : (fun w => respZ μG s L w - respZ μG s L 0) =O[𝓝 0] fun w : ℂ => ‖w‖ ^ (L - 1) := by
    refine Asymptotics.IsBigO.of_bound (2 * C) ?_
    filter_upwards [bd] with z hz
    rw [r0, sub_zero, norm_pow, norm_norm]
    exact hz
  have h2 := Asymptotics.isLittleO_norm_pow_norm_pow (E' := ℂ) (show L - 2 < L - 1 by omega)
  simpa using h1.trans_isLittleO h2

/-- the constant in the moderate bound -/
noncomputable def respConst (B R r : ℝ) : ℝ := 4096 * R ^ 2 * B / (R - r) ^ 2

/-- **The response of one box along a strip without poles.**  It is moderate everywhere, it starts with a
power as high as the side of the box, and that smallness travels. -/
lemma resp_strip [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {B : ℝ} (hB0 : 0 < B) (hB : ∀ g, |s g| ≤ B)
    {k L : ℕ} (hL : L = 2 ^ k * 2) {r R c A : ℝ} (hr : 0 < r) (hrR : r < R) (hc : 0 < c)
    (hA : respConst B R r ≤ A) (hz : ∀ x : ℝ, 0 ≤ x → x ≤ c → ClearOfZeros μG s L R x)
    {x y : ℝ} (hx0 : 0 ≤ x) (hxc : x ≤ c) (hy : |y| ≤ r) :
    ‖respZ μG s L (x + y * Complex.I)‖ ≤ A * L ^ 4 * Real.exp (-((L - 1) * (2 / Real.pi)
      * (Real.cos (Real.pi / (2 * r) * y)
        * (Real.sinh (Real.pi / (2 * r) * (c - x)) / Real.sinh (Real.pi / (2 * r) * c))))) := by
  have hL2 : 2 ≤ L := by rw [hL]; have := Nat.one_le_two_pow (n := k); omega
  have hL0 : 0 < L := by omega
  have hRr : 0 < R - r := by linarith
  have hC0 : 0 ≤ respConst B R r := by unfold respConst; positivity
  have hM0 : 0 ≤ A * (L:ℝ) ^ 4 := mul_nonneg (hC0.trans hA) (by positivity)
  have near : ∀ x y : ℝ, |y| ≤ r → ((x:ℂ) + y * Complex.I) ∈ closedBall (x:ℂ) r := by
    intro x y hy
    rw [mem_closedBall, dist_eq_norm, add_sub_cancel_left, norm_mul, Complex.norm_I, mul_one,
      Complex.norm_real]
    exact hy
  have bd : ∀ x : ℝ, 0 ≤ x → x ≤ c → ∀ z ∈ closedBall (x:ℂ) r, ‖respZ μG s L z‖ ≤ A * (L:ℝ) ^ 4 := by
    intro x h1 h2 z hz'
    refine (respZ_bound μG hs hB0 hB hL0 hr.le hrR (hz x h1 h2) z hz').trans ?_
    calc _ = respConst B R r * (L:ℝ) ^ 4 := by unfold respConst; ring
      _ ≤ _ := mul_le_mul_of_nonneg_right hA (by positivity)
  obtain ⟨r0, ro⟩ := resp_small_o μG hs hsc hsi hL
  have hcl : ClearOfZeros μG s L R ((0:ℝ)) := hz 0 le_rfl hc.le
  have e2 : ((L - 1 : ℕ) : ℝ) = (L:ℝ) - 1 := by rw [Nat.cast_sub (by omega)]; simp
  rw [← e2]
  refine strip_decay (Lam := ((L - 1 : ℕ) : ℝ) * (2 / Real.pi)) hr hc ?_ ?_ ?_ hx0 hxc hy
  · refine DifferentiableOn.diffContOnCl fun z hz' => ?_
    rw [Complex.closure_reProdIm, closure_Ioo hc.ne, closure_Ioo (by linarith : -r ≠ r),
      Complex.mem_reProdIm] at hz'
    have h1 := hz z.re hz'.1.1 hz'.1.2 (z.re + z.im * Complex.I)
      (closedBall_subset_ball hrR (near _ _ (abs_le.mpr hz'.2)))
    rw [Complex.re_add_im] at h1
    exact (respZ_diff μG hs h1.1 h1.2).differentiableWithinAt
  · intro x y h1 h2 h3
    exact bd x h1 h2 _ (near x y h3)
  · intro y hy
    refine edge_of_power hr hM0 hy ?_
    have hin : ((y:ℂ) * Complex.I) ∈ closedBall (0:ℂ) r := by simpa using near 0 y hy
    have hb1 : ∀ w ∈ closedBall (0:ℂ) r, ‖respZ μG s L w‖ ≤ A * (L:ℝ) ^ 4 := fun w hw =>
      bd 0 le_rfl hc.le w (by simpa using hw)
    rcases hy.lt_or_eq with hlt | heq
    · have hdO : DifferentiableOn ℂ (respZ μG s L) (ball 0 r) := by
        intro w hw
        have hw' : w ∈ ball (((0:ℝ):ℂ)) R := by
          simpa using ball_subset_ball hrR.le hw
        exact (respZ_diff μG hs (hcl w hw').1 (hcl w hw').2).differentiableWithinAt
      have hmaps : Set.MapsTo (respZ μG s L) (ball 0 r)
          (closedBall (respZ μG s L 0) (A * (L:ℝ) ^ 4)) := by
        intro w hw
        rw [r0, mem_closedBall, dist_zero_right]
        exact hb1 w (ball_subset_closedBall hw)
      have := Complex.dist_le_mul_div_pow_of_mapsTo_ball_of_isLittleO hdO hmaps ro
        (z := (y:ℂ) * Complex.I) (by simpa using hlt)
      rw [r0, dist_zero_right, dist_zero_right, show L - 2 + 1 = L - 1 by omega] at this
      simpa using this
    · rw [heq, div_self hr.ne', one_pow, mul_one]
      exact hb1 _ hin

/-- a small response up to `b` makes a small leak at `b` -/
lemma leak_of_resp [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {L : ℕ} (hLE : Even L) (hL0 : 0 < L) {b E : ℝ}
    (hb0 : 0 ≤ b) (h : ∀ x : ℝ, 0 ≤ x → x ≤ b → ‖respZ μG s L x‖ ≤ E) :
    boxDefect μG (fun g => b * s g) L ≤ b * E := by
  have hone : ∀ x : ℝ, ‖ratioZ μG s L x‖ ≤ 1 := by
    intro x
    have hsx : Continuous fun g => x * s g := continuous_const.mul hs
    have h0 : 0 ≤ boxDefect μG (fun g => x * s g) L := by
      rcases lt_or_ge (boxDefect μG (fun g => x * s g) L) (1 / 50) with h | h
      · exact (boxDefect_pow μG hsx (fun g h => by rw [hsc g h]) (fun g => by rw [hsi g]) hLE hL0 h
          0).1
      · linarith
    have h1 : 0 ≤ 1 - boxDefect μG (fun g => x * s g) L := by
      have p2 := torZ_pos (μG := μG) hsx 1 L (2 * L) (2 * L) (2 * L)
      have p4 := torZ_pos (μG := μG) hsx 1 (2 * L) (2 * L) (2 * L) (2 * L)
      unfold boxDefect
      have : 0 ≤ torZ μG (fun g => x * s g) 1 (2 * L) (2 * L) (2 * L) (2 * L)
        / torZ μG (fun g => x * s g) 1 L (2 * L) (2 * L) (2 * L) ^ 2 := by positivity
      linarith
    rw [ratioZ_real, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg h1]
    linarith
  have hder : ∀ x ∈ Set.Icc (0:ℝ) b, HasDerivWithinAt (fun t : ℝ => ratioZ μG s L t)
      (-(respZ μG s L x * ratioZ μG s L x)) (Set.Icc 0 b) x := fun x _ =>
    (ratioZ_deriv μG hs (complexZ_ne μG hs _ _ _ _ x)
      (complexZ_ne μG hs _ _ _ _ x)).comp_ofReal.hasDerivWithinAt
  have hbound : ∀ x ∈ Set.Ico (0:ℝ) b, ‖-(respZ μG s L x * ratioZ μG s L x)‖ ≤ E := by
    intro x hx
    rw [norm_neg, norm_mul]
    calc _ ≤ ‖respZ μG s L x‖ * 1 := mul_le_mul_of_nonneg_left (hone x) (norm_nonneg _)
      _ ≤ E := by rw [mul_one]; exact h x hx.1 hx.2.le
  have key := norm_image_sub_le_of_norm_deriv_le_segment' hder hbound b ⟨hb0, le_rfl⟩
  have e0 : ratioZ μG s L ((0:ℝ):ℂ) = 1 := by
    rw [ratioZ_real, boxDefect_zero]; simp
  rw [e0, ratioZ_real] at key
  have e1 : ((1 - boxDefect μG (fun g => b * s g) L : ℝ) : ℂ) - 1
      = ((-(boxDefect μG (fun g => b * s g) L) : ℝ) : ℂ) := by push_cast; ring
  rw [e1, Complex.norm_real, Real.norm_eq_abs, abs_neg, sub_zero, mul_comm] at key
  exact (le_abs_self _).trans key

/-- How much of the smallness at coupling `0` is left at coupling `b`, when poles keep a distance `r`
from the real couplings between `0` and `c`. -/
noncomputable def reach (r c b : ℝ) : ℝ :=
  2 / Real.pi * (Real.sinh (Real.pi / (2 * r) * (c - b)) / Real.sinh (Real.pi / (2 * r) * c))

/-- **The leak of one box, from the distance of its poles.**  Any compact group.  The box has side
`L = 2, 4, 8, ...`, and up to the coupling `c` neither of its two partition functions has a zero closer
than `R` to a real coupling.  Then at the coupling `b` its leak is at most a fourth power of `L` times
`exp (-(L - 1) · reach r c b)`, for any `r < R`.  Only this one size is asked about. -/
theorem leak_rate [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {B : ℝ} (hB0 : 0 < B) (hB : ∀ g, |s g| ≤ B)
    {k L : ℕ} (hL : L = 2 ^ k * 2) {r R c b : ℝ} (hr : 0 < r) (hrR : r < R) (hc : 0 < c)
    (hz : ∀ x : ℝ, 0 ≤ x → x ≤ c → ClearOfZeros μG s L R x) (hb0 : 0 ≤ b) (hbc : b ≤ c) :
    boxDefect μG (fun g => b * s g) L
      ≤ b * (respConst B R r * L ^ 4 * Real.exp (-((L - 1) * reach r c b))) := by
  have hpi := Real.pi_pos
  have hL2 : 2 ≤ L := by rw [hL]; have := Nat.one_le_two_pow (n := k); omega
  have hL1 : (0:ℝ) ≤ L - 1 := by
    have : (2:ℝ) ≤ L := by exact_mod_cast hL2
    linarith
  have hC0 : 0 ≤ respConst B R r := by unfold respConst; positivity
  have hS : 0 < Real.sinh (Real.pi / (2 * r) * c) := Real.sinh_pos_iff.mpr (by positivity)
  refine leak_of_resp μG hs hsc hsi (by rw [hL]; exact Even.mul_left (by decide) _) (by omega) hb0 ?_
  intro x hx0 hxb
  have h1 := resp_strip μG hs hsc hsi hB0 hB hL hr hrR hc le_rfl hz hx0 (hxb.trans hbc) (y := 0)
    (by simpa using hr.le)
  simp only [Complex.ofReal_zero, zero_mul, add_zero, mul_zero, Real.cos_zero, one_mul] at h1
  refine h1.trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (neg_le_neg ?_)) (by positivity))
  rw [mul_assoc]
  refine mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left ?_ (by positivity)) hL1
  refine div_le_div_of_nonneg_right (Real.sinh_le_sinh.mpr ?_) hS.le
  exact mul_le_mul_of_nonneg_left (by linarith) (by positivity)

/-- **The start.**  Up to the coupling `a` the poles keep some distance `r₀`, however small, and at `a`
itself the distance `R`.  Then the response of the box of side `L` is at most a fourth power of `L` times
`exp (-(L - 1) q)`, on the real stretch up to `a` and on the whole disc of radius `ρ < R` around `a`; the
rate `q` does not depend on `L`. -/
lemma resp_start [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {B : ℝ} (hB0 : 0 < B) (hB : ∀ g, |s g| ≤ B)
    {r₀ ρ R a : ℝ} (hr₀ : 0 < r₀) (hρ : 0 < ρ) (hρR : ρ < R) (ha1 : 1 ≤ a) :
    ∃ q : ℝ, 0 < q ∧ ∃ A : ℝ, 0 < A ∧ ∀ k L : ℕ, L = 2 ^ k * 2 →
      (∀ x : ℝ, 0 ≤ x → x ≤ a + 2 → ClearOfZeros μG s L r₀ x) → ClearOfZeros μG s L R a →
      (∀ x : ℝ, 0 ≤ x → x ≤ a → ‖respZ μG s L x‖ ≤ A * L ^ 4 * Real.exp (-((L - 1) * q))) ∧
      (∀ z ∈ closedBall (a:ℂ) ρ, ‖respZ μG s L z‖ ≤ A * L ^ 4 * Real.exp (-((L - 1) * q))) := by
  have hpi := Real.pi_pos
  set rs : ℝ := r₀ / 2 with hrs
  set r₁ : ℝ := min (r₀ / 4) (min 1 ρ) with hr₁
  have p1 : 0 < r₁ := by rw [hr₁]; positivity
  have p2 : r₁ ≤ r₀ / 4 := min_le_left _ _
  have p3 : r₁ ≤ 1 := (min_le_right _ _).trans (min_le_left _ _)
  have p4 : r₁ ≤ ρ := (min_le_right _ _).trans (min_le_right _ _)
  set ρ₂ : ℝ := (ρ + R) / 2 with hρ₂
  have q1 : ρ < ρ₂ := by rw [hρ₂]; linarith
  have q2 : ρ₂ < R := by rw [hρ₂]; linarith
  set c₀ : ℝ := a + 2 with hc₀
  have c0 : 0 < c₀ := by linarith
  set k₀ : ℝ := Real.pi / (2 * rs) with hk₀
  have hk₀0 : 0 < k₀ := by positivity
  have hk₀r : k₀ * r₁ ≤ Real.pi / 4 := by
    calc k₀ * r₁ ≤ k₀ * (r₀ / 4) := mul_le_mul_of_nonneg_left p2 hk₀0.le
      _ = Real.pi / 4 := by rw [hk₀, hrs]; field_simp
  have hS₀ : 0 < Real.sinh (k₀ * c₀) := Real.sinh_pos_iff.mpr (by positivity)
  have hS₁ : 0 < Real.sinh (k₀ * (c₀ - a - r₁)) :=
    Real.sinh_pos_iff.mpr (mul_pos hk₀0 (by rw [hc₀]; linarith))
  have hcos : 0 < Real.cos (k₀ * r₁) :=
    Real.cos_pos_of_mem_Ioo ⟨by have := mul_pos hk₀0 p1; linarith, by linarith⟩
  set q : ℝ := 2 / Real.pi * (Real.cos (k₀ * r₁)
    * (Real.sinh (k₀ * (c₀ - a - r₁)) / Real.sinh (k₀ * c₀))) with hq
  have hq0 : 0 < q := by positivity
  set θ : ℝ := Real.log (ρ₂ / ρ) / Real.log (ρ₂ / r₁) with hθ
  have hθ0 : 0 < θ := div_pos (Real.log_pos ((one_lt_div hρ).mpr q1))
    (Real.log_pos ((one_lt_div p1).mpr (p4.trans_lt q1)))
  have hθ1 : θ ≤ 1 := by
    rw [hθ, div_le_one (Real.log_pos ((one_lt_div p1).mpr (p4.trans_lt q1)))]
    exact Real.log_le_log (div_pos (hρ.trans q1) hρ)
      (div_le_div_of_nonneg_left (hρ.trans q1).le p1 p4)
  have hr0' : 0 < respConst B r₀ rs := by
    unfold respConst; have : 0 < r₀ - rs := by rw [hrs]; linarith
    positivity
  refine ⟨q * θ, by positivity, max (respConst B r₀ rs) (respConst B R ρ₂),
    hr0'.trans_le (le_max_left _ _), ?_⟩
  set A : ℝ := max (respConst B r₀ rs) (respConst B R ρ₂) with hA
  have hA0 : 0 < A := hr0'.trans_le (le_max_left _ _)
  intro k L hL h0 h1
  have hL2 : 2 ≤ L := by rw [hL]; have := Nat.one_le_two_pow (n := k); omega
  have hL0 : 0 < L := by omega
  have hL1 : (0:ℝ) < L - 1 := by
    have : (2:ℝ) ≤ L := by exact_mod_cast hL2
    linarith
  have hM : 0 < A * (L:ℝ) ^ 4 := by positivity
  have first := fun (x y : ℝ) (h1 : 0 ≤ x) (h2 : x ≤ c₀) (h3 : |y| ≤ rs) =>
    resp_strip μG hs hsc hsi hB0 hB hL (r := rs) (R := r₀) (c := c₀) (A := A) (by positivity)
      (by rw [hrs]; linarith) c0 (le_max_left _ _) (fun x h h' => h0 x h h') h1 h2 h3
  -- there the rate is at least `q`
  have rate : ∀ x y : ℝ, x ≤ a + r₁ → |y| ≤ r₁ → q ≤ 2 / Real.pi * (Real.cos (k₀ * y)
      * (Real.sinh (k₀ * (c₀ - x)) / Real.sinh (k₀ * c₀))) := by
    intro x y hx hy
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    refine mul_le_mul ?_ ?_ (by positivity) ?_
    · rw [← Real.cos_abs (k₀ * y), abs_mul, abs_of_pos hk₀0]
      exact Real.cos_le_cos_of_nonneg_of_le_pi (by positivity) (by linarith)
        (mul_le_mul_of_nonneg_left hy hk₀0.le)
    · refine div_le_div_of_nonneg_right (Real.sinh_le_sinh.mpr ?_) hS₀.le
      exact mul_le_mul_of_nonneg_left (by linarith) hk₀0.le
    · refine (Real.cos_pos_of_mem_Ioo (abs_lt.mp ?_)).le
      rw [abs_mul, abs_of_pos hk₀0]
      have := mul_le_mul_of_nonneg_left hy hk₀0.le
      linarith
  have step1 : ∀ x y : ℝ, 0 ≤ x → x ≤ a + r₁ → |y| ≤ r₁ →
      ‖respZ μG s L (x + y * Complex.I)‖ ≤ A * L ^ 4 * Real.exp (-((L - 1) * q)) := by
    intro x y h1 h2 h3
    refine (first x y h1 (by rw [hc₀]; linarith) (h3.trans (by rw [hrs]; linarith))).trans ?_
    refine mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (neg_le_neg ?_)) hM.le
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left (rate x y h2 h3) hL1.le
  refine ⟨fun x hx0 hxa => ?_, ?_⟩
  · have h2 := step1 x 0 hx0 (by linarith) (by simpa using p1.le)
    simp only [Complex.ofReal_zero, zero_mul, add_zero] at h2
    refine h2.trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (neg_le_neg ?_)) hM.le)
    exact mul_le_mul_of_nonneg_left (mul_le_of_le_one_right hq0.le hθ1) hL1.le
  · have hdisc : ∀ z ∈ closedBall (a:ℂ) r₁,
        ‖respZ μG s L z‖ ≤ A * (L:ℝ) ^ 4 * Real.exp (-((L - 1) * q)) := by
      intro z hz
      have hz1 : ‖z - a‖ ≤ r₁ := by rw [← dist_eq_norm]; exact hz
      have e1 := (Complex.abs_re_le_norm (z - a)).trans hz1
      have e2 := (Complex.abs_im_le_norm (z - a)).trans hz1
      simp only [Complex.sub_re, Complex.sub_im, Complex.ofReal_re, Complex.ofReal_im, sub_zero]
        at e1 e2
      have e3 := abs_le.mp e1
      have := step1 z.re z.im (by linarith) (by linarith) e2
      rwa [Complex.re_add_im] at this
    have hwide := disc_spread p1 p4 q1 hM (mul_nonneg hL1.le hq0.le)
      (fun z hz => by
        have := h1 z (closedBall_subset_ball q2 hz)
        exact (respZ_diff μG hs this.1 this.2).differentiableWithinAt)
      (fun z hz => by
        refine (respZ_bound μG hs hB0 hB hL0 (hρ.le.trans q1.le) q2 h1 z hz).trans ?_
        calc _ = respConst B R ρ₂ * (L:ℝ) ^ 4 := by unfold respConst; ring
          _ ≤ _ := mul_le_mul_of_nonneg_right (le_max_right _ _) (by positivity)) hdisc
    intro z hz
    refine (hwide z hz).trans (le_of_eq ?_)
    rw [← hθ]; congr 2; ring

/-- **The response, when the poles come close somewhere and keep further away later.**  Then the late
distance `R` alone sets how the rate falls with the coupling: `C exp (-π b / 2ρ)`, for any `ρ < R`. -/
lemma resp_late [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {B : ℝ} (hB0 : 0 < B) (hB : ∀ g, |s g| ≤ B)
    {r₀ ρ R a : ℝ} (hr₀ : 0 < r₀) (hρ : 0 < ρ) (hρR : ρ < R) (ha1 : 1 ≤ a) :
    ∃ C : ℝ, 0 < C ∧ ∃ A : ℝ, 0 < A ∧ ∀ k L : ℕ, L = 2 ^ k * 2 → ∀ b : ℝ,
      (∀ x : ℝ, 0 ≤ x → x ≤ a + 2 → ClearOfZeros μG s L r₀ x) →
      (∀ x : ℝ, a ≤ x → x ≤ max a b + 1 → ClearOfZeros μG s L R x) → ∀ x : ℝ, 0 ≤ x → x ≤ b →
      ‖respZ μG s L x‖
        ≤ A * L ^ 4 * Real.exp (-((L - 1) * (C * Real.exp (-(Real.pi / (2 * ρ) * b))))) := by
  have hpi := Real.pi_pos
  obtain ⟨q, hq0, A₀, hA₀, H⟩ := resp_start μG hs hsc hsi hB0 hB hr₀ hρ hρR ha1
  set κ : ℝ := Real.pi / (2 * ρ) with hκ
  have hκ0 : 0 < κ := by positivity
  set C₂ : ℝ := q * (Real.sinh κ * Real.exp (-κ) * Real.exp (κ * a)) with hC₂
  have hC₂0 : 0 < C₂ := by
    have := Real.sinh_pos_iff.mpr hκ0
    positivity
  refine ⟨min q C₂, lt_min hq0 hC₂0, max A₀ (respConst B R ρ), hA₀.trans_le (le_max_left _ _), ?_⟩
  set A : ℝ := max A₀ (respConst B R ρ) with hA
  have hA0 : 0 < A := hA₀.trans_le (le_max_left _ _)
  intro k L hL b h0 h1 x hx0 hxb
  have hL2 : 2 ≤ L := by rw [hL]; have := Nat.one_le_two_pow (n := k); omega
  have hL0 : 0 < L := by omega
  have hL1 : (0:ℝ) < L - 1 := by
    have : (2:ℝ) ≤ L := by exact_mod_cast hL2
    linarith
  have hb0 : 0 ≤ b := hx0.trans hxb
  have hM : 0 ≤ A * (L:ℝ) ^ 4 := by positivity
  obtain ⟨s1, s2⟩ := H k L hL h0 (h1 a le_rfl (by have := le_max_left a b; linarith))
  have up : ∀ t : ℝ, A₀ * (L:ℝ) ^ 4 * Real.exp t ≤ A * (L:ℝ) ^ 4 * Real.exp t := fun t =>
    mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity))
      (Real.exp_pos _).le
  have hexp1 : Real.exp (-(κ * b)) ≤ 1 := by
    rw [Real.exp_le_one_iff]; have := mul_nonneg hκ0.le hb0; linarith
  rcases le_or_gt x a with hxa | hxa
  · -- up to `a` the start is enough
    refine ((s1 x hx0 hxa).trans (up _)).trans
      (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (neg_le_neg ?_)) hM)
    refine mul_le_mul_of_nonneg_left ?_ hL1.le
    calc min q C₂ * Real.exp (-(κ * b)) ≤ q * 1 :=
          mul_le_mul (min_le_left _ _) hexp1 (Real.exp_pos _).le hq0.le
      _ = q := mul_one q
  · have hab : a ≤ b := hxa.le.trans hxb
    rw [max_eq_right hab] at h1
    set h : ℝ := b - a + 1 with hh
    have hh1 : 1 ≤ h := by linarith
    have near : ∀ x y : ℝ, |y| ≤ ρ → ((a:ℂ) + (x + y * Complex.I))
        ∈ closedBall ((a + x : ℝ) : ℂ) ρ := by
      intro x y hy
      rw [mem_closedBall, dist_eq_norm]
      have : (a:ℂ) + (x + y * Complex.I) - ((a + x : ℝ) : ℂ) = y * Complex.I := by push_cast; ring
      rw [this, norm_mul, Complex.norm_I, mul_one, Complex.norm_real]
      exact hy
    have second := strip_decay (f := fun z => respZ μG s L (a + z)) (r := ρ) (c := h)
      (M := A * (L:ℝ) ^ 4) (Lam := (L - 1) * q) hρ (by linarith) (by
        refine DifferentiableOn.diffContOnCl fun z hz' => ?_
        rw [Complex.closure_reProdIm, closure_Ioo (by linarith : (0:ℝ) ≠ h),
          closure_Ioo (by linarith : -ρ ≠ ρ), Complex.mem_reProdIm] at hz'
        have h2 := h1 (a + z.re) (by linarith [hz'.1.1]) (by linarith [hz'.1.2])
          (a + (z.re + z.im * Complex.I))
          (closedBall_subset_ball hρR (near _ _ (abs_le.mpr hz'.2)))
        rw [Complex.re_add_im] at h2
        exact ((respZ_diff μG hs h2.1 h2.2).comp z
          (differentiableAt_id.const_add _)).differentiableWithinAt)
      (fun x y hx hx' hy => by
        refine (respZ_bound μG hs hB0 hB hL0 hρ.le hρR (h1 (a + x) (by linarith) (by linarith)) _
          (near x y hy)).trans ?_
        calc _ = respConst B R ρ * (L:ℝ) ^ 4 := by unfold respConst; ring
          _ ≤ _ := mul_le_mul_of_nonneg_right (le_max_right _ _) (by positivity))
      (fun y hy => by
        have e := near 0 y hy
        simp only [Complex.ofReal_zero, zero_add, add_zero] at e
        refine ((s2 _ e).trans (up _)).trans
          (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (neg_le_neg ?_)) hM)
        exact mul_le_of_le_one_right (by positivity) (Real.cos_le_one _))
      (x := x - a) (y := 0) (by linarith) (by linarith) (by simpa using hρ.le)
    simp only [Complex.ofReal_zero, zero_mul, add_zero, mul_zero, Real.cos_zero, one_mul] at second
    rw [show (a:ℂ) + ((x - a : ℝ) : ℂ) = x by push_cast; ring] at second
    refine second.trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (neg_le_neg ?_)) hM)
    rw [← hκ]
    have hSh : 0 < Real.sinh (κ * h) := Real.sinh_pos_iff.mpr (by positivity)
    have hS1 : 0 < Real.sinh κ := Real.sinh_pos_iff.mpr hκ0
    have g1 : Real.sinh κ * Real.exp (-(κ * h)) ≤ Real.sinh (κ * (h - (x - a))) / Real.sinh (κ * h) := by
      rw [le_div_iff₀ hSh]
      have g2 : Real.sinh (κ * h) ≤ Real.exp (κ * h) := by
        rw [Real.sinh_eq]; have := Real.exp_pos (κ * h); have := Real.exp_pos (-(κ * h)); linarith
      calc Real.sinh κ * Real.exp (-(κ * h)) * Real.sinh (κ * h)
          ≤ Real.sinh κ * Real.exp (-(κ * h)) * Real.exp (κ * h) :=
            mul_le_mul_of_nonneg_left g2 (by positivity)
        _ = Real.sinh κ := by rw [mul_assoc, ← Real.exp_add]; simp
        _ ≤ _ := Real.sinh_le_sinh.mpr (by
            have : 1 ≤ h - (x - a) := by rw [hh]; linarith
            nlinarith)
    have g3 : Real.exp (-(κ * h)) = Real.exp (-κ) * Real.exp (κ * a) * Real.exp (-(κ * b)) := by
      rw [← Real.exp_add, ← Real.exp_add, hh]; congr 1; ring
    calc ((L:ℝ) - 1) * (min q C₂ * Real.exp (-(κ * b)))
        ≤ (L - 1) * (C₂ * Real.exp (-(κ * b))) :=
          mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right (min_le_right _ _) (Real.exp_pos _).le)
            hL1.le
      _ = (L - 1) * q * (Real.sinh κ * Real.exp (-(κ * h))) := by rw [g3, hC₂]; ring
      _ ≤ _ := mul_le_mul_of_nonneg_left g1 (by positivity)

/-- **The response, when the poles stay outside the quarter-turn line.**  Up to the coupling `a + 2` the
poles keep some distance `r₀`, and from `a` on they stay outside the line `quarterLine κ`.  Then the rate at
which the response falls with the side `L` is a fixed multiple of the textbook's grid step. -/
lemma resp_meters [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {B : ℝ} (hB0 : 0 < B) (hB : ∀ g, |s g| ≤ B)
    {r₀ κ a : ℝ} (hr₀ : 0 < r₀) (hκ : 0 ≤ κ) (hca : quarterSlack (κ + 1) ≤ a) :
    ∃ mu : ℝ, 0 < mu ∧ ∀ b : ℝ, 1 ≤ b → ∃ A : ℝ, 0 < A ∧
      ∀ k L : ℕ, L = 2 ^ k * 2 →
      (∀ x : ℝ, 0 ≤ x → x ≤ a + 2 → ClearOfZeros μG s L r₀ x) →
      (∀ x : ℝ, a ≤ x → x ≤ max a b + 2 → ClearOfZeros μG s L (quarterLine κ x) x) →
      ∀ x : ℝ, 0 ≤ x → x ≤ b →
      ‖respZ μG s L x‖ ≤ A * L ^ 4 * Real.exp (-((L - 1) * (mu * twoLoopStep b))) := by
  have hpi := Real.pi_pos
  have hκ' : 0 ≤ κ + 1 := by linarith
  set c := quarterSlack (κ + 1) with hc
  have c0 : 0 < c := by rw [hc]; unfold quarterSlack; positivity
  have cmono : quarterSlack κ ≤ c := by
    rw [hc]; unfold quarterSlack
    refine div_le_div_of_nonneg_right ?_ (by norm_num)
    exact mul_le_mul_of_nonneg_left (by linarith) (by positivity)
  have a4 : 4 ≤ a := (quarterLine_bounds hκ' hca).1
  have a0 : 0 < a := by linarith
  -- the line used is inside the line that is kept
  have gap : ∀ x : ℝ, 0 < x → quarterLine κ x - quarterLine (κ + 1) x = 33 / (8 * Real.pi) / x ^ 2 := by
    intro x hx; unfold quarterLine; ring
  have inside : ∀ x : ℝ, 0 < x → quarterLine (κ + 1) x < quarterLine κ x := by
    intro x hx
    have h1 := gap x hx
    have : 0 < 33 / (8 * Real.pi) / x ^ 2 := by positivity
    linarith
  obtain ⟨-, b1, -⟩ := quarterLine_bounds hκ' hca
  have ρ0 : 0 < quarterLine (κ + 1) a := lt_of_lt_of_le (by positivity) b1
  obtain ⟨q, hq0, A₀, hA₀, H⟩ := resp_start μG hs hsc hsi hB0 hB hr₀ ρ0 (inside a a0) (by linarith : 1 ≤ a)
  set K : ℝ := (8 * Real.pi ^ 2 / 33) ^ ((51:ℝ) / 121) with hK
  have hK0 : 0 < K := by positivity
  set G₀ : ℝ := Real.exp (51 / 121 * Real.log (2 * a) - 4 * Real.pi ^ 2 / 33 * a + c / a) with hG₀
  have hG₀0 : 0 < G₀ := Real.exp_pos _
  have s10 : 0 < twoLoopStep 1 := twoLoopStep_pos le_rfl
  refine ⟨min (q / twoLoopStep 1) (q / (2 * G₀ * K)),
    lt_min (by positivity) (by positivity), fun b hb1 => ?_⟩
  set mu : ℝ := min (q / twoLoopStep 1) (q / (2 * G₀ * K)) with hmu
  have hstep : ∀ x : ℝ, 1 ≤ x → x ≤ b → twoLoopStep b ≤ twoLoopStep x := fun x h1 h2 =>
    twoLoopStep_anti.antitoneOn h1 (h1.trans h2) h2
  have sb0 : 0 < twoLoopStep b := twoLoopStep_pos hb1
  have b0 : 0 < b := by linarith
  set Ab : ℝ := 4096 * 2 ^ 2 * B * (b + 2) ^ 4 / (33 / (8 * Real.pi)) ^ 2 with hAb
  refine ⟨max A₀ Ab, hA₀.trans_le (le_max_left _ _), ?_⟩
  set A : ℝ := max A₀ Ab with hA
  have hA0 : 0 < A := hA₀.trans_le (le_max_left _ _)
  intro k L hL h0 h1 x hx0 hxb
  have hL2 : 2 ≤ L := by rw [hL]; have := Nat.one_le_two_pow (n := k); omega
  have hL0 : 0 < L := by omega
  have hL1 : (0:ℝ) < L - 1 := by
    have : (2:ℝ) ≤ L := by exact_mod_cast hL2
    linarith
  have hM : 0 ≤ A * (L:ℝ) ^ 4 := by positivity
  obtain ⟨s1, s2⟩ := H k L hL h0 (h1 a le_rfl (by have := le_max_left a b; linarith))
  have up : ∀ t : ℝ, A₀ * (L:ℝ) ^ 4 * Real.exp t ≤ A * (L:ℝ) ^ 4 * Real.exp t := fun t =>
    mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity))
      (Real.exp_pos _).le
  rcases le_or_gt x a with hxa | hxa
  · -- up to `a` the start is enough
    refine ((s1 x hx0 hxa).trans (up _)).trans
      (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (neg_le_neg ?_)) hM)
    refine mul_le_mul_of_nonneg_left ?_ hL1.le
    calc mu * twoLoopStep b ≤ q / twoLoopStep 1 * twoLoopStep 1 :=
          mul_le_mul (min_le_left _ _) (hstep 1 le_rfl hb1) sb0.le (by positivity)
      _ = q := by field_simp
  · have hab : a ≤ b := hxa.le.trans hxb
    have x0 : 0 < x := a0.trans hxa
    have hcx : c ≤ x := hca.trans hxa.le
    rw [max_eq_right hab] at h1
    -- every point under the inner line lies in a disc without poles
    have pt : ∀ z : ℂ, a ≤ z.re → z.re ≤ x + 2 → |z.im| ≤ quarterLine (κ + 1) (max z.re a) →
        z ∈ closedBall (z.re : ℂ) (quarterLine (κ + 1) z.re) := by
      intro z h2 _ h3
      rw [max_eq_left h2] at h3
      rw [mem_closedBall, dist_eq_norm]
      have : z - (z.re : ℂ) = z.im * Complex.I := by
        rw [sub_eq_iff_eq_add']; exact (Complex.re_add_im z).symm
      rw [this, norm_mul, Complex.norm_I, mul_one, Complex.norm_real]
      exact h3
    have key := graph_decay (f := respZ μG s L) (g := stepZ c) (Y := fun t => quarterLine (κ + 1) (max t a))
      (x₀ := a) (x₁ := x + 2) (M := A * (L:ℝ) ^ 4) (Lam := (L - 1) * q) (G₀ := G₀)
      (η := (stepZ c x).re / 2) (b := x) (by linarith) (by
        have hm : ∀ t : ℝ, max t a ≠ 0 := fun t => (a0.trans_le (le_max_right _ _)).ne'
        unfold quarterLine
        have h1 : ∀ t : ℝ, 44 * Real.pi ^ 2 * max t a ≠ 0 := fun t => by have := hm t; positivity
        have h2 : ∀ t : ℝ, max t a ^ 2 ≠ 0 := fun t => pow_ne_zero 2 (hm t)
        have cm : Continuous fun t : ℝ => max t a := continuous_id.max continuous_const
        exact continuous_const.mul ((continuous_const.add
          (continuous_const.div (continuous_const.mul cm) h1)).sub
          (continuous_const.div (cm.pow 2) h2)))
      (fun t => lt_of_lt_of_le (by positivity)
        (quarterLine_bounds hκ' (hca.trans (le_max_right t a))).2.1)
      (fun z h2 h3 h4 => by
        have h5 := h1 z.re h2 (by linarith) z (closedBall_subset_ball (inside _ (a0.trans_le h2))
          (pt z h2 h3 h4))
        exact respZ_diff μG hs h5.1 h5.2)
      (fun z h2 _ _ => stepZ_diff (a0.trans_le h2))
      (fun z h2 h3 h4 => by
        have zr0 : 0 < z.re := a0.trans_le h2
        have hz2 : c ≤ z.re := hca.trans h2
        obtain ⟨-, w1, -⟩ := quarterLine_bounds hκ' hz2
        obtain ⟨-, v1, v2⟩ := quarterLine_bounds hκ (cmono.trans hz2)
        have w0 : 0 < quarterLine (κ + 1) z.re := lt_of_lt_of_le (by positivity) w1
        have v0 : 0 < quarterLine κ z.re := lt_of_lt_of_le (by positivity) v1
        refine (respZ_bound μG hs hB0 hB hL0 w0.le (inside _ zr0) (h1 z.re h2 (by linarith)) z
          (pt z h2 h3 h4)).trans ?_
        rw [gap _ zr0]
        have e1 : 4096 * quarterLine κ z.re ^ 2 * B * (L:ℝ) ^ 4 / (33 / (8 * Real.pi) / z.re ^ 2) ^ 2
            = 4096 * quarterLine κ z.re ^ 2 * B * z.re ^ 4 / (33 / (8 * Real.pi)) ^ 2 * (L:ℝ) ^ 4 := by
          field_simp
        rw [e1]
        refine mul_le_mul_of_nonneg_right (le_trans ?_ (le_max_right _ _)) (by positivity)
        rw [hAb]
        have e2 : quarterLine κ z.re ^ 2 ≤ 2 ^ 2 := pow_le_pow_left₀ v0.le v2 2
        have e3 : z.re ^ 4 ≤ (b + 2) ^ 4 := pow_le_pow_left₀ zr0.le (by linarith) 4
        gcongr)
      (fun z h2 h3 => by
        rw [max_self] at h3
        refine (s2 z ?_).trans (up _)
        have h4 := pt z h2.ge (by rw [h2]; linarith) (by rw [h2, max_self]; exact h3)
        rwa [h2] at h4)
      hG₀0 (by
        have : 0 ≤ (stepZ c x).re := by rw [stepZ_real x0]; exact (Real.exp_pos _).le
        linarith) (by positivity)
      (fun z h2 h3 => by
        rw [max_self] at h3
        have := stepZ_left hκ' (z := z) (by rw [h2]; exact hca) (by rw [h2]; exact h3)
        rwa [h2] at this)
      (fun z h2 h3 => by
        have h4 : max (x + 2) a = x + 2 := max_eq_left (by linarith)
        rw [h4] at h3
        exact stepZ_right hκ' hcx h2 (by rw [h2]; exact h3))
      (fun z h2 h3 h4 => by
        rw [max_eq_left h2] at h4
        exact stepZ_curve hκ' (hca.trans h2) h4)
      hxa.le (by linarith)
    refine key.trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (neg_le_neg ?_)) hM)
    have k1 : twoLoopStep b ≤ K * (stepZ c x).re :=
      (hstep x (by linarith) hxb).trans (step_le_stepZ c0.le x0)
    calc ((L:ℝ) - 1) * (mu * twoLoopStep b)
        ≤ (L - 1) * (q / (2 * G₀ * K) * (K * (stepZ c x).re)) := by
          refine mul_le_mul_of_nonneg_left ?_ hL1.le
          exact mul_le_mul (min_le_right _ _) k1 sb0.le (by positivity)
      _ = (L - 1) * q / G₀ * ((stepZ c x).re - (stepZ c x).re / 2) := by field_simp; ring

end Boxes

section GapRate

/-- `SU(n)`, Wilson's action at the coupling `β`: in every box of side `2^(k+1) L` any two readings of the
space links, one on each of two time slices, lose touch at least at the rate `m` per grid step, up to half
the box. -/
def GapAtLeast (n : ℕ) [NeZero n] (β m : ℝ) (L : ℕ) : Prop :=
  ∀ (k M : ℕ) (_ : M = 2 ^ (k + 1) * L) (t : ℕ) (_ : 0 < t) (_ : 2 * t ≤ M)
    (h0 : 0 < M) (h1 : t < M)
    {F H : ((Fin M × Fin M × Fin M) × Fin 3 → SU n) → ℝ}, Continuous F → Continuous H →
    ∀ {MF MH : ℝ}, (∀ x, |F x| ≤ MF) → (∀ x, |H x| ≤ MH) →
    |boxMean (haarSU n) (wilson n β) M M M M
          (fun U => F (slice U ⟨0, h0⟩) * H (slice U ⟨t, h1⟩))
        - boxMean (haarSU n) (wilson n β) M M M M (fun U => F (slice U ⟨0, h0⟩))
          * boxMean (haarSU n) (wilson n β) M M M M (fun U => H (slice U ⟨t, h1⟩))|
      ≤ 4 * MF * MH * Real.exp (-(m * t))

/-- a box that leaks little enough has the gap `m` -/
lemma gap_of_leak (n : ℕ) [NeZero n] {β m : ℝ} {L : ℕ} (hL : Even L) (hL0 : 0 < L) (hm : 0 < m)
    (h : 50 * boxDefect (haarSU n) (wilson n β) L ≤ Real.exp (-(m * L))) : GapAtLeast n β m L := by
  intro k M hM t ht0 ht h0 h1 F H hF hH MF MH hMF hMH
  have hL' : (0:ℝ) < L := Nat.cast_pos.mpr hL0
  refine (one_box_gap_explicit (haarSU n) (wilson_cont n β) (wilson_class n β) (wilson_inv n β)
    hL hL0 (Real.exp_pos _) (by rw [Real.exp_lt_one_iff]; nlinarith) h hM ht0 ht h0 h1 hF hH hMF
    hMH).trans (le_of_eq ?_)
  rw [← Real.exp_mul]
  congr 2
  field_simp

lemma GapAtLeast.mono {n : ℕ} [NeZero n] {β m m' : ℝ} {L : ℕ} (h : GapAtLeast n β m L) (hm : m' ≤ m) :
    GapAtLeast n β m' L := by
  intro k M hM t ht0 ht h0 h1 F H hF hH MF MH hMF hMH
  refine (h k M hM t ht0 ht h0 h1 hF hH hMF hMH).trans ?_
  have a1 : 0 ≤ MF := (abs_nonneg _).trans (hMF fun _ => 1)
  have a2 : 0 ≤ MH := (abs_nonneg _).trans (hMH fun _ => 1)
  refine mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (neg_le_neg ?_)) (by positivity)
  exact mul_le_mul_of_nonneg_right hm (Nat.cast_nonneg t)

/-- a leak that falls with the side at the rate `q`, from some size on, gives every gap below `q` -/
lemma gap_of_rate (n : ℕ) [NeZero n] {β q A m : ℝ} (hm0 : 0 < m) (hmq : m < q) (N : ℕ)
    (h : ∀ k : ℕ, N ≤ k → ∀ L : ℕ, L = 2 ^ k * 2 → boxDefect (haarSU n) (fun g => β * wilson n 1 g) L
      ≤ A * L ^ 4 * Real.exp (-((L - 1) * q))) : ∃ L : ℕ, 0 < L ∧ GapAtLeast n β m L := by
  set K : ℝ := 50 * A * Real.exp q with hK
  have hqm : 0 < q - m := by linarith
  -- a power loses against the exponential
  have lim : Tendsto (fun x : ℝ => K / (q - m) ^ 4 * (((q - m) * x) ^ 4 * Real.exp (-((q - m) * x))))
      atTop (𝓝 0) := by
    have h1 := (Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero 4).comp
      (tendsto_id.const_mul_atTop hqm)
    simpa [Function.comp_def] using h1.const_mul (K / (q - m) ^ 4)
  have lim2 : Tendsto (fun k : ℕ => ((2 ^ k * 2 : ℕ) : ℝ)) atTop atTop := by
    refine tendsto_natCast_atTop_atTop.comp ?_
    refine tendsto_atTop_mono (f := fun k : ℕ => k) (fun k => ?_) tendsto_id
    have : k < 2 ^ k := Nat.lt_two_pow_self
    show k ≤ 2 ^ k * 2
    omega
  obtain ⟨k, hk, hkN⟩ := (((lim.comp lim2).eventually (gt_mem_nhds one_pos)).and
    (eventually_ge_atTop N)).exists
  simp only [Function.comp_apply] at hk
  have key := h k hkN _ rfl
  set L : ℕ := 2 ^ k * 2 with hL
  have hL0 : 0 < L := by positivity
  refine ⟨L, hL0, gap_of_leak n (Even.mul_left (by decide) _) hL0 hm0 ?_⟩
  rw [wilson_mul]
  have e : 50 * (A * L ^ 4 * Real.exp (-((L - 1) * q)))
      = K / (q - m) ^ 4 * (((q - m) * L) ^ 4 * Real.exp (-((q - m) * L))) * Real.exp (-(m * L)) := by
    have e1 : Real.exp (-(((L:ℝ) - 1) * q)) = Real.exp q * Real.exp (-((q - m) * L))
        * Real.exp (-(m * L)) := by rw [← Real.exp_add, ← Real.exp_add]; congr 1; ring
    rw [e1, hK]
    field_simp
  calc 50 * boxDefect (haarSU n) (fun g => β * wilson n 1 g) L
      ≤ 50 * (A * L ^ 4 * Real.exp (-((L - 1) * q))) := mul_le_mul_of_nonneg_left key (by norm_num)
    _ = _ := e
    _ ≤ 1 * Real.exp (-(m * L)) := mul_le_mul_of_nonneg_right hk.le (Real.exp_pos _).le
    _ = _ := one_mul _

lemma wilson_bounded (n : ℕ) [NeZero n] : ∃ B : ℝ, 0 < B ∧ ∀ g, |wilson n 1 g| ≤ B := by
  obtain ⟨B, hB⟩ := (isCompact_range (continuous_abs.comp (wilson_cont n 1))).bddAbove
  exact ⟨max B 1, lt_of_lt_of_le one_pos (le_max_right _ _), fun g =>
    (hB ⟨g, rfl⟩).trans (le_max_left _ _)⟩

/-- **How near the poles of ever larger boxes come.**  `SU(n)`, Wilson's action.  From some size on, no
box of side `L = 2, 4, 8, ...` has a zero closer than `R x` to a real coupling `x` between `a` and `b`:
neither the partition function of the box `L × 2L × 2L × 2L` nor that of the box `2L` wide on every side.
Small boxes may do what they like. -/
def PolesOutside (n : ℕ) [NeZero n] (R : ℝ → ℝ) (a b : ℝ) : Prop :=
  ∃ N : ℕ, ∀ k : ℕ, N ≤ k → ∀ x : ℝ, a ≤ x → x ≤ b →
    ClearOfZeros (haarSU n) (wilson n 1) (2 ^ k * 2) (R x) x

/-- **The mass gap from the distance of the poles, with numbers.**  `SU(n)`, Wilson's action.  Up to the
coupling `c` the poles of ever larger boxes keep the distance `R`.  Then at every coupling `β` between `0`
and `c`, every rate `m` below `reach r c β`, `r < R`, is a mass gap in grid steps. -/
theorem gap_of_margin (n : ℕ) [NeZero n] {r R c β m : ℝ} (hr : 0 < r) (hrR : r < R) (hc : 0 < c)
    (hz : PolesOutside n (fun _ => R) 0 c) (hβ0 : 0 ≤ β) (hβc : β ≤ c) (hm0 : 0 < m)
    (hm : m < reach r c β) : ∃ L : ℕ, 0 < L ∧ GapAtLeast n β m L := by
  obtain ⟨B, hB0, hB⟩ := wilson_bounded n
  obtain ⟨N, hN⟩ := hz
  refine gap_of_rate n (A := β * respConst B R r) hm0 hm N fun k hk L hL => ?_
  have := leak_rate (haarSU n) (wilson_cont n 1) (wilson_class n 1) (wilson_inv n 1) hB0 hB hL hr hrR
    hc (fun x h1 h2 => by rw [hL]; exact hN k hk x h1 h2) hβ0 hβc
  exact this.trans (le_of_eq (by ring))

/-- far from the end of the strip the reach is a plain exponential -/
lemma reach_lim {r : ℝ} (hr : 0 < r) (b : ℝ) :
    Tendsto (fun c => reach r c b) atTop (𝓝 (2 / Real.pi * Real.exp (-(Real.pi * b / (2 * r))))) := by
  have hpi := Real.pi_pos
  set k := Real.pi / (2 * r) with hk
  have hk0 : 0 < k := by positivity
  have e : ∀ c, 0 < c → reach r c b = 2 / Real.pi * ((Real.exp (-(k * b)) - Real.exp (k * b)
      * Real.exp (-(2 * k * c))) / (1 - Real.exp (-(2 * k * c)))) := by
    intro c hc
    have hS : 0 < Real.sinh (k * c) := Real.sinh_pos_iff.mpr (by positivity)
    have h1 : Real.exp (-(2 * k * c)) < 1 := by rw [Real.exp_lt_one_iff]; nlinarith [mul_pos hk0 hc]
    unfold reach
    rw [← hk]
    congr 1
    rw [div_eq_div_iff hS.ne' (by linarith), Real.sinh_eq, Real.sinh_eq]
    have a1 : Real.exp (k * (c - b)) = Real.exp (k * c) * Real.exp (-(k * b)) := by
      rw [← Real.exp_add]; congr 1; ring
    have a2 : Real.exp (-(k * (c - b))) = Real.exp (-(k * c)) * Real.exp (k * b) := by
      rw [← Real.exp_add]; congr 1; ring
    have a3 : Real.exp (-(2 * k * c)) = Real.exp (-(k * c)) * Real.exp (-(k * c)) := by
      rw [← Real.exp_add]; congr 1; ring
    have a4 : Real.exp (k * c) * Real.exp (-(k * c)) = 1 := by rw [← Real.exp_add]; simp
    rw [a1, a2, a3]
    linear_combination ((Real.exp (k * b) - Real.exp (-(k * b))) * Real.exp (-(k * c)) / 2) * a4
  have t0 : Tendsto (fun c : ℝ => Real.exp (-(2 * k * c))) atTop (𝓝 0) :=
    Real.tendsto_exp_neg_atTop_nhds_zero.comp (tendsto_id.const_mul_atTop (by positivity))
  have t1 := ((((t0.const_mul (Real.exp (k * b))).const_sub (Real.exp (-(k * b)))).div
    (t0.const_sub 1) (by norm_num)).const_mul (2 / Real.pi))
  have e2 : 2 / Real.pi * ((Real.exp (-(k * b)) - Real.exp (k * b) * 0) / (1 - 0))
      = 2 / Real.pi * Real.exp (-(Real.pi * b / (2 * r))) := by
    rw [mul_zero, sub_zero, sub_zero, div_one, hk]
    congr 3; ring
  rw [e2] at t1
  refine t1.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with c hc
  exact (e c hc).symm

/-- **One distance for all couplings, one formula for the gap.**  `SU(n)`, Wilson's action.  If the poles
of ever larger boxes keep the distance `R` from every coupling from zero up, then at every coupling `β ≥ 0` every
rate below `(2/π) exp (-π β / 2R)` is a mass gap, in grid steps. -/
theorem gap_everywhere_of_margin (n : ℕ) [NeZero n] {R : ℝ} (hR : 0 < R)
    (hz : ∀ b : ℝ, PolesOutside n (fun _ => R) 0 b) {β m : ℝ} (hβ : 0 ≤ β) (hm0 : 0 < m)
    (hm : m < 2 / Real.pi * Real.exp (-(Real.pi * β / (2 * R)))) :
    ∃ L : ℕ, 0 < L ∧ GapAtLeast n β m L := by
  -- a slightly narrower strip still does
  have h1 : Tendsto (fun r : ℝ => 2 / Real.pi * Real.exp (-(Real.pi * β / (2 * r)))) (𝓝[<] R)
      (𝓝 (2 / Real.pi * Real.exp (-(Real.pi * β / (2 * R))))) := by
    have : ContinuousAt (fun r : ℝ => 2 / Real.pi * Real.exp (-(Real.pi * β / (2 * r)))) R := by
      have : (2 * R) ≠ 0 := by positivity
      fun_prop (disch := assumption)
    exact this.tendsto.mono_left nhdsWithin_le_nhds
  obtain ⟨r, hr1, hr2, hr3⟩ := ((h1.eventually (lt_mem_nhds hm)).and
    (Ioo_mem_nhdsLT hR)).exists
  -- and so does a long enough one
  obtain ⟨c, hc1, hc2⟩ := (((reach_lim hr2 β).eventually (lt_mem_nhds hr1)).and
    (eventually_ge_atTop (β + 1))).exists
  exact gap_of_margin n hr2 hr3 (by linarith) (hz c) hβ (by linarith) hm0 hc1

/-- **The distance on fine grids alone sets the rate.**  `SU(n)`, Wilson's action.  The poles of ever
larger boxes close in on no real coupling, and from some coupling `a` on they keep the distance `R`.  Then for any `ρ < R` there is a `C > 0` with a mass gap of at least `C exp (-π β / 2ρ)` per grid
step at every coupling `β`. -/
theorem gap_rate_of_late_margin (n : ℕ) [NeZero n] {ρ R a : ℝ} (hρ : 0 < ρ)
    (hρR : ρ < R) (h0 : ∀ x : ℝ, 0 ≤ x → ¬ CloseIn (haarSU n) (wilson n 1) 2 x)
    (h1 : ∀ b : ℝ, PolesOutside n (fun _ => R) a b) :
    ∃ C : ℝ, 0 < C ∧ ∀ β : ℝ, 0 ≤ β →
      ∃ L : ℕ, 0 < L ∧ GapAtLeast n β (C * Real.exp (-(Real.pi * β / (2 * ρ)))) L := by
  obtain ⟨B, hB0, hB⟩ := wilson_bounded n
  obtain ⟨r₀, hr₀, N₀, hN₀⟩ := uniform_margin (haarSU n) (a := 0) (b := max a 1 + 2)
    fun x hx _ => h0 x hx
  obtain ⟨C, hC, A, -, H⟩ := resp_late (haarSU n) (wilson_cont n 1) (wilson_class n 1)
    (wilson_inv n 1) hB0 hB hr₀ hρ hρR (le_max_right a 1)
  refine ⟨C / 2, by positivity, fun β hβ => ?_⟩
  obtain ⟨N₁, hN₁⟩ := h1 (max (max a 1) β + 1)
  have e : Real.pi / (2 * ρ) * β = Real.pi * β / (2 * ρ) := by ring
  refine gap_of_rate n (q := C * Real.exp (-(Real.pi * β / (2 * ρ)))) (A := β * A)
    (by positivity) ?_ (max N₀ N₁) fun k hk L hL => ?_
  · have : 0 < C * Real.exp (-(Real.pi * β / (2 * ρ))) := by positivity
    linarith
  · have h2 := leak_of_resp (haarSU n) (wilson_cont n 1) (wilson_class n 1) (wilson_inv n 1)
      (L := L) (by rw [hL]; exact Even.mul_left (by decide) _) (by rw [hL]; positivity) hβ
      (H k L hL β (fun x hx0 hxb => by
          rw [hL]; exact hN₀ k ((le_max_left _ _).trans hk) x hx0 hxb)
        (fun x hx0 hxb => by
          rw [hL]; exact hN₁ k ((le_max_right _ _).trans hk) x ((le_max_left _ _).trans hx0) hxb))
    rw [e] at h2
    exact h2.trans (le_of_eq (by ring))

/-- **Further than `33/(8π)`, and the gap outgrows the textbook.**  Three phases.  The poles of ever larger
boxes close in on no real coupling, and from some coupling on they keep a distance `R` greater than
`33/(8π) = 1.313...`.  Then the mass gap, measured with the textbook's grid step, grows beyond every bound
on fine grids. -/
theorem gap_outgrows_textbook {R a : ℝ} (hR : 33 / (8 * Real.pi) < R)
    (h0 : ∀ x : ℝ, 0 ≤ x → ¬ CloseIn (haarSU 3) (wilson 3 1) 2 x)
    (h1 : ∀ b : ℝ, PolesOutside 3 (fun _ => R) a b) (M₀ : ℝ) :
    ∃ β₀ : ℝ, ∀ β : ℝ, β₀ ≤ β → ∃ L : ℕ, 0 < L ∧ GapAtLeast 3 β (M₀ * twoLoopStep β) L := by
  have hpi := Real.pi_pos
  obtain ⟨ρ, hρ1, hρ2⟩ := exists_between hR
  have hρ0 : 0 < ρ := lt_trans (by positivity) hρ1
  obtain ⟨C, hC, H⟩ := gap_rate_of_late_margin 3 hρ0 hρ2 h0 h1
  set δ : ℝ := 4 * Real.pi ^ 2 / 33 - Real.pi / (2 * ρ) with hδ
  have hδ0 : 0 < δ := by
    rw [hδ, sub_pos, div_lt_div_iff₀ (by positivity) (by norm_num)]
    rw [div_lt_iff₀ (by positivity)] at hρ1
    nlinarith
  have lim : Tendsto (fun x : ℝ => M₀ * (8 * Real.pi ^ 2 / 33) ^ ((51:ℝ) / 121)
      * (x ^ ((51:ℝ) / 121) * Real.exp (-δ * x))) atTop (𝓝 0) := by
    simpa using (tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero ((51:ℝ) / 121) δ hδ0).const_mul
      (M₀ * (8 * Real.pi ^ 2 / 33) ^ ((51:ℝ) / 121))
  obtain ⟨β₀, hβ₀⟩ := eventually_atTop.mp (lim.eventually (gt_mem_nhds hC))
  refine ⟨max β₀ 0, fun β hβ => ?_⟩
  have hβ0 : 0 ≤ β := (le_max_right _ _).trans hβ
  obtain ⟨L, hL, hgap⟩ := H β hβ0
  refine ⟨L, hL, hgap.mono ?_⟩
  have h2 := (hβ₀ β ((le_max_left _ _).trans hβ)).le
  have e : M₀ * twoLoopStep β = M₀ * (8 * Real.pi ^ 2 / 33) ^ ((51:ℝ) / 121)
      * (β ^ ((51:ℝ) / 121) * Real.exp (-δ * β)) * Real.exp (-(Real.pi * β / (2 * ρ))) := by
    unfold twoLoopStep
    have e1 : (8 * Real.pi ^ 2 * β / 33) ^ ((51:ℝ) / 121)
        = (8 * Real.pi ^ 2 / 33) ^ ((51:ℝ) / 121) * β ^ ((51:ℝ) / 121) := by
      rw [← Real.mul_rpow (by positivity) hβ0]; congr 1; ring
    have e2 : Real.exp (-(4 * Real.pi ^ 2 * β / 33))
        = Real.exp (-δ * β) * Real.exp (-(Real.pi * β / (2 * ρ))) := by
      rw [← Real.exp_add, hδ]; congr 1; ring
    rw [e1, e2]; ring
  rw [e]
  exact mul_le_mul_of_nonneg_right h2 (Real.exp_pos _).le

/-- **How near the poles have to come if the textbook is right.**  Three phases.  Suppose a signal keeps
a finite reach in the textbook's meters: for some `M₀`, on grids as fine as you like, no box size shows
a gap of `M₀` per textbook step.  Then the poles of ever larger boxes close in on some real coupling, or
beyond every coupling `a` they come nearer than `R`, for every `R > 33/(8π) = 1.313...`. -/
theorem poles_come_this_near {M₀ : ℝ}
    (hlong : ∀ β₀ : ℝ, ∃ β : ℝ, β₀ ≤ β ∧ ∀ L : ℕ, 0 < L → ¬ GapAtLeast 3 β (M₀ * twoLoopStep β) L) :
    (∃ x : ℝ, 0 ≤ x ∧ CloseIn (haarSU 3) (wilson 3 1) 2 x) ∨
      ∀ a R : ℝ, 33 / (8 * Real.pi) < R → ∃ b : ℝ, ¬ PolesOutside 3 (fun _ => R) a b := by
  by_contra hcon
  push Not at hcon
  obtain ⟨h0, a, R, hR, h1⟩ := hcon
  obtain ⟨β₀, H⟩ := gap_outgrows_textbook hR h0 h1 M₀
  obtain ⟨β, hβ, hno⟩ := hlong β₀
  obtain ⟨L, hL, hgap⟩ := H β hβ
  exact hno L hL hgap

/-- **One mass gap in meters, from where the poles sit.**  Three phases, Wilson's action.  The poles of
ever larger boxes close in on no coupling from zero up, and from some coupling `a` on they stay outside the
quarter-turn line `33/(8π) (1 + 0.352/x - κ/x²)`, for some `κ`, however large.  Then there is one
number `μ > 0` that serves for all fine grids: at every coupling `β ≥ 1`, in all large enough boxes, any
two readings lose touch at least at the rate `μ` times the textbook's grid step, per grid step. -/
theorem gap_in_meters_of_poles {κ a : ℝ}
    (h0 : ∀ x : ℝ, 0 ≤ x → ¬ CloseIn (haarSU 3) (wilson 3 1) 2 x)
    (h1 : ∀ b : ℝ, PolesOutside 3 (quarterLine κ) a b) :
    ∃ μ : ℝ, 0 < μ ∧ ∀ β : ℝ, 1 ≤ β → ∃ L : ℕ, 0 < L ∧ GapAtLeast 3 β (μ * twoLoopStep β) L := by
  obtain ⟨B, hB0, hB⟩ := wilson_bounded 3
  set a' : ℝ := max a (quarterSlack (max κ 0 + 1)) with ha'
  have ha : a ≤ a' := le_max_left _ _
  obtain ⟨r₀, hr₀, N₀, hN₀⟩ := uniform_margin (haarSU 3) (a := 0) (b := a' + 2) fun x hx _ => h0 x hx
  obtain ⟨mu, hmu, H⟩ := resp_meters (haarSU 3) (wilson_cont 3 1) (wilson_class 3 1)
    (wilson_inv 3 1) hB0 hB hr₀ (le_max_right κ 0) (le_max_right a _)
  refine ⟨mu / 2, by positivity, fun β hβ => ?_⟩
  have hs := twoLoopStep_pos hβ
  obtain ⟨A, -, HA⟩ := H β hβ
  obtain ⟨N₁, hN₁⟩ := h1 (max a' β + 2)
  refine gap_of_rate 3 (q := mu * twoLoopStep β) (A := β * A) (by positivity) ?_ (max N₀ N₁)
    fun k hk L hL => ?_
  · have : 0 < mu * twoLoopStep β := by positivity
    linarith
  · have h2 := leak_of_resp (haarSU 3) (wilson_cont 3 1) (wilson_class 3 1) (wilson_inv 3 1)
      (L := L) (by rw [hL]; exact Even.mul_left (by decide) _) (by rw [hL]; positivity)
      (by linarith : (0:ℝ) ≤ β)
      (HA k L hL (fun x hx0 hxb => by
          rw [hL]; exact hN₀ k ((le_max_left _ _).trans hk) x hx0 hxb)
        (fun x hx0 hxb z hz => by
          rw [hL]
          refine hN₁ k ((le_max_right _ _).trans hk) x (ha.trans hx0) hxb z (ball_subset_ball ?_ hz)
          unfold quarterLine
          refine mul_le_mul_of_nonneg_left ?_ (by have := Real.pi_pos; positivity)
          have : κ / x ^ 2 ≤ max κ 0 / x ^ 2 :=
            div_le_div_of_nonneg_right (le_max_left _ _) (sq_nonneg x)
          linarith))
    exact h2.trans (le_of_eq (by ring))

/-- **One mass gap in meters, or poles inside the line.**  Three phases, Wilson's action, no hypothesis.
Either one number serves as a mass gap in meters on all fine grids; or the poles of ever larger boxes
close in on some real coupling; or they come inside the quarter-turn line, for every `κ` and beyond every
coupling. -/
theorem gap_in_meters_or_poles_inside :
    (∃ μ : ℝ, 0 < μ ∧ ∀ β : ℝ, 1 ≤ β → ∃ L : ℕ, 0 < L ∧ GapAtLeast 3 β (μ * twoLoopStep β) L) ∨
    (∃ x : ℝ, 0 ≤ x ∧ CloseIn (haarSU 3) (wilson 3 1) 2 x) ∨
    ∀ κ a : ℝ, ∃ b : ℝ, ¬ PolesOutside 3 (quarterLine κ) a b := by
  by_contra hcon
  push Not at hcon
  obtain ⟨hno, h0, κ, a, h1⟩ := hcon
  obtain ⟨μ, hμ, H⟩ := gap_in_meters_of_poles h0 h1
  obtain ⟨β, hβ, h⟩ := hno μ hμ
  obtain ⟨L, hL, hgap⟩ := H β hβ
  exact h L hL hgap

end GapRate

end Confine
