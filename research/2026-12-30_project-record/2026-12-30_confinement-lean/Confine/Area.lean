import Confine.Scales

/-!
# The area law for the lone phase, from one good box
-/

open Finset

namespace Confine

namespace BoxFamily

variable {N : ℕ} [NeZero N] {F : BoxFamily N} {lam : ℕ} {ε : ℝ}

/-- the small number whose powers bound the share of the lone phase -/
noncomputable def θ (N : ℕ) : ℝ := 1 / (4 * N)

lemma θ_pos : 0 < θ N := by
  have := N_one_le (N := N); unfold θ; positivity

lemma θ_le : θ N ≤ 1 / 4 := by
  have := N_one_le (N := N)
  unfold θ
  apply one_div_le_one_div_of_le (by norm_num); linarith

lemma θ_mul : (N:ℝ) * θ N = 1 / 4 := by
  have := N_one_le (N := N)
  unfold θ; field_simp

/-- the twisted defects at scale `j+1` start small enough -/
lemma Small.eta (h : Small F lam ε) (j : ℕ) :
    3 ^ (j + 6) * F.D (2 ^ (j + 1) * lam) ≤ θ N ^ 2 ^ j := by
  have hN := N_one_le (N := N)
  have h1 : ε ^ 2 ≤ θ N / 3 ^ 6 := by
    have a1 := h.eps12
    have a2 := h.le
    have a3 : ε ^ 2 ≤ (1 / 3 ^ 12) * (1 / (4 * 3 ^ 12 * N ^ 2)) := by
      rw [sq]; exact mul_le_mul a1 a2 h.pos (by positivity)
    refine a3.trans ?_
    unfold θ
    rw [div_mul_div_comm, div_div, div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith [mul_nonneg (by linarith : (0:ℝ) ≤ N) (by linarith : (0:ℝ) ≤ N - 1)]
  have h2 : F.D (2 ^ (j + 1) * lam) ≤ (θ N / 3 ^ 6) ^ 2 ^ j := by
    refine (h.dec (j + 1)).trans ?_
    rw [pow_succ 2 j, mul_comm, pow_mul]
    exact pow_le_pow_left₀ (sq_nonneg _) h1 _
  have h3 : (3:ℝ) ^ (j + 6) ≤ (3 ^ 6) ^ 2 ^ j := by
    rw [← pow_mul]
    apply pow_le_pow_right₀ (by norm_num)
    have := two_pow_ge j; omega
  have hθ : 0 < θ N := θ_pos
  calc 3 ^ (j + 6) * F.D (2 ^ (j + 1) * lam)
      ≤ (3 ^ 6) ^ 2 ^ j * (θ N / 3 ^ 6) ^ 2 ^ j :=
        mul_le_mul h3 h2 (F.D_nonneg (h.ev.pow _)) (by positivity)
    _ = θ N ^ 2 ^ j := by rw [← mul_pow]; congr 1; field_simp

/-- the twisted defects at scale `j+1`, after the direction has been widened `i` times -/
lemma Small.y_box (h : Small F lam ε) (j : ℕ) (k : ZMod N) {i g : ℕ} (hg : g ≤ j + 5) :
    F.y k (2 * (2 ^ (j + 1) * lam)) (2 * (2 ^ (j + 1) * lam))
      (2 ^ i * (2 * (2 ^ (j + 1) * lam))) (2 ^ g * (2 * (2 ^ (j + 1) * lam)))
      ≤ (θ N ^ 2 ^ j) ^ 2 ^ i := by
  have hN := N_one_le (N := N)
  set l := 2 ^ (j + 1) * lam with hl
  have hev : Ev (2 * l) := (h.ev.pow (j + 1)).dbl
  have hD : 0 ≤ F.D l := F.D_nonneg (h.ev.pow _)
  set η := 3 ^ (j + 6) * F.D l with hη
  have hη0 : 0 ≤ η := by positivity
  have hηθ : η ≤ θ N ^ 2 ^ j := h.eta j
  have hθ1 : θ N ^ 2 ^ j ≤ θ N := by
    apply pow_le_of_le_one θ_pos.le (θ_le.trans (by norm_num)) (by positivity)
  have hη1 : η ≤ θ N := hηθ.trans hθ1
  have hNη : (N + 1) * η ≤ 1 := by
    have h1 : (N + 1) * η ≤ (N + 1) * θ N := mul_le_mul_of_nonneg_left hη1 (by linarith)
    have h2 := θ_mul (N := N)
    have h3 := θ_le (N := N)
    nlinarith
  -- untwisted defects
  have mono : ∀ {m : ℕ}, m ≤ j + 6 → 3 ^ m * F.D l ≤ η := fun hm =>
    mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) hm) hD
  have x1 : F.x (2 * l) (2 * l) (2 * (2 * l)) (2 ^ g * (2 * l)) ≤ η ^ 2 := by
    have := h.x_box (j + 1) 0 (h1 := 0) (h2 := 1) (h3 := g) (by omega)
    rw [← hl] at this
    simp only [zero_add, pow_one, pow_zero, one_mul] at this
    refine this.trans (pow_le_pow_left₀ (by positivity) (mono (by omega)) 2)
  have x2 : F.x (2 * l) (2 * l) (2 * l) (2 ^ g * (2 * l)) ≤ η ^ 2 := by
    have := h.x_box (j + 1) 0 (h1 := 0) (h2 := 0) (h3 := g) (by omega)
    rw [← hl] at this
    simp only [zero_add, pow_one, pow_zero, one_mul] at this
    refine this.trans (pow_le_pow_left₀ (by positivity) (mono (by omega)) 2)
  have hxN : η ^ 2 < 1 / N := by
    rw [lt_div_iff₀ (by linarith)]
    nlinarith
  have q1 := F.q_le_x _ _ _ hev (x1.trans_lt hxN)
  have r1 := F.r_ge k (2 * l) (2 * (2 * l)) (2 ^ g * (2 * l)) hev
  have y1 := F.y_le k (2 * l) (2 ^ g * (2 * l)) hev hev
  have y2 : F.y k (2 * l) (2 * l) (2 * l) (2 ^ g * (2 * l)) ≤ η := by
    have : (N:ℝ) * F.q (2 * l) (2 * l) (2 * (2 * l)) (2 ^ g * (2 * l)) ≤ N * η ^ 2 :=
      mul_le_mul_of_nonneg_left (q1.trans x1) (by linarith)
    nlinarith
  refine (F.y_pow k _ _ _ hev y2 (hη1.trans θ_le) i).trans ?_
  exact pow_le_pow_left₀ hη0 hηθ _

