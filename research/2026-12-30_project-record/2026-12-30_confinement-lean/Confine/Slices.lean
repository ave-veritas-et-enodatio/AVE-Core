import Confine.Lattice

/-!
# The partition function of a sliced grid is the trace of a power of a transfer kernel
-/

open MeasureTheory Finset

namespace Confine

set_option linter.unusedSectionVars false

section GlueMeasure

variable {G : Type*} [MeasurableSpace G] {μG : Measure G} [IsProbabilityMeasure μG]
  {S D : Type*} [Fintype S] [Fintype D] [Group G]

lemma glue_measurable (n : ℕ) : Measurable (glue (G := G) (S := S) (D := D) n) := by
  refine measurable_pi_iff.mpr fun q => ?_
  obtain ⟨⟨t, x⟩, o⟩ := q
  cases o with
  | none =>
    change Measurable fun p : (Fin (n + 1) → S × D → G) × (Fin (n + 1) → S → G) => p.2 t x
    fun_prop
  | some i =>
    change Measurable fun p : (Fin (n + 1) → S × D → G) × (Fin (n + 1) → S → G) => p.1 t (x, i)
    fun_prop

lemma glue_mp (n : ℕ) : MeasurePreserving (glue (G := G) (S := S) (D := D) n)
    ((Measure.pi fun _ : Fin (n + 1) => Measure.pi fun _ : S × D => μG).prod
      (Measure.pi fun _ : Fin (n + 1) => Measure.pi fun _ : S => μG))
    (Measure.pi fun _ => μG) where
  measurable := glue_measurable n
  map_eq := by
    refine (Measure.pi_eq fun s hs => ?_).symm
    rw [Measure.map_apply (glue_measurable n) (MeasurableSet.univ_pi hs)]
    have hpre : glue (G := G) (S := S) (D := D) n ⁻¹' (Set.univ.pi s)
        = (Set.univ.pi fun t => Set.univ.pi fun q : S × D => s ((t, q.1), some q.2)) ×ˢ
          (Set.univ.pi fun t => Set.univ.pi fun x : S => s ((t, x), none)) := by
      ext p
      simp only [Set.mem_preimage, Set.mem_pi, Set.mem_univ, true_implies, Set.mem_prod]
      constructor
      · intro h
        exact ⟨fun t q => h ((t, q.1), some q.2), fun t x => h ((t, x), none)⟩
      · rintro ⟨h1, h2⟩ ⟨⟨t, x⟩, o⟩
        cases o with
        | none => exact h2 t x
        | some i => exact h1 t (x, i)
    rw [hpre, Measure.prod_prod]
    simp_rw [Measure.pi_pi]
    rw [Fintype.prod_prod_type]
    simp_rw [Fintype.prod_option]
    rw [Finset.prod_mul_distrib, mul_comm]
    congr 1
    · rw [Fintype.prod_prod_type]
    · rw [Fintype.prod_prod_type]
      refine Finset.prod_congr rfl fun t _ => ?_
      rw [Fintype.prod_prod_type]

end GlueMeasure

section Transfer

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  {μG : Measure G} [IsProbabilityMeasure μG]
  {S D : Type*} [Fintype S] [Fintype D]

