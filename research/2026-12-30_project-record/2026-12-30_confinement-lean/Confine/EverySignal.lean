import Confine.LongChain

/-!
# One good box: a mass gap in every large box, at every distance

Two copies of the chain are split into the part that is odd and the part that is even under exchange
of the copies.  The connected correlation needs the odd part once, and the odd part is small when the
box test passes.  Neither the rate nor the constant depends on the size of the box.
-/

open MeasureTheory Finset

namespace Confine

set_option linter.unusedSectionVars false

section Sectors

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [T2Space X]
  [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
  {μ : Measure X} [IsFiniteMeasure μ] {N : ℕ} [NeZero N]

/-- the product of the same sector of two different kernels -/
lemma comp_sec2 (ρ : CycAct N μ) {S S' : X → X → ℝ} (hS : KCont S) (hS' : KCont S')
    (hi : Inv ρ S') {a : ZMod N → ℝ} (ha : ∀ j, ∑ k, a k * a (j - k) = a j) :
    comp μ (sec ρ S a) (sec ρ S' a) = sec ρ (comp μ S S') a := by
  ext x y
  have hc1 : ∀ k, Continuous fun z => S x (ρ.r k z) := fun k =>
    hS.comp₂ (by fun_prop) (ρ.cont k)
  have hc2 : ∀ w, Continuous fun z => S' z w := fun w => hS'.comp₂ (by fun_prop) (by fun_prop)
  have h1 : ∀ k l, ∫ z, S x (ρ.r k z) * S' z (ρ.r l y) ∂μ = comp μ S S' x (ρ.r (k + l) y) := by
    intro k l
    have hF : Continuous fun z => S x z * S' z (ρ.r (k + l) y) :=
      (hS.comp₂ (by fun_prop) (by fun_prop)).mul (hc2 _)
    have := integral_shift ρ k hF
    unfold comp
    rw [← this]
    congr 1; ext z
    rw [ρ.add, hi]
  have h2 : comp μ (sec ρ S a) (sec ρ S' a) x y
      = ∑ k, ∑ l, a k * a l * comp μ S S' x (ρ.r (k + l) y) := by
    unfold comp sec
    simp_rw [Finset.sum_mul_sum]
    rw [integral_finsetSum]
    · refine Finset.sum_congr rfl fun k _ => ?_
      rw [integral_finsetSum]
      · refine Finset.sum_congr rfl fun l _ => ?_
        have := h1 k l
        unfold comp at this
        rw [← this, ← integral_const_mul]
        congr 1; ext z; ring
      · intro l _
        exact integrable_of_cont ((continuous_const.mul (hc1 k)).mul
          (continuous_const.mul (hc2 _)))
    · intro k _
      exact integrable_of_cont (continuous_finsetSum _ fun l _ =>
        (continuous_const.mul (hc1 k)).mul (continuous_const.mul (hc2 _)))
  rw [h2]
  have h3 : ∀ k, ∑ l, a k * a l * comp μ S S' x (ρ.r (k + l) y)
      = ∑ j, a k * a (j - k) * comp μ S S' x (ρ.r j y) := by
    intro k
    rw [← Equiv.sum_comp (Equiv.addLeft k)
      (fun j => a k * a (j - k) * comp μ S S' x (ρ.r j y))]
    refine Finset.sum_congr rfl fun l _ => ?_
    simp
  simp_rw [h3]
  rw [Finset.sum_comm]
  unfold sec
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [← Finset.sum_mul, ha]

/-- the powers of one sector are the sector of the powers -/
lemma pw_sec (ρ : CycAct N μ) {S : X → X → ℝ} (hS : KCont S) (hi : Inv ρ S)
    {a : ZMod N → ℝ} (ha : ∀ j, ∑ k, a k * a (j - k) = a j) (n : ℕ) :
    pw μ (sec ρ S a) n = sec ρ (pw μ S n) a := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change comp μ (sec ρ S a) (pw μ (sec ρ S a) n) = sec ρ (comp μ S (pw μ S n)) a
    rw [ih, comp_sec2 ρ hS (pw_cont hS n) (pw_inv ρ hS hi n) ha]

/-- square norm of a power of one sector -/
lemma hs_pw_sec (ρ : CycAct N μ) {S : X → X → ℝ} (hS : KCont S) (hs' : ∀ x y, S x y = S y x)
    (hi : Inv ρ S) {a : ZMod N → ℝ} (ha : ∀ j, ∑ k, a k * a (j - k) = a j)
    (hae : ∀ k, a (-k) = a k) (n : ℕ) :
    hs μ (pw μ (sec ρ S a) n) = ∑ k, a k * twTr ρ (pw μ S (2 * n + 1)) k := by
  rw [pw_sec ρ hS hi ha n, hs_sec ρ (pw_cont hS n) (pw_symm hS hs' n) (pw_inv ρ hS hi n) ha hae,
    pw_add hS, show n + n + 1 = 2 * n + 1 by ring]

end Sectors

section Signals

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [T2Space X]
  [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
  {μ : Measure X} [IsProbabilityMeasure μ]

/-- two copies of a chain, the part that is odd (`e = -1`) or even (`e = 1`) under exchange -/
noncomputable def cp (μ : Measure X) [IsProbabilityMeasure μ] (T : X → X → ℝ) (e : ℝ) :
    X × X → X × X → ℝ := sec (swapAct μ) (two T) (swapWt e)

lemma cp_cont {T : X → X → ℝ} (hT : KCont T) (e : ℝ) : KCont (cp μ T e) :=
  sec_cont _ (two_cont hT) _

lemma cp_symm {T : X → X → ℝ} (hs' : ∀ x y, T x y = T y x) (e : ℝ) (p q : X × X) :
    cp μ T e p q = cp μ T e q p :=
  sec_symm (swapAct μ) (two_symm hs') (swap_inv T) (swapWt_even e) p q

lemma cp_pw {T : X → X → ℝ} (hT : KCont T) {e : ℝ} (he : e ^ 2 = 1) (n : ℕ) (p q : X × X) :
    pw (μ.prod μ) (cp μ T e) n p q
      = (pw μ T n p.1 q.1 * pw μ T n p.2 q.2 + e * (pw μ T n p.1 q.2 * pw μ T n p.2 q.1)) / 2 := by
  unfold cp
  rw [pw_sec (swapAct μ) (two_cont hT) (swap_inv T) (swapWt_idem he) n]
  unfold sec
  rw [sum_zmod2, pw_two]
  have a0 : swapWt e 0 = 1 / 2 := by simp [swapWt]
  have a1 : swapWt e 1 = e / 2 := by simp [swapWt]
  rw [a0, a1, (swapAct μ).zero]
  have : (swapAct μ).r 1 q = q.swap := by simp [swapAct]
  rw [this]
  simp only [two, Prod.fst_swap, Prod.snd_swap]
  ring

lemma cp_hs {T : X → X → ℝ} (hT : KCont T) (hs' : ∀ x y, T x y = T y x) {e : ℝ}
    (he : e ^ 2 = 1) (n : ℕ) :
    hs (μ.prod μ) (pw (μ.prod μ) (cp μ T e) n)
      = ((∫ x, pw μ T (2 * n + 1) x x ∂μ) ^ 2 + e * ∫ x, pw μ T (4 * n + 3) x x ∂μ) / 2 := by
  unfold cp
  rw [hs_pw_sec (swapAct μ) (two_cont hT) (two_symm hs') (swap_inv T) (swapWt_idem he)
    (swapWt_even e), swap_tr hT, show 2 * (2 * n + 1) + 1 = 4 * n + 3 by ring]

/-- the connected correlation as an integral over two copies -/
lemma two_copies {S R : X → X → ℝ} (hS : KCont S) (hR : KCont R) {g h : X → ℝ}
    (hg : Continuous g) (hh : Continuous h) :
    ∫ p : X × X, ∫ q : X × X, g p.1 * h q.1 * (S p.1 q.1 * R q.1 p.1 * (S p.2 q.2 * R q.2 p.2)
        - S p.1 q.2 * R q.2 p.1 * (S p.2 q.1 * R q.1 p.2)) ∂(μ.prod μ) ∂(μ.prod μ)
      = (∫ x, ∫ y, g x * h y * (S x y * R y x) ∂μ ∂μ) * (∫ x, ∫ y, S x y * R y x ∂μ ∂μ)
        - (∫ x, ∫ y, g x * (S x y * R y x) ∂μ ∂μ) * (∫ x, ∫ y, h y * (S x y * R y x) ∂μ ∂μ) := by
  have cS : ∀ {W : Type _} [TopologicalSpace W] {f k : W → X}, Continuous f → Continuous k →
      Continuous fun w => S (f w) (k w) := fun hf hk => hS.comp₂ hf hk
  have cR : ∀ {W : Type _} [TopologicalSpace W] {f k : W → X}, Continuous f → Continuous k →
      Continuous fun w => R (f w) (k w) := fun hf hk => hR.comp₂ hf hk
  -- inner integral over the two end points
  have inner : ∀ p : X × X, ∫ q : X × X, g p.1 * h q.1 *
        (S p.1 q.1 * R q.1 p.1 * (S p.2 q.2 * R q.2 p.2)
          - S p.1 q.2 * R q.2 p.1 * (S p.2 q.1 * R q.1 p.2)) ∂(μ.prod μ)
      = (∫ y, g p.1 * h y * (S p.1 y * R y p.1) ∂μ) * (∫ y, S p.2 y * R y p.2 ∂μ)
        - (∫ y, g p.1 * (S p.1 y * R y p.1) ∂μ) * (∫ y, h y * (S p.2 y * R y p.2) ∂μ) := by
    intro p
    have b1 : Continuous fun q : X × X => (g p.1 * h q.1 * (S p.1 q.1 * R q.1 p.1))
        * (S p.2 q.2 * R q.2 p.2) :=
      ((continuous_const.mul (hh.comp continuous_fst)).mul
        ((cS (by fun_prop) (by fun_prop)).mul (cR (by fun_prop) (by fun_prop)))).mul
        ((cS (by fun_prop) (by fun_prop)).mul (cR (by fun_prop) (by fun_prop)))
    have b2 : Continuous fun q : X × X => (h q.1 * (S p.2 q.1 * R q.1 p.2))
        * (g p.1 * (S p.1 q.2 * R q.2 p.1)) :=
      ((hh.comp continuous_fst).mul
        ((cS (by fun_prop) (by fun_prop)).mul (cR (by fun_prop) (by fun_prop)))).mul
        (continuous_const.mul
          ((cS (by fun_prop) (by fun_prop)).mul (cR (by fun_prop) (by fun_prop))))
    have e : ∀ q : X × X, g p.1 * h q.1 *
          (S p.1 q.1 * R q.1 p.1 * (S p.2 q.2 * R q.2 p.2)
            - S p.1 q.2 * R q.2 p.1 * (S p.2 q.1 * R q.1 p.2))
        = (g p.1 * h q.1 * (S p.1 q.1 * R q.1 p.1)) * (S p.2 q.2 * R q.2 p.2)
          - (h q.1 * (S p.2 q.1 * R q.1 p.2)) * (g p.1 * (S p.1 q.2 * R q.2 p.1)) := by
      intro q; ring
    simp_rw [e]
    rw [integral_sub (integrable_of_cont b1) (integrable_of_cont b2),
      integral_prod_mul (fun y => g p.1 * h y * (S p.1 y * R y p.1)) (fun y => S p.2 y * R y p.2),
      integral_prod_mul (fun y => h y * (S p.2 y * R y p.2)) (fun y => g p.1 * (S p.1 y * R y p.1))]
    ring
  simp_rw [inner]
  have d1 : Continuous fun x => ∫ y, g x * h y * (S x y * R y x) ∂μ :=
    cont_integral (F := fun x y => g x * h y * (S x y * R y x))
      (((hg.comp continuous_fst).mul (hh.comp continuous_snd)).mul
        ((cS (by fun_prop) (by fun_prop)).mul (cR (by fun_prop) (by fun_prop))))
  have d2 : Continuous fun x => ∫ y, S x y * R y x ∂μ :=
    cont_integral (F := fun x y => S x y * R y x)
      ((cS (by fun_prop) (by fun_prop)).mul (cR (by fun_prop) (by fun_prop)))
  have d3 : Continuous fun x => ∫ y, g x * (S x y * R y x) ∂μ :=
    cont_integral (F := fun x y => g x * (S x y * R y x))
      ((hg.comp continuous_fst).mul
        ((cS (by fun_prop) (by fun_prop)).mul (cR (by fun_prop) (by fun_prop))))
  have d4 : Continuous fun x => ∫ y, h y * (S x y * R y x) ∂μ :=
    cont_integral (F := fun x y => h y * (S x y * R y x))
      ((hh.comp continuous_snd).mul
        ((cS (by fun_prop) (by fun_prop)).mul (cR (by fun_prop) (by fun_prop))))
  have f1 : Continuous fun p : X × X => (∫ y, g p.1 * h y * (S p.1 y * R y p.1) ∂μ)
      * (∫ y, S p.2 y * R y p.2 ∂μ) := (d1.comp continuous_fst).mul (d2.comp continuous_snd)
  have f2 : Continuous fun p : X × X => (∫ y, g p.1 * (S p.1 y * R y p.1) ∂μ)
      * (∫ y, h y * (S p.2 y * R y p.2) ∂μ) := (d3.comp continuous_fst).mul (d4.comp continuous_snd)
  rw [integral_sub (integrable_of_cont f1) (integrable_of_cont f2),
    integral_prod_mul (fun x => ∫ y, g x * h y * (S x y * R y x) ∂μ)
      (fun x => ∫ y, S x y * R y x ∂μ),
    integral_prod_mul (fun x => ∫ y, g x * (S x y * R y x) ∂μ)
      (fun x => ∫ y, h y * (S x y * R y x) ∂μ)]

/-- **Every signal, at every distance, in one box.**  A closed chain of `4c` links, `c = e+1`.
`Z₂`, `Z₄` are the traces for `2c` and `4c` links and `δ` bounds the defect `1 - Z₄/Z₂²`.  Two
observables `r+1 ≤ 2c` links apart have a connected correlation of at most
`4 Mg Mh δ^((r+1)/2c)`. -/
theorem signals_everywhere {T : X → X → ℝ} (hT : KCont T) (hs' : ∀ x y, T x y = T y x)
    {g h : X → ℝ} (hg : Continuous g) (hh : Continuous h) {Mg Mh : ℝ} (hMg0 : 0 ≤ Mg)
    (hMh0 : 0 ≤ Mh) (hMg : ∀ x, |g x| ≤ Mg) (hMh : ∀ x, |h x| ≤ Mh)
    {e r m : ℕ} (hrm : r + 1 + (m + 1) = 4 * (e + 1)) (hr : r + 1 ≤ 2 * (e + 1))
    {Z₂ Z₄ δ : ℝ} (hZ₂ : Z₂ = ∫ x, pw μ T (2 * e + 1) x x ∂μ)
    (hZ₄ : Z₄ = ∫ x, pw μ T (4 * e + 3) x x ∂μ) (h4 : 0 < Z₄) (hδ : (1 - δ) * Z₂ ^ 2 ≤ Z₄)
    (hδ0 : 0 < δ) (hδ1 : δ ≤ 1 / 50) :
    |(∫ x, ∫ y, g x * h y * (pw μ T r x y * pw μ T m y x) ∂μ ∂μ) * Z₄
        - (∫ x, ∫ y, g x * (pw μ T r x y * pw μ T m y x) ∂μ ∂μ)
          * (∫ x, ∫ y, h y * (pw μ T r x y * pw μ T m y x) ∂μ ∂μ)|
      ≤ 4 * Mg * Mh * δ ^ (((r + 1 : ℕ) : ℝ) / (2 * (e + 1 : ℕ) : ℝ)) * Z₄ ^ 2 := by
  have cr := pw_cont (μ := μ) hT r
  have cm := pw_cont (μ := μ) hT m
  -- the closed chain itself
  have hZc : ∫ x, ∫ y, pw μ T r x y * pw μ T m y x ∂μ ∂μ = Z₄ := by
    rw [hZ₄, show 4 * e + 3 = r + m + 1 by omega, ← pw_add hT]
    rfl
  -- the four square norms
  have hm1 : (-1 : ℝ) ^ 2 = 1 := by norm_num
  have hp1 : (1 : ℝ) ^ 2 = 1 := by norm_num
  have hpur : Z₄ ^ 2 - ∫ x, pw μ T (8 * e + 7) x x ∂μ ≤ (Z₂ ^ 2 - Z₄) ^ 2 / 2 := by
    rw [hZ₂, hZ₄]; exact purity hT hs' e
  have h84 : ∫ x, pw μ T (8 * e + 7) x x ∂μ ≤ Z₄ ^ 2 := by
    have := tr_double_le (μ := μ) hT hs' (2 * e + 1)
    rw [show 4 * (2 * e + 1) + 3 = 8 * e + 7 by ring,
      show 2 * (2 * e + 1) + 1 = 4 * e + 3 by ring] at this
    rw [hZ₄]; exact this
  have h42 : Z₄ ≤ Z₂ ^ 2 := by rw [hZ₂, hZ₄]; exact tr_double_le hT hs' e
  have hZ22 : Z₂ ^ 2 ≤ 50 / 49 * Z₄ := by nlinarith [sq_nonneg Z₂]
  have hdef : Z₂ ^ 2 - Z₄ ≤ 50 / 49 * (δ * Z₄) := by nlinarith [sq_nonneg Z₂]
  have hdef0 : 0 ≤ Z₂ ^ 2 - Z₄ := by linarith
  have U1 : hs (μ.prod μ) (pw (μ.prod μ) (cp μ T (-1)) (2 * e + 1)) ≤ (δ * Z₄) ^ 2 := by
    rw [cp_hs hT hs' hm1, show 2 * (2 * e + 1) + 1 = 4 * e + 3 by ring,
      show 4 * (2 * e + 1) + 3 = 8 * e + 7 by ring, ← hZ₄]
    have : (Z₂ ^ 2 - Z₄) ^ 2 ≤ (50 / 49 * (δ * Z₄)) ^ 2 := pow_le_pow_left₀ hdef0 hdef 2
    nlinarith [sq_nonneg (δ * Z₄)]
  have U2 : hs (μ.prod μ) (pw (μ.prod μ) (cp μ T 1) (2 * e + 1)) ≤ Z₄ ^ 2 := by
    rw [cp_hs hT hs' hp1, show 2 * (2 * e + 1) + 1 = 4 * e + 3 by ring,
      show 4 * (2 * e + 1) + 3 = 8 * e + 7 by ring, ← hZ₄]
    linarith
  have W1 : hs (μ.prod μ) (pw (μ.prod μ) (cp μ T (-1)) e) ≤ 25 / 49 * (δ * Z₄) := by
    rw [cp_hs hT hs' hm1, ← hZ₂, ← hZ₄]; linarith
  have W2 : hs (μ.prod μ) (pw (μ.prod μ) (cp μ T 1) e) ≤ 50 / 49 * Z₄ := by
    rw [cp_hs hT hs' hp1, ← hZ₂, ← hZ₄]; linarith
  have cg : Continuous fun p : X × X => g p.1 := hg.comp continuous_fst
  have ch : Continuous fun p : X × X => h p.1 := hh.comp continuous_fst
  have J1 := long_chain (μ := μ.prod μ) (cp_cont (μ := μ) hT (-1)) (cp_cont (μ := μ) hT 1)
    (cp_symm hs' (-1)) (cp_symm hs' 1) cg ch hMg0 hMh0 (fun p => hMg _) (fun p => hMh _)
    hrm hr U1 U2 W2
  have J2 := long_chain (μ := μ.prod μ) (cp_cont (μ := μ) hT 1) (cp_cont (μ := μ) hT (-1))
    (cp_symm hs' 1) (cp_symm hs' (-1)) cg ch hMg0 hMh0 (fun p => hMg _) (fun p => hMh _)
    hrm hr U2 U1 W1
  set τ : ℝ := ((r + 1 : ℕ) : ℝ) / (2 * (e + 1 : ℕ) : ℝ) with hτ
  have he0 : (0:ℝ) < ((e + 1 : ℕ) : ℝ) := by positivity
  have hτ0 : 0 ≤ τ := by rw [hτ]; positivity
  have hτ1 : τ ≤ 1 := by
    rw [hτ, div_le_one (by positivity)]
    exact_mod_cast hr
  have hhalf : ((r + 1 : ℕ) : ℝ) / (4 * (e + 1 : ℕ) : ℝ) = τ / 2 := by
    rw [hτ]; field_simp; ring
  rw [hhalf] at J1 J2
  have hδZ : 0 ≤ δ * Z₄ := by positivity
  -- squares and half exponents
  have sqr : ∀ {A s : ℝ}, 0 ≤ A → (A ^ 2) ^ (s / 2) = A ^ s := by
    intro A s hA
    rw [← Real.rpow_natCast, ← Real.rpow_mul hA]
    congr 1; push_cast; ring
  have sqr' : ∀ {A : ℝ}, 0 ≤ A → (A ^ 2) ^ (1 / 2 - τ / 2) = A ^ (1 - τ) := by
    intro A hA
    rw [show 1 / 2 - τ / 2 = (1 - τ) / 2 by ring, sqr hA]
  rw [sqr hδZ, sqr' h4.le] at J1
  rw [sqr h4.le, sqr' hδZ] at J2
  have z1 : Z₄ ^ τ * Z₄ ^ (1 - τ) = Z₄ := by
    rw [← Real.rpow_add h4, add_sub_cancel, Real.rpow_one]
  have t1 : (δ * Z₄) ^ τ * Z₄ ^ (1 - τ) * (50 / 49 * Z₄) = 50 / 49 * (δ ^ τ * Z₄ ^ 2) := by
    rw [Real.mul_rpow hδ0.le h4.le]
    calc δ ^ τ * Z₄ ^ τ * Z₄ ^ (1 - τ) * (50 / 49 * Z₄)
        = 50 / 49 * (δ ^ τ * (Z₄ ^ τ * Z₄ ^ (1 - τ)) * Z₄) := by ring
      _ = _ := by rw [z1]; ring
  have t2 : Z₄ ^ τ * (δ * Z₄) ^ (1 - τ) * (25 / 49 * (δ * Z₄)) ≤ 25 / 49 * (δ ^ τ * Z₄ ^ 2) := by
    rw [Real.mul_rpow hδ0.le h4.le]
    have : δ ^ (1 - τ) * δ ≤ δ ^ τ := by
      rw [← Real.rpow_add_one hδ0.ne']
      exact Real.rpow_le_rpow_of_exponent_ge hδ0 (by linarith) (by linarith)
    calc Z₄ ^ τ * (δ ^ (1 - τ) * Z₄ ^ (1 - τ)) * (25 / 49 * (δ * Z₄))
        = 25 / 49 * ((δ ^ (1 - τ) * δ) * (Z₄ ^ τ * Z₄ ^ (1 - τ)) * Z₄) := by ring
      _ = 25 / 49 * ((δ ^ (1 - τ) * δ) * Z₄ ^ 2) := by rw [z1]; ring
      _ ≤ _ := by
          refine mul_le_mul_of_nonneg_left ?_ (by norm_num)
          exact mul_le_mul_of_nonneg_right this (sq_nonneg _)
  rw [t1] at J1
  have J2' := J2.trans (mul_le_mul_of_nonneg_left t2 (mul_nonneg hMg0 hMh0))
  -- put the two terms together
  have cK : ∀ e' n, KCont (pw (μ.prod μ) (cp μ T e') n) := fun e' n =>
    pw_cont (μ := μ.prod μ) (cp_cont (μ := μ) hT e') n
  have cint : ∀ e1 e2 : ℝ, Continuous fun z : (X × X) × (X × X) => g z.1.1 * h z.2.1 *
      (pw (μ.prod μ) (cp μ T e1) r z.1 z.2 * pw (μ.prod μ) (cp μ T e2) m z.2 z.1) := by
    intro e1 e2
    exact ((hg.comp (by fun_prop)).mul (hh.comp (by fun_prop))).mul
      (((cK e1 r).comp₂ (by fun_prop) (by fun_prop)).mul
        ((cK e2 m).comp₂ (by fun_prop) (by fun_prop)))
  have hsum : (∫ x, ∫ y, g x * h y * (pw μ T r x y * pw μ T m y x) ∂μ ∂μ) * Z₄
        - (∫ x, ∫ y, g x * (pw μ T r x y * pw μ T m y x) ∂μ ∂μ)
          * (∫ x, ∫ y, h y * (pw μ T r x y * pw μ T m y x) ∂μ ∂μ)
      = 2 * ((∫ p : X × X, ∫ q : X × X, g p.1 * h q.1 * (pw (μ.prod μ) (cp μ T (-1)) r p q
            * pw (μ.prod μ) (cp μ T 1) m q p) ∂(μ.prod μ) ∂(μ.prod μ))
          + ∫ p : X × X, ∫ q : X × X, g p.1 * h q.1 * (pw (μ.prod μ) (cp μ T 1) r p q
            * pw (μ.prod μ) (cp μ T (-1)) m q p) ∂(μ.prod μ) ∂(μ.prod μ)) := by
    rw [← hZc, ← two_copies cr cm hg hh]
    have i1 : ∀ e1 e2 : ℝ, ∀ p : X × X, Integrable (fun q : X × X => g p.1 * h q.1 *
        (pw (μ.prod μ) (cp μ T e1) r p q * pw (μ.prod μ) (cp μ T e2) m q p)) (μ.prod μ) :=
      fun e1 e2 p => integrable_of_cont ((cint e1 e2).comp (f := fun q => (p, q)) (by fun_prop))
    have i2 : ∀ e1 e2 : ℝ, Integrable (fun p : X × X => ∫ q : X × X, g p.1 * h q.1 *
        (pw (μ.prod μ) (cp μ T e1) r p q * pw (μ.prod μ) (cp μ T e2) m q p) ∂(μ.prod μ))
        (μ.prod μ) := fun e1 e2 =>
      integrable_of_cont (cont_integral (F := fun p q : X × X => g p.1 * h q.1 *
        (pw (μ.prod μ) (cp μ T e1) r p q * pw (μ.prod μ) (cp μ T e2) m q p)) (cint e1 e2))
    rw [← integral_add (i2 _ _) (i2 _ _), ← integral_const_mul]
    refine integral_congr_ae (Filter.Eventually.of_forall fun p => ?_)
    simp only
    rw [← integral_add (i1 _ _ p) (i1 _ _ p), ← integral_const_mul]
    refine integral_congr_ae (Filter.Eventually.of_forall fun q => ?_)
    simp only
    rw [cp_pw hT hm1, cp_pw hT hp1, cp_pw hT hm1, cp_pw hT hp1]
    ring
  rw [hsum, abs_mul, abs_two]
  have hpos : 0 ≤ Mg * Mh * (δ ^ τ * Z₄ ^ 2) := by positivity
  have := abs_add_le (∫ p : X × X, ∫ q : X × X, g p.1 * h q.1 * (pw (μ.prod μ) (cp μ T (-1)) r p q
            * pw (μ.prod μ) (cp μ T 1) m q p) ∂(μ.prod μ) ∂(μ.prod μ))
          (∫ p : X × X, ∫ q : X × X, g p.1 * h q.1 * (pw (μ.prod μ) (cp μ T 1) r p q
            * pw (μ.prod μ) (cp μ T (-1)) m q p) ∂(μ.prod μ) ∂(μ.prod μ))
  nlinarith

end Signals

section BoxSignals

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  {μG : Measure G} [IsProbabilityMeasure μG]

/-- **Every signal, at every distance, in one box.**  A box of extent `a = 4(e+1)` in direction 0
and any cross-section `b × c × d`, whose defect of doubling half of that extent is at most
`δ ≤ 1/50`.  Observables on slice `0` and on slice `t`, `t ≤ a/2`, have a connected correlation of
at most `4 MF MH δ^(2t/a)`. -/
theorem corr_everywhere [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ}
    (hs : Continuous s) (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) (e b c d : ℕ) {δ : ℝ}
    (hδ0 : 0 < δ) (hδ1 : δ ≤ 1 / 50)
    (hδ : 1 - torZ μG s 1 (4 * (e + 1)) b c d / torZ μG s 1 (2 * (e + 1)) b c d ^ 2 ≤ δ)
    {a t : ℕ} (ha : a = 4 * (e + 1)) (ht0 : 0 < t) (ht : t ≤ 2 * (e + 1)) (h0 : 0 < a) (h1 : t < a)
    {F H : ((Fin b × Fin c × Fin d) × Fin 3 → G) → ℝ} (hF : Continuous F) (hH : Continuous H)
    {MF MH : ℝ} (hMF : ∀ x, |F x| ≤ MF) (hMH : ∀ x, |H x| ≤ MH) :
    |boxMean μG s a b c d (fun U => F (slice U ⟨0, h0⟩) * H (slice U ⟨t, h1⟩))
        - boxMean μG s a b c d (fun U => F (slice U ⟨0, h0⟩))
          * boxMean μG s a b c d (fun U => H (slice U ⟨t, h1⟩))|
      ≤ 4 * MF * MH * δ ^ ((t : ℝ) / (2 * (e + 1 : ℕ) : ℝ)) := by
  obtain ⟨r, rfl⟩ : ∃ r, t = r + 1 := ⟨t - 1, by omega⟩
  obtain ⟨m, hm⟩ : ∃ m, r + 1 + (m + 1) = 4 * (e + 1) := ⟨4 * (e + 1) - r - 2, by omega⟩
  have hTc := transfer_cont (μG := μG) (sh3 b c d) hs (fun _ _ _ => (1:G))
  have hTs := transfer_symm (μG := μG) (sh3 b c d) hsc hsi (fun _ _ _ => (1:G))
  have hMF0 : 0 ≤ MF := (abs_nonneg _).trans (hMF 1)
  have hMH0 : 0 ≤ MH := (abs_nonneg _).trans (hMH 1)
  have hZ2 : 0 < torZ μG s 1 (2 * (e + 1)) b c d := torZ_pos hs 1 _ b c d
  have hZ4 : 0 < torZ μG s 1 (4 * (e + 1)) b c d := torZ_pos hs 1 _ b c d
  have e2 : torZ μG s 1 (2 * (e + 1)) b c d
      = ∫ x, pw (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
          (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) (2 * e + 1) x x
          ∂(Measure.pi fun _ => μG) := torZ_trace_one hs hsi (2 * e + 1) b c d
  have e4 : torZ μG s 1 (4 * (e + 1)) b c d
      = ∫ x, pw (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
          (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) (4 * e + 3) x x
          ∂(Measure.pi fun _ => μG) := torZ_trace_one hs hsi (4 * e + 3) b c d
  have hδ' : (1 - δ) * torZ μG s 1 (2 * (e + 1)) b c d ^ 2 ≤ torZ μG s 1 (4 * (e + 1)) b c d := by
    have : 1 - δ ≤ torZ μG s 1 (4 * (e + 1)) b c d / torZ μG s 1 (2 * (e + 1)) b c d ^ 2 := by
      linarith
    rwa [le_div_iff₀ (pow_pos hZ2 2)] at this
  have key := signals_everywhere (μ := Measure.pi fun _ => μG) hTc hTs hF hH hMF0 hMH0 hMF hMH
    hm ht e2 e4 hZ4 hδ' hδ0 hδ1
  -- the three means as traces
  have gen : ∀ {F H : ((Fin b × Fin c × Fin d) × Fin 3 → G) → ℝ}, Continuous F → Continuous H →
      ∀ (a : ℕ) (_ : a = r + 1 + m + 1) (h0 : 0 < a) (h1 : r + 1 < a),
      ∫ U : Site a b c d × Fin 4 → G, (F (slice U ⟨0, h0⟩) * H (slice U ⟨r + 1, h1⟩)) *
        Real.exp (act (tsh a b c d) s (ttw a b c d 1) U) ∂(Measure.pi fun _ => μG)
      = ∫ x, ∫ x', F x * H x' * (pw (Measure.pi fun _ => μG)
          (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) r x x' * pw (Measure.pi fun _ => μG)
          (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) m x' x)
          ∂(Measure.pi fun _ => μG) ∂(Measure.pi fun _ => μG) := by
    intro F H hF hH a ha h0 h1
    subst ha
    refine (slice_trace hs hsi r m b c d hF hH).trans ?_
    congr 1; ext x
    rw [← integral_const_mul]
    congr 1; ext x'
    ring
  have ha' : a = r + 1 + m + 1 := by omega
  have m1 := gen hF hH a ha' h0 h1
  have m2 := gen hF (continuous_const (y := (1:ℝ))) a ha' h0 h1
  have m3 := gen (continuous_const (y := (1:ℝ))) hH a ha' h0 h1
  simp only [mul_one, one_mul] at m2 m3
  unfold boxMean
  rw [m1, m2, m3, ha]
  set Z := torZ μG s 1 (4 * (e + 1)) b c d with hZd
  have e : ∀ A B C : ℝ, A / Z - B / Z * (C / Z) = (A * Z - B * C) / Z ^ 2 := by
    intro A B C; field_simp
  rw [e, abs_div, abs_of_pos (pow_pos hZ4 2), div_le_iff₀ (pow_pos hZ4 2)]
  exact key

/-- **One good box, then every large box, every signal and every distance.**  Let `50 D ≤ ρ < 1` for
the box test number `D` of one even size `L`.  Then in every box of side `2^(k+1) L` in all four
directions, any two observables on slices `t` steps apart, `t` up to half the box, have a connected
correlation of at most `4 MF MH ρ^(t/L)`.  Neither the rate nor the constant depends on the size of
the box. -/
theorem one_box_gap_explicit (μG : Measure G) [IsProbabilityMeasure μG] [μG.IsMulLeftInvariant]
    [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    {ρ : ℝ} (hρ0 : 0 < ρ) (hρ1 : ρ < 1) (hbox : 50 * boxDefect μG s L ≤ ρ)
    {k M : ℕ} (hM : M = 2 ^ (k + 1) * L) {t : ℕ} (ht0 : 0 < t) (ht : 2 * t ≤ M)
    (h0 : 0 < M) (h1 : t < M) {F H : ((Fin M × Fin M × Fin M) × Fin 3 → G) → ℝ}
    (hF : Continuous F) (hH : Continuous H) {MF MH : ℝ} (hMF : ∀ x, |F x| ≤ MF)
    (hMH : ∀ x, |H x| ≤ MH) :
    |boxMean μG s M M M M (fun U => F (slice U ⟨0, h0⟩) * H (slice U ⟨t, h1⟩))
        - boxMean μG s M M M M (fun U => F (slice U ⟨0, h0⟩))
          * boxMean μG s M M M M (fun U => H (slice U ⟨t, h1⟩))|
      ≤ 4 * MF * MH * ρ ^ ((t : ℝ) / L) := by
  have hL' : (0:ℝ) < L := Nat.cast_pos.mpr hL0
  have hMF0 : 0 ≤ MF := (abs_nonneg _).trans (hMF 1)
  have hMH0 : 0 ≤ MH := (abs_nonneg _).trans (hMH 1)
  obtain ⟨hD0, hD1, hD2⟩ := boxDefect_pow μG hs hsc hsi hL hL0 (by linarith) k
  -- the side is `4 (e+1)`
  obtain ⟨l, hl⟩ := hL
  have hl0 : 0 < l := by omega
  have hpos : 0 < 2 ^ k * l := by positivity
  obtain ⟨e, he⟩ : ∃ e, 2 ^ k * l = e + 1 := ⟨2 ^ k * l - 1, by omega⟩
  have h2 : 2 ^ k * L = 2 * (e + 1) := by rw [← he, hl]; ring
  have h4 : M = 4 * (e + 1) := by rw [hM, ← he, hl]; ring
  have hM2 : M = 2 * (2 * (e + 1)) := by rw [h4]; ring
  set δ : ℝ := ρ ^ 2 ^ k / 50 with hδ
  have hδ0 : 0 < δ := by positivity
  have hpow1 : ρ ^ 2 ^ k ≤ 1 := pow_le_one₀ hρ0.le hρ1.le
  have hδ1 : δ ≤ 1 / 50 := by rw [hδ]; linarith
  have hdef : 1 - torZ μG s 1 (4 * (e + 1)) M M M / torZ μG s 1 (2 * (e + 1)) M M M ^ 2 ≤ δ := by
    have e1 : 1 - torZ μG s 1 (4 * (e + 1)) M M M / torZ μG s 1 (2 * (e + 1)) M M M ^ 2
        = boxDefect μG s (2 ^ k * L) := by
      unfold boxDefect
      rw [h2, ← hM2, ← h4]
    rw [e1, hδ, le_div_iff₀ (by norm_num), mul_comm]
    exact hD2.trans (pow_le_pow_left₀ (by positivity) hbox _)
  refine (corr_everywhere hs hsc hsi e M M M hδ0 hδ1 hdef h4 ht0 (by omega) h0 h1 hF hH hMF
    hMH).trans ?_
  refine mul_le_mul_of_nonneg_left ?_ (by positivity)
  -- `δ^(t/(2^k L)) ≤ ρ^(t/L)`
  have hden : (2 * (e + 1 : ℕ) : ℝ) = 2 ^ k * L := by exact_mod_cast h2.symm
  rw [hden]
  have hx : (0:ℝ) ≤ (t:ℝ) / (2 ^ k * L) := by positivity
  have hδρ : δ ≤ ρ ^ 2 ^ k := by
    rw [hδ]; exact div_le_self (by positivity) (by norm_num)
  refine (Real.rpow_le_rpow hδ0.le hδρ hx).trans (le_of_eq ?_)
  rw [← Real.rpow_natCast, ← Real.rpow_mul hρ0.le]
  congr 1
  push_cast
  field_simp

end BoxSignals

/-- **Color: one good box gives a mass gap in every large box, at every distance**, for `SU(n)` with
Wilson's action.  There is a rate `m > 0` such that in every box of side `2^(k+1) L` in all four
directions, any two observables on slices `t` steps apart, `t` up to half the box, have a connected
correlation of at most `4 MF MH exp(-m t)`. -/
theorem SU_gap_everywhere (n : ℕ) [NeZero n] (β : ℝ) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (hbox : boxDefect (haarSU n) (wilson n β) L < 1 / 50) :
    ∃ m : ℝ, 0 < m ∧ ∀ (k M : ℕ) (_ : M = 2 ^ (k + 1) * L) (t : ℕ) (_ : 0 < t) (_ : 2 * t ≤ M)
      (h0 : 0 < M) (h1 : t < M)
      {F H : ((Fin M × Fin M × Fin M) × Fin 3 → SU n) → ℝ}, Continuous F → Continuous H →
      ∀ {MF MH : ℝ}, (∀ x, |F x| ≤ MF) → (∀ x, |H x| ≤ MH) →
      |boxMean (haarSU n) (wilson n β) M M M M
            (fun U => F (slice U ⟨0, h0⟩) * H (slice U ⟨t, h1⟩))
          - boxMean (haarSU n) (wilson n β) M M M M (fun U => F (slice U ⟨0, h0⟩))
            * boxMean (haarSU n) (wilson n β) M M M M (fun U => H (slice U ⟨t, h1⟩))|
        ≤ 4 * MF * MH * Real.exp (-(m * t)) := by
  set ρ := max (50 * boxDefect (haarSU n) (wilson n β) L) (1 / 2) with hρ
  have hρ1 : ρ < 1 := max_lt (by linarith) (by norm_num)
  have hρ0 : 0 < ρ := lt_of_lt_of_le (by norm_num) (le_max_right _ _)
  have hlog : 0 < -Real.log ρ := by linarith [Real.log_neg hρ0 hρ1]
  have hL' : (0:ℝ) < L := Nat.cast_pos.mpr hL0
  refine ⟨-Real.log ρ / L, div_pos hlog hL', ?_⟩
  intro k M hM t ht0 ht h0 h1 F H hF hH MF MH hMF hMH
  refine (one_box_gap_explicit (haarSU n) (wilson_cont n β) (wilson_class n β) (wilson_inv n β)
    hL hL0 hρ0 hρ1 (le_max_left _ _) hM ht0 ht h0 h1 hF hH hMF hMH).trans (le_of_eq ?_)
  rw [Real.rpow_def_of_pos hρ0]
  congr 2
  ring

/-- **Three-phase color with numbers.**  If one box leaks at most 1 per cent, then in every box of side
`2^(k+1) L` the ceiling on every signal between two time slices halves every `L` steps.  The constant in
front is `4`, so the ceiling starts to bite after `2 L` steps.  The signals are readings of the space
links of one slice each. -/
theorem SU3_gap_explicit (β : ℝ) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (hbox : boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100) {k M : ℕ} (hM : M = 2 ^ (k + 1) * L)
    {t : ℕ} (ht0 : 0 < t) (ht : 2 * t ≤ M) (h0 : 0 < M) (h1 : t < M)
    {F H : ((Fin M × Fin M × Fin M) × Fin 3 → SU 3) → ℝ} (hF : Continuous F) (hH : Continuous H)
    {MF MH : ℝ} (hMF : ∀ x, |F x| ≤ MF) (hMH : ∀ x, |H x| ≤ MH) :
    |boxMean (haarSU 3) (wilson 3 β) M M M M
          (fun U => F (slice U ⟨0, h0⟩) * H (slice U ⟨t, h1⟩))
        - boxMean (haarSU 3) (wilson 3 β) M M M M (fun U => F (slice U ⟨0, h0⟩))
          * boxMean (haarSU 3) (wilson 3 β) M M M M (fun U => H (slice U ⟨t, h1⟩))|
      ≤ 4 * MF * MH * (1 / 2 : ℝ) ^ ((t : ℝ) / L) :=
  one_box_gap_explicit (haarSU 3) (wilson_cont 3 β) (wilson_class 3 β) (wilson_inv 3 β) hL hL0
    (by norm_num) (by norm_num) (by linarith) hM ht0 ht h0 h1 hF hH hMF hMH

end Confine