/-- **Area law at every scale.**  In the box `B_j` the twist costs at most `θ·θ^(4^j)`, and `4^j`
is the area of the plane of the twist in units of `(2λ)²`. -/
theorem Small.area (h : Small F lam ε) (j : ℕ) : ∀ k,
    1 - F.r k (2 * (2 ^ j * lam)) (2 * (2 ^ j * lam)) (2 ^ (j + 4) * (2 * (2 ^ j * lam)))
      (2 ^ (j + 4) * (2 * (2 ^ j * lam))) ≤ θ N * θ N ^ 4 ^ j := by
  have hN := N_one_le (N := N)
  have hθ0 : 0 < θ N := θ_pos
  have hθ4 : θ N ≤ 1 / 4 := θ_le
  have hNθ : (N:ℝ) * θ N = 1 / 4 := θ_mul
  induction j with
  | zero =>
    intro k
    have hev : Ev (2 * (2 ^ 0 * lam)) := (h.ev.pow 0).dbl
    have x1 := h.x_box 0 0 (h1 := 0) (h2 := 4) (h3 := 4) (by omega)
    simp only [zero_add, pow_one] at x1
    rw [show 2 ^ 0 * (2 * (2 ^ 0 * lam)) = 2 * (2 ^ 0 * lam) by ring] at x1
    have hd : 3 ^ (4 + 4) * F.D (2 ^ 0 * lam) ≤ 1 / (324 * N ^ 2) := by
      have := h.dec 0
      rw [pow_zero, pow_one] at this
      have h2 : F.D (2 ^ 0 * lam) ≤ 1 / (4 * 3 ^ 12 * N ^ 2) := this.trans h.le
      calc 3 ^ (4 + 4) * F.D (2 ^ 0 * lam) ≤ 3 ^ (4 + 4) * (1 / (4 * 3 ^ 12 * N ^ 2)) :=
            mul_le_mul_of_nonneg_left h2 (by positivity)
        _ = 1 / (324 * N ^ 2) := by field_simp; norm_num
    have hd0 : 0 ≤ 3 ^ (4 + 4) * F.D (2 ^ 0 * lam) :=
      mul_nonneg (by positivity) (F.D_nonneg (h.ev.pow 0))
    have x2 : F.x (2 * (2 ^ 0 * lam)) (2 * (2 ^ 0 * lam)) (2 ^ 4 * (2 * (2 ^ 0 * lam)))
        (2 ^ 4 * (2 * (2 ^ 0 * lam))) ≤ (1 / (324 * N ^ 2)) ^ 2 :=
      x1.trans (pow_le_pow_left₀ hd0 hd 2)
    have hs : ((1:ℝ) / (324 * N ^ 2)) ^ 2 ≤ 1 / (104976 * N ^ 3) := by
      rw [div_pow, one_pow]
      apply one_div_le_one_div_of_le (by positivity)
      nlinarith [pow_pos (by linarith : (0:ℝ) < N) 3]
    have hs2 : (1:ℝ) / (104976 * N ^ 3) < 1 / N := by
      apply one_div_lt_one_div_of_lt (by linarith)
      nlinarith [pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 1) hN 2]
    have q1 := F.q_le_x _ _ _ hev ((x2.trans hs).trans_lt hs2)
    have r1 := F.r_ge k (2 * (2 ^ 0 * lam)) (2 ^ 4 * (2 * (2 ^ 0 * lam)))
      (2 ^ 4 * (2 * (2 ^ 0 * lam))) hev
    refine r1.trans ?_
    calc (N:ℝ) * F.q (2 * (2 ^ 0 * lam)) (2 * (2 ^ 0 * lam)) (2 ^ 4 * (2 * (2 ^ 0 * lam)))
          (2 ^ 4 * (2 * (2 ^ 0 * lam))) ≤ N * (1 / (104976 * N ^ 3)) :=
          mul_le_mul_of_nonneg_left (q1.trans (x2.trans hs)) (by linarith)
      _ = 1 / (104976 * N ^ 2) := by field_simp
      _ ≤ 1 / (16 * N ^ 2) := by
          apply one_div_le_one_div_of_le (by positivity)
          nlinarith [sq_nonneg (N:ℝ)]
      _ = θ N * θ N ^ 4 ^ 0 := by
          rw [pow_zero, pow_one]; unfold θ; field_simp; norm_num
  | succ j ih =>
    intro k
    set l := 2 ^ j * lam with hl
    set L := 2 * l with hL
    have e1 : 2 ^ (j + 1) * lam = L := by rw [hL, hl]; ring
    rw [e1]
    set n := 2 ^ (j + 4) * L with hn
    have hev : Ev L := (h.ev.pow j).dbl
    have hevA : Ev (2 * L) := hev.dbl
    have hevn : Ev n := hev.pow _
    set β := θ N * θ N ^ 4 ^ j with hβ
    have hβ0 : 0 ≤ β := by positivity
    -- double the two sides of the plane of the twist
    have q0 : F.q L L n n ≤ β := F.q_le ih
    have q00 := F.q_nonneg L n n hev
    have x1 : F.x L L n n ≤ 1 / 4 := by
      have := h.x_box_quarter j 0 (h1 := 0) (h2 := j + 4) (h3 := j + 4) (by omega)
      simpa [← hl, ← hL, ← hn] using this
    have q1 : F.q (2 * L) L n n ≤ 4 / 3 * β ^ 2 :=
      (F.q_double _ _ _ hev x1).trans (by nlinarith)
    have x2 : F.x L (2 * L) n n ≤ 1 / 4 := by
      have := h.x_box_quarter j 0 (h1 := 1) (h2 := j + 4) (h3 := j + 4) (by omega)
      simpa [← hl, ← hL, ← hn] using this
    have q1' : F.q L (2 * L) n n ≤ 4 / 3 * β ^ 2 := by rw [q_swap]; exact q1
    have q10 := F.q_nonneg (2 * L) n n hev
    have q2 : F.q (2 * L) (2 * L) n n ≤ 3 * β ^ 4 := by
      refine (F.q_double _ _ _ hev x2).trans ?_
      have : F.q L (2 * L) n n ^ 2 ≤ (4 / 3 * β ^ 2) ^ 2 := pow_le_pow_left₀ q10 q1' 2
      nlinarith [sq_nonneg (β ^ 2)]
    have u1 : 1 - F.r k (2 * L) (2 * L) n n ≤ N * (3 * β ^ 4) :=
      (F.r_ge k _ _ _ hevA).trans (mul_le_mul_of_nonneg_left q2 (by linarith))
    -- the twisted defects are much smaller than `β ^ 4`
    set T := θ N ^ 4 ^ (j + 1) with hT
    have hT0 : 0 < T := by positivity
    have hθ1 : θ N ≤ 1 := hθ4.trans (by norm_num)
    have eb : ∀ i ≥ j + 3, ∀ g ≤ j + 5,
        F.y k (2 * L) (2 * L) (2 ^ i * (2 * L)) (2 ^ g * (2 * L)) ≤ T * T := by
      intro i hi g hg
      have := h.y_box j k (i := i) hg
      rw [e1] at this
      refine this.trans ?_
      have eT : T * T = θ N ^ (4 ^ (j + 1) + 4 ^ (j + 1)) := by rw [hT, ← pow_add]
      rw [← pow_mul, eT]
      apply pow_le_pow_of_le_one hθ0.le hθ1
      have h4 : (4:ℕ) ^ j = 2 ^ j * 2 ^ j := by
        rw [← mul_pow]; norm_num
      calc 4 ^ (j + 1) + 4 ^ (j + 1) = 2 ^ j * 2 ^ (j + 3) := by
            rw [pow_succ 4 j, h4, pow_add 2 j 3]; ring
        _ ≤ 2 ^ j * 2 ^ i := Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by norm_num) hi)
    have nA : n = 2 ^ (j + 3) * (2 * L) := by rw [hn]; ring
    have n2A : 2 * n = 2 ^ (j + 4) * (2 * L) := by rw [hn]; ring
    have n4A : 2 * (2 * n) = 2 ^ (j + 5) * (2 * L) := by rw [hn]; ring
    -- widen the two other directions by a factor of four each
    have w1 := F.r_double k (2 * L) n hevA hevn
    have y1 : F.y k (2 * L) (2 * L) n n ≤ T * T := by
      have := eb (j + 3) (by omega) (j + 3) (by omega); rwa [← nA] at this
    have w2 := F.r_double k (2 * L) n hevA hevn.dbl
    have y2 : F.y k (2 * L) (2 * L) (2 * n) n ≤ T * T := by
      have := eb (j + 4) (by omega) (j + 3) (by omega); rwa [← nA, ← n2A] at this
    have w3 := F.r_double k (2 * L) (2 * (2 * n)) hevA hevn
    have y3 : F.y k (2 * L) (2 * L) n (2 * (2 * n)) ≤ T * T := by
      have := eb (j + 3) (by omega) (j + 5) (by omega); rwa [← nA, ← n4A] at this
    have w4 := F.r_double k (2 * L) (2 * (2 * n)) hevA hevn.dbl
    have y4 : F.y k (2 * L) (2 * L) (2 * n) (2 * (2 * n)) ≤ T * T := by
      have := eb (j + 4) (by omega) (j + 5) (by omega); rwa [← n2A, ← n4A] at this
    rw [F.r_23 k (2 * L) (2 * L) n (2 * (2 * n))] at w3
    have fin : 1 - F.r k (2 * L) (2 * L) (2 * (2 * n)) (2 * (2 * n))
        ≤ 16 * (N * (3 * β ^ 4)) + 15 * (T * T) := by linarith
    have en : 2 ^ (j + 1 + 4) * (2 * L) = 2 * (2 * n) := by rw [n4A]
    rw [en]
    refine fin.trans ?_
    -- arithmetic
    have hβ4 : β ^ 4 = θ N ^ 4 * T := by
      rw [hβ, hT, mul_pow, ← pow_mul, pow_succ 4 j]
    have hTθ : T ≤ θ N ^ 4 := by
      rw [hT]
      apply pow_le_pow_of_le_one hθ0.le hθ1
      calc 4 = 4 ^ 1 := by norm_num
        _ ≤ 4 ^ (j + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have t2 : θ N ^ 2 ≤ 1 / 16 := by nlinarith
    have t3 : θ N ^ 3 ≤ 1 / 64 := by nlinarith [pow_pos hθ0 2]
    have s1 : 16 * (N * (3 * β ^ 4)) = 12 * (θ N ^ 2 * (θ N * T)) := by
      rw [hβ4]
      have : 16 * (N * (3 * (θ N ^ 4 * T))) = 48 * (N * θ N) * (θ N ^ 2 * (θ N * T)) := by ring
      rw [this, hNθ]; ring
    have hθT : 0 < θ N * T := by positivity
    have s2 : 12 * (θ N ^ 2 * (θ N * T)) ≤ 3 / 4 * (θ N * T) := by nlinarith
    have s3 : 15 * (T * T) ≤ 1 / 4 * (θ N * T) := by
      have : T * T ≤ θ N ^ 4 * T := mul_le_mul_of_nonneg_right hTθ hT0.le
      have e4 : θ N ^ 4 * T = θ N ^ 3 * (θ N * T) := by ring
      nlinarith
    rw [s1]; linarith

/-- **The lone phase over a long time.**  Its share in the box with extents
`2^i·2l, 2l, n, n` (`l = 2^j λ`, `n = 2^(j+4)·2l`) is at most `θ^(4^j·2^i)`. -/
theorem Small.lone (h : Small F lam ε) (j i : ℕ) :
    F.q (2 ^ i * (2 * (2 ^ j * lam))) (2 * (2 ^ j * lam)) (2 ^ (j + 4) * (2 * (2 ^ j * lam)))
      (2 ^ (j + 4) * (2 * (2 ^ j * lam))) ≤ θ N ^ (4 ^ j * 2 ^ i) := by
  have hθ0 : 0 < θ N := θ_pos
  have hθ4 : θ N ≤ 1 / 4 := θ_le
  set L := 2 * (2 ^ j * lam) with hL
  set n := 2 ^ (j + 4) * L with hn
  have hev : Ev L := (h.ev.pow j).dbl
  set t := θ N ^ 4 ^ j with ht
  have ht0 : 0 < t := by positivity
  have key : 4 / 3 * F.q (2 ^ i * L) L n n ≤ t ^ 2 ^ i := by
    induction i with
    | zero =>
      have := F.q_le (h.area j)
      rw [← hL, ← hn, ← ht] at this
      rw [pow_zero, one_mul, pow_one]
      nlinarith
    | succ i ih =>
      have hx : F.x (2 ^ i * L) L n n ≤ 1 / 4 := by
        have := h.x_box_quarter j i (h1 := 0) (h2 := j + 4) (h3 := j + 4) (by omega)
        rw [show 2 ^ (i + 1) * (2 ^ j * lam) = 2 ^ i * L by rw [hL]; ring, pow_zero, one_mul]
          at this
        exact this
      have q1 := F.q_double L n n (hev.pow i) hx
      have q0 := F.q_nonneg L n n (hev.pow i)
      rw [show 2 ^ (i + 1) * L = 2 * (2 ^ i * L) by ring, pow_succ 2 i, pow_mul]
      have : (4 / 3 * F.q (2 ^ i * L) L n n) ^ 2 ≤ (t ^ 2 ^ i) ^ 2 :=
        pow_le_pow_left₀ (by positivity) ih 2
      nlinarith
  have q0 := F.q_nonneg L n n (hev.pow i)
  rw [pow_mul, ← ht]
  linarith

end BoxFamily

end Confine
