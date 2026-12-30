/- C7 test 4. SHOULD SHOW: compiles. The definitions behave as a reader expects:
   beta = 0 gives leak 0; the lone share lies in [0, 1 - 1/N]; no twist = plain box; gaugeT
   invariance (nowhere in the author's files); the twist can be moved. -/
import Confine.Main
open MeasureTheory Finset Confine

section Measure
example : (inferInstance : MeasurableSpace (SU 3)) = borel (SU 3) := BorelSpace.measurable_eq
example : (inferInstance : TopologicalSpace (SU 3))
    = TopologicalSpace.induced Subtype.val inferInstance := rfl
example : haarSU 3 Set.univ = 1 := measure_univ
example (g : SU 3) : ((g⁻¹ : SU 3) : Matrix (Fin 3) (Fin 3) ℂ)
    = star (g : Matrix (Fin 3) (Fin 3) ℂ) := rfl
example : phase 3 ≠ 1 := by
  intro h
  have h2 := tr_balanced 3 (by norm_num) 1
  have h3 : ∀ k : ZMod 3, zp 3 (phase 3) k = 1 := by intro k; unfold zp; rw [h, one_pow]
  simp [h3, tr, Matrix.trace_one] at h2
end Measure

section Share
theorem t_beta_zero (n L : ℕ) : boxDefect (haarSU n) (wilson n 0) L = 0 := by
  have h : wilson n 0 = fun g => 0 * wilson n 1 g := by funext g; unfold wilson; ring
  rw [h]; exact boxDefect_zero (haarSU n) (wilson n 1) L

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  {μG : Measure G} [IsProbabilityMeasure μG]

/-- ceiling 1 - 1/N, for every shape -/
theorem t_share_le {s : G → ℝ} (hs : Continuous s) (N : ℕ) [NeZero N] (z : G) (a b c d : ℕ) :
    loneShare μG s N z a b c d ≤ 1 - 1 / N := by
  have hN : (0:ℝ) < N := Nat.cast_pos.mpr (NeZero.pos N)
  have p := torZ_pos (μG := μG) hs 1 a b c d
  have h : torZ μG s 1 a b c d ≤ ∑ k : ZMod N, torZ μG s (zp N z k) a b c d := by
    have := Finset.single_le_sum (f := fun k : ZMod N => torZ μG s (zp N z k) a b c d)
      (fun k _ => (torZ_pos (μG := μG) hs _ a b c d).le) (Finset.mem_univ 0)
    simpa [zp_zero] using this
  unfold loneShare lone
  rw [div_le_iff₀ p]
  have h2 := mul_le_mul_of_nonneg_left h (show (0:ℝ) ≤ 1 / N by positivity)
  linarith

/-- floor 0, when the first side is even -/
theorem t_share_nonneg [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ}
    (hs : Continuous s) (hsc : IsClass s) (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G}
    (hz : ∀ g, z * g = g * z) (hN : z ^ N = 1) (m b c d : ℕ) :
    0 ≤ loneShare μG s N z (2 * (m + 1)) b c d :=
  div_nonneg (lone_doubling (μG := μG) hs hsc hsi N hz hN m b c d).1 (torZ_pos hs 1 _ b c d).le

/-- one phase (n = 1): the share is 0 whatever the coupling, so `SU_one_box 1` is empty -/
theorem t_share_one {s : G → ℝ} (z : G) (a b c d : ℕ) : loneShare μG s 1 z a b c d = 0 := by
  unfold loneShare lone
  have : ∑ k : ZMod 1, torZ μG s (zp 1 z k) a b c d = torZ μG s 1 a b c d := by
    rw [Finset.sum_eq_single (0 : ZMod 1) (fun k _ hk => absurd (Subsingleton.elim k 0) hk)
      (fun h => absurd (Finset.mem_univ _) h), zp_zero]
  rw [this]; simp

theorem t_no_twist (s : G → ℝ) (a b c d : ℕ) :
    torZ μG s 1 a b c d = partZ μG (tsh a b c d) s (fun _ _ _ => 1) := by
  unfold torZ
  congr 1
  funext x μ ν
  exact ttw_one a b c d x μ ν
end Share

section Gauge
variable {G : Type*} [Group G]

/-- turn the frame at every point -/
def gaugeT {V D : Type*} (sh : D → V → V) (h : V → G) (U : V × D → G) : V × D → G :=
  fun p => h p.1 * U p * (h (sh p.2 p.1))⁻¹

theorem t_plaq_gauge {V D : Type*} (sh : D → V → V)
    (hc : ∀ μ ν x, sh μ (sh ν x) = sh ν (sh μ x)) (h : V → G) (U : V × D → G) (x : V) (μ ν : D) :
    plaq sh (gaugeT sh h U) x μ ν = h x * plaq sh U x μ ν * (h x)⁻¹ := by
  dsimp only [plaq, gaugeT]
  rw [hc ν μ x]
  group

theorem t_tsh_comm (a b c d : ℕ) (μ ν : Fin 4) (x : Site a b c d) :
    tsh a b c d μ (tsh a b c d ν x) = tsh a b c d ν (tsh a b c d μ x) := by
  obtain ⟨t, x, y, w⟩ := x
  fin_cases μ <;> fin_cases ν <;> rfl

theorem t_ttw_central {z : G} (hz : ∀ g, z * g = g * z) (a b c d : ℕ) (x : Site a b c d)
    (μ ν : Fin 4) (g : G) : ttw a b c d z x μ ν * g = g * ttw a b c d z x μ ν := by
  unfold ttw
  split_ifs <;> first | exact hz g | exact (show Commute z g from hz g).inv_left | simp

/-- the energy, twisted or not, does not see the frames -/
theorem t_act_gauge {s : G → ℝ} (hsc : IsClass s) {z : G} (hz : ∀ g, z * g = g * z)
    (a b c d : ℕ) (h : Site a b c d → G) (U : Site a b c d × Fin 4 → G) :
    act (tsh a b c d) s (ttw a b c d z) (gaugeT (tsh a b c d) h U)
      = act (tsh a b c d) s (ttw a b c d z) U := by
  unfold act
  refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun μ _ =>
    Finset.sum_congr rfl fun ν _ => ?_
  rw [t_plaq_gauge _ (t_tsh_comm a b c d)]
  have e := t_ttw_central hz a b c d x μ ν (h x)
  set T := ttw a b c d z x μ ν
  set P := plaq (tsh a b c d) U x μ ν
  have : T * (h x * P * (h x)⁻¹) = h x * (T * P) * (h x)⁻¹ := by
    calc T * (h x * P * (h x)⁻¹) = (T * h x) * P * (h x)⁻¹ := by simp only [mul_assoc]
      _ = (h x * T) * P * (h x)⁻¹ := by rw [e]
      _ = h x * (T * P) * (h x)⁻¹ := by simp only [mul_assoc]
  rw [this, hsc]

example (β : ℝ) (a b c d : ℕ) (h : Site a b c d → SU 3) (U : Site a b c d × Fin 4 → SU 3) :
    act (tsh a b c d) (wilson 3 β) (ttw a b c d (phase 3)) (gaugeT (tsh a b c d) h U)
      = act (tsh a b c d) (wilson 3 β) (ttw a b c d (phase 3)) U :=
  t_act_gauge (wilson_class 3 β) (phase_central 3) a b c d h U
end Gauge

section Twist
variable {G : Type*} [Group G]

lemma t_plaq_cshift {V D : Type*} (sh : D → V → V) {ζ : V → D → G}
    (hζ : ∀ x i g, ζ x i * g = g * ζ x i) (a : V × D → G) (x : V) (i j : D) :
    plaq sh (cshift ζ a) x i j
      = (ζ x i * ζ (sh i x) j * (ζ (sh j x) i)⁻¹ * (ζ x j)⁻¹) * plaq sh a x i j := by
  unfold plaq cshift
  have hi : ∀ x i g, (ζ x i)⁻¹ * g = g * (ζ x i)⁻¹ := fun x i g =>
    ((show Commute (ζ x i) g from hζ x i g).inv_left)
  simp only [mul_inv_rev]
  set A := a (x, i)
  set B := a (sh i x, j)
  set C := (a (sh j x, i))⁻¹
  set E := (a (x, j))⁻¹
  rw [← hi (sh j x) i C, ← hi x j E]
  simp only [mul_assoc]
  congr 1
  rw [← mul_assoc A, ← hζ (sh i x) j A, mul_assoc]
  congr 1
  rw [← mul_assoc A, ← mul_assoc (A * B), ← hi (sh j x) i (A * B)]
  simp only [mul_assoc]
  congr 1
  rw [← mul_assoc B, ← mul_assoc A, ← mul_assoc (A * (B * C)), ← hi x j (A * (B * C))]
  simp only [mul_assoc]

variable [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  {μG : Measure G} [IsProbabilityMeasure μG]

/-- the twist may be moved, cell by cell, by any central turn of the links: only its class counts -/
theorem t_twist_moves [μG.IsMulLeftInvariant] {V D : Type*} [Fintype V] [Fintype D]
    (sh : D → V → V) {s : G → ℝ} (hs : Continuous s) {ζ : V → D → G}
    (hζ : ∀ x i g, ζ x i * g = g * ζ x i) (tw : V → D → D → G) :
    partZ μG sh s
        (fun x i j => tw x i j * (ζ x i * ζ (sh i x) j * (ζ (sh j x) i)⁻¹ * (ζ x j)⁻¹))
      = partZ μG sh s tw := by
  have hmp := cshift_mp (μG := μG) ζ
  have hc : Continuous fun U : V × D → G => Real.exp (act sh s tw U) := by
    unfold act plaq; fun_prop
  have e : ∀ U : V × D → G, act sh s
      (fun x i j => tw x i j * (ζ x i * ζ (sh i x) j * (ζ (sh j x) i)⁻¹ * (ζ x j)⁻¹)) U
      = act sh s tw (cshift ζ U) := by
    intro U; unfold act
    refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun i _ =>
      Finset.sum_congr rfl fun j _ => ?_
    rw [t_plaq_cshift sh hζ, mul_assoc]
  unfold partZ
  simp_rw [e]
  have := integral_map (μ := Measure.pi fun _ : V × D => μG) (φ := cshift ζ)
    hmp.measurable.aemeasurable (f := fun U => Real.exp (act sh s tw U)) hc.aestronglyMeasurable
  rw [hmp.map_eq] at this
  exact this.symm

/-- the whole twisted column of cells may also be slid one step along direction 0 -/
def ttwAt (a b c d : ℕ) (t₀ : Fin a) (x₀ : Fin b) (z : G) (p : Site a b c d) (μ ν : Fin 4) : G :=
  if p.1 = t₀ ∧ p.2.1 = x₀ then planeTw z μ ν else 1

theorem t_twist_slides (s : G → ℝ) (z : G) (a b c d : ℕ) (t₀ : Fin a) (x₀ : Fin b) :
    partZ μG (tsh a b c d) s (ttwAt a b c d t₀ x₀ z)
      = partZ μG (tsh a b c d) s (ttwAt a b c d (finRotate a t₀) x₀ z) := by
  refine partZ_congr ((finRotate a).prodCongr (Equiv.refl _)) (Equiv.refl _) ?_ ?_
  · intro μ x
    obtain ⟨t, x, y, w⟩ := x
    fin_cases μ <;> rfl
  · intro x μ ν
    simp [ttwAt]
end Twist
