import Mathlib

/-!
# Kernels on a compact space with a finite measure

Elementary facts about continuous integral kernels.  No spectral theory is used:
everything rests on the Cauchy-Schwarz inequality for integrals.
-/

open MeasureTheory Finset

namespace Confine

section Basic

variable {Y : Type*} [TopologicalSpace Y] [CompactSpace Y] [MeasurableSpace Y]
  [OpensMeasurableSpace Y]

/-- A continuous function on a compact space is integrable for a finite measure. -/
lemma integrable_of_cont {μ : Measure Y} [IsFiniteMeasure μ] {f : Y → ℝ} (hf : Continuous f) :
    Integrable f μ :=
  hf.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace f)

/-- Cauchy-Schwarz for continuous functions on a compact space. -/
lemma sq_integral_mul_le {μ : Measure Y} [IsFiniteMeasure μ] {f g : Y → ℝ}
    (hf : Continuous f) (hg : Continuous g) :
    (∫ x, f x * g x ∂μ) ^ 2 ≤ (∫ x, f x ^ 2 ∂μ) * ∫ x, g x ^ 2 ∂μ := by
  have key : ∀ t : ℝ, 0 ≤ (∫ x, f x ^ 2 ∂μ) * (t * t) + (2 * ∫ x, f x * g x ∂μ) * t
      + ∫ x, g x ^ 2 ∂μ := by
    intro t
    have h0 : 0 ≤ ∫ x, (t * f x + g x) ^ 2 ∂μ := integral_nonneg fun x => sq_nonneg _
    have h1 : ∫ x, (t * f x + g x) ^ 2 ∂μ
        = ∫ x, ((t * t) * f x ^ 2 + (2 * t) * (f x * g x)) + g x ^ 2 ∂μ := by
      congr 1; ext x; ring
    rw [h1, integral_add, integral_add, integral_const_mul, integral_const_mul] at h0
    · linarith
    all_goals apply integrable_of_cont; fun_prop
  have := discrim_le_zero key
  unfold discrim at this
  nlinarith

end Basic

section Comp

set_option linter.unusedSectionVars false

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [T2Space X]
  [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]

/-- joint continuity of a kernel -/
def KCont (A : X → X → ℝ) : Prop := Continuous fun p : X × X => A p.1 p.2

lemma KCont.comp₂ {A : X → X → ℝ} (hA : KCont A) {Z : Type*} [TopologicalSpace Z] {f g : Z → X}
    (hf : Continuous f) (hg : Continuous g) : Continuous fun z => A (f z) (g z) :=
  Continuous.comp (g := fun p : X × X => A p.1 p.2) hA (hf.prodMk hg)

/-- composition of kernels -/
noncomputable def comp (μ : Measure X) (A B : X → X → ℝ) : X → X → ℝ :=
  fun x y => ∫ z, A x z * B z y ∂μ

/-- square of the Hilbert-Schmidt norm -/
noncomputable def hs (μ : Measure X) (A : X → X → ℝ) : ℝ := ∫ x, ∫ y, A x y ^ 2 ∂μ ∂μ

variable {μ : Measure X} [IsFiniteMeasure μ]

/-- An integral depending on a parameter is continuous in the parameter. -/
lemma cont_integral {Z : Type*} [TopologicalSpace Z] [FirstCountableTopology Z]
    [LocallyCompactSpace Z] {F : Z → X → ℝ} (hF : Continuous fun p : Z × X => F p.1 p.2) :
    Continuous fun z => ∫ x, F z x ∂μ := by
  have := continuous_parametric_integral_of_continuous (μ := μ) (f := F) hF
    (isCompact_univ (X := X))
  simpa using this

lemma KCont.comp {A B : X → X → ℝ} (hA : KCont A) (hB : KCont B) :
    KCont (comp μ A B) := by
  unfold KCont Confine.comp
  apply cont_integral (F := fun (p : X × X) z => A p.1 z * B z p.2)
  exact (hA.comp₂ (by fun_prop) (by fun_prop)).mul (hB.comp₂ (by fun_prop) (by fun_prop))

