/- C7 test 1. SHOULD SHOW: every line lists at most propext, Classical.choice, Quot.sound.
   The last command walks over EVERY constant of the Confine files: it must print
   "bad: #[]". The #check lines print all implicit variables and instances. -/
import Confine.Main
import Lean.Util.CollectAxioms
open Confine

-- named on the page
#print axioms SU_pair_confines
#print axioms SU3_explicit
#print axioms SU_one_box_gap
#print axioms SU_strong_coupling
#print axioms count_of_three_lets_go
#print axioms SU_first_failure
#print axioms color_held_if_good_box
#print axioms reads_zero_iff_balanced
#print axioms lone_phase_needs_wire
#print axioms balanced_three_free
#print axioms linear_circuit_spreads      -- on the page, NOT in Main.lean
#print axioms uniform_turn_is_central
#print axioms act_is_wilson
-- carry a sentence of the page, but NOT in Main.lean
#print axioms box_passes                  -- "a passing box exists"
#print axioms BoxFamily.D_double          -- "50 times its own square"
#print axioms boxDefect_pow
#print axioms count_no_box_passes
#print axioms count_lone_share
#print axioms one_box_gap
#print axioms pair_confines
-- rest of Main.lean
#print axioms one_box_confines
#print axioms SU_one_box
#print axioms SU_pair_strong_coupling
#print axioms physical_tension
#print axioms count_of_three_melts
#print axioms lone_phase_needs_return
#print axioms balanced_ignores_third

#check @one_box_confines
#check @SU_one_box
#check @SU3_explicit
#check @SU_pair_confines
#check @SU_one_box_gap
#check @SU_first_failure
#check @color_held_if_good_box
#check @count_lone_share
#check @lone_phase_needs_wire
#check @linear_circuit_spreads

open Lean in
run_cmd do
  let env ← getEnv
  let ok : List Name := [``propext, ``Classical.choice, ``Quot.sound]
  let mut bad : Array (Name × String) := #[]
  let mut count := 0
  for (n, ci) in env.constants.map₁.toList do
    if let some idx := env.getModuleIdxFor? n then
      if (env.header.moduleNames[idx.toNat]!).getRoot == `Confine then
        count := count + 1
        if ci.isUnsafe then bad := bad.push (n, "unsafe")
        match ci with
        | .axiomInfo _ => bad := bad.push (n, "axiom")
        | .opaqueInfo _ => bad := bad.push (n, "opaque")
        | _ => pure ()
        for a in (← Lean.collectAxioms n) do
          unless ok.contains a do bad := bad.push (n, toString a)
  logInfo m!"constants in Confine files: {count}; bad: {bad}"
