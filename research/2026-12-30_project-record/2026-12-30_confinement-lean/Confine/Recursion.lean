import Mathlib

/-!
# Scale by scale: one good box is enough

This file is pure bookkeeping with real numbers.  A `BoxFamily` records the inequalities that the
slices give for the partition functions of twisted boxes; nothing else about the theory is used.
-/

open Finset

namespace Confine

/-- an even positive size -/
def Ev (a : ℕ) : Prop := ∃ m, a = 2 * (m + 1)

lemma Ev.dbl {a : ℕ} (h : Ev a) : Ev (2 * a) := by
  obtain ⟨m, rfl⟩ := h; exact ⟨2 * m + 1, by ring⟩

lemma Ev.pow {a : ℕ} (h : Ev a) (n : ℕ) : Ev (2 ^ n * a) := by
  induction n with
  | zero => simpa using h
  | succ n ih => rw [pow_succ, mul_comm (2 ^ n) 2, mul_assoc]; exact ih.dbl

/-- What the scale-by-scale argument uses about the partition functions `Z k a b c d` of the boxes
of size `a × b × c × d` with `k` units of three-phase twist in the plane of the first two
directions. -/
structure BoxFamily (N : ℕ) [NeZero N] where
  /-- the partition functions -/
  Z : ZMod N → ℕ → ℕ → ℕ → ℕ → ℝ
  pos : ∀ k a b c d, 0 < Z k a b c d
  swap01 : ∀ k a b c d, Z k a b c d = Z (-k) b a c d
  swap23 : ∀ k a b c d, Z k a b c d = Z k a b d c
  swap12 : ∀ a b c d, Z 0 a b c d = Z 0 a c b d
  twist_le : ∀ k a b c d, Ev a → Z k a b c d ≤ Z 0 a b c d
  double_le : ∀ k a b c d, Ev c → Z k a b (2 * c) d ≤ Z k a b c d ^ 2
  purity : ∀ k a b c d, Ev c → Z k a b (2 * c) d ^ 2 - Z k a b (2 * (2 * c)) d
    ≤ (Z k a b c d ^ 2 - Z k a b (2 * c) d) ^ 2 / 2
  lone_nonneg : ∀ a b c d, Ev a → 0 ≤ Z 0 a b c d - (1 / N) * ∑ k, Z k a b c d
  lone_dbl : ∀ a b c d, Ev a → Z 0 (2 * a) b c d - (1 / N) * ∑ k, Z k (2 * a) b c d
    ≤ (Z 0 a b c d - (1 / N) * ∑ k, Z k a b c d) ^ 2
  bal_dbl : ∀ a b c d, Ev a → (1 / N) * ∑ k, Z k (2 * a) b c d
    ≤ ((1 / N) * ∑ k, Z k a b c d) ^ 2

namespace BoxFamily

variable {N : ℕ} [NeZero N] (F : BoxFamily N)

/-- defect of doubling direction 2 with twist `k` -/
noncomputable def y (k : ZMod N) (a b c d : ℕ) : ℝ := 1 - F.Z k a b (2 * c) d / F.Z k a b c d ^ 2

/-- defect of doubling the first direction, no twist: `1 - Z(2a,b,c,d)/Z(a,b,c,d)²`.  It is small
exactly when one single state dominates the box after the extent `a`. -/
noncomputable def x (a b c d : ℕ) : ℝ := 1 - F.Z 0 (2 * a) b c d / F.Z 0 a b c d ^ 2

/-- twisted over untwisted partition function -/
noncomputable def r (k : ZMod N) (a b c d : ℕ) : ℝ := F.Z k a b c d / F.Z 0 a b c d

/-- share of the lone-phase states -/
noncomputable def q (a b c d : ℕ) : ℝ :=
  (F.Z 0 a b c d - (1 / N) * ∑ k, F.Z k a b c d) / F.Z 0 a b c d

lemma s01 (a b c d : ℕ) : F.Z 0 a b c d = F.Z 0 b a c d := by
  have := F.swap01 0 a b c d; rwa [neg_zero] at this

lemma s02 (a b c d : ℕ) : F.Z 0 a b c d = F.Z 0 c a b d := by
  rw [F.swap12 a b c d, F.s01]

lemma x_eq_y (a b c d : ℕ) : F.x c a b d = F.y 0 a b c d := by
  unfold x y; rw [F.s02 a b (2 * c) d, F.s02 a b c d]

lemma x12 (a b c d : ℕ) : F.x a b c d = F.x a c b d := by
  unfold x; rw [F.swap12 (2 * a), F.swap12 a]