/-- the Hilbert-Schmidt norm is submultiplicative -/
lemma hs_comp_le {A B : X → X → ℝ} (hA : KCont A) (hB : KCont B) :
    hs μ (comp μ A B) ≤ hs μ A * hs μ B := by
  have hA2 : Continuous fun x => ∫ z, A x z ^ 2 ∂μ :=
    cont_integral (F := fun x z => A x z ^ 2) (Continuous.pow hA 2)
  have hB2 : Continuous fun y => ∫ z, B z y ^ 2 ∂μ :=
    cont_integral (F := fun y z => B z y ^ 2) ((hB.comp₂ (by fun_prop) (by fun_prop)).pow 2)
  have hC := hA.comp (μ := μ) hB
  have swap : ∫ y, ∫ z, B z y ^ 2 ∂μ ∂μ = hs μ B := by
    unfold hs
    rw [integral_integral_swap]
    exact integrable_of_cont ((hB.comp₂ (by fun_prop) (by fun_prop)).pow 2)
  have h1 : ∀ x, ∫ y, comp μ A B x y ^ 2 ∂μ ≤ (∫ z, A x z ^ 2 ∂μ) * hs μ B := by
    intro x
    rw [← swap, ← integral_const_mul]
    apply integral_mono
    · exact integrable_of_cont ((hC.comp₂ (by fun_prop) (by fun_prop)).pow 2)
    · exact integrable_of_cont (by fun_prop)
    · intro y
      exact sq_integral_mul_le (hA.comp₂ (by fun_prop) (by fun_prop))
        (hB.comp₂ (by fun_prop) (by fun_prop))
  have : hs μ A * hs μ B = ∫ x, (∫ z, A x z ^ 2 ∂μ) * hs μ B ∂μ := by
    rw [integral_mul_const]; rfl
  rw [this]
  apply integral_mono
  · exact integrable_of_cont (cont_integral (F := fun x y => comp μ A B x y ^ 2)
      (Continuous.pow hC 2))
  · exact integrable_of_cont (by fun_prop)
  · exact h1

lemma comp_assoc {A B C : X → X → ℝ} (hA : KCont A) (hB : KCont B) (hC : KCont C) :
    comp μ (comp μ A B) C = comp μ A (comp μ B C) := by
  ext x y
  unfold comp
  simp_rw [← integral_mul_const, ← integral_const_mul]
  rw [integral_integral_swap]
  · simp_rw [mul_assoc]
  · refine integrable_of_cont ?_
    have h1 : Continuous fun p : X × X => A x p.2 := hA.comp₂ (by fun_prop) (by fun_prop)
    have h2 : Continuous fun p : X × X => B p.2 p.1 := hB.comp₂ (by fun_prop) (by fun_prop)
    have h3 : Continuous fun p : X × X => C p.1 y := hC.comp₂ (by fun_prop) (by fun_prop)
    exact (h1.mul h2).mul h3

/-- `pw μ T n` is the kernel of the `(n+1)`-st power of `T` -/
noncomputable def pw (μ : Measure X) (T : X → X → ℝ) : ℕ → X → X → ℝ
  | 0 => T
  | (n + 1) => comp μ T (pw μ T n)

lemma pw_cont {T : X → X → ℝ} (hT : KCont T) : ∀ n, KCont (pw μ T n)
  | 0 => hT
  | (n + 1) => hT.comp (pw_cont hT n)

lemma pw_add {T : X → X → ℝ} (hT : KCont T) (m n : ℕ) :
    comp μ (pw μ T m) (pw μ T n) = pw μ T (m + n + 1) := by
  induction m with
  | zero => simp [pw]
  | succ m ih =>
    rw [show m + 1 + n + 1 = (m + n + 1) + 1 by ring]
    change comp μ (comp μ T (pw μ T m)) (pw μ T n) = comp μ T (pw μ T (m + n + 1))
    rw [comp_assoc hT (pw_cont hT m) (pw_cont hT n), ih]

