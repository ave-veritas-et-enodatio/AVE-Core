# How much charge a voxel or a patch can take, worked again (test 8 of the plan)

For the wall law thread's result told on December 26 at 23:37 Pacific (branch commit b17a820, section 9LC), framings 7, 57 and 86 of the framings doc.
Own script of the thread "Document the key vacuum framings" (Claude), not copied from the authors. No person has read it. A second look at the simple numbers and no check of the whole.

- `knee_numbers.py` solves an electron on a small charged ball, with light's strength growing close in, and does the arithmetic of the energies and of the offset. One second: `python3 -I knee_numbers.py` (needs numpy and scipy).
- `knee_numbers_out.txt` is what it printed.

**Put in:** Planck's constant, light's speed, 1/137 far from a charge and the weights of the known particles, which set how it grows close in. A voxel 3.5e-29 m wide is the widest that light allows, not a measurement.

What held

- An electron pair pops out at 117.8 charges on a ball 8.9e-31 m wide, 120.0 at the widest voxel, 138.0 at 1e-18 m, 169.4 at a big nucleus (thread 117.5, 119.7, 137.7, 169.4).
- A plain capacitor with 17.6 J for one charge stores 49,400 J at 53 charges and 89,000 J at 71 (thread 48,400 and 85,000 J, because its capacitor grows by 9 to 14 percent on the way).
- Test 6 had 10.5 to 11.1 J for one charge. Light's strength close in makes that 12.6 to 13.3 J, and a single voxel stores a quarter more than its walls alone, so 10 to 18 J by the way of counting.
- If a wall's law kept a pace of its own, 1/137 would move 40 to 24,000 times more than clocks allow.

Not worked here: the 53 to 71 charges themselves, the heavier particles, the walls that swell. The W and the Higgs are not among the loads in the thread's sums either; on spots under 1e-18 m they could halve the totals.

**Energy, at the widest voxel.** In, from whoever pushes: 17.6 J for the first charge, 48,400 to 85,000 J up to the first pair. Stored: the same. Out: all of it when the push ends. No gap.
