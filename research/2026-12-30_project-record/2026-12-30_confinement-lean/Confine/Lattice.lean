import Confine.Chain

/-!
# Wilson's lattice theory on a periodic grid, and its slices

A periodic grid is a finite set `V` of points, a finite set `D` of directions and a shift
`sh μ : V → V` for each direction.  A configuration puts a group element on each link `(x, μ)`.
The action is a sum over all plaquettes, each counted in both orientations.
-/

open MeasureTheory Finset

namespace Confine

set_option linter.unusedSectionVars false

section Defs

variable {G : Type*} [Group G] {V D : Type*}

/-- The product of the four links round the plaquette at `x` in the plane `(μ, ν)`. -/
def plaq (sh : D → V → V) (U : V × D → G) (x : V) (μ ν : D) : G :=
  U (x, μ) * U (sh μ x, ν) * (U (sh ν x, μ))⁻¹ * (U (x, ν))⁻¹

/-- The total action.  `tw x μ ν` is a fixed (central) factor on the plaquette, the "twist". -/
def act [Fintype V] [Fintype D] (sh : D → V → V) (s : G → ℝ) (tw : V → D → D → G)
    (U : V × D → G) : ℝ :=
  ∑ x, ∑ μ, ∑ ν, s (tw x μ ν * plaq sh U x μ ν)

/-- The partition function: the integral of `exp (action)` over all links. -/
noncomputable def partZ [Fintype V] [Fintype D] [MeasurableSpace G] (μG : Measure G)
    (sh : D → V → V) (s : G → ℝ) (tw : V → D → D → G) : ℝ :=
  ∫ U : V × D → G, Real.exp (act sh s tw U) ∂(Measure.pi fun _ => μG)

end Defs

section Iso

variable {G : Type*} [Group G] [MeasurableSpace G] {μG : Measure G} [IsProbabilityMeasure μG]
  {V D V' D' : Type*} [Fintype V] [Fintype D] [Fintype V'] [Fintype D']