lemma comp_swap {A B : X → X → ℝ} (hA : ∀ x y, A x y = A y x) (hB : ∀ x y, B x y = B y x)
    (x y : X) : comp μ A B x y = comp μ B A y x := by
  unfold comp
  congr 1; ext z
  rw [hA x z, hB z y, mul_comm]

lemma pw_symm {T : X → X → ℝ} (hT : KCont T) (hs : ∀ x y, T x y = T y x) (n : ℕ) :
    ∀ x y, pw μ T n x y = pw μ T n y x := by
  induction n with
  | zero => exact hs
  | succ n ih =>
    intro x y
    have h1 : pw μ T (n + 1) x y = comp μ T (pw μ T n) x y := rfl
    have h2 : pw μ T (n + 1) y x = comp μ (pw μ T n) T y x := by
      have := pw_add (μ := μ) hT n 0
      simp only [pw] at this
      rw [this]; rfl
    rw [h1, h2, comp_swap hs ih]

/-- A measure preserving map that leaves `T` unchanged leaves its powers unchanged. -/
lemma pw_equiv {T : X → X → ℝ} (hT : KCont T) {c : X → X} (hc : MeasurePreserving c μ μ)
    (h : ∀ x y, T (c x) (c y) = T x y) (n : ℕ) :
    ∀ x y, pw μ T n (c x) (c y) = pw μ T n x y := by
  induction n with
  | zero => exact h
  | succ n ih =>
    intro x y
    simp only [pw, comp]
    have hF : Continuous fun z => T (c x) z * pw μ T n z (c y) :=
      (hT.comp₂ (by fun_prop) (by fun_prop)).mul
        ((pw_cont hT n).comp₂ (by fun_prop) (by fun_prop))
    have := integral_map (μ := μ) (φ := c) hc.measurable.aemeasurable
      (f := fun z => T (c x) z * pw μ T n z (c y)) hF.aestronglyMeasurable
    rw [hc.map_eq] at this
    rw [this]
    congr 1; ext z
    rw [h, ih]

/-- A cyclic symmetry of order `N` acting on the configurations of one slice, by continuous
measure preserving maps.  In the application this is the "three-phase shift". -/
structure CycAct (N : ℕ) (μ : Measure X) where
  /-- the action -/
  r : ZMod N → X → X
  cont : ∀ k, Continuous (r k)
  mp : ∀ k, MeasurePreserving (r k) μ μ
  zero : ∀ x, r 0 x = x
  add : ∀ k l x, r (k + l) x = r k (r l x)

variable {N : ℕ} [NeZero N]

/-- The kernel `S` followed by the weighted sum `∑ a k • (shift by k)`. -/
noncomputable def sec (ρ : CycAct N μ) (S : X → X → ℝ) (a : ZMod N → ℝ) : X → X → ℝ :=
  fun x y => ∑ k, a k * S x (ρ.r k y)

/-- the trace of `S` with the shift by `k` inserted -/
noncomputable def twTr (ρ : CycAct N μ) (S : X → X → ℝ) (k : ZMod N) : ℝ :=
  ∫ x, S x (ρ.r k x) ∂μ

/-- `S` commutes with the shifts -/
def Inv (ρ : CycAct N μ) (S : X → X → ℝ) : Prop := ∀ k x y, S (ρ.r k x) (ρ.r k y) = S x y

lemma sec_cont (ρ : CycAct N μ) {S : X → X → ℝ} (hS : KCont S) (a : ZMod N → ℝ) :
    KCont (sec ρ S a) := by
  unfold KCont sec
  refine continuous_finsetSum _ fun k _ => ?_
  exact continuous_const.mul (hS.comp₂ (by fun_prop) ((ρ.cont k).comp continuous_snd))

lemma sec_symm (ρ : CycAct N μ) {S : X → X → ℝ} (hs : ∀ x y, S x y = S y x) (hi : Inv ρ S)
    {a : ZMod N → ℝ} (ha : ∀ k, a (-k) = a k) (x y : X) : sec ρ S a x y = sec ρ S a y x := by
  unfold sec
  rw [← Equiv.sum_comp (Equiv.neg (ZMod N)) (fun k => a k * S x (ρ.r k y))]
  refine Finset.sum_congr rfl fun k _ => ?_
  simp only [Equiv.neg_apply, ha]
  rw [← hi k x, ← ρ.add, add_neg_cancel, ρ.zero, hs]

