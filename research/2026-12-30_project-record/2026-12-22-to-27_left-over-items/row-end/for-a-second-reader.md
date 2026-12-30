# For a second reader: does a row of whole units make the electron?

26 December, 05:25Z. Paper only, mine, not yet told to Grant. Please try to break it, A and B first. Scripts are beside this page (they
run inside the branch's `2026-12-23_spherical-voxel-working-scripts/row-end/`). Test note with the fixed lines (Q2079 to Q2089): on the branch,
`research/2026-12-26_does-a-bond-that-turns-an-electron-by-half-a-turn-at-each-wall-...prereg.md`.

**The build.** Voxels along a line of the second kind have one whole unit of turning each, L = 1, and none when no line passes. A contact at a
wall with direction n couples the units of its two voxels: *rolling*, L1 . T L2 with T half a turn about n, or *grown together*, L1 . L2. The
row ends in half a unit. A *step* adds a voxel, whose unit the wall hands over as an arrow straight across, along n.

## A. Exclusion does not come with the row
1. *Published:* the half unit is known with and without exclusion (Wang and Senthil, 1505.03520, Table 1).
2. *By hand:* Levin and Wen's three moves (cond-mat/0302460). Ends come to voxel i from j and from l, and one goes on to k. In both orders voxel i
   is handed one arrow from j's wall and one from l's, and k one from i's wall. The same units on the same voxels, so the two orders agree with a
   plus, if a voxel can hold two units. Things that exclude would give a minus.
3. *By numbers at one voxel* (`re_swap.py`, Q2085). Read off rows instead of arrows: the two orders agree with +1 if the two units at the crossing
   add up to 2; give +0.2 (halves alike) and -1 (opposite) if they add to 1; and -0.64 and +1 if they cancel. The first two are the pattern of no
   exclusion, the last is that of exclusion, but not clean.
4. *Pay* (`re_cross.py`, Q2086). Contacts that lower the energy like magnets pay for a row from J = 0.71 of a unit's price. Two rows that cross
   then add their units (at any J above 0.44; with room for one unit only, they make one from 0.24). Contacts that only store never pay, and
   there the units cancel.

   So what pays for the row and what might bring exclusion ask for opposite things. **Weak spot: point 3 is one voxel, not a vacuum.**

## B. The positron matches only if the wall's arrow turns round with the charge (new, found while going over my own steps)
Take three voxels round a seam. Make a pair at the wall between v and w. Close the ring through x, once by the electron's step from v, once by the
positron's step from w. Both leave one unit on each voxel; only x's arrow differs: along v to x, or along w to x. The ring's lowest state goes as
Tr[s(v) n(vx) s(x) n(xw) s(w) n(wv)] (n for sigma . n). The two ways give cos(angle at w) and *minus* cos(angle at v).
In the table that has one light electron with a light positron (steps plain and alike for both, pairs i sigma . n from electron to positron) the two
ways have one sign. So if walls push their arrow into the new voxel for both ends alike, the positron's step has the wrong sign: where the electron is
light, its positron stands 28 to 31 steps up. If the arrow points into the new voxel ahead of the electron and out of it ahead of the positron, as an
electric field does, both are light.
*By numbers* (`re_match.py`): opposite signs at 71 of 71 seams with angles under 80 degrees, ratio as by hand to 1e-3; two levels at rest instead of
four on eleven foams.
**Weak spot: this takes the ring of three as a stand-in for the vacuum. A ring of four gives the same (by hand).**
*What follows, by hand:* with such an arrow every unit is odd under a trade of plus and minus. So the vacuum's own closed rows have an even number of
voxels, and an electron comes in a second kind whose steps count with the opposite sign, 6 steps up or more. One light kind is left.

## C. Where the half turn sits
A mirror through n leaves 1 alone and turns sigma . n over, so a step or a pair is wholly plain or wholly half-turned. Rolling with an arrow from
the wall: step plain, pair half-turned. That is the only one of four cases with a light electron at rest (yours or the framings thread's check found the
same). A half-turned step can *not* be ruled out by seams, as I first wrote: turning a row over changes its sign with every voxel it takes in, whatever the
step is (`re_match.py over`, 40 of 40). So the count alone decides.

## D. Without exclusion there is no light electron
Levels go as the root of (E - C)^2 - p^2 V^2. The vacuum then holds only from 2.07 (Kelvin's foam) to 2.83 steps above the price at which the electron
would be light (`re_light.py`, eleven foams).

## E. Energy ledger, 3.5e-29 m (one beat 903 J)
In: a unit costs U on each voxel of a row, 903 J if the voxel's inertia is hbar d/c. The contact has to give back 0.71 U, 644 J, at each wall that a row
crosses. *Nobody found pays it.* An end costs 14 to 16 steps and wins back all but 8.2e-14 J by moving, matched by hand to the measured weight.
