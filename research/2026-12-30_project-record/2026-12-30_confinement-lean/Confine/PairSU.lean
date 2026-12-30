import Confine.Pair

/-!
# Color: a static lone phase and its return, `SU(n)` with Wilson's action

`pairCorr` is the textbook correlation of two Polyakov lines, one in the fundamental
representation (a lone color phase) and one in its conjugate (the return).
-/

open MeasureTheory Finset Matrix

namespace Confine

/-- the trace of a group element, as a complex number -/
noncomputable def tr {n : ℕ} (g : SU n) : ℂ := Matrix.trace (g : Matrix (Fin n) (Fin n) ℂ)

lemma tr_cont (n : ℕ) : Continuous (tr : SU n → ℂ) :=
  Continuous.matrix_trace continuous_subtypeVal

lemma tr_norm (n : ℕ) (g : SU n) : ‖tr g‖ ≤ n := by
  unfold tr Matrix.trace
  refine (norm_sum_le _ _).trans ?_
  have hg : (g : Matrix (Fin n) (Fin n) ℂ) ∈ Matrix.unitaryGroup (Fin n) ℂ :=
    (Matrix.mem_specialUnitaryGroup_iff.mp g.2).1
  calc ∑ i, ‖Matrix.diag (g : Matrix (Fin n) (Fin n) ℂ) i‖ ≤ ∑ _i : Fin n, (1:ℝ) :=
        Finset.sum_le_sum fun i _ => entry_norm_bound_of_unitary hg i i
    _ = n := by simp

/-- the three (or `n`) phase shifts of a lone phase add up to nothing -/
lemma tr_balanced (n : ℕ) [NeZero n] (hn : 2 ≤ n) (u : SU n) :
    ∑ k : ZMod n, tr (zp n (phase n) k * u) = 0 := by
  set ω : ℂ := Complex.exp (2 * Real.pi * Complex.I / n) with hω
  have h1 : ∀ k : ZMod n, tr (zp n (phase n) k * u) = ω ^ k.val * tr u := by
    intro k
    have e : ((zp n (phase n) k * u : SU n) : Matrix (Fin n) (Fin n) ℂ)
        = (ω ^ k.val) • (u : Matrix (Fin n) (Fin n) ℂ) := by
      have e2 : ((zp n (phase n) k * u : SU n) : Matrix (Fin n) (Fin n) ℂ)
          = ((phase n : SU n) : Matrix (Fin n) (Fin n) ℂ) ^ k.val
            * (u : Matrix (Fin n) (Fin n) ℂ) := by
        simp [zp]
      rw [e2]
      simp only [phase, ← hω, smul_pow, one_pow, Matrix.smul_mul, Matrix.one_mul]
    unfold tr
    rw [e, Matrix.trace_smul, smul_eq_mul]
  simp_rw [h1]
  rw [← Finset.sum_mul]
  have hp : IsPrimitiveRoot ω n := Complex.isPrimitiveRoot_exp n (NeZero.ne n)
  have h2 : ∑ k : ZMod n, ω ^ k.val = ∑ i ∈ Finset.range n, ω ^ i := by
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    exact Fin.sum_univ_eq_sum_range (fun i => ω ^ i) (m + 1)
  rw [h2, hp.geom_sum_eq_zero (by omega), zero_mul]

