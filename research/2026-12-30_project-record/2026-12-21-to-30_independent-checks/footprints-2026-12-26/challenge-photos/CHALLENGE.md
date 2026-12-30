# Challenge of the check of section 9PM (photos), 26 December 2026
Scripts: own/ (mine), rerun/ch_*.py (the author's functions, my questions). Outputs beside this file. Energies in steps a voxel.
"Star" = full count of one voxel, the sum used in the note. "Pre-named sums" = second order, and all rounds (test note section 4, points 1 and 2).

## Decisive numbers
1. Lead of the rings on Kelvin's foam by the three sums (star / all rounds / second order), ch_kinds_alike.txt, ch_kinds_area.txt.
   - alike: 4.5 kinds -2.48/+2.91/+19.22; 6: -2.37/+2.38/+14.85; 8: -2.05/+2.00/+11.22; 14: -0.51/+2.09/+6.67; 18: +0.77/+2.77/+5.94; 22.5: +2.30/+3.86/+6.09; 24: +2.83/+4.27/+6.28.
   - by area: 6: -2.11/+2.58/+16.53; 8: -1.73/+2.34/+12.62; 14: -0.09/+2.73/+7.88; 24: +3.43/+5.15/+7.45.
   - Level point: 15.6 and 14.3 by the star only. NEITHER pre-named sum has one from 4.5 kinds up. All three agree in sign from 18 kinds up.
2. Foams without order (ch_foams.txt; foams 1 and 2 from the checker's output). Walls alike, level at 18.3, 18.3, 18.7, 17.6, 19.5; lead with 24 kinds 1.83, 1.84, 1.67, 2.08, 1.36.
   By area, level at 12.0, 11.8, 13.8 (foams 0, 3, 4); lead 4.91, 4.21, 5.04, 4.85, 3.90. Another draw of 60 walls moves the level by 0.1.
   The checker left the by-area half out. The living document itself says No to "contacts that are all alike, in a foam that rearranges" (line 1411, section 9PA), and section 9UB says that contacts all alike would not do.
   On Kelvin's foam this function gives 3.03 and 3.99 where the note has 2.83 and 3.43, so it flatters the rings by 0.2 and 0.6. The error measure on such foams is taken over from Kelvin's; nobody worked it there.
3. More inertia: level at 4.45 kinds at 5 times, 9.7 at 2 times (ch_kinds_in5.txt, ch_kinds_in2.txt). Six lepton kinds at 5 times: lead 0.39, sums differ by 0.24.
4. Pace of the table's electron, own/pace.py. The checker gave only the term in momentum (0.009 to 0.035, confirmed). There is a larger one in the weight: 0.5026 times m c d/hbar with steps as strong as pairs.
   Ahead of light by 4.6e-17 at 3.5e-29 m and 1.3e-19 at 1e-31 m, where 2.5e-20 is allowed at 2.3 PeV. So THIS table asks for under 1.9e-32 m, not 1e-31 (section 9UB: 1.4 or 2.4e-32 in good order at strength 1). Joules are then some 1,800 times larger.
5. Lines of turned rings, own/strings.py, 128 voxels, pair of lines along a cube edge, single-wall relaxing finds nothing lower: 10.5 steps for each d of way (2.8 a turned ring, not 1.6).
   G mu/c^4 = 4.8e-13 at 3.5e-29 m, 5.9e-8 at 1e-31, 1.6e-6 at 1.9e-32. The pulsar limit of 1e-10 is for loops that lose energy to gravity's waves only; if they decay otherwise it is some 1e-7 (arXiv 2404.02705, through a page reader).
   Walls near the line are held open here, so the figure is an upper estimate.
6. Step and pair leave different (orthogonal) states, own/other_foot.py. A vacuum full of rings still exists: a wall can be open for both, by cos and sin of one angle. So "no ring move could undo both" is wrong.
   But 24 kinds then lose by 14 to 31 steps (45 degrees: 21 alike, 23 by area), against 2.8 before (2.0) for the plain state with one footprint. So that both leave the same state is a condition of its own.
7. Loose phases of color on 18 quark kinds (same script), as random angles: with a mean cosine of 0.85 to 0.9 round a seam they lose 0.7 to 1.2 steps at the same price. The light price falls by 0.4 to 0.7, which gives a good part back (the lead goes up some 2 for each step of price). Size of a step, not of ten.
8. Plain extra cost for each lit wall, on both sides of the balance (ch_lit.txt): the lead is used up at +47 in 100 (alike) and +75 (by area), not under 25. If only the inertia part rises, it takes 3.2 times the cost (saved row, level at 0.31).
9. Sign of the drive on one seam, own/sign.py: ends that exclude 0.0303 at price 14, ends that share freely 0.0310, same sign. Exclusion is not needed for it.
10. Like with like: round trips bring 33.01 - 22.81 = 10.20 more than in the dark vacuum; halves less what is given back cost 12.25 - 4.89 = 7.36. Ratio 1.4 (by area 10.50 / 7.07 = 1.5). The checker's "12 in 100" is the lead over the whole dark level and is not comparable with "five times".
11. The corner (fp_corner.txt): "1 to 4 in 100 too high" holds at a hop of 0.03 and 0.10 of a shut wall. The script itself says "on the foam .27". There the piece has gone dark and the ring sum misses by 16 and 18 in 100.
12. Limit read at its own light price: alike 0.61 behind, by area 0.43 ahead. Agrees with the checker.

## Judged by reading
- F7: the note says that only the difference counts and that nobody starts from the dark state. Yet "what pays" repeats what section 9PL had corrected at 10:22Z (R4, R5: nobody has to pay).
- F8, PH-C1: the note calls the fit "no support" and says that the W's unit comes from elsewhere. "Nothing set anew" is fair for the count alone.
- F10: no word on strings in the sky in 9PM; 9CM has them for the strands.
- PH-C2: to block a kind's round trips takes about one particle a voxel, 2e85 in a cubic meter. A neutron star has some 1e45. Nothing to see.
- PH-C3: left-handed neutrinos are seen and count half, so the least is 22.5 and not 21.

## Not checked
The full count behind the star (its code was read, not rewritten), Q2125/Q2126, R1 to R21, a sampling of a whole vacuum, the error of the sums on foams without order, the temperature at which this vacuum would melt.
