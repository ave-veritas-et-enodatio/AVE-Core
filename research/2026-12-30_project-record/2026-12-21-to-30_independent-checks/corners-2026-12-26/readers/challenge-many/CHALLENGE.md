# Challenge of run/many (Q1), 26 December 2026, 17:04Z to 17:50Z

Own code only (`own.py`), written from the sheet and the note; nothing of run/many was called. Their files were read. Way of working that differs from theirs: raw up/down states of the seams' halves (the tied state is never a basis state),
seam matrix x end matrix x turns of the part, several levels at once (ARPACK, copies counted by lifting) or ALL levels (dense), no gauge map built anywhere.

## Verdict
The main statement stands: with the part, the table is the table with exclusion by hand, 2^V times over, at every A. The list of "four things that must be put in" is wrong in two places and incomplete in one.

## Confirmed
| claim | my number | file |
|---|---|---|
| part = exclusion by hand x 2^V, five states a seam, turning, random strengths, all levels | two corners joined by FOUR seams, N=2: 7,176 levels, worst 1.0e-13; triangle N=2: 3,480 levels, 7.6e-14; two corners, four seams, N=1: 5,000 levels, 6.9e-13 (first run, printed in alg.txt) | alg_full.txt, alg.txt |
| the same, dark/tied only, also with one pair and with double seams (four a corner, rings of 2 and 3), N=2, 3 | 1e-14 to 1.2e-13 | alg_bare1.txt, alg_bare2.txt |
| reading rule = exclusion by hand, no copies, any number of seams a corner (tried up to six) | up to 1.6e-14; about half of all signs differ in the two matrices | reading.txt |
| table E = free ends, pairs of any number, random strengths | N=2 and 4: 20 lowest to 8.5e-14; N=3: 9 lowest different levels to 7e-14 | free20.txt |
| crossings, cancelling halves, r=0.6 K | tetra 1.2143, 1.3658, 1.3153 (N=2,3,4); pyramid 1.1422, 1.2644 (N=2,3); prism 1.0222 (N=2) | cross.txt, cross_pyr3.txt |
| other steps, tetra | r=0.3: 0.9368, 0.9979, 0.9289; r=K: 1.4831, 1.7278 (N=2,3); r=2K: 2.1436, 2.6115 (N=2,3) | cross.txt |
| at most one end a corner | tetra 0.9762, 0.7230; pyramid 0.9554 (N=2); prism 0.8101 (N=2) | cross.txt |
| one pair, p=0.7 K, price 1.8 K, tetra N=2 | 1.4602 | pairs.txt |
| lowest levels at A/K=0 and 0.3, both ties, tetra N=2,3,4 | same to all printed digits | levels.txt |
| F(L), tetra N=2 | m=0: fails by 0.138 K; m=0.5: passes by 0.427 K | fl.txt |
| random strengths at 0.3, tetra | alike lowest in 8 of 8 (N=2, by 1.65 to 1.95 K) and 8 of 8 (N=3, 1.78 to 2.25 K); half-turned ties: 0.9974 to 0.9982 in 3 draws | draws.txt, alike.txt |
| half-turned ties: half of c gone at 1.6 (N=2) | c = 0.426 at 1.5, 0.368 at 1.62: half at 1.61 | alike.txt |
| the same for N=3 and 4: the level they followed is the lowest | N=3: c 0.528, 0.352 at 1.5, 2: half at 1.93; N=4: c 0.673, 0.490 at 1, 1.5; energies equal to 1e-6. At A/K=0.3, N=4, their tieT run sat on a level 2e-5 K above the lowest (-8.925115, lowest -8.925133), without weight | tlow3.txt, tlow4.txt, levels.txt |
| without the corner's own minus it fails | -6.4, -7.0, -7.6 K for N=2,3,4 against -7.6, -7.0, -6.4 | hand.txt |

