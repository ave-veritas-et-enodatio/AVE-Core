import Confine.PairSU

/-!
# The mass gap on the grid: every signal dies off exponentially

Two observables, each an arbitrary continuous function of all the links of one time slice, are put
half a box apart in time.  Their connected correlation is at most a constant times the square root
of the box defect, whatever the observables are.  Together with the one-box test this gives an
exponential decay law with one and the same rate for all signals.
-/

open MeasureTheory Finset

namespace Confine

set_option linter.unusedSectionVars false

section KernelGap

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [T2Space X]
  [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
  {μ : Measure X} [IsProbabilityMeasure μ]

/-- Two copies of a kernel, exchanged and combined with the sign `e`: its square norm. -/
lemma hs_swap {T : X → X → ℝ} (hT : KCont T) (hs' : ∀ x y, T x y = T y x) (m : ℕ) {e : ℝ}
    (he : e ^ 2 = 1) :
    ∫ z : (X × X) × (X × X), (pw μ T m z.1.1 z.2.1 * pw μ T m z.1.2 z.2.2
        + e * (pw μ T m z.1.1 z.2.2 * pw μ T m z.1.2 z.2.1)) ^ 2 ∂((μ.prod μ).prod (μ.prod μ))
      = 2 * ((∫ x, pw μ T (2 * m + 1) x x ∂μ) ^ 2 + e * ∫ x, pw μ T (4 * m + 3) x x ∂μ) := by
  have hc := two_cont (pw_cont (μ := μ) hT m)
  have h1 := hs_sec (swapAct μ) (pw_cont (μ := μ.prod μ) (two_cont hT) m)
    (pw_symm (two_cont hT) (two_symm hs') m) (pw_inv (swapAct μ) (two_cont hT) (swap_inv T) m)
    (swapWt_idem he) (swapWt_even e)
  rw [pw_add (two_cont hT), show m + m + 1 = 2 * m + 1 by ring, swap_tr hT,
    show 2 * (2 * m + 1) + 1 = 4 * m + 3 by ring,
    hs_prod (sec_cont _ (pw_cont (two_cont hT) m) _)] at h1
  have h2 : ∀ z : (X × X) × (X × X), sec (swapAct μ) (pw (μ.prod μ) (two T) m) (swapWt e) z.1 z.2
      = (pw μ T m z.1.1 z.2.1 * pw μ T m z.1.2 z.2.2
        + e * (pw μ T m z.1.1 z.2.2 * pw μ T m z.1.2 z.2.1)) / 2 := by
    intro z
    unfold sec
    rw [sum_zmod2, pw_two]
    have a0 : swapWt e 0 = 1 / 2 := by simp [swapWt]
    have a1 : swapWt e 1 = e / 2 := by simp [swapWt]
    rw [a0, a1, (swapAct μ).zero]
    have : (swapAct μ).r 1 z.2 = z.2.swap := by simp [swapAct]
    rw [this]
    simp only [two, Prod.fst_swap, Prod.snd_swap]
    ring
  simp_rw [h2, div_pow] at h1
  rw [integral_div] at h1
  linarith

/-- **Every signal dies off.**  `g` and `h` are observables on two slices `m+1` steps apart in a
closed chain of `2(m+1)` steps; `Z₂`, `Z₄` are the traces for `2(m+1)` and `4(m+1)` steps. -/
theorem corr_bound {T : X → X → ℝ} (hT : KCont T) (hs' : ∀ x y, T x y = T y x) (m : ℕ)
    {g h : X → ℝ} (hg : Continuous g) (hh : Continuous h) {Mg Mh : ℝ}
    (hMg : ∀ x, |g x| ≤ Mg) (hMh : ∀ x, |h x| ≤ Mh) {Z₂ Z₄ : ℝ}
    (hZ₂ : Z₂ = ∫ x, pw μ T (2 * m + 1) x x ∂μ) (hZ₄ : Z₄ = ∫ x, pw μ T (4 * m + 3) x x ∂μ) :
    |Z₂ * (∫ x, ∫ y, g x * h y * pw μ T m x y ^ 2 ∂μ ∂μ)
        - (∫ x, ∫ y, g x * pw μ T m x y ^ 2 ∂μ ∂μ) * (∫ x, ∫ y, h y * pw μ T m x y ^ 2 ∂μ ∂μ)|
      ≤ Mg * Mh * √(8 * Z₂ ^ 2 * (Z₂ ^ 2 - Z₄)) := by
  have hc := pw_cont (μ := μ) hT m
  have hsy := pw_symm (μ := μ) hT hs' m
  set S := pw μ T m with hS
  have hSc : ∀ {W : Type _} [TopologicalSpace W] {f k : W → X}, Continuous f → Continuous k →
      Continuous fun w => S (f w) (k w) := fun hf hk => hc.comp₂ hf hk
  have hM := hs_swap (μ := μ) hT hs' m (e := -1) (by norm_num)
  have hP := hs_swap (μ := μ) hT hs' m (e := 1) (by norm_num)
  rw [← hZ₂, ← hZ₄, ← hS] at hM hP
  have hZle : Z₄ ≤ Z₂ ^ 2 := by
    rw [hZ₂, hZ₄]; exact tr_double_le hT hs' m
  have hMg0 : 0 ≤ Mg := by
    obtain ⟨x⟩ : Nonempty X := by
      by_contra hne
      rw [not_nonempty_iff] at hne
      have := measure_univ (μ := μ)
      rw [Measure.eq_zero_of_isEmpty μ] at this
      simp at this
    exact (abs_nonneg _).trans (hMg x)
  have hMh0 : 0 ≤ Mh := by
    obtain ⟨x⟩ : Nonempty X := by
      by_contra hne
      rw [not_nonempty_iff] at hne
      have := measure_univ (μ := μ)
      rw [Measure.eq_zero_of_isEmpty μ] at this
      simp at this
    exact (abs_nonneg _).trans (hMh x)
  have hZ₂' : Z₂ = ∫ x, ∫ y, S x y ^ 2 ∂μ ∂μ := by
    rw [hZ₂, show 2 * m + 1 = m + m + 1 by ring, ← pw_add hT]
    unfold comp
    congr 1; ext x; congr 1; ext y
    rw [← hS, hsy y x]; ring
  -- the difference as one integral over two copies
  set M : (X × X) × (X × X) → ℝ := fun z =>
    S z.1.1 z.2.1 * S z.1.2 z.2.2 + (-1) * (S z.1.1 z.2.2 * S z.1.2 z.2.1) with hMd
  set P : (X × X) × (X × X) → ℝ := fun z =>
    S z.1.1 z.2.1 * S z.1.2 z.2.2 + 1 * (S z.1.1 z.2.2 * S z.1.2 z.2.1) with hPd
  have cM : Continuous M := by
    have := hSc (W := (X × X) × (X × X)) (f := fun z => z.1.1) (k := fun z => z.2.1)
      (by fun_prop) (by fun_prop)
    have := hSc (W := (X × X) × (X × X)) (f := fun z => z.1.2) (k := fun z => z.2.2)
      (by fun_prop) (by fun_prop)
    have := hSc (W := (X × X) × (X × X)) (f := fun z => z.1.1) (k := fun z => z.2.2)
      (by fun_prop) (by fun_prop)
    have := hSc (W := (X × X) × (X × X)) (f := fun z => z.1.2) (k := fun z => z.2.1)
      (by fun_prop) (by fun_prop)
    fun_prop
  have cP : Continuous P := by
    have := hSc (W := (X × X) × (X × X)) (f := fun z => z.1.1) (k := fun z => z.2.1)
      (by fun_prop) (by fun_prop)
    have := hSc (W := (X × X) × (X × X)) (f := fun z => z.1.2) (k := fun z => z.2.2)
      (by fun_prop) (by fun_prop)
    have := hSc (W := (X × X) × (X × X)) (f := fun z => z.1.1) (k := fun z => z.2.2)
      (by fun_prop) (by fun_prop)
    have := hSc (W := (X × X) × (X × X)) (f := fun z => z.1.2) (k := fun z => z.2.1)
      (by fun_prop) (by fun_prop)
    fun_prop
  set π := (μ.prod μ).prod (μ.prod μ) with hπ
  have c1 : Continuous fun z : (X × X) × (X × X) => g z.1.1 * h z.2.1 := by fun_prop
  have hJ : ∫ z, M z * ((g z.1.1 * h z.2.1) * P z) ∂π
      = Z₂ * (∫ x, ∫ y, g x * h y * S x y ^ 2 ∂μ ∂μ)
        - (∫ x, ∫ y, g x * S x y ^ 2 ∂μ ∂μ) * (∫ x, ∫ y, h y * S x y ^ 2 ∂μ ∂μ) := by
    have e : ∀ z : (X × X) × (X × X), M z * ((g z.1.1 * h z.2.1) * P z)
        = (g z.1.1 * h z.2.1 * S z.1.1 z.2.1 ^ 2) * S z.1.2 z.2.2 ^ 2
          - (h z.2.1 * S z.1.2 z.2.1 ^ 2) * (g z.1.1 * S z.1.1 z.2.2 ^ 2) := by
      intro z; simp only [hMd, hPd]; ring
    have k1 := hSc (W := (X × X) × (X × X)) (f := fun z => z.1.1) (k := fun z => z.2.1)
      (by fun_prop) (by fun_prop)
    have k2 := hSc (W := (X × X) × (X × X)) (f := fun z => z.1.2) (k := fun z => z.2.2)
      (by fun_prop) (by fun_prop)
    have k3 := hSc (W := (X × X) × (X × X)) (f := fun z => z.1.1) (k := fun z => z.2.2)
      (by fun_prop) (by fun_prop)
    have k4 := hSc (W := (X × X) × (X × X)) (f := fun z => z.1.2) (k := fun z => z.2.1)
      (by fun_prop) (by fun_prop)
    have i1 : Integrable (fun z : (X × X) × (X × X) =>
        (g z.1.1 * h z.2.1 * S z.1.1 z.2.1 ^ 2) * S z.1.2 z.2.2 ^ 2) π :=
      integrable_of_cont (by fun_prop)
    have i2 : Integrable (fun z : (X × X) × (X × X) =>
        (h z.2.1 * S z.1.2 z.2.1 ^ 2) * (g z.1.1 * S z.1.1 z.2.2 ^ 2)) π :=
      integrable_of_cont (by fun_prop)
    simp_rw [e]
    rw [integral_sub i1 i2, hπ, integral_prod _ i1, integral_prod _ i2]
    have j1 : ∀ p : X × X, ∫ q : X × X, (g p.1 * h q.1 * S p.1 q.1 ^ 2) * S p.2 q.2 ^ 2 ∂(μ.prod μ)
        = (∫ y, g p.1 * h y * S p.1 y ^ 2 ∂μ) * ∫ y, S p.2 y ^ 2 ∂μ := fun p =>
      integral_prod_mul (fun y => g p.1 * h y * S p.1 y ^ 2) (fun y => S p.2 y ^ 2)
    have j2 : ∀ p : X × X, ∫ q : X × X, (h q.1 * S p.2 q.1 ^ 2) * (g p.1 * S p.1 q.2 ^ 2) ∂(μ.prod μ)
        = (∫ y, g p.1 * S p.1 y ^ 2 ∂μ) * ∫ y, h y * S p.2 y ^ 2 ∂μ := fun p => by
      rw [mul_comm]
      exact integral_prod_mul (fun y => h y * S p.2 y ^ 2) (fun y => g p.1 * S p.1 y ^ 2)
    simp_rw [j1, j2]
    rw [integral_prod_mul (fun x => ∫ y, g x * h y * S x y ^ 2 ∂μ) (fun x => ∫ y, S x y ^ 2 ∂μ),
      integral_prod_mul (fun x => ∫ y, g x * S x y ^ 2 ∂μ) (fun x => ∫ y, h y * S x y ^ 2 ∂μ),
      ← hZ₂']
    ring
  have hcs := sq_integral_mul_le (μ := π) cM (c1.mul cP)
  simp only [Pi.mul_apply] at hcs
  rw [hJ] at hcs
  have hb : ∫ z, ((g z.1.1 * h z.2.1) * P z) ^ 2 ∂π ≤ (Mg * Mh) ^ 2 * ∫ z, P z ^ 2 ∂π := by
    rw [← integral_const_mul]
    refine integral_mono (integrable_of_cont ((c1.mul cP).pow 2))
      (integrable_of_cont (continuous_const.mul (cP.pow 2))) fun z => ?_
    simp only [mul_pow]
    refine mul_le_mul_of_nonneg_right ?_ (sq_nonneg _)
    have a1 : g z.1.1 ^ 2 ≤ Mg ^ 2 := sq_le_sq' (abs_le.mp (hMg _)).1 (abs_le.mp (hMg _)).2
    have a2 : h z.2.1 ^ 2 ≤ Mh ^ 2 := sq_le_sq' (abs_le.mp (hMh _)).1 (abs_le.mp (hMh _)).2
    exact mul_le_mul a1 a2 (sq_nonneg _) (sq_nonneg _)
  rw [← Real.sqrt_sq_eq_abs]
  have hfin : (Z₂ * (∫ x, ∫ y, g x * h y * S x y ^ 2 ∂μ ∂μ)
        - (∫ x, ∫ y, g x * S x y ^ 2 ∂μ ∂μ) * (∫ x, ∫ y, h y * S x y ^ 2 ∂μ ∂μ)) ^ 2
      ≤ (Mg * Mh) ^ 2 * (8 * Z₂ ^ 2 * (Z₂ ^ 2 - Z₄)) := by
    have hM' : ∫ z, M z ^ 2 ∂π = 2 * (Z₂ ^ 2 + -1 * Z₄) := hM
    have hP' : ∫ z, P z ^ 2 ∂π = 2 * (Z₂ ^ 2 + 1 * Z₄) := hP
    refine hcs.trans ?_
    rw [hM']
    refine (mul_le_mul_of_nonneg_left hb (by linarith)).trans ?_
    rw [hP']
    have : 2 * (Z₂ ^ 2 + 1 * Z₄) ≤ 4 * Z₂ ^ 2 := by linarith
    calc 2 * (Z₂ ^ 2 + -1 * Z₄) * ((Mg * Mh) ^ 2 * (2 * (Z₂ ^ 2 + 1 * Z₄)))
        ≤ 2 * (Z₂ ^ 2 + -1 * Z₄) * ((Mg * Mh) ^ 2 * (4 * Z₂ ^ 2)) :=
          mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left this (sq_nonneg _)) (by linarith)
      _ = (Mg * Mh) ^ 2 * (8 * Z₂ ^ 2 * (Z₂ ^ 2 - Z₄)) := by ring
  refine (Real.sqrt_le_sqrt hfin).trans (le_of_eq ?_)
  rw [Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq (mul_nonneg hMg0 hMh0)]

end KernelGap

section BoxGap

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  {μG : Measure G} [IsProbabilityMeasure μG]

/-- all the links inside the time slice `t` -/
def slice {a b c d : ℕ} (U : Site a b c d × Fin 4 → G) (t : Fin a) :
    (Fin b × Fin c × Fin d) × Fin 3 → G := fun p => U ((t, p.1), p.2.succ)

/-- the mean value of an observable in the (untwisted) box -/
noncomputable def boxMean (μG : Measure G) (s : G → ℝ) (a b c d : ℕ)
    (O : (Site a b c d × Fin 4 → G) → ℝ) : ℝ :=
  (∫ U : Site a b c d × Fin 4 → G, O U *
      Real.exp (act (tsh a b c d) s (ttw a b c d 1) U) ∂(Measure.pi fun _ => μG))
    / torZ μG s 1 a b c d

lemma slice_slices (s : G → ℝ) (n b c d : ℕ) (t t' : Fin (n + 1))
    (F H : ((Fin b × Fin c × Fin d) × Fin 3 → G) → ℝ) :
    ∫ U : Site (n + 1) b c d × Fin 4 → G, (F (slice U t) * H (slice U t')) *
        Real.exp (act (tsh (n + 1) b c d) s (ttw (n + 1) b c d 1) U)
        ∂(Measure.pi fun _ => μG)
      = ∫ U : (Fin (n + 1) × (Fin b × Fin c × Fin d)) × Option (Fin 3) → G,
        (F (slicesOf n U t) * H (slicesOf n U t')) *
        Real.exp (act (slSh n (sh3 b c d)) s (slTw n (fun _ _ _ => 1) (fun _ _ => 1)) U)
        ∂(Measure.pi fun _ => μG) := by
  refine obs_congr (μG := μG) (Equiv.refl _) dir0 ?_ ?_
    (fun U : (Fin (n + 1) × (Fin b × Fin c × Fin d)) × Option (Fin 3) → G =>
      F (slicesOf n U t) * H (slicesOf n U t'))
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

lemma slice_trace {s : G → ℝ} (hs : Continuous s) (hsi : ∀ g, s g⁻¹ = s g) (r m b c d : ℕ)
    {F H : ((Fin b × Fin c × Fin d) × Fin 3 → G) → ℝ} (hF : Continuous F) (hH : Continuous H) :
    ∫ U : Site (r + 1 + m + 1) b c d × Fin 4 → G,
        (F (slice U 0) * H (slice U ⟨r + 1, by omega⟩)) *
        Real.exp (act (tsh (r + 1 + m + 1) b c d) s (ttw (r + 1 + m + 1) b c d 1) U)
        ∂(Measure.pi fun _ => μG)
      = ∫ x, F x * ∫ x', pw (Measure.pi fun _ => μG)
          (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) r x x' *
          (H x' * pw (Measure.pi fun _ => μG)
            (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) m x' x)
          ∂(Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
          ∂(Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG) := by
  rw [slice_slices]
  have h1 : ∀ x : (Fin b × Fin c × Fin d) × Fin 3 → G,
      cshift (fun _ _ => (1 : G)) x = x := by
    intro x; ext p; simp [cshift]
  have hO : Continuous fun a : Fin (r + 1 + m + 1) → (Fin b × Fin c × Fin d) × Fin 3 → G =>
      F (a 0) * H (a ⟨r + 1, by omega⟩) :=
    (hF.comp (continuous_apply _)).mul (hH.comp (continuous_apply _))
  have hsl := obs_sliced (μG := μG) (r + 1 + m) (sh3 b c d) hs hsi (fun _ _ _ => 1)
    (ζ := fun _ _ => 1) (by simp) (by intro a; rw [h1]) hO
  simp only [h1] at hsl
  rw [hsl]
  exact closed_chain_two (μ := Measure.pi fun _ => μG)
    (transfer_cont (μG := μG) (sh3 b c d) hs (fun _ _ _ => 1)) hF hH r m

/-- the untwisted partition function as a trace -/
lemma torZ_trace_one [μG.IsMulLeftInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsi : ∀ g, s g⁻¹ = s g) (n b c d : ℕ) :
    torZ μG s 1 (n + 1) b c d
      = ∫ x, pw (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
          (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) n x x ∂(Measure.pi fun _ => μG) := by
  have h := torZ_eq_trace0 (μG := μG) hs hsi 1 (z := 1) (by simp) (by simp) n b c d 0
  rw [zp_zero] at h
  rw [h]
  unfold twTr
  refine integral_congr_ae (Filter.Eventually.of_forall fun x => ?_)
  exact congrArg _ (CycAct.zero _ x)

/-- **All signals die off together.**  In a box of time extent `2t` let `F` be any continuous
function of the links of slice `0` and `H` any continuous function of the links of slice `t`.  Their
connected correlation is at most `3 MF MH √(1 - Z(4t)/Z(2t)²)`. -/
theorem corr_le [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {t : ℕ} (ht : 0 < t) (b c d : ℕ)
    {F H : ((Fin b × Fin c × Fin d) × Fin 3 → G) → ℝ} (hF : Continuous F) (hH : Continuous H)
    {MF MH : ℝ} (hMF : ∀ x, |F x| ≤ MF) (hMH : ∀ x, |H x| ≤ MH) :
    |boxMean μG s (2 * t) b c d
          (fun U => F (slice U ⟨0, by omega⟩) * H (slice U ⟨t, by omega⟩))
        - boxMean μG s (2 * t) b c d (fun U => F (slice U ⟨0, by omega⟩))
          * boxMean μG s (2 * t) b c d (fun U => H (slice U ⟨t, by omega⟩))|
      ≤ 3 * MF * MH *
        √(1 - torZ μG s 1 (2 * (2 * t)) b c d / torZ μG s 1 (2 * t) b c d ^ 2) := by
  obtain ⟨m, rfl⟩ : ∃ m, t = m + 1 := ⟨t - 1, by omega⟩
  have hTc := transfer_cont (μG := μG) (sh3 b c d) hs (fun _ _ _ => (1:G))
  have hTs := transfer_symm (μG := μG) (sh3 b c d) hsc hsi (fun _ _ _ => (1:G))
  have hsym := pw_symm (μ := Measure.pi fun _ => μG) hTc hTs m
  have hMF0 : 0 ≤ MF := (abs_nonneg _).trans (hMF 1)
  have hMH0 : 0 ≤ MH := (abs_nonneg _).trans (hMH 1)
  have e2 : torZ μG s 1 (2 * (m + 1)) b c d
      = ∫ x, pw (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
          (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) (2 * m + 1) x x
          ∂(Measure.pi fun _ => μG) := torZ_trace_one hs hsi (2 * m + 1) b c d
  have e4 : torZ μG s 1 (2 * (2 * (m + 1))) b c d
      = ∫ x, pw (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
          (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) (4 * m + 3) x x
          ∂(Measure.pi fun _ => μG) := by
    rw [show 2 * (2 * (m + 1)) = (4 * m + 3) + 1 by ring]
    exact torZ_trace_one (μG := μG) hs hsi (4 * m + 3) b c d
  have key := corr_bound (μ := Measure.pi fun _ => μG) hTc hTs m hF hH hMF hMH e2 e4
  have hZ : 0 < torZ μG s 1 (2 * (m + 1)) b c d := torZ_pos hs 1 _ b c d
  -- the three means as traces
  have gen : ∀ {F H : ((Fin b × Fin c × Fin d) × Fin 3 → G) → ℝ}, Continuous F → Continuous H →
      ∀ (a : ℕ) (_ : a = m + 1 + m + 1) (h0 : 0 < a) (h1 : m + 1 < a),
      ∫ U : Site a b c d × Fin 4 → G, (F (slice U ⟨0, h0⟩) * H (slice U ⟨m + 1, h1⟩)) *
        Real.exp (act (tsh a b c d) s (ttw a b c d 1) U) ∂(Measure.pi fun _ => μG)
      = ∫ x, ∫ x', F x * H x' * pw (Measure.pi fun _ => μG)
          (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) m x x' ^ 2
          ∂(Measure.pi fun _ => μG) ∂(Measure.pi fun _ => μG) := by
    intro F H hF hH a ha h0 h1
    subst ha
    refine (slice_trace hs hsi m m b c d hF hH).trans ?_
    congr 1; ext x
    rw [← integral_const_mul]
    congr 1; ext x'
    rw [hsym x' x]; ring
  have m1 := gen hF hH (2 * (m + 1)) (by ring) (by omega) (by omega)
  have m2 := gen hF (continuous_const (y := (1:ℝ))) (2 * (m + 1)) (by ring) (by omega) (by omega)
  have m3 := gen (continuous_const (y := (1:ℝ))) hH (2 * (m + 1)) (by ring) (by omega) (by omega)
  simp only [mul_one, one_mul] at m2 m3
  unfold boxMean
  rw [m1, m2, m3]
  set Z := torZ μG s 1 (2 * (m + 1)) b c d with hZd
  set Z4 := torZ μG s 1 (2 * (2 * (m + 1))) b c d with hZ4d
  have e : ∀ A B C : ℝ, A / Z - B / Z * (C / Z) = (Z * A - B * C) / Z ^ 2 := by
    intro A B C; field_simp
  rw [e, abs_div, abs_of_pos (pow_pos hZ 2), div_le_iff₀ (pow_pos hZ 2)]
  refine key.trans ?_
  have h1 : 8 * Z ^ 2 * (Z ^ 2 - Z4) = 8 * ((Z ^ 2) ^ 2 * (1 - Z4 / Z ^ 2)) := by
    field_simp
  have h8 : √8 ≤ 3 := by
    rw [show (3:ℝ) = √(3 ^ 2) by rw [Real.sqrt_sq (by norm_num)]]
    exact Real.sqrt_le_sqrt (by norm_num)
  rw [h1, Real.sqrt_mul (by norm_num), Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq (sq_nonneg _)]
  have h9 : 0 ≤ Z ^ 2 * √(1 - Z4 / Z ^ 2) := by positivity
  calc MF * MH * (√8 * (Z ^ 2 * √(1 - Z4 / Z ^ 2)))
      ≤ MF * MH * (3 * (Z ^ 2 * √(1 - Z4 / Z ^ 2))) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right h8 h9) (mul_nonneg hMF0 hMH0)
    _ = 3 * MF * MH * √(1 - Z4 / Z ^ 2) * Z ^ 2 := by ring

/-- the box defect falls doubly exponentially once one box has passed -/
theorem boxDefect_pow (μG : Measure G) [IsProbabilityMeasure μG] [μG.IsMulLeftInvariant]
    [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (hbox : boxDefect μG s L < 1 / 50) (j : ℕ) :
    0 ≤ boxDefect μG s L ∧ 0 ≤ boxDefect μG s (2 ^ j * L) ∧
      50 * boxDefect μG s (2 ^ j * L) ≤ (50 * boxDefect μG s L) ^ 2 ^ j := by
  set F := boxes μG hs hsc hsi 1 (z := 1) (by simp) (by simp) with hF
  have hev : Ev L := by
    obtain ⟨m, rfl⟩ := hL
    exact ⟨m - 1, by omega⟩
  have hD : ∀ L, F.D L = boxDefect μG s L := by
    intro L
    simp only [BoxFamily.D, BoxFamily.x, hF, boxes, boxDefect, zp_zero]
  rw [← hD, ← hD]
  exact ⟨F.D_nonneg hev, F.D_nonneg (hev.pow j), F.D_pow hev (by rw [hD]; exact hbox.le) j⟩

/-- **One good box gives a mass gap on the grid.**  If for one even size `L` the box test number is
below `1/50`, there is a rate `m > 0` such that for every time `t` with `2t = 2^j L`, in the box of
time extent `2t` and width `4t` in all three directions, any two observables `F` (links at time `0`)
and `H` (links at time `t`) have a connected correlation of at most `MF MH exp(-m t)`.  No signal of
any kind lives longer than `1/m` grid steps: nothing in the box is weightless. -/
theorem one_box_gap (μG : Measure G) [IsProbabilityMeasure μG] [μG.IsMulLeftInvariant]
    [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (hbox : boxDefect μG s L < 1 / 50) :
    ∃ m : ℝ, 0 < m ∧ ∀ (j t : ℕ) (_ : 2 * t = 2 ^ j * L) (ht : 0 < t)
      {F H : ((Fin (2 * (2 * t)) × Fin (2 * (2 * t)) × Fin (2 * (2 * t))) × Fin 3 → G) → ℝ},
      Continuous F → Continuous H →
      ∀ {MF MH : ℝ}, (∀ x, |F x| ≤ MF) → (∀ x, |H x| ≤ MH) →
      |boxMean μG s (2 * t) (2 * (2 * t)) (2 * (2 * t)) (2 * (2 * t))
            (fun U => F (slice U ⟨0, by omega⟩) * H (slice U ⟨t, by omega⟩))
          - boxMean μG s (2 * t) (2 * (2 * t)) (2 * (2 * t)) (2 * (2 * t))
              (fun U => F (slice U ⟨0, by omega⟩))
            * boxMean μG s (2 * t) (2 * (2 * t)) (2 * (2 * t)) (2 * (2 * t))
              (fun U => H (slice U ⟨t, by omega⟩))|
        ≤ MF * MH * Real.exp (-(m * t)) := by
  set ρ := max (50 * boxDefect μG s L) (1 / 2) with hρ
  have hρ1 : ρ < 1 := max_lt (by linarith) (by norm_num)
  have hρ0 : 0 < ρ := lt_of_lt_of_le (by norm_num) (le_max_right _ _)
  have hlog : 0 < -Real.log ρ := by linarith [Real.log_neg hρ0 hρ1]
  have hL' : (0:ℝ) < L := Nat.cast_pos.mpr hL0
  refine ⟨-Real.log ρ / L, div_pos hlog hL', ?_⟩
  intro j t hj ht F H hF hH MF MH hMF hMH
  have hMF0 : 0 ≤ MF := (abs_nonneg _).trans (hMF 1)
  have hMH0 : 0 ≤ MH := (abs_nonneg _).trans (hMH 1)
  refine (corr_le hs hsc hsi ht _ _ _ hF hH hMF hMH).trans ?_
  have h1 : 1 - torZ μG s 1 (2 * (2 * t)) (2 * (2 * t)) (2 * (2 * t)) (2 * (2 * t))
      / torZ μG s 1 (2 * t) (2 * (2 * t)) (2 * (2 * t)) (2 * (2 * t)) ^ 2
      = boxDefect μG s (2 ^ j * L) := by rw [← hj]; rfl
  rw [h1]
  obtain ⟨h0, h2, h3⟩ := boxDefect_pow μG hs hsc hsi hL hL0 hbox j
  have h4 : (50 * boxDefect μG s L) ^ 2 ^ j ≤ ρ ^ 2 ^ j :=
    pow_le_pow_left₀ (by positivity) (le_max_left _ _) _
  have h5 : 9 * boxDefect μG s (2 ^ j * L) ≤ ρ ^ 2 ^ j := by linarith
  have h6 : 3 * √(boxDefect μG s (2 ^ j * L)) ≤ √(ρ ^ 2 ^ j) := by
    rw [show (3:ℝ) = √9 by rw [show (9:ℝ) = 3 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)],
      ← Real.sqrt_mul (by norm_num)]
    exact Real.sqrt_le_sqrt h5
  have h7 : √(ρ ^ 2 ^ j) = Real.exp (-(-Real.log ρ / L * t)) := by
    have e1 : ρ ^ 2 ^ j = Real.exp ((2 ^ j : ℕ) * Real.log ρ) := by
      rw [Real.exp_natCast_mul, Real.exp_log hρ0]
    rw [e1, ← Real.exp_half]
    congr 1
    have e2 : (2:ℝ) * t = 2 ^ j * L := by exact_mod_cast hj
    have e3 : (t:ℝ) = 2 ^ j * L / 2 := by linarith
    rw [e3]; push_cast
    field_simp
  calc 3 * MF * MH * √(boxDefect μG s (2 ^ j * L))
      = MF * MH * (3 * √(boxDefect μG s (2 ^ j * L))) := by ring
    _ ≤ MF * MH * √(ρ ^ 2 ^ j) := mul_le_mul_of_nonneg_left h6 (mul_nonneg hMF0 hMH0)
    _ = MF * MH * Real.exp (-(-Real.log ρ / L * t)) := by rw [h7]

end BoxGap

/-- **Color: one good box gives a mass gap on the grid**, for `SU(n)` with Wilson's action. -/
theorem SU_one_box_gap (n : ℕ) [NeZero n] (β : ℝ) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (hbox : boxDefect (haarSU n) (wilson n β) L < 1 / 50) :
    ∃ m : ℝ, 0 < m ∧ ∀ (j t : ℕ) (_ : 2 * t = 2 ^ j * L) (ht : 0 < t)
      {F H : ((Fin (2 * (2 * t)) × Fin (2 * (2 * t)) × Fin (2 * (2 * t))) × Fin 3 → SU n) → ℝ},
      Continuous F → Continuous H →
      ∀ {MF MH : ℝ}, (∀ x, |F x| ≤ MF) → (∀ x, |H x| ≤ MH) →
      |boxMean (haarSU n) (wilson n β) (2 * t) (2 * (2 * t)) (2 * (2 * t)) (2 * (2 * t))
            (fun U => F (slice U ⟨0, by omega⟩) * H (slice U ⟨t, by omega⟩))
          - boxMean (haarSU n) (wilson n β) (2 * t) (2 * (2 * t)) (2 * (2 * t)) (2 * (2 * t))
              (fun U => F (slice U ⟨0, by omega⟩))
            * boxMean (haarSU n) (wilson n β) (2 * t) (2 * (2 * t)) (2 * (2 * t)) (2 * (2 * t))
              (fun U => H (slice U ⟨t, by omega⟩))|
        ≤ MF * MH * Real.exp (-(m * t)) :=
  one_box_gap (haarSU n) (wilson_cont n β) (wilson_class n β) (wilson_inv n β) hL hL0 hbox

end Confine
