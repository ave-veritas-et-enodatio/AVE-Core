# What the vacuum must do at its ports, and the smallest circuit for it

Made on December 27, 2026, in the thread that keeps the framings doc
(https://claude.ai/artifact/ETwmhtFEDzUKDuuJcZnPZR, tab "Datasheet and plan", heading "What the vacuum must do").
Sorted and counted by one Claude, checked by another (17:25 and 20:02 Pacific), by no person.

- rules_sort.tsv: the 40 rules of the rules tracker that are put in by hand since the cleanup (20:31 Pacific on
  December 27, 2026), each with its group. Any vacuum needs 17: 12 from our own list and 5 from known physics.
  Only voxels need 23: 5 to build light's line, 10 to put an electron on voxels, 1 for thirds of a charge,
  7 to hold voxels and let them move. Seven more rules stand on the shelf and aren't counted.
  The reasons are in proof-methods/rules-cleanup/, the check in independent-audit/rules-cleanup-2026-12-28/.
- rules_sort_45_before_cleanup.tsv: the old sort of the 45, as the check of 17:25 on December 27 read it.
- sort_rules.py: reads a saved read of the tracker tab and rules_sort.tsv, and checks that every rule that is
  put in has exactly one group and that no group names a rule that is not put in any more.
  Use: python3 -I sort_rules.py <saved read of the tracker tab> rules_sort.tsv
  Run it again after any change to the tracker.
- walk_figures.py: the simple numbers of the walk of 14:37 to 15:06 on December 27, worked again
  (dark energy a voxel, light's noise, the random swing, the skin, the Crab's offset).

Numbers: a smooth line needs 26 (one each in lines 2, 6, 7 and 12 of the spec, three in line 11, 19 in line 13),
our voxels 27, because of their own size.

Energy: a spec moves none. Nothing in, nothing stored, nothing out.
