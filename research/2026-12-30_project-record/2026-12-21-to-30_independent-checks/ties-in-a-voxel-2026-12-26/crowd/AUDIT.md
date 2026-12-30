# Audit of section 4 (the crowd), the price and the conclusions of note 9CV

Order kept: QUESTION.md -> own code and own verdict (own_verdict.md) -> test note, scripts, outputs -> result note -> living document 9CV.
Everything below was computed with my own code unless it says "read". Nothing of the saved scripts was run (that is the second reader's part).

## What I ran (all files in this folder)
- lev.py, t1.py, t2.py: one voxel exactly. Steps carry the spin along, so a trade is a product of three overlap matrices. A: m = 0..4. B: all 1,092 / 60,060 port choices for m = 0, 1 (a and c not counted twice), 60,000 random ones for m = 2, 3. t7.py: C, m = 0..3.
- t6.py, t8.py: the same trade for EVERY way in which a, b, c can be lit or dark at the start, averaged over walls lit at random.
- o4.c, o4b.c, o4s.c: make A's loop state on Kelvin's foam (54 to 3,456 voxels, periodic), sampled exactly: its norm is an integral over one unit 4-vector a voxel of the product over walls of (1 + z n.n'). z is the weight of a lit wall. Checked against the exact corner of four voxels (chk.py: 0.11435 against 0.11446).
- small.py: ring energy left on 4, 5, 6 voxels. firm.py: the corner with ties of finite firmness.
- t5.py: do the "other pulls" have a lowest level that cancels at all?
- t9.py: two like electrons, each with a far partner of its own, exact.
- tab2d.py, ed.c: a flat toy (3 x 3 voxels with 6 walls, closed on itself, 27 walls, 18 seams), make B, two electrons, 18.9 million states.

## What came out
1. A, wall b lit, a and c dark: trade = (m-1)/(2m+1): -1, 0, 1/5, 2/7, 1/3. The row (A) of the note is right. State by state it is -1 or +1, never between.
2. B: -0.107 (size 0.588) at one other line, +0.115 at two, +0.220 at three. The row (B) is right. A single choice of walls gives nearly always exactly -1 or +1 (or no move at all, 18 in 100 at one other line), since B's level is a single state; only the mix changes. The size-weighted mean is the right one for an energy or an amplitude; the plain mean would be -0.07.
3. Opposite spins give exactly minus the like-spin value.
4. SUM RULE: from S^2 = 0, mean swap over all pairs of k halves = 1/2 - 3/(2(k-1)). Right. It is a statement on the swap of two halves in a cancelled voxel. For A that is the trade. For B the trade is a product of overlaps and does not obey it: -0.107 where the rule says 0.
5. THE TABLE LOOKS AT ONE KIND OF START ONLY: wall b lit, a and c dark. At "no other line" this means that the two electrons are the two ends of ONE line. With b dark and the first electron on a line of its own through a or c, an otherwise empty voxel gives +0.8 (A) and +0.4 (B); the note's own ht_three.py finds the +0.8. Counting all starts, walls lit at random:

| lit walls in 100 | 4 | 10 | 20 | 27 | 35 | 38 |
|---|---|---|---|---|---|---|
| A, b lit only (the note's reading) | -0.91 | -0.57 | -0.12 | +0.04 | +0.14 | +0.17 |
| A, all starts | +0.42 | +0.42 | +0.42 | +0.43 | +0.43 | +0.44 |
| B, b lit only | -0.95 | -0.74 | -0.34 | -0.15 | -0.02 | +0.02 |
| B, all starts | +0.19 | +0.19 | +0.21 | +0.22 | +0.24 | +0.25 |
(B by draws, up to six other lit walls, so its last columns are rough to 0.03.)
   There is no crossing from "apart" to "shared" as the crowd grows. The crossing in the note's picture is a property of the kind of start chosen.
6. WHOLE VACUUM of loops, make A: with equal weights 38 in 100 walls are lit. The mean swap over pairs of lit walls is +0.094 at 27 in 100 (walls lit independently: +0.073) and +0.206 at 38 (+0.200); -0.10 against -0.19 at 16. So lighting the walls independently is a fair estimate from 27 in 100 on, but not below.
7. WHERE ENDS RUN FREE: in this family of states the 4-vectors line up from z = 0.34 or so, which is 3 to 5 in 100 lit walls, smoothly, not in a jump. At that point the b-lit trade is still about -0.9, and the pair mean of the loop state about -0.6. The 27 in 100 comes from a table with a cost for each lit wall and bare ring moves, without halves. It is not shown to be the number here. (Mine is a family of trial states, not the lowest state of a given table.)
8. Which share would ring moves alone choose? Best trial state: 44 in 100, flat between 38 and 50. Small pieces, exact: 39 (4 voxels), 39/38 (5, A/B), 39/35 (6, A/B).
9. LONG TRADE.
   - Three long legs that meet at a voxel without other lines: -1 for any length (one line, two ends).
   - A: two like electrons with a far partner each: the overlap of the two ways is +1 of their size, exactly, by group integral for any net and by t9.py on four starts (two of them have no such state). At m = 1, where the table says 0. The table's 0 is the even mix of +1 (own partners) and -1 (two ends of one line). So like spins have a state with a plus in a free vacuum of make A, and Pauli's rule fails there. That supports the note's conclusion by another road.
   - A has the hidden two-valued label at every voxel as an exact symmetry. Whether its real lowest vacuum lets ends run free is open (it is a cut-down kin of the strong force's lattice theory, which holds its ends together).
   - B: a state written as a net of ordinary parts with nothing attached to its ends gives plus as well (argument, not computed on a large net). Whether B's own ring moves, whose signs differ from place to place, choose such a vacuum is open. The flat toy is in the last section.
10. PRICE. Kept ring energy: 0.1654 (4 voxels), 0.1494/0.1447 (5), 0.1366/0.1249 (6): the note's numbers. A in a true crowd (loop state): at least 0.085. The note's 0.165 for "six more lines, make A" is exactly the value without them, in every draw: the extra halves are tied to nothing outside, so they cancel among themselves and drop out. It is no test of a crowd.
   Firmness on the corner (J against one ring move g): the energies are level near J = 1.5 g (that is the note's kind of estimate), but the voxels then still hold 35 in 100 of their turning; below 5 in 100 only from J = 4 g on. "Lowest level only", which the whole note assumes, wants some 2.5 to 3 times more than the quoted firmness.
   All multiples of 903 J (32-35, 20-22, 14-15) scale with the ring current of 92,000 to 99,000 J a voxel, which its author has withdrawn. With the lower one the saved output has 14-22, 9-14, and for C 6-10. The line Q1861 says "10 to 45 for all three makes": it fails for C, and at the edge for B. The note gives A and B only and keeps "holds". The spread in joules of Q1862 (ht_price.py uses 17.7 x 452 J for a ring move) hangs on it too.
11. OTHER PULLS. With distance^-8, ^-16, ^4, ^16 the lowest level of an even number of halves often does not cancel: of the sets of eight 43, 41, 3 and 25 in 100 (of six 19, 26, 12, 30). There the voxel keeps a whole unit of turning. Those rows are not voxels "whose halves cancel". It also explains a "trade" of +1.09, which an overlap divided by its size can not be. For make B itself it happens for about 1 in 200 sets of ten halves, for none up to eight.
12. C: +1.00, +1.03, +1.00, +1.00 in the note's reading, own code. A single choice of ports reaches 1.38 at one other line, so the reading is not an overlap over its size. (The overlap over its size, averaged over all four spin states, is 0.5.)

## Faults: see the list returned with this file.

## Verified directly / inferred only
Directly: 1 to 6, 8, 10, 11, 12, the +1 of 9 for A on a small net. Inferred: that the loop family shows where ends run free in the true vacuum; that B's long trade is a plus; crowd firmness.
Not checked: Q1863, Q1864, Q1866 by own runs (their outputs were read), section 3 (pairs), sections 5 and 8 beyond ht_pulls, WebSearch of the sources.

## Housekeeping
Early on I stopped one of my own runs with "pkill -f 'python3 t2.py'". That pattern would also have hit another worker's script of the same name. I do not know that there was one. After that I stopped processes by number only.

## Added after the outputs and the result note were read
13. Q1866 HAS A MISSING HALF. The fixed line covers make A too (10 draws, two more lit walls at each voxel). The saved table (out/table.txt, count_4A_2_0.json) says: make A keeps the rule in 10 of 10. The result note and the living document give only the three rows of make B (7, 8, 4 of 20) and call Q1866 "misses". So the one number that speaks for make A is left out. It does not save A: the other halves there are tied to nothing outside, so they are free to cancel among themselves, which is the -1 case. But the reader is not told.
    In the same files make B comes out the other way round (like spins lowest as it is, opposite with the extra minus) in 12, 11 and 16 of 20 draws. That is stronger against B than the note says.
14. The flat toy, make B, two electrons, steps as strong as ring moves (ed.c, ed2.c): like spins -4.53743, opposite spins -4.67897. Opposite spins lie lower by 0.14 of a ring move. For bare lines the gap is 2.55, like spins lower (-28.54983 against -26.00000), and 2.55 the other way with a minus by hand. So B on nine voxels gives neither rule cleanly. The piece is far too small for a trade "far apart". It does NOT confirm the plus I expect for B by argument, and it does not refute it.
    The flat voxel's ports were stretched by 15 in 100 along one axis so that its lowest level is a single state.

## What the reader may conclude
- "Halves that cancel in a voxel do not by themselves make free electrons exclude": for make A I find the same, by an exact example. For B it is likely, not shown.
- "The trade goes from apart to shared as the crowd grows, and crosses just where electrons begin to run free": no. It is one kind of start out of several, and the 27 in 100 is from another table.
