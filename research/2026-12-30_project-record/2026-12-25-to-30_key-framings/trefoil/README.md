# Grant's trefoil at a corner, and the flip rule in print: simple points worked again

December 27, 04:12 to 04:22 Pacific. Kept by the thread "Document the key vacuum framings". Paper only, no engine, nothing stepped in time.

What it's about: test 5 of the plan (the (2,3) in phase space) and the comparison of Grant's flip rule with published rules. The result is the spin thread's (section 9MD on the branch), the check is the independent check's (04:05, sixteen points, in `/mnt/project-files/independent-audit/rule-in-print-2026-12-27/`). These two scripts share no code with either.

`trefoil_numbers.py` (2 seconds, output beside it)
- Three turns all forward, A B A = B A B: 12 of 12 ways to pick two ports in order (T2).
- As an electron can go, forward, back, forward: A B A is minus one turn about B, 12 of 12, and never the same as B A B (T2).
- Two halves of a turn are three thirds, for any two axes, to 7e-16 (T3).
- Two dials, half unit along the axis: 2 and 3 rounds in one go, 2 and 2 with a stop.
- Off the axis, 300 directions each. In one go 2 and 3 up to 44 degrees, not always at 46. With a stop all are 2 and 2 at 15.7 degrees, 276 of 300 at 15.9, 124 of 300 at 20 (140 are 1 and 2, 36 are 2 and 3). The spin thread has 114, 141 and 38 at 20, the check 107, 144 and 49, each with its own directions (T4).
- Half a unit at the corner beside seams that are lit or dark: its direction times "are these two seams lit alike" is changed by no crossing, and the three of them are a half unit of their own (T5).

`leftover_count.py` (1 second)
- Two small nets, counted one by one: the flip rule's own switches have exactly as many states as electrons that exclude, times the signs of all rings (1,024 and 32,768). A half unit at each corner doubles that at every corner.

Not worked here: that two electrons that trade places run along the trefoil once (T16; 393 of 393 by the spin thread, 358 of 358 by the check).

Put in: ports at 109.47 degrees, a third of a turn at each crossing, half a unit at each corner. Planck's constant is an input, as everywhere.

Energy: a sign takes nothing in, stores nothing and gives nothing out.

Where it went: framings 78, 87 and 89, the datasheet's row "Pattern", test 5, the rules tracker, the first tab, and one more correction (158) in "Numbers rechecked". The older recount in `../evening-walk/` had tried one direction only for "2 and 2 with a stop".
