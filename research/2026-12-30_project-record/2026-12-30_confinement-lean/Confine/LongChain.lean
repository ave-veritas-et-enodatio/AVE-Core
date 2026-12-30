import Confine.Gap

/-!
# Two observables on a long closed chain

The kernel is applied many times.  How much a power of a symmetric kernel can stretch a function is
bounded through the square norm of any other power, with a real exponent (`app_pw_le`).  That gives a
bound for two observables at any distance up to half the chain (`long_chain`).
-/

open MeasureTheory Finset

namespace Confine

set_option linter.unusedSectionVars false

section Seq

/-- a log-convex sequence: the first ratio is the smallest -/
lemma logconv_step {g : ℕ → ℝ} (h0 : ∀ j, 0 ≤ g j) (h : ∀ j, g (j + 1) ^ 2 ≤ g j * g (j + 2)) :
    ∀ j, g 1 * g j ≤ g 0 * g (j + 1) := by
  intro j
  induction j with
  | zero => rw [mul_comm]
  | succ j ih =>
    rcases (h0 j).eq_or_lt with hz | hp
    · have h1 : g (j + 1) ^ 2 ≤ 0 := by have := h j; rw [← hz, zero_mul] at this; exact this
      have h2 : g (j + 1) = 0 := pow_eq_zero_iff (two_ne_zero) |>.mp (le_antisymm h1 (sq_nonneg _))
      rw [h2, mul_zero]; exact mul_nonneg (h0 0) (h0 _)
    · refine le_of_mul_le_mul_right ?_ hp
      calc g 1 * g (j + 1) * g j = (g 1 * g j) * g (j + 1) := by ring
        _ ≤ (g 0 * g (j + 1)) * g (j + 1) := mul_le_mul_of_nonneg_right ih (h0 _)
        _ = g 0 * g (j + 1) ^ 2 := by ring
        _ ≤ g 0 * (g j * g (j + 2)) := mul_le_mul_of_nonneg_left (h j) (h0 0)
        _ = g 0 * g (j + 1 + 1) * g j := by ring

lemma logconv_pow {g : ℕ → ℝ} (h0 : ∀ j, 0 ≤ g j) (h : ∀ j, g (j + 1) ^ 2 ≤ g j * g (j + 2))
    (s : ℕ) : g 1 ^ (s + 1) ≤ g 0 ^ s * g (s + 1) := by
  induction s with
  | zero => simp
  | succ s ih =>
    calc g 1 ^ (s + 1 + 1) = g 1 * g 1 ^ (s + 1) := by ring
      _ ≤ g 1 * (g 0 ^ s * g (s + 1)) := mul_le_mul_of_nonneg_left ih (h0 1)
      _ = g 0 ^ s * (g 1 * g (s + 1)) := by ring
      _ ≤ g 0 ^ s * (g 0 * g (s + 1 + 1)) :=
          mul_le_mul_of_nonneg_left (logconv_step h0 h (s + 1)) (pow_nonneg (h0 0) _)
      _ = g 0 ^ (s + 1) * g (s + 1 + 1) := by ring

end Seq