/-- The correlation of a static lone phase at `(t, y, w)` with a static return at `(t', y', w')` in
the box `a × b × c × d`: the mean of `tr P · conj (tr P')`, where `P` and `P'` are the ordered
products of the links round the box in direction 1. -/
noncomputable def pairCorr (n : ℕ) [NeZero n] (β : ℝ) (a b c d : ℕ)
    (t t' : Fin a) (y y' : Fin c) (w w' : Fin d) : ℂ :=
  (∫ U : Site a b c d × Fin 4 → SU n,
      (tr (line U t y w) * (starRingEnd ℂ) (tr (line U t' y' w'))) *
        ((Real.exp (act (tsh a b c d) (wilson n β) (ttw a b c d 1) U) : ℝ) : ℂ)
      ∂(Measure.pi fun _ => haarSU n))
    / ((torZ (haarSU n) (wilson n β) 1 a b c d : ℝ) : ℂ)

lemma line_cont {n a b c d : ℕ} (t : Fin a) (y : Fin c) (w : Fin d) :
    Continuous fun U : Site a b c d × Fin 4 → SU n => line U t y w := by
  unfold line
  exact ofFn_prod_cont b _ fun i => by fun_prop

/-- real and imaginary parts of the pair correlation -/
lemma pairCorr_eq (n : ℕ) [NeZero n] (β : ℝ) (a b c d : ℕ)
    (t t' : Fin a) (y y' : Fin c) (w w' : Fin d) :
    pairCorr n β a b c d t t' y y' w w'
      = ((pairMean (haarSU n) (wilson n β) (fun g => (tr g).re) (fun g => (tr g).re)
            a b c d t t' y y' w w'
          + pairMean (haarSU n) (wilson n β) (fun g => (tr g).im) (fun g => (tr g).im)
            a b c d t t' y y' w w' : ℝ) : ℂ)
        + ((pairMean (haarSU n) (wilson n β) (fun g => (tr g).im) (fun g => (tr g).re)
            a b c d t t' y y' w w'
          - pairMean (haarSU n) (wilson n β) (fun g => (tr g).re) (fun g => (tr g).im)
            a b c d t t' y y' w w' : ℝ) : ℂ) * Complex.I := by
  have hre : Continuous fun g : SU n => (tr g).re := Complex.continuous_re.comp (tr_cont n)
  have him : Continuous fun g : SU n => (tr g).im := Complex.continuous_im.comp (tr_cont n)
  have hw : Continuous fun U : Site a b c d × Fin 4 → SU n =>
      Real.exp (act (tsh a b c d) (wilson n β) (ttw a b c d 1) U) := by
    have := wilson_cont n β
    unfold act plaq; fun_prop
  have hi : ∀ {g h : SU n → ℝ}, Continuous g → Continuous h →
      Integrable (fun U : Site a b c d × Fin 4 → SU n => (g (line U t y w) * h (line U t' y' w')) *
        Real.exp (act (tsh a b c d) (wilson n β) (ttw a b c d 1) U))
        (Measure.pi fun _ => haarSU n) := by
    intro g h hg hh
    exact integrable_of_cont
      (((hg.comp (line_cont t y w)).mul (hh.comp (line_cont t' y' w'))).mul hw)
  unfold pairCorr pairMean
  have e : ∀ U : Site a b c d × Fin 4 → SU n,
      (tr (line U t y w) * (starRingEnd ℂ) (tr (line U t' y' w'))) *
        ((Real.exp (act (tsh a b c d) (wilson n β) (ttw a b c d 1) U) : ℝ) : ℂ)
      = ((((tr (line U t y w)).re * (tr (line U t' y' w')).re) *
          Real.exp (act (tsh a b c d) (wilson n β) (ttw a b c d 1) U)
        + ((tr (line U t y w)).im * (tr (line U t' y' w')).im) *
          Real.exp (act (tsh a b c d) (wilson n β) (ttw a b c d 1) U) : ℝ) : ℂ)
        + ((((tr (line U t y w)).im * (tr (line U t' y' w')).re) *
          Real.exp (act (tsh a b c d) (wilson n β) (ttw a b c d 1) U)
        - ((tr (line U t y w)).re * (tr (line U t' y' w')).im) *
          Real.exp (act (tsh a b c d) (wilson n β) (ttw a b c d 1) U) : ℝ) : ℂ) * Complex.I := by
    intro U
    apply Complex.ext <;> simp <;> ring
  simp_rw [e]
  rw [integral_add, integral_mul_const, integral_complex_ofReal, integral_complex_ofReal,
    integral_add (hi hre hre) (hi him him), integral_sub (hi him hre) (hi hre him)]
  · push_cast
    ring
  · exact ((hi hre hre).add (hi him him)).ofReal
  · exact (((hi him hre).sub (hi hre him)).ofReal).mul_const _

/-- **Color: a lone phase and its return are held together by a force that does not weaken.**
Wilson's theory with gauge group `SU(n)`, `n ≥ 2`, any coupling `β`.  If for one even size `L` the
box test number is below `1/50`, there are a tension `σ > 0` and a length `ℓ₀` such that for every
distance `R = 2^j ℓ₀` and every time `T = 2^i · 2R` the correlation of a static lone phase and a
static return at distance `R`, half the box, is at most `12 n² exp(-σ R T)`.  Every distance up to half
the box, and the energy reading, are in `EveryPair`. -/
theorem SU_pair_confines (n : ℕ) [NeZero n] (hn : 2 ≤ n) (β : ℝ) {L : ℕ} (hL : Even L)
    (hL0 : 0 < L) (hbox : boxDefect (haarSU n) (wilson n β) L < 1 / 50) :
    ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, ∃ h0 : 0 < ℓ₀,
      ∀ (i j : ℕ) (y y' w w' : Fin (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀)))),
        ‖pairCorr n β (2 * (2 ^ j * ℓ₀)) (2 ^ i * (2 * (2 ^ j * ℓ₀)))
            (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀))) (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀)))
            ⟨0, by positivity⟩
            ⟨2 ^ j * ℓ₀, by have : 0 < 2 ^ j * ℓ₀ := by positivity
                            omega⟩ y y' w w'‖
          ≤ 12 * (n:ℝ) ^ 2 *
            Real.exp (-(σ * ((2 ^ j * ℓ₀ : ℕ) : ℝ) * ((2 ^ i * (2 * (2 ^ j * ℓ₀)) : ℕ) : ℝ))) := by
  obtain ⟨σ, hσ, ℓ₀, h0, H⟩ := pair_confines (haarSU n) (wilson_cont n β) (wilson_class n β)
    (wilson_inv n β) n (phase_central n) (phase_pow n) hL hL0 hbox
  refine ⟨σ, hσ, ℓ₀, h0, fun i j y y' w w' => ?_⟩
  have hre : Continuous fun g : SU n => (tr g).re := Complex.continuous_re.comp (tr_cont n)
  have him : Continuous fun g : SU n => (tr g).im := Complex.continuous_im.comp (tr_cont n)
  have bre : ∀ g : SU n, |(tr g).re| ≤ n := fun g => (Complex.abs_re_le_norm _).trans (tr_norm n g)
  have bim : ∀ g : SU n, |(tr g).im| ≤ n := fun g => (Complex.abs_im_le_norm _).trans (tr_norm n g)
  have sre : ∀ u : SU n, ∑ k : ZMod n, (tr (zp n (phase n) k * u)).re = 0 := by
    intro u; rw [← Complex.re_sum, tr_balanced n hn u]; rfl
  have sim : ∀ u : SU n, ∑ k : ZMod n, (tr (zp n (phase n) k * u)).im = 0 := by
    intro u; rw [← Complex.im_sum, tr_balanced n hn u]; rfl
  have h1 := H hre hre bre bre sre i j y y' w w'
  have h2 := H him him bim bim sim i j y y' w w'
  have h3 := H him hre bim bre sre i j y y' w w'
  have h4 := H hre him bre bim sim i j y y' w w'
  rw [pairCorr_eq]
  refine (norm_add_le _ _).trans ?_
  rw [norm_mul, Complex.norm_I, mul_one, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs,
    Real.norm_eq_abs]
  have e1 := abs_add_le (pairMean (haarSU n) (wilson n β) (fun g => (tr g).re) (fun g => (tr g).re)
    (2 * (2 ^ j * ℓ₀)) (2 ^ i * (2 * (2 ^ j * ℓ₀))) (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀)))
    (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀))) ⟨0, by positivity⟩
    ⟨2 ^ j * ℓ₀, by have : 0 < 2 ^ j * ℓ₀ := by positivity
                    omega⟩ y y' w w')
    (pairMean (haarSU n) (wilson n β) (fun g => (tr g).im) (fun g => (tr g).im)
    (2 * (2 ^ j * ℓ₀)) (2 ^ i * (2 * (2 ^ j * ℓ₀))) (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀)))
    (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀))) ⟨0, by positivity⟩
    ⟨2 ^ j * ℓ₀, by have : 0 < 2 ^ j * ℓ₀ := by positivity
                    omega⟩ y y' w w')
  have e2 := abs_sub (pairMean (haarSU n) (wilson n β) (fun g => (tr g).im) (fun g => (tr g).re)
    (2 * (2 ^ j * ℓ₀)) (2 ^ i * (2 * (2 ^ j * ℓ₀))) (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀)))
    (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀))) ⟨0, by positivity⟩
    ⟨2 ^ j * ℓ₀, by have : 0 < 2 ^ j * ℓ₀ := by positivity
                    omega⟩ y y' w w')
    (pairMean (haarSU n) (wilson n β) (fun g => (tr g).re) (fun g => (tr g).im)
    (2 * (2 ^ j * ℓ₀)) (2 ^ i * (2 * (2 ^ j * ℓ₀))) (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀)))
    (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀))) ⟨0, by positivity⟩
    ⟨2 ^ j * ℓ₀, by have : 0 < 2 ^ j * ℓ₀ := by positivity
                    omega⟩ y y' w w')
  nlinarith [h1, h2, h3, h4, e1, e2]

/-- The same without any condition, at strong coupling `0 ≤ β ≤ 1/250000`. -/
theorem SU_pair_strong_coupling (n : ℕ) [NeZero n] (hn : 2 ≤ n) {β : ℝ} (hβ : 0 ≤ β)
    (hβ2 : β ≤ 1 / 250000) :
    ∃ σ : ℝ, 0 < σ ∧ ∃ ℓ₀ : ℕ, ∃ h0 : 0 < ℓ₀,
      ∀ (i j : ℕ) (y y' w w' : Fin (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀)))),
        ‖pairCorr n β (2 * (2 ^ j * ℓ₀)) (2 ^ i * (2 * (2 ^ j * ℓ₀)))
            (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀))) (2 ^ (j + 5) * (2 * (2 ^ j * ℓ₀)))
            ⟨0, by positivity⟩
            ⟨2 ^ j * ℓ₀, by have : 0 < 2 ^ j * ℓ₀ := by positivity
                            omega⟩ y y' w w'‖
          ≤ 12 * (n:ℝ) ^ 2 *
            Real.exp (-(σ * ((2 ^ j * ℓ₀ : ℕ) : ℝ) * ((2 ^ i * (2 * (2 ^ j * ℓ₀)) : ℕ) : ℝ))) :=
  SU_pair_confines n hn β (by decide) (by norm_num) (box_passes n hβ hβ2)

end Confine
