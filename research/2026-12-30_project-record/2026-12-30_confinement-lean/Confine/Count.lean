import Mathlib

/-!
# Counting phases: positivity and the price of a bent plaquette

Finite commutative group, plaquettes that are homomorphisms of the configuration, and a weight that
is `1` when the plaquette is flat and `ε` when it is not.
-/

open Finset

namespace Confine

section Count

variable {A G I : Type*} [CommGroup A] [Fintype A] [CommGroup G] [Fintype G] [DecidableEq G]
  [Fintype I] [DecidableEq I]

/-- weight of one plaquette: `1` if flat, `ε` if bent -/
def wt (ε : ℝ) (g : G) : ℝ := if g = 1 then 1 else ε

/-- partition function with the plaquettes in `S` only, plaquette `i` twisted by `t i` -/
def ZS (ε : ℝ) (φ : I → A →* G) (t : I → G) (S : Finset I) : ℝ :=
  ∑ U : A, ∏ i ∈ S, wt ε (t i * φ i U)

lemma wt_nonneg {ε : ℝ} (h0 : 0 ≤ ε) (g : G) : 0 ≤ wt ε g := by
  unfold wt; split_ifs <;> linarith

/-- **A twist never raises the partition function.** -/
lemma ZS_twist_le {ε : ℝ} (h0 : 0 ≤ ε) (h1 : ε ≤ 1) (φ : I → A →* G) (t : I → G) (S : Finset I) :
    ZS ε φ t S ≤ ZS ε φ (fun _ => 1) S := by
  have hw : ∀ g : G, wt ε g = (1 - ε) * (if g = 1 then 1 else 0) + ε := by
    intro g; unfold wt; split_ifs <;> ring
  have key : ∀ t : I → G, ZS ε φ t S = ∑ T ∈ S.powerset, ((1 - ε) ^ T.card * ε ^ (S \ T).card) *
      ((Finset.univ.filter fun U : A => ∀ i ∈ T, t i * φ i U = 1).card : ℝ) := by
    intro t
    unfold ZS
    simp_rw [hw, Finset.prod_add]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun T _ => ?_
    have : ∀ U : A, (∏ i ∈ T, (1 - ε) * (if t i * φ i U = 1 then (1:ℝ) else 0)) * ∏ i ∈ S \ T, ε
        = ((1 - ε) ^ T.card * ε ^ (S \ T).card) *
          (if ∀ i ∈ T, t i * φ i U = 1 then (1:ℝ) else 0) := by
      intro U
      rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.prod_const, Finset.prod_ite_zero,
        Finset.prod_const_one]
      ring
    simp_rw [this]
    rw [← Finset.mul_sum, Finset.sum_boole]
  rw [key, key]
  refine Finset.sum_le_sum fun T _ => mul_le_mul_of_nonneg_left ?_
    (mul_nonneg (pow_nonneg (by linarith) _) (pow_nonneg h0 _))
  rw [Nat.cast_le]
  by_cases hne : (Finset.univ.filter fun U : A => ∀ i ∈ T, t i * φ i U = 1).Nonempty
  · obtain ⟨U₀, hU₀⟩ := hne
    rw [Finset.mem_filter] at hU₀
    refine Finset.card_le_card_of_injOn (fun U => U * U₀⁻¹) ?_ ?_
    · intro U hU
      rw [Finset.mem_coe, Finset.mem_filter] at hU ⊢
      refine ⟨Finset.mem_univ _, fun i hi => ?_⟩
      have h2 := hU.2 i hi
      have h3 := hU₀.2 i hi
      rw [one_mul, map_mul, map_inv]
      have : φ i U = φ i U₀ := mul_left_cancel (h2.trans h3.symm)
      rw [this, mul_inv_cancel]
    · intro U _ V _ h
      exact mul_right_cancel h
  · rw [Finset.not_nonempty_iff_eq_empty] at hne
    rw [hne]; simp

