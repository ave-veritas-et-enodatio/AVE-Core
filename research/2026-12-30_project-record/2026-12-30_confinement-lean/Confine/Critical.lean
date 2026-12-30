import Confine.Decoy

/-!
# Where confinement could be lost

The box test number depends continuously on the coupling.  So the couplings at which some box passes
form an open set, and if that set is not everything there is a first coupling at which every box, of
every size, fails.  For the count of three alone such a coupling exists.  For color nobody has
excluded it: that is the open step on the grid.
-/

open MeasureTheory Finset

namespace Confine

set_option linter.unusedSectionVars false

section Critical

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  (μG : Measure G) [IsProbabilityMeasure μG]

/-- the partition function is continuous in the coupling -/
lemma torZ_coupling_cont {s : G → ℝ} (hs : Continuous s) (a b c d : ℕ) :
    Continuous fun β : ℝ => torZ μG (fun g => β * s g) 1 a b c d := by
  unfold torZ partZ
  refine cont_integral (μ := Measure.pi fun _ : Site a b c d × Fin 4 => μG)
    (F := fun (β : ℝ) U => Real.exp (act (tsh a b c d) (fun g => β * s g) (ttw a b c d 1) U)) ?_
  unfold act plaq
  fun_prop

/-- the box test number is continuous in the coupling -/
lemma boxDefect_coupling_cont {s : G → ℝ} (hs : Continuous s) (L : ℕ) :
    Continuous fun β : ℝ => boxDefect μG (fun g => β * s g) L := by
  unfold boxDefect
  refine continuous_const.sub ((torZ_coupling_cont μG hs _ _ _ _).div
    ((torZ_coupling_cont μG hs _ _ _ _).pow 2) fun β => ?_)
  exact (pow_pos (torZ_pos (continuous_const.mul hs) 1 _ _ _ _) 2).ne'

/-- at zero coupling every box passes: all links are independent -/
lemma boxDefect_zero (s : G → ℝ) (L : ℕ) : boxDefect μG (fun g => 0 * s g) L = 0 := by
  have h : ∀ a b c d : ℕ, torZ μG (fun g => 0 * s g) 1 a b c d = 1 := by
    intro a b c d
    unfold torZ partZ act
    simp
  unfold boxDefect
  rw [h, h]; norm_num

/-- **Where confinement could be lost.**  Either at every coupling some box passes the test, or
there is a first coupling `βc > 0` at which every box of every even size fails, while below it some
box always passes. -/
theorem first_failure {s : G → ℝ} (hs : Continuous s) :
    (∀ β : ℝ, 0 ≤ β → ∃ L : ℕ, Even L ∧ 0 < L ∧ boxDefect μG (fun g => β * s g) L < 1 / 50) ∨
    ∃ βc : ℝ, 0 < βc ∧
      (∀ β : ℝ, 0 ≤ β → β < βc →
        ∃ L : ℕ, Even L ∧ 0 < L ∧ boxDefect μG (fun g => β * s g) L < 1 / 50) ∧
      ∀ L : ℕ, Even L → 0 < L → 1 / 50 ≤ boxDefect μG (fun g => βc * s g) L := by
  set B : Set ℝ := {β | 0 ≤ β ∧ ∀ L : ℕ, Even L → 0 < L →
    1 / 50 ≤ boxDefect μG (fun g => β * s g) L} with hB
  have hclosed : IsClosed B := by
    have : B = Set.Ici 0 ∩ ⋂ L : ℕ, ⋂ _ : Even L, ⋂ _ : 0 < L,
        {β | 1 / 50 ≤ boxDefect μG (fun g => β * s g) L} := by
      ext β; simp [hB]
    rw [this]
    refine isClosed_Ici.inter (isClosed_iInter fun L => isClosed_iInter fun _ =>
      isClosed_iInter fun _ => isClosed_le continuous_const (boxDefect_coupling_cont μG hs L))
  have hout : ∀ β : ℝ, 0 ≤ β → β ∉ B →
      ∃ L : ℕ, Even L ∧ 0 < L ∧ boxDefect μG (fun g => β * s g) L < 1 / 50 := by
    intro β hβ hn
    by_contra hcon
    push Not at hcon
    exact hn ⟨hβ, hcon⟩
  by_cases hne : B.Nonempty
  · right
    have hbdd : BddBelow B := ⟨0, fun β hβ => hβ.1⟩
    have hmem : sInf B ∈ B := hclosed.csInf_mem hne hbdd
    refine ⟨sInf B, lt_of_le_of_ne hmem.1 ?_, ?_, hmem.2⟩
    · intro h0
      have := hmem.2 2 (by decide) (by norm_num)
      rw [← h0, boxDefect_zero] at this
      norm_num at this
    · intro β hβ hlt
      exact hout β hβ fun hin => absurd (csInf_le hbdd hin) (not_le.mpr hlt)
  · left
    intro β hβ
    exact hout β hβ fun hin => hne ⟨β, hin⟩

