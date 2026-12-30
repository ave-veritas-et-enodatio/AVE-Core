import Confine.Torus

/-!
# What the slices say about the box

The transfer kernel is symmetric and commutes with the three-phase shift, so the doubling and
purity lemmas of `Kernel.lean` apply to Wilson's partition functions.
-/

open MeasureTheory Finset

namespace Confine

set_option linter.unusedSectionVars false

section TransferProps

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  {μG : Measure G} [IsProbabilityMeasure μG]
  {S D : Type*} [Fintype S] [Fintype D]

/-- a class function -/
def IsClass (s : G → ℝ) : Prop := ∀ g h, s (h * g * h⁻¹) = s g

lemma transfer_symm [μG.IsInvInvariant] (sh : D → S → S) {s : G → ℝ} (hsc : IsClass s)
    (hsi : ∀ g, s g⁻¹ = s g) (tw : S → D → D → G) (a a' : S × D → G) :
    transfer μG sh s tw a a' = transfer μG sh s tw a' a := by
  unfold transfer
  have h : ∫ b : S → G, Real.exp (eT sh s a b a') ∂(Measure.pi fun _ => μG)
      = ∫ b : S → G, Real.exp (eT sh s a' b a) ∂(Measure.pi fun _ => μG) := by
    rw [← integral_inv_eq_self (fun b : S → G => Real.exp (eT sh s a' b a))
      (Measure.pi fun _ => μG)]
    congr 1; ext b
    congr 1
    unfold eT
    refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun i _ => ?_
    congr 1
    rw [← hsi, ← hsc _ (b x)⁻¹]
    congr 1
    simp [mul_assoc]
  rw [h]; ring

lemma eT_cshift (sh : D → S → S) {s : G → ℝ} {ζ : S → D → G}
    (hζ : ∀ x i g, ζ x i * g = g * ζ x i) (a a' : S × D → G) (b : S → G) :
    eT sh s (cshift ζ a) b (cshift ζ a') = eT sh s a b a' := by
  unfold eT cshift
  refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun i _ => ?_
  congr 2
  simp only [mul_inv_rev]
  rw [← mul_assoc (b x), ← hζ x i (b x)]
  have : ∀ u v w : G, ζ x i * u * v * w * (ζ x i)⁻¹ = u * v * w := by
    intro u v w
    rw [mul_assoc (ζ x i), mul_assoc (ζ x i), hζ x i, mul_assoc, mul_inv_cancel, mul_one]
  have h2 := this (b x * a' (x, i)) (b (sh i x))⁻¹ (a (x, i))⁻¹
  simp only [mul_assoc] at h2 ⊢
  exact h2

lemma transfer_cshift (sh : D → S → S) {s : G → ℝ} (tw : S → D → D → G) {ζ : S → D → G}
    (hζ : ∀ x i g, ζ x i * g = g * ζ x i)
    (hV : ∀ a, eV sh s tw (cshift ζ a) = eV sh s tw a) (a a' : S × D → G) :
    transfer μG sh s tw (cshift ζ a) (cshift ζ a') = transfer μG sh s tw a a' := by
  unfold transfer
  simp_rw [hV, eT_cshift sh hζ]

lemma cshift_mp [μG.IsMulLeftInvariant] (ζ : S → D → G) :
    MeasurePreserving (cshift ζ) (Measure.pi fun _ : S × D => μG)
      (Measure.pi fun _ : S × D => μG) := by
  unfold cshift
  exact measurePreserving_pi (fun _ => μG) (fun _ => μG)
    (f := fun (p : S × D) g => ζ p.1 p.2 * g)
    (fun p => measurePreserving_mul_left μG (ζ p.1 p.2))

end TransferProps

section CenterPowers

variable {G : Type*} [Group G]

/-- the powers of a central element of order dividing `N`, indexed by `ZMod N` -/
def zp (N : ℕ) (z : G) (k : ZMod N) : G := z ^ k.val

lemma zp_zero (N : ℕ) [NeZero N] (z : G) : zp N z 0 = 1 := by simp [zp]

lemma zp_add (N : ℕ) [NeZero N] {z : G} (hz : z ^ N = 1) (k l : ZMod N) :
    zp N z (k + l) = zp N z k * zp N z l := by
  unfold zp
  rw [ZMod.val_add, ← pow_eq_pow_mod _ hz, pow_add]

lemma zp_neg (N : ℕ) [NeZero N] {z : G} (hz : z ^ N = 1) (k : ZMod N) :
    zp N z (-k) = (zp N z k)⁻¹ := by
  rw [eq_inv_iff_mul_eq_one, ← zp_add N hz, neg_add_cancel, zp_zero]

lemma zp_central (N : ℕ) {z : G} (hc : ∀ g, z * g = g * z) (k : ZMod N) (g : G) :
    zp N z k * g = g * zp N z k := by
  unfold zp
  exact (Commute.pow_left (show Commute z g from hc g) _)

end CenterPowers

section Box

variable {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [T2Space G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  {μG : Measure G} [IsProbabilityMeasure μG]

/-- A partition function is positive. -/
theorem torZ_pos {s : G → ℝ} (hs : Continuous s) (z : G) (a b c d : ℕ) :
    0 < torZ μG s z a b c d := by
  unfold torZ partZ
  have hc : Continuous fun U : Site a b c d × Fin 4 → G =>
      Real.exp (act (tsh a b c d) s (ttw a b c d z) U) := by
    unfold act plaq; fun_prop
  exact integral_exp_pos (integrable_of_cont hc)

/-- multiplying the links by central factors multiplies the plaquettes by their product -/
lemma plaq_cshift {S D : Type*} (sh : D → S → S) {ζ : S → D → G}
    (hζ : ∀ x i g, ζ x i * g = g * ζ x i) (a : S × D → G) (x : S) (i j : D)
    (hflat : ζ x i * ζ (sh i x) j * (ζ (sh j x) i)⁻¹ * (ζ x j)⁻¹ = 1) :
    plaq sh (cshift ζ a) x i j = plaq sh a x i j := by
  unfold plaq cshift
  have hi : ∀ x i g, (ζ x i)⁻¹ * g = g * (ζ x i)⁻¹ := fun x i g =>
    ((show Commute (ζ x i) g from hζ x i g).inv_left)
  simp only [mul_inv_rev]
  set A := a (x, i)
  set B := a (sh i x, j)
  set C := (a (sh j x, i))⁻¹
  set E := (a (x, j))⁻¹
  calc ζ x i * A * (ζ (sh i x) j * B) * (C * (ζ (sh j x) i)⁻¹) * (E * (ζ x j)⁻¹)
      = (ζ x i * ζ (sh i x) j * (ζ (sh j x) i)⁻¹ * (ζ x j)⁻¹) * (A * B * C * E) := by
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
    _ = A * B * C * E := by rw [hflat, one_mul]

lemma seam_central {z : G} (hz : ∀ g, z * g = g * z) (b c d : ℕ) :
    ∀ x i g, seam b c d z x i * g = g * seam b c d z x i := by
  intro x i g; unfold seam; split_ifs
  · exact hz g
  · simp

lemma seam_flat (b c d : ℕ) (z : G) (x : Fin b × Fin c × Fin d) (i j : Fin 3) :
    seam b c d z x i * seam b c d z (sh3 b c d i x) j * (seam b c d z (sh3 b c d j x) i)⁻¹
      * (seam b c d z x j)⁻¹ = 1 := by
  rcases eq_or_ne i j with rfl | h
  · group
  · obtain ⟨x, y, w⟩ := x
    fin_cases i <;> fin_cases j <;> simp_all [seam, sh3]

lemma eV_seam {z : G} (hz : ∀ g, z * g = g * z) (s : G → ℝ) (b c d : ℕ)
    (a : (Fin b × Fin c × Fin d) × Fin 3 → G) :
    eV (sh3 b c d) s (fun _ _ _ => 1) (cshift (seam b c d z) a)
      = eV (sh3 b c d) s (fun _ _ _ => 1) a := by
  unfold eV
  refine Finset.sum_congr rfl fun x _ => ?_
  congr 1
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [plaq_cshift _ (seam_central hz b c d) a x i j (seam_flat b c d z x i j)]

/-- the three-phase (or `N`-phase) shift of the links that cross the cross-section -/
noncomputable def seamAct [μG.IsMulLeftInvariant] (N : ℕ) [NeZero N] {z : G} (hN : z ^ N = 1)
    (b c d : ℕ) :
    CycAct N (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG) where
  r := fun k => cshift (seam b c d (zp N z k))
  cont := fun k => by unfold cshift; fun_prop
  mp := fun k => cshift_mp _
  zero := by
    intro x; ext p
    simp [cshift, seam, zp_zero]
  add := by
    intro k l x; ext p
    simp only [cshift, seam, zp_add N hN]
    split_ifs <;> simp [mul_assoc]

/-- the box with `n+1` time steps as a trace -/
lemma torZ_eq_trace0 [μG.IsMulLeftInvariant] {s : G → ℝ} (hs : Continuous s)
    (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G} (hz : ∀ g, z * g = g * z)
    (hN : z ^ N = 1) (n b c d : ℕ) (k : ZMod N) :
    torZ μG s (zp N z k) (n + 1) b c d
      = twTr (seamAct (μG := μG) N hN b c d)
          (pw (Measure.pi fun _ : (Fin b × Fin c × Fin d) × Fin 3 => μG)
            (transfer μG (sh3 b c d) s (fun _ _ _ => 1)) n) k := by
  rw [torZ_slice0, partZ_sliced n (sh3 b c d) hs hsi (fun _ _ _ => 1)
    (seam_central (zp_central N hz k) b c d) (eV_seam (zp_central N hz k) s b c d)]
  rfl

/-- the box cut across direction 2 as a trace -/
lemma torZ_eq_trace2 {s : G → ℝ} (hs : Continuous s) (hsi : ∀ g, s g⁻¹ = s g) (z : G)
    (a b n d : ℕ) :
    torZ μG s z a b (n + 1) d
      = ∫ x, pw (Measure.pi fun _ : (Fin a × Fin b × Fin d) × Fin 3 => μG)
          (transfer μG (sh3 a b d) s (tw3 a b d z)) n x x
          ∂(Measure.pi fun _ : (Fin a × Fin b × Fin d) × Fin 3 => μG) := by
  have h1 : ∀ x : (Fin a × Fin b × Fin d) × Fin 3 → G,
      cshift (fun _ _ => (1 : G)) x = x := by
    intro x; ext p; simp [cshift]
  rw [torZ_slice2, partZ_sliced n (sh3 a b d) hs hsi (tw3 a b d z)
    (ζ := fun _ _ => 1) (by simp) (by intro a; rw [h1])]
  simp_rw [h1]

/-- The total weight of all states that carry a net phase, i.e. of all sectors except the
"zero sequence":  `Z - (1/N) ∑ₖ Zₖ`. -/
noncomputable def lone (μG : Measure G) (s : G → ℝ) (N : ℕ) [NeZero N] (z : G)
    (a b c d : ℕ) : ℝ :=
  torZ μG s 1 a b c d - (1 / N) * ∑ k : ZMod N, torZ μG s (zp N z k) a b c d

/-- Doubling the time extent, for any projection `a` on phase sequences. -/
theorem box_sector [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ}
    (hs : Continuous s) (hsc : IsClass s)
    (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G} (hz : ∀ g, z * g = g * z)
    (hN : z ^ N = 1) {a : ZMod N → ℝ} (ha1 : ∀ j, ∑ k, a k * a (j - k) = a j)
    (ha2 : ∀ k, a (-k) = a k) (m b c d : ℕ) :
    0 ≤ ∑ k, a k * torZ μG s (zp N z k) (2 * (m + 1)) b c d ∧
    ∑ k, a k * torZ μG s (zp N z k) (2 * (2 * (m + 1))) b c d
      ≤ (∑ k, a k * torZ μG s (zp N z k) (2 * (m + 1)) b c d) ^ 2 := by
  have hTc := transfer_cont (μG := μG) (sh3 b c d) hs (fun _ _ _ => (1:G))
  have hTs := transfer_symm (μG := μG) (sh3 b c d) hsc hsi (fun _ _ _ => (1:G))
  have hTi : Inv (seamAct (μG := μG) N hN b c d)
      (transfer μG (sh3 b c d) s (fun _ _ _ => (1:G))) := fun k x y =>
    transfer_cshift (sh3 b c d) _ (seam_central (zp_central N hz k) b c d)
      (eV_seam (zp_central N hz k) s b c d) x y
  have key := sector_doubling_pw (seamAct (μG := μG) N hN b c d) hTc hTs hTi ha1 ha2 m
  rw [show 2 * (2 * (m + 1)) = (4 * m + 3) + 1 by ring, show 2 * (m + 1) = (2 * m + 1) + 1 by ring]
  simp_rw [torZ_eq_trace0 hs hsi N hz hN]
  exact key

/-- **Doubling the time extent squares the weight of the lone-phase states.** -/
theorem lone_doubling [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ}
    (hs : Continuous s) (hsc : IsClass s)
    (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G} (hz : ∀ g, z * g = g * z)
    (hN : z ^ N = 1) (m b c d : ℕ) :
    0 ≤ lone μG s N z (2 * (m + 1)) b c d ∧
    lone μG s N z (2 * (2 * (m + 1))) b c d ≤ lone μG s N z (2 * (m + 1)) b c d ^ 2 := by
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne N)
  set a : ZMod N → ℝ := fun k => (if k = 0 then 1 else 0) - 1 / N with ha
  have hcard : ∑ _k : ZMod N, (1 : ℝ) = N := by simp
  have ha1 : ∀ j, ∑ k, a k * a (j - k) = a j := by
    intro j
    have e : ∀ k, a k * a (j - k) = (if k = 0 then (if j = 0 then (1:ℝ) else 0) else 0)
        - 1 / N * (if k = 0 then 1 else 0) - 1 / N * (if k = j then 1 else 0)
        + 1 / N * (1 / N) * 1 := by
      intro k
      simp only [ha]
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
    simp only [Finset.sum_ite_eq', Finset.mem_univ, ite_true, ha]
    field_simp
    ring
  have ha2 : ∀ k, a (-k) = a k := by intro k; simp [ha]
  have key := box_sector (μG := μG) hs hsc hsi N hz hN ha1 ha2 m b c d
  have hl : ∀ n, lone μG s N z n b c d = ∑ k, a k * torZ μG s (zp N z k) n b c d := by
    intro n
    unfold lone
    simp only [ha, sub_mul, ite_mul, one_mul, zero_mul]
    rw [Finset.sum_sub_distrib, Finset.sum_ite_eq' Finset.univ (0 : ZMod N), Finset.mul_sum]
    simp [zp_zero]
  rw [hl, hl]
  exact key

/-- The weight of the balanced states (the "zero sequence"). -/
noncomputable def balanced (μG : Measure G) (s : G → ℝ) (N : ℕ) [NeZero N] (z : G)
    (a b c d : ℕ) : ℝ := (1 / N) * ∑ k : ZMod N, torZ μG s (zp N z k) a b c d

/-- The same doubling inequality for the balanced states. -/
theorem balanced_doubling [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ}
    (hs : Continuous s) (hsc : IsClass s)
    (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G} (hz : ∀ g, z * g = g * z)
    (hN : z ^ N = 1) (m b c d : ℕ) :
    balanced μG s N z (2 * (2 * (m + 1))) b c d ≤ balanced μG s N z (2 * (m + 1)) b c d ^ 2 := by
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne N)
  have key := (box_sector (μG := μG) hs hsc hsi N hz hN (a := fun _ => 1 / (N : ℝ))
    (by intro j; simp; field_simp) (by intro k; rfl) m b c d).2
  unfold balanced
  rw [Finset.mul_sum, Finset.mul_sum]
  exact key

/-- A twist can only lower the partition function (even time extent). -/
theorem torZ_twist_le [μG.IsMulLeftInvariant] [μG.IsInvInvariant] {s : G → ℝ}
    (hs : Continuous s) (hsc : IsClass s)
    (hsi : ∀ g, s g⁻¹ = s g) (N : ℕ) [NeZero N] {z : G} (hz : ∀ g, z * g = g * z)
    (hN : z ^ N = 1) (m b c d : ℕ) (k : ZMod N) :
    torZ μG s (zp N z k) (2 * (m + 1)) b c d ≤ torZ μG s 1 (2 * (m + 1)) b c d := by
  have hTc := transfer_cont (μG := μG) (sh3 b c d) hs (fun _ _ _ => (1:G))
  have hTs := transfer_symm (μG := μG) (sh3 b c d) hsc hsi (fun _ _ _ => (1:G))
  have hTi : Inv (seamAct (μG := μG) N hN b c d)
      (transfer μG (sh3 b c d) s (fun _ _ _ => (1:G))) := fun k x y =>
    transfer_cshift (sh3 b c d) _ (seam_central (zp_central N hz k) b c d)
      (eV_seam (zp_central N hz k) s b c d) x y
  have key := twTr_le (seamAct (μG := μG) N hN b c d) hTc hTs hTi m k
  rw [← torZ_eq_trace0 hs hsi N hz hN, ← torZ_eq_trace0 hs hsi N hz hN, zp_zero] at key
  exact key

/-- Doubling direction 2 at most squares the partition function, with or without twist. -/
theorem torZ_double_le [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s) (hsc : IsClass s)
    (hsi : ∀ g, s g⁻¹ = s g) (z : G) (a b m d : ℕ) :
    torZ μG s z a b (2 * (2 * (m + 1))) d ≤ torZ μG s z a b (2 * (m + 1)) d ^ 2 := by
  rw [show 2 * (2 * (m + 1)) = (4 * m + 3) + 1 by ring, show 2 * (m + 1) = (2 * m + 1) + 1 by ring,
    torZ_eq_trace2 hs hsi, torZ_eq_trace2 hs hsi]
  exact tr_double_le (transfer_cont _ hs _) (transfer_symm _ hsc hsi _) m

/-- **Purity improves quadratically under doubling of direction 2**, with or without twist. -/
theorem torZ_purity [μG.IsInvInvariant] {s : G → ℝ} (hs : Continuous s) (hsc : IsClass s)
    (hsi : ∀ g, s g⁻¹ = s g) (z : G) (a b m d : ℕ) :
    torZ μG s z a b (2 * (2 * (m + 1))) d ^ 2 - torZ μG s z a b (2 * (2 * (2 * (m + 1)))) d
      ≤ (torZ μG s z a b (2 * (m + 1)) d ^ 2 - torZ μG s z a b (2 * (2 * (m + 1))) d) ^ 2 / 2 := by
  rw [show 2 * (2 * (2 * (m + 1))) = (8 * m + 7) + 1 by ring,
    show 2 * (2 * (m + 1)) = (4 * m + 3) + 1 by ring, show 2 * (m + 1) = (2 * m + 1) + 1 by ring,
    torZ_eq_trace2 hs hsi, torZ_eq_trace2 hs hsi, torZ_eq_trace2 hs hsi]
  exact purity (transfer_cont _ hs _) (transfer_symm _ hsc hsi _) m

end Box

end Confine