/-- Relabelling the grid does not change the action. -/
lemma act_congr (e : V ≃ V') (f : D ≃ D') {sh : D → V → V} {sh' : D' → V' → V'}
    {s : G → ℝ} {tw : V → D → D → G} {tw' : V' → D' → D' → G}
    (h : ∀ μ x, e (sh μ x) = sh' (f μ) (e x))
    (ht : ∀ x μ ν, tw' (e x) (f μ) (f ν) = tw x μ ν) (U : V × D → G) :
    act sh' s tw' ((MeasurableEquiv.piCongrLeft (fun _ : V' × D' => G) (e.prodCongr f)) U)
      = act sh s tw U := by
  unfold act
  rw [← e.sum_comp]
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [← f.sum_comp]
  refine Finset.sum_congr rfl fun μ _ => ?_
  rw [← f.sum_comp]
  refine Finset.sum_congr rfl fun ν _ => ?_
  rw [ht]
  have key : ∀ x μ, (MeasurableEquiv.piCongrLeft (fun _ : V' × D' => G) (e.prodCongr f)) U
      (e x, f μ) = U (x, μ) := by
    intro x μ
    exact Equiv.piCongrLeft_apply_apply (fun _ : V' × D' => G) (e.prodCongr f) U (x, μ)
  unfold plaq
  rw [← h, ← h, key, key, key, key]

/-- Relabelling the grid does not change the partition function. -/
theorem partZ_congr (e : V ≃ V') (f : D ≃ D') {sh : D → V → V} {sh' : D' → V' → V'}
    {s : G → ℝ} {tw : V → D → D → G} {tw' : V' → D' → D' → G}
    (h : ∀ μ x, e (sh μ x) = sh' (f μ) (e x))
    (ht : ∀ x μ ν, tw' (e x) (f μ) (f ν) = tw x μ ν) :
    partZ μG sh s tw = partZ μG sh' s tw' := by
  have hmp := measurePreserving_piCongrLeft (α := fun _ : V' × D' => G) (fun _ => μG)
    (Equiv.prodCongr e f)
  unfold partZ
  rw [← hmp.integral_comp']
  congr 1; ext U
  rw [act_congr e f h ht]

/-- Relabelling the grid carries every observable along. -/
theorem obs_congr (e : V ≃ V') (f : D ≃ D') {sh : D → V → V} {sh' : D' → V' → V'}
    {s : G → ℝ} {tw : V → D → D → G} {tw' : V' → D' → D' → G}
    (h : ∀ μ x, e (sh μ x) = sh' (f μ) (e x))
    (ht : ∀ x μ ν, tw' (e x) (f μ) (f ν) = tw x μ ν) (F : (V' × D' → G) → ℝ) :
    ∫ U : V × D → G, F (fun p => U (e.symm p.1, f.symm p.2)) * Real.exp (act sh s tw U)
        ∂(Measure.pi fun _ => μG)
      = ∫ U : V' × D' → G, F U * Real.exp (act sh' s tw' U) ∂(Measure.pi fun _ => μG) := by
  have hmp := measurePreserving_piCongrLeft (α := fun _ : V' × D' => G) (fun _ => μG)
    (Equiv.prodCongr e f)
  rw [← hmp.integral_comp']
  congr 1; ext U
  rw [act_congr e f h ht]
  congr 2
  funext p
  have := Equiv.piCongrLeft_apply_apply (fun _ : V' × D' => G) (e.prodCongr f) U
    (e.symm p.1, f.symm p.2)
  simp only [Equiv.prodCongr_apply, Prod.map_apply, Equiv.apply_symm_apply] at this
  exact this.symm

end Iso

section Slices

variable {G : Type*} [Group G] {S D : Type*}

/-- shifts of the sliced grid "time `Fin (n+1)` times the cross-section `S`" -/
def slSh (n : ℕ) (sh : D → S → S) : Option D → Fin (n + 1) × S → Fin (n + 1) × S
  | none, p => (p.1 + 1, p.2)
  | some i, p => (p.1, sh i p.2)

/-- twist of the sliced grid: `tw` inside each slice, and `ζ` on the closing time link -/
def slTw (n : ℕ) (tw : S → D → D → G) (ζ : S → D → G) :
    Fin (n + 1) × S → Option D → Option D → G
  | _, none, none => 1
  | p, none, some i => if p.1 = Fin.last n then ζ p.2 i else 1
  | p, some i, none => if p.1 = Fin.last n then (ζ p.2 i)⁻¹ else 1
  | p, some i, some j => tw p.2 i j

/-- Glue the links of the slices (`p.1`) and the links between slices (`p.2`). -/
def glue (n : ℕ) (p : (Fin (n + 1) → S × D → G) × (Fin (n + 1) → S → G)) :
    (Fin (n + 1) × S) × Option D → G
  | (tx, none) => p.2 tx.1 tx.2
  | (tx, some i) => p.1 tx.1 (tx.2, i)

/-- action inside a slice -/
def eV [Fintype S] [Fintype D] (sh : D → S → S) (s : G → ℝ) (tw : S → D → D → G)
    (a : S × D → G) : ℝ :=
  ∑ x, (s 1 + ∑ i, ∑ j, s (tw x i j * plaq sh a x i j))

/-- action between a slice `a` and the next slice `a'`, joined by the links `b` -/
def eT [Fintype S] [Fintype D] (sh : D → S → S) (s : G → ℝ) (a : S × D → G) (b : S → G)
    (a' : S × D → G) : ℝ :=
  ∑ x, ∑ i, 2 * s (b x * a' (x, i) * (b (sh i x))⁻¹ * (a (x, i))⁻¹)

/-- the slice that follows slice `t`, with the closing twist -/
def next (n : ℕ) (ζ : S → D → G) (a : Fin (n + 1) → S × D → G) : Fin (n + 1) → S × D → G :=
  Fin.snoc (fun j : Fin n => a j.succ) (fun p => ζ p.1 p.2 * a 0 p)

lemma act_glue [Fintype S] [Fintype D] (n : ℕ) (sh : D → S → S) {s : G → ℝ}
    (hsi : ∀ g, s g⁻¹ = s g) (tw : S → D → D → G) {ζ : S → D → G}
    (hζ : ∀ x i g, ζ x i * g = g * ζ x i)
    (a : Fin (n + 1) → S × D → G) (b : Fin (n + 1) → S → G) :
    act (slSh n sh) s (slTw n tw ζ) (glue n (a, b))
      = ∑ t, (eV sh s tw (a t) + eT sh s (a t) (b t) (next n ζ a t)) := by
  unfold act eV eT
  rw [Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun t _ => ?_
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [Fintype.sum_option]
  simp_rw [Fintype.sum_option]
  rw [Finset.sum_add_distrib]
  -- the four kinds of plaquettes
  have h00 : s (slTw n tw ζ (t, x) none none *
      plaq (slSh n sh) (glue n (a, b)) (t, x) none none) = s 1 := by
    simp [slTw, plaq, slSh, glue]
  have hij : ∀ i j, s (slTw n tw ζ (t, x) (some i) (some j) *
      plaq (slSh n sh) (glue n (a, b)) (t, x) (some i) (some j))
      = s (tw x i j * plaq sh (a t) x i j) := by
    intro i j; simp [slTw, plaq, slSh, glue]
  have h0i : ∀ i, s (slTw n tw ζ (t, x) none (some i) *
      plaq (slSh n sh) (glue n (a, b)) (t, x) none (some i))
      = s (b t x * next n ζ a t (x, i) * (b t (sh i x))⁻¹ * (a t (x, i))⁻¹) := by
    intro i
    refine Fin.lastCases ?_ (fun j => ?_) t
    · have h1 : (Fin.last n) + 1 = 0 := Fin.last_add_one n
      simp only [slTw, plaq, slSh, glue, next, h1, Fin.snoc_last, ite_true]
      congr 1
      rw [← mul_assoc, ← mul_assoc, ← mul_assoc, hζ x i (b (Fin.last n) x), ← mul_assoc]
    · have h1 : (Fin.castSucc j) + 1 = j.succ := Fin.coeSucc_eq_succ
      have h2 : Fin.castSucc j ≠ Fin.last n := (Fin.castSucc_lt_last j).ne
      simp only [slTw, plaq, slSh, glue, next, h1, Fin.snoc_castSucc, ite_eq_right h2, one_mul]
  have hi0 : ∀ i, s (slTw n tw ζ (t, x) (some i) none *
      plaq (slSh n sh) (glue n (a, b)) (t, x) (some i) none)
      = s (b t x * next n ζ a t (x, i) * (b t (sh i x))⁻¹ * (a t (x, i))⁻¹) := by
    intro i
    rw [← h0i i, ← hsi]
    congr 1
    have hc : ∀ g, slTw n tw ζ (t, x) none (some i) * g
        = g * slTw n tw ζ (t, x) none (some i) := by
      intro g
      simp only [slTw]
      split_ifs
      · exact hζ x i g
      · simp
    have hinv : slTw n tw ζ (t, x) (some i) none = (slTw n tw ζ (t, x) none (some i))⁻¹ := by
      simp only [slTw]; split_ifs <;> simp
    rw [hc, hinv]
    simp [plaq, slSh, glue, mul_assoc]
  rw [h00]
  simp_rw [h0i, hi0, hij]
  simp_rw [two_mul]
  rw [Finset.sum_add_distrib]
  ring

end Slices

end Confine