end Critical

/-- **The count of three alone has a melting point.**  There is a coupling `βc` between `0` and `5`
at which every box fails; below it some box passes, so the lone phase is held there. -/
theorem count_of_three_melts :
    ∃ βc : ℝ, 0 < βc ∧ βc ≤ 5 ∧
      (∀ β : ℝ, 0 ≤ β → β < βc →
        ∃ L : ℕ, Even L ∧ 0 < L ∧ boxDefect haarCount3 (wilson3 β) L < 1 / 50) ∧
      ∀ L : ℕ, Even L → 0 < L → 1 / 50 ≤ boxDefect haarCount3 (wilson3 βc) L := by
  have hlin : ∀ β : ℝ, wilson3 β = fun g => β * wilson3 1 g := by
    intro β; funext g; unfold wilson3; ring
  have h5 := (count_of_three_lets_go (β := 5) le_rfl).2
  rcases first_failure haarCount3 (s := wilson3 1) continuous_of_discreteTopology with h | h
  · obtain ⟨L, h1, h2, h3⟩ := h 5 (by norm_num)
    rw [← hlin] at h3
    exact absurd (h5 L h1 h2) (not_le.mpr h3)
  · obtain ⟨βc, h1, h2, h3⟩ := h
    refine ⟨βc, h1, ?_, ?_, ?_⟩
    · by_contra hcon
      push Not at hcon
      obtain ⟨L, a1, a2, a3⟩ := h2 5 (by norm_num) hcon
      rw [← hlin] at a3
      exact absurd (h5 L a1 a2) (not_le.mpr a3)
    · intro β hβ hlt
      rw [hlin]; exact h2 β hβ hlt
    · rw [hlin]; exact h3

/-- **For color: the open step on the grid, as one alternative.**  Either every coupling has a box
that passes, and then color is held at every coupling, or there is a first coupling `βc` at which
every box of every even size fails.  A failed box does not mean that color is free: at a jump between
two resting states every box fails, and both states may hold color. -/
theorem SU_first_failure (n : ℕ) [NeZero n] :
    (∀ β : ℝ, 0 ≤ β → ∃ L : ℕ, Even L ∧ 0 < L ∧ boxDefect (haarSU n) (wilson n β) L < 1 / 50) ∨
    ∃ βc : ℝ, 0 < βc ∧
      (∀ β : ℝ, 0 ≤ β → β < βc →
        ∃ L : ℕ, Even L ∧ 0 < L ∧ boxDefect (haarSU n) (wilson n β) L < 1 / 50) ∧
      ∀ L : ℕ, Even L → 0 < L → 1 / 50 ≤ boxDefect (haarSU n) (wilson n βc) L := by
  have hlin : ∀ β : ℝ, wilson n β = fun g => β * wilson n 1 g := by
    intro β; funext g; unfold wilson; ring
  rcases first_failure (haarSU n) (wilson_cont n 1) with h | ⟨βc, h1, h2, h3⟩
  · left; intro β hβ; rw [hlin]; exact h β hβ
  · right
    refine ⟨βc, h1, ?_, ?_⟩
    · intro β hβ hlt; rw [hlin]; exact h2 β hβ hlt
    · rw [hlin]; exact h3

/-- the trace of the inverse is the complex conjugate of the trace -/
lemma tr_inv_conj {n : ℕ} (g : SU n) : tr g⁻¹ = (starRingEnd ℂ) (tr g) := by
  have e : ((g⁻¹ : SU n) : Matrix (Fin n) (Fin n) ℂ) = star (g : Matrix (Fin n) (Fin n) ℂ) := rfl
  unfold tr
  rw [e, Matrix.star_eq_conjTranspose, Matrix.trace_conjTranspose]; rfl