section Act

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [T2Space X]
  [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
  {μ : Measure X} [IsFiniteMeasure μ]

/-- the kernel applied to a function -/
noncomputable def app (μ : Measure X) (K : X → X → ℝ) (v : X → ℝ) : X → ℝ :=
  fun x => ∫ y, K x y * v y ∂μ

lemma app_cont {K : X → X → ℝ} (hK : KCont K) {v : X → ℝ} (hv : Continuous v) :
    Continuous (app μ K v) :=
  cont_integral (F := fun x y => K x y * v y)
    ((hK.comp₂ (by fun_prop) (by fun_prop)).mul (hv.comp continuous_snd))

/-- a symmetric kernel may be moved to the other factor -/
lemma app_symm {K : X → X → ℝ} (hK : KCont K) (hs' : ∀ x y, K x y = K y x) {u v : X → ℝ}
    (hu : Continuous u) (hv : Continuous v) :
    ∫ x, app μ K u x * v x ∂μ = ∫ x, u x * app μ K v x ∂μ := by
  unfold app
  simp_rw [← integral_mul_const, ← integral_const_mul]
  rw [integral_integral_swap]
  · refine integral_congr_ae (Filter.Eventually.of_forall fun x => ?_)
    refine integral_congr_ae (Filter.Eventually.of_forall fun y => ?_)
    simp only
    rw [hs' y x]; ring
  · refine integrable_of_cont ?_
    have h1 : Continuous fun p : X × X => K p.1 p.2 := hK
    have h2 : Continuous fun p : X × X => u p.2 := hu.comp continuous_snd
    have h3 : Continuous fun p : X × X => v p.1 := hv.comp continuous_fst
    exact (h1.mul h2).mul h3

lemma app_comp {A B : X → X → ℝ} (hA : KCont A) (hB : KCont B) {v : X → ℝ} (hv : Continuous v) :
    app μ (comp μ A B) v = app μ A (app μ B v) := by
  funext x
  unfold app comp
  simp_rw [← integral_mul_const, ← integral_const_mul]
  rw [integral_integral_swap]
  · refine integral_congr_ae (Filter.Eventually.of_forall fun z => ?_)
    refine integral_congr_ae (Filter.Eventually.of_forall fun y => ?_)
    simp only; ring
  · refine integrable_of_cont ?_
    have h1 : Continuous fun p : X × X => A x p.2 := hA.comp₂ (by fun_prop) (by fun_prop)
    have h2 : Continuous fun p : X × X => B p.2 p.1 := hB.comp₂ (by fun_prop) (by fun_prop)
    have h3 : Continuous fun p : X × X => v p.1 := hv.comp continuous_fst
    exact (h1.mul h2).mul h3

/-- the square norm of a kernel bounds its action -/
lemma app_le_hs {A : X → X → ℝ} (hA : KCont A) {v : X → ℝ} (hv : Continuous v) :
    ∫ x, app μ A v x ^ 2 ∂μ ≤ hs μ A * ∫ y, v y ^ 2 ∂μ := by
  unfold hs
  rw [← integral_mul_const]
  have c1 : Continuous fun x => ∫ y, A x y ^ 2 ∂μ :=
    cont_integral (F := fun x y => A x y ^ 2) (Continuous.pow hA 2)
  refine integral_mono (integrable_of_cont ((app_cont hA hv).pow 2))
    (integrable_of_cont (c1.mul continuous_const)) fun x => ?_
  exact sq_integral_mul_le (hA.comp₂ (by fun_prop) (by fun_prop)) hv

/-- the kernel applied `n` times -/
noncomputable def itv (μ : Measure X) (K : X → X → ℝ) (v : X → ℝ) : ℕ → X → ℝ
  | 0 => v
  | (n + 1) => app μ K (itv μ K v n)

lemma itv_cont {K : X → X → ℝ} (hK : KCont K) {v : X → ℝ} (hv : Continuous v) :
    ∀ n, Continuous (itv μ K v n)
  | 0 => hv
  | (n + 1) => app_cont hK (itv_cont hK hv n)

lemma itv_pw {K : X → X → ℝ} (hK : KCont K) {v : X → ℝ} (hv : Continuous v) (n : ℕ) :
    app μ (pw μ K n) v = itv μ K v (n + 1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change app μ (comp μ K (pw μ K n)) v = app μ K (itv μ K v (n + 1))
    rw [app_comp hK (pw_cont hK n) hv, ih]

lemma itv_add {K : X → X → ℝ} {v : X → ℝ} (m n : ℕ) :
    itv μ K (itv μ K v m) n = itv μ K v (m + n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change app μ K (itv μ K (itv μ K v m) n) = app μ K (itv μ K v (m + n))
    rw [ih]

/-- steps may be moved from one factor to the other -/
lemma itv_move {K : X → X → ℝ} (hK : KCont K) (hs' : ∀ x y, K x y = K y x) {v : X → ℝ}
    (hv : Continuous v) (j : ℕ) : ∀ p q : ℕ,
    ∫ x, itv μ K v (p + j) x * itv μ K v q x ∂μ = ∫ x, itv μ K v p x * itv μ K v (q + j) x ∂μ := by
  induction j with
  | zero => intro p q; rfl
  | succ j ih =>
    intro p q
    have h1 : ∫ x, itv μ K v (p + (j + 1)) x * itv μ K v q x ∂μ
        = ∫ x, itv μ K v (p + j) x * itv μ K v (q + 1) x ∂μ :=
      app_symm hK hs' (itv_cont hK hv (p + j)) (itv_cont hK hv q)
    rw [h1, ih p (q + 1), show q + 1 + j = q + (j + 1) by ring]

/-- **Powers of a symmetric kernel.**  The action of `K^(n+1)` is bounded through the square norm of
any power `K^(s+1)`. -/
lemma itv_pow_le {K : X → X → ℝ} (hK : KCont K) (hs' : ∀ x y, K x y = K y x) {v : X → ℝ}
    (hv : Continuous v) (t s : ℕ) :
    (∫ x, itv μ K v t x ^ 2 ∂μ) ^ (s + 1)
      ≤ (∫ x, v x ^ 2 ∂μ) ^ s * ∫ x, itv μ K v (t * (s + 1)) x ^ 2 ∂μ := by
  set g : ℕ → ℝ := fun j => ∫ x, itv μ K v (t * j) x ^ 2 ∂μ with hg
  have h0 : ∀ j, 0 ≤ g j := fun j => integral_nonneg fun x => sq_nonneg _
  have h1 : ∀ j, g (j + 1) ^ 2 ≤ g j * g (j + 2) := by
    intro j
    have e : g (j + 1) = ∫ x, itv μ K v (t * j) x * itv μ K v (t * (j + 2)) x ∂μ := by
      simp only [hg]
      have := itv_move (μ := μ) hK hs' hv t (t * j) (t * (j + 1))
      rw [show t * j + t = t * (j + 1) by ring, show t * (j + 1) + t = t * (j + 2) by ring] at this
      rw [← this]
      congr 1; ext x; rw [sq]
    rw [e]
    exact sq_integral_mul_le (itv_cont hK hv _) (itv_cont hK hv _)
  have := logconv_pow h0 h1 s
  simp only [hg, mul_one, mul_zero] at this
  exact this

/-- powers multiply their square norms at most -/
lemma hs_pw_mul {K : X → X → ℝ} (hK : KCont K) (s : ℕ) : ∀ n : ℕ,
    hs μ (pw μ K ((n + 1) * (s + 1) - 1)) ≤ hs μ (pw μ K s) ^ (n + 1) := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    have e : (n + 1 + 1) * (s + 1) - 1 = ((n + 1) * (s + 1) - 1) + s + 1 := by
      have : 1 ≤ (n + 1) * (s + 1) := Nat.one_le_iff_ne_zero.mpr (by positivity)
      have : (n + 1 + 1) * (s + 1) = (n + 1) * (s + 1) + (s + 1) := by ring
      omega
    rw [e, ← pw_add hK, pow_succ]
    refine (hs_comp_le (pw_cont hK _) (pw_cont hK _)).trans ?_
    exact mul_le_mul_of_nonneg_right ih
      (integral_nonneg fun x => integral_nonneg fun y => sq_nonneg _)

lemma hs_nonneg (A : X → X → ℝ) : 0 ≤ hs μ A :=
  integral_nonneg fun x => integral_nonneg fun y => sq_nonneg _

/-- the same as an operator bound with a real exponent -/
lemma app_pw_le {K : X → X → ℝ} (hK : KCont K) (hs' : ∀ x y, K x y = K y x) (n s : ℕ) {U : ℝ}
    (hU : hs μ (pw μ K s) ≤ U) {v : X → ℝ} (hv : Continuous v) :
    ∫ x, app μ (pw μ K n) v x ^ 2 ∂μ
      ≤ U ^ (((n + 1 : ℕ) : ℝ) / ((s + 1 : ℕ) : ℝ)) * ∫ x, v x ^ 2 ∂μ := by
  have hU0 : 0 ≤ U := (hs_nonneg _).trans hU
  have hV0 : 0 ≤ ∫ x, v x ^ 2 ∂μ := integral_nonneg fun x => sq_nonneg _
  have h1 := itv_pow_le (μ := μ) hK hs' hv (n + 1) s
  have h2 : ∫ x, itv μ K v ((n + 1) * (s + 1)) x ^ 2 ∂μ
      ≤ U ^ (n + 1) * ∫ x, v x ^ 2 ∂μ := by
    have e : (n + 1) * (s + 1) = ((n + 1) * (s + 1) - 1) + 1 := by
      have : 1 ≤ (n + 1) * (s + 1) := Nat.one_le_iff_ne_zero.mpr (by positivity)
      omega
    rw [e, ← itv_pw hK hv]
    refine (app_le_hs (pw_cont hK _) hv).trans (mul_le_mul_of_nonneg_right ?_ hV0)
    exact (hs_pw_mul hK s n).trans (pow_le_pow_left₀ (hs_nonneg _) hU _)
  rw [itv_pw hK hv]
  refine le_of_pow_le_pow_left₀ (n := s + 1) (by omega) (by positivity) ?_
  have e2 : (U ^ (((n + 1 : ℕ) : ℝ) / ((s + 1 : ℕ) : ℝ)) * ∫ x, v x ^ 2 ∂μ) ^ (s + 1)
      = U ^ (n + 1) * (∫ x, v x ^ 2 ∂μ) ^ (s + 1) := by
    rw [mul_pow, ← Real.rpow_natCast, ← Real.rpow_mul hU0, div_mul_cancel₀, Real.rpow_natCast]
    exact Nat.cast_ne_zero.mpr (by omega)
  rw [e2]
  refine h1.trans ?_
  calc (∫ x, v x ^ 2 ∂μ) ^ s * ∫ x, itv μ K v ((n + 1) * (s + 1)) x ^ 2 ∂μ
      ≤ (∫ x, v x ^ 2 ∂μ) ^ s * (U ^ (n + 1) * ∫ x, v x ^ 2 ∂μ) :=
        mul_le_mul_of_nonneg_left h2 (pow_nonneg hV0 _)
    _ = U ^ (n + 1) * (∫ x, v x ^ 2 ∂μ) ^ (s + 1) := by ring

end Act

section Sandwich

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [T2Space X]
  [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
  {μ : Measure X} [IsFiniteMeasure μ]

/-- **A kernel of small action between two others.**  `K` acts with square norm at most `κ` and
sits in a closed chain with two observables and the kernels `B'`, `B`. -/
lemma sandwich {K B B' : X → X → ℝ} (hK : KCont K) (hB : KCont B) (hB' : KCont B') {κ : ℝ}
    (hκ : 0 ≤ κ) (hKκ : ∀ v : X → ℝ, Continuous v →
      ∫ x, app μ K v x ^ 2 ∂μ ≤ κ * ∫ x, v x ^ 2 ∂μ)
    {g h : X → ℝ} (hg : Continuous g) (hh : Continuous h) {Mg Mh : ℝ} (hMg0 : 0 ≤ Mg)
    (hMh0 : 0 ≤ Mh) (hMg : ∀ x, |g x| ≤ Mg) (hMh : ∀ x, |h x| ≤ Mh) :
    |∫ x, ∫ y, g x * h y * (K x y * comp μ B' B y x) ∂μ ∂μ|
      ≤ Mg * Mh * √(κ * (hs μ B * hs μ B')) := by
  -- bring the inner point `z` of the closing kernel to the outside
  have cK : ∀ {W : Type _} [TopologicalSpace W] {f k : W → X}, Continuous f → Continuous k →
      Continuous fun w => K (f w) (k w) := fun hf hk => hK.comp₂ hf hk
  have cB : ∀ {W : Type _} [TopologicalSpace W] {f k : W → X}, Continuous f → Continuous k →
      Continuous fun w => B (f w) (k w) := fun hf hk => hB.comp₂ hf hk
  have cB' : ∀ {W : Type _} [TopologicalSpace W] {f k : W → X}, Continuous f → Continuous k →
      Continuous fun w => B' (f w) (k w) := fun hf hk => hB'.comp₂ hf hk
  set Φ : X → X → X → ℝ := fun z x y => (g x * B z x) * (K x y * (h y * B' y z)) with hΦ
  have cΦ : Continuous fun p : (X × X) × X => Φ p.1.1 p.1.2 p.2 := by
    have h1 : Continuous fun p : (X × X) × X => B p.1.1 p.1.2 := cB (by fun_prop) (by fun_prop)
    have h2 : Continuous fun p : (X × X) × X => K p.1.2 p.2 := cK (by fun_prop) (by fun_prop)
    have h3 : Continuous fun p : (X × X) × X => B' p.2 p.1.1 := cB' (by fun_prop) (by fun_prop)
    have h4 : Continuous fun p : (X × X) × X => g p.1.2 := hg.comp (by fun_prop)
    have h5 : Continuous fun p : (X × X) × X => h p.2 := hh.comp (by fun_prop)
    exact (h4.mul h1).mul (h2.mul (h5.mul h3))
  have e0 : ∀ x y, g x * h y * (K x y * comp μ B' B y x) = ∫ z, Φ z x y ∂μ := by
    intro x y
    unfold comp
    rw [← integral_const_mul, ← integral_const_mul]
    refine integral_congr_ae (Filter.Eventually.of_forall fun z => ?_)
    simp only [hΦ]; ring
  have e1 : ∫ x, ∫ y, g x * h y * (K x y * comp μ B' B y x) ∂μ ∂μ
      = ∫ z, ∫ x, ∫ y, Φ z x y ∂μ ∂μ ∂μ := by
    simp_rw [e0]
    have s1 : ∀ x, ∫ y, ∫ z, Φ z x y ∂μ ∂μ = ∫ z, ∫ y, Φ z x y ∂μ ∂μ := by
      intro x
      rw [integral_integral_swap]
      exact integrable_of_cont (cΦ.comp (f := fun p : X × X => ((p.2, x), p.1)) (by fun_prop))
    simp_rw [s1]
    rw [integral_integral_swap]
    refine integrable_of_cont ?_
    exact cont_integral (μ := μ) (F := fun (p : X × X) y => Φ p.2 p.1 y)
      (cΦ.comp (f := fun q : (X × X) × X => ((q.1.2, q.1.1), q.2)) (by fun_prop))
  rw [e1]
  -- for fixed `z`: Cauchy-Schwarz and the bound on the action of `K`
  set u : X → ℝ := fun z => √(∫ x, B z x ^ 2 ∂μ) with hu
  set w : X → ℝ := fun z => √(∫ y, B' y z ^ 2 ∂μ) with hw
  have cu2 : Continuous fun z => ∫ x, B z x ^ 2 ∂μ :=
    cont_integral (F := fun z x => B z x ^ 2) (Continuous.pow hB 2)
  have cw2 : Continuous fun z => ∫ y, B' y z ^ 2 ∂μ :=
    cont_integral (F := fun z y => B' y z ^ 2) ((cB' (by fun_prop) (by fun_prop)).pow 2)
  have cu : Continuous u := cu2.sqrt
  have cw : Continuous w := cw2.sqrt
  have hz : ∀ z, |∫ x, ∫ y, Φ z x y ∂μ ∂μ| ≤ Mg * Mh * √κ * (u z * w z) := by
    intro z
    have cv : Continuous fun y => h y * B' y z := hh.mul (cB' (by fun_prop) (by fun_prop))
    have cg : Continuous fun x => g x * B z x := hg.mul (cB (by fun_prop) (by fun_prop))
    have i1 : ∫ x, ∫ y, Φ z x y ∂μ ∂μ
        = ∫ x, (g x * B z x) * app μ K (fun y => h y * B' y z) x ∂μ := by
      refine integral_congr_ae (Filter.Eventually.of_forall fun x => ?_)
      simp only [hΦ, app]
      rw [← integral_const_mul]
    have i2 := sq_integral_mul_le (μ := μ) cg (app_cont (μ := μ) hK cv)
    have i3 := hKκ _ cv
    have i4 : ∫ x, (g x * B z x) ^ 2 ∂μ ≤ Mg ^ 2 * ∫ x, B z x ^ 2 ∂μ := by
      rw [← integral_const_mul]
      refine integral_mono (integrable_of_cont (cg.pow 2)) (integrable_of_cont
        (continuous_const.mul ((cB (by fun_prop) (by fun_prop)).pow 2))) fun x => ?_
      simp only [mul_pow]
      exact mul_le_mul_of_nonneg_right (sq_le_sq' (abs_le.mp (hMg x)).1 (abs_le.mp (hMg x)).2)
        (sq_nonneg _)
    have i5 : ∫ y, (h y * B' y z) ^ 2 ∂μ ≤ Mh ^ 2 * ∫ y, B' y z ^ 2 ∂μ := by
      rw [← integral_const_mul]
      refine integral_mono (integrable_of_cont (cv.pow 2)) (integrable_of_cont
        (continuous_const.mul ((cB' (by fun_prop) (by fun_prop)).pow 2))) fun y => ?_
      simp only [mul_pow]
      exact mul_le_mul_of_nonneg_right (sq_le_sq' (abs_le.mp (hMh y)).1 (abs_le.mp (hMh y)).2)
        (sq_nonneg _)
    have p1 : 0 ≤ ∫ x, B z x ^ 2 ∂μ := integral_nonneg fun x => sq_nonneg _
    have p2 : 0 ≤ ∫ y, B' y z ^ 2 ∂μ := integral_nonneg fun x => sq_nonneg _
    have i6 : (∫ x, ∫ y, Φ z x y ∂μ ∂μ) ^ 2 ≤ (Mg * Mh * √κ * (u z * w z)) ^ 2 := by
      rw [i1]
      refine i2.trans ?_
      have q1 : ∫ x, app μ K (fun y => h y * B' y z) x ^ 2 ∂μ
          ≤ κ * (Mh ^ 2 * ∫ y, B' y z ^ 2 ∂μ) := i3.trans (mul_le_mul_of_nonneg_left i5 hκ)
      refine (mul_le_mul i4 q1 (integral_nonneg fun x => sq_nonneg _) (by positivity)).trans
        (le_of_eq ?_)
      simp only [hu, hw, mul_pow]
      rw [Real.sq_sqrt hκ, Real.sq_sqrt p1, Real.sq_sqrt p2]
      ring
    exact abs_le_of_sq_le_sq i6 (by positivity)
  have hC : 0 ≤ Mg * Mh * √κ := by positivity
  have k1 : |∫ z, ∫ x, ∫ y, Φ z x y ∂μ ∂μ ∂μ| ≤ Mg * Mh * √κ * ∫ z, u z * w z ∂μ := by
    refine abs_integral_le_integral_abs.trans ?_
    rw [← integral_const_mul]
    refine integral_mono_of_nonneg (Filter.Eventually.of_forall fun z => abs_nonneg _)
      (integrable_of_cont (continuous_const.mul (cu.mul cw)))
      (Filter.Eventually.of_forall hz)
  refine k1.trans ?_
  have k2 := sq_integral_mul_le (μ := μ) cu cw
  have k3 : ∫ z, u z ^ 2 ∂μ = hs μ B := by
    unfold hs
    refine integral_congr_ae (Filter.Eventually.of_forall fun z => ?_)
    exact Real.sq_sqrt (integral_nonneg fun x => sq_nonneg _)
  have k4 : ∫ z, w z ^ 2 ∂μ = hs μ B' := by
    have : ∫ z, w z ^ 2 ∂μ = ∫ z, ∫ y, B' y z ^ 2 ∂μ ∂μ := by
      refine integral_congr_ae (Filter.Eventually.of_forall fun z => ?_)
      exact Real.sq_sqrt (integral_nonneg fun x => sq_nonneg _)
    rw [this]
    unfold hs
    rw [integral_integral_swap]
    exact integrable_of_cont ((cB' (by fun_prop) (by fun_prop)).pow 2)
  rw [k3, k4] at k2
  have k5 : ∫ z, u z * w z ∂μ ≤ √(hs μ B * hs μ B') := Real.le_sqrt_of_sq_le k2
  rw [Real.sqrt_mul hκ, ← mul_assoc]
  exact mul_le_mul_of_nonneg_left k5 hC

/-- a long power is a short one times a kernel of bounded action -/
lemma hs_split {K : X → X → ℝ} (hK : KCont K) (hs' : ∀ x y, K x y = K y x) (e r : ℕ) {s : ℕ}
    {U W : ℝ} (hU : hs μ (pw μ K s) ≤ U) (hW : hs μ (pw μ K e) ≤ W) :
    hs μ (pw μ K (e + r)) ≤ U ^ ((r : ℝ) / ((s + 1 : ℕ) : ℝ)) * W := by
  have hU0 : 0 ≤ U := (hs_nonneg _).trans hU
  have hW0 : 0 ≤ W := (hs_nonneg _).trans hW
  rcases Nat.eq_zero_or_pos r with rfl | hr
  · simpa using hW
  · obtain ⟨n, rfl⟩ : ∃ n, r = n + 1 := ⟨r - 1, by omega⟩
    have h1 : pw μ K (e + (n + 1)) = comp μ (pw μ K n) (pw μ K e) := by
      rw [pw_add hK]; congr 1; ring
    have cA := pw_cont (μ := μ) hK n
    have cE := pw_cont (μ := μ) hK e
    -- column by column
    have h2 : hs μ (comp μ (pw μ K n) (pw μ K e))
        = ∫ y, ∫ x, app μ (pw μ K n) (fun z => pw μ K e z y) x ^ 2 ∂μ ∂μ := by
      unfold hs
      rw [integral_integral_swap]
      · rfl
      · exact integrable_of_cont (Continuous.pow (cA.comp (μ := μ) cE) 2)
    have h3 : ∫ y, ∫ z, pw μ K e z y ^ 2 ∂μ ∂μ = hs μ (pw μ K e) := by
      unfold hs
      rw [integral_integral_swap]
      exact integrable_of_cont ((cE.comp₂ (by fun_prop) (by fun_prop)).pow 2)
    rw [h1, h2]
    have c1 : Continuous fun y => ∫ x, app μ (pw μ K n) (fun z => pw μ K e z y) x ^ 2 ∂μ := by
      have cc := cA.comp (μ := μ) cE
      exact cont_integral (F := fun y x => comp μ (pw μ K n) (pw μ K e) x y ^ 2)
        ((cc.comp₂ (by fun_prop) (by fun_prop)).pow 2)
    have c2 : Continuous fun y => ∫ z, pw μ K e z y ^ 2 ∂μ :=
      cont_integral (F := fun y z => pw μ K e z y ^ 2)
        ((cE.comp₂ (by fun_prop) (by fun_prop)).pow 2)
    calc ∫ y, ∫ x, app μ (pw μ K n) (fun z => pw μ K e z y) x ^ 2 ∂μ ∂μ
        ≤ ∫ y, U ^ (((n + 1 : ℕ) : ℝ) / ((s + 1 : ℕ) : ℝ)) * ∫ z, pw μ K e z y ^ 2 ∂μ ∂μ := by
          refine integral_mono (integrable_of_cont c1)
            (integrable_of_cont (continuous_const.mul c2)) fun y => ?_
          exact app_pw_le hK hs' n s hU (cE.comp₂ (by fun_prop) (by fun_prop))
      _ = U ^ (((n + 1 : ℕ) : ℝ) / ((s + 1 : ℕ) : ℝ)) * hs μ (pw μ K e) := by
          rw [integral_const_mul, h3]
      _ ≤ _ := mul_le_mul_of_nonneg_left hW (by positivity)

/-- **Two observables on a long closed chain, two kernels.**  The chain has `4c` links, `c = e+1`;
`t = r+1 ≤ 2c` of them carry `K`, the other `4c - t = m+1` carry `K'`. -/
theorem long_chain {K K' : X → X → ℝ} (hK : KCont K) (hK' : KCont K')
    (hs1 : ∀ x y, K x y = K y x) (hs2 : ∀ x y, K' x y = K' y x)
    {g h : X → ℝ} (hg : Continuous g) (hh : Continuous h) {Mg Mh : ℝ} (hMg0 : 0 ≤ Mg)
    (hMh0 : 0 ≤ Mh) (hMg : ∀ x, |g x| ≤ Mg) (hMh : ∀ x, |h x| ≤ Mh)
    {e r m : ℕ} (hrm : r + 1 + (m + 1) = 4 * (e + 1)) (hr : r + 1 ≤ 2 * (e + 1)) {U U' W' : ℝ}
    (hU : hs μ (pw μ K (2 * e + 1)) ≤ U) (hU' : hs μ (pw μ K' (2 * e + 1)) ≤ U')
    (hW' : hs μ (pw μ K' e) ≤ W') :
    |∫ x, ∫ y, g x * h y * (pw μ K r x y * pw μ K' m y x) ∂μ ∂μ|
      ≤ Mg * Mh * (U ^ (((r + 1 : ℕ) : ℝ) / (4 * (e + 1 : ℕ) : ℝ))
          * U' ^ (1 / 2 - ((r + 1 : ℕ) : ℝ) / (4 * (e + 1 : ℕ) : ℝ)) * W') := by
  have hU0 : 0 ≤ U := (hs_nonneg _).trans hU
  have hU0' : 0 ≤ U' := (hs_nonneg _).trans hU'
  have hW0' : 0 ≤ W' := (hs_nonneg _).trans hW'
  obtain ⟨p, q, hpq⟩ : ∃ p q : ℕ, m = (e + p) + (e + q) + 1 :=
    ⟨(m - 2 * e - 1) / 2, (m - 2 * e - 1) - (m - 2 * e - 1) / 2, by omega⟩
  have hm : pw μ K' m = comp μ (pw μ K' (e + p)) (pw μ K' (e + q)) := by
    rw [pw_add hK', hpq]
  rw [hm]
  have k1 := sandwich (μ := μ) (pw_cont (μ := μ) hK r) (pw_cont (μ := μ) hK' (e + q))
    (pw_cont (μ := μ) hK' (e + p))
    (κ := U ^ (((r + 1 : ℕ) : ℝ) / ((2 * e + 1 + 1 : ℕ) : ℝ))) (by positivity)
    (fun v hv => app_pw_le hK hs1 r (2 * e + 1) hU hv) hg hh hMg0 hMh0 hMg hMh
  refine k1.trans (mul_le_mul_of_nonneg_left ?_ (mul_nonneg hMg0 hMh0))
  have k2 := hs_split hK' hs2 e q hU' hW'
  have k3 := hs_split hK' hs2 e p hU' hW'
  set c : ℝ := ((e + 1 : ℕ) : ℝ) with hc
  have hc0 : 0 < c := by rw [hc]; positivity
  have hcs : ((2 * e + 1 + 1 : ℕ) : ℝ) = 2 * c := by rw [hc]; push_cast; ring
  rw [hcs] at k2 k3 ⊢
  set A := U ^ (((r + 1 : ℕ) : ℝ) / (2 * c)) with hA
  have hA0 : 0 ≤ A := by positivity
  have k4 : hs μ (pw μ K' (e + q)) * hs μ (pw μ K' (e + p))
      ≤ (U' ^ ((q : ℝ) / (2 * c)) * W') * (U' ^ ((p : ℝ) / (2 * c)) * W') :=
    mul_le_mul k2 k3 (hs_nonneg _) (by positivity)
  refine (Real.sqrt_le_sqrt (mul_le_mul_of_nonneg_left k4 hA0)).trans ?_
  have hx : (0:ℝ) ≤ (q:ℝ) / (2 * c) := by positivity
  have hy : (0:ℝ) ≤ (p:ℝ) / (2 * c) := by positivity
  have hsum : (q:ℝ) / (2 * c) + (p:ℝ) / (2 * c) = 2 * (1 / 2 - ((r + 1 : ℕ) : ℝ) / (4 * c)) := by
    have : (r:ℝ) + 1 + ((m:ℝ) + 1) = 4 * c := by rw [hc]; exact_mod_cast hrm
    have h2 : (m:ℝ) = ((e:ℝ) + p) + (e + q) + 1 := by exact_mod_cast hpq
    have h3 : c = (e:ℝ) + 1 := by rw [hc]; push_cast; ring
    field_simp
    push_cast
    nlinarith
  have k5 : A * ((U' ^ ((q : ℝ) / (2 * c)) * W') * (U' ^ ((p : ℝ) / (2 * c)) * W'))
      = (U ^ (((r + 1 : ℕ) : ℝ) / (4 * c)) * U' ^ (1 / 2 - ((r + 1 : ℕ) : ℝ) / (4 * c)) * W') ^ 2 := by
    have hz : 0 ≤ 1 / 2 - ((r + 1 : ℕ) : ℝ) / (4 * c) := by linarith
    have a1 : A = (U ^ (((r + 1 : ℕ) : ℝ) / (4 * c))) ^ 2 := by
      rw [hA, ← Real.rpow_natCast, ← Real.rpow_mul hU0]
      congr 1; push_cast; field_simp; ring
    have a2 : U' ^ ((q : ℝ) / (2 * c)) * U' ^ ((p : ℝ) / (2 * c))
        = (U' ^ (1 / 2 - ((r + 1 : ℕ) : ℝ) / (4 * c))) ^ 2 := by
      rw [← Real.rpow_add_of_nonneg hU0' hx hy, hsum, ← Real.rpow_natCast, ← Real.rpow_mul hU0']
      congr 1; push_cast; ring
    calc A * ((U' ^ ((q : ℝ) / (2 * c)) * W') * (U' ^ ((p : ℝ) / (2 * c)) * W'))
        = A * (U' ^ ((q : ℝ) / (2 * c)) * U' ^ ((p : ℝ) / (2 * c))) * W' ^ 2 := by ring
      _ = _ := by rw [a1, a2]; ring
  rw [k5, Real.sqrt_sq (by positivity)]

end Sandwich

end Confine