lemma integral_shift (ρ : CycAct N μ) (k : ZMod N) {f : X → ℝ} (hf : Continuous f) :
    ∫ z, f (ρ.r k z) ∂μ = ∫ z, f z ∂μ := by
  have := integral_map (μ := μ) (φ := ρ.r k) (ρ.mp k).measurable.aemeasurable
      (f := f) hf.aestronglyMeasurable
  rw [(ρ.mp k).map_eq] at this
  exact this.symm

lemma comp_sec (ρ : CycAct N μ) {S : X → X → ℝ} (hS : KCont S) (hi : Inv ρ S)
    {a : ZMod N → ℝ} (ha : ∀ j, ∑ k, a k * a (j - k) = a j) :
    comp μ (sec ρ S a) (sec ρ S a) = sec ρ (comp μ S S) a := by
  ext x y
  have hc1 : ∀ k, Continuous fun z => S x (ρ.r k z) := fun k =>
    hS.comp₂ (by fun_prop) (ρ.cont k)
  have hc2 : ∀ w, Continuous fun z => S z w := fun w => hS.comp₂ (by fun_prop) (by fun_prop)
  have h1 : ∀ k l, ∫ z, S x (ρ.r k z) * S z (ρ.r l y) ∂μ = comp μ S S x (ρ.r (k + l) y) := by
    intro k l
    have hF : Continuous fun z => S x z * S z (ρ.r (k + l) y) :=
      (hS.comp₂ (by fun_prop) (by fun_prop)).mul (hc2 _)
    have := integral_shift ρ k hF
    unfold comp
    rw [← this]
    congr 1; ext z
    rw [ρ.add, hi]
  have h2 : comp μ (sec ρ S a) (sec ρ S a) x y
      = ∑ k, ∑ l, a k * a l * comp μ S S x (ρ.r (k + l) y) := by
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
  have h3 : ∀ k, ∑ l, a k * a l * comp μ S S x (ρ.r (k + l) y)
      = ∑ j, a k * a (j - k) * comp μ S S x (ρ.r j y) := by
    intro k
    rw [← Equiv.sum_comp (Equiv.addLeft k)
      (fun j => a k * a (j - k) * comp μ S S x (ρ.r j y))]
    refine Finset.sum_congr rfl fun l _ => ?_
    simp
  simp_rw [h3]
  rw [Finset.sum_comm]
  unfold sec
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [← Finset.sum_mul, ha]

