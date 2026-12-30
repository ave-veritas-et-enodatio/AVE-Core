import Confine.Recursion

/-!
# From one box size to all box sizes
-/

open Finset

namespace Confine

namespace BoxFamily

variable {N : ℕ} [NeZero N] (F : BoxFamily N)

/-- the one-box quantity: time extent `l`, the other three extents `2 l` -/
noncomputable def D (l : ℕ) : ℝ := F.x l (2 * l) (2 * l) (2 * l)

lemma D_nonneg {l : ℕ} (hl : Ev l) : 0 ≤ F.D l := F.x_nonneg _ _ _ hl

/-- widening the other three directions of a box with time extent `l` -/
lemma x_wide {l : ℕ} (hl : Ev l) (H : ℕ) : ∀ h1 h2 h3 : ℕ, h1 + h2 + h3 = H →
    3 ^ H * F.D l ≤ 1 / 4 →
    F.x l (2 ^ h1 * (2 * l)) (2 ^ h2 * (2 * l)) (2 ^ h3 * (2 * l)) ≤ 3 ^ H * F.D l := by
  have hD0 : 0 ≤ F.D l := F.D_nonneg hl
  have mono : ∀ {m n : ℕ}, m ≤ n → (3:ℝ) ^ m * F.D l ≤ 3 ^ n * F.D l := fun h =>
    mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) h) hD0
  induction H using Nat.strong_induction_on with
  | _ H ih =>
    -- it is enough to treat the case that the first of the three directions was widened
    have main : ∀ h1 h2 h3 : ℕ, h1 + 1 + h2 + h3 = H → 3 ^ H * F.D l ≤ 1 / 4 →
        F.x l (2 ^ (h1 + 1) * (2 * l)) (2 ^ h2 * (2 * l)) (2 ^ h3 * (2 * l))
          ≤ 3 ^ H * F.D l := by
      intro h1 h2 h3 h hs
      have hK : 3 ^ (h1 + h2 + h3) * F.D l ≤ 1 / 4 := (mono (by omega)).trans hs
      have i1 := ih (h1 + h2 + h3) (by omega) h1 h2 h3 rfl hK
      have i2 : F.x l (2 * l) (2 ^ h2 * (2 * l)) (2 ^ h3 * (2 * l))
          ≤ 3 ^ (h1 + h2 + h3) * F.D l := by
        have := ih (h2 + h3) (by omega) 0 h2 h3 (by omega) ((mono (by omega)).trans hs)
        rw [pow_zero, one_mul] at this
        exact this.trans (mono (by omega))
      have i3 := F.x_pow (2 * l) (2 ^ h2 * (2 * l)) (2 ^ h3 * (2 * l)) hl i2 hK (h1 + 1)
      have i4 := F.x_trans (b := 2 ^ h1 * (2 * l)) (2 ^ h2 * (2 * l)) (2 ^ h3 * (2 * l)) hl
        (hl.dbl.pow h1)
      have e1 : 2 * (2 ^ h1 * (2 * l)) = 2 ^ (h1 + 1) * (2 * l) := by ring
      have e2 : 2 ^ h1 * (2 * l) = 2 ^ (h1 + 1) * l := by ring
      rw [e1] at i4
      rw [show F.x (2 ^ h1 * (2 * l)) (2 * l) (2 ^ h2 * (2 * l)) (2 ^ h3 * (2 * l))
        = F.x (2 ^ (h1 + 1) * l) (2 * l) (2 ^ h2 * (2 * l)) (2 ^ h3 * (2 * l)) by rw [e2]] at i4
      set K := 3 ^ (h1 + h2 + h3) * F.D l with hKdef
      have hK0 : 0 ≤ K := by positivity
      have i5 : K ^ 2 ^ (h1 + 1) ≤ K := by
        refine pow_le_of_le_one hK0 (by linarith) (by positivity)
      have e3 : 3 ^ H * F.D l = 3 * K := by
        rw [hKdef, ← h, show h1 + 1 + h2 + h3 = (h1 + h2 + h3) + 1 by ring, pow_succ]; ring
      rw [e3]; linarith
    intro h1 h2 h3 h hs
    rcases Nat.eq_zero_or_pos H with h0 | h0
    · subst h0
      obtain rfl : h1 = 0 := by omega
      obtain rfl : h2 = 0 := by omega
      obtain rfl : h3 = 0 := by omega
      simp [D]
    · rcases Nat.eq_zero_or_pos h1 with h10 | h10
      · rcases Nat.eq_zero_or_pos h2 with h20 | h20
        · obtain ⟨k, rfl⟩ : ∃ k, h3 = k + 1 := ⟨h3 - 1, by omega⟩
          rw [F.x23, F.x12]
          exact main k h1 h2 (by omega) hs
        · obtain ⟨k, rfl⟩ : ∃ k, h2 = k + 1 := ⟨h2 - 1, by omega⟩
          rw [F.x12]
          exact main k h1 h3 (by omega) hs
      · obtain ⟨k, rfl⟩ : ∃ k, h1 = k + 1 := ⟨h1 - 1, by omega⟩
        exact main k h2 h3 (by omega) hs

