/- C7 test 2. SHOULD SHOW: compiles without error. Each headline theorem is applied to a
   real case (n = 3, beta = 1/250000 where it reaches, else beta = 1/409600, or the count of three
   at beta = 5), down to plain numbers. -/
import Confine.Main
open MeasureTheory Finset Confine

/-- the proof in Strong.lean really gives: the leak of the box L = 2 is at most 4096 beta -/
theorem t_defect_two (n : ℕ) [NeZero n] {β : ℝ} (hβ : 0 ≤ β) :
    boxDefect (haarSU n) (wilson n β) 2 ≤ 4096 * β := by
  unfold boxDefect
  have h1 := le_torZ n hβ 1 (2 * 2) (2 * 2) (2 * 2) (2 * 2)
  have h2 := torZ_le_one n hβ 1 2 (2 * 2) (2 * 2) (2 * 2)
  have h3 : 0 < torZ (haarSU n) (wilson n β) 1 2 (2 * 2) (2 * 2) (2 * 2) :=
    torZ_pos (wilson_cont n β) _ _ _ _ _
  set P := torZ (haarSU n) (wilson n β) 1 (2 * 2) (2 * 2) (2 * 2) (2 * 2)
  set Q := torZ (haarSU n) (wilson n β) 1 2 (2 * 2) (2 * 2) (2 * 2)
  have h4 : 1 - β * 4096 ≤ P := by
    refine le_trans ?_ h1
    have := Real.add_one_le_exp (-(β * (((2 * 2 : ℕ) : ℝ) * ((2 * 2 : ℕ) : ℝ) * ((2 * 2 : ℕ) : ℝ)
      * ((2 * 2 : ℕ) : ℝ) * 16)))
    push_cast at this ⊢
    linarith
  have h5 : P ≤ P / Q ^ 2 := by
    rw [le_div_iff₀ (by positivity)]
    have hP : 0 < P := lt_of_lt_of_le (Real.exp_pos _) h1
    have : Q ^ 2 ≤ 1 := by nlinarith
    nlinarith
  linarith

theorem t_defect_nonneg (β : ℝ) {L : ℕ} (hL : Even L) (hL0 : 0 < L)
    (h : boxDefect (haarSU 3) (wilson 3 β) L < 1 / 50) :
    0 ≤ boxDefect (haarSU 3) (wilson 3 β) L :=
  (boxDefect_pow (haarSU 3) (wilson_cont 3 β) (wilson_class 3 β) (wilson_inv 3 β) hL hL0 h 0).1

/-- beta = 1/250000: a box 512 x 512 x 8192 x 8192 holds a lone share of at most 1/12
    (its ceiling is 2/3) -/
theorem t_num_250000 :
    loneShare (haarSU 3) (wilson 3 (1 / 250000)) 3 (phase 3) 512 512 8192 8192 ≤ 1 / 12 := by
  have hD := t_defect_two 3 (β := 1 / 250000) (by norm_num)
  have hD0 := t_defect_nonneg (1 / 250000) (L := 2) (by decide) (by norm_num)
    (box_passes 3 (by norm_num) le_rfl)
  have hm : (50 * boxDefect (haarSU 3) (wilson 3 (1 / 250000)) 2) ^ 2 ^ 7
      ≤ 1 / (4 * 3 ^ 12 * ((3 : ℕ) : ℝ) ^ 2) := by
    calc (50 * boxDefect (haarSU 3) (wilson 3 (1 / 250000)) 2) ^ 2 ^ 7
        ≤ (0.8192 : ℝ) ^ 2 ^ 7 := pow_le_pow_left₀ (by positivity) (by linarith) _
      _ ≤ _ := by norm_num
  have key := one_box_explicit (haarSU 3) (wilson_cont 3 (1 / 250000)) (wilson_class 3 _)
    (wilson_inv 3 _) 3 (phase_central 3) (phase_pow 3) (L := 2) (by decide) (by norm_num)
    (by linarith) 7 hm 0 0
  have e1 : (2 ^ 0 * (2 ^ 0 * (2 * (2 ^ 7 * 2))) : ℕ) = 512 := by norm_num
  have e2 : (2 ^ 0 * (2 * (2 ^ 7 * 2)) : ℕ) = 512 := by norm_num
  have e3 : (2 * (2 ^ 7 * 2) : ℕ) = 512 := by norm_num
  have e4 : (2 ^ (0 + 4) * 512 : ℕ) = 8192 := by norm_num
  rw [e1, e2, e4, e3] at key
  refine key.trans (le_of_eq ?_)
  have h : Real.log (4 * ((3 : ℕ) : ℝ)) / ((512 : ℕ) : ℝ) ^ 2 * ((512 : ℕ) : ℝ) * ((512 : ℕ) : ℝ)
      = Real.log 12 := by
    rw [show (4 * ((3 : ℕ) : ℝ)) = 12 by norm_num]; push_cast; ring
  rw [h, Real.exp_neg, Real.exp_log (by norm_num)]; norm_num

