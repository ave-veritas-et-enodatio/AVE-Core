# Second try: a voxel's size from gravity's strength (test 18), simple numbers worked again

Paper only. 2026-12-28, by the thread that keeps the framings doc. The result itself is in
/mnt/project-files/voxel-size-from-gravity/result-note.md (by "Calculate voxel size from gravity").

- simple.py: the size from the saving in beats (width = root of 16 pi times the saving, in Planck lengths),
  meters, how many times too strong gravity is at 1e-31 m, joules of one voxel, lifting a kilogram.
  All agree with the note. For springy walls plain adding gives 7.0 to 8.4, the note has 7.3 to 8.2.
- spread.py: how much voxels in a foam without order differ in size. Pure chance: widths spread by 14.1 percent,
  RMS 1.0 percent above the plain mean. No two closer than 0.8 of a width: 4.8 percent and 0.1 percent.
- Not worked here: the foams in bent space, light's share, the walls' share, the electron's.
- Energy: these sums move none.

Run: python3 -I simple.py ; python3 -I spread.py (numpy and scipy, 5 seconds)