lemma x23 (a b c d : ℕ) : F.x a b c d = F.x a b d c := by
  unfold x; rw [F.swap23 0 (2 * a), F.swap23 0 a]

lemma y_nonneg (k : ZMod N) (a b : ℕ) {c : ℕ} (d : ℕ) (hc : Ev c) : 0 ≤ F.y k a b c d := by
  unfold y
  have h := F.double_le k a b c d hc
  have hp := F.pos k a b c d
  rw [sub_nonneg, div_le_one (by positivity)]
  exact h

lemma y_lt_one (k : ZMod N) (a b c d : ℕ) : F.y k a b c d < 1 := by
  unfold y
  have hp := F.pos k a b c d
  have hp2 := F.pos k a b (2 * c) d
  have : 0 < F.Z k a b (2 * c) d / F.Z k a b c d ^ 2 := by positivity
  linarith

lemma x_nonneg {a : ℕ} (b c d : ℕ) (ha : Ev a) : 0 ≤ F.x a b c d := by
  rw [x_eq_y]; exact F.y_nonneg 0 b c d ha

lemma x_lt_one (a b c d : ℕ) : F.x a b c d < 1 := by
  rw [x_eq_y]; exact F.y_lt_one 0 b c a d

/-- quadratic improvement -/
lemma y_phi (k : ZMod N) (a b : ℕ) {c : ℕ} (d : ℕ) (hc : Ev c) :
    F.y k a b (2 * c) d ≤ (F.y k a b c d / (1 - F.y k a b c d)) ^ 2 / 2 := by
  have h := F.purity k a b c d hc
  have h1 := F.pos k a b c d
  have h2 := F.pos k a b (2 * c) d
  have h4 := F.pos k a b (2 * (2 * c)) d
  unfold y
  set P := F.Z k a b c d
  set P2 := F.Z k a b (2 * c) d
  set P4 := F.Z k a b (2 * (2 * c)) d
  have e1 : (1 - P2 / P ^ 2) / (1 - (1 - P2 / P ^ 2)) = (P ^ 2 - P2) / P2 := by
    rw [sub_sub_cancel]; field_simp
  rw [e1]
  have e2 : 1 - P4 / P2 ^ 2 = (P2 ^ 2 - P4) / P2 ^ 2 := by field_simp
  rw [e2, div_pow, div_div, div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [sq_nonneg P2]

lemma phi_le {u r : ℝ} (h0 : 0 ≤ u) (h1 : u ≤ r) (h2 : r < 1) :
    (u / (1 - u)) ^ 2 / 2 ≤ (r / (1 - r)) ^ 2 / 2 := by
  have : u / (1 - u) ≤ r / (1 - r) := by
    rw [div_le_div_iff₀ (by linarith) (by linarith)]; nlinarith
  have h3 : 0 ≤ u / (1 - u) := div_nonneg h0 (by linarith)
  nlinarith [this, h3]

lemma phi_sq {r : ℝ} (h0 : 0 ≤ r) (h2 : r ≤ 1 / 4) : (r / (1 - r)) ^ 2 / 2 ≤ r ^ 2 := by
  have h1 : (0:ℝ) < 1 - r := by linarith
  rw [div_pow, div_div, div_le_iff₀ (by positivity)]
  have : 1 ≤ (1 - r) ^ 2 * 2 := by nlinarith
  nlinarith [sq_nonneg r]

lemma y_sq (k : ZMod N) (a b : ℕ) {c : ℕ} (d : ℕ) (hc : Ev c) {ρ : ℝ}
    (h : F.y k a b c d ≤ ρ) (hρ : ρ ≤ 1 / 4) : F.y k a b (2 * c) d ≤ ρ ^ 2 := by
  have h0 := F.y_nonneg k a b d hc
  exact (F.y_phi k a b d hc).trans ((phi_le h0 h (by linarith)).trans
    (phi_sq (h0.trans h) hρ))

/-- repeated doubling -/
lemma y_pow (k : ZMod N) (a b : ℕ) {c : ℕ} (d : ℕ) (hc : Ev c) {ρ : ℝ}
    (h : F.y k a b c d ≤ ρ) (hρ : ρ ≤ 1 / 4) (n : ℕ) :
    F.y k a b (2 ^ n * c) d ≤ ρ ^ 2 ^ n := by
  have h0 : 0 ≤ ρ := (F.y_nonneg k a b d hc).trans h
  induction n with
  | zero => simpa using h
  | succ n ih =>
    have h1 : ρ ^ 2 ^ n ≤ 1 / 4 :=
      (pow_le_of_le_one h0 (by linarith) (by positivity)).trans hρ
    have := F.y_sq k a b d (hc.pow n) ih h1
    rw [← mul_assoc, ← pow_succ', ← pow_mul, ← pow_succ] at this
    exact this

lemma x_phi {a : ℕ} (b c d : ℕ) (ha : Ev a) {ρ : ℝ} (h : F.x a b c d ≤ ρ) (hρ : ρ < 1) :
    F.x (2 * a) b c d ≤ (ρ / (1 - ρ)) ^ 2 / 2 := by
  rw [x_eq_y] at h ⊢
  exact (F.y_phi 0 b c d ha).trans (phi_le (F.y_nonneg 0 b c d ha) h hρ)

lemma x_pow {a : ℕ} (b c d : ℕ) (ha : Ev a) {ρ : ℝ} (h : F.x a b c d ≤ ρ) (hρ : ρ ≤ 1 / 4)
    (n : ℕ) : F.x (2 ^ n * a) b c d ≤ ρ ^ 2 ^ n := by
  rw [x_eq_y] at h ⊢
  exact F.y_pow 0 b c d ha h hρ n

/-- making the box wider: `x(a|2b) ≤ 2 x(a|b) + x(b|2a)` -/
lemma x_trans {a b : ℕ} (c d : ℕ) (ha : Ev a) (hb : Ev b) :
    F.x a (2 * b) c d ≤ 2 * F.x a b c d + F.x b (2 * a) c d := by
  have p1 := F.pos 0 a b c d
  have p2 := F.pos 0 (2 * a) b c d
  have p3 := F.pos 0 a (2 * b) c d
  have p4 := F.pos 0 (2 * a) (2 * b) c d
  have h0 := F.x_nonneg b c d ha
  have h1 := F.x_nonneg (2 * a) c d hb
  have h2 := F.x_nonneg a c d hb
  have h3 := F.x_lt_one a b c d
  have h4 := F.x_lt_one b (2 * a) c d
  have h5 := F.x_lt_one b a c d
  -- the two ways of doubling both directions
  have e1 : F.Z 0 (2 * a) b c d = F.Z 0 a b c d ^ 2 * (1 - F.x a b c d) := by
    unfold x; field_simp; ring
  have e2 : F.Z 0 a (2 * b) c d = F.Z 0 a b c d ^ 2 * (1 - F.x b a c d) := by
    unfold x; rw [F.s01 (2 * b) a, F.s01 b a]; field_simp; ring
  have e3 : F.Z 0 (2 * a) (2 * b) c d
      = F.Z 0 (2 * a) b c d ^ 2 * (1 - F.x b (2 * a) c d) := by
    unfold x; rw [F.s01 (2 * b) (2 * a), F.s01 b (2 * a)]; field_simp; ring
  have e4 : 1 - F.x a (2 * b) c d
      = (1 - F.x a b c d) ^ 2 * (1 - F.x b (2 * a) c d) / (1 - F.x b a c d) ^ 2 := by
    have : 1 - F.x a (2 * b) c d = F.Z 0 (2 * a) (2 * b) c d / F.Z 0 a (2 * b) c d ^ 2 := by
      conv_lhs => unfold x
      ring
    rw [this, e3, e1, e2]
    have : 1 - F.x b a c d ≠ 0 := by linarith
    field_simp
  have h6 : (1 - F.x a b c d) ^ 2 * (1 - F.x b (2 * a) c d) ≤ 1 - F.x a (2 * b) c d := by
    rw [e4, le_div_iff₀ (by nlinarith)]
    have h7 : 0 ≤ (1 - F.x a b c d) ^ 2 * (1 - F.x b (2 * a) c d) := by
      apply mul_nonneg (sq_nonneg _); linarith
    have h8 : (1 - F.x b a c d) ^ 2 ≤ 1 := by nlinarith
    nlinarith
  nlinarith [mul_nonneg h0 h1, mul_nonneg (mul_nonneg h0 h0) (sub_nonneg.mpr h4.le)]

/-! ### Twisted ratios and the share of the lone phase -/

lemma r_pos (k : ZMod N) (a b c d : ℕ) : 0 < F.r k a b c d :=
  div_pos (F.pos k a b c d) (F.pos 0 a b c d)

lemma r_le_one (k : ZMod N) {a : ℕ} (b c d : ℕ) (ha : Ev a) : F.r k a b c d ≤ 1 := by
  unfold r; rw [div_le_one (F.pos 0 a b c d)]; exact F.twist_le k a b c d ha

lemma r_swap (k : ZMod N) (a b c d : ℕ) : F.r k a b c d = F.r (-k) b a c d := by
  unfold r; rw [F.swap01 k, F.s01 a]

lemma r_23 (k : ZMod N) (a b c d : ℕ) : F.r k a b c d = F.r k a b d c := by
  unfold r; rw [F.swap23 k, F.swap23 0]

/-- widening direction 2 at most doubles the twist cost, up to the twisted defect -/
lemma r_double (k : ZMod N) {a : ℕ} (b : ℕ) {c : ℕ} (d : ℕ) (ha : Ev a) (hc : Ev c) :
    1 - F.r k a b (2 * c) d ≤ 2 * (1 - F.r k a b c d) + F.y k a b c d := by
  have p1 := F.pos k a b c d
  have p2 := F.pos k a b (2 * c) d
  have p3 := F.pos 0 a b c d
  have p4 := F.pos 0 a b (2 * c) d
  have hd := F.double_le 0 a b c d hc
  have hy0 := F.y_nonneg k a b d hc
  have hy1 := F.y_lt_one k a b c d
  have e1 : F.Z k a b (2 * c) d = F.Z k a b c d ^ 2 * (1 - F.y k a b c d) := by
    unfold y; field_simp; ring
  have h1 : F.r k a b c d ^ 2 * (1 - F.y k a b c d) ≤ F.r k a b (2 * c) d := by
    unfold r
    rw [e1, div_pow, div_mul_eq_mul_div]
    exact div_le_div_of_nonneg_left (by nlinarith [sq_nonneg (F.Z k a b c d)]) p4 hd
  have hr := F.r_pos k a b c d
  have hr1 := F.r_le_one k b c d ha
  have h2 : F.r k a b c d ^ 2 ≤ 1 := by nlinarith
  nlinarith [sq_nonneg (1 - F.r k a b c d), mul_nonneg hy0 (sub_nonneg.mpr h2)]

/-- the twisted defect is controlled by the untwisted one and the twist cost -/
lemma y_le (k : ZMod N) {a : ℕ} (b : ℕ) {c : ℕ} (d : ℕ) (ha : Ev a) (hc : Ev c) :
    F.y k a b c d ≤ (1 - F.r k a b (2 * c) d) + F.x c a b d := by
  have p1 := F.pos k a b c d
  have p2 := F.pos k a b (2 * c) d
  have p3 := F.pos 0 a b c d
  have p4 := F.pos 0 a b (2 * c) d
  have ht := F.twist_le k a b c d ha
  have hr1 := F.r_le_one k b (2 * c) d ha
  have hr0 := F.r_pos k a b (2 * c) d
  have hx0 := F.x_nonneg a b d hc
  have hx1 := F.x_lt_one c a b d
  have e1 : F.r k a b (2 * c) d * (1 - F.x c a b d) ≤ 1 - F.y k a b c d := by
    rw [x_eq_y]
    unfold r y
    rw [sub_sub_cancel, sub_sub_cancel, div_mul_div_comm, mul_comm (F.Z 0 a b (2 * c) d),
      ← div_mul_div_comm, div_self p4.ne', mul_one]
    exact div_le_div_of_nonneg_left p2.le (by positivity) (by nlinarith)
  nlinarith

lemma q_eq (a b c d : ℕ) : F.q a b c d = (1 / N) * ∑ k, (1 - F.r k a b c d) := by
  have p3 := F.pos 0 a b c d
  have hN : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne N)
  unfold q r
  rw [Finset.sum_sub_distrib, ← Finset.sum_div]
  simp only [Finset.sum_const, Finset.card_univ, ZMod.card, nsmul_eq_mul, mul_one]
  field_simp

lemma q_nonneg {a : ℕ} (b c d : ℕ) (ha : Ev a) : 0 ≤ F.q a b c d := by
  unfold q; exact div_nonneg (F.lone_nonneg a b c d ha) (F.pos 0 a b c d).le

lemma q_le {a b c d : ℕ} {β : ℝ} (h : ∀ k, 1 - F.r k a b c d ≤ β) : F.q a b c d ≤ β := by
  have hN : (0 : ℝ) < N := Nat.cast_pos.mpr (NeZero.pos N)
  rw [q_eq, one_div, inv_mul_le_iff₀ hN]
  calc ∑ k, (1 - F.r k a b c d) ≤ ∑ _k : ZMod N, β := Finset.sum_le_sum fun k _ => h k
    _ = N * β := by simp

lemma r_ge (k : ZMod N) {a : ℕ} (b c d : ℕ) (ha : Ev a) :
    1 - F.r k a b c d ≤ N * F.q a b c d := by
  have hN : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne N)
  rw [q_eq, ← mul_assoc, mul_one_div_cancel hN, one_mul]
  exact Finset.single_le_sum (f := fun k => 1 - F.r k a b c d)
    (fun i _ => sub_nonneg.mpr (F.r_le_one i b c d ha)) (Finset.mem_univ k)

lemma q_swap (a b c d : ℕ) : F.q a b c d = F.q b a c d := by
  rw [q_eq, q_eq, ← Equiv.sum_comp (Equiv.neg (ZMod N)) (fun k => 1 - F.r k b a c d)]
  congr 1
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [F.r_swap k]; rfl

/-- doubling the time extent squares the share of the lone phase -/
lemma q_double {a : ℕ} (b c d : ℕ) (ha : Ev a) (hx : F.x a b c d ≤ 1 / 4) :
    F.q (2 * a) b c d ≤ 4 / 3 * F.q a b c d ^ 2 := by
  have p1 := F.pos 0 a b c d
  have p2 := F.pos 0 (2 * a) b c d
  have h := F.lone_dbl a b c d ha
  have e1 : F.Z 0 (2 * a) b c d = F.Z 0 a b c d ^ 2 * (1 - F.x a b c d) := by
    unfold x; field_simp; ring
  unfold q
  rw [div_le_iff₀ p2, e1, div_pow]
  have h3 : (3 / 4 : ℝ) ≤ 1 - F.x a b c d := by linarith
  set L := F.Z 0 a b c d - (1 / N) * ∑ k, F.Z k a b c d
  have h4 : 4 / 3 * (L ^ 2 / F.Z 0 a b c d ^ 2) * (F.Z 0 a b c d ^ 2 * (1 - F.x a b c d))
      = 4 / 3 * L ^ 2 * (1 - F.x a b c d) := by field_simp
  rw [h4]
  nlinarith [sq_nonneg L]

/-- if one state dominates, it is a balanced one: the lone phase has at most the share `x` -/
lemma q_le_x {a : ℕ} (b c d : ℕ) (ha : Ev a) (hx : F.x a b c d < 1 / N) :
    F.q a b c d ≤ F.x a b c d := by
  have hN : (0 : ℝ) < N := Nat.cast_pos.mpr (NeZero.pos N)
  have p1 := F.pos 0 a b c d
  have p2 := F.pos 0 (2 * a) b c d
  have h1 := F.lone_dbl a b c d ha
  have h2 := F.bal_dbl a b c d ha
  have h0 := F.q_nonneg b c d ha
  have hx0 := F.x_nonneg b c d ha
  set q := F.q a b c d with hq
  have e1 : F.Z 0 a b c d - (1 / N) * ∑ k, F.Z k a b c d = q * F.Z 0 a b c d := by
    rw [hq]; unfold BoxFamily.q; field_simp
  have e2 : (1 / N) * ∑ k, F.Z k a b c d = (1 - q) * F.Z 0 a b c d := by linarith
  -- the balanced share is at least `1/N`
  have h3 : 1 / N ≤ 1 - q := by
    have : F.Z 0 a b c d ≤ ∑ k, F.Z k a b c d :=
      Finset.single_le_sum (f := fun k => F.Z k a b c d) (fun i _ => (F.pos i a b c d).le)
        (Finset.mem_univ 0)
    have h5 : (1 / N) * F.Z 0 a b c d ≤ (1 - q) * F.Z 0 a b c d := by
      rw [← e2]; exact mul_le_mul_of_nonneg_left this (by positivity)
    exact le_of_mul_le_mul_right h5 p1
  have h6 : F.Z 0 (2 * a) b c d ≤ (q ^ 2 + (1 - q) ^ 2) * F.Z 0 a b c d ^ 2 := by
    rw [e1] at h1; rw [e2] at h2; nlinarith
  have h7 : 1 - F.x a b c d ≤ q ^ 2 + (1 - q) ^ 2 := by
    unfold x; rw [sub_sub_cancel, div_le_iff₀ (by positivity)]; exact h6
  have h8 : 2 * q * (1 - q) ≤ F.x a b c d := by nlinarith
  by_cases h9 : q ≤ 1 / 2
  · nlinarith
  · exfalso
    push Not at h9
    have : 1 / (N : ℝ) ≤ 2 * q * (1 - q) := by nlinarith
    linarith

end BoxFamily

end Confine