/-- SU3_explicit asks for 1 percent. box_passes at 1/250000 only gives 1.64 percent, so the
    first coupling this proof reaches is 1/409600. -/
theorem t_num_409600 :
    loneShare (haarSU 3) (wilson 3 (1 / 409600)) 3 (phase 3) 128 128 2048 2048 ≤ 1 / 12 := by
  have hD := t_defect_two 3 (β := 1 / 409600) (by norm_num)
  have key := SU3_explicit (1 / 409600) (L := 2) (by decide) (by norm_num) (by linarith) 0 0
  have e1 : (2 ^ 0 * (2 ^ 0 * (64 * 2)) : ℕ) = 128 := by norm_num
  have e2 : (2 ^ 0 * (64 * 2) : ℕ) = 128 := by norm_num
  have e3 : (64 * 2 : ℕ) = 128 := by norm_num
  have e4 : (2 ^ (0 + 4) * 128 : ℕ) = 2048 := by norm_num
  rw [e1, e2, e4, e3] at key
  refine key.trans (le_of_eq ?_)
  have h : Real.log 12 / ((128 : ℕ) : ℝ) ^ 2 * ((128 : ℕ) : ℝ) * ((128 : ℕ) : ℝ)
      = Real.log 12 := by push_cast; ring
  rw [h, Real.exp_neg, Real.exp_log (by norm_num)]; norm_num

example := SU_strong_coupling 3 (β := 1 / 250000) (by norm_num) le_rfl
example := SU_one_box 3 (1 / 250000) (L := 2) (by decide) (by norm_num)
  (box_passes 3 (by norm_num) le_rfl)
example := SU_pair_confines 3 (by norm_num) (1 / 250000) (L := 2) (by decide) (by norm_num)
  (box_passes 3 (by norm_num) le_rfl)
example := SU_pair_strong_coupling 3 (by norm_num) (β := 1 / 250000) (by norm_num) le_rfl
example := SU_one_box_gap 3 (1 / 250000) (L := 2) (by decide) (by norm_num)
  (box_passes 3 (by norm_num) le_rfl)
example := SU_first_failure 3
example := act_is_wilson 3 (1 / 250000) 2 2 2 2 (fun _ => 1)

example : 3 / 8 ≤ loneShare haarCount3 (wilson3 5) 3 (Multiplicative.ofAdd (1 : ZMod 3)) 1 1 16 16 :=
  (count_of_three_lets_go (β := 5) le_rfl).1 1 16 (by norm_num) (by norm_num)
example : 1 / 50 ≤ boxDefect haarCount3 (wilson3 5) 2 :=
  (count_of_three_lets_go (β := 5) le_rfl).2 2 (by decide) (by norm_num)

/-- the network theorem on a ring of 6 points with charges 1 and -1 three steps apart
    (counts mod 3): its hypotheses can be met. The flow is 1 on the links into 1, 2, 3. -/
def ringE : Unit → Fin 6 ≃ Fin 6 := fun _ => finRotate 6
def ringF : Unit → Fin 6 → ZMod 3 := fun _ q => if q = 1 ∨ q = 2 ∨ q = 3 then 1 else 0
def ringJ : Fin 6 → ZMod 3 := ![1, 0, 0, -1, 0, 0]
def ringH : Fin 6 → ℕ := ![0, 1, 2, 3, 2, 1]
example : 3 ≤ (Finset.univ.filter fun l : Unit × Fin 6 => ringF l.1 l.2 ≠ 0).card :=
  lone_phase_needs_wire ringE ringF ringJ (by decide) (A := 0) (by decide) ringH (by decide)
    (by decide) (R := 3) (by decide)
/-- the same theorem holds for an ordinary current (whole numbers): not special to color -/
def ringFi : Unit → Fin 6 → ℤ := fun _ q => if q = 1 ∨ q = 2 ∨ q = 3 then 1 else 0
def ringJi : Fin 6 → ℤ := ![1, 0, 0, -1, 0, 0]
example : 3 ≤ (Finset.univ.filter fun l : Unit × Fin 6 => ringFi l.1 l.2 ≠ 0).card :=
  lone_phase_needs_wire ringE ringFi ringJi (by decide) (A := 0) (by decide) ringH (by decide)
    (by decide) (R := 3) (by decide)