/-- **Contraction.**  If one box passes with `D ≤ 1/50`, the box of twice the size passes with
`50 D(2l) ≤ (50 D(l))²`. -/
theorem D_double {l : ℕ} (hl : Ev l) (h : F.D l ≤ 1 / 50) : 50 * F.D (2 * l) ≤ (50 * F.D l) ^ 2 := by
  set δ := F.D l with hδ
  have h0 : 0 ≤ δ := F.D_nonneg hl
  have hl2 := hl.dbl
  -- one direction widened
  have a1 : F.x (2 * l) (2 * l) (2 * l) (2 * l) ≤ (δ / (1 - δ)) ^ 2 / 2 :=
    F.x_phi _ _ _ hl (le_of_eq rfl) (by linarith)
  have b1 : (δ / (1 - δ)) ^ 2 / 2 ≤ 0.0105 * δ := by
    have h1 : (0:ℝ) < 1 - δ := by linarith
    rw [div_pow, div_div, div_le_iff₀ (by positivity)]
    nlinarith [mul_nonneg h0 h0]
  have y1 : F.x l (2 * (2 * l)) (2 * l) (2 * l) ≤ 2.0105 * δ := by
    have := F.x_trans (2 * l) (2 * l) hl hl2
    have e : F.x l (2 * l) (2 * l) (2 * l) = δ := rfl
    rw [e] at this; linarith
  -- two directions widened
  have y1' : F.x l (2 * l) (2 * (2 * l)) (2 * l) ≤ 2.0105 * δ := by rw [F.x12]; exact y1
  have a2 := F.x_phi _ _ _ hl y1' (by linarith)
  have b2 : (2.0105 * δ / (1 - 2.0105 * δ)) ^ 2 / 2 ≤ 0.0440 * δ := by
    have h1 : (0:ℝ) < 1 - 2.0105 * δ := by linarith
    rw [div_pow, div_div, div_le_iff₀ (by positivity)]
    nlinarith [mul_nonneg h0 h0]
  have y2 : F.x l (2 * (2 * l)) (2 * (2 * l)) (2 * l) ≤ 4.065 * δ := by
    have := F.x_trans (2 * (2 * l)) (2 * l) hl hl2
    linarith
  -- three directions widened
  have y2' : F.x l (2 * l) (2 * (2 * l)) (2 * (2 * l)) ≤ 4.065 * δ := by
    rw [F.x12, F.x23]; exact y2
  have a3 := F.x_phi _ _ _ hl y2' (by linarith)
  have b3 : (4.065 * δ / (1 - 4.065 * δ)) ^ 2 / 2 ≤ 0.196 * δ := by
    have h1 : (0:ℝ) < 1 - 4.065 * δ := by linarith
    rw [div_pow, div_div, div_le_iff₀ (by positivity)]
    nlinarith [mul_nonneg h0 h0]
  have y3 : F.x l (2 * (2 * l)) (2 * (2 * l)) (2 * (2 * l)) ≤ 8.326 * δ := by
    have := F.x_trans (2 * (2 * l)) (2 * (2 * l)) hl hl2
    linarith
  have a4 := F.x_phi _ _ _ hl y3 (by linarith)
  have b4 : (8.326 * δ / (1 - 8.326 * δ)) ^ 2 / 2 ≤ 50 * δ ^ 2 := by
    have h1 : (0:ℝ) < 1 - 8.326 * δ := by linarith
    rw [div_pow, div_div, div_le_iff₀ (by positivity)]
    nlinarith [mul_nonneg h0 h0, mul_nonneg (mul_nonneg h0 h0) h0]
  have : F.D (2 * l) ≤ 50 * δ ^ 2 := a4.trans b4
  nlinarith