/-- Taking one plaquette away raises the partition function at most by the number of phases. -/
lemma ZS_insert {ε : ℝ} (h0 : 0 ≤ ε) (h1 : ε ≤ 1) (φ : I → A →* G) {S : Finset I} {i : I}
    (hi : i ∉ S) :
    ZS ε φ (fun _ => 1) S ≤ Fintype.card G * ZS ε φ (fun _ => 1) (insert i S) := by
  have e1 : ∀ g : G, ZS ε φ (Function.update (fun _ => 1) i g) (insert i S)
      = ∑ U : A, wt ε (g * φ i U) * ∏ j ∈ S, wt ε (1 * φ j U) := by
    intro g
    unfold ZS
    refine Finset.sum_congr rfl fun U _ => ?_
    rw [Finset.prod_insert hi, Function.update_self]
    congr 1
    refine Finset.prod_congr rfl fun j hj => ?_
    have : j ≠ i := fun h => hi (h ▸ hj)
    rw [Function.update_of_ne this]
  have e2 : ∑ g : G, ZS ε φ (Function.update (fun _ => 1) i g) (insert i S)
      ≤ Fintype.card G * ZS ε φ (fun _ => 1) (insert i S) := by
    calc ∑ g : G, ZS ε φ (Function.update (fun _ => 1) i g) (insert i S)
        ≤ ∑ _g : G, ZS ε φ (fun _ => 1) (insert i S) :=
          Finset.sum_le_sum fun g _ => ZS_twist_le h0 h1 φ _ _
      _ = _ := by rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  refine le_trans ?_ e2
  simp_rw [e1]
  rw [Finset.sum_comm]
  unfold ZS
  refine Finset.sum_le_sum fun U _ => ?_
  rw [← Finset.sum_mul]
  have hp : 0 ≤ ∏ j ∈ S, wt ε (1 * φ j U) := Finset.prod_nonneg fun j _ => wt_nonneg h0 _
  have h2 : 1 ≤ ∑ g : G, wt ε (g * φ i U) := by
    have : wt ε ((φ i U)⁻¹ * φ i U) = 1 := by simp [wt]
    rw [← this]
    exact Finset.single_le_sum (f := fun g => wt ε (g * φ i U))
      (fun g _ => wt_nonneg h0 _) (Finset.mem_univ _)
  exact le_mul_of_one_le_left hp h2

lemma ZS_union {ε : ℝ} (h0 : 0 ≤ ε) (h1 : ε ≤ 1) (φ : I → A →* G) (γ : Finset I) :
    ∀ S : Finset I, Disjoint γ S →
      ZS ε φ (fun _ => 1) S ≤ (Fintype.card G : ℝ) ^ γ.card * ZS ε φ (fun _ => 1) (γ ∪ S) := by
  induction γ using Finset.induction_on with
  | empty => intro S _; simp
  | insert i γ hi ih =>
    intro S hd
    rw [Finset.disjoint_insert_left] at hd
    have hn : i ∉ γ ∪ S := by
      rw [Finset.mem_union]; exact fun h => h.elim hi hd.1
    calc ZS ε φ (fun _ => 1) S ≤ (Fintype.card G : ℝ) ^ γ.card * ZS ε φ (fun _ => 1) (γ ∪ S) :=
          ih S hd.2
      _ ≤ (Fintype.card G : ℝ) ^ γ.card *
          (Fintype.card G * ZS ε φ (fun _ => 1) (insert i (γ ∪ S))) :=
          mul_le_mul_of_nonneg_left (ZS_insert h0 h1 φ hn) (by positivity)
      _ = _ := by rw [Finset.card_insert_of_notMem hi, Finset.insert_union]; ring

/-- **Bent plaquettes are expensive.**  The part of the twisted partition function in which all
plaquettes of `γ` are bent is at most `(|G| ε)^|γ|` times the untwisted partition function. -/
lemma bent_le {ε : ℝ} (h0 : 0 ≤ ε) (h1 : ε ≤ 1) (φ : I → A →* G) (t : I → G) (γ : Finset I) :
    ∑ U : A, (if ∀ i ∈ γ, t i * φ i U ≠ 1 then ∏ i, wt ε (t i * φ i U) else 0)
      ≤ (Fintype.card G * ε) ^ γ.card * ZS ε φ (fun _ => 1) Finset.univ := by
  have e1 : ∀ U : A, (if ∀ i ∈ γ, t i * φ i U ≠ 1 then ∏ i, wt ε (t i * φ i U) else 0)
      ≤ ε ^ γ.card * ∏ i ∈ γᶜ, wt ε (t i * φ i U) := by
    intro U
    have hp : 0 ≤ ∏ i ∈ γᶜ, wt ε (t i * φ i U) := Finset.prod_nonneg fun j _ => wt_nonneg h0 _
    split_ifs with h
    · rw [← Finset.prod_mul_prod_compl γ, Finset.prod_congr rfl
        (fun i hi => show wt ε (t i * φ i U) = ε by simp [wt, h i hi]), Finset.prod_const]
    · positivity
  calc ∑ U : A, (if ∀ i ∈ γ, t i * φ i U ≠ 1 then ∏ i, wt ε (t i * φ i U) else 0)
      ≤ ∑ U : A, ε ^ γ.card * ∏ i ∈ γᶜ, wt ε (t i * φ i U) := Finset.sum_le_sum fun U _ => e1 U
    _ = ε ^ γ.card * ZS ε φ t γᶜ := by rw [← Finset.mul_sum]; rfl
    _ ≤ ε ^ γ.card * ZS ε φ (fun _ => 1) γᶜ :=
        mul_le_mul_of_nonneg_left (ZS_twist_le h0 h1 φ t _) (by positivity)
    _ ≤ ε ^ γ.card * ((Fintype.card G : ℝ) ^ γ.card * ZS ε φ (fun _ => 1) (γ ∪ γᶜ)) :=
        mul_le_mul_of_nonneg_left (ZS_union h0 h1 φ γ _ disjoint_compl_right) (by positivity)
    _ = _ := by rw [Finset.union_compl, mul_pow]; ring

end Count

end Confine
