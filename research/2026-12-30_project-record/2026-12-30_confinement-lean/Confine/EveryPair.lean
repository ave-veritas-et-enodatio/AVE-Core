import Confine.EverySignal
import Confine.Explicit
import Confine.PairSU

/-!
# One good box: a lone phase and its return, at every distance

The chain is split into the balanced part, which does not see a phase shift, and the lone part, whose
weight the area law makes small.  An observable that averages to zero over the phase shifts needs the
lone part at least once.
-/

open MeasureTheory Finset

namespace Confine

set_option linter.unusedSectionVars false

section LoneSector

variable {N : ℕ} [NeZero N]

/-- the weights of the balanced part: the average over all phase shifts -/
noncomputable def wB (N : ℕ) : ZMod N → ℝ := fun _ => 1 / N

/-- the weights of the lone-phase part: everything but the average -/
noncomputable def wL (N : ℕ) : ZMod N → ℝ := fun k => (if k = 0 then 1 else 0) - 1 / N

lemma wB_idem (j : ZMod N) : ∑ k, wB N k * wB N (j - k) = wB N j := by
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne N)
  simp [wB]; field_simp

lemma wL_idem (j : ZMod N) : ∑ k, wL N k * wL N (j - k) = wL N j := by
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne N)
  have hcard : ∑ _k : ZMod N, (1 : ℝ) = N := by simp
  have e : ∀ k, wL N k * wL N (j - k) = (if k = 0 then (if j = 0 then (1:ℝ) else 0) else 0)
      - 1 / N * (if k = 0 then 1 else 0) - 1 / N * (if k = j then 1 else 0)
      + 1 / N * (1 / N) * 1 := by
    intro k
    simp only [wL]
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
  simp only [Finset.sum_ite_eq', Finset.mem_univ, ite_true, wL]
  field_simp
  ring

lemma wB_even (k : ZMod N) : wB N (-k) = wB N k := rfl

lemma wL_even (k : ZMod N) : wL N (-k) = wL N k := by simp [wL]

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [T2Space X]
  [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
  {μ : Measure X} [IsProbabilityMeasure μ]

/-- a kernel is the sum of its balanced and its lone part -/
lemma sec_split (ρ : CycAct N μ) (S : X → X → ℝ) (x y : X) :
    S x y = sec ρ S (wB N) x y + sec ρ S (wL N) x y := by
  simp only [sec, ← Finset.sum_add_distrib, ← add_mul, wB, wL]
  simp [ρ.zero]

/-- the balanced part does not see a phase shift -/
lemma sec_wB_shift (ρ : CycAct N μ) (S : X → X → ℝ) (k : ZMod N) (x y : X) :
    sec ρ S (wB N) x (ρ.r k y) = sec ρ S (wB N) x y := by
  simp only [sec, wB]
  rw [← Finset.mul_sum, ← Finset.mul_sum]
  congr 1
  rw [← Equiv.sum_comp (Equiv.addRight k) (fun j => S x (ρ.r j y))]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [Equiv.coe_addRight, ρ.add]

/-- square norm of a power of a symmetric kernel -/
lemma hs_pw {T : X → X → ℝ} (hT : KCont T) (hs' : ∀ x y, T x y = T y x) (n : ℕ) :
    hs μ (pw μ T n) = ∫ x, pw μ T (2 * n + 1) x x ∂μ := by
  rw [show 2 * n + 1 = n + n + 1 by ring, ← pw_add hT]
  unfold hs comp
  congr 1; ext x; congr 1; ext y
  rw [pw_symm hT hs' n y x, sq]

/-- **A lone phase and its return, at every distance, in one box.**  A closed chain of `4c` links,
`c = e+1`, with two observables `r+1 ≤ 2c` links apart, the second of which averages to zero over
the phase shifts.  `Q₄`, `Q₂` bound the lone-phase weights for `4c` and `2c` links. -/
theorem pair_everywhere (ρ : CycAct N μ) {T : X → X → ℝ} (hT : KCont T)
    (hs' : ∀ x y, T x y = T y x) (hi : Inv ρ T) {g h : X → ℝ} (hg : Continuous g)
    (hh : Continuous h) {Mg Mh : ℝ} (hMg0 : 0 ≤ Mg) (hMh0 : 0 ≤ Mh) (hMg : ∀ x, |g x| ≤ Mg)
    (hMh : ∀ x, |h x| ≤ Mh) (hbal : ∀ y, ∑ k, h (ρ.r k y) = 0)
    {e r m : ℕ} (hrm : r + 1 + (m + 1) = 4 * (e + 1)) (hr : r + 1 ≤ 2 * (e + 1))
    {Z₄ Z₂ Q₄ Q₂ : ℝ} (hZ₄ : ∫ x, pw μ T (4 * e + 3) x x ∂μ ≤ Z₄)
    (hZ₂ : ∫ x, pw μ T (2 * e + 1) x x ∂μ ≤ Z₂)
    (hB₄ : ∑ k, wB N k * twTr ρ (pw μ T (4 * e + 3)) k ≤ Z₄)
    (hQ₄ : ∑ k, wL N k * twTr ρ (pw μ T (4 * e + 3)) k ≤ Q₄)
    (hQ₂ : ∑ k, wL N k * twTr ρ (pw μ T (2 * e + 1)) k ≤ Q₂) :
    |∫ x, ∫ y, g x * h y * (pw μ T r x y * pw μ T m y x) ∂μ ∂μ|
      ≤ Mg * Mh * (Q₄ ^ (((r + 1 : ℕ) : ℝ) / (4 * (e + 1 : ℕ) : ℝ))
            * Z₄ ^ (1 / 2 - ((r + 1 : ℕ) : ℝ) / (4 * (e + 1 : ℕ) : ℝ)) * Z₂)
        + Mg * Mh * (Z₄ ^ (((r + 1 : ℕ) : ℝ) / (4 * (e + 1 : ℕ) : ℝ))
            * Q₄ ^ (1 / 2 - ((r + 1 : ℕ) : ℝ) / (4 * (e + 1 : ℕ) : ℝ)) * Q₂) := by
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne N)
  set P := sec ρ T (wB N) with hP
  set L := sec ρ T (wL N) with hL
  have cP : KCont P := sec_cont ρ hT _
  have cL : KCont L := sec_cont ρ hT _
  have sP : ∀ x y, P x y = P y x := sec_symm ρ hs' hi wB_even
  have sL : ∀ x y, L x y = L y x := sec_symm ρ hs' hi wL_even
  have pP : ∀ n, pw μ P n = sec ρ (pw μ T n) (wB N) := pw_sec ρ hT hi wB_idem
  have pL : ∀ n, pw μ L n = sec ρ (pw μ T n) (wL N) := pw_sec ρ hT hi wL_idem
  have U1 : hs μ (pw μ L (2 * e + 1)) ≤ Q₄ := by
    rw [hL, hs_pw_sec ρ hT hs' hi wL_idem wL_even, show 2 * (2 * e + 1) + 1 = 4 * e + 3 by ring]
    exact hQ₄
  have U2 : hs μ (pw μ T (2 * e + 1)) ≤ Z₄ := by
    rw [hs_pw hT hs', show 2 * (2 * e + 1) + 1 = 4 * e + 3 by ring]; exact hZ₄
  have U3 : hs μ (pw μ P (2 * e + 1)) ≤ Z₄ := by
    rw [hP, hs_pw_sec ρ hT hs' hi wB_idem wB_even, show 2 * (2 * e + 1) + 1 = 4 * e + 3 by ring]
    exact hB₄
  have W1 : hs μ (pw μ T e) ≤ Z₂ := by rw [hs_pw hT hs']; exact hZ₂
  have W2 : hs μ (pw μ L e) ≤ Q₂ := by
    rw [hL, hs_pw_sec ρ hT hs' hi wL_idem wL_even]; exact hQ₂
  have J1 := long_chain (μ := μ) cL hT sL hs' hg hh hMg0 hMh0 hMg hMh hrm hr U1 U2 W1
  have J2 := long_chain (μ := μ) cP cL sP sL hg hh hMg0 hMh0 hMg hMh hrm hr U3 U1 W2
  have cT : ∀ n, KCont (pw μ T n) := fun n => pw_cont hT n
  have cPn : ∀ n, KCont (pw μ P n) := fun n => pw_cont cP n
  have cLn : ∀ n, KCont (pw μ L n) := fun n => pw_cont cL n
  -- the balanced part drops out
  have hzero : ∀ x, ∫ y, h y * (pw μ P r x y * pw μ P m y x) ∂μ = 0 := by
    intro x
    have hf : Continuous fun y => h y * (pw μ P r x y * pw μ P m y x) :=
      hh.mul (((cPn r).comp₂ (by fun_prop) (by fun_prop)).mul
        ((cPn m).comp₂ (by fun_prop) (by fun_prop)))
    have s1 : ∀ k y, pw μ P r x (ρ.r k y) = pw μ P r x y := by
      intro k y; rw [pP]; exact sec_wB_shift ρ _ k x y
    have s2 : ∀ k y, pw μ P m (ρ.r k y) x = pw μ P m y x := by
      intro k y
      rw [pw_symm cP sP m (ρ.r k y) x, pw_symm cP sP m y x, pP]
      exact sec_wB_shift ρ _ k x y
    have h1 : ∀ k, ∫ y, h (ρ.r k y) * (pw μ P r x y * pw μ P m y x) ∂μ
        = ∫ y, h y * (pw μ P r x y * pw μ P m y x) ∂μ := by
      intro k
      rw [← integral_shift ρ k hf]
      congr 1; ext y; rw [s1, s2]
    have h2 : ∑ k, ∫ y, h (ρ.r k y) * (pw μ P r x y * pw μ P m y x) ∂μ = 0 := by
      rw [← integral_finsetSum]
      · simp_rw [← Finset.sum_mul, hbal, zero_mul]; simp
      · intro k _
        exact integrable_of_cont ((hh.comp (ρ.cont k)).mul
          (((cPn r).comp₂ (by fun_prop) (by fun_prop)).mul
            ((cPn m).comp₂ (by fun_prop) (by fun_prop))))
    simp_rw [h1] at h2
    rw [Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul] at h2
    exact (mul_eq_zero.mp h2).resolve_left hN0
  have split : ∀ x y, pw μ T r x y * pw μ T m y x
      = pw μ L r x y * pw μ T m y x + pw μ P r x y * pw μ L m y x
        + pw μ P r x y * pw μ P m y x := by
    intro x y
    have a1 : pw μ T r x y = pw μ P r x y + pw μ L r x y := by
      rw [pP, pL]; exact sec_split ρ _ x y
    have a2 : pw μ T m y x = pw μ P m y x + pw μ L m y x := by
      rw [pP, pL]; exact sec_split ρ _ y x
    rw [a1]
    nth_rewrite 1 [a2]
    rw [a2]; ring
  have c1 : Continuous fun p : X × X => g p.1 * h p.2 * (pw μ L r p.1 p.2 * pw μ T m p.2 p.1) :=
    ((hg.comp continuous_fst).mul (hh.comp continuous_snd)).mul
      (((cLn r).comp₂ (by fun_prop) (by fun_prop)).mul ((cT m).comp₂ (by fun_prop) (by fun_prop)))
  have c2 : Continuous fun p : X × X => g p.1 * h p.2 * (pw μ P r p.1 p.2 * pw μ L m p.2 p.1) :=
    ((hg.comp continuous_fst).mul (hh.comp continuous_snd)).mul
      (((cPn r).comp₂ (by fun_prop) (by fun_prop)).mul ((cLn m).comp₂ (by fun_prop) (by fun_prop)))
  have c3 : Continuous fun p : X × X => g p.1 * h p.2 * (pw μ P r p.1 p.2 * pw μ P m p.2 p.1) :=
    ((hg.comp continuous_fst).mul (hh.comp continuous_snd)).mul
      (((cPn r).comp₂ (by fun_prop) (by fun_prop)).mul ((cPn m).comp₂ (by fun_prop) (by fun_prop)))
  have hsum : ∫ x, ∫ y, g x * h y * (pw μ T r x y * pw μ T m y x) ∂μ ∂μ
      = (∫ x, ∫ y, g x * h y * (pw μ L r x y * pw μ T m y x) ∂μ ∂μ)
        + ∫ x, ∫ y, g x * h y * (pw μ P r x y * pw μ L m y x) ∂μ ∂μ := by
    rw [← integral_add
      (integrable_of_cont (cont_integral (F := fun x y => g x * h y *
        (pw μ L r x y * pw μ T m y x)) c1))
      (integrable_of_cont (cont_integral (F := fun x y => g x * h y *
        (pw μ P r x y * pw μ L m y x)) c2))]
    refine integral_congr_ae (Filter.Eventually.of_forall fun x => ?_)
    have j1 : Integrable (fun y => g x * h y * (pw μ L r x y * pw μ T m y x)) μ :=
      integrable_of_cont (c1.comp (f := fun y => (x, y)) (by fun_prop))
    have j2 : Integrable (fun y => g x * h y * (pw μ P r x y * pw μ L m y x)) μ :=
      integrable_of_cont (c2.comp (f := fun y => (x, y)) (by fun_prop))
    have j3 : Integrable (fun y => g x * h y * (pw μ P r x y * pw μ P m y x)) μ :=
      integrable_of_cont (c3.comp (f := fun y => (x, y)) (by fun_prop))
    have z0 : ∫ y, g x * h y * (pw μ P r x y * pw μ P m y x) ∂μ = 0 := by
      have : ∀ y, g x * h y * (pw μ P r x y * pw μ P m y x)
          = g x * (h y * (pw μ P r x y * pw μ P m y x)) := fun y => by ring
      simp_rw [this]
      rw [integral_const_mul, hzero, mul_zero]
    simp only
    have k1 : ∫ y, g x * h y * (pw μ T r x y * pw μ T m y x) ∂μ
        = ∫ y, (g x * h y * (pw μ L r x y * pw μ T m y x)
            + g x * h y * (pw μ P r x y * pw μ L m y x))
            + g x * h y * (pw μ P r x y * pw μ P m y x) ∂μ := by
      refine integral_congr_ae (Filter.Eventually.of_forall fun y => ?_)
      simp only
      rw [split]; ring
    have k2 := integral_add (j1.add j2) j3
    simp only [Pi.add_apply] at k2
    rw [k1, k2, integral_add j1 j2, z0, add_zero]
  rw [hsum]
  exact (abs_add_le _ _).trans (add_le_add J1 J2)

end LoneSector

section BoxPairs

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  {μG : Measure G} [IsProbabilityMeasure μG]

/-- the lone weight written with the weights `wL` -/
lemma lone_eq_wL (s : G → ℝ) (N : ℕ) [NeZero N] (z : G) (a b c d : ℕ) :
    ∑ k, wL N k * torZ μG s (zp N z k) a b c d = lone μG s N z a b c d := by
  unfold lone wL
  simp only [sub_mul, ite_mul, one_mul, zero_mul]
  rw [Finset.sum_sub_distrib, Finset.sum_ite_eq' Finset.univ (0 : ZMod N), Finset.mul_sum]
  simp [zp_zero]

/-- **A lone phase and its return in one long box, at every distance.**  Box of extent
`a = 4(e+1)` in the direction of the distance, time extent `b`, any cross-section.  If the
lone-phase shares of this box and of the box half as long are at most `exp(-κ a)` and
`exp(-κ a/2)`, the correlation at every distance `R ≤ a/2` is at most `3 Mg Mh exp(-κ R)`. -/
theorem pair_box_everywhere [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ}
    (hs : Continuous s) (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G}
    (hz : ∀ g, z * g = g * z) (hN : z ^ N = 1) {g h : G → ℝ} (hg : Continuous g)
    (hh : Continuous h) {Mg Mh : ℝ} (hMg : ∀ x, |g x| ≤ Mg) (hMh : ∀ x, |h x| ≤ Mh)
    (hbal : ∀ u, ∑ k : ZMod N, h (zp N z k * u) = 0) (e : ℕ) {b : ℕ} (hb : 0 < b) (c d : ℕ)
    {κ : ℝ} (hκ : 0 ≤ κ)
    (hq4 : loneShare μG s N z (4 * (e + 1)) b c d ≤ Real.exp (-(κ * (4 * (e + 1) : ℕ))))
    (hq2 : loneShare μG s N z (2 * (e + 1)) b c d ≤ Real.exp (-(κ * (2 * (e + 1) : ℕ))))
    (hx : 3 / 4 * torZ μG s 1 (2 * (e + 1)) b c d ^ 2 ≤ torZ μG s 1 (4 * (e + 1)) b c d)
    {a R : ℕ} (ha : a = 4 * (e + 1)) (hR0 : 0 < R) (hR : R ≤ 2 * (e + 1)) (h0 : 0 < a)
    (h1 : R < a) (y y' : Fin c) (w w' : Fin d) :
    |pairMean μG s g h a b c d ⟨0, h0⟩ ⟨R, h1⟩ y y' w w'| ≤ 3 * Mg * Mh * Real.exp (-(κ * R)) := by
  obtain ⟨r, rfl⟩ : ∃ r, R = r + 1 := ⟨R - 1, by omega⟩
  obtain ⟨m, hm⟩ : ∃ m, r + 1 + (m + 1) = 4 * (e + 1) := ⟨4 * (e + 1) - r - 2, by omega⟩
  have hTc := transfer_cont (μG := μG) (sh3 b c d) hs (fun _ _ _ => (1:G))
  have hTs := transfer_symm (μG := μG) (sh3 b c d) hsc hsi (fun _ _ _ => (1:G))
  have hTi : Inv (seamAct (μG := μG) N hN b c d)
      (transfer μG (sh3 b c d) s (fun _ _ _ => (1:G))) := fun k x y =>
    transfer_cshift (sh3 b c d) _ (seam_central (zp_central N hz k) b c d)
      (eV_seam (zp_central N hz k) s b c d) x y
  have hMg0 : 0 ≤ Mg := (abs_nonneg _).trans (hMg 1)
  have hMh0 : 0 ≤ Mh := (abs_nonneg _).trans (hMh 1)
  have hZ2 : 0 < torZ μG s 1 (2 * (e + 1)) b c d := torZ_pos hs 1 _ b c d
  have hZ4 : 0 < torZ μG s 1 (4 * (e + 1)) b c d := torZ_pos hs 1 _ b c d
  set Z₂ := torZ μG s 1 (2 * (e + 1)) b c d with hZ2d
  set Z₄ := torZ μG s 1 (4 * (e + 1)) b c d with hZ4d
  have e2 : Z₂ = ∫ x, pw (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
          (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) (2 * e + 1) x x
          ∂(Measure.pi fun _ => μG) := torZ_trace_one hs hsi (2 * e + 1) b c d
  have e4 : Z₄ = ∫ x, pw (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
          (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) (4 * e + 3) x x
          ∂(Measure.pi fun _ => μG) := torZ_trace_one hs hsi (4 * e + 3) b c d
  have t4 : ∀ k, twTr (seamAct (μG := μG) N hN b c d)
      (pw (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
        (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) (4 * e + 3)) k
      = torZ μG s (zp N z k) (4 * (e + 1)) b c d := fun k =>
    (torZ_eq_trace0 hs hsi N hz hN (4 * e + 3) b c d k).symm
  have t2 : ∀ k, twTr (seamAct (μG := μG) N hN b c d)
      (pw (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
        (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) (2 * e + 1)) k
      = torZ μG s (zp N z k) (2 * (e + 1)) b c d := fun k =>
    (torZ_eq_trace0 hs hsi N hz hN (2 * e + 1) b c d k).symm
  set E₄ := Real.exp (-(κ * (4 * (e + 1) : ℕ))) with hE4
  set E₂ := Real.exp (-(κ * (2 * (e + 1) : ℕ))) with hE2
  have q4 : ∑ k, wL N k * twTr (seamAct (μG := μG) N hN b c d)
      (pw (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
        (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) (4 * e + 3)) k ≤ E₄ * Z₄ := by
    simp_rw [t4]
    rw [lone_eq_wL]
    unfold loneShare at hq4
    rwa [div_le_iff₀ hZ4] at hq4
  have q2 : ∑ k, wL N k * twTr (seamAct (μG := μG) N hN b c d)
      (pw (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
        (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) (2 * e + 1)) k ≤ E₂ * Z₂ := by
    simp_rw [t2]
    rw [lone_eq_wL]
    unfold loneShare at hq2
    rwa [div_le_iff₀ hZ2] at hq2
  have b4 : ∑ k, wB N k * twTr (seamAct (μG := μG) N hN b c d)
      (pw (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
        (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) (4 * e + 3)) k ≤ Z₄ := by
    simp_rw [t4]
    have h1 : 0 ≤ lone μG s N z (4 * (e + 1)) b c d := by
      have := (lone_doubling (μG := μG) hs hsc hsi N hz hN (2 * e + 1) b c d).1
      rwa [show 2 * (2 * e + 1 + 1) = 4 * (e + 1) by ring] at this
    unfold lone at h1
    unfold wB
    rw [← Finset.mul_sum]
    linarith
  have key := pair_everywhere (seamAct (μG := μG) N hN b c d) hTc hTs hTi
    (hg.comp (lineS_cont (b := b) y w)) (hh.comp (lineS_cont (b := b) y' w')) hMg0 hMh0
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
    hm hR e4.symm.le e2.symm.le b4 q4 q2
  -- the numbers
  set p : ℝ := ((r + 1 : ℕ) : ℝ) / (4 * (e + 1 : ℕ) : ℝ) with hp
  have hc0 : (0:ℝ) < ((e + 1 : ℕ) : ℝ) := by positivity
  have hp4 : p * (4 * (e + 1 : ℕ) : ℝ) = ((r + 1 : ℕ) : ℝ) := by rw [hp]; field_simp
  have hE4p : ∀ q : ℝ, E₄ ^ q = Real.exp (-(κ * (q * (4 * (e + 1 : ℕ) : ℝ)))) := by
    intro q
    rw [hE4, ← Real.exp_mul]; congr 1; push_cast; ring
  have hE40 : 0 ≤ E₄ := (Real.exp_pos _).le
  have hsq : Z₄ ^ (1 / 2 : ℝ) * Z₂ ≤ 6 / 5 * Z₄ := by
    rw [← Real.sqrt_eq_rpow]
    refine abs_le_of_sq_le_sq' ?_ (by positivity) |>.2
    rw [mul_pow, Real.sq_sqrt hZ4.le]
    nlinarith
  have hsp : ∀ q : ℝ, Z₄ ^ q * Z₄ ^ (1 / 2 - q) = Z₄ ^ (1 / 2 : ℝ) := by
    intro q; rw [← Real.rpow_add hZ4]; congr 1; ring
  have hR' : ((r + 1 : ℕ) : ℝ) ≤ 2 * (e + 1 : ℕ) := by exact_mod_cast hR
  have T1 : (E₄ * Z₄) ^ p * Z₄ ^ (1 / 2 - p) * Z₂
      ≤ 6 / 5 * (Real.exp (-(κ * ((r + 1 : ℕ) : ℝ))) * Z₄) := by
    rw [Real.mul_rpow hE40 hZ4.le, hE4p, hp4]
    have := mul_le_mul_of_nonneg_left hsq (Real.exp_pos (-(κ * ((r + 1 : ℕ) : ℝ)))).le
    calc Real.exp (-(κ * ((r + 1 : ℕ) : ℝ))) * Z₄ ^ p * Z₄ ^ (1 / 2 - p) * Z₂
        = Real.exp (-(κ * ((r + 1 : ℕ) : ℝ))) * ((Z₄ ^ p * Z₄ ^ (1 / 2 - p)) * Z₂) := by ring
      _ = Real.exp (-(κ * ((r + 1 : ℕ) : ℝ))) * (Z₄ ^ (1 / 2 : ℝ) * Z₂) := by rw [hsp]
      _ ≤ _ := by linarith
  have T2 : Z₄ ^ p * (E₄ * Z₄) ^ (1 / 2 - p) * (E₂ * Z₂)
      ≤ 6 / 5 * (Real.exp (-(κ * ((r + 1 : ℕ) : ℝ))) * Z₄) := by
    rw [Real.mul_rpow hE40 hZ4.le, hE4p]
    have hE : Real.exp (-(κ * ((1 / 2 - p) * (4 * (e + 1 : ℕ) : ℝ)))) * E₂
        ≤ Real.exp (-(κ * ((r + 1 : ℕ) : ℝ))) := by
      rw [hE2, ← Real.exp_add]
      apply Real.exp_le_exp.mpr
      have h5 : (1 / 2 - p) * (4 * (e + 1 : ℕ) : ℝ) = 2 * (e + 1 : ℕ) - ((r + 1 : ℕ) : ℝ) := by
        rw [sub_mul, hp4]; ring
      rw [h5]
      push_cast at hR' ⊢
      nlinarith
    have hzz : 0 ≤ Z₄ ^ (1 / 2 : ℝ) * Z₂ := by positivity
    calc Z₄ ^ p * (Real.exp (-(κ * ((1 / 2 - p) * (4 * (e + 1 : ℕ) : ℝ)))) * Z₄ ^ (1 / 2 - p))
          * (E₂ * Z₂)
        = (Real.exp (-(κ * ((1 / 2 - p) * (4 * (e + 1 : ℕ) : ℝ)))) * E₂)
            * ((Z₄ ^ p * Z₄ ^ (1 / 2 - p)) * Z₂) := by ring
      _ = (Real.exp (-(κ * ((1 / 2 - p) * (4 * (e + 1 : ℕ) : ℝ)))) * E₂)
            * (Z₄ ^ (1 / 2 : ℝ) * Z₂) := by rw [hsp]
      _ ≤ Real.exp (-(κ * ((r + 1 : ℕ) : ℝ))) * (Z₄ ^ (1 / 2 : ℝ) * Z₂) :=
          mul_le_mul_of_nonneg_right hE hzz
      _ ≤ Real.exp (-(κ * ((r + 1 : ℕ) : ℝ))) * (6 / 5 * Z₄) :=
          mul_le_mul_of_nonneg_left hsq (Real.exp_pos _).le
      _ = _ := by ring
  -- the pair in the box is this chain
  have gen : ∀ (a : ℕ) (_ : a = r + 1 + m + 1) (h0 : 0 < a) (h1 : r + 1 < a),
      ∫ U : Site a b c d × Fin 4 → G, (g (line U ⟨0, h0⟩ y w) * h (line U ⟨r + 1, h1⟩ y' w')) *
        Real.exp (act (tsh a b c d) s (ttw a b c d 1) U) ∂(Measure.pi fun _ => μG)
      = ∫ x, ∫ x', (g ∘ fun x => lineS x y w) x * (h ∘ fun x => lineS x y' w') x'
          * (pw (Measure.pi fun _ => μG) (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) r x x'
            * pw (Measure.pi fun _ => μG) (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) m x' x)
          ∂(Measure.pi fun _ => μG) ∂(Measure.pi fun _ => μG) := by
    intro a ha h0 h1
    subst ha
    refine (pair_trace hs hsi hg hh r m b c d y y' w w').trans ?_
    congr 1; ext x
    rw [← integral_const_mul]
    congr 1; ext x'
    simp only [Function.comp]
    ring
  unfold pairMean
  rw [gen a (by omega) h0 h1, ha, ← hZ4d, abs_div, abs_of_pos hZ4, div_le_iff₀ hZ4]
  refine key.trans ?_
  have hMM : 0 ≤ Mg * Mh := mul_nonneg hMg0 hMh0
  have T1' := mul_le_mul_of_nonneg_left T1 hMM
  have T2' := mul_le_mul_of_nonneg_left T2 hMM
  have hpos : 0 ≤ Mg * Mh * (Real.exp (-(κ * ((r + 1 : ℕ) : ℝ))) * Z₄) := by positivity
  nlinarith

/-- **The boxes of the area law are long enough.**  With the numbers of `one_box_explicit`: in all
boxes `2^i ℓ × ℓ × w × w`, `ℓ = 2^j · 2^(m+1) L`, `w = 2^(j+4) ℓ`, doubling the first extent costs
at most a quarter of the square. -/
theorem one_box_defects (μG : Measure G) [IsProbabilityMeasure μG] [μG.IsMulLeftInvariant]
    [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s) (hsc : IsClass s)
    (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G} (hz : ∀ g, z * g = g * z)
    (hN : z ^ N = 1) {L : ℕ} (hL : Even L) (hL0 : 0 < L) (hbox : boxDefect μG s L ≤ 1 / 50)
    (m : ℕ) (hm : (50 * boxDefect μG s L) ^ 2 ^ m ≤ 1 / (4 * 3 ^ 12 * N ^ 2)) (i j : ℕ) :
    3 / 4 * torZ μG s 1 (2 ^ i * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ j * (2 * (2 ^ m * L)))
        (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L)))) ^ 2
      ≤ torZ μG s 1 (2 * (2 ^ i * (2 ^ j * (2 * (2 ^ m * L))))) (2 ^ j * (2 * (2 ^ m * L)))
        (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L)))) := by
  classical
  set F := boxes μG hs hsc hsi N hz hN with hF
  have hev : Ev L := by
    obtain ⟨m, rfl⟩ := hL
    exact ⟨m - 1, by omega⟩
  have hD : F.D L = boxDefect μG s L := by
    simp only [BoxFamily.D, BoxFamily.x, hF, boxes, boxDefect, zp_zero]
  have hD0 : 0 ≤ F.D L := F.D_nonneg hev
  have hS : F.Small (2 ^ m * L) ((50 * F.D L) ^ 2 ^ m) :=
    { ev := hev.pow m
      pos := by positivity
      le := by rw [hD]; exact hm
      dec := by
        intro j
        have h1 := F.D_pow hev (by rw [hD]; exact hbox) (j + m)
        have h2 : 0 ≤ F.D (2 ^ (j + m) * L) := F.D_nonneg (hev.pow _)
        rw [← mul_assoc, ← pow_add, ← pow_mul, ← pow_add, add_comm m j]
        linarith }
  have key := hS.x_box_quarter j i (h1 := 0) (h2 := j + 4) (h3 := j + 4) (by omega)
  have e1 : 2 * (2 ^ j * (2 ^ m * L)) = 2 ^ j * (2 * (2 ^ m * L)) := by ring
  have e2 : 2 ^ (i + 1) * (2 ^ j * (2 ^ m * L)) = 2 ^ i * (2 ^ j * (2 * (2 ^ m * L))) := by ring
  rw [e2, e1, pow_zero, one_mul] at key
  have hq : F.x (2 ^ i * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ j * (2 * (2 ^ m * L)))
      (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L))))
      = 1 - torZ μG s 1 (2 * (2 ^ i * (2 ^ j * (2 * (2 ^ m * L))))) (2 ^ j * (2 * (2 ^ m * L)))
        (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L))))
        / torZ μG s 1 (2 ^ i * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ j * (2 * (2 ^ m * L)))
        (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L)))) ^ 2
      := by
    simp only [BoxFamily.x, hF, boxes, zp_zero]
  rw [hq] at key
  have hp := torZ_pos (μG := μG) hs 1 (2 ^ i * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ j * (2 * (2 ^ m * L)))
        (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L)))) (2 ^ (j + 4) * (2 ^ j * (2 * (2 ^ m * L))))
  rw [← le_div_iff₀ (pow_pos hp 2)]
  linarith