/-- repeated contraction: the defect falls like `(50 D)^(2^n)` when the box grows by `2^n` -/
theorem D_pow {l : ℕ} (hl : Ev l) (h : F.D l ≤ 1 / 50) (n : ℕ) :
    50 * F.D (2 ^ n * l) ≤ (50 * F.D l) ^ 2 ^ n := by
  have h0 : 0 ≤ F.D l := F.D_nonneg hl
  induction n with
  | zero => simp
  | succ n ih =>
    have hp : (50 * F.D l) ^ 2 ^ n ≤ 1 := pow_le_one₀ (by positivity) (by linarith)
    have h1 : F.D (2 ^ n * l) ≤ 1 / 50 := by linarith
    have h2 := F.D_double (hl.pow n) h1
    have h3 : 0 ≤ F.D (2 ^ n * l) := F.D_nonneg (hl.pow n)
    rw [pow_succ 2 n, mul_comm (2 ^ n) 2, mul_assoc, mul_comm 2 (2 ^ n), pow_mul]
    exact h2.trans (pow_le_pow_left₀ (by positivity) ih 2)

/-! ### The boxes used for the area law

At scale `j` put `l = 2^j λ`.  The box `B_j` has the extents `2l, 2l` in the plane of the twist and
`2^(j+4)·2l` in the other two directions, so the lines have more and more room to spread. -/

/-- all the smallness that is needed: `D(2^j λ) ≤ ε^(2^j)` with `ε ≤ 1/(4·3^12·N²)` -/
structure Small (lam : ℕ) (ε : ℝ) : Prop where
  ev : Ev lam
  pos : 0 ≤ ε
  le : ε ≤ 1 / (4 * 3 ^ 12 * N ^ 2)
  dec : ∀ j, F.D (2 ^ j * lam) ≤ ε ^ 2 ^ j

variable {F} {lam : ℕ} {ε : ℝ}

lemma N_one_le : (1:ℝ) ≤ N := by exact_mod_cast NeZero.one_le

lemma Small.eps12 (h : Small F lam ε) : ε ≤ 1 / 3 ^ 12 := by
  refine h.le.trans ?_
  have := N_one_le (N := N)
  apply one_div_le_one_div_of_le (by positivity)
  nlinarith [sq_nonneg ((N:ℝ))]

lemma two_pow_ge (j : ℕ) : j + 1 ≤ 2 ^ j := Nat.lt_two_pow_self

