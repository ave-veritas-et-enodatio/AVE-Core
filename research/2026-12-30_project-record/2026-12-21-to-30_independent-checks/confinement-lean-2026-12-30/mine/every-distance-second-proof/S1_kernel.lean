import Confine.Main
open MeasureTheory Finset Confine

namespace S1

section K
variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [T2Space X]
  [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
  {μ : Measure X} [IsProbabilityMeasure μ]

noncomputable def trK (μ : Measure X) (A : X → X → ℝ) : ℝ := ∫ x, A x x ∂μ
def mulK (g : X → ℝ) (A : X → X → ℝ) : X → X → ℝ := fun x y => g x * A x y

/-- The two-point chain: `Tr (T^(r+1) h T^(m+1) g)`. -/
noncomputable def W (μ : Measure X) (T : X → X → ℝ) (g h : X → ℝ) (r m : ℕ) : ℝ :=
  ∫ x, g x * ∫ y, pw μ T r x y * (h y * pw μ T m y x) ∂μ ∂μ

lemma mulK_cont {g : X → ℝ} (hg : Continuous g) {A : X → X → ℝ} (hA : KCont A) :
    KCont (mulK g A) := by
  unfold KCont mulK
  exact (hg.comp continuous_fst).mul hA

lemma comp_mulK {g : X → ℝ} (A B : X → X → ℝ) :
    comp μ (mulK g A) B = mulK g (comp μ A B) := by
  funext x y
  unfold Confine.comp mulK
  rw [← integral_const_mul]
  congr 1; ext z; ring

lemma tr_cyc {A B : X → X → ℝ} (hA : KCont A) (hB : KCont B) :
    trK μ (comp μ A B) = trK μ (comp μ B A) := by
  unfold trK Confine.comp
  rw [integral_integral_swap]
  · congr 1; ext x; congr 1; ext y; ring
  · exact integrable_of_cont ((hA.comp₂ (by fun_prop) (by fun_prop)).mul
      (hB.comp₂ (by fun_prop) (by fun_prop)))

lemma W_eq (T : X → X → ℝ) (g h : X → ℝ) (r m : ℕ) :
    W μ T g h r m = trK μ (comp μ (mulK g (pw μ T r)) (mulK h (pw μ T m))) := by
  unfold W trK
  congr 1; ext x
  rw [comp_mulK]; rfl

lemma chain4 {T : X → X → ℝ} (hT : KCont T) {g h : X → ℝ} (hg : Continuous g)
    (hh : Continuous h) (p p' q q' : ℕ) :
    trK μ (comp μ (comp μ (pw μ T q) (mulK g (pw μ T p)))
        (comp μ (pw μ T p') (mulK h (pw μ T q'))))
      = W μ T g h (p + p' + 1) (q' + q + 1) := by
  have cp := pw_cont (μ := μ) hT
  have c1 := mulK_cont hg (cp p)
  have c2 := mulK_cont hh (cp q')
  have c3 : KCont (comp μ (pw μ T p') (mulK h (pw μ T q'))) := (cp p').comp c2
  rw [comp_assoc (cp q) c1 c3, tr_cyc (cp q) (c1.comp c3), ← comp_assoc c1 (cp p') c2, comp_mulK,
    pw_add hT, comp_assoc (mulK_cont hg (cp _)) c2 (cp q), comp_mulK (g := h), pw_add hT, W_eq]

lemma chain3 {T : X → X → ℝ} (hT : KCont T) {g h : X → ℝ} (hg : Continuous g)
    (hh : Continuous h) (p' q q' : ℕ) :
    trK μ (comp μ (fun x y => pw μ T q x y * g y)
        (comp μ (pw μ T p') (mulK h (pw μ T q'))))
      = W μ T g h p' (q' + q + 1) := by
  have cp := pw_cont (μ := μ) hT
  have c2 := mulK_cont hh (cp q')
  have c3 : KCont (comp μ (pw μ T p') (mulK h (pw μ T q'))) := (cp p').comp c2
  have e : comp μ (fun x y => pw μ T q x y * g y) (comp μ (pw μ T p') (mulK h (pw μ T q')))
      = comp μ (pw μ T q) (mulK g (comp μ (pw μ T p') (mulK h (pw μ T q')))) := by
    funext x y
    show ∫ z, _ ∂μ = ∫ z, _ ∂μ
    congr 1; ext z; unfold mulK; ring
  rw [e, tr_cyc (cp q) (mulK_cont hg c3), comp_mulK, comp_assoc (cp p') c2 (cp q), comp_mulK,
    pw_add hT, ← comp_mulK, W_eq]

lemma cs_tr {A B : X → X → ℝ} (hA : KCont A) (hB : KCont B) :
    trK μ (comp μ A B) ^ 2 ≤ hs μ A * hs μ (fun x y => B y x) := by
  have hB' : KCont (fun x y => B y x) := hB.comp₂ (by fun_prop) (by fun_prop)
  have cA : Continuous fun p : X × X => A p.1 p.2 := hA
  have cB : Continuous fun p : X × X => B p.2 p.1 := hB'
  have e : trK μ (comp μ A B) = ∫ p : X × X, A p.1 p.2 * B p.2 p.1 ∂(μ.prod μ) := by
    rw [integral_prod _ (integrable_of_cont (cA.mul cB))]; rfl
  rw [e, hs_prod hA, hs_prod hB']
  exact sq_integral_mul_le (μ := μ.prod μ) cA cB

lemma hs_sand {T : X → X → ℝ} (hT : KCont T) (hsy : ∀ x y, T x y = T y x) {g : X → ℝ}
    (hg : Continuous g) (p q : ℕ) :
    hs μ (comp μ (pw μ T q) (mulK g (pw μ T p))) = W μ T g g (p + p + 1) (q + q + 1) := by
  rw [← chain4 hT hg hg p p q q]
  unfold hs trK
  congr 1; ext x
  show _ = ∫ y, _ ∂μ
  congr 1; ext y
  rw [sq]; congr 1
  show ∫ z, _ ∂μ = ∫ z, _ ∂μ
  congr 1; ext z
  unfold mulK
  rw [pw_symm hT hsy q x z, pw_symm hT hsy p z y]; ring

lemma sand_swap {T : X → X → ℝ} (hT : KCont T) (hsy : ∀ x y, T x y = T y x) (h : X → ℝ)
    (p q : ℕ) : (fun x y => comp μ (pw μ T p) (mulK h (pw μ T q)) y x)
      = comp μ (pw μ T q) (mulK h (pw μ T p)) := by
  funext x y
  show ∫ z, _ ∂μ = ∫ z, _ ∂μ
  congr 1; ext z
  unfold mulK
  rw [pw_symm hT hsy p y z, pw_symm hT hsy q z x]; ring

theorem W_cs {T : X → X → ℝ} (hT : KCont T) (hsy : ∀ x y, T x y = T y x) {g h : X → ℝ}
    (hg : Continuous g) (hh : Continuous h) (p p' q q' : ℕ) :
    W μ T g h (p + p' + 1) (q' + q + 1) ^ 2
      ≤ W μ T g g (p + p + 1) (q + q + 1) * W μ T h h (p' + p' + 1) (q' + q' + 1) := by
  have cp := pw_cont (μ := μ) hT
  rw [← chain4 hT hg hh, ← hs_sand hT hsy hg p q, ← hs_sand hT hsy hh p' q',
    ← sand_swap hT hsy h p' q']
  exact cs_tr ((cp q).comp (mulK_cont hg (cp p))) ((cp p').comp (mulK_cont hh (cp q')))

lemma W_nonneg {T : X → X → ℝ} (hT : KCont T) (hsy : ∀ x y, T x y = T y x) {h : X → ℝ}
    (hh : Continuous h) (p q : ℕ) : 0 ≤ W μ T h h (p + p + 1) (q + q + 1) := by
  rw [← hs_sand hT hsy hh]
  exact integral_nonneg fun x => integral_nonneg fun y => sq_nonneg _

theorem W_cs0 {T : X → X → ℝ} (hT : KCont T) (hsy : ∀ x y, T x y = T y x) {g h : X → ℝ}
    (hg : Continuous g) (hh : Continuous h) {Mg : ℝ} (hMg : ∀ x, |g x| ≤ Mg) (p' q q' : ℕ) :
    W μ T g h p' (q' + q + 1) ^ 2
      ≤ Mg ^ 2 * trK μ (pw μ T (q + q + 1)) * W μ T h h (p' + p' + 1) (q' + q' + 1) := by
  have cp := pw_cont (μ := μ) hT
  have cq : Continuous fun p : X × X => pw μ T q p.1 p.2 := cp q
  have cA : KCont (fun x y => pw μ T q x y * g y) := by
    unfold KCont; exact cq.mul (hg.comp continuous_snd)
  rw [← chain3 hT hg hh, ← hs_sand hT hsy hh p' q', ← sand_swap hT hsy h p' q']
  refine (cs_tr cA ((cp p').comp (mulK_cont hh (cp q')))).trans ?_
  refine mul_le_mul_of_nonneg_right ?_
    (integral_nonneg fun x => integral_nonneg fun y => sq_nonneg _)
  have e : trK μ (pw μ T (q + q + 1)) = hs μ (pw μ T q) := by
    rw [← pw_add hT]
    unfold trK hs Confine.comp
    congr 1; ext x; congr 1; ext y
    rw [pw_symm hT hsy q y x, sq]
  rw [e, hs_prod cA, hs_prod (cp q), ← integral_const_mul]
  refine integral_mono (integrable_of_cont ((cq.mul (hg.comp continuous_snd)).pow 2))
    (integrable_of_cont (continuous_const.mul (cq.pow 2))) fun p => ?_
  have a1 : g p.2 ^ 2 ≤ Mg ^ 2 := sq_le_sq' (abs_le.mp (hMg _)).1 (abs_le.mp (hMg _)).2
  show (pw μ T q p.1 p.2 * g p.2) ^ 2 ≤ Mg ^ 2 * pw μ T q p.1 p.2 ^ 2
  rw [mul_pow, mul_comm]
  exact mul_le_mul_of_nonneg_right a1 (sq_nonneg _)

