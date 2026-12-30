# New voxels, swaps and Grant's flip rule, worked again

For the spin thread's result told on December 27 at 05:20 Pacific (question 157r, branch commit 9260b96ee, section 9MG), framings 78, 35 and 90 of the framings doc.
The question is Grant's of December 24: could the way new voxels come in "impart all of these characteristics"?
Own scripts of the thread "Document the key vacuum framings" (Claude), no shared code. No person has read them. This is a second look at the signs and the simple numbers, and no independent check.

- `swap_numbers.py`: the signs, what a trace weighs, the half minute, and the flicker at swaps and new voxels. 27 seconds: `python3 -I swap_numbers.py ../matched-handoff` (needs numpy and scipy). Output: `swap_numbers_out.txt`.
- `last_bit.py`: how many crooked corners keep two ports in step if a seam acts as a wire only over its last bit. 2 seconds: `python3 -I last_bit.py ../matched-handoff`. Output: `last_bit_out.txt`.

**Put in:** half units of turning with a plain tied pair on each seam that looks the same from both ends, that how finely space is cut doesn't show, one price law for all corners, seams that pull and pass on by their triangle, 1,769 J for a pair at voxels 3.5e-29 m apart (taken over). Grant's working assumptions: no voxel has a state of its own, and new voxels can form.

What held

- Signs. A swap that opens a wall: 15 ways through, 6 get one more seam and corner, 3 lose one, 6 stay. A new voxel at a corner: all 6 get one more. With half units a trace is missing only if the corner counts minus. With two unlike ends at once only 1 of 8 rules leaves none: minus between two corners, minus at one, and the positron's step like the electron's.
- What a trace at a new voxel weighs: 0.974, 1.064 and 1.121 pairs over the number of corners (thread 0.97, 1.06, 1.12). With very strong new seams 1.68 (thread 1.67). With the flip rule nothing, to 1e-14.
- An electron that shares would gain its own weight again in 24 to 47 s at today's growth of space (thread 25 to 45).
- Flicker of one kind, on six foams of my own with 24 voxels: a swap that opens a wall lowers it by 5,100 to 9,300 J (thread 5,500 to 9,500), a new voxel by 14,600 to 34,100 J (thread 15,100 to 34,100).
- With short seams as wires the jumps fall as one over the wire's strength. Two corners joined by a wire act as one with both rooms.
- One new seam of the wrong sign: 475 to 1,260 J if it keeps its strength, 4,300 to 7,800 J as a short wire (thread 400 to 1,290, and 4,100 to 4,200).

One figure is off, and nothing hangs on it

- A trace at a swap weighs 1.59 to 2.04 pairs over the number of corners, not 1.53. The thread's sum puts the quarter turn also on ways that keep their number of corners, and none on the ways that lose one.

What I add

- For each voxel the flicker of one kind takes 14,100 J off in Kelvin's foam and 17,900 to 18,600 J in foams as they fall. Light's noise adds 10,523 J.
- By hand, for an electron that's dear to make: strong short seams pull against ports that square themselves up. If a seam passes an electron on as one over its length from the middle length down, 19 corners in 100 would keep two ports in step with one kind of particle, 3.5 with 24. From a tenth of the middle length down it's 2, from a hundredth down 0.2.

Not worked here: how long a swap takes, what light does at a swap or a new voxel, the voxels' drift, how filled seas overlap, boxes of 16 corners.

**Energy, for one kind of particle at voxels 3.5e-29 m apart.** The signs: in 0, stored 0, out 0. A swap that opens a wall: in 0, the flicker's level falls by 5,100 to 9,300 J, out as much, and nobody known takes it. Closing the wall takes as much. A new voxel at a corner: in 0, 14,600 to 34,100 J lower, out as much, and nobody known takes it.