/-- at scale `j`, widening by `2j+9` doublings in total is harmless -/
lemma Small.wide (h : Small F lam ε) (j : ℕ) {H : ℕ} (hH : H ≤ 2 * j + 9) :
    3 ^ H * F.D (2 ^ j * lam) ≤ 1 / 27 := by
  have h1 : F.D (2 ^ j * lam) ≤ (1 / 3 ^ 12) ^ 2 ^ j :=
    (h.dec j).trans (pow_le_pow_left₀ h.pos h.eps12 _)
  have h2 : ((1:ℝ) / 3 ^ 12) ^ 2 ^ j ≤ (1 / 3 ^ 12) ^ (j + 1) :=
    pow_le_pow_of_le_one (by positivity) (by norm_num) (two_pow_ge j)
  have h3 : (3:ℝ) ^ H ≤ 3 ^ (2 * j + 9) := pow_le_pow_right₀ (by norm_num) hH
  have h4 : (3:ℝ) ^ (2 * j + 9) * (1 / 3 ^ 12) ^ (j + 1) ≤ 1 / 27 := by
    rw [one_div, inv_pow, ← pow_mul, ← div_eq_mul_inv, div_le_div_iff₀ (by positivity) (by norm_num)]
    calc (3:ℝ) ^ (2 * j + 9) * 27 = 3 ^ (2 * j + 12) := by
          rw [show (27:ℝ) = 3 ^ 3 by norm_num, ← pow_add]
      _ ≤ 3 ^ (12 * (j + 1)) := pow_le_pow_right₀ (by norm_num) (by omega)
      _ = 1 * 3 ^ (12 * (j + 1)) := by ring
  have h5 : 0 ≤ F.D (2 ^ j * lam) := F.D_nonneg (h.ev.pow j)
  calc 3 ^ H * F.D (2 ^ j * lam) ≤ 3 ^ (2 * j + 9) * (1 / 3 ^ 12) ^ (j + 1) := by
        apply mul_le_mul h3 (h1.trans h2) h5 (by positivity)
    _ ≤ 1 / 27 := h4

/-- the defects of all boxes with sides at least `2l`, `l = 2^j λ`, seen from any side -/
lemma Small.x_box (h : Small F lam ε) (j n : ℕ) {h1 h2 h3 : ℕ} (hH : h1 + h2 + h3 ≤ 2 * j + 9) :
    F.x (2 ^ (n + 1) * (2 ^ j * lam)) (2 ^ h1 * (2 * (2 ^ j * lam)))
      (2 ^ h2 * (2 * (2 ^ j * lam))) (2 ^ h3 * (2 * (2 ^ j * lam)))
      ≤ (3 ^ (h1 + h2 + h3) * F.D (2 ^ j * lam)) ^ 2 := by
  have hs := h.wide j hH
  have hev := h.ev.pow j
  have h0 : 0 ≤ 3 ^ (h1 + h2 + h3) * F.D (2 ^ j * lam) :=
    mul_nonneg (by positivity) (F.D_nonneg hev)
  have i1 := F.x_wide hev _ h1 h2 h3 rfl (hs.trans (by norm_num))
  refine (F.x_pow _ _ _ hev i1 (hs.trans (by norm_num)) (n + 1)).trans ?_
  exact pow_le_pow_of_le_one h0 (hs.trans (by norm_num)) (by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ (n + 1) := Nat.pow_le_pow_right (by norm_num) (by omega))

lemma Small.x_box_quarter (h : Small F lam ε) (j n : ℕ) {h1 h2 h3 : ℕ}
    (hH : h1 + h2 + h3 ≤ 2 * j + 9) :
    F.x (2 ^ (n + 1) * (2 ^ j * lam)) (2 ^ h1 * (2 * (2 ^ j * lam)))
      (2 ^ h2 * (2 * (2 ^ j * lam))) (2 ^ h3 * (2 * (2 ^ j * lam))) ≤ 1 / 4 := by
  refine (h.x_box j n hH).trans ?_
  have hs := h.wide j hH
  have h0 : 0 ≤ 3 ^ (h1 + h2 + h3) * F.D (2 ^ j * lam) :=
    mul_nonneg (by positivity) (F.D_nonneg (h.ev.pow j))
  nlinarith

end BoxFamily

end Confine
