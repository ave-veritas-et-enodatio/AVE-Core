import Confine.Gap
import Confine.Count
import Confine.Network

/-!
# The count of phases alone lets go

Keep only the count of three (or of `N`) phases and drop the mixing of phases: the gauge group is
the finite commutative group of the count.  On a fine grid (stiff plaquettes) the twist then costs
an amount that grows with the size of the box, the lone phase costs nothing, and by the one-box
theorem no box of any size can pass the test.
-/

open MeasureTheory Finset

namespace Confine

set_option linter.unusedSectionVars false

section Setup

variable {G : Type*} [CommGroup G] [Fintype G] [DecidableEq G]

/-- the action of one plaquette when only flat or bent matters: `0` if flat, `-κ` if bent -/
noncomputable def bend (κ : ℝ) (g : G) : ℝ := if g = 1 then 0 else -κ

lemma exp_bend (κ : ℝ) (g : G) : Real.exp (bend κ g) = wt (Real.exp (-κ)) g := by
  unfold bend wt; split_ifs <;> simp

/-- the product round a plaquette, as a homomorphism of the links -/
def plaqHom {V D : Type*} (sh : D → V → V) (i : V × D × D) : (V × D → G) →* G where
  toFun := fun U => plaq sh U i.1 i.2.1 i.2.2
  map_one' := by simp [plaq]
  map_mul' := by
    intro U W
    simp only [plaq, Pi.mul_apply, mul_inv]
    rw [mul_mul_mul_comm (U _) (W _), mul_mul_mul_comm (U _ * U _), mul_mul_mul_comm (U _ * U _ * _)]

/-- the three shifts of a three-dimensional slice of the box -/
def e3 (a b c : ℕ) : Fin 3 → (Fin a × Fin b × Fin c) ≃ (Fin a × Fin b × Fin c)
  | 0 => (finRotate a).prodCongr (Equiv.refl _)
  | 1 => (Equiv.refl _).prodCongr ((finRotate b).prodCongr (Equiv.refl _))
  | 2 => (Equiv.refl _).prodCongr ((Equiv.refl _).prodCongr (finRotate c))

/-- the plaquette that a link of the dual network crosses, in the slice at `w` -/
def cross {a b c d : ℕ} (w : Fin d) (l : Fin 3 × (Fin a × Fin b × Fin c)) :
    Site a b c d × Fin 4 × Fin 4 :=
  ((l.2.1, l.2.2.1, l.2.2.2, w), (![1, 0, 0] : Fin 3 → Fin 4) l.1, (![2, 2, 1] : Fin 3 → Fin 4) l.1)

lemma cross_inj {a b c d : ℕ} (w : Fin d) :
    Function.Injective (cross (a := a) (b := b) (c := c) w) := by
  rintro ⟨i, t, x, y⟩ ⟨j, t', x', y'⟩ h
  simp only [cross, Prod.mk.injEq] at h
  obtain ⟨⟨rfl, rfl, rfl, -⟩, h1, h2⟩ := h
  have : i = j := by
    revert h1 h2; fin_cases i <;> fin_cases j <;> simp
  rw [this]

/-- the twisted value of plaquette `i` -/
def tv {a b c d : ℕ} (z : G) (U : Site a b c d × Fin 4 → G) (i : Site a b c d × Fin 4 × Fin 4) : G :=
  ttw a b c d z i.1 i.2.1 i.2.2 * plaqHom (tsh a b c d) i U

/-- the current on the dual network: the twisted plaquette values, with a sign for direction 1 -/
def cur {a b c d : ℕ} (w : Fin d) (z : G) (U : Site a b c d × Fin 4 → G) (i : Fin 3)
    (q : Fin a × Fin b × Fin c) : Additive G :=
  if i = 1 then -Additive.ofMul (tv z U (cross w (i, q))) else Additive.ofMul (tv z U (cross w (i, q)))

lemma cur_ne {a b c d : ℕ} {w : Fin d} {z : G} {U : Site a b c d × Fin 4 → G} {i : Fin 3}
    {q : Fin a × Fin b × Fin c} : cur w z U i q ≠ 0 ↔ tv z U (cross w (i, q)) ≠ 1 := by
  unfold cur
  split_ifs
  · rw [neg_ne_zero, Ne, ofMul_eq_zero]
  · rw [Ne, ofMul_eq_zero]

/-- what flows into a cube flows out again -/
lemma cur_kirchhoff {a b c d : ℕ} (w : Fin d) (z : G) (U : Site a b c d × Fin 4 → G)
    (q : Fin a × Fin b × Fin c) :
    ∑ i, (cur w z U i (e3 a b c i q) - cur w z U i q) = 0 := by
  obtain ⟨t, x, y⟩ := q
  rw [Fin.sum_univ_three]
  have h01 : ((0 : Fin 3) = 1) = False := by simp
  have h21 : ((2 : Fin 3) = 1) = False := by simp
  simp only [cur, h01, h21, ite_false, ite_true]
  simp only [tv, cross, e3, plaqHom, plaq, tsh, ttw, MonoidHom.coe_mk, OneHom.coe_mk,
    Equiv.prodCongr_apply, Prod.map_apply, Equiv.refl_apply, Matrix.cons_val_zero,
    Matrix.cons_val_one, Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, ofMul_mul,
    ofMul_inv]
  simp
  abel