lemma hs_sec (ρ : CycAct N μ) {S : X → X → ℝ} (hS : KCont S) (hs' : ∀ x y, S x y = S y x)
    (hi : Inv ρ S) {a : ZMod N → ℝ} (ha : ∀ j, ∑ k, a k * a (j - k) = a j)
    (hae : ∀ k, a (-k) = a k) :
    hs μ (sec ρ S a) = ∑ k, a k * twTr ρ (comp μ S S) k := by
  have h1 : ∀ x, ∫ y, sec ρ S a x y ^ 2 ∂μ = comp μ (sec ρ S a) (sec ρ S a) x x := by
    intro x
    unfold comp
    congr 1; ext y
    rw [sec_symm ρ hs' hi hae y x, sq]
  unfold hs
  simp_rw [h1, comp_sec ρ hS hi ha]
  unfold sec twTr
  rw [integral_finsetSum]
  · simp_rw [integral_const_mul]
  · intro k _
    exact integrable_of_cont (continuous_const.mul
      ((hS.comp hS).comp₂ (by fun_prop) (ρ.cont k)))

/-- **Doubling lemma.**  For an idempotent even weight `a` (a projection on a set of phase
sequences) the weighted trace of `R = S²` is nonnegative, and doubling the extent at least squares
its smallness: `tr_a (R²) ≤ (tr_a R)²`. -/
theorem sector_doubling (ρ : CycAct N μ) {S : X → X → ℝ} (hS : KCont S)
    (hs' : ∀ x y, S x y = S y x) (hi : Inv ρ S) {a : ZMod N → ℝ}
    (ha : ∀ j, ∑ k, a k * a (j - k) = a j) (hae : ∀ k, a (-k) = a k) :
    0 ≤ ∑ k, a k * twTr ρ (comp μ S S) k ∧
    ∑ k, a k * twTr ρ (comp μ (comp μ S S) (comp μ S S)) k
      ≤ (∑ k, a k * twTr ρ (comp μ S S) k) ^ 2 := by
  have hR : KCont (comp μ S S) := hS.comp hS
  have hRs : ∀ x y, comp μ S S x y = comp μ S S y x := comp_swap hs' hs'
  have hRi : Inv ρ (comp μ S S) := by
    intro k x y
    unfold comp
    have hF : Continuous fun z => S (ρ.r k x) z * S z (ρ.r k y) :=
      (hS.comp₂ (by fun_prop) (by fun_prop)).mul (hS.comp₂ (by fun_prop) (by fun_prop))
    rw [← integral_shift ρ k hF]
    congr 1; ext z
    rw [hi, hi]
  constructor
  · rw [← hs_sec ρ hS hs' hi ha hae]
    exact integral_nonneg fun x => integral_nonneg fun y => sq_nonneg _
  · rw [← hs_sec ρ hR hRs hRi ha hae, ← hs_sec ρ hS hs' hi ha hae, ← comp_sec ρ hS hi ha, sq]
    exact hs_comp_le (sec_cont ρ hS a) (sec_cont ρ hS a)

lemma pw_inv (ρ : CycAct N μ) {T : X → X → ℝ} (hT : KCont T) (hi : Inv ρ T) (n : ℕ) :
    Inv ρ (pw μ T n) := fun k => pw_equiv hT (ρ.mp k) (hi k) n

/-- Doubling lemma for the powers of a symmetric kernel.  `pw μ T n` is `T^(n+1)`, so the two
traces below belong to the extents `2(m+1)` and `4(m+1)`. -/
theorem sector_doubling_pw (ρ : CycAct N μ) {T : X → X → ℝ} (hT : KCont T)
    (hs' : ∀ x y, T x y = T y x) (hi : Inv ρ T) {a : ZMod N → ℝ}
    (ha : ∀ j, ∑ k, a k * a (j - k) = a j) (hae : ∀ k, a (-k) = a k) (m : ℕ) :
    0 ≤ ∑ k, a k * twTr ρ (pw μ T (2 * m + 1)) k ∧
    ∑ k, a k * twTr ρ (pw μ T (4 * m + 3)) k
      ≤ (∑ k, a k * twTr ρ (pw μ T (2 * m + 1)) k) ^ 2 := by
  have h := sector_doubling ρ (pw_cont (μ := μ) hT m) (pw_symm hT hs' m) (pw_inv ρ hT hi m) ha hae
  rw [pw_add hT, show m + m + 1 = 2 * m + 1 by ring, pw_add hT,
    show 2 * m + 1 + (2 * m + 1) + 1 = 4 * m + 3 by ring] at h
  exact h

/-- A shift can only lower the trace of an even power. -/
theorem twTr_le (ρ : CycAct N μ) {T : X → X → ℝ} (hT : KCont T)
    (hs' : ∀ x y, T x y = T y x) (hi : Inv ρ T) (m : ℕ) (k : ZMod N) :
    twTr ρ (pw μ T (2 * m + 1)) k ≤ twTr ρ (pw μ T (2 * m + 1)) 0 := by
  set S := pw μ T m with hS
  have hSc : KCont S := pw_cont hT m
  have hSs : ∀ x y, S x y = S y x := pw_symm hT hs' m
  have hSi : Inv ρ S := pw_inv ρ hT hi m
  have hR : pw μ T (2 * m + 1) = comp μ S S := by
    rw [hS, pw_add hT]; congr 1; ring
  rw [hR]
  have hRc : KCont (comp μ S S) := hSc.comp hSc
  have hRs : ∀ x y, comp μ S S x y = comp μ S S y x := comp_swap hSs hSs
  -- the square `∬ (S(x,y) - S(x, r_k y))² ≥ 0`
  have hc1 : ∀ x, Continuous fun y => S x y := fun x => hSc.comp₂ (by fun_prop) (by fun_prop)
  have hc2 : ∀ x, Continuous fun y => S x (ρ.r k y) := fun x => hSc.comp₂ (by fun_prop) (ρ.cont k)
  have h0 : ∀ x, ∫ y, (S x y - S x (ρ.r k y)) ^ 2 ∂μ
      = 2 * comp μ S S x x - 2 * ∫ y, S x y * S x (ρ.r k y) ∂μ := by
    intro x
    have e1 : ∫ y, (S x y - S x (ρ.r k y)) ^ 2 ∂μ
        = ∫ y, (S x y ^ 2 - 2 * (S x y * S x (ρ.r k y))) + S x (ρ.r k y) ^ 2 ∂μ := by
      congr 1; ext y; ring
    have hq1 : Integrable (fun y => S x y ^ 2) μ := integrable_of_cont ((hc1 x).pow 2)
    have hq2 : Integrable (fun y => 2 * (S x y * S x (ρ.r k y))) μ :=
      integrable_of_cont (continuous_const.mul ((hc1 x).mul (hc2 x)))
    have hq3 : Integrable (fun y => S x (ρ.r k y) ^ 2) μ := integrable_of_cont ((hc2 x).pow 2)
    have hq12 : Integrable (fun y => S x y ^ 2 - 2 * (S x y * S x (ρ.r k y))) μ := hq1.sub hq2
    rw [e1, integral_add hq12 hq3, integral_sub hq1 hq2, integral_const_mul]
    have e2 : ∫ y, S x (ρ.r k y) ^ 2 ∂μ = ∫ y, S x y ^ 2 ∂μ :=
      integral_shift ρ k ((hc1 x).pow 2)
    have e3 : ∫ y, S x y ^ 2 ∂μ = comp μ S S x x := by
      unfold comp; congr 1; ext y; rw [hSs y x, sq]
    rw [e2, e3]; ring
  have hcont : Continuous fun x => ∫ y, S x y * S x (ρ.r k y) ∂μ :=
    cont_integral (F := fun x y => S x y * S x (ρ.r k y))
      ((hSc.comp₂ (by fun_prop) (by fun_prop)).mul
        (hSc.comp₂ (by fun_prop) ((ρ.cont k).comp continuous_snd)))
  have h1 : 0 ≤ ∫ x, ∫ y, (S x y - S x (ρ.r k y)) ^ 2 ∂μ ∂μ :=
    integral_nonneg fun x => integral_nonneg fun y => sq_nonneg _
  simp_rw [h0] at h1
  have hd : Integrable (fun x => 2 * comp μ S S x x) μ :=
    integrable_of_cont (continuous_const.mul (hRc.comp₂ (by fun_prop) (by fun_prop)))
  have hd' : Integrable (fun x => 2 * ∫ y, S x y * S x (ρ.r k y) ∂μ) μ :=
    integrable_of_cont (continuous_const.mul hcont)
  rw [integral_sub hd hd', integral_const_mul, integral_const_mul] at h1
  have h2 : ∫ x, ∫ y, S x y * S x (ρ.r k y) ∂μ ∂μ = twTr ρ (comp μ S S) k := by
    rw [integral_integral_swap]
    · unfold twTr
      congr 1; ext y
      rw [hRs]
      unfold comp
      congr 1; ext x
      rw [hSs x (ρ.r k y)]; ring
    · exact integrable_of_cont ((hSc.comp₂ (by fun_prop) (by fun_prop)).mul
        (hSc.comp₂ (by fun_prop) ((ρ.cont k).comp continuous_snd)))
  have h3 : twTr ρ (comp μ S S) 0 = ∫ x, comp μ S S x x ∂μ := by
    unfold twTr; simp_rw [ρ.zero]
  rw [h2] at h1
  rw [h3]; linarith

end Comp

section Purity

set_option linter.unusedSectionVars false

lemma sum_zmod2 (f : ZMod 2 → ℝ) : ∑ k, f k = f 0 + f 1 := by
  exact Fin.sum_univ_two f

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [T2Space X]
  [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
  {μ : Measure X} [IsFiniteMeasure μ]

/-- two independent copies of a kernel -/
def two (T : X → X → ℝ) : X × X → X × X → ℝ := fun p q => T p.1 q.1 * T p.2 q.2

lemma two_cont {T : X → X → ℝ} (hT : KCont T) : KCont (two T) :=
  (hT.comp₂ (by fun_prop) (by fun_prop)).mul (hT.comp₂ (by fun_prop) (by fun_prop))

lemma pw_two {T : X → X → ℝ} (n : ℕ) :
    pw (μ.prod μ) (two T) n = two (pw μ T n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    ext p q
    change comp (μ.prod μ) (two T) (pw (μ.prod μ) (two T) n) p q
      = comp μ T (pw μ T n) p.1 q.1 * comp μ T (pw μ T n) p.2 q.2
    rw [ih]
    unfold comp two
    rw [← integral_prod_mul]
    congr 1; ext z; ring

/-- exchanging the two copies, as a cyclic symmetry of order two -/
def swapAct (μ : Measure X) [IsFiniteMeasure μ] : CycAct 2 (μ.prod μ) where
  r := fun k p => if k = 0 then p else p.swap
  cont := by
    intro k
    by_cases h : k = 0
    · simp only [h, ite_true]; exact continuous_id
    · simp only [h, ite_false]; exact continuous_swap
  mp := by
    intro k
    by_cases h : k = 0
    · simp only [h, ite_true]; exact MeasurePreserving.id _
    · simp only [h, ite_false]; exact Measure.measurePreserving_swap
  zero := by intro x; simp
  add := by
    intro k l x
    fin_cases k <;> fin_cases l <;> simp <;> rfl

/-- the weight that keeps the part of two copies which changes sign when they are exchanged
(`e = -1`), or the part which does not (`e = 1`) -/
noncomputable def swapWt (e : ℝ) : ZMod 2 → ℝ := fun k => if k = 0 then 1 / 2 else e / 2

lemma swapWt_idem {e : ℝ} (he : e ^ 2 = 1) (j : ZMod 2) :
    ∑ k, swapWt e k * swapWt e (j - k) = swapWt e j := by
  rw [sum_zmod2]
  have h01 : (0 : ZMod 2) - 1 = 1 := by decide
  have a0 : swapWt e 0 = 1 / 2 := by simp [swapWt]
  have a1 : swapWt e 1 = e / 2 := by simp [swapWt]
  fin_cases j
  · change swapWt e 0 * swapWt e (0 - 0) + swapWt e 1 * swapWt e (0 - 1) = swapWt e 0
    rw [sub_zero, h01, a0, a1]; linear_combination (1 / 4) * he
  · change swapWt e 0 * swapWt e (1 - 0) + swapWt e 1 * swapWt e (1 - 1) = swapWt e 1
    rw [sub_zero, sub_self, a0, a1]; ring

lemma swapWt_even (e : ℝ) (k : ZMod 2) : swapWt e (-k) = swapWt e k := by simp [swapWt]

lemma swap_inv (T : X → X → ℝ) : Inv (swapAct μ) (two T) := by
  intro k p q
  by_cases h : k = 0
  · simp [swapAct, h]
  · simp [swapAct, h, two, mul_comm]

lemma two_symm {T : X → X → ℝ} (hs' : ∀ x y, T x y = T y x) (p q : X × X) :
    two T p q = two T q p := by
  unfold two; rw [hs' p.1, hs' p.2]

/-- the trace over two copies, split by the exchange of the copies -/
lemma swap_tr {T : X → X → ℝ} (hT : KCont T) (e : ℝ) (n : ℕ) :
    ∑ k, swapWt e k * twTr (swapAct μ) (pw (μ.prod μ) (two T) n) k
      = ((∫ x, pw μ T n x x ∂μ) ^ 2 + e * ∫ x, pw μ T (2 * n + 1) x x ∂μ) / 2 := by
  have hc := pw_cont (μ := μ) hT n
  have t0 : twTr (swapAct μ) (pw (μ.prod μ) (two T) n) 0 = (∫ x, pw μ T n x x ∂μ) ^ 2 := by
    unfold twTr
    simp_rw [(swapAct μ).zero, pw_two]
    unfold two
    rw [integral_prod_mul (fun x => pw μ T n x x) (fun x => pw μ T n x x), sq]
  have t1 : twTr (swapAct μ) (pw (μ.prod μ) (two T) n) 1 = ∫ x, pw μ T (2 * n + 1) x x ∂μ := by
    unfold twTr
    rw [show 2 * n + 1 = n + n + 1 by ring, ← pw_add hT, pw_two]
    have : ∀ x : X × X, two (pw μ T n) x ((swapAct μ).r 1 x)
        = pw μ T n x.1 x.2 * pw μ T n x.2 x.1 := by
      intro x; simp [swapAct, two]
    simp_rw [this]
    rw [integral_prod]
    · rfl
    · exact integrable_of_cont ((hc.comp₂ (by fun_prop) (by fun_prop)).mul
        (hc.comp₂ (by fun_prop) (by fun_prop)))
  rw [sum_zmod2]
  have a0 : swapWt e 0 = 1 / 2 := by simp [swapWt]
  have a1 : swapWt e 1 = e / 2 := by simp [swapWt]
  rw [t0, t1, a0, a1]
  ring

/-- **Purity lemma.**  With `t n = tr T^n`:
`t(4(m+1))² - t(8(m+1)) ≤ ½ (t(2(m+1))² - t(4(m+1)))²`.
The left side is the weight of pairs of different states; doubling the extent squares it. -/
theorem purity {T : X → X → ℝ} (hT : KCont T) (hs' : ∀ x y, T x y = T y x) (m : ℕ) :
    (∫ x, pw μ T (4 * m + 3) x x ∂μ) ^ 2 - ∫ x, pw μ T (8 * m + 7) x x ∂μ
      ≤ ((∫ x, pw μ T (2 * m + 1) x x ∂μ) ^ 2 - ∫ x, pw μ T (4 * m + 3) x x ∂μ) ^ 2 / 2 := by
  have key := (sector_doubling_pw (swapAct μ) (two_cont hT) (two_symm hs') (swap_inv T)
    (swapWt_idem (e := -1) (by norm_num)) (swapWt_even (-1)) m).2
  rw [swap_tr hT, swap_tr hT, show 2 * (4 * m + 3) + 1 = 8 * m + 7 by ring,
    show 2 * (2 * m + 1) + 1 = 4 * m + 3 by ring] at key
  nlinarith

/-- Doubling can only lower the normalised trace: `tr T^(4(m+1)) ≤ (tr T^(2(m+1)))²`. -/
theorem tr_double_le {T : X → X → ℝ} (hT : KCont T) (hs' : ∀ x y, T x y = T y x) (m : ℕ) :
    ∫ x, pw μ T (4 * m + 3) x x ∂μ ≤ (∫ x, pw μ T (2 * m + 1) x x ∂μ) ^ 2 := by
  have hc := pw_cont (μ := μ) hT (2 * m + 1)
  have hsy := pw_symm (μ := μ) hT hs'
  have h1 : ∀ n, ∫ x, pw μ T (2 * n + 1) x x ∂μ = hs μ (pw μ T n) := by
    intro n
    rw [show 2 * n + 1 = n + n + 1 by ring, ← pw_add hT]
    unfold hs comp
    congr 1; ext x; congr 1; ext y
    rw [hsy n y x, sq]
  rw [show 4 * m + 3 = 2 * (2 * m + 1) + 1 by ring, h1 (2 * m + 1), h1 m, sq,
    show 2 * m + 1 = m + m + 1 by ring, ← pw_add hT]
  exact hs_comp_le (pw_cont hT m) (pw_cont hT m)

end Purity

end Confine
