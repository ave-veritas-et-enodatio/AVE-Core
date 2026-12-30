import Confine.Textbook
import Confine.Balanced
import Confine.Decoy
import Confine.Critical
import Confine.Explicit
import Confine.Gap
import Confine.Network
import Confine.Refinement
import Confine.Margin
import Confine.Rate
import Confine.Passive
import Confine.Circuit

/-!
# What is proved, and on what

Every headline theorem, with the axioms Lean says it uses.  `propext`, `Classical.choice` and
`Quot.sound` are Lean's own three standard axioms; `sorryAx` would mark a gap.
-/

namespace Confine

-- the box test is enough
#print axioms one_box_confines
#print axioms SU_one_box
#print axioms SU3_explicit
#print axioms SU_pair_confines
#print axioms SU_one_box_gap
#print axioms act_is_wilson
-- the same at every distance up to half the box
#print axioms SU_pair_everywhere
#print axioms SU_gap_everywhere
#print axioms SU3_pair_explicit
#print axioms SU3_gap_explicit
#print axioms pair_energy_in_growing_boxes
-- the box test passes at strong coupling
#print axioms box_passes
#print axioms SU_strong_coupling
#print axioms SU_pair_strong_coupling
-- the step that is left
#print axioms SU_first_failure
#print axioms color_held_if_good_box
#print axioms physical_tension
#print axioms all_if_good_box_two_loop
#print axioms good_box_of_refinement
#print axioms color_at_every_coupling
#print axioms law_with_shrinking_reach
#print axioms color_held_of_margin
-- how color could let go
#print axioms good_box_spreads
#print axioms lets_go_only_where_zeros_close_in
#print axioms color_held_or_zeros_close_in
#print axioms color_first_zeros
-- how far the poles keep away sets the size of the gap
#print axioms leak_rate
#print axioms gap_everywhere_of_margin
#print axioms gap_rate_of_late_margin
#print axioms gap_outgrows_textbook
#print axioms poles_come_this_near
#print axioms gap_in_meters_of_poles
#print axioms gap_in_meters_or_poles_inside
-- the open step in the words of network theory, which is a way of speaking
#print axioms half_is_kept
#print axioms passive_everywhere_never_falls
#print axioms power_not_passive
#print axioms gap_in_meters_of_passive
#print axioms gap_in_meters_tfae
#print axioms pull_in_meters_tfae
#print axioms open_step_tfae
#print axioms textbook_rate_not_passive
-- is there a reason for passivity: for each level yes, for the gap between two no
#print axioms level_passive
#print axioms splitting_not_passive
#print axioms rate_not_passive_in_stiffness
-- what the count of three does alone
#print axioms count_of_three_breaks_the_law
#print axioms count_of_three_zeros_close_in
#print axioms count_of_three_lets_go
#print axioms count_of_three_melts
#print axioms grid_turn
-- the three-phase line
#print axioms lone_phase_needs_wire
#print axioms lone_phase_needs_return
#print axioms balanced_three_free
#print axioms reads_zero_iff_balanced
#print axioms balanced_ignores_third
-- which kind of part holds (ordinary current, not color)
#print axioms resistor_grid_lets_go
#print axioms threshold_grid_holds
#print axioms threshold_needed
#print axioms whole_units_hold

end Confine