/-- The transfer kernel from one slice to the next: half of the action of each slice, and the
links between them integrated out. -/
noncomputable def transfer (μG : Measure G) (sh : D → S → S) (s : G → ℝ) (tw : S → D → D → G)
    (a a' : S × D → G) : ℝ :=
  Real.exp (eV sh s tw a / 2) * (∫ b : S → G, Real.exp (eT sh s a b a') ∂(Measure.pi fun _ => μG))
    * Real.exp (eV sh s tw a' / 2)

lemma eV_cont (sh : D → S → S) {s : G → ℝ} (hs : Continuous s) (tw : S → D → D → G) :
    Continuous (eV sh s tw) := by
  unfold eV plaq
  fun_prop

lemma eT_cont (sh : D → S → S) {s : G → ℝ} (hs : Continuous s) :
    Continuous fun p : ((S × D → G) × (S × D → G)) × (S → G) => eT sh s p.1.1 p.2 p.1.2 := by
  unfold eT
  fun_prop

lemma transfer_cont (sh : D → S → S) {s : G → ℝ} (hs : Continuous s) (tw : S → D → D → G) :
    KCont (transfer μG sh s tw) := by
  unfold KCont transfer
  have h1 : Continuous fun p : (S × D → G) × (S × D → G) =>
      ∫ b : S → G, Real.exp (eT sh s p.1 b p.2) ∂(Measure.pi fun _ => μG) :=
    cont_integral (F := fun (p : (S × D → G) × (S × D → G)) b => Real.exp (eT sh s p.1 b p.2))
      (Real.continuous_exp.comp (eT_cont sh hs))
  have h2 := eV_cont sh hs tw
  have h3 : Continuous fun p : (S × D → G) × (S × D → G) => Real.exp (eV sh s tw p.1 / 2) := by
    fun_prop
  have h4 : Continuous fun p : (S × D → G) × (S × D → G) => Real.exp (eV sh s tw p.2 / 2) := by
    fun_prop
  exact (h3.mul h1).mul h4

/-- left multiplication of the slice links by central factors -/
def cshift (ζ : S → D → G) (a : S × D → G) : S × D → G := fun p => ζ p.1 p.2 * a p

/-- the links inside the slices, read off from a configuration of the sliced grid -/
def slicesOf (n : ℕ) (U : (Fin (n + 1) × S) × Option D → G) : Fin (n + 1) → S × D → G :=
  fun t p => U ((t, p.1), some p.2)

/-- **Slicing, with an observable.**  The integral over all links of an observable `F` of the slices
is the integral over the slices of `F` times a closed chain of transfer kernels, with the closing
twist `ζ` in the last link of the chain. -/
theorem obs_sliced (n : ℕ) (sh : D → S → S) {s : G → ℝ} (hs : Continuous s)
    (hsi : ∀ g, s g⁻¹ = s g) (tw : S → D → D → G) {ζ : S → D → G}
    (hζ : ∀ x i g, ζ x i * g = g * ζ x i)
    (hV : ∀ a, eV sh s tw (cshift ζ a) = eV sh s tw a)
    {F : (Fin (n + 1) → S × D → G) → ℝ} (hF : Continuous F) :
    ∫ U : (Fin (n + 1) × S) × Option D → G,
        F (slicesOf n U) * Real.exp (act (slSh n sh) s (slTw n tw ζ) U)
        ∂(Measure.pi fun _ => μG)
      = ∫ a : Fin (n + 1) → S × D → G, F a * ∏ t, transfer μG sh s tw (a t)
          ((Fin.snoc (fun j : Fin n => a j.succ) (cshift ζ (a 0)) : Fin (n + 1) → S × D → G) t)
        ∂(Measure.pi fun _ : Fin (n + 1) => Measure.pi fun _ : S × D => μG) := by
  have hact : Continuous (act (slSh n sh) s (slTw n tw ζ)) := by
    unfold act plaq; fun_prop
  have hgc : Continuous (glue (G := G) (S := S) (D := D) n) := by
    refine continuous_pi fun q => ?_
    obtain ⟨⟨t, x⟩, o⟩ := q
    cases o with
    | none =>
      change Continuous fun p : (Fin (n + 1) → S × D → G) × (Fin (n + 1) → S → G) => p.2 t x
      fun_prop
    | some i =>
      change Continuous fun p : (Fin (n + 1) → S × D → G) × (Fin (n + 1) → S → G) => p.1 t (x, i)
      fun_prop
  have hsl : Continuous (slicesOf (G := G) (S := S) (D := D) n) := by
    unfold slicesOf; fun_prop
  have hexp : Continuous fun U =>
      F (slicesOf n U) * Real.exp (act (slSh n sh) s (slTw n tw ζ) U) :=
    (hF.comp hsl).mul (Real.continuous_exp.comp hact)
  rw [← (glue_mp (μG := μG) (S := S) (D := D) n).map_eq,
    integral_map (glue_mp (μG := μG) (S := S) (D := D) n).measurable.aemeasurable
      hexp.aestronglyMeasurable]
  have hI : Integrable (fun p => F (slicesOf n (glue n p)) *
        Real.exp (act (slSh n sh) s (slTw n tw ζ) (glue n p)))
      ((Measure.pi fun _ : Fin (n + 1) => Measure.pi fun _ : S × D => μG).prod
        (Measure.pi fun _ : Fin (n + 1) => Measure.pi fun _ : S => μG)) :=
    integrable_of_cont (hexp.comp hgc)
  rw [integral_prod _ hI]
  congr 1; ext a
  -- for fixed slices the integral over the links between them factorises
  have h1 : ∀ b : Fin (n + 1) → S → G,
      F (slicesOf n (glue n (a, b))) * Real.exp (act (slSh n sh) s (slTw n tw ζ) (glue n (a, b)))
        = F a * ∏ t, (Real.exp (eV sh s tw (a t)) *
          Real.exp (eT sh s (a t) (b t) (next n ζ a t))) := by
    intro b
    rw [act_glue n sh hsi tw hζ, Real.exp_sum]
    congr 1
    refine Finset.prod_congr rfl fun t _ => ?_
    rw [Real.exp_add]
  simp_rw [h1]
  rw [integral_const_mul]
  congr 1
  rw [integral_fintype_prod_eq_prod (μ := fun _ : Fin (n + 1) => Measure.pi fun _ : S => μG)
    (fun t (b : S → G) => Real.exp (eV sh s tw (a t)) *
      Real.exp (eT sh s (a t) b (next n ζ a t)))]
  simp_rw [integral_const_mul]
  have h2 : ∏ t, Real.exp (eV sh s tw (next n ζ a t) / 2)
      = ∏ t, Real.exp (eV sh s tw (a t) / 2) := by
    rw [Fin.prod_univ_castSucc, Fin.prod_univ_succ]
    unfold next
    simp only [Fin.snoc_castSucc, Fin.snoc_last]
    have : eV sh s tw (fun p => ζ p.1 p.2 * a 0 p) = eV sh s tw (a 0) := hV (a 0)
    rw [this, mul_comm]
  have h3 : ∀ t, transfer μG sh s tw (a t)
      ((Fin.snoc (fun j : Fin n => a j.succ) (cshift ζ (a 0)) : Fin (n + 1) → S × D → G) t)
      = Real.exp (eV sh s tw (a t) / 2) *
        (∫ b : S → G, Real.exp (eT sh s (a t) b (next n ζ a t)) ∂(Measure.pi fun _ => μG))
        * Real.exp (eV sh s tw (next n ζ a t) / 2) := by
    intro t; rfl
  simp_rw [h3]
  rw [Finset.prod_mul_distrib, Finset.prod_mul_distrib, Finset.prod_mul_distrib, h2]
  have h4 : ∏ t, Real.exp (eV sh s tw (a t))
      = (∏ t, Real.exp (eV sh s tw (a t) / 2)) * ∏ t, Real.exp (eV sh s tw (a t) / 2) := by
    rw [← Finset.prod_mul_distrib]
    refine Finset.prod_congr rfl fun t _ => ?_
    rw [← Real.exp_add]; ring_nf
  rw [h4]; ring

/-- **Slicing.**  The partition function of the sliced grid with `n+1` time steps and closing
twist `ζ` is the trace of the `(n+1)`-st power of the transfer kernel with `ζ` inserted. -/
theorem partZ_sliced (n : ℕ) (sh : D → S → S) {s : G → ℝ} (hs : Continuous s)
    (hsi : ∀ g, s g⁻¹ = s g) (tw : S → D → D → G) {ζ : S → D → G}
    (hζ : ∀ x i g, ζ x i * g = g * ζ x i)
    (hV : ∀ a, eV sh s tw (cshift ζ a) = eV sh s tw a) :
    partZ μG (slSh n sh) s (slTw n tw ζ)
      = ∫ a, pw (Measure.pi fun _ : S × D => μG) (transfer μG sh s tw) n a (cshift ζ a)
          ∂(Measure.pi fun _ : S × D => μG) := by
  have hcs : Continuous (cshift ζ) := by unfold cshift; fun_prop
  rw [← closed_chain (transfer_cont sh hs tw) hcs]
  have := obs_sliced (μG := μG) n sh hs hsi tw hζ hV (F := fun _ => 1) continuous_const
  simp only [one_mul] at this
  exact this

end Transfer

end Confine