## Wrong or incomplete
1. **"The part's own four axes at 109.47 degrees" is not a must.** All that is needed is that T_a^+ T_b has no trace for each pair of seams. Half turns about three axes at right angles for three seams and NO turn on the fourth do it as exactly
   (all levels, 1e-14 to 2e-13, also with turning and with a pair). 109.47 degrees follows only if all four turns are to be equally large. So Kelvin's 90 and 120 degrees are no obstacle either.
2. **A fifth thing is needed: the ring moves must look at the corner's count, too.** A ring move leaves the count as it is, so "forward when the count becomes odd" does not say what it does. Turned always the same way it breaks the rule even with
   at most one end a corner: tetra N=2 random strengths -5.27 or -5.40 (either sign of the rings) against -6.55 K; another draw, other order at the start: -4.77 against -6.38. WORK.md section 7 "literal: right with at most one end on a corner" holds for steps only. (ringlit.txt, alg_bare2.txt)
3. **"A footprint whose sign turns with its direction" is needed only where rings with an odd number of corners exist.** Kelvin's net has two colours of corners (kelvin.txt: 0 of 192 seams join like colours). There X alike from both sides gives
   the same levels exactly (1.7e-14, 1.9e-14 on nets with rings of 2 and 4). With pairs the sign has to go somewhere: X alike and the pairs as they stand is off by 0.55 K, with a sign on the pair by colour it is exact (7.8e-14). On foams without order it is needed.
4. **"The sign is never lost" is shown for two ends with spins ALIKE only.** There I find it for all 48 starts, not just their one: least X/D at beta K=1: +0.46, +0.38, +0.25, +0.08 at A/K = 0.3, 1, 2, 5 (cancelling halves). Over all starts and spins it turns:
   A/K=0.3: +0.25, +0.35, +0.23, -0.09 at beta K=1, 2, 4, 8; A/K=1: +0.01, -0.26, -0.80, -0.99; A/K=2: -0.44 and lower. That is no failure of the part (exclusion by hand does the same): opposite spins win from the firm corners.
5. **Half-turned ties: there is a sharper statement than "I saw no crossing".** On the even tetrahedron two ends with the extra minus have exactly THREE lowest states at every A/K from 0 to 30, and one without it. So a test that counts lowest states never ends for two ends, though the ends' halves are
   strangers there (tcross_S2.txt, tcross_E2.txt). With strengths that differ the three split. Not run for three and four.
6. Their figures for "literal" (-5.658, -5.654, -5.913) hold for one way of turning the rings. Others give -5.372, -5.355, -5.534, or -6.872, -6.237, -6.328 (rings by the count). All fail; the numbers mean little. (literal.txt)

## Open in theirs, worked here a little: the part's own half unit counted in L_v
Ring of four corners, N=2, r=0.6 K, cancelling halves (partspin_square_C.txt; half-turned: partspin_square.txt). "Idle": exclusion by hand plus a half unit on every corner that is counted but turned by nobody.
The part no longer gives exclusion exactly: lowest level -2.727/-1.663/-0.736/-0.529 K against idle -2.741/-1.790/-1.126/-0.990 at A/K = 0.1/0.3/1/3. With the extra minus S^2 of the ends (2 = alike) is 1.997/1.948/1.663/1.623 (idle and sharing: 1.988/1.940/1.709/1.640).
So at A/K=0.3 the rule survives, off by 0.13 K; "no limit in A/K" holds only if the part's half unit is NOT counted, which is how the sheet reads. One small ring, not a foam; the same on the tetrahedron did not finish in 15 minutes.

## Not checked
Prism N=3, 4; pyramid N=4; r=K and 2K with N=4; fading on the pyramid and prism with half-turned ties; pairs with N=3, 4; F(L) on pyramid and prism; their queue and the other workers' queues.

## Slips of mine
One of my own runs (dense, 12,288 states) took 7.2 GB, over the 4 GB limit, and was stopped by the system; nothing else was. ARPACK dropped copies at first (table E, N=3, A=0: 2 of 6 shown); copies are only claimed where they were counted by lifting.
