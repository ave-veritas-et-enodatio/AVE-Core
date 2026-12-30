import Confine.Main
/- C2_3. Expected: all compile. -/
open Confine
#print axioms SU_pair_confines
#print axioms count_lone_share
#print axioms count_no_box_passes
#print axioms linear_circuit_spreads
-- hypotheses of the two box theorems can be met for color at a coupling above zero
example := SU_pair_confines 3 (by norm_num) (1/250000) (L := 2) (by decide) (by norm_num) (box_passes 3 (by norm_num) le_rfl)
example := SU_one_box_gap 3 (1/250000) (L := 2) (by decide) (by norm_num) (box_passes 3 (by norm_num) le_rfl)
-- the count of three at beta = 5, in the smallest box: share 3/8, and at small beta the same count passes some box
example : 3 / 8 ≤ loneShare haarCount3 (wilson3 5) 3 (Multiplicative.ofAdd (1 : ZMod 3)) 1 1 16 16 :=
  (count_of_three_lets_go le_rfl).1 1 16 one_pos (by norm_num)
example : ∃ β : ℝ, 0 < β ∧ ∃ L : ℕ, Even L ∧ 0 < L ∧ boxDefect haarCount3 (wilson3 β) L < 1 / 50 := by
  obtain ⟨b, h0, -, h, -⟩ := count_of_three_melts
  exact ⟨b / 2, by linarith, h _ (by linarith) (by linarith)⟩