/-- A sequence whose square is at most the product of its neighbors lies under the straight line
(on a log scale) between its ends. -/
lemma log_convex {u : ℕ → ℝ} {K : ℕ} {C θ : ℝ} (hC : 0 < C) (hθ : 0 < θ)
    (hu : ∀ k, 0 ≤ u k) (h0 : u 0 ≤ C) (hK : u K ≤ C * θ ^ K)
    (hc : ∀ k, 1 ≤ k → k < K → u k ^ 2 ≤ u (k - 1) * u (k + 1)) :
    ∀ k ≤ K, u k ≤ C * θ ^ k := by
  set v : ℕ → ℝ := fun k => u k / (C * θ ^ k) with hv
  have pos : ∀ k, 0 < C * θ ^ k := fun k => by positivity
  have vn : ∀ k, 0 ≤ v k := fun k => div_nonneg (hu k) (pos k).le
  have v0 : v 0 ≤ 1 := by simp only [hv]; rw [div_le_one (pos 0)]; simpa using h0
  have vK : v K ≤ 1 := by simp only [hv]; rw [div_le_one (pos K)]; exact hK
  have vc : ∀ k, 1 ≤ k → k < K → v k ^ 2 ≤ v (k - 1) * v (k + 1) := by
    intro k h1 h2
    obtain ⟨l, rfl⟩ : ∃ l, k = l + 1 := ⟨k - 1, by omega⟩
    have := hc (l + 1) h1 h2
    simp only [Nat.add_sub_cancel] at this ⊢
    simp only [hv]
    rw [div_pow, div_mul_div_comm, div_le_div_iff₀ (by positivity) (by positivity)]
    have e : C * θ ^ l * (C * θ ^ (l + 1 + 1)) = (C * θ ^ (l + 1)) ^ 2 := by ring
    rw [e]
    exact mul_le_mul_of_nonneg_right this (by positivity)
  have main : ∀ k ≤ K, v k ≤ 1 := by
    obtain ⟨m, hm, hmax⟩ := Finset.exists_max_image (Finset.range (K + 1)) v ⟨0, by simp⟩
    by_contra hcon
    push Not at hcon
    obtain ⟨k0, hk0, hk1⟩ := hcon
    have hM : 1 < v m := lt_of_lt_of_le hk1 (hmax k0 (by simp; omega))
    have hex : ∃ k, k ≤ K ∧ v k = v m := ⟨m, by simpa [Nat.lt_succ_iff] using hm, rfl⟩
    classical
    set k := Nat.find hex with hk
    obtain ⟨a1, a2⟩ := Nat.find_spec hex
    rw [← hk] at a1 a2
    have k0' : k ≠ 0 := by rintro h; rw [h] at a2; linarith
    have kK : k ≠ K := by rintro h; rw [h] at a2; linarith
    have b1 := vc k (by omega) (by omega)
    have b2 : v (k - 1) ≤ v m := hmax _ (by simp; omega)
    have b3 : v (k + 1) ≤ v m := hmax _ (by simp; omega)
    have b4 : v (k - 1) ≠ v m := fun h => Nat.find_min hex (m := k - 1) (by omega) ⟨by omega, h⟩
    have b5 : v (k - 1) < v m := lt_of_le_of_ne b2 b4
    rw [a2] at b1
    have : v (k - 1) * v (k + 1) ≤ v (k - 1) * v m := mul_le_mul_of_nonneg_left b3 (vn _)
    nlinarith
  intro k hk
  have := main k hk
  simp only [hv] at this
  rwa [div_le_one (pos k)] at this