/-- the total current through the bottom layer is the twist -/
lemma cur_total {a b c d : ℕ} (ha : 0 < a) (hb : 0 < b) (w : Fin d) (z : G)
    (U : Site a b c d × Fin 4 → G) (y : Fin c) :
    ∑ t, ∑ x, cur w z U 2 (t, x, y) = Additive.ofMul z := by
  have h21 : ((2 : Fin 3) = 1) = False := by simp
  have h1 : ∀ t x, cur w z U 2 (t, x, y)
      = Additive.ofMul (ttw a b c d z (t, x, y, w) 0 1)
        + (Additive.ofMul (U ((t, x, y, w), 0)) - Additive.ofMul (U ((t, finRotate b x, y, w), 0)))
        + (Additive.ofMul (U ((finRotate a t, x, y, w), 1)) - Additive.ofMul (U ((t, x, y, w), 1))) := by
    intro t x
    simp only [cur, h21, ite_false, tv, cross, plaqHom, plaq, tsh, MonoidHom.coe_mk, OneHom.coe_mk,
      Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons, ofMul_mul, ofMul_inv]
    simp
    abel
  simp_rw [h1, Finset.sum_add_distrib, Finset.sum_sub_distrib]
  have h2 : ∑ t : Fin a, ∑ x : Fin b, Additive.ofMul (U ((t, finRotate b x, y, w), 0))
      = ∑ t : Fin a, ∑ x : Fin b, Additive.ofMul (U ((t, x, y, w), 0)) :=
    Finset.sum_congr rfl fun t _ =>
      Equiv.sum_comp (finRotate b) (fun x => Additive.ofMul (U ((t, x, y, w), 0)))
  have h3 : ∑ t : Fin a, ∑ x : Fin b, Additive.ofMul (U ((finRotate a t, x, y, w), 1))
      = ∑ t : Fin a, ∑ x : Fin b, Additive.ofMul (U ((t, x, y, w), 1)) :=
    Equiv.sum_comp (finRotate a) (fun t => ∑ x : Fin b, Additive.ofMul (U ((t, x, y, w), 1)))
  rw [h2, h3, sub_self, sub_self, add_zero, add_zero]
  obtain ⟨a, rfl⟩ : ∃ a', a = a' + 1 := ⟨a - 1, by omega⟩
  obtain ⟨b, rfl⟩ : ∃ b', b = b' + 1 := ⟨b - 1, by omega⟩
  rw [Finset.sum_eq_single (Fin.last a), Finset.sum_eq_single (Fin.last b)]
  · simp [ttw]
  · intro x _ hx
    have : ¬ (x.val + 1 = b + 1) := fun h => hx (Fin.ext (by simpa using h))
    unfold ttw
    rw [ite_eq_right (fun h => this h.2)]; rfl
  · intro h; exact absurd (Finset.mem_univ _) h
  · intro t _ ht
    refine Finset.sum_eq_zero fun x _ => ?_
    have : ¬ (t.val + 1 = a + 1) := fun h => ht (Fin.ext (by simpa using h))
    unfold ttw
    rw [ite_eq_right (fun h => this h.1)]; rfl
  · intro h; exact absurd (Finset.mem_univ _) h

/-- a link of the dual network that carries current and does not cross the closing layer -/
def Live {a b c d : ℕ} (w : Fin d) (z : G) (U : Site a b c d × Fin 4 → G)
    (l : Fin 3 × (Fin a × Fin b × Fin c)) : Prop :=
  cur w z U l.1 l.2 ≠ 0 ∧ (l.1 = 2 → l.2.2.2.val ≠ 0)

lemma rot_val {c : ℕ} (y : Fin c) (h : (finRotate c y).val ≠ 0) :
    (finRotate c y).val = y.val + 1 := by
  obtain ⟨c, rfl⟩ : ∃ c', c = c' + 1 := ⟨c - 1, by have := y.2; omega⟩
  rw [coe_finRotate] at h ⊢
  split_ifs at h ⊢ with hy
  · exact absurd rfl h
  · rfl

