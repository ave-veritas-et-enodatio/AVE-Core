import Confine.Strong

/-!
# Two lone phases a distance apart

A static lone phase is a line of links that runs through the whole time extent.  With two such
lines, one and its return, at a distance of half the box, the correlation is bounded by the square
root of the lone-phase share, so the energy of the pair grows at least like `σ` times the distance.
-/

open MeasureTheory Finset

namespace Confine

set_option linter.unusedSectionVars false

section Insert

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [T2Space X]
  [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
  {μ : Measure X} [IsProbabilityMeasure μ]

/-- product of a sequence of kernels -/
noncomputable def pwS (μ : Measure X) (K : ℕ → X → X → ℝ) : ℕ → X → X → ℝ
  | 0 => K 0
  | (n + 1) => comp μ (K 0) (pwS μ (fun i => K (i + 1)) n)

lemma pwS_cont {K : ℕ → X → X → ℝ} (hK : ∀ i, KCont (K i)) (n : ℕ) : KCont (pwS μ K n) := by
  induction n generalizing K with
  | zero => exact hK 0
  | succ n ih => exact (hK 0).comp (ih fun i => hK (i + 1))

/-- an open chain with a different kernel on each link -/
lemma open_chain_seq (n : ℕ) : ∀ {K : ℕ → X → X → ℝ}, (∀ i, KCont (K i)) →
    ∀ x y, pwS μ K n x y
      = ∫ z : Fin n → X, ∏ i : Fin (n + 1),
          K i ((Fin.cons x z : Fin (n + 1) → X) i) ((Fin.snoc z y : Fin (n + 1) → X) i)
        ∂(Measure.pi fun _ => μ) := by
  induction n with
  | zero =>
    intro K hK x y
    have : ∀ z : Fin 0 → X, ∏ i : Fin 1, K i ((Fin.cons x z : Fin 1 → X) i)
        ((Fin.snoc z y : Fin 1 → X) i) = K 0 x y := by
      intro z; simp [Fin.snoc]
    simp_rw [this]
    simp [pwS]
  | succ n ih =>
    intro K hK x y
    have hmp := (measurePreserving_piFinSuccAbove (fun _ : Fin (n + 1) => μ) 0).symm
    rw [← hmp.integral_comp']
    have hc : Continuous fun p : X × (Fin n → X) =>
        K 0 x p.1 * ∏ i : Fin (n + 1), K (i + 1) ((Fin.cons p.1 p.2 : Fin (n + 1) → X) i)
          ((Fin.snoc p.2 y : Fin (n + 1) → X) i) := by
      refine ((hK 0).comp₂ (by fun_prop) (by fun_prop)).mul
        (continuous_finsetProd _ fun i _ => ?_)
      refine (hK _).comp₂ ?_ ?_
      · refine Fin.cases ?_ (fun j => ?_) i
        · simpa using continuous_fst
        · simp only [Fin.cons_succ]; fun_prop
      · refine Fin.lastCases ?_ (fun j => ?_) i
        · simpa using continuous_const
        · simp only [Fin.snoc_castSucc]; fun_prop
    have e : ∀ p : X × (Fin n → X),
        ∏ i : Fin (n + 1 + 1), K i ((Fin.cons x ((MeasurableEquiv.piFinSuccAbove
            (fun _ : Fin (n + 1) => X) 0).symm p) : Fin (n + 1 + 1) → X) i)
          ((Fin.snoc ((MeasurableEquiv.piFinSuccAbove
            (fun _ : Fin (n + 1) => X) 0).symm p) y : Fin (n + 1 + 1) → X) i)
        = K 0 x p.1 * ∏ i : Fin (n + 1), K (i + 1) ((Fin.cons p.1 p.2 : Fin (n + 1) → X) i)
          ((Fin.snoc p.2 y : Fin (n + 1) → X) i) := by
      intro p
      have e1 : (MeasurableEquiv.piFinSuccAbove (fun _ : Fin (n + 1) => X) 0).symm p
          = (Fin.cons p.1 p.2 : Fin (n + 1) → X) := by
        rw [MeasurableEquiv.piFinSuccAbove_symm_apply]
        simp [Fin.insertNthEquiv]
      rw [e1, Fin.prod_univ_succ, ← Fin.cons_snoc_eq_snoc_cons]
      simp
    simp_rw [e]
    rw [integral_prod _ (integrable_of_cont hc)]
    simp only [pwS, comp]
    congr 1; ext z
    rw [integral_const_mul, ih fun i => hK (i + 1)]

/-- the chain in which `h` is evaluated at the start of link `r` -/
def ins (h : X → ℝ) (T : X → X → ℝ) (r : ℕ) (i : ℕ) : X → X → ℝ :=
  fun x y => (if i = r then h x else 1) * T x y

lemma ins_cont {h : X → ℝ} (hh : Continuous h) {T : X → X → ℝ} (hT : KCont T) (r i : ℕ) :
    KCont (ins h T r i) := by
  unfold ins KCont
  by_cases hi : i = r
  · simp only [hi, ite_true]; exact (hh.comp continuous_fst).mul hT
  · simp only [hi, ite_false, one_mul]; exact hT

lemma ins_shift (h : X → ℝ) (T : X → X → ℝ) (r : ℕ) :
    (fun i => ins h T (r + 1) (i + 1)) = ins h T r := by
  funext i; unfold ins; simp

lemma pwS_const {T : X → X → ℝ} (n : ℕ) : pwS μ (fun _ => T) n = pw μ T n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [pwS, pw]; rw [ih]

lemma pwS_ins_zero {h : X → ℝ} {T : X → X → ℝ} (n : ℕ) (x y : X) :
    pwS μ (ins h T 0) n x y = h x * pw μ T n x y := by
  have e0 : ins h T 0 0 = fun x y => h x * T x y := by funext x y; simp [ins]
  have e1 : (fun i => ins h T 0 (i + 1)) = fun _ => T := by funext i x y; simp [ins]
  cases n with
  | zero => simp only [pwS, pw, e0]
  | succ n =>
    simp only [pwS, pw, e0, e1, pwS_const, comp]
    rw [← integral_const_mul]
    congr 1; ext z; ring

lemma pwS_ins {h : X → ℝ} (hh : Continuous h) {T : X → X → ℝ} (hT : KCont T) (r m : ℕ) :
    pwS μ (ins h T (r + 1)) (r + 1 + m)
      = comp μ (pw μ T r) (fun x y => h x * pw μ T m x y) := by
  have hhm : KCont (fun x y => h x * pw μ T m x y) :=
    (hh.comp continuous_fst).mul (pw_cont hT m)
  induction r with
  | zero =>
    rw [show 0 + 1 + m = m + 1 by ring]
    have e0 : ins h T (0 + 1) 0 = T := by funext x y; simp [ins]
    simp only [pwS, e0, ins_shift, pw]
    congr 1; funext x y; exact pwS_ins_zero m x y
  | succ r ih =>
    rw [show r + 1 + 1 + m = (r + 1 + m) + 1 by ring]
    have e0 : ins h T (r + 1 + 1) 0 = T := by funext x y; simp [ins]
    simp only [pwS, e0, ins_shift]
    rw [ih, ← comp_assoc hT (pw_cont hT r) hhm]
    rfl

/-- **Two observables on a closed chain** of `r + 1 + m + 1` slices, `g` on slice `0` and `h` on
slice `r + 1`. -/
theorem closed_chain_two {T : X → X → ℝ} (hT : KCont T) {g h : X → ℝ} (hg : Continuous g)
    (hh : Continuous h) (r m : ℕ) :
    ∫ x : Fin (r + 1 + m + 1) → X, (g (x 0) * h (x ⟨r + 1, by omega⟩)) *
        ∏ i : Fin (r + 1 + m + 1),
          T (x i) ((Fin.snoc (fun j : Fin (r + 1 + m) => x j.succ) (x 0) :
            Fin (r + 1 + m + 1) → X) i)
      ∂(Measure.pi fun _ => μ)
    = ∫ x, g x * ∫ y, pw μ T r x y * (h y * pw μ T m y x) ∂μ ∂μ := by
  set n := r + 1 + m with hn
  have hK := fun i => ins_cont hh hT (r + 1) i
  -- absorb `h` into the kernel of link `r+1`
  have e : ∀ x : Fin (n + 1) → X, (g (x 0) * h (x ⟨r + 1, by omega⟩)) * ∏ i : Fin (n + 1),
        T (x i) ((Fin.snoc (fun j : Fin n => x j.succ) (x 0) : Fin (n + 1) → X) i)
      = g (x 0) * ∏ i : Fin (n + 1), ins h T (r + 1) i (x i)
        ((Fin.snoc (fun j : Fin n => x j.succ) (x 0) : Fin (n + 1) → X) i) := by
    intro x
    unfold ins
    rw [Finset.prod_mul_distrib, mul_assoc]
    congr 2
    rw [Finset.prod_eq_single (⟨r + 1, by omega⟩ : Fin (n + 1))]
    · simp
    · intro b _ hb
      have : (b : ℕ) ≠ r + 1 := fun h' => hb (Fin.ext h')
      simp [this]
    · simp
  refine (integral_congr_ae (Filter.Eventually.of_forall e)).trans ?_
  have hmp := (measurePreserving_piFinSuccAbove (fun _ : Fin (n + 1) => μ) 0).symm
  rw [← hmp.integral_comp']
  have e2 : ∀ p : X × (Fin n → X),
      (g (((MeasurableEquiv.piFinSuccAbove (fun _ : Fin (n + 1) => X) 0).symm p) 0) *
      ∏ i : Fin (n + 1), ins h T (r + 1) i (((MeasurableEquiv.piFinSuccAbove
          (fun _ : Fin (n + 1) => X) 0).symm p) i)
        ((Fin.snoc (fun j : Fin n => ((MeasurableEquiv.piFinSuccAbove
          (fun _ : Fin (n + 1) => X) 0).symm p) j.succ) (((MeasurableEquiv.piFinSuccAbove
          (fun _ : Fin (n + 1) => X) 0).symm p) 0) : Fin (n + 1) → X) i))
      = g p.1 * ∏ i : Fin (n + 1), ins h T (r + 1) i ((Fin.cons p.1 p.2 : Fin (n + 1) → X) i)
        ((Fin.snoc p.2 p.1 : Fin (n + 1) → X) i) := by
    intro p
    have e1 : (MeasurableEquiv.piFinSuccAbove (fun _ : Fin (n + 1) => X) 0).symm p
        = (Fin.cons p.1 p.2 : Fin (n + 1) → X) := by
      rw [MeasurableEquiv.piFinSuccAbove_symm_apply]
      simp [Fin.insertNthEquiv]
    rw [e1]
    simp
  simp_rw [e2]
  have hcc : Continuous fun p : X × (Fin n → X) =>
      g p.1 * ∏ i : Fin (n + 1), ins h T (r + 1) i ((Fin.cons p.1 p.2 : Fin (n + 1) → X) i)
        ((Fin.snoc p.2 p.1 : Fin (n + 1) → X) i) := by
    refine (hg.comp continuous_fst).mul (continuous_finsetProd _ fun i _ => ?_)
    refine (hK i).comp₂ ?_ ?_
    · refine Fin.cases ?_ (fun j => ?_) i
      · simpa using continuous_fst
      · simp only [Fin.cons_succ]; fun_prop
    · refine Fin.lastCases ?_ (fun j => ?_) i
      · simpa using continuous_fst
      · simp only [Fin.snoc_castSucc]; fun_prop
  rw [integral_prod _ (integrable_of_cont hcc)]
  congr 1; ext x
  have h6 : pwS μ (ins h T (r + 1)) n
      = comp μ (pw μ T r) (fun x y => h x * pw μ T m x y) := by
    rw [hn]; exact pwS_ins hh hT r m
  refine (integral_const_mul (g x) _).trans ?_
  congr 1
  refine (open_chain_seq (μ := μ) n hK x x).symm.trans ?_
  rw [h6]
  rfl

lemma hs_prod {A : X → X → ℝ} (hA : KCont A) :
    hs μ A = ∫ p : X × X, A p.1 p.2 ^ 2 ∂(μ.prod μ) := by
  have hi : Integrable (fun p : X × X => A p.1 p.2 ^ 2) (μ.prod μ) :=
    integrable_of_cont (Continuous.pow hA 2)
  rw [integral_prod _ hi]
  rfl

variable {N : ℕ} [NeZero N]

/-- **Bound for two observables half a chain apart**, one of which changes phase under the shift
(its average over the shifts vanishes).  `B` is the balanced and `Q` the lone-phase weight. -/
theorem pair_bound (ρ : CycAct N μ) {T : X → X → ℝ} (hT : KCont T)
    (hs' : ∀ x y, T x y = T y x) (hi : Inv ρ T) (r : ℕ) {g h : X → ℝ} (hg : Continuous g)
    (hh : Continuous h) {Mg Mh : ℝ} (hMg : ∀ x, |g x| ≤ Mg) (hMh : ∀ x, |h x| ≤ Mh)
    (hbal : ∀ y, ∑ k, h (ρ.r k y) = 0) {B Q : ℝ}
    (hB : B = (1 / N) * ∑ k, twTr ρ (pw μ T (2 * r + 1)) k)
    (hQ : Q = twTr ρ (pw μ T (2 * r + 1)) 0 - B) :
    |∫ x, g x * ∫ y, pw μ T r x y * (h y * pw μ T r y x) ∂μ ∂μ|
      ≤ Mg * Mh * (2 * (√B * √Q) + Q) := by
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne N)
  have hcard : ∑ _k : ZMod N, (1 : ℝ) = N := by simp
  set S := pw μ T r with hS
  have hSc : KCont S := pw_cont hT r
  have hSs : ∀ x y, S x y = S y x := pw_symm hT hs' r
  have hSi : Inv ρ S := pw_inv ρ hT hi r
  have hR : pw μ T (2 * r + 1) = comp μ S S := by rw [hS, pw_add hT]; congr 1; ring
  -- the balanced and the lone part of the kernel
  set a0 : ZMod N → ℝ := fun _ => 1 / N with ha0
  set a1 : ZMod N → ℝ := fun k => (if k = 0 then 1 else 0) - 1 / N with ha1
  have id0 : ∀ j, ∑ k, a0 k * a0 (j - k) = a0 j := by intro j; simp [ha0]; field_simp
  have id1 : ∀ j, ∑ k, a1 k * a1 (j - k) = a1 j := by
    intro j
    have e : ∀ k, a1 k * a1 (j - k) = (if k = 0 then (if j = 0 then (1:ℝ) else 0) else 0)
        - 1 / N * (if k = 0 then 1 else 0) - 1 / N * (if k = j then 1 else 0)
        + 1 / N * (1 / N) * 1 := by
      intro k
      simp only [ha1]
      by_cases h1 : k = 0
      · subst h1
        by_cases h2 : j = 0
        · subst h2; simp; ring
        · have h3 : (0 : ZMod N) ≠ j := fun h => h2 h.symm
          simp [h2, h3]; ring
      · by_cases h2 : k = j
        · subst h2; simp [h1]; ring
        · have h3 : j - k ≠ 0 := fun h => h2 (sub_eq_zero.mp h).symm
          simp [h1, h2, h3]
    simp_rw [e]
    rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_sub_distrib,
      ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum, hcard]
    simp only [Finset.sum_ite_eq', Finset.mem_univ, ite_true, ha1]
    field_simp
    ring
  have ev0 : ∀ k, a0 (-k) = a0 k := fun k => rfl
  have ev1 : ∀ k, a1 (-k) = a1 k := by intro k; simp [ha1]
  set P := sec ρ S a0 with hP
  set L := sec ρ S a1 with hL
  have hPc : KCont P := sec_cont ρ hSc a0
  have hLc : KCont L := sec_cont ρ hSc a1
  have hsP : hs μ P = B := by
    rw [hP, hs_sec ρ hSc hSs hSi id0 ev0, hB, hR, Finset.mul_sum]
  have hsL : hs μ L = Q := by
    rw [hL, hs_sec ρ hSc hSs hSi id1 ev1, hQ, hB, hR, Finset.mul_sum]
    simp only [ha1, sub_mul, ite_mul, one_mul, zero_mul]
    rw [Finset.sum_sub_distrib, Finset.sum_ite_eq' Finset.univ (0 : ZMod N)]
    simp
  have hdec : ∀ x y, S x y = P x y + L x y := by
    intro x y
    simp only [hP, hL, sec, ← Finset.sum_add_distrib, ← add_mul, ha0, ha1]
    simp [ρ.zero]
  -- `P` does not see the shift of its second argument
  have hPinv : ∀ k x y, P x (ρ.r k y) = P x y := by
    intro k x y
    simp only [hP, sec, ha0]
    rw [← Finset.mul_sum, ← Finset.mul_sum]
    congr 1
    rw [← Equiv.sum_comp (Equiv.addRight k) (fun j => S x (ρ.r j y))]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Equiv.coe_addRight, ρ.add]
  have hzero : ∀ x, ∫ y, h y * P x y ^ 2 ∂μ = 0 := by
    intro x
    have hf : Continuous fun y => h y * P x y ^ 2 :=
      hh.mul ((hPc.comp₂ (by fun_prop) (by fun_prop)).pow 2)
    have h1 : ∀ k, ∫ y, h (ρ.r k y) * P x y ^ 2 ∂μ = ∫ y, h y * P x y ^ 2 ∂μ := by
      intro k
      rw [← integral_shift ρ k hf]
      congr 1; ext y; rw [hPinv]
    have h2 : ∑ k, ∫ y, h (ρ.r k y) * P x y ^ 2 ∂μ = 0 := by
      rw [← integral_finsetSum]
      · simp_rw [← Finset.sum_mul, hbal, zero_mul]; simp
      · intro k _
        exact integrable_of_cont ((hh.comp (ρ.cont k)).mul
          ((hPc.comp₂ (by fun_prop) (by fun_prop)).pow 2))
    simp_rw [h1] at h2
    rw [Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul] at h2
    exact (mul_eq_zero.mp h2).resolve_left hN0
  -- only terms with at least one lone factor are left
  have hinner : ∀ x, ∫ y, S x y * (h y * S y x) ∂μ
      = ∫ y, h y * (2 * (P x y * L x y) + L x y ^ 2) ∂μ := by
    intro x
    have cP : Continuous fun y => P x y := hPc.comp₂ (by fun_prop) (by fun_prop)
    have cL : Continuous fun y => L x y := hLc.comp₂ (by fun_prop) (by fun_prop)
    have e1 : ∀ y, S x y * (h y * S y x)
        = h y * P x y ^ 2 + h y * (2 * (P x y * L x y) + L x y ^ 2) := by
      intro y; rw [hSs y x, hdec]; ring
    simp_rw [e1]
    rw [integral_add, hzero, zero_add]
    · exact integrable_of_cont (by fun_prop)
    · exact integrable_of_cont (by fun_prop)
  simp_rw [hinner]
  have cP2 : Continuous fun p : X × X => P p.1 p.2 := hPc
  have cL2 : Continuous fun p : X × X => L p.1 p.2 := hLc
  have hprod : ∫ x, g x * ∫ y, h y * (2 * (P x y * L x y) + L x y ^ 2) ∂μ ∂μ
      = ∫ p : X × X, (g p.1 * h p.2) * (2 * (P p.1 p.2 * L p.1 p.2) + L p.1 p.2 ^ 2)
        ∂(μ.prod μ) := by
    rw [integral_prod]
    · congr 1; ext x
      rw [← integral_const_mul]
      congr 1; ext y; ring
    · exact integrable_of_cont (by fun_prop)
  rw [hprod]
  have hMg0 : 0 ≤ Mg := by
    by_contra hneg
    push Not at hneg
    have hempty : IsEmpty X := ⟨fun x => absurd ((abs_nonneg _).trans (hMg x)) (not_le.mpr hneg)⟩
    have : μ Set.univ = 0 := by rw [Set.univ_eq_empty_iff.mpr hempty]; simp
    simp at this
  have hMh0 : 0 ≤ Mh := by
    by_contra hneg
    push Not at hneg
    have hempty : IsEmpty X := ⟨fun x => absurd ((abs_nonneg _).trans (hMh x)) (not_le.mpr hneg)⟩
    have : μ Set.univ = 0 := by rw [Set.univ_eq_empty_iff.mpr hempty]; simp
    simp at this
  have hCS : ∫ p : X × X, |P p.1 p.2| * |L p.1 p.2| ∂(μ.prod μ) ≤ √B * √Q := by
    have h1 := sq_integral_mul_le (μ := μ.prod μ) (f := fun p : X × X => |P p.1 p.2|)
      (g := fun p : X × X => |L p.1 p.2|) (by fun_prop) (by fun_prop)
    simp_rw [sq_abs] at h1
    rw [← hs_prod hPc, ← hs_prod hLc, hsP, hsL] at h1
    have hB0 : 0 ≤ B := by
      rw [← hsP]; exact integral_nonneg fun x => integral_nonneg fun y => sq_nonneg _
    rw [← Real.sqrt_mul hB0]
    exact Real.le_sqrt_of_sq_le h1
  calc |∫ p : X × X, (g p.1 * h p.2) * (2 * (P p.1 p.2 * L p.1 p.2) + L p.1 p.2 ^ 2)
        ∂(μ.prod μ)|
      ≤ ∫ p : X × X, |(g p.1 * h p.2) * (2 * (P p.1 p.2 * L p.1 p.2) + L p.1 p.2 ^ 2)|
        ∂(μ.prod μ) := abs_integral_le_integral_abs
    _ ≤ ∫ p : X × X, (Mg * Mh) * (2 * (|P p.1 p.2| * |L p.1 p.2|) + L p.1 p.2 ^ 2)
        ∂(μ.prod μ) := by
        apply integral_mono (integrable_of_cont (by fun_prop)) (integrable_of_cont (by fun_prop))
        intro p
        change |(g p.1 * h p.2) * (2 * (P p.1 p.2 * L p.1 p.2) + L p.1 p.2 ^ 2)|
          ≤ (Mg * Mh) * (2 * (|P p.1 p.2| * |L p.1 p.2|) + L p.1 p.2 ^ 2)
        rw [abs_mul, abs_mul]
        apply mul_le_mul
        · exact mul_le_mul (hMg _) (hMh _) (abs_nonneg _) hMg0
        · refine (abs_add_le _ _).trans ?_
          rw [abs_mul, abs_mul, abs_two, abs_of_nonneg (sq_nonneg (L p.1 p.2))]
        · exact abs_nonneg _
        · exact mul_nonneg hMg0 hMh0
    _ = (Mg * Mh) * (2 * ∫ p : X × X, |P p.1 p.2| * |L p.1 p.2| ∂(μ.prod μ) + Q) := by
        rw [integral_const_mul, integral_add, integral_const_mul, ← hs_prod hLc, hsL]
        · exact integrable_of_cont (by fun_prop)
        · exact integrable_of_cont (by fun_prop)
    _ ≤ Mg * Mh * (2 * (√B * √Q) + Q) := by
        apply mul_le_mul_of_nonneg_left _ (mul_nonneg hMg0 hMh0)
        linarith

end Insert

/-! ### Lines of links in the box -/

section LineProducts

variable {G : Type*} [Group G]

lemma ofFn_prod_cont [TopologicalSpace G] [IsTopologicalGroup G] {Z : Type*} [TopologicalSpace Z] :
    ∀ (b : ℕ) (f : Z → Fin b → G), (∀ i, Continuous fun z => f z i) →
      Continuous fun z => (List.ofFn (f z)).prod := by
  intro b
  induction b with
  | zero => intro f _; simp only [List.ofFn_zero, List.prod_nil]; exact continuous_const
  | succ b ih =>
    intro f hf
    simp only [List.ofFn_succ, List.prod_cons]
    exact (hf 0).mul (ih (fun z i => f z i.succ) fun i => hf i.succ)

/-- a central factor on the last link multiplies the whole line -/
lemma ofFn_prod_last (b : ℕ) (f : Fin (b + 1) → G) {ζ : G} (hζ : ∀ g, ζ * g = g * ζ) :
    (List.ofFn fun i : Fin (b + 1) => (if i.val + 1 = b + 1 then ζ else 1) * f i).prod
      = ζ * (List.ofFn f).prod := by
  rw [List.ofFn_succ', List.ofFn_succ', List.prod_concat, List.prod_concat]
  have h1 : ∀ i : Fin b, (if (Fin.castSucc i).val + 1 = b + 1 then ζ else 1) = 1 := by
    intro i
    have : (Fin.castSucc i).val + 1 ≠ b + 1 := by
      have := i.2; simp only [Fin.val_castSucc]; omega
    simp only [this, ite_false]
  have h2 : (if (Fin.last b).val + 1 = b + 1 then ζ else 1) = ζ := by simp
  simp_rw [h1, one_mul]
  rw [h2, ← mul_assoc, ← hζ, mul_assoc]

/-- The static lone phase at the place `(y, w)` of slice `t`: the ordered product of the links in
direction 1 all the way round the box. -/
def line {a b c d : ℕ} (U : Site a b c d × Fin 4 → G) (t : Fin a) (y : Fin c) (w : Fin d) : G :=
  (List.ofFn fun τ : Fin b => U ((t, τ, y, w), 1)).prod

/-- the same line, read off from one slice -/
def lineS {b c d : ℕ} (x : (Fin b × Fin c × Fin d) × Fin 3 → G) (y : Fin c) (w : Fin d) : G :=
  (List.ofFn fun τ : Fin b => x ((τ, y, w), 0)).prod

lemma lineS_shift {b c d : ℕ} (hb : 0 < b) {ζ : G} (hζ : ∀ g, ζ * g = g * ζ)
    (x : (Fin b × Fin c × Fin d) × Fin 3 → G) (y : Fin c) (w : Fin d) :
    lineS (cshift (seam b c d ζ) x) y w = ζ * lineS x y w := by
  obtain ⟨b, rfl⟩ : ∃ b', b = b' + 1 := ⟨b - 1, by omega⟩
  unfold lineS cshift seam
  simp only [and_true]
  exact ofFn_prod_last b (fun τ => x ((τ, y, w), 0)) hζ

end LineProducts

section BoxPair

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  {μG : Measure G} [IsProbabilityMeasure μG]

/-- The mean of `g(line at slice t) · h(line at slice t')` in the untwisted box. -/
noncomputable def pairMean (μG : Measure G) (s : G → ℝ) (g h : G → ℝ) (a b c d : ℕ)
    (t t' : Fin a) (y y' : Fin c) (w w' : Fin d) : ℝ :=
  (∫ U : Site a b c d × Fin 4 → G, (g (line U t y w) * h (line U t' y' w')) *
      Real.exp (act (tsh a b c d) s (ttw a b c d 1) U) ∂(Measure.pi fun _ => μG))
    / torZ μG s 1 a b c d

lemma lineS_cont {b c d : ℕ} (y : Fin c) (w : Fin d) :
    Continuous fun x : (Fin b × Fin c × Fin d) × Fin 3 → G => lineS x y w := by
  unfold lineS
  exact ofFn_prod_cont b _ fun i => by fun_prop

/-- the pair in the box, written with the slices across direction 0 -/
lemma pair_slices (s : G → ℝ) (g h : G → ℝ) (n b c d : ℕ) (t t' : Fin (n + 1))
    (y y' : Fin c) (w w' : Fin d) :
    ∫ U : Site (n + 1) b c d × Fin 4 → G, (g (line U t y w) * h (line U t' y' w')) *
        Real.exp (act (tsh (n + 1) b c d) s (ttw (n + 1) b c d 1) U)
        ∂(Measure.pi fun _ => μG)
      = ∫ U : (Fin (n + 1) × (Fin b × Fin c × Fin d)) × Option (Fin 3) → G,
        (g (lineS (slicesOf n U t) y w) * h (lineS (slicesOf n U t') y' w')) *
        Real.exp (act (slSh n (sh3 b c d)) s (slTw n (fun _ _ _ => 1) (fun _ _ => 1)) U)
        ∂(Measure.pi fun _ => μG) := by
  refine obs_congr (μG := μG) (Equiv.refl _) dir0 ?_ ?_
    (fun U : (Fin (n + 1) × (Fin b × Fin c × Fin d)) × Option (Fin 3) → G =>
      g (lineS (slicesOf n U t) y w) * h (lineS (slicesOf n U t') y' w'))
  · intro μ x
    obtain ⟨t, x, y, w⟩ := x
    fin_cases μ
    · simp [tsh, slSh, dir0]
    · rfl
    · rfl
    · rfl
  · intro x μ ν
    rw [ttw_one]
    fin_cases μ <;> fin_cases ν <;> simp [dir0, slTw]

/-- the slices as a closed chain with two insertions -/
lemma pair_chain {s : G → ℝ} (hs : Continuous s) (hsi : ∀ g, s g⁻¹ = s g)
    {g h : G → ℝ} (hg : Continuous g) (hh : Continuous h) (n b c d : ℕ) (t t' : Fin (n + 1))
    (y y' : Fin c) (w w' : Fin d) :
    ∫ U : (Fin (n + 1) × (Fin b × Fin c × Fin d)) × Option (Fin 3) → G,
        (g (lineS (slicesOf n U t) y w) * h (lineS (slicesOf n U t') y' w')) *
        Real.exp (act (slSh n (sh3 b c d)) s (slTw n (fun _ _ _ => 1) (fun _ _ => 1)) U)
        ∂(Measure.pi fun _ => μG)
      = ∫ a : Fin (n + 1) → (Fin b × Fin c × Fin d) × Fin 3 → G,
        (g (lineS (a t) y w) * h (lineS (a t') y' w')) *
        ∏ i, transfer μG (sh3 b c d) s (fun _ _ _ => 1) (a i)
          ((Fin.snoc (fun j : Fin n => a j.succ) (a 0) :
            Fin (n + 1) → (Fin b × Fin c × Fin d) × Fin 3 → G) i)
        ∂(Measure.pi fun _ : Fin (n + 1) => Measure.pi fun _ => μG) := by
  have h1 : ∀ x : (Fin b × Fin c × Fin d) × Fin 3 → G,
      cshift (fun _ _ => (1 : G)) x = x := by
    intro x; ext p; simp [cshift]
  have hF : Continuous fun a : Fin (n + 1) → (Fin b × Fin c × Fin d) × Fin 3 → G =>
      g (lineS (a t) y w) * h (lineS (a t') y' w') :=
    ((hg.comp (lineS_cont y w)).comp (continuous_apply t)).mul
      ((hh.comp (lineS_cont y' w')).comp (continuous_apply t'))
  have hsl := obs_sliced (μG := μG) n (sh3 b c d) hs hsi (fun _ _ _ => 1)
    (ζ := fun _ _ => 1) (by simp) (by intro a; rw [h1]) hF
  simp only [h1] at hsl
  exact hsl

/-- the pair in the box as a trace with two insertions -/
lemma pair_trace {s : G → ℝ} (hs : Continuous s) (hsi : ∀ g, s g⁻¹ = s g)
    {g h : G → ℝ} (hg : Continuous g) (hh : Continuous h) (r m b c d : ℕ)
    (y y' : Fin c) (w w' : Fin d) :
    ∫ U : Site (r + 1 + m + 1) b c d × Fin 4 → G,
        (g (line U 0 y w) * h (line U ⟨r + 1, by omega⟩ y' w')) *
        Real.exp (act (tsh (r + 1 + m + 1) b c d) s (ttw (r + 1 + m + 1) b c d 1) U)
        ∂(Measure.pi fun _ => μG)
      = ∫ x, g (lineS x y w) * ∫ x', pw (Measure.pi fun _ => μG)
          (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) r x x' *
          (h (lineS x' y' w') * pw (Measure.pi fun _ => μG)
            (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) m x' x)
          ∂(Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
          ∂(Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG) := by
  rw [pair_slices, pair_chain hs hsi hg hh]
  exact closed_chain_two (μ := Measure.pi fun _ => μG)
    (transfer_cont (μG := μG) (sh3 b c d) hs (fun _ _ _ => 1))
    (hg.comp (lineS_cont y w)) (hh.comp (lineS_cont y' w')) r m

lemma pair_le_aux [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G}
    (hz : ∀ g, z * g = g * z) (hN : z ^ N = 1) {g h : G → ℝ} (hg : Continuous g)
    (hh : Continuous h) {Mg Mh : ℝ} (hMg : ∀ x, |g x| ≤ Mg) (hMh : ∀ x, |h x| ≤ Mh)
    (hbal : ∀ u, ∑ k : ZMod N, h (zp N z k * u) = 0) (r : ℕ) {b : ℕ} (hb : 0 < b) (c d : ℕ)
    (y y' : Fin c) (w w' : Fin d) :
    |pairMean μG s g h (r + 1 + r + 1) b c d 0 ⟨r + 1, by omega⟩ y y' w w'|
      ≤ 3 * Mg * Mh * √(loneShare μG s N z (r + 1 + r + 1) b c d) := by
  have hTc := transfer_cont (μG := μG) (sh3 b c d) hs (fun _ _ _ => (1:G))
  have hTs := transfer_symm (μG := μG) (sh3 b c d) hsc hsi (fun _ _ _ => (1:G))
  have hTi : Inv (seamAct (μG := μG) N hN b c d)
      (transfer μG (sh3 b c d) s (fun _ _ _ => (1:G))) := fun k x y =>
    transfer_cshift (sh3 b c d) _ (seam_central (zp_central N hz k) b c d)
      (eV_seam (zp_central N hz k) s b c d) x y
  have hsz : r + 1 + r + 1 = (2 * r + 1) + 1 := by ring
  have hsz2 : r + 1 + r + 1 = 2 * (r + 1) := by ring
  have hZ : 0 < torZ μG s 1 (r + 1 + r + 1) b c d := torZ_pos hs 1 _ b c d
  set Z := torZ μG s 1 (r + 1 + r + 1) b c d with hZd
  set B := balanced μG s N z (r + 1 + r + 1) b c d with hBd
  set Q := lone μG s N z (r + 1 + r + 1) b c d with hQd
  have hBQ : B + Q = Z := by rw [hBd, hQd, hZd]; unfold balanced lone; ring
  have hB0 : 0 ≤ B := by
    rw [hBd]; unfold balanced
    exact mul_nonneg (by positivity) (Finset.sum_nonneg fun k _ => (torZ_pos hs _ _ b c d).le)
  have hQ0 : 0 ≤ Q := by
    rw [hQd, hsz2]; exact (lone_doubling (μG := μG) hs hsc hsi N hz hN r b c d).1
  have hMg0 : 0 ≤ Mg := (abs_nonneg _).trans (hMg 1)
  have hMh0 : 0 ≤ Mh := (abs_nonneg _).trans (hMh 1)
  have key := pair_bound (seamAct (μG := μG) N hN b c d) hTc hTs hTi r
    (hg.comp (lineS_cont (b := b) y w)) (hh.comp (lineS_cont (b := b) y' w'))
    (fun x => hMg _) (fun x => hMh _)
    (by
      intro x
      have : ∀ k, (h ∘ fun x => lineS x y' w') ((seamAct (μG := μG) N hN b c d).r k x)
          = h (zp N z k * lineS x y' w') := by
        intro k
        show h (lineS (cshift (seam b c d (zp N z k)) x) y' w') = _
        rw [lineS_shift hb (zp_central N hz k)]
      simp_rw [this]
      exact hbal _)
    (B := B) (Q := Q)
    (by
      rw [hBd]; unfold balanced
      congr 1
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [hsz]
      exact torZ_eq_trace0 hs hsi N hz hN _ b c d k)
    (by
      rw [← torZ_eq_trace0 hs hsi N hz hN, zp_zero, ← hsz]
      linarith)
  unfold pairMean
  rw [pair_trace hs hsi hg hh, abs_div, abs_of_pos hZ, div_le_iff₀ hZ]
  refine key.trans ?_
  have h1 : √B ≤ √Z := Real.sqrt_le_sqrt (by linarith)
  have h2 : √Q ≤ √Z := Real.sqrt_le_sqrt (by linarith)
  have h3 : √(loneShare μG s N z (r + 1 + r + 1) b c d) * Z = √Z * √Q := by
    unfold loneShare
    rw [← hZd, ← hQd, Real.sqrt_div hQ0]
    have : Z = √Z * √Z := (Real.mul_self_sqrt hZ.le).symm
    have h0 : √Z ≠ 0 := (Real.sqrt_pos.mpr hZ).ne'
    rw [div_mul_eq_mul_div, div_eq_iff h0]
    nth_rewrite 1 [this]
    ring
  have h4 : 2 * (√B * √Q) + Q ≤ 3 * (√Z * √Q) := by
    have e1 : √B * √Q ≤ √Z * √Q := mul_le_mul_of_nonneg_right h1 (Real.sqrt_nonneg _)
    have e2 : Q ≤ √Z * √Q := by
      nth_rewrite 1 [← Real.mul_self_sqrt hQ0]
      exact mul_le_mul_of_nonneg_right h2 (Real.sqrt_nonneg _)
    linarith
  calc Mg * Mh * (2 * (√B * √Q) + Q) ≤ Mg * Mh * (3 * (√Z * √Q)) :=
        mul_le_mul_of_nonneg_left h4 (mul_nonneg hMg0 hMh0)
    _ = 3 * Mg * Mh * √(loneShare μG s N z (r + 1 + r + 1) b c d) * Z := by
        rw [mul_assoc (3 * Mg * Mh), h3]; ring

/-- **Two lone phases half a box apart.**  In the box of extent `2R` in direction 0 put a static
lone phase on slice `0` and another one on slice `R`, and let `h` average to zero over the phase
shifts.  Their correlation is at most `3 Mg Mh √(share of the lone phase)`. -/
theorem pair_le [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G}
    (hz : ∀ g, z * g = g * z) (hN : z ^ N = 1) {g h : G → ℝ} (hg : Continuous g)
    (hh : Continuous h) {Mg Mh : ℝ} (hMg : ∀ x, |g x| ≤ Mg) (hMh : ∀ x, |h x| ≤ Mh)
    (hbal : ∀ u, ∑ k : ZMod N, h (zp N z k * u) = 0) {R : ℕ} (hR : 0 < R) {b : ℕ} (hb : 0 < b)
    (c d : ℕ) (y y' : Fin c) (w w' : Fin d) :
    |pairMean μG s g h (2 * R) b c d ⟨0, by omega⟩ ⟨R, by omega⟩ y y' w w'|
      ≤ 3 * Mg * Mh * √(loneShare μG s N z (2 * R) b c d) := by
  obtain ⟨r, rfl⟩ : ∃ r, R = r + 1 := ⟨R - 1, by omega⟩
  have key := pair_le_aux (μG := μG) hs hsc hsi N hz hN hg hh hMg hMh hbal r hb c d y y' w w'
  have gen : ∀ (a : ℕ) (_ : a = r + 1 + r + 1) (h0 : 0 < a) (h1 : r + 1 < a),
      |pairMean μG s g h a b c d ⟨0, h0⟩ ⟨r + 1, h1⟩ y y' w w'|
        ≤ 3 * Mg * Mh * √(loneShare μG s N z a b c d) := by
    intro a ha h0 h1
    subst ha
    exact key
  exact gen _ (by ring) _ _

/-- the lone share does not care which of the two twisted directions is called time -/
lemma loneShare_swap (μG : Measure G) [IsProbabilityMeasure μG] [μG.IsMulLeftInvariant]
    [μG.IsInvInvariant] {s : G → ℝ} (N : ℕ) [NeZero N] {z : G}
    (hN : z ^ N = 1) (a b c d : ℕ) :
    loneShare μG s N z a b c d = loneShare μG s N z b a c d := by
  have h1 : ∀ k, torZ μG s (zp N z k) a b c d = torZ μG s (zp N z (-k)) b a c d := by
    intro k; rw [torZ_swap01, zp_neg N hN]
  have h2 : torZ μG s 1 a b c d = torZ μG s 1 b a c d := by
    rw [torZ_swap01, inv_one]
  unfold loneShare lone
  rw [h2]
  congr 2
  congr 1
  simp_rw [h1]
  exact Equiv.sum_comp (Equiv.neg (ZMod N)) (fun k => torZ μG s (zp N z k) b a c d)

/-- **The energy of a lone phase and its return grows with their distance.**
Under the one-box test there are a tension `σ > 0` and a length `ℓ₀` such that, for every distance
`R = 2^j ℓ₀` and every time `T = 2^i · 2R`, the correlation of a static lone phase with another one
at distance `R` (box `2R` in the direction between them, cross-section `2^(j+5) · 2R` each way) is
at most `3 Mg Mh exp(-σ R T)`.  In grid units the energy at distance `R` is therefore at least
`σ R`. -/
theorem pair_confines (μG : Measure G) [IsProbabilityMeasure μG] [μG.IsMulLeftInvariant]
    [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G}
    (hz : ∀ g, z * g = g * z) (hN : z ^ N = 1) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (hbox : boxDefect μG s L < 1 / 50) :
    ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, ∃ h0 : 0 < ℓ₀, ∀ {g h : G → ℝ}, Continuous g → Continuous h →
      ∀ {Mg Mh : ℝ}, (∀ x, |g x| ≤ Mg) → (∀ x, |h x| ≤ Mh) →
      (∀ u, ∑ k : ZMod N, h (zp N z k * u) = 0) →
      ∀ (i j : ℕ) (y y' w w' : Fin (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀)))),
        |pairMean μG s g h (2 * (2 ^ j * ℓ₀)) (2 ^ i * (2 * (2 ^ j * ℓ₀)))
            (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀))) (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀)))
            ⟨0, by positivity⟩
            ⟨2 ^ j * ℓ₀, by have : 0 < 2 ^ j * ℓ₀ := by positivity
                            omega⟩ y y' w w'|
          ≤ 3 * Mg * Mh *
            Real.exp (-(σ * ((2 ^ j * ℓ₀ : ℕ) : ℝ) * ((2 ^ i * (2 * (2 ^ j * ℓ₀)) : ℕ) : ℝ))) := by
  obtain ⟨σ, hσ, ℓ₀, h0, H⟩ := one_box_confines μG hs hsc hsi N hz hN hL hL0 hbox
  refine ⟨σ, hσ, ℓ₀, h0, ?_⟩
  intro g h hg hh Mg Mh hMg hMh hbal i j y y' w w'
  have hR : 0 < 2 ^ j * ℓ₀ := by positivity
  refine (pair_le hs hsc hsi N hz hN hg hh hMg hMh hbal hR (by positivity) _ _ y y' w w').trans ?_
  have hMg0 : 0 ≤ Mg := (abs_nonneg _).trans (hMg 1)
  have hMh0 : 0 ≤ Mh := (abs_nonneg _).trans (hMh 1)
  refine mul_le_mul_of_nonneg_left ?_ (by positivity)
  have H1 := H i (j + 1)
  have e1 : 2 ^ (j + 1) * ℓ₀ = 2 * (2 ^ j * ℓ₀) := by ring
  rw [e1, show j + 1 + 4 = j + 5 by ring, loneShare_swap μG N hN] at H1
  refine (Real.sqrt_le_sqrt H1).trans ?_
  rw [← Real.exp_half]
  refine le_of_eq ?_
  congr 1
  push_cast
  ring

end BoxPair

end Confine