/-- From half the box to every whole distance up to a quarter of it. -/
theorem every_distance {T : X → X → ℝ} (hT : KCont T) (hsy : ∀ x y, T x y = T y x) {g h : X → ℝ}
    (hg : Continuous g) (hh : Continuous h) {Mg Mh : ℝ} (hMg : ∀ x, |g x| ≤ Mg)
    (hMh : ∀ x, |h x| ≤ Mh) (hMh0 : 0 < Mh) {K : ℕ} (hK : 0 < K) {c θ : ℝ} (hc : 1 ≤ c)
    (hθ : 0 < θ) (hZ : 0 < trK μ (pw μ T (4 * K - 1)))
    (half : W μ T h h (2 * K - 1) (2 * K - 1)
      ≤ c * Mh ^ 2 * trK μ (pw μ T (4 * K - 1)) * θ ^ K) (R : ℕ) (hR : 0 < R) (hRK : R ≤ K) :
    W μ T g h (R - 1) (4 * K - R - 1) ^ 2
      ≤ c * Mg ^ 2 * Mh ^ 2 * trK μ (pw μ T (4 * K - 1)) ^ 2 * θ ^ R := by
  set Z := trK μ (pw μ T (4 * K - 1)) with hZd
  set u : ℕ → ℝ := fun k => if k = 0 then Mh ^ 2 * Z else
    if k ≤ K then W μ T h h (2 * k - 1) (4 * K - 2 * k - 1) else 0 with hu
  have u0 : u 0 = Mh ^ 2 * Z := by simp [hu]
  have uk : ∀ k, 0 < k → k ≤ K → u k = W μ T h h (2 * k - 1) (4 * K - 2 * k - 1) := by
    intro k h1 h2; simp [hu, h1.ne', h2]
  have un : ∀ k, 0 ≤ u k := by
    intro k
    by_cases h1 : k = 0
    · rw [h1, u0]; positivity
    · by_cases h2 : k ≤ K
      · rw [uk k (by omega) h2]
        have := W_nonneg (μ := μ) hT hsy hh (k - 1) (2 * K - k - 1)
        rwa [show k - 1 + (k - 1) + 1 = 2 * k - 1 by omega,
          show 2 * K - k - 1 + (2 * K - k - 1) + 1 = 4 * K - 2 * k - 1 by omega] at this
      · simp [hu, h1, h2]
  have cv := log_convex (u := u) (K := K) (C := c * Mh ^ 2 * Z) (θ := θ) (by positivity) hθ un
    (by rw [u0]; nlinarith [mul_pos (pow_pos hMh0 2) hZ])
    (by rw [uk K hK le_rfl, show 4 * K - 2 * K - 1 = 2 * K - 1 by omega]; exact half)
    (by
      intro k h1 h2
      rcases Nat.eq_or_lt_of_le h1 with h3 | h3
      · subst h3
        rw [Nat.sub_self, u0, uk 1 (by omega) (by omega), uk 2 (by omega) (by omega)]
        have := W_cs0 (μ := μ) hT hsy hh hh hMh 1 (2 * K - 1) (2 * K - 3)
        rwa [show 2 * K - 3 + (2 * K - 1) + 1 = 4 * K - 2 * 1 - 1 by omega,
          show 2 * K - 1 + (2 * K - 1) + 1 = 4 * K - 1 by omega,
          show 2 * K - 3 + (2 * K - 3) + 1 = 4 * K - 2 * 2 - 1 by omega] at this
      · rw [uk k (by omega) (by omega), uk (k - 1) (by omega) (by omega),
          uk (k + 1) (by omega) (by omega)]
        have := W_cs (μ := μ) hT hsy hh hh (k - 2) k (2 * K - k) (2 * K - k - 2)
        rwa [show k - 2 + k + 1 = 2 * k - 1 by omega,
          show 2 * K - k - 2 + (2 * K - k) + 1 = 4 * K - 2 * k - 1 by omega,
          show k - 2 + (k - 2) + 1 = 2 * (k - 1) - 1 by omega,
          show 2 * K - k + (2 * K - k) + 1 = 4 * K - 2 * (k - 1) - 1 by omega,
          show k + k + 1 = 2 * (k + 1) - 1 by omega,
          show 2 * K - k - 2 + (2 * K - k - 2) + 1 = 4 * K - 2 * (k + 1) - 1 by omega] at this)
  have hR1 := cv R hRK
  rw [uk R hR hRK] at hR1
  have last := W_cs0 (μ := μ) hT hsy hg hh hMg (R - 1) (2 * K - 1) (2 * K - R - 1)
  rw [show 2 * K - R - 1 + (2 * K - 1) + 1 = 4 * K - R - 1 by omega,
    show 2 * K - 1 + (2 * K - 1) + 1 = 4 * K - 1 by omega,
    show R - 1 + (R - 1) + 1 = 2 * R - 1 by omega,
    show 2 * K - R - 1 + (2 * K - R - 1) + 1 = 4 * K - 2 * R - 1 by omega] at last
  refine last.trans ?_
  refine (mul_le_mul_of_nonneg_left hR1 (by positivity)).trans (le_of_eq (by ring))

end K
end S1
