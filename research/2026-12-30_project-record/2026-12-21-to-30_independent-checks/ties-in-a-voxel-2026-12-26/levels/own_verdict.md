# Own verdict, written before opening the test note, the scripts, the outputs, the result note (from QUESTION.md only)

Own code: own.py (table), fullham.py/check_c.py (halves and pulls kept), refs.py (bare references), main_b.py, cmake.py, crowd.py, hide.py, one.py, ferm.py, trade.py, vac.py, big.py.

**Table check.** 4 voxels, two electrons, all 10,200 states with halves and pulls kept, against my projected table (312 / 192 / 192 states for A / B / C): the lowest three distinct levels are off by 0.05..0.18 at pulls = 50 ring moves and 8 times less at 400: pure 1/pull error. Table good. (So at 50 the error is 3..8 % of the lowest level; it is comparable with some splittings.)

**Reference.** The ordered reading of Levin and Wen (ring = i T T T, step = +-i T) gives on 4 and 5 voxels, for any port order, level by level (1e-13) the same as "plain lines, and a minus by hand for each trade". So "excluding" = bare lines + minus by hand. Two sharing charges with spin 1/2: like-spin level = E_sym, singlet = E_anti; excluding: the reverse. For positive steps E_sym < E_anti always; for negative steps (triangles frustrate) usually E_anti < E_sym at steps <= 3 K, so there "one state or three" does not read share/exclude at all.

**Fair measure.** "Lowest state is a singlet" alone is not enough: with weak steps (0.3 K) A and B have a singlet lowest WITH and WITHOUT the minus by hand (a contact effect: a wall between two electrons can only go dark when their halves cancel). What decides: does the minus by hand turn the answer over, and does the like-spin level go down (exclude) or up (share) when the minus is put in.

**Answer for the bare pieces (3 to 5 ports a voxel, no other lines):**
- A and B exclude. 4, 5, 6 voxels, positive steps: singlet lowest in 100 % of draws; with the minus by hand the three-fold state takes over from steps ~ K upward (100 % at 3 and 10 K); the like-spin level falls when the minus is put in, in 100 % of draws.
- C does not: positive steps >= 3 K three nearly equal lowest states (split because C has no conserved spin), one with the minus by hand: that is sharing. At steps <= K it is unclear (single lowest state at 0.3 K).
- Negative steps: A and B singlet lowest nearly always without the minus, but at -0.3, -1, (-3) also with it: undecided there. 
- Size of the effect: singlet/like-spin gap in units of the bare reference's gap: A 0.40, 0.33, 0.27 and B 0.46, 0.44, 0.38 on 4, 5, 6 voxels (steps 10 K): it SHRINKS with more ports.

**Trade through one voxel (like spins):** A: -1, 0, +1/5, +2/7, +1/3 for m = 0..4, i.e. (m-1)/(2m+1): only a voxel without other lines excludes; crowded it leans to share. B: mean -1, 0.07, 0.20, 0.5, .. , single port sets anywhere from -1 to +1. C: +0.5 (0.05..1).

**Crowded (lines standing still, 4 voxels):**
- A with an even number of standing lines a voxel: lowest levels EXACTLY those of the piece without them (checked to 1e-6): the standing halves cancel among themselves and step aside. So for A this is no test of crowding at all. With an odd number: singlet still lowest but gap down from 9 % to 2 % of the energy, and the like-spin level then goes UP with the minus (share-like): mixed.
- B: 2, 4, 6 standing lines: coin toss (singlet lowest in 35, 20, 50 % at steps 10 K); 1 and 3 standing lines: 0 and 3 % (it SHARES, clearly). Exclusion is lost as soon as other lines stand there.
- C: two nearly equal lowest states, then a gap: neither one nor three.
So the exclusion on the bare pieces is the m = 0 case, and it gets worse, not better, with more lines. It does not carry over to a vacuum with 35 to 40 % lit (about 5 of 14 lit).

**Halves with a minus.** Every wall makes or removes its two halves together, so every operator is even wall by wall: spectra identical (0 difference on a triangle, all modes kept). It is bookkeeping, not hardware. It stops when one half goes alone AND can pass another one (three ports of a voxel, or a loop); on a triangle with single hops still no difference, since nothing can pass.

**One electron:** two states (exact, spin symmetry for A, B; time reversal for C). For positive steps the steps round a seam agree with the ring move (sign + for every seam and make): lower energy than for negative steps in 100 % of draws. Negative steps fight.

**Energy:** without electrons the ring moves keep 0.165, 0.15, 0.14 (A), 0.165, 0.145, 0.125 (B), 0.16, 0.13, 0.11 (C) of the bare value per seam on 4, 5, 6 voxels.

**Main question in one line:** on small nearly empty pieces makes A and B behave as things that exclude and C as things that share; this shows the sign of the trade through a voxel with no other line, not what happens in a full vacuum; with other lines B loses it and A's standing-line test cannot see it.