/-- A fixed `X` in `SU(n)` that multiplies the trace of every element by one number `c` is `c` times
the unit matrix, and `c` is a whole `n`-th of a turn: `c ^ n = 1`. -/
theorem trace_turn {n : ℕ} (hn : 0 < n) {X : SU n} {c : ℂ} (h : ∀ g : SU n, tr (X * g) = c * tr g) :
    c ^ n = 1 ∧ (X : Matrix (Fin n) (Fin n) ℂ) = c • 1 := by
  have hn' : (n:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr hn.ne'
  have t1 : tr (1 : SU n) = n := by simp [tr, Matrix.trace_one]
  have h1 : tr X = c * n := by simpa [t1] using h 1
  have h2 : (n:ℂ) = c * (starRingEnd ℂ) (tr X) := by
    have := h X⁻¹; rwa [mul_inv_cancel, t1, tr_inv_conj] at this
  have hc : c * (starRingEnd ℂ) c = 1 := by
    rw [h1, map_mul, Complex.conj_natCast, ← mul_assoc] at h2
    exact mul_right_cancel₀ hn' (by rw [one_mul]; exact h2.symm)
  have hX : (X : Matrix (Fin n) (Fin n) ℂ) = c • 1 := by
    set M := (X : Matrix (Fin n) (Fin n) ℂ) with hM
    have u : M * M.conjTranspose = 1 := by
      have := (Matrix.mem_specialUnitaryGroup_iff.mp X.2).1
      rw [Matrix.mem_unitaryGroup_iff] at this; exact this
    have hT : Matrix.trace M = c * n := h1
    have hT' : Matrix.trace M.conjTranspose = (starRingEnd ℂ) c * n := by
      rw [Matrix.trace_conjTranspose, hT]; simp
    have z : Matrix.trace ((M - c • 1) * (M - c • 1).conjTranspose) = 0 := by
      rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_smul, Matrix.conjTranspose_one,
        sub_mul, mul_sub, mul_sub, u]
      simp only [Matrix.mul_smul, Matrix.smul_mul, mul_one, one_mul, Matrix.trace_sub,
        Matrix.trace_smul, Matrix.trace_one, Fintype.card_fin, hT, hT', smul_eq_mul]
      have : star c = (starRingEnd ℂ) c := rfl
      rw [this]
      linear_combination (-(n:ℂ)) * hc
    open ComplexOrder in
    have := Matrix.trace_mul_conjTranspose_self_eq_zero_iff.mp z
    exact sub_eq_zero.mp this
  refine ⟨?_, hX⟩
  have d := (Matrix.mem_specialUnitaryGroup_iff.mp X.2).2
  rw [hX, Matrix.det_smul, Matrix.det_one, mul_one, Fintype.card_fin] at d
  exact d

/-- **If fixed turns on the links only multiply what each cell reads by a fixed number, that number
is a whole `n`-th of a turn.**  Any fixed elements `a l`, `b l` of `SU(n)` on both sides of every link
`l` of the whole grid, and the reading that the action uses, the trace.  So a slow turn that is the
same for every field does not exist for color, and slow turns are what the argument for
two-dimensional spin models uses.  Turns that depend on the field are not covered.

This statement and its proof are due to a reader in the independent check of 2026-12-30.  The version
before it had asked for both readings of a cell, which already contained the conclusion. -/
theorem grid_turn {n : ℕ} (hn : 0 < n) {V D : Type*} [DecidableEq V] [DecidableEq D]
    (sh : D → V → V) (a b : V × D → SU n) (c : V → D → D → ℂ)
    (h : ∀ (U : V × D → SU n) x μ ν,
      tr (plaq sh (fun l => a l * U l * b l) x μ ν) = c x μ ν * tr (plaq sh U x μ ν))
    (x : V) {μ ν : D} (hμν : μ ≠ ν) (hx : sh ν x ≠ x) : c x μ ν ^ n = 1 := by
  refine (trace_turn hn (X := b (x, μ) * (a (sh μ x, ν) * b (sh μ x, ν))
    * (a (sh ν x, μ) * b (sh ν x, μ))⁻¹ * (a (x, ν) * b (x, ν))⁻¹ * a (x, μ)) fun g => ?_).1
  have k := h (Function.update 1 (x, μ) g) x μ ν
  have n1 : ((sh μ x, ν) : V × D) ≠ (x, μ) := fun e => hμν (Prod.ext_iff.mp e).2.symm
  have n2 : ((sh ν x, μ) : V × D) ≠ (x, μ) := fun e => hx (Prod.ext_iff.mp e).1
  have n3 : ((x, ν) : V × D) ≠ (x, μ) := fun e => hμν (Prod.ext_iff.mp e).2.symm
  simp only [plaq, Function.update_self, Function.update_of_ne n1, Function.update_of_ne n2,
    Function.update_of_ne n3, Pi.one_apply, mul_one, inv_one] at k
  rw [← k]
  have cyc : ∀ p q : SU n, tr (p * q) = tr (q * p) := fun p q => by
    unfold tr; exact Matrix.trace_mul_comm _ _
  set K := (a (sh μ x, ν) * b (sh μ x, ν)) * (a (sh ν x, μ) * b (sh ν x, μ))⁻¹
    * (a (x, ν) * b (x, ν))⁻¹ with hK
  have e1 : b (x, μ) * (a (sh μ x, ν) * b (sh μ x, ν)) * (a (sh ν x, μ) * b (sh ν x, μ))⁻¹
      * (a (x, ν) * b (x, ν))⁻¹ * a (x, μ) * g = (b (x, μ) * K) * (a (x, μ) * g) := by
    rw [hK]; group
  have e2 : a (x, μ) * g * b (x, μ) * (a (sh μ x, ν) * b (sh μ x, ν))
      * (a (sh ν x, μ) * b (sh ν x, μ))⁻¹ * (a (x, ν) * b (x, ν))⁻¹
      = (a (x, μ) * g) * (b (x, μ) * K) := by rw [hK]; group
  rw [e1, e2, cyc]

end Confine
