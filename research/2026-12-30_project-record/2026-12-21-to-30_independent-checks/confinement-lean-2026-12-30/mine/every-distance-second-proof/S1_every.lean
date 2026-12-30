import Confine.Main
open MeasureTheory Finset Confine

namespace S1

set_option linter.unusedSectionVars false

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
    have hi : Integrable (fun p : X × X => A p.1 p.2 * B p.2 p.1) (μ.prod μ) :=
      integrable_of_cont (cA.mul cB)
    rw [integral_prod _ hi]; rfl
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

section Pair
variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  {μG : Measure G} [IsProbabilityMeasure μG]

/-- Two lines at ANY whole distance `R` up to a quarter of the box, from the lone share alone. -/
theorem pair_every [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G}
    (hz : ∀ g, z * g = g * z) (hN : z ^ N = 1) {g h : G → ℝ} (hg : Continuous g)
    (hh : Continuous h) {Mg Mh : ℝ} (hMg : ∀ x, |g x| ≤ Mg) (hMh : ∀ x, |h x| ≤ Mh)
    (hMh0 : 0 < Mh) (hbal : ∀ u, ∑ k : ZMod N, h (zp N z k * u) = 0) {K : ℕ} (hK : 0 < K) {b : ℕ}
    (hb : 0 < b) (c d : ℕ) {m : ℝ}
    (hq : loneShare μG s N z (4 * K) b c d ≤ Real.exp (-(4 * K * m)))
    {R : ℕ} (hR : 0 < R) (hRK : R ≤ K) (y y' : Fin c) (w w' : Fin d) :
    |pairMean μG s g h (4 * K) b c d ⟨0, by omega⟩ ⟨R, by omega⟩ y y' w w'|
      ≤ 2 * Mg * Mh * Real.exp (-(m * R)) := by
  set μ := Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG with hμ
  set T := transfer μG (sh3 b c d) s (fun _ _ _ => (1:G)) with hTd
  have hTc : KCont T := transfer_cont (μG := μG) (sh3 b c d) hs (fun _ _ _ => (1:G))
  have hTs := transfer_symm (μG := μG) (sh3 b c d) hsc hsi (fun _ _ _ => (1:G))
  have hMg0 : 0 ≤ Mg := (abs_nonneg _).trans (hMg 1)
  have hZ : 0 < torZ μG s 1 (4 * K) b c d := torZ_pos hs 1 _ b c d
  have eZ : torZ μG s 1 (4 * K) b c d = trK μ (pw μ T (4 * K - 1)) := by
    have := torZ_trace_one (μG := μG) hs hsi (4 * K - 1) b c d
    rw [show 4 * K - 1 + 1 = 4 * K by omega] at this
    exact this
  -- the mean at distance r+1 in a box of length a is the chain W over Z
  have gen : ∀ {g h : G → ℝ}, Continuous g → Continuous h → ∀ (y y' : Fin c) (w w' : Fin d)
      (r m a : ℕ) (_ : a = r + 1 + m + 1) (h0 : 0 < a) (h1 : r + 1 < a),
      pairMean μG s g h a b c d ⟨0, h0⟩ ⟨r + 1, h1⟩ y y' w w' * torZ μG s 1 a b c d
        = W μ T (fun x => g (lineS x y w)) (fun x => h (lineS x y' w')) r m := by
    intro g h hg hh y y' w w' r m a ha h0 h1
    subst ha
    unfold pairMean
    rw [div_mul_cancel₀ _ (torZ_pos hs 1 _ b c d).ne']
    exact pair_trace hs hsi hg hh r m b c d y y' w w'
  set θ := Real.exp (-(2 * m)) with hθ
  have half : W μ T (fun x => h (lineS x y' w')) (fun x => h (lineS x y' w')) (2 * K - 1) (2 * K - 1)
      ≤ 3 * Mh ^ 2 * trK μ (pw μ T (4 * K - 1)) * θ ^ K := by
    have g1 := gen hh hh y' y' w' w' (2 * K - 1) (2 * K - 1) (4 * K) (by omega) (by omega) (by omega)
    have p1 := pair_le (μG := μG) hs hsc hsi N hz hN hh hh hMh hMh hbal (R := 2 * K) (by omega) hb
      c d y' y' w' w'
    have gen2 : ∀ (a r : ℕ) (_ : a = 4 * K) (_ : r = 2 * K) (h0 : 0 < a) (h1 : r < a),
        |pairMean μG s h h a b c d ⟨0, h0⟩ ⟨r, h1⟩ y' y' w' w'|
          ≤ 3 * Mh * Mh * √(loneShare μG s N z (4 * K) b c d) := by
      intro a r ha hr h0 h1
      have : a = 2 * (2 * K) := by omega
      subst this; subst hr
      rw [show 4 * K = 2 * (2 * K) by ring]; exact p1
    have p2 := gen2 (4 * K) (2 * K - 1 + 1) rfl (by omega) (by omega) (by omega)
    rw [← g1, ← eZ]
    have e2 : √(loneShare μG s N z (4 * K) b c d) ≤ θ ^ K := by
      refine (Real.sqrt_le_sqrt hq).trans (le_of_eq ?_)
      rw [← Real.exp_half, hθ, ← Real.exp_natCast_mul]
      congr 1; ring
    have p3 := (le_abs_self _).trans (p2.trans (mul_le_mul_of_nonneg_left e2 (by positivity)))
    calc _ ≤ 3 * Mh * Mh * θ ^ K * torZ μG s 1 (4 * K) b c d :=
          mul_le_mul_of_nonneg_right p3 hZ.le
      _ = _ := by ring
  have key := every_distance (μ := μ) hTc hTs (hg.comp (lineS_cont y w))
    (hh.comp (lineS_cont y' w')) (fun x => hMg _) (fun x => hMh _) hMh0 hK (c := 3) (by norm_num)
    (Real.exp_pos _) (by rw [← eZ]; exact hZ) half R hR hRK
  have g2 := gen hg hh y y' w w' (R - 1) (4 * K - R - 1) (4 * K) (by omega) (by omega) (by omega)
  have key2 : (pairMean μG s g h (4 * K) b c d ⟨0, by omega⟩ ⟨R - 1 + 1, by omega⟩ y y' w w'
      * torZ μG s 1 (4 * K) b c d) ^ 2
      ≤ 3 * Mg ^ 2 * Mh ^ 2 * trK μ (pw μ T (4 * K - 1)) ^ 2 * θ ^ R := by
    rw [g2]; exact key
  have gen3 : ∀ (r : ℕ) (_ : r = R) (h1 : r < 4 * K),
      (pairMean μG s g h (4 * K) b c d ⟨0, by omega⟩ ⟨r, h1⟩ y y' w w'
      * torZ μG s 1 (4 * K) b c d) ^ 2
      ≤ 3 * Mg ^ 2 * Mh ^ 2 * trK μ (pw μ T (4 * K - 1)) ^ 2 * θ ^ R →
      (pairMean μG s g h (4 * K) b c d ⟨0, by omega⟩ ⟨R, by omega⟩ y y' w w'
      * torZ μG s 1 (4 * K) b c d) ^ 2
      ≤ 3 * Mg ^ 2 * Mh ^ 2 * trK μ (pw μ T (4 * K - 1)) ^ 2 * θ ^ R := by
    intro r hr h1 H; subst hr; exact H
  have key3 := gen3 (R - 1 + 1) (by omega) (by omega) key2
  rw [← eZ, mul_pow] at key3
  have eθ : θ ^ R = Real.exp (-(m * R)) ^ 2 := by
    rw [hθ, ← Real.exp_natCast_mul, ← Real.exp_natCast_mul]; congr 1; push_cast; ring
  rw [eθ] at key3
  have hZ2 : 0 < torZ μG s 1 (4 * K) b c d ^ 2 := by positivity
  refine abs_le_of_sq_le_sq ?_ (by positivity)
  have key4 : pairMean μG s g h (4 * K) b c d ⟨0, by omega⟩ ⟨R, by omega⟩ y y' w w' ^ 2
      ≤ 3 * Mg ^ 2 * Mh ^ 2 * Real.exp (-(m * R)) ^ 2 := by
    refine le_of_mul_le_mul_right ?_ hZ2
    calc _ ≤ _ := key3
      _ = _ := by ring
  refine key4.trans ?_
  have : 0 ≤ Mg ^ 2 * Mh ^ 2 * Real.exp (-(m * R)) ^ 2 := by positivity
  nlinarith

end Pair

theorem SU_pair_every (n : ℕ) [NeZero n] (hn : 2 ≤ n) (β : ℝ) {K b : ℕ} (hK : 0 < K) (hb : 0 < b)
    (c d : ℕ) {m : ℝ}
    (hq : loneShare (haarSU n) (wilson n β) n (phase n) (4 * K) b c d ≤ Real.exp (-(4 * K * m)))
    {R : ℕ} (hR : 0 < R) (hRK : R ≤ K) (y y' : Fin c) (w w' : Fin d) :
    ‖pairCorr n β (4 * K) b c d ⟨0, by omega⟩ ⟨R, by omega⟩ y y' w w'‖
      ≤ 8 * (n:ℝ) ^ 2 * Real.exp (-(m * R)) := by
  have hn0 : (0:ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  have hre : Continuous fun g : SU n => (tr g).re := Complex.continuous_re.comp (tr_cont n)
  have him : Continuous fun g : SU n => (tr g).im := Complex.continuous_im.comp (tr_cont n)
  have bre : ∀ g : SU n, |(tr g).re| ≤ n := fun g => (Complex.abs_re_le_norm _).trans (tr_norm n g)
  have bim : ∀ g : SU n, |(tr g).im| ≤ n := fun g => (Complex.abs_im_le_norm _).trans (tr_norm n g)
  have sre : ∀ u : SU n, ∑ k : ZMod n, (tr (zp n (phase n) k * u)).re = 0 := by
    intro u; rw [← Complex.re_sum, tr_balanced n hn u]; rfl
  have sim : ∀ u : SU n, ∑ k : ZMod n, (tr (zp n (phase n) k * u)).im = 0 := by
    intro u; rw [← Complex.im_sum, tr_balanced n hn u]; rfl
  have H : ∀ {g h : SU n → ℝ}, Continuous g → Continuous h → (∀ x, |g x| ≤ n) →
      (∀ x, |h x| ≤ n) → (∀ u, ∑ k : ZMod n, h (zp n (phase n) k * u) = 0) →
      |pairMean (haarSU n) (wilson n β) g h (4 * K) b c d ⟨0, by omega⟩ ⟨R, by omega⟩ y y' w w'|
        ≤ 2 * n * n * Real.exp (-(m * R)) :=
    fun hg hh bg bh sh => pair_every (wilson_cont n β) (wilson_class n β) (wilson_inv n β) n
      (phase_central n) (phase_pow n) hg hh bg bh hn0 sh hK hb c d hq hR hRK y y' w w'
  have h1 := H hre hre bre bre sre
  have h2 := H him him bim bim sim
  have h3 := H him hre bim bre sre
  have h4 := H hre him bre bim sim
  rw [pairCorr_eq]
  refine (norm_add_le _ _).trans ?_
  rw [norm_mul, Complex.norm_I, mul_one, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs,
    Real.norm_eq_abs]
  refine (add_le_add (abs_add_le _ _) (abs_sub _ _)).trans ?_
  nlinarith [h1, h2, h3, h4]

/-- **Every whole distance in one large box.**  If one box passes, then with ONE pull `σ`: for every
time length `τ = 2^j ℓ₀` and every box `4·2^i τ` long along the separation (as long as you like), two
lone phases at ANY whole distance `R` from 1 up to a quarter of the box read at most
`8 n² exp(-σ R τ)`, wherever they sit sideways. -/
theorem SU_pair_confines_every_distance (n : ℕ) [NeZero n] (hn : 2 ≤ n) (β : ℝ) {L : ℕ}
    (hL : Even L) (hL0 : 0 < L) (hbox : boxDefect (haarSU n) (wilson n β) L < 1 / 50) :
    ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ ∀ (i j τ K : ℕ) (_ : τ = 2 ^ j * ℓ₀) (hKe : K = 2 ^ i * τ)
      (R : ℕ) (hR : 0 < R) (hRK : R ≤ K) (y y' w w' : Fin (2 ^ (j + 4) * τ)),
      ‖pairCorr n β (4 * K) τ (2 ^ (j + 4) * τ) (2 ^ (j + 4) * τ) ⟨0, by omega⟩ ⟨R, by omega⟩ y y' w w'‖
        ≤ 8 * (n:ℝ) ^ 2 * Real.exp (-(σ * R * τ)) := by
  obtain ⟨σ, hσ, ℓ₀, h0, H⟩ := SU_one_box n β hL hL0 hbox
  refine ⟨σ, hσ, ℓ₀, h0, ?_⟩
  intro i j τ K hτ hKe R hR hRK y y' w w'
  have hτ0 : 0 < τ := by rw [hτ]; positivity
  have hq := H (i + 2) j
  rw [← hτ, show 2 ^ (i + 2) * τ = 4 * K by rw [hKe]; ring] at hq
  have := SU_pair_every n hn β (K := K) (b := τ) (by omega) hτ0 (2 ^ (j + 4) * τ) (2 ^ (j + 4) * τ)
    (m := σ * τ) (hq.trans (le_of_eq (by congr 1; push_cast; ring))) hR hRK y y' w w'
  refine this.trans (le_of_eq ?_)
  congr 2; ring

/-- The same for color with numbers: `σ = log 12 / (64 L)²`, times from `64 L` on. -/
theorem SU3_pair_every_distance_explicit (β : ℝ) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (hbox : boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100) (i j τ K : ℕ)
    (hτ : τ = 2 ^ j * (64 * L)) (hKe : K = 2 ^ i * τ) (R : ℕ) (hR : 0 < R) (hRK : R ≤ K)
    (y y' w w' : Fin (2 ^ (j + 4) * τ)) :
    ‖pairCorr 3 β (4 * K) τ (2 ^ (j + 4) * τ) (2 ^ (j + 4) * τ) ⟨0, by omega⟩ ⟨R, by omega⟩ y y' w w'‖
      ≤ 72 * Real.exp (-(Real.log 12 / ((64 * L : ℕ) : ℝ) ^ 2 * R * τ)) := by
  have hτ0 : 0 < τ := by rw [hτ]; positivity
  have hq := SU3_explicit β hL hL0 hbox (i + 2) j
  rw [← hτ, show 2 ^ (i + 2) * τ = 4 * K by rw [hKe]; ring] at hq
  have := SU_pair_every 3 (by norm_num) β (K := K) (b := τ) (by omega) hτ0 (2 ^ (j + 4) * τ)
    (2 ^ (j + 4) * τ) (m := Real.log 12 / ((64 * L : ℕ) : ℝ) ^ 2 * τ)
    (hq.trans (le_of_eq (by congr 1; push_cast; ring))) hR hRK y y' w w'
  refine this.trans (le_of_eq ?_)
  have e : (8 * ((3 : ℕ) : ℝ) ^ 2) = 72 := by norm_num
  rw [e]; congr 2; ring

section Gap
variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  {μG : Measure G} [IsProbabilityMeasure μG]

/-- Two readings at ANY whole time distance `t` up to a quarter of the box. -/
theorem corr_every [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {K : ℕ} (hK : 0 < K) (b c d : ℕ)
    {F H : ((Fin b × Fin c × Fin d) × Fin 3 → G) → ℝ} (hF : Continuous F) (hH : Continuous H)
    {MF MH : ℝ} (hMF : ∀ x, |F x| ≤ MF) (hMH : ∀ x, |H x| ≤ MH) (hMH0 : 0 < MH) {m : ℝ}
    (hx : 9 * (1 - torZ μG s 1 (2 * (4 * K)) b c d / torZ μG s 1 (4 * K) b c d ^ 2)
      ≤ Real.exp (-(4 * K * m))) {t : ℕ} (ht : 0 < t) (htK : t ≤ K) :
    |boxMean μG s (4 * K) b c d
          (fun U => F (slice U ⟨0, by omega⟩) * H (slice U ⟨t, by omega⟩))
        - boxMean μG s (4 * K) b c d (fun U => F (slice U ⟨0, by omega⟩))
          * boxMean μG s (4 * K) b c d (fun U => H (slice U ⟨t, by omega⟩))|
      ≤ 4 * MF * MH * Real.exp (-(m * t)) := by
  set μ := Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG with hμ
  set T := transfer μG (sh3 b c d) s (fun _ _ _ => (1:G)) with hTd
  have hTc : KCont T := transfer_cont (μG := μG) (sh3 b c d) hs (fun _ _ _ => (1:G))
  have hTs := transfer_symm (μG := μG) (sh3 b c d) hsc hsi (fun _ _ _ => (1:G))
  have hMF0 : 0 ≤ MF := (abs_nonneg _).trans (hMF 1)
  have hZ : 0 < torZ μG s 1 (4 * K) b c d := torZ_pos hs 1 _ b c d
  have eZ : torZ μG s 1 (4 * K) b c d = trK μ (pw μ T (4 * K - 1)) := by
    have := torZ_trace_one (μG := μG) hs hsi (4 * K - 1) b c d
    rw [show 4 * K - 1 + 1 = 4 * K by omega] at this
    exact this
  set Z := torZ μG s 1 (4 * K) b c d with hZd
  have hwt : Continuous fun U : Site (4 * K) b c d × Fin 4 → G =>
      Real.exp (act (tsh (4 * K) b c d) s (ttw (4 * K) b c d 1) U) := by
    unfold act plaq; fun_prop
  have hslc : ∀ t : Fin (4 * K), Continuous fun U : Site (4 * K) b c d × Fin 4 → G => slice U t := by
    intro t; unfold Confine.slice; fun_prop
  have h0 : 0 < 4 * K := by omega
  -- the mean of a product, read off the chain
  have gen : ∀ {F H : ((Fin b × Fin c × Fin d) × Fin 3 → G) → ℝ}, Continuous F → Continuous H →
      ∀ (r m a : ℕ) (_ : a = r + 1 + m + 1) (h0 : 0 < a) (h1 : r + 1 < a),
      boxMean μG s a b c d (fun U => F (slice U ⟨0, h0⟩) * H (slice U ⟨r + 1, h1⟩))
          * torZ μG s 1 a b c d = W μ T F H r m := by
    intro F H hF hH r m a ha h0 h1
    subst ha
    unfold boxMean
    rw [div_mul_cancel₀ _ (torZ_pos hs 1 _ b c d).ne']
    exact slice_trace hs hsi r m b c d hF hH
  set f := boxMean μG s (4 * K) b c d (fun U => F (slice U ⟨0, h0⟩)) with hf
  set e := boxMean μG s (4 * K) b c d (fun U => H (slice U ⟨0, h0⟩)) with he
  have mean_le : ∀ {F : ((Fin b × Fin c × Fin d) × Fin 3 → G) → ℝ} {M : ℝ}, Continuous F →
      (∀ x, |F x| ≤ M) → ∀ t, |boxMean μG s (4 * K) b c d (fun U => F (slice U t))| ≤ M := by
    intro F M hF hM t
    unfold boxMean
    rw [abs_div, abs_of_pos hZ, div_le_iff₀ hZ]
    refine abs_integral_le_integral_abs.trans ?_
    have eZ2 : M * Z = ∫ U : Site (4 * K) b c d × Fin 4 → G, M *
        Real.exp (act (tsh (4 * K) b c d) s (ttw (4 * K) b c d 1) U) ∂(Measure.pi fun _ => μG) := by
      rw [integral_const_mul]; rfl
    rw [eZ2]
    refine integral_mono (integrable_of_cont (((hF.comp (hslc t)).mul hwt).abs))
      (integrable_of_cont (continuous_const.mul hwt)) fun U => ?_
    show |F (slice U t) * Real.exp _| ≤ _
    rw [abs_mul, abs_of_pos (Real.exp_pos _)]
    exact mul_le_mul_of_nonneg_right (hM _) (Real.exp_pos _).le
  have one_mean : boxMean μG s (4 * K) b c d (fun _ => 1) = 1 := by
    unfold boxMean
    simp only [one_mul]
    exact div_self hZ.ne'
  -- means are linear
  have lin : ∀ {F H : ((Fin b × Fin c × Fin d) × Fin 3 → G) → ℝ}, Continuous F → Continuous H →
      ∀ (p q : ℝ) (t : Fin (4 * K)),
      boxMean μG s (4 * K) b c d (fun U => (F (slice U ⟨0, h0⟩) - p) * (H (slice U t) - q))
        = boxMean μG s (4 * K) b c d (fun U => F (slice U ⟨0, h0⟩) * H (slice U t))
          - p * boxMean μG s (4 * K) b c d (fun U => H (slice U t))
          - q * boxMean μG s (4 * K) b c d (fun U => F (slice U ⟨0, h0⟩)) + p * q := by
    intro F H hF hH p q t
    have c1 := hF.comp (hslc ⟨0, h0⟩)
    have c2 := hH.comp (hslc t)
    have i1 := integrable_of_cont (μ := Measure.pi fun _ : Site (4 * K) b c d × Fin 4 => μG)
      ((c1.mul c2).mul hwt)
    have i2 := integrable_of_cont (μ := Measure.pi fun _ : Site (4 * K) b c d × Fin 4 => μG)
      (c2.mul hwt)
    have i3 := integrable_of_cont (μ := Measure.pi fun _ : Site (4 * K) b c d × Fin 4 => μG)
      (c1.mul hwt)
    have i4 := integrable_of_cont (μ := Measure.pi fun _ : Site (4 * K) b c d × Fin 4 => μG) hwt
    have e0 : ∀ A B C D : ℝ, A / Z - p * (B / Z) - q * (C / Z) + p * q * (D / Z)
        = (A - p * B - q * C + p * q * D) / Z := by intro A B C D; ring
    have := one_mean
    conv_rhs => rw [← mul_one (p * q), ← one_mean]
    unfold boxMean
    rw [e0]
    congr 1
    rw [← integral_const_mul, ← integral_const_mul, ← integral_const_mul, ← integral_sub, ← integral_sub,
      ← integral_add]
    · congr 1; ext U; ring
    · exact ((i1.sub (i2.const_mul p)).sub (i3.const_mul q))
    · simpa using i4.const_mul (p * q)
    · exact i1.sub (i2.const_mul p)
    · exact i3.const_mul q
    · exact i1
    · exact i2.const_mul p
  set θ := Real.exp (-(2 * m)) with hθ
  have cF : Continuous fun x => F x - f := hF.sub continuous_const
  have cH : Continuous fun x => H x - e := hH.sub continuous_const
  have bF : ∀ x, |F x - f| ≤ 2 * MF := fun x =>
    (abs_sub _ _).trans (by have := hMF x; have := mean_le hF hMF ⟨0, h0⟩; linarith)
  have bH : ∀ x, |H x - e| ≤ 2 * MH := fun x =>
    (abs_sub _ _).trans (by have := hMH x; have := mean_le hH hMH ⟨0, h0⟩; linarith)
  have half : W μ T (fun x => H x - e) (fun x => H x - e) (2 * K - 1) (2 * K - 1)
      ≤ 1 * (2 * MH) ^ 2 * trK μ (pw μ T (4 * K - 1)) * θ ^ K := by
    have g1 := gen cH cH (2 * K - 1) (2 * K - 1) (4 * K) (by omega) h0 (by omega)
    rw [lin hH hH e e] at g1
    have gen2 : ∀ (a r : ℕ) (_ : a = 4 * K) (_ : r = 2 * K) (h0 : 0 < a) (h1 : r < a),
        |boxMean μG s a b c d (fun U => H (slice U ⟨0, h0⟩) * H (slice U ⟨r, h1⟩))
          - boxMean μG s a b c d (fun U => H (slice U ⟨0, h0⟩))
            * boxMean μG s a b c d (fun U => H (slice U ⟨r, h1⟩))|
          ≤ 3 * MH * MH *
            √(1 - torZ μG s 1 (2 * (4 * K)) b c d / torZ μG s 1 (4 * K) b c d ^ 2) := by
      intro a r ha hr h0 h1
      have : a = 2 * (2 * K) := by omega
      subst this; subst hr
      rw [show 4 * K = 2 * (2 * K) by ring]
      exact corr_le hs hsc hsi (by omega) b c d hH hH hMH hMH
    have p2 := gen2 (4 * K) (2 * K - 1 + 1) rfl (by omega) h0 (by omega)
    have e2 : 3 * √(1 - torZ μG s 1 (2 * (4 * K)) b c d / torZ μG s 1 (4 * K) b c d ^ 2) ≤ θ ^ K := by
      rw [show (3:ℝ) = √9 by rw [show (9:ℝ) = 3 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)],
        ← Real.sqrt_mul (by norm_num)]
      refine (Real.sqrt_le_sqrt hx).trans (le_of_eq ?_)
      rw [← Real.exp_half, hθ, ← Real.exp_natCast_mul]
      congr 1; ring
    rw [← g1, ← eZ]
    refine mul_le_mul_of_nonneg_right ?_ hZ.le |>.trans (le_of_eq (by ring :
      1 * (2 * MH) ^ 2 * θ ^ K * Z = _))
    have p3 := (le_abs_self _).trans p2
    rw [← he] at p3 ⊢
    have hθK : 0 < θ ^ K := by positivity
    have p4 := mul_le_mul_of_nonneg_left e2 (by positivity : 0 ≤ MH * MH)
    nlinarith [mul_pos (mul_pos hMH0 hMH0) hθK]
  have key := every_distance (μ := μ) hTc hTs cF cH bF bH (by linarith) hK (c := 1) le_rfl
    (Real.exp_pos _) (by rw [← eZ]; exact hZ) half t ht htK
  have g2 := gen cF cH (t - 1) (4 * K - t - 1) (4 * K) (by omega) h0 (by omega)
  rw [← g2, lin hF hH f e] at key
  have gen3 : ∀ (r : ℕ) (_ : r = t) (h1 : r < 4 * K),
      ((boxMean μG s (4 * K) b c d (fun U => F (slice U ⟨0, h0⟩) * H (slice U ⟨r, h1⟩))
          - f * boxMean μG s (4 * K) b c d (fun U => H (slice U ⟨r, h1⟩))
          - e * boxMean μG s (4 * K) b c d (fun U => F (slice U ⟨0, h0⟩)) + f * e) * Z) ^ 2
      ≤ 1 * (2 * MF) ^ 2 * (2 * MH) ^ 2 * trK μ (pw μ T (4 * K - 1)) ^ 2 * θ ^ t →
      ((boxMean μG s (4 * K) b c d (fun U => F (slice U ⟨0, h0⟩) * H (slice U ⟨t, by omega⟩))
          - f * boxMean μG s (4 * K) b c d (fun U => H (slice U ⟨t, by omega⟩))) * Z) ^ 2
      ≤ 1 * (2 * MF) ^ 2 * (2 * MH) ^ 2 * trK μ (pw μ T (4 * K - 1)) ^ 2 * θ ^ t := by
    intro r hr h1 H1; subst hr
    refine (le_of_eq ?_).trans H1
    rw [← hf]; ring
  have key3 := gen3 (t - 1 + 1) (by omega) (by omega) key
  rw [← eZ, mul_pow] at key3
  have eθ : θ ^ t = Real.exp (-(m * t)) ^ 2 := by
    rw [hθ, ← Real.exp_natCast_mul, ← Real.exp_natCast_mul]; congr 1; push_cast; ring
  rw [eθ] at key3
  have hZ2 : 0 < Z ^ 2 := by positivity
  refine abs_le_of_sq_le_sq ?_ (by positivity)
  refine le_of_mul_le_mul_right ?_ hZ2
  calc _ ≤ _ := key3
    _ = _ := by ring

end Gap

/-- **Every whole time distance.**  If one box passes there is one rate `m > 0` such that in every
box `2^j L` long in time and twice that in space, any two readings of the space links on one slice
each, ANY whole time `t` apart from 1 up to a quarter of the box, are linked by at most
`4 MF MH exp(-m t)`. -/
theorem SU_gap_every_time (n : ℕ) [NeZero n] (β : ℝ) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (hbox : boxDefect (haarSU n) (wilson n β) L < 1 / 50) :
    ∃ m : ℝ, 0 < m ∧ ∀ (j K : ℕ) (_ : 4 * K = 2 ^ j * L) (t : ℕ) (ht : 0 < t) (htK : t ≤ K)
      {F H : ((Fin (2 * (4 * K)) × Fin (2 * (4 * K)) × Fin (2 * (4 * K))) × Fin 3 → SU n) → ℝ},
      Continuous F → Continuous H →
      ∀ {MF MH : ℝ}, (∀ x, |F x| ≤ MF) → (∀ x, |H x| ≤ MH) →
      |boxMean (haarSU n) (wilson n β) (4 * K) (2 * (4 * K)) (2 * (4 * K)) (2 * (4 * K))
            (fun U => F (slice U ⟨0, by omega⟩) * H (slice U ⟨t, by omega⟩))
          - boxMean (haarSU n) (wilson n β) (4 * K) (2 * (4 * K)) (2 * (4 * K)) (2 * (4 * K))
              (fun U => F (slice U ⟨0, by omega⟩))
            * boxMean (haarSU n) (wilson n β) (4 * K) (2 * (4 * K)) (2 * (4 * K)) (2 * (4 * K))
              (fun U => H (slice U ⟨t, by omega⟩))|
        ≤ 4 * MF * MH * Real.exp (-(m * t)) := by
  set ρ := max (50 * boxDefect (haarSU n) (wilson n β) L) (1 / 2) with hρ
  have hρ1 : ρ < 1 := max_lt (by linarith) (by norm_num)
  have hρ0 : 0 < ρ := lt_of_lt_of_le (by norm_num) (le_max_right _ _)
  have hlog : 0 < -Real.log ρ := by linarith [Real.log_neg hρ0 hρ1]
  have hL' : (0:ℝ) < L := Nat.cast_pos.mpr hL0
  refine ⟨-Real.log ρ / L, div_pos hlog hL', ?_⟩
  intro j K hj t ht htK F H hF hH MF MH hMF hMH
  have hMH0 : 0 ≤ MH := (abs_nonneg _).trans (hMH 1)
  have hx : 9 * (1 - torZ (haarSU n) (wilson n β) 1 (2 * (4 * K)) (2 * (4 * K)) (2 * (4 * K)) (2 * (4 * K))
      / torZ (haarSU n) (wilson n β) 1 (4 * K) (2 * (4 * K)) (2 * (4 * K)) (2 * (4 * K)) ^ 2)
      ≤ Real.exp (-(4 * K * (-Real.log ρ / L))) := by
    have e1 : 1 - torZ (haarSU n) (wilson n β) 1 (2 * (4 * K)) (2 * (4 * K)) (2 * (4 * K)) (2 * (4 * K))
        / torZ (haarSU n) (wilson n β) 1 (4 * K) (2 * (4 * K)) (2 * (4 * K)) (2 * (4 * K)) ^ 2
        = boxDefect (haarSU n) (wilson n β) (2 ^ j * L) := by rw [← hj]; rfl
    rw [e1]
    obtain ⟨h0, h2, h3⟩ := boxDefect_pow (haarSU n) (wilson_cont n β) (wilson_class n β)
      (wilson_inv n β) hL hL0 hbox j
    have h4 : (50 * boxDefect (haarSU n) (wilson n β) L) ^ 2 ^ j ≤ ρ ^ 2 ^ j :=
      pow_le_pow_left₀ (by positivity) (le_max_left _ _) _
    have e2 : Real.exp (-(4 * K * (-Real.log ρ / L))) = ρ ^ 2 ^ j := by
      have e3 : ρ ^ 2 ^ j = Real.exp ((2 ^ j : ℕ) * Real.log ρ) := by
        rw [Real.exp_natCast_mul, Real.exp_log hρ0]
      rw [e3]; congr 1
      have e4 : (4:ℝ) * K = 2 ^ j * L := by exact_mod_cast hj
      rw [e4]; push_cast; field_simp
    rw [e2]; linarith
  rcases hMH0.eq_or_lt with h0 | h0
  · -- a reading that is always nought
    have hz : ∀ x, H x = 0 := fun x => abs_nonpos_iff.mp (by rw [h0]; exact hMH x)
    subst h0
    simp only [hz, mul_zero, zero_mul]
    simp [boxMean]
  · exact corr_every (wilson_cont n β) (wilson_class n β) (wilson_inv n β) (by omega) _ _ _ hF hH
      hMF hMH h0 hx ht htK

/-- **The energy itself, at every whole distance.**  `-(1/τ) log |reading|` is at least `σ R - ε`
once the time `τ` is long enough, however long the box is along the separation. -/
theorem SU_energy_every_distance (n : ℕ) [NeZero n] (hn : 2 ≤ n) (β : ℝ) {L : ℕ}
    (hL : Even L) (hL0 : 0 < L) (hbox : boxDefect (haarSU n) (wilson n β) L < 1 / 50) :
    ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ ∀ ε : ℝ, 0 < ε → ∃ j₀ : ℕ,
      ∀ (i j τ K : ℕ) (_ : j₀ ≤ j) (_ : τ = 2 ^ j * ℓ₀) (hKe : K = 2 ^ i * τ)
      (R : ℕ) (hR : 0 < R) (hRK : R ≤ K) (y y' w w' : Fin (2 ^ (j + 4) * τ)),
      ‖pairCorr n β (4 * K) τ (2 ^ (j + 4) * τ) (2 ^ (j + 4) * τ) ⟨0, by omega⟩ ⟨R, by omega⟩ y y' w w'‖
        ≤ Real.exp (-((σ * R - ε) * τ)) := by
  obtain ⟨σ, hσ, ℓ₀, h0, H⟩ := SU_pair_confines_every_distance n hn β hL hL0 hbox
  refine ⟨σ, hσ, ℓ₀, h0, fun ε hε => ?_⟩
  have hn0 : (0:ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  obtain ⟨j₀, hj₀⟩ := exists_nat_gt (8 * (n:ℝ) ^ 2 / ε)
  refine ⟨j₀, ?_⟩
  intro i j τ K hj hτ hKe R hR hRK y y' w w'
  refine (H i j τ K hτ hKe R hR hRK y y' w w').trans ?_
  have h1 : (j₀ : ℝ) ≤ τ := by
    have h2 : j₀ ≤ τ := by
      rw [hτ]
      calc j₀ ≤ j := hj
        _ ≤ 2 ^ j := (Nat.lt_two_pow_self).le
        _ ≤ 2 ^ j * ℓ₀ := Nat.le_mul_of_pos_right _ h0
    exact_mod_cast h2
  have h3 : 8 * (n:ℝ) ^ 2 ≤ Real.exp (ε * τ) := by
    have h4 : 8 * (n:ℝ) ^ 2 < ε * τ := by
      rw [div_lt_iff₀ hε] at hj₀
      nlinarith
    linarith [Real.add_one_le_exp (ε * τ)]
  calc 8 * (n:ℝ) ^ 2 * Real.exp (-(σ * R * τ))
      ≤ Real.exp (ε * τ) * Real.exp (-(σ * R * τ)) :=
        mul_le_mul_of_nonneg_right h3 (Real.exp_pos _).le
    _ = _ := by rw [← Real.exp_add]; congr 1; ring

/-- If the open statement holds for the step put in: one pull `κ` and one longest first time `r₀`
in meters for every fine grid, and the pair is held at EVERY whole distance. -/
theorem pair_held_every_distance_if_good_box {step : ℝ → ℝ} (hstep : ∀ β, 0 < step β)
    (h : GoodBoxOfFixedSize step) :
    ∃ κ β₀ r₀ : ℝ, 0 < κ ∧ ∀ β : ℝ, β₀ ≤ β → ∃ l₀ : ℕ, 0 < l₀ ∧ (l₀ : ℝ) * step β ≤ r₀ ∧
      ∀ (i j τ K : ℕ) (_ : τ = 2 ^ j * l₀) (hKe : K = 2 ^ i * τ) (R : ℕ) (hR : 0 < R)
        (hRK : R ≤ K) (y y' w w' : Fin (2 ^ (j + 4) * τ)),
      ‖pairCorr 3 β (4 * K) τ (2 ^ (j + 4) * τ) (2 ^ (j + 4) * τ) ⟨0, by omega⟩ ⟨R, by omega⟩ y y' w w'‖
        ≤ 72 * Real.exp (-(κ * (R * step β) * (τ * step β))) := by
  obtain ⟨ℓ, β₀, H⟩ := h
  have hℓ : 0 < ℓ := by
    obtain ⟨L, -, h2, h3, -⟩ := H β₀ le_rfl
    have : (0:ℝ) < L * step β₀ := mul_pos (Nat.cast_pos.mpr h2) (hstep β₀)
    linarith
  have hlog : 0 < Real.log 12 := Real.log_pos (by norm_num)
  refine ⟨Real.log 12 / (64 * ℓ) ^ 2, β₀, 64 * ℓ, by positivity, fun β hβ => ?_⟩
  obtain ⟨L, h1, h2, h3, h4⟩ := H β hβ
  refine ⟨64 * L, by positivity, by push_cast; nlinarith, ?_⟩
  intro i j τ K hτ hKe R hR hRK y y' w w'
  refine (SU3_pair_every_distance_explicit β h1 h2 h4 i j τ K hτ hKe R hR hRK y y' w w').trans ?_
  refine mul_le_mul_of_nonneg_left ?_ (by norm_num)
  apply Real.exp_le_exp.mpr
  have hp := physical_tension (hstep β) h2 h3
  rw [le_div_iff₀ (pow_pos (hstep β) 2)] at hp
  have hx : (0:ℝ) ≤ (R:ℝ) * (τ:ℝ) := by positivity
  have := mul_le_mul_of_nonneg_right hp hx
  nlinarith [this]

/-- Not empty: at the proved coupling all this holds with nothing left open, L = 2. -/
example : ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ ∀ ε : ℝ, 0 < ε → ∃ j₀ : ℕ,
      ∀ (i j τ K : ℕ) (_ : j₀ ≤ j) (_ : τ = 2 ^ j * ℓ₀) (hKe : K = 2 ^ i * τ)
      (R : ℕ) (hR : 0 < R) (hRK : R ≤ K) (y y' w w' : Fin (2 ^ (j + 4) * τ)),
      ‖pairCorr 3 (1 / 250000) (4 * K) τ (2 ^ (j + 4) * τ) (2 ^ (j + 4) * τ)
          ⟨0, by omega⟩ ⟨R, by omega⟩ y y' w w'‖
        ≤ Real.exp (-((σ * R - ε) * τ)) :=
  SU_energy_every_distance 3 (by norm_num) _ (by decide) (by norm_num)
    (box_passes 3 (by norm_num) le_rfl)

#print axioms SU_pair_confines_every_distance
#print axioms SU3_pair_every_distance_explicit
#print axioms SU_gap_every_time
#print axioms SU_energy_every_distance
#print axioms pair_held_every_distance_if_good_box
end S1