end BoxPairs

/-- **A lone phase and its return, every distance, with numbers.**  Numbers `L`, `m` as in
`one_box_explicit`; `ℓ = 2^j · 2^(m+1) L` is the time extent, `w = 2^(j+4) ℓ` the cross-section and
`a = 2^(i+2) ℓ` the extent in the direction of the distance.  At every distance `R ≤ a/2` the
correlation is at most `3 Mg Mh exp(-σ R ℓ)`, `σ = log(4N)/(2^(m+1) L)²`. -/
theorem pair_explicit_everywhere {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
    [CompactSpace G] [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
    (μG : Measure G) [IsProbabilityMeasure μG] [μG.IsMulLeftInvariant]
    [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s) (hsc : IsClass s)
    (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G} (hz : ∀ g, z * g = g * z)
    (hN : z ^ N = 1) {L : ℕ} (hL : Even L) (hL0 : 0 < L) (hbox : boxDefect μG s L ≤ 1 / 50)
    (m : ℕ) (hm : (50 * boxDefect μG s L) ^ 2 ^ m ≤ 1 / (4 * 3 ^ 12 * N ^ 2))
    {g h : G → ℝ} (hg : Continuous g) (hh : Continuous h) {Mg Mh : ℝ} (hMg : ∀ x, |g x| ≤ Mg)
    (hMh : ∀ x, |h x| ≤ Mh) (hbal : ∀ u, ∑ k : ZMod N, h (zp N z k * u) = 0) (i j : ℕ)
    {ℓ w a R : ℕ} (hℓ : ℓ = 2 ^ j * (2 * (2 ^ m * L))) (hw : w = 2 ^ (j + 4) * ℓ)
    (ha : a = 2 ^ (i + 2) * ℓ) (hR0 : 0 < R) (hR : 2 * R ≤ a) (h0 : 0 < a) (h1 : R < a)
    (y y' w₁ w₂ : Fin w) :
    |pairMean μG s g h a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂|
      ≤ 3 * Mg * Mh *
        Real.exp (-(Real.log (4 * N) / ((2 * (2 ^ m * L) : ℕ) : ℝ) ^ 2 * R * ℓ)) := by
  have hN1 : (1:ℝ) ≤ N := BoxFamily.N_one_le
  have hlam : 0 < 2 * (2 ^ m * L) := by positivity
  have hℓ0 : 0 < ℓ := by rw [hℓ]; positivity
  set σ : ℝ := Real.log (4 * N) / ((2 * (2 ^ m * L) : ℕ) : ℝ) ^ 2 with hσ
  have hσ0 : 0 ≤ σ := by
    rw [hσ]; exact div_nonneg (Real.log_nonneg (by linarith)) (by positivity)
  have hpos : 0 < 2 ^ i * ℓ := by positivity
  obtain ⟨e, he⟩ : ∃ e, 2 ^ i * ℓ = e + 1 := ⟨2 ^ i * ℓ - 1, by omega⟩
  have h4 : 2 ^ (i + 2) * ℓ = 4 * (e + 1) := by rw [← he]; ring
  have h2 : 2 ^ (i + 1) * ℓ = 2 * (e + 1) := by rw [← he]; ring
  have h42 : 2 * (2 ^ (i + 1) * ℓ) = 4 * (e + 1) := by rw [h2]; ring
  have q4 := one_box_explicit μG hs hsc hsi N hz hN hL hL0 hbox m hm (i + 2) j
  have q2 := one_box_explicit μG hs hsc hsi N hz hN hL hL0 hbox m hm (i + 1) j
  have hx := one_box_defects μG hs hsc hsi N hz hN hL hL0 hbox m hm (i + 1) j
  rw [← hℓ, ← hw, h4, ← hσ] at q4
  rw [← hℓ, ← hw, h2, ← hσ] at q2
  rw [← hℓ, ← hw, h42, h2] at hx
  have key := pair_box_everywhere hs hsc hsi N hz hN hg hh hMg hMh hbal e hℓ0 w w
    (κ := σ * ℓ) (by positivity)
    (q4.trans (le_of_eq (by congr 1; ring))) (q2.trans (le_of_eq (by congr 1; ring))) hx
    (ha.trans h4) hR0 (by omega) h0 h1 y y' w₁ w₂
  refine key.trans (le_of_eq ?_)
  congr 2
  ring

/-- the same for the textbook correlation of two color lines -/
theorem SU_pair_explicit (n : ℕ) [NeZero n] (hn : 2 ≤ n) (β : ℝ) {L : ℕ} (hL : Even L)
    (hL0 : 0 < L) (hbox : boxDefect (haarSU n) (wilson n β) L ≤ 1 / 50) (m : ℕ)
    (hm : (50 * boxDefect (haarSU n) (wilson n β) L) ^ 2 ^ m ≤ 1 / (4 * 3 ^ 12 * n ^ 2))
    (i j : ℕ) {ℓ w a R : ℕ} (hℓ : ℓ = 2 ^ j * (2 * (2 ^ m * L))) (hw : w = 2 ^ (j + 4) * ℓ)
    (ha : a = 2 ^ (i + 2) * ℓ) (hR0 : 0 < R) (hR : 2 * R ≤ a) (h0 : 0 < a) (h1 : R < a)
    (y y' w₁ w₂ : Fin w) :
    ‖pairCorr n β a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂‖
      ≤ 12 * (n:ℝ) ^ 2 *
        Real.exp (-(Real.log (4 * n) / ((2 * (2 ^ m * L) : ℕ) : ℝ) ^ 2 * R * ℓ)) := by
  have H : ∀ {g h : SU n → ℝ}, Continuous g → Continuous h → (∀ x, |g x| ≤ (n:ℝ)) →
      (∀ x, |h x| ≤ (n:ℝ)) → (∀ u, ∑ k : ZMod n, h (zp n (phase n) k * u) = 0) → _ :=
    fun {g h} hg hh hMg hMh hbal =>
      pair_explicit_everywhere (haarSU n) (wilson_cont n β) (wilson_class n β) (wilson_inv n β) n
        (phase_central n) (phase_pow n) hL hL0 hbox m hm hg hh hMg hMh hbal i j hℓ hw ha hR0 hR h0 h1
        y y' w₁ w₂
  have hre : Continuous fun g : SU n => (tr g).re := Complex.continuous_re.comp (tr_cont n)
  have him : Continuous fun g : SU n => (tr g).im := Complex.continuous_im.comp (tr_cont n)
  have bre : ∀ g : SU n, |(tr g).re| ≤ n := fun g => (Complex.abs_re_le_norm _).trans (tr_norm n g)
  have bim : ∀ g : SU n, |(tr g).im| ≤ n := fun g => (Complex.abs_im_le_norm _).trans (tr_norm n g)
  have sre : ∀ u : SU n, ∑ k : ZMod n, (tr (zp n (phase n) k * u)).re = 0 := by
    intro u; rw [← Complex.re_sum, tr_balanced n hn u]; rfl
  have sim : ∀ u : SU n, ∑ k : ZMod n, (tr (zp n (phase n) k * u)).im = 0 := by
    intro u; rw [← Complex.im_sum, tr_balanced n hn u]; rfl
  have b1 := H hre hre bre bre sre
  have b2 := H him him bim bim sim
  have b3 := H him hre bim bre sre
  have b4 := H hre him bre bim sim
  rw [pairCorr_eq]
  refine (norm_add_le _ _).trans ?_
  rw [norm_mul, Complex.norm_I, mul_one, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs,
    Real.norm_eq_abs]
  have e1 := abs_add_le (pairMean (haarSU n) (wilson n β) (fun g => (tr g).re) (fun g => (tr g).re)
    a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂)
    (pairMean (haarSU n) (wilson n β) (fun g => (tr g).im) (fun g => (tr g).im)
    a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂)
  have e2 := abs_sub (pairMean (haarSU n) (wilson n β) (fun g => (tr g).im) (fun g => (tr g).re)
    a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂)
    (pairMean (haarSU n) (wilson n β) (fun g => (tr g).re) (fun g => (tr g).im)
    a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂)
  nlinarith [b1, b2, b3, b4, e1, e2]

/-- **Color: one good box, and the pull holds at every distance.**  If one box of even size `L`
leaks under 2 per cent, there are a tension `σ > 0` and a length `ℓ₀` such that for every time
extent `ℓ = 2^j ℓ₀`, in boxes of cross-section `w = 2^(j+4) ℓ` and any extent `a = 2^(i+2) ℓ`, the
correlation of a static lone phase and a static return is at most `12 n² exp(-σ R ℓ)` at EVERY
distance `R` along that direction, up to half of `a`.  The cross-section grows with the time, so the
energy reading is `pair_energy_in_growing_boxes`: as time and box grow together, the free energy per
step of time is at least `σ R`. -/
theorem SU_pair_everywhere (n : ℕ) [NeZero n] (hn : 2 ≤ n) (β : ℝ) {L : ℕ} (hL : Even L)
    (hL0 : 0 < L) (hbox : boxDefect (haarSU n) (wilson n β) L < 1 / 50) :
    ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ ∀ (i j ℓ w a R : ℕ), ℓ = 2 ^ j * ℓ₀ →
      w = 2 ^ (j + 4) * ℓ → a = 2 ^ (i + 2) * ℓ → 0 < R → 2 * R ≤ a →
      ∀ (h0 : 0 < a) (h1 : R < a) (y y' w₁ w₂ : Fin w),
        ‖pairCorr n β a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂‖
          ≤ 12 * (n:ℝ) ^ 2 * Real.exp (-(σ * R * ℓ)) := by
  have hD0 : 0 ≤ boxDefect (haarSU n) (wilson n β) L :=
    (boxDefect_pow (haarSU n) (wilson_cont n β) (wilson_class n β) (wilson_inv n β) hL hL0
      hbox 0).1
  have hn0 : (0:ℝ) < n := Nat.cast_pos.mpr (by omega)
  have hn2 : (2:ℝ) ≤ n := by exact_mod_cast hn
  set ρ := 50 * boxDefect (haarSU n) (wilson n β) L with hρ
  have hρ0 : 0 ≤ ρ := by positivity
  have hρ1 : ρ < 1 := by rw [hρ]; linarith
  obtain ⟨m, hm⟩ := exists_pow_lt_of_lt_one
    (show (0:ℝ) < 1 / (4 * 3 ^ 12 * n ^ 2) by positivity) hρ1
  have hsmall : ρ ^ 2 ^ m ≤ 1 / (4 * 3 ^ 12 * n ^ 2) :=
    (pow_le_pow_of_le_one hρ0 hρ1.le (Nat.lt_two_pow_self).le).trans hm.le
  have hlam : 0 < 2 * (2 ^ m * L) := by positivity
  refine ⟨Real.log (4 * n) / ((2 * (2 ^ m * L) : ℕ) : ℝ) ^ 2,
    div_pos (Real.log_pos (by linarith)) (by positivity), 2 * (2 ^ m * L), hlam, ?_⟩
  intro i j ℓ w a R hℓ hw ha hR0 hR h0 h1 y y' w₁ w₂
  exact SU_pair_explicit n hn β hL hL0 hbox.le m hsmall i j hℓ hw ha hR0 hR h0 h1 y y' w₁ w₂

/-- **Three-phase color with numbers.**  If one box leaks at most 1 per cent, the tension is at least
`log 12 / (64 L)²`, at every distance. -/
theorem SU3_pair_explicit (β : ℝ) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (hbox : boxDefect (haarSU 3) (wilson 3 β) L ≤ 1 / 100) (i j : ℕ) {ℓ w a R : ℕ}
    (hℓ : ℓ = 2 ^ j * (64 * L)) (hw : w = 2 ^ (j + 4) * ℓ) (ha : a = 2 ^ (i + 2) * ℓ)
    (hR0 : 0 < R) (hR : 2 * R ≤ a) (h0 : 0 < a) (h1 : R < a) (y y' w₁ w₂ : Fin w) :
    ‖pairCorr 3 β a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂‖
      ≤ 108 * Real.exp (-(Real.log 12 / ((64 * L : ℕ) : ℝ) ^ 2 * R * ℓ)) := by
  have hD0 : 0 ≤ boxDefect (haarSU 3) (wilson 3 β) L :=
    (boxDefect_pow (haarSU 3) (wilson_cont 3 β) (wilson_class 3 β) (wilson_inv 3 β) hL hL0
      (by linarith) 0).1
  have hm : (50 * boxDefect (haarSU 3) (wilson 3 β) L) ^ 2 ^ 5
      ≤ 1 / (4 * 3 ^ 12 * ((3 : ℕ) : ℝ) ^ 2) := by
    calc (50 * boxDefect (haarSU 3) (wilson 3 β) L) ^ 2 ^ 5 ≤ (1 / 2 : ℝ) ^ 2 ^ 5 :=
          pow_le_pow_left₀ (by positivity) (by linarith) _
      _ ≤ _ := by norm_num
  have e : 64 * L = 2 * (2 ^ 5 * L) := by ring
  rw [e] at hℓ ⊢
  have key := SU_pair_explicit 3 (by norm_num) β hL hL0 (by linarith) 5 hm i j hℓ hw ha hR0 hR h0 h1
    y y' w₁ w₂
  have e2 : (4 * ((3 : ℕ) : ℝ)) = 12 := by norm_num
  have e3 : 12 * ((3 : ℕ) : ℝ) ^ 2 = 108 := by norm_num
  rw [e2, e3] at key
  exact key

/-- **The energy reading.**  The free energy of a static pair is by definition minus the logarithm
of its correlation, per unit of time extent.  A bound `C exp(-σ R ℓ)` on the correlation makes it
at least `σ R - log C / ℓ`. -/
lemma pair_energy {x C σ : ℝ} {R ℓ : ℕ} (hx : 0 < x) (hC : 0 < C) (hℓ : 0 < ℓ)
    (h : x ≤ C * Real.exp (-(σ * R * ℓ))) :
    σ * R - Real.log C / ℓ ≤ -Real.log x / ℓ := by
  have hℓ' : (0:ℝ) < ℓ := Nat.cast_pos.mpr hℓ
  have h1 := Real.log_le_log hx h
  rw [Real.log_mul hC.ne' (Real.exp_pos _).ne', Real.log_exp] at h1
  rw [le_div_iff₀ hℓ', sub_mul, div_mul_cancel₀ _ hℓ'.ne']
  linarith

/-- **The pull as an energy.**  If one box of even size `L` leaks under 2 per cent, there is a tension
`σ > 0` such that at every distance `R` the free energy per step of time of a static lone phase and its
return is at least `σ R - ε`, for any `ε > 0`, once the time, and with it the box, is long enough.
(The correlation is a complex number; where it is zero there is nothing to bound.)

This limit was added by a reader in the independent check of 2026-12-30. -/
theorem pair_energy_in_growing_boxes (n : ℕ) [NeZero n] (hn : 2 ≤ n) (β : ℝ) {L : ℕ} (hL : Even L)
    (hL0 : 0 < L) (hbox : boxDefect (haarSU n) (wilson n β) L < 1 / 50) :
    ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, 0 < ℓ₀ ∧ ∀ ε : ℝ, 0 < ε → ∃ J : ℕ, ∀ (i j ℓ w a R : ℕ), J ≤ j →
      ℓ = 2 ^ j * ℓ₀ → w = 2 ^ (j + 4) * ℓ → a = 2 ^ (i + 2) * ℓ → 0 < R → 2 * R ≤ a →
      ∀ (h0 : 0 < a) (h1 : R < a) (y y' w₁ w₂ : Fin w),
        0 < ‖pairCorr n β a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂‖ →
        σ * R - ε ≤ -Real.log ‖pairCorr n β a ℓ w w ⟨0, h0⟩ ⟨R, h1⟩ y y' w₁ w₂‖ / ℓ := by
  obtain ⟨σ, hσ, ℓ₀, hℓ₀, H⟩ := SU_pair_everywhere n hn β hL hL0 hbox
  refine ⟨σ, hσ, ℓ₀, hℓ₀, fun ε hε => ?_⟩
  have hn2 : (2:ℝ) ≤ n := by exact_mod_cast hn
  set C : ℝ := 12 * (n:ℝ) ^ 2 with hC
  have hC0 : 0 < C := by positivity
  obtain ⟨J, hJ⟩ := exists_nat_ge (Real.log C / ε)
  refine ⟨J, fun i j ℓ w a R hj hℓ hw ha hR0 hR h0 h1 y y' w₁ w₂ hx => ?_⟩
  have hℓ0 : 0 < ℓ := by rw [hℓ]; positivity
  have key := pair_energy hx hC0 hℓ0 (H i j ℓ w a R hℓ hw ha hR0 hR h0 h1 y y' w₁ w₂)
  have hJℓ : (J:ℝ) ≤ ℓ := by
    have : J ≤ ℓ := calc J ≤ j := hj
      _ ≤ 2 ^ j := Nat.lt_two_pow_self.le
      _ ≤ 2 ^ j * ℓ₀ := Nat.le_mul_of_pos_right _ hℓ₀
      _ = ℓ := hℓ.symm
    exact_mod_cast this
  have : Real.log C / ℓ ≤ ε := by
    rw [div_le_iff₀ (Nat.cast_pos.mpr hℓ0)]
    have h2 := (div_le_iff₀ hε).mp (hJ.trans hJℓ)
    linarith
  linarith

end Confine
