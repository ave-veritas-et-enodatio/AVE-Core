import Confine.Kernel

/-!
# A closed chain of slices is the trace of a power of the transfer kernel
-/

open MeasureTheory Finset

namespace Confine

set_option linter.unusedSectionVars false

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [T2Space X]
  [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X]
  {μ : Measure X} [IsProbabilityMeasure μ]

/-- An open chain with fixed ends `x`, `y` and `n` free slices in between is the kernel of
`T^(n+1)`. -/
lemma open_chain {T : X → X → ℝ} (hT : KCont T) (n : ℕ) :
    ∀ x y, pw μ T n x y
      = ∫ z : Fin n → X, ∏ i : Fin (n + 1),
          T ((Fin.cons x z : Fin (n + 1) → X) i) ((Fin.snoc z y : Fin (n + 1) → X) i)
        ∂(Measure.pi fun _ => μ) := by
  induction n with
  | zero =>
    intro x y
    have : ∀ z : Fin 0 → X, ∏ i : Fin 1, T ((Fin.cons x z : Fin 1 → X) i)
        ((Fin.snoc z y : Fin 1 → X) i) = T x y := by
      intro z; simp [Fin.snoc]
    simp_rw [this]
    simp [pw]
  | succ n ih =>
    intro x y
    have hmp := (measurePreserving_piFinSuccAbove (fun _ : Fin (n + 1) => μ) 0).symm
    rw [← hmp.integral_comp']
    have hc : Continuous fun p : X × (Fin n → X) =>
        T x p.1 * ∏ i : Fin (n + 1), T ((Fin.cons p.1 p.2 : Fin (n + 1) → X) i)
          ((Fin.snoc p.2 y : Fin (n + 1) → X) i) := by
      refine (hT.comp₂ (by fun_prop) (by fun_prop)).mul (continuous_finsetProd _ fun i _ => ?_)
      refine hT.comp₂ ?_ ?_
      · refine Fin.cases ?_ (fun j => ?_) i
        · simpa using continuous_fst
        · simp only [Fin.cons_succ]; fun_prop
      · refine Fin.lastCases ?_ (fun j => ?_) i
        · simpa using continuous_const
        · simp only [Fin.snoc_castSucc]; fun_prop
    have e : ∀ p : X × (Fin n → X),
        ∏ i : Fin (n + 1 + 1), T ((Fin.cons x ((MeasurableEquiv.piFinSuccAbove
            (fun _ : Fin (n + 1) => X) 0).symm p) : Fin (n + 1 + 1) → X) i)
          ((Fin.snoc ((MeasurableEquiv.piFinSuccAbove
            (fun _ : Fin (n + 1) => X) 0).symm p) y : Fin (n + 1 + 1) → X) i)
        = T x p.1 * ∏ i : Fin (n + 1), T ((Fin.cons p.1 p.2 : Fin (n + 1) → X) i)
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
    simp only [pw, comp]
    congr 1; ext z
    rw [integral_const_mul, ih]

/-- A closed chain of `n+1` slices, with the map `c` inserted in the closing link, is
`∫ T^(n+1)(x, c x) dx`. -/
theorem closed_chain {T : X → X → ℝ} (hT : KCont T) {c : X → X} (hc : Continuous c) (n : ℕ) :
    ∫ x : Fin (n + 1) → X, ∏ i : Fin (n + 1),
        T (x i) ((Fin.snoc (fun j : Fin n => x j.succ) (c (x 0)) : Fin (n + 1) → X) i)
      ∂(Measure.pi fun _ => μ)
    = ∫ x, pw μ T n x (c x) ∂μ := by
  have hmp := (measurePreserving_piFinSuccAbove (fun _ : Fin (n + 1) => μ) 0).symm
  rw [← hmp.integral_comp']
  have e : ∀ p : X × (Fin n → X),
      (∏ i : Fin (n + 1), T (((MeasurableEquiv.piFinSuccAbove
          (fun _ : Fin (n + 1) => X) 0).symm p) i)
        ((Fin.snoc (fun j : Fin n => ((MeasurableEquiv.piFinSuccAbove
          (fun _ : Fin (n + 1) => X) 0).symm p) j.succ) (c (((MeasurableEquiv.piFinSuccAbove
          (fun _ : Fin (n + 1) => X) 0).symm p) 0)) : Fin (n + 1) → X) i))
      = ∏ i : Fin (n + 1), T ((Fin.cons p.1 p.2 : Fin (n + 1) → X) i)
        ((Fin.snoc p.2 (c p.1) : Fin (n + 1) → X) i) := by
    intro p
    have e1 : (MeasurableEquiv.piFinSuccAbove (fun _ : Fin (n + 1) => X) 0).symm p
        = (Fin.cons p.1 p.2 : Fin (n + 1) → X) := by
      rw [MeasurableEquiv.piFinSuccAbove_symm_apply]
      simp [Fin.insertNthEquiv]
    rw [e1]
    simp
  simp_rw [e]
  have hcc : Continuous fun p : X × (Fin n → X) =>
      ∏ i : Fin (n + 1), T ((Fin.cons p.1 p.2 : Fin (n + 1) → X) i)
        ((Fin.snoc p.2 (c p.1) : Fin (n + 1) → X) i) := by
    refine continuous_finsetProd _ fun i _ => ?_
    refine hT.comp₂ ?_ ?_
    · refine Fin.cases ?_ (fun j => ?_) i
      · simpa using continuous_fst
      · simp only [Fin.cons_succ]; fun_prop
    · refine Fin.lastCases ?_ (fun j => ?_) i
      · simpa [Function.comp_def] using hc.comp continuous_fst
      · simp only [Fin.snoc_castSucc]; fun_prop
  rw [integral_prod _ (integrable_of_cont hcc)]
  congr 1; ext x
  rw [open_chain hT]

end Confine
