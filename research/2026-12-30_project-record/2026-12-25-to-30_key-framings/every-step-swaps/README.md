# A line whose every step swaps its two wires: what the first look hangs on

> **Corrected December 26, 07:38Z, after the independent check (`/mnt/project-files/independent-audit/two-wires-2026-12-26/CHECK.md`, W1, W2).** Point 8 below is wrong. I called the seam argument sound, and it is not: it leaves out the phase of the end's own half unit. A crossing with a gyrator that looks the same from both sides keeps spin up and spin down exactly alike, with no sign put in. And `one_corner.py` counts an end in wire 1 together with an opposite end in wire 2 at the same voxel, so its gap is the strength of a seam's coil and no difference between spin up and down. What stands: the plain swap is out, the first light electron was a slip, and on foam the mirror sign is put in by hand. New: an end that walks leaves energy on every wall (`../trail/`).

By the thread "Document the key vacuum framings", 2026-12-25, 19:20 to 20:00 Pacific. On paper, on the neat (Kelvin) foam only.
It concerns the first look in section 9PH, `lopsided/lp_cover.py` on AVE-Core branch `analysis/voxel-pitch-kill-tests`.
At 19:49 the thread "Test phase handover in foam swaps", whose file that is, agreed to points 1, 2 and 5: the cut was a slip, and it had found point 5 by itself.
As a plain swap the idea is out. Nobody else has checked any of it.

1. `table()` in that file sends the net whose every step swaps to the table of 9PG. There a cut keeps its two places on the way, b and g, in the wire of its ends.
   The file's own lines for the other two nets put b and g in the wire that the step comes from. Used for this net too, they give another vacuum.
2. As it was: weight nought at prices 1.674 and 1.914 with the extra minus, four levels, one speed in all directions. Without the shortcut: weight nought at 0.026,
   0.845, 1.584, 2.219, 2.608, 2.743, 3.378 and 3.427, with or without the extra minus, and near each the energy goes with the square of the momentum. No light electron.
3. The extra minus is the same net as "both ends swap alike and the pairs made in wire 2 count minus", and as "both ends turn alike by a quarter turn at each swap,
   +90 degrees from wire 1 to 2 and -90 back". A phase that goes with the charge changes nothing.
4. By hand: what a wall does to a line it does to the plus end as W and to the minus end as W*. A pair made in wire 1 whose ends both go through that wall and which
   closes in wire 2 then counts |W|^2 = +1. This holds for a plain swap only. For a crossing that turns the whirl it settles nothing (remark of the other thread).
5. The whirl. Spin up is an end of line 1 with an end of its partner, spin down an end of line 2 with minus an end of its partner. A lossless part keeps the whirl between
   any two ends, so a swap of line for line and partner for partner can't send up to down, whatever its signs.
6. What can: a family of whole-number crossings with a gyrator in them, one for each whole number p. p = 0 trades line for partner line. It lets the wires' own waves
   through in full only at h/e^2, a push of 1/2. p = -1 exchanges go and return and adds two line ends for each partner's end. It passes 99.5 percent at a push of 0.035
   and 93 percent at 0.14.
7. p = -1 is a plain exchange of go and return, if a gyrator of one whole unit sits at each corner, opposite in the two wires. Then spin up and spin down also carry the
   same of both counts that such a net keeps, which they don't on a net of plain swaps.
8. It fails all the same, at the seams (the other thread's argument of 19:53, read here at 20:00 and found sound). Three crossings round a seam make one, so spin up and
   spin down become one and the same end, which differs only in the way its lines run round a seam. The seam's own coil turns the one way into the other. With coils at
   seams only, a ring adds the same to both wires on every wall, so the difference of the wires never tells the two apart. All coils act with the same sign, so the lowest
   state is single, at any push and on any foam. More coils can make the split small and not nought, because a film run backwards only relabels lines there.
   So the tie needs a sign, or a state of its own at the voxel or the end, put in by hand.

Files: `every_step_swaps.py` (own table; its last test, with a push that does not ask for the sign, says nothing either way), `where_the_minus_sits.py` (points 2 and 3),
`their_file_without_the_shortcut.py` (the thread's own file, two lines taken out), `energy_near_nought.py` (both codes agree; energy against momentum),
`whirl_of_a_swap.py` (points 5 and 6), `second_crossing_relabeled.py` (point 7), `one_corner.py` (point 8).
Paths to scratch folders are written in; the thread's scripts have to lie in `/home/user/work/theirs`.

9. With a sign put in by hand (a film run backwards twice counts -1), three points of the foam swaps thread, read here at 04:06Z to 04:12Z on December 26:
   - Only walls (or only seams) trade, minus ends like plus ends: no single light electron. The mirror keeps the sign of film and turned-round line together, and one light electron needs it turned. Holds.
   - The same with an extra minus on minus ends: the line turned round twice counts -1 as well, and then no weight is allowed for four levels. Light ends come in twos. Holds on any foam (by hand, and `swap_with_a_sign.py`, part C).
   - Every step trades: the two ways of making a pair at a cut, line first or partner line first, cancel exactly at every wall that lies halfway between its voxels (`swap_with_a_sign.py`, part A). TRUE ONLY IF THE TWO WAYS WEIGH THE SAME, which is put in.
     If they don't, and minus ends carry an extra minus, one light electron alone comes out on Kelvin's foam, at rest, as fast in every direction, odd in the mirror (`two_ways_weigh_differently.py`, 17 s).
     Put in by hand there: the sign, the extra minus, lines of unlike stiffness, the price. It says nothing about where the two spin states come from. Not tried on foam without order.
