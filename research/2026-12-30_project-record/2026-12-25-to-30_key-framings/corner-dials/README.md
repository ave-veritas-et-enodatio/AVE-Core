# Two dials on one shaft: the corner's half unit, worked again

For the spin thread's result told on December 26 at 21:45 Pacific (pictures and blind question: ../../flip-rule-in-print/), framing 78 of the framings doc.

- `dials_check.py` works the angles, the braid rule and the rounds of the two dials again, and turns pairs into joules at the widest voxel. `dials_check2.py` tries every start of the half unit. Both run in seconds with `python3 -I` and need no extra library. The second reads the first, so keep them side by side.
- The two `_out.txt` files are what they printed.

What held

- Seams at a corner stand 109.47 degrees apart. A third of a turn at each click obeys the braid rule aba = bab for all 12 pairs of seams, and that is the angle it asks for.
- Straight through in one go, the half unit runs 2 rounds against the seams and 3 between the axes, a (2,3), from every start tried.
- Click by click it runs 2 and 2 if the half unit starts along the axis of the half turn. From the other two axes it's 2 and 2 in half of the cases and 0 and 0 in the other half. The result as told says 2 and 2.
- The next best rule costs 285 to 375 J more at each corner and for each kind of particle (0.161 to 0.212 pairs, a pair on a seam being 1,769 J).

Energy ledger. In: 0. Stored: a sign costs nothing. Out: 0. The 285 to 375 J compare two vacua, and nobody pays them.