/-- **The twist forces a wire of bent plaquettes right through the box.** -/
lemma wire_exists {a b c d : ℕ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (w : Fin d) {z : G}
    (hz : z ≠ 1) (U : Site a b c d × Fin 4 → G) :
    ∃ t : Fin a, ∃ x : Fin b, Wire (e3 a b c) (Live w z U) (c - 1) (t, x, ⟨0, hc⟩) ∅ := by
  classical
  set live := Live w z U with hlive
  set ht : Fin a × Fin b × Fin c → ℕ := fun q => q.2.2.val with hht
  set R : Fin a × Fin b × Fin c → Prop := fun q => ∃ t x, cur w z U 2 (t, x, ⟨0, hc⟩) ≠ 0 ∧
    (liveGraph (e3 a b c) live).Reachable (t, x, ⟨0, hc⟩) q with hR
  -- the cluster of the bottom layer reaches the top layer
  have htop : ∃ q, R q ∧ ht q = c - 1 := by
    by_contra hno
    push Not at hno
    have hbal := region_balance (e3 a b c) (cur w z U) (cur_kirchhoff w z U) R
    have hside : ∀ i q, (i = 2 → q.2.2.val ≠ 0) →
        ((if R ((e3 a b c i).symm q) then cur w z U i q else 0) - (if R q then cur w z U i q else 0))
          = 0 := by
      intro i q hq
      by_cases hf0 : cur w z U i q = 0
      · simp [hf0]
      · have hiff : R ((e3 a b c i).symm q) ↔ R q := by
          by_cases hne : (e3 a b c i).symm q = q
          · rw [hne]
          · have hadj : (liveGraph (e3 a b c) live).Adj ((e3 a b c i).symm q) q := by
              rw [liveGraph, SimpleGraph.fromRel_adj]
              refine ⟨hne, Or.inl ⟨(i, true), by simp [stp], ?_⟩⟩
              simp only [lnk, ite_true, Equiv.apply_symm_apply]
              exact ⟨hf0, hq⟩
            constructor
            · rintro ⟨t, x, h1, h2⟩; exact ⟨t, x, h1, h2.trans hadj.reachable⟩
            · rintro ⟨t, x, h1, h2⟩; exact ⟨t, x, h1, h2.trans hadj.reachable.symm⟩
        by_cases hq : R q
        · rw [ite_eq_left (hiff.mpr hq), ite_eq_left hq, sub_self]
        · rw [ite_eq_right (fun h => hq (hiff.mp h)), ite_eq_right hq, sub_self]
    rw [Fin.sum_univ_three, Finset.sum_eq_zero (fun q _ => hside 0 q (by simp)),
      Finset.sum_eq_zero (fun q _ => hside 1 q (by simp)), zero_add, zero_add] at hbal
    have hsplit : ∀ q : Fin a × Fin b × Fin c,
        ((if R ((e3 a b c 2).symm q) then cur w z U 2 q else 0) - (if R q then cur w z U 2 q else 0))
          = if q.2.2 = ⟨0, hc⟩ then - cur w z U 2 q else 0 := by
      rintro ⟨t, x, y⟩
      by_cases hy : y = ⟨0, hc⟩
      · subst hy
        have hnot : ¬ R ((e3 a b c 2).symm (t, x, ⟨0, hc⟩)) := by
          intro h
          refine hno _ h ?_
          obtain ⟨c, rfl⟩ : ∃ c', c = c' + 1 := ⟨c - 1, by omega⟩
          have : (finRotate (c + 1)).symm ⟨0, hc⟩ = Fin.last c := by
            rw [Equiv.symm_apply_eq]; simp
          simp [hht, e3]
        rw [ite_eq_right hnot, zero_sub]
        simp only [ite_true]
        by_cases hf0 : cur w z U 2 (t, x, ⟨0, hc⟩) = 0
        · simp [hf0]
        · have : R (t, x, ⟨0, hc⟩) := ⟨t, x, hf0, SimpleGraph.Reachable.refl _⟩
          rw [ite_eq_left this]
      · rw [hside 2 (t, x, y) (fun _ h => hy (Fin.ext h))]
        simp [hy]
    simp_rw [hsplit] at hbal
    rw [Fintype.sum_prod_type] at hbal
    simp_rw [Fintype.sum_prod_type, Finset.sum_ite_eq' Finset.univ, Finset.mem_univ, ite_true,
      Finset.sum_neg_distrib] at hbal
    rw [cur_total ha hb w z U ⟨0, hc⟩, neg_eq_zero, ofMul_eq_zero] at hbal
    exact hz hbal
  obtain ⟨q, ⟨t, x, h1, h2⟩, hq⟩ := htop
  refine ⟨t, x, ?_⟩
  have := wire_of_reachable (e := e3 a b c) (live := live) ht (by
    rintro ⟨t, x, y⟩ ⟨i, b'⟩ hl
    by_cases hi : i = 2
    · subst hi
      cases b'
      · -- backwards
        have h3 : y.val ≠ 0 := hl.2 rfl
        set y' := (finRotate c).symm y with hy'
        have h4 : finRotate c y' = y := by rw [hy', Equiv.apply_symm_apply]
        have h5 := rot_val y' (by rw [h4]; exact h3)
        rw [h4] at h5
        show ((finRotate c).symm y).val ≤ y.val + 1
        rw [← hy']; omega
      · have h3 : (finRotate c y).val ≠ 0 := hl.2 rfl
        show (finRotate c y).val ≤ y.val + 1
        rw [rot_val y h3]
    · have : ht (stp (e3 a b c) (i, b') (t, x, y)) = y.val := by
        fin_cases i <;> cases b' <;> first | rfl | exact absurd rfl hi
      rw [this]; exact Nat.le_succ _) h2 rfl
  rw [hq] at this
  exact this

/-- the twisted partition function as a plain sum over all counts -/
noncomputable def cZ (ε : ℝ) (z : G) (a b c d : ℕ) : ℝ :=
  ZS ε (plaqHom (G := G) (tsh a b c d)) (fun i => ttw a b c d z i.1 i.2.1 i.2.2) Finset.univ

lemma ttw_one' (a b c d : ℕ) : (fun i : Site a b c d × Fin 4 × Fin 4 =>
    ttw a b c d (1 : G) i.1 i.2.1 i.2.2) = fun _ => 1 := by
  funext i; unfold ttw; simp

open Classical in
/-- **The price of a wire.**  Summed over all continuations, a wire of `n` more bent plaquettes
costs `6^n (|G| ε)^n`. -/
lemma wire_price {ε : ℝ} (h0 : 0 ≤ ε) (h1 : ε ≤ 1) (z : G) {a b c d : ℕ} (w : Fin d) :
    ∀ (n : ℕ) (q : Fin a × Fin b × Fin c) (γ : Finset (Fin 3 × (Fin a × Fin b × Fin c))),
      ∑ U : Site a b c d × Fin 4 → G,
        (if (∀ l ∈ γ, tv z U (cross w l) ≠ 1) ∧ Wire (e3 a b c) (Live w z U) n q γ
          then ∏ i, wt ε (tv z U i) else 0)
        ≤ 6 ^ n * (Fintype.card G * ε) ^ (γ.card + n) * cZ ε (1 : G) a b c d := by
  have hW : ∀ U : Site a b c d × Fin 4 → G, 0 ≤ ∏ i, wt ε (tv z U i) := fun U =>
    Finset.prod_nonneg fun i _ => wt_nonneg h0 _
  intro n
  induction n with
  | zero =>
    intro q γ
    have key := bent_le h0 h1 (plaqHom (G := G) (tsh a b c d))
      (fun i => ttw a b c d z i.1 i.2.1 i.2.2) (γ.image (cross w))
    rw [Finset.card_image_of_injective _ (cross_inj w)] at key
    unfold cZ
    rw [ttw_one', pow_zero, one_mul, add_zero]
    refine le_trans (le_of_eq ?_) key
    refine Finset.sum_congr rfl fun U _ => ?_
    have hiff : ((∀ l ∈ γ, tv z U (cross w l) ≠ 1) ∧
        Wire (e3 a b c) (Live w z U) 0 q γ) ↔ ∀ i ∈ γ.image (cross w), tv z U i ≠ 1 := by
      constructor
      · rintro ⟨h, -⟩ i hi
        obtain ⟨l, hl, rfl⟩ := Finset.mem_image.mp hi
        exact h l hl
      · intro h
        exact ⟨fun l hl => h _ (Finset.mem_image_of_mem _ hl), trivial⟩
    by_cases hB : ∀ i ∈ γ.image (cross w), tv z U i ≠ 1
    · rw [ite_eq_left (hiff.mpr hB)]
      exact (ite_eq_left hB).symm
    · rw [ite_eq_right (fun h => hB (hiff.mp h))]
      exact (ite_eq_right hB).symm
  | succ n ih =>
    intro q γ
    have hcz : 0 ≤ cZ ε (1 : G) a b c d := by
      unfold cZ ZS
      exact Finset.sum_nonneg fun U _ => Finset.prod_nonneg fun i _ => wt_nonneg h0 _
    calc ∑ U : Site a b c d × Fin 4 → G,
          (if (∀ l ∈ γ, tv z U (cross w l) ≠ 1) ∧ Wire (e3 a b c) (Live w z U) (n + 1) q γ
            then ∏ i, wt ε (tv z U i) else 0)
        ≤ ∑ U : Site a b c d × Fin 4 → G, ∑ dd : Fin 3 × Bool,
            (if lnk (e3 a b c) dd q ∉ γ then
              (if (∀ l ∈ insert (lnk (e3 a b c) dd q) γ, tv z U (cross w l) ≠ 1) ∧
                  Wire (e3 a b c) (Live w z U) n (stp (e3 a b c) dd q)
                    (insert (lnk (e3 a b c) dd q) γ)
                then ∏ i, wt ε (tv z U i) else 0) else 0) := by
          refine Finset.sum_le_sum fun U _ => ?_
          have hnn : ∀ dd : Fin 3 × Bool, 0 ≤ (if lnk (e3 a b c) dd q ∉ γ then
              (if (∀ l ∈ insert (lnk (e3 a b c) dd q) γ, tv z U (cross w l) ≠ 1) ∧
                  Wire (e3 a b c) (Live w z U) n (stp (e3 a b c) dd q)
                    (insert (lnk (e3 a b c) dd q) γ)
                then ∏ i, wt ε (tv z U i) else 0) else 0) := by
            intro dd; split_ifs <;> first | exact hW U | exact le_refl _
          split_ifs with h
          · obtain ⟨hγ, dd, hl, hn, hw⟩ := h
            refine le_trans (le_of_eq ?_) (Finset.single_le_sum (fun dd _ => hnn dd)
              (Finset.mem_univ dd))
            rw [ite_eq_left hn, ite_eq_left]
            refine ⟨fun l hl' => ?_, hw⟩
            rcases Finset.mem_insert.mp hl' with rfl | hl'
            · exact cur_ne.mp hl.1
            · exact hγ l hl'
          · exact Finset.sum_nonneg fun dd _ => hnn dd
      _ = ∑ dd : Fin 3 × Bool, ∑ U : Site a b c d × Fin 4 → G,
            (if lnk (e3 a b c) dd q ∉ γ then
              (if (∀ l ∈ insert (lnk (e3 a b c) dd q) γ, tv z U (cross w l) ≠ 1) ∧
                  Wire (e3 a b c) (Live w z U) n (stp (e3 a b c) dd q)
                    (insert (lnk (e3 a b c) dd q) γ)
                then ∏ i, wt ε (tv z U i) else 0) else 0) := Finset.sum_comm
      _ ≤ ∑ _dd : Fin 3 × Bool,
            6 ^ n * (Fintype.card G * ε) ^ (γ.card + (n + 1)) * cZ ε (1 : G) a b c d := by
          refine Finset.sum_le_sum fun dd _ => ?_
          by_cases hn : lnk (e3 a b c) dd q ∉ γ
          · simp only [hn, not_false_eq_true, ite_true]
            refine (ih (stp (e3 a b c) dd q) (insert (lnk (e3 a b c) dd q) γ)).trans (le_of_eq ?_)
            rw [Finset.card_insert_of_notMem hn, show γ.card + 1 + n = γ.card + (n + 1) by ring]
          · simp only [hn, ite_false, Finset.sum_const_zero]
            positivity
      _ = 6 ^ (n + 1) * (Fintype.card G * ε) ^ (γ.card + (n + 1)) * cZ ε (1 : G) a b c d := by
          rw [Finset.sum_const, Finset.card_univ]
          simp only [Fintype.card_prod, Fintype.card_fin, Fintype.card_bool, nsmul_eq_mul]
          push_cast; ring

/-- **The twist costs more and more.**  For the count alone, the ratio of the twisted to the
untwisted partition function falls exponentially with the size of the box. -/
theorem count_twist_le {ε : ℝ} (h0 : 0 ≤ ε) (h1 : ε ≤ 1) {z : G} (hz : z ≠ 1) {a b c d : ℕ}
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) :
    cZ ε z a b c d ≤ a * b * (6 * (Fintype.card G * ε)) ^ (c - 1) * cZ ε (1 : G) a b c d := by
  classical
  set w : Fin d := ⟨0, hd⟩ with hw
  have hW : ∀ U : Site a b c d × Fin 4 → G, 0 ≤ ∏ i, wt ε (tv z U i) := fun U =>
    Finset.prod_nonneg fun i _ => wt_nonneg h0 _
  have hstart : ∀ U : Site a b c d × Fin 4 → G, ∏ i, wt ε (tv z U i)
      ≤ ∑ p : Fin a × Fin b, (if (∀ l ∈ (∅ : Finset (Fin 3 × (Fin a × Fin b × Fin c))),
          tv z U (cross w l) ≠ 1) ∧
          Wire (e3 a b c) (Live w z U) (c - 1) (p.1, p.2, ⟨0, hc⟩) ∅
          then ∏ i, wt ε (tv z U i) else 0) := by
    intro U
    obtain ⟨t, x, hx⟩ := wire_exists ha hb hc w hz U
    refine le_trans (le_of_eq ?_) (Finset.single_le_sum (fun p _ => ?_) (Finset.mem_univ (t, x)))
    · rw [ite_eq_left ⟨by simp, hx⟩]
    · split_ifs
      · exact hW U
      · exact le_refl _
  calc cZ ε z a b c d = ∑ U : Site a b c d × Fin 4 → G, ∏ i, wt ε (tv z U i) := rfl
    _ ≤ _ := Finset.sum_le_sum fun U _ => hstart U
    _ = ∑ p : Fin a × Fin b, ∑ U : Site a b c d × Fin 4 → G,
        (if (∀ l ∈ (∅ : Finset (Fin 3 × (Fin a × Fin b × Fin c))), tv z U (cross w l) ≠ 1) ∧
          Wire (e3 a b c) (Live w z U) (c - 1) (p.1, p.2, ⟨0, hc⟩) ∅
          then ∏ i, wt ε (tv z U i) else 0) := Finset.sum_comm
    _ ≤ ∑ _p : Fin a × Fin b, 6 ^ (c - 1) * (Fintype.card G * ε) ^ (c - 1)
          * cZ ε (1 : G) a b c d := by
        refine Finset.sum_le_sum fun p _ => ?_
        have := wire_price h0 h1 z w (c - 1) (p.1, p.2, ⟨0, hc⟩) ∅
        rwa [Finset.card_empty, zero_add] at this
    _ = _ := by
        rw [Finset.sum_const, Finset.card_univ]
        simp only [Fintype.card_prod, Fintype.card_fin, nsmul_eq_mul]
        push_cast; rw [mul_pow 6]; ring

end Setup

section LetsGo

variable {G : Type*} [CommGroup G] [Fintype G] [DecidableEq G] [TopologicalSpace G]
  [DiscreteTopology G] [MeasurableSpace G] [BorelSpace G]
  (μG : Measure G) [IsProbabilityMeasure μG] [μG.IsMulLeftInvariant]

/-- the integral over all links is a constant times the plain sum over all counts -/
lemma torZ_eq_cZ (κ : ℝ) (a b c d : ℕ) :
    ∃ K : ℝ, 0 < K ∧ ∀ z : G, torZ μG (bend κ) z a b c d = K * cZ (Real.exp (-κ)) z a b c d := by
  have h1 : ∀ g : G, μG {g} = μG {1} := by
    intro g
    have := measure_preimage_mul μG g {g}
    rw [← this]
    congr 1; ext x; simp
  have h2 : μG.real {(1:G)} ≠ 0 := by
    intro h0
    have h3 : μG {(1:G)} = 0 := by
      rwa [Measure.real, ENNReal.toReal_eq_zero_iff, or_iff_left (measure_ne_top _ _)] at h0
    have h4 : μG Set.univ = 0 := by
      have : (Set.univ : Set G) = ⋃ g, {g} := by ext; simp
      rw [this, measure_iUnion_null_iff]
      intro g; rw [h1, h3]
    rw [measure_univ] at h4
    exact one_ne_zero h4
  refine ⟨∏ _l : Site a b c d × Fin 4, μG.real {(1:G)},
    Finset.prod_pos fun _ _ => lt_of_le_of_ne measureReal_nonneg h2.symm, fun z => ?_⟩
  unfold torZ partZ cZ ZS
  rw [integral_fintype Integrable.of_finite, Finset.mul_sum]
  refine Finset.sum_congr rfl fun U _ => ?_
  have h5 : (Measure.pi fun _ : Site a b c d × Fin 4 => μG).real {U}
      = ∏ _l : Site a b c d × Fin 4, μG.real {(1:G)} := by
    rw [Measure.real, Measure.pi_singleton, ENNReal.toReal_prod]
    refine Finset.prod_congr rfl fun l _ => ?_
    rw [h1]; rfl
  rw [h5, smul_eq_mul]
  congr 1
  have h6 : act (tsh a b c d) (bend κ) (ttw a b c d z) U
      = ∑ i : Site a b c d × Fin 4 × Fin 4, bend κ (ttw a b c d z i.1 i.2.1 i.2.2
          * plaqHom (tsh a b c d) i U) := by
    have h7 : ∀ f : Site a b c d × Fin 4 × Fin 4 → ℝ,
        ∑ i, f i = ∑ x, ∑ μ, ∑ ν, f (x, μ, ν) := by
      intro f
      rw [Fintype.sum_prod_type]
      exact Finset.sum_congr rfl fun x _ => Fintype.sum_prod_type (fun p => f (x, p))
    rw [h7]
    rfl
  rw [h6, Real.exp_sum]
  exact Finset.prod_congr rfl fun i _ => exp_bend κ _

/-- **The count alone lets go.**  When the plaquettes are stiff enough (`12 |G| exp(-κ) ≤ 1`) the
lone phase keeps at least the share `3/8` in the box `ℓ × ℓ × w × w`, `w ≥ 16 ℓ`, however large the
box is: pulling a phase away from its return costs nothing. -/
theorem count_lone_share {κ : ℝ} (hκ0 : 0 ≤ κ) (hκ : 12 * Fintype.card G * Real.exp (-κ) ≤ 1)
    {N : ℕ} [NeZero N] (hN : 2 ≤ N) {z : G} (hz : ∀ k : ZMod N, k ≠ 0 → zp N z k ≠ 1)
    {l w : ℕ} (hl : 0 < l) (hw : 16 * l ≤ w) :
    3 / 8 ≤ loneShare μG (bend κ) N z l l w w := by
  obtain ⟨K, hK, hKz⟩ := torZ_eq_cZ μG κ l l w w
  set ε := Real.exp (-κ) with hε
  have h0 : 0 ≤ ε := (Real.exp_pos _).le
  have h1 : ε ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
  have hw0 : 0 < w := by omega
  have hc0 : 0 ≤ cZ ε (1 : G) l l w w := by
    unfold cZ ZS
    exact Finset.sum_nonneg fun U _ => Finset.prod_nonneg fun i _ => wt_nonneg h0 _
  have hη : (l:ℝ) * l * (6 * (Fintype.card G * ε)) ^ (w - 1) ≤ 1 / 4 := by
    have a1 : (6 * (Fintype.card G * ε)) ^ (w - 1) ≤ (1 / 2 : ℝ) ^ (16 * l - 1) := by
      calc (6 * (Fintype.card G * ε)) ^ (w - 1) ≤ (1 / 2 : ℝ) ^ (w - 1) :=
            pow_le_pow_left₀ (by positivity) (by linarith) _
        _ ≤ (1 / 2 : ℝ) ^ (16 * l - 1) :=
            pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
    have a2 : (l:ℝ) ≤ 2 ^ l := by exact_mod_cast (Nat.lt_two_pow_self (n := l)).le
    have a3 : (l:ℝ) * l ≤ 2 ^ (2 * l) := by
      calc (l:ℝ) * l ≤ 2 ^ l * 2 ^ l := mul_le_mul a2 a2 (by positivity) (by positivity)
        _ = 2 ^ (2 * l) := by rw [← pow_add]; congr 1; ring
    calc (l:ℝ) * l * (6 * (Fintype.card G * ε)) ^ (w - 1)
        ≤ 2 ^ (2 * l) * (1 / 2 : ℝ) ^ (16 * l - 1) :=
          mul_le_mul a3 a1 (by positivity) (by positivity)
      _ ≤ 2 ^ (2 * l) * (1 / 2 : ℝ) ^ (2 * l + 2) :=
          mul_le_mul_of_nonneg_left
            (pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)) (by positivity)
      _ = 1 / 4 := by
          rw [pow_add, ← mul_assoc, ← mul_pow]; norm_num
  have hr : ∀ k : ZMod N, torZ μG (bend κ) (zp N z k) l l w w
      ≤ if k = 0 then torZ μG (bend κ) 1 l l w w else torZ μG (bend κ) 1 l l w w / 4 := by
    intro k
    split_ifs with hk
    · rw [hk, zp_zero]
    · rw [hKz, hKz, mul_div_assoc]
      refine mul_le_mul_of_nonneg_left ?_ hK.le
      refine (count_twist_le h0 h1 (hz k hk) hl hl hw0 hw0).trans ?_
      calc (l:ℝ) * l * (6 * (Fintype.card G * ε)) ^ (w - 1) * cZ ε (1 : G) l l w w
          ≤ 1 / 4 * cZ ε (1 : G) l l w w := mul_le_mul_of_nonneg_right hη hc0
        _ = _ := by ring
  have hZ : 0 < torZ μG (bend κ) 1 l l w w := by
    have : Continuous (bend κ : G → ℝ) := continuous_of_discreteTopology
    exact torZ_pos this 1 l l w w
  set Z := torZ μG (bend κ) 1 l l w w with hZd
  have hN' : (2:ℝ) ≤ N := by exact_mod_cast hN
  have hsum : ∑ k : ZMod N, torZ μG (bend κ) (zp N z k) l l w w ≤ Z + (N - 1) * (Z / 4) := by
    refine (Finset.sum_le_sum fun k _ => hr k).trans (le_of_eq ?_)
    have e : ∀ k : ZMod N, (if k = 0 then Z else Z / 4)
        = (if k = 0 then Z - Z / 4 else 0) + Z / 4 := by
      intro k; split_ifs <;> ring
    simp_rw [e]
    rw [Finset.sum_add_distrib, Finset.sum_ite_eq' Finset.univ (0 : ZMod N)]
    simp only [Finset.mem_univ, ite_true, Finset.sum_const, Finset.card_univ, ZMod.card,
      nsmul_eq_mul]
    ring
  unfold loneShare lone
  rw [← hZd, le_div_iff₀ hZ]
  have hN0 : (0:ℝ) < N := by linarith
  have h2 : (1 / N : ℝ) * ∑ k : ZMod N, torZ μG (bend κ) (zp N z k) l l w w
      ≤ (1 / N : ℝ) * (Z + (N - 1) * (Z / 4)) :=
    mul_le_mul_of_nonneg_left hsum (by positivity)
  have h3 : (1 / N : ℝ) * (Z + (N - 1) * (Z / 4)) ≤ 5 / 8 * Z := by
    rw [one_div, inv_mul_le_iff₀ hN0]
    nlinarith
  linarith

/-- **For the count alone no box of any size passes the test on a fine grid.** -/
theorem count_no_box_passes {κ : ℝ} (hκ0 : 0 ≤ κ)
    (hκ : 12 * Fintype.card G * Real.exp (-κ) ≤ 1)
    {N : ℕ} [NeZero N] (hN : 2 ≤ N) {z : G} (hzN : z ^ N = 1)
    (hz : ∀ k : ZMod N, k ≠ 0 → zp N z k ≠ 1) {L : ℕ} (hL : Even L) (hL0 : 0 < L) :
    1 / 50 ≤ boxDefect μG (bend κ) L := by
  by_contra hcon
  push Not at hcon
  have : μG.IsInvInvariant := inv_invariant μG
  obtain ⟨σ, hσ, l₀, hl₀, H⟩ := one_box_confines μG (s := bend κ) continuous_of_discreteTopology
    (by intro g h; rw [mul_comm h g, mul_inv_cancel_right])
    (by intro g; unfold bend; simp) N (z := z) (fun g => mul_comm _ _) hzN hL hL0 hcon
  obtain ⟨j, hj⟩ := pow_unbounded_of_one_lt (2 / σ) (show (1:ℝ) < 2 by norm_num)
  have h1 := H 0 j
  rw [pow_zero, one_mul] at h1
  have hpos : 0 < 2 ^ j * l₀ := by positivity
  have h2 : 16 * (2 ^ j * l₀) ≤ 2 ^ (j + 4) * (2 ^ j * l₀) := by
    refine Nat.mul_le_mul_right _ ?_
    rw [pow_add]; have := Nat.one_le_two_pow (n := j); omega
  have h3 := count_lone_share μG hκ0 hκ hN hz hpos h2
  have h4 : Real.exp (-(σ * ((2 ^ j * l₀ : ℕ) : ℝ) * ((2 ^ j * l₀ : ℕ) : ℝ))) ≤ 1 / 3 := by
    have a1 : (2:ℝ) ^ j ≤ ((2 ^ j * l₀ : ℕ) : ℝ) := by
      exact_mod_cast Nat.le_mul_of_pos_right _ hl₀
    have a2 : (1:ℝ) ≤ ((2 ^ j * l₀ : ℕ) : ℝ) := by exact_mod_cast hpos
    have a3 : 2 ≤ σ * ((2 ^ j * l₀ : ℕ) : ℝ) := by
      have : 2 < σ * 2 ^ j := by rwa [div_lt_iff₀' hσ] at hj
      nlinarith
    have a4 : 2 ≤ σ * ((2 ^ j * l₀ : ℕ) : ℝ) * ((2 ^ j * l₀ : ℕ) : ℝ) := by nlinarith
    have a5 : (3:ℝ) ≤ Real.exp 2 := by have := Real.add_one_le_exp (2:ℝ); linarith
    rw [Real.exp_neg, one_div]
    exact inv_anti₀ (by norm_num) (a5.trans (Real.exp_le_exp.mpr a4))
  linarith

end LetsGo

/-! ### Three phases, counted but not mixed -/

/-- the count of three phases, added modulo three -/
abbrev Count3 := Multiplicative (ZMod 3)

/-- the invariant probability measure on the count of three: each count has weight `1/3` -/
noncomputable def haarCount3 : Measure Count3 := Measure.haarMeasure ⊤

instance : IsProbabilityMeasure haarCount3 :=
  ⟨by
    have := Measure.haarMeasure_self (K₀ := (⊤ : TopologicalSpace.PositiveCompacts Count3))
    simpa [haarCount3] using this⟩

instance : haarCount3.IsMulLeftInvariant := by unfold haarCount3; infer_instance

/-- Wilson's action for the count of three: `-(β/2)(1 - cos(2π k/3))` per oriented plaquette -/
noncomputable def wilson3 (β : ℝ) (g : Count3) : ℝ :=
  -(β / 2) * (1 - Real.cos (2 * Real.pi * (Multiplicative.toAdd g).val / 3))

lemma wilson3_eq (β : ℝ) : wilson3 β = bend (3 / 4 * β) := by
  funext g
  obtain ⟨k, rfl⟩ := Multiplicative.ofAdd.surjective g
  have c1 : Real.cos (2 * Real.pi / 3) = -(1 / 2) := by
    rw [show 2 * Real.pi / 3 = Real.pi - Real.pi / 3 by ring, Real.cos_pi_sub, Real.cos_pi_div_three]
  have c2 : Real.cos (2 * Real.pi * 2 / 3) = -(1 / 2) := by
    rw [show 2 * Real.pi * 2 / 3 = Real.pi / 3 + Real.pi by ring, Real.cos_add_pi,
      Real.cos_pi_div_three]
  unfold wilson3 bend
  rw [toAdd_ofAdd]
  fin_cases k
  · have h : Multiplicative.ofAdd (0 : ZMod 3) = 1 := by decide
    have v : (0 : ZMod 3).val = 0 := by decide
    change -(β / 2) * (1 - Real.cos (2 * Real.pi * ((0 : ZMod 3).val : ℝ) / 3))
      = if Multiplicative.ofAdd (0 : ZMod 3) = 1 then 0 else -(3 / 4 * β)
    rw [v, ite_eq_left h]; simp
  · have h : ¬ (Multiplicative.ofAdd (1 : ZMod 3) = 1) := by decide
    have v : (1 : ZMod 3).val = 1 := by decide
    change -(β / 2) * (1 - Real.cos (2 * Real.pi * ((1 : ZMod 3).val : ℝ) / 3))
      = if Multiplicative.ofAdd (1 : ZMod 3) = 1 then 0 else -(3 / 4 * β)
    rw [v, ite_eq_right h, Nat.cast_one, mul_one, c1]; ring
  · have h : ¬ (Multiplicative.ofAdd (2 : ZMod 3) = 1) := by decide
    have v : (2 : ZMod 3).val = 2 := by decide
    change -(β / 2) * (1 - Real.cos (2 * Real.pi * ((2 : ZMod 3).val : ℝ) / 3))
      = if Multiplicative.ofAdd (2 : ZMod 3) = 1 then 0 else -(3 / 4 * β)
    rw [v, ite_eq_right h, Nat.cast_ofNat, c2]; ring

lemma count3_fine {β : ℝ} (hβ : 5 ≤ β) :
    12 * Fintype.card Count3 * Real.exp (-(3 / 4 * β)) ≤ 1 := by
  have hc : Fintype.card Count3 = 3 := rfl
  rw [hc]
  have h1 : (36:ℝ) ≤ Real.exp (3 / 4 * β) := by
    have a1 : (2.7:ℝ) ≤ Real.exp 1 := by have := Real.exp_one_gt_d9; linarith
    have a2 : Real.exp (15 / 4) ≤ Real.exp (3 / 4 * β) := Real.exp_le_exp.mpr (by linarith)
    have a3 : (36:ℝ) ^ 4 ≤ Real.exp (15 / 4) ^ 4 := by
      rw [← Real.exp_natCast_mul]
      have : ((4:ℕ):ℝ) * (15 / 4) = (15:ℕ) * 1 := by norm_num
      rw [this, Real.exp_natCast_mul]
      calc (36:ℝ) ^ 4 ≤ 2.7 ^ 15 := by norm_num
        _ ≤ Real.exp 1 ^ 15 := pow_le_pow_left₀ (by norm_num) a1 _
    exact (le_of_pow_le_pow_left₀ (by norm_num) (Real.exp_pos _).le a3).trans a2
  rw [Real.exp_neg]
  have hp := Real.exp_pos (3 / 4 * β)
  rw [← div_eq_mul_inv, div_le_one hp]
  push_cast; linarith

lemma count3_phase (k : ZMod 3) (hk : k ≠ 0) :
    zp 3 (Multiplicative.ofAdd (1 : ZMod 3)) k ≠ 1 := by
  revert k; decide

/-- **Three phases that are counted but never mix let go on a fine grid.**  With gauge group `Z₃`
and Wilson's action at any `β ≥ 5`:
the lone phase keeps a share of at least `3/8` in arbitrarily large boxes, and no box of any even
size passes the one-box test. -/
theorem count_of_three_lets_go {β : ℝ} (hβ : 5 ≤ β) :
    (∀ l w : ℕ, 0 < l → 16 * l ≤ w →
      3 / 8 ≤ loneShare haarCount3 (wilson3 β) 3 (Multiplicative.ofAdd (1 : ZMod 3)) l l w w) ∧
    ∀ L : ℕ, Even L → 0 < L → 1 / 50 ≤ boxDefect haarCount3 (wilson3 β) L := by
  rw [wilson3_eq]
  refine ⟨fun l w hl hw => ?_, fun L hL hL0 => ?_⟩
  · exact count_lone_share haarCount3 (by linarith) (count3_fine hβ) (by norm_num) count3_phase hl hw
  · exact count_no_box_passes haarCount3 (by linarith) (count3_fine hβ) (N := 3) (by norm_num)
      (z := Multiplicative.ofAdd (1 : ZMod 3)) (by decide) count3_phase hL hL0

end Confine
