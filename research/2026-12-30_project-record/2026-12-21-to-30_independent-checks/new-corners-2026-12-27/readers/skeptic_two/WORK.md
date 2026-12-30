# Skeptic two: arguments by hand (N1, N5, N9, N10, N12, N13, N14, short 1, 3, 7, fairness)
Start Sun Dec 27 06:30:55 UTC 2026. Read so far: CHECK.md, author_result.md, QUESTION.md, FLIP_RULE_SETTING.md. Nothing in mine/ or run/ yet.

## Guess first (before opening any program or reader)
- N1: seats: U in 16 places, each belongs to seams s and to -s. Flip all seams, bodies alone = exact symmetry P. Guess: stands. "Body against its seams kept for good" = should be a conserved coset (body wound by a fixed right-turn): guess stands, but only as long as the cost knows the angle; to check whether the cost then changes (a corner that comes in wound: cost no longer x*sum(s)/4!).
- N5: P=product of all seam flips = product of ring signs over a cover by rings. Low T: P unbroken, rings have a value (perimeter law), large T: s ordered. No symmetry reason forbids an in-between phase, but energies: effective model -K*(hexagons) - J*(pairs at a corner), J=T^2/(32D). Crossing 6J=e -> T=sqrt(16/3 e D)=2.31 sqrt(eD). My quick sums by hand: instability of the ring phase to P-breaking alone only at J=e/2, crossing at e/6, so ONE step, a jump. Overlap O<1 pushes T UP by 1/sqrt(O), about 1.2 to 1.5; next order pushes down by a few in 100.
- "nine in ten still right": two-level sum gives 0.92 right just beyond, 0.97 just before (price 3). Guess stands, but "all seams are dark" is too strong (flicker lights many).
- string: tension about 8J = 4/3 e a corner: 0.05 pair at price 3. Weak; and a string can break. 
- N9: guess the formula stands; for the author's claim (sorts) it does not have to settle. 
- N13: guess half right.

## Sun Dec 27 06:33:52 UTC 2026 read now: mine/*.md, *.py, run/*/WORK.md
By hand, first catches:
- N9 "three new rings of a new corner": corners V, seams 2V, rings V+1. A swap (seam -> three-sided wall) brings 1 corner, 2 seams, ONE ring; a voxel opened at a corner 3 corners, 6 seams, 3 rings. So one new ring per new corner, not three. (three only for a corner tied by four new seams to a net that hangs together without it).
- N9: "What takes the energy" leaves out that the author names light beside the loose ends.
- N5: 0.3 is the net of four ports (six-rings only). A foam has walls of 4, 5, 6: ring energy larger -> T larger. To work out: Kelvin, Weaire-Phelan.
- N5: overlap: the thing that counts is A_o = <right, two seams turned| x s_f 1/(H-E) x s_e |right>, not 1/D. To work out on a star.
Plan: ff.py (free ends in a background of ring signs: diamond, Kelvin, Weaire-Phelan), star.py (one corner, four neighbours, all ends, ties).

## Sun Dec 27 06:38:26 UTC 2026 results so far
- SLIP: a stray "cat" with no input hung my shell call; stopped by its task id (mine, b7h8spn4n), nothing else touched.
- ff.py: diamond ring energy a corner (random minus best) 0.0348 (x=3), 0.00157 (x=6), author's sign (eta=-1): list's 0.035/0.0016 confirmed. Kelvin's foam (walls of 4 and 6, straight seams): 0.0759, 0.01045: 2.2 and 6.7 times more.
- star2.py: D=0.4151/0.0779 confirmed. Ties turn two seams with A_o*D = 0.714 (x=3), 0.905 (x=6). So T = 2.73 sqrt(e D) at x=3, 2.43 at x=6, not 2.31.
- k5ff.py: five corners all right -6.70355 (author -6.704) with eta=-1, real steps: the author's sign.

## Sun Dec 27 06:43:22 UTC 2026
- wpring.py: Weaire-Phelan foam (46 corners, walls of 5 and 6, straight seams): ring energy 0.0594 (x=3), 0.0048 (x=6) a corner, best of 5 searches.
- conf.py: one corner, ties to all powers. Crossing at x=3: four ports 0.35, Kelvin 0.57 (formula 2.31 sqrt: 0.28, 0.41). So "885 J lies above it" holds for the net of four ports, NOT shown for a foam: there it lies about AT it.
- Broke my own rule of one program at a time for some 1 minute (wpring beside conf); conf2.py runs its two prices one after the other.

## Sun Dec 27 06:47:30 UTC 2026 closing
- conf2.py (both sides to all powers, one corner; reuses my star2.py only): crossing T at price 3: four ports 0.34, Weaire-Phelan 0.47, Kelvin 0.54; price 6: 0.027, 0.049, 0.075. Wrong share just beyond at price 3: 0.09, 0.14, 0.16. Test on closed pieces against the readers' runs: box x=6 0.60 (theirs .35/.60), box x=3 1.45 (.96/1.29), five corners x=6 0.18 (.15): 1.0 to 1.7 too high.
- squares.py: Kelvin: every seam lies in exactly one four-sided wall; those hold 66 % of the ring energy at x=3, 90 % at x=6. A vacuum with only the four-walls definite keeps "flip all" unbroken: at x=6 it wins between T about 0.037 and 0.086 (by hand) -> TWO steps; at x=3 the two fall together (marginal). Diamond: one step (between-state needs J=e/2, or 0.59e for symmetry first; crossing at J=e/6).
- one turned seam on the net of four ports costs 0.248 (x=3), 0.0096 (x=6) against a corner 0.415, 0.078.
- seat.py: other seats = two of the four ties reversed; for any seat the tie strength (mean cos^2 = 1/4) is the same.
- Lowest electron + positron: 0 on four ports and Kelvin at x=3, but 1.66 in Weaire-Phelan (best ring signs not uniform); 6.0 and 6.7 at x=6.
- N10: refuter's beats use a unit of 295 J (x=3) and 147.5 J (x=6) in place of 1769 J: found by redoing his formula: 70-140 -> 12-23 beats, about 4000 -> 320-400. The slip came from reader hand (settle.py "unit = pair/(2x)").
- N9: M=T^2/(32 D): T = 0.7 to 1.1e-10 J (W 0.25 to 2 pairs), 400 to 700 MeV; square law 0.4 to 1.2e-23 J. Order as in the list.
- Guess against outcome: one step right for four ports only; overlap raises T as guessed (by 1.2); 'three rings' wrong as caught by hand; N13 clashes with N1.
- Reused: readers' run numbers for the test only. All programs ended.
