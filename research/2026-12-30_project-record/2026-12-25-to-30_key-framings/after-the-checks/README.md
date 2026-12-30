# After the checks of December 27 (sections 9MC, 9MB, 9MH) and the small part at a corner (9MI)

Written 2026-12-27, 17:46Z, by the thread that keeps the framings doc. Paper only. No person has checked this.

`after_checks.py` works the simple numbers of those results again, my own way. It runs in about 40 seconds:

    python3 -I after_checks.py ../matched-handoff ../new-voxels-and-flips

The two folders hold the functions that make foams without order. The output of the last run is in `after_checks_out.txt`.

1. **Joules and digits.** One pair on a seam is 1,769 J at the widest voxel (3.5e-29 m) and 350 times that at 1e-31 m. The lead of the flip rule on five-sided walls is 0.209 pairs, 370 J. An electron's price at a corner has to match what steps and pulls win back to 16.5 digits at the widest voxel, 19.0 at 1e-31 m.
2. **How far off the flip rule is if turning a port costs something.** Ports at 116, 112, 105 and 93 degrees leave a trade of two electrons at 172, 164, 150 and 125 degrees of phase. 180 would be exact.
3. **One price for all corners of a foam without order.** Enough for an end that keeps its like away (three foams, 157 to 310 corners, light state on nine tenths of them). Not enough for an end that shares, nor for either one if steps act like wires all along.
4. **The window of the small part, by hand.** A plain body starts by itself up to a first half unit of 231 J (the spin thread has 221 by hand, 210 from its runs).

Agrees with: result notes of 9MC, 9MB, 9MH, 9MI on `analysis/voxel-pitch-kill-tests` at `15e0682a`, and the CHECK.md files of the independent check.

Not worked here: the lead itself, the proof for very many kinds, the runs of the small part.

Energy: compares levels at rest. Nothing goes in, is stored or comes out in parts 1 to 3. For the small part, one corner and one kind at the widest voxel: nothing in, the flicker gives 1,038 J, 197 J stored, 841 J out, nobody known takes it.
