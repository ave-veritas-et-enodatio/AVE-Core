# The simple numbers of the vacuum full of rings, worked again

December 26, 2026, by the thread "Document the key vacuum framings": first at 01:02 Pacific, put right at 02:31 after the independent check. Paper only. It belongs to framing 34 of the framings doc and goes over section 9PL (question 259). It isn't the independent check. That one is in `../../independent-audit/full-of-rings-2026-12-26/CHECK.md`, points R1 to R21.

## Read this first: don't quote joules a voxel for the vacuum
The first script here, `by_hand.py`, got 4,805 J and 2,371 J in, 98,837 J out and 91,661 J less stored for each voxel, and I wrote that all of it agrees with the note. The arithmetic does. The meaning doesn't hold, and my script had the same two flaws as the note:
- Its zero was a dark vacuum without lines, and nobody starts from that. A coil's field energy is never under nought. Counted that way, less is stored among the rings, and nothing is paid out (R4).
- It let each wall carry one line at most. Lines as strong as the strong force lie many deep on a wall (R5).

What holds instead: **a longer line costs the electron nothing, because the vacuum is full of such lines anyway.** So nobody has to pay for its length.

Lesson: a recount that uses the same table as the author can only find slips in the arithmetic. Ask what the zero is, and what the table leaves out.

## What holds, at the widest voxel (3.5e-29 m)
`after_check.py` (under a second, output in `after_check_out.txt`):
- Rings win over a dark vacuum once a seam's loop current holds with 0.256 of what a line on a wall costs. The check's samples have 0.252 to 0.256. It's a jump: walls with a line go from 4 to 30 in 100 (the check has 4 to 27).
- One unit of turning on a voxel is 903 J, a hop is 452 J, making a pair is 194 J, and 14 of those are 2,710 J. That match with the electron's weight is set by hand to 1 part in 3 x 10^16.

`by_hand.py` (output in `by_hand_out.txt`), only these lines of it:
- The loop currents are 17.7 to 18.3 times over that mark if lines count only odd or even at every wall. That takes tightly held pairs in the vacuum. Without them the check finds 5 to 8 times (R2), and the electron still runs free.
- Where plain contacts pay, an electron hangs on a string of 59 J a voxel, or 31 J at best, if a voxel takes one unit at most and rows never cross (R15).
- Two half units that cancel on one voxel save 677 J, 3.5 steps.

## By hand, not in the scripts
- With the loop currents' sign turned over, two light electrons come out at a price of 6 steps, in place of one at 14. That's for Kelvin's foam (R11).
- A seam asks for the rule that two electrons never share a place only if what sits on a wall looks the same from both sides. For a line that's odd when its wall is turned end for end, it's the reverse.
- A light electron whose spin is tied to its motion asks for the rule on any net, because its steps have a part that changes sign with the direction.
