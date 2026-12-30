# AUDIT: the vacuum of footprints sampled at rest (scope "sampled"; Q2127 to Q2131, sections 1, 4 to 7, 9 of the result note, section 9PM of the living document)

Order kept: QUESTION.md only, own code and own verdict (own_verdict.md, frozen copy own_verdict_frozen_1106.md, 11:06), then test note and scripts, then result note, then section 9PM.

## 0. One breach to report
At 10:39 a shell command of mine ran in the folder the shell starts in and not in WORK. It made one EMPTY file:
/home/user/audit23/run/tree/research/2026-12-23_spherical-voxel-working-scripts/footprints/out/d24_05 (0 bytes).
Nothing else was touched there. I have not removed it, since the rules forbid deleting there. It is not an output of the saved scripts. (out/ of WORK has a file of the same name, which is mine and full.)

## 1. What I ran (all in WORK/own, outputs in WORK/out, walls' configurations in WORK/dump)
- dq.c: own determinant sampler. In every slice each wall is X=+1 or -1; the ends feel exp(-dt h[X]) worked out exactly; weight |det|^N times the walls' own weight. Changes are tried with a cheap estimate and then accepted with the exact determinant. Error of the running table against a fresh one: under 1e-11.
- Net: Kelvin's foam, 16 voxels, 112 walls, 192 seams. Half the kinds get a quarter turn of phase across each side of the box and half the opposite one; the weight is then |det|^N, never below nought. With that phase the X=1 sum on 16 voxels misses the endless net by 0.009 a kind. Check: with a half turn instead the raw energy goes from -22.95 to -31.02; after my correction they give -22.74 and -23.09. So a correction of 7.93 is right to 0.35; mine for the runs that count is only 0.21. (In own_verdict.md I wrote 'within 0.1'; that was with X=0.97 in the correction and is too good.)
- Two tables. SIMPLE: a lit wall costs 1.5 A, only the tied state. FULL: whole turning A L(L+1), whole units only.
- Checks against full diagonalization (ed.py): two voxels, one kind, 1/T=1: energy a voxel 0.4572(54) sampled, 0.4573 exact; -0.3294(16) against -0.3282 at strength 2; lit 0.265(7) against 0.264. Second-order code on a seam: walls -0.0026(2) against -0.0025, end with wall -0.0104 against -0.0112 (7 in 100 short).
- e2.c: second order of the turning that the simple table leaves out, measured in the sampled vacuum. bstar.py: one voxel with 14 walls in a steady push, exact.
- mass.c: what an extra end at rest costs in the sampled vacuum.

## 2. What could not be done
**The full table could not be sampled.** The walls' own weight changes sign. Mean sign: 0.019(5) for TWO voxels with one wall at 1/T=1; for 16 voxels at N=24 it is 0.12(5) at 1/T=0.1 and -0.01(5) at 1/T=0.2. Needed is 1/T of 2. By hand: a wall leaves the tied state and comes back with the product of two independent small turnings, plus or minus, and the weight of such leaps in one slice is of order A dt and not dt^2, so the signs cancel worse the finer the slices. (|det| itself is no trouble, as the task text says.)
So "24 kinds on a whole foam" is NOT shown by sampling here for the notes' full table. What follows is: simple table sampled; the rest of the turning measured in second order and resummed with the one-voxel count.
54 voxels were not run.

## 3. Numbers, N=24, steps as strong as pairs, steps a voxel
| | ring, alike | dark, alike | ring, area | dark, area |
|---|---|---|---|---|
| simple table sampled, dt 0.025 | -22.81(3) | -22.50(8) | -27.59(4) | -26.55(14) |
| dt 0.05 | -22.95(3) | -22.45(9) | | |
| 1/T = 3 instead of 2, dt 0.05 | -22.92(3) | -22.81(9) | | |
| to dt 0 and the endless net | -22.55 | -22.6(1), mean of three runs | -27.4 | -26.5 |
| same parts of the notes | -22.38 | -22.21 (one wall), -22.30 with rings | -27.32 | -26.19 (one wall) |
| turning left out, first order | -0.16 | -0.05 | -0.2 | -0.05 |
| second order, measured | -4.2(2) | -0.6 to -0.8 | -4.7(9) | not run |
| resummed (x 0.65 to 0.75) | -3.0 | -0.75 | -3.3 | |
| full, my estimate | -25.7 (+-0.6) | -23.35 (+-0.3) | about -30.8 | about -27.4 |
| notes | -25.65 | -22.81 | -30.29 | -26.86 |
Rings lower by some 2.35 (range 1.5 to 3.3) against 2.83 in the notes, walls alike.
In the simple table alone the two are level at 24 kinds with walls alike (difference 0.0 +-0.15); by area the rings are lower by 0.9(2). So the whole margin with walls alike comes from the give-back of the turning, which nobody has sampled.

**How many kinds.** Simple table: N=20 dark lower by 0.55(10); N=16 the ring state falls apart; level at 23 to 24. To mimic the turning I sampled the simple table with a lit wall at 2.4 instead of 3.5 (this gives -25.44 for the ring at N=24): N=20 rings lower by 1.5(1); N=16 by 0.6(1) at E=12.8 and level at the light price 13.3; N=12 (moved by hand to the light price) dark lower by about 1. Level at about 16, +-2 or 3. The mimic is no solution of the full table.

**How far each state hangs on.** Simple table: both hold at N=24 (1000 sweeps); ring holds at 20, not at 16. Mimic: the dark start at N=24 slides into the ring state in both of two runs (ring sign 0 to 0.60 and 0 to 0.42 and rising in 330 and 400 sweeps); at N=20 it stays dark (ring sign 0.13 to 0.18).

**Rule E = r x sum t<X>.** Right to 0.1 with the SAMPLED X: price at which an extra end at rest costs nothing 13.24(4) against 14 X = 13.17 (N=24); 12.7 against 12.64 (N=20); mimic 13.25 against 13.27, 13.55 against 13.57. But the sampled X is 0.940(1), the notes' 0.965 and 0.970. So in the simple table at 13.55 the electron is not light but costs 0.31(4) step, some 60 J. In the full table this is not known.

**Other settings (mimic).** r=1.5, E=20.13, cost 2.4: rings lower by 0.25(8) after the box correction (notes 0.22). In the simple table with 3.5 the ring state does not hold there. Half the inertia (cost 4.3, the one-voxel count gives 4.2 to 5.1): ring -22.69(4), dark -22.96(10): dark lower by 0.3(1), or level. Notes: rings lower by 1.1. Simple table with the full 7.0: ring state falls into the dark one.

## 4. Part by part against the notes (walls alike, 24 kinds)
- Trips, halves and "walls not half lit" (-33.01 +12.25 -1.62 = -22.38): sampled -22.55. Agrees to 0.2. *Could have failed.*
- Turning of the halves at one voxel (-1.79) and with the ends' halves (-1.48): my second order, measured in the sampled vacuum: walls -1.9(2), end with wall -1.9(1), ends -0.4; after resumming -1.4 and -1.6. Agrees to 0.4 in the sum, but the resumming is a one-voxel count, like theirs. The cost of two shut walls that I read from the decay (18 to 20) fits their shut cost (8.7 to 9.7 a wall).
- Second order alone overshoots: 14 walls, push 5 to 8: second order -2.9, exact -2.2. "The sum over all rounds is not good enough" is right.
- Dark: one wall in full -22.21 without turning (mine), with turning -22.59 (theirs). Sampled without turning -22.6(1), so more than one wall and rings bring some 0.35(10), where the notes have 0.09. At N=20 the same: -19.41(9) against -19.05.

## 5. Faults
**S1, medium. "15.6 kinds" (title "some fifteen", section 1, 4, 5; living document).** The test note named two ways of adding: second order, and all rounds. By both the rings lie lower at EVERY number worked, 8 to 30 (all rounds: +2.00 at 8 kinds, +1.87 at 11, +2.09 at 14; second order +11.2, +8.2, +6.7, balance_alike_1.00_kinds.json). There is no crossing. 15.6 and 14.3 come from a third way (one voxel counted in full), put in charge after the other two had failed Q2131. That third way is the better one, and my own estimate, 16 +-3, agrees. But the note does not say that the number rests on this change, and gives it to a tenth of a kind where margin and spread say +-3 kinds or more.
**S2, medium. The yardstick for "not decided" at Q2128.** Given as 2.00 and 2.30, the difference between the two named ways. The headline uses neither. It lies 3.44 and 4.02 from the first and 1.44 and 1.72 from the second; 3.44 and 4.02 are MORE than the margins 2.83 and 3.43. The second-order result (rings lower by 6.28 and 7.45) is nowhere in the note. All three ways put the rings lower, so the sign does not hang on this.
**S3, medium. The same yardstick is not used where it bites (section 6, and flat in the living document).** Steps one and a half times: margin 0.22 and 0.64, the two ways differ by 2.82 and 3.08. Twice: -1.25 against 3.52, and the other named way has the rings LOWER by 0.71. Inertia 0.40: 0.59 against 17.4; 0.25: 46.7. So "24 kinds are not enough over one and a half times", "level at 0.31", "it takes at least 0.31" and "at half the inertia the rings still win, by some 1.1" are not decided by the note's own rule. My mimic at half the inertia: dark lower by 0.3(1), or level.
**S4, medium. What carries the margin is not said.** With only a fixed cost for each lit wall the two vacua are level at 24 kinds with walls alike (sampled). The turning gives back 3.27, more than the whole margin of 2.83. So the headline hangs on a third thing besides "two numbers": how well one voxel counted alone stands for turning on a whole foam. That part is unsampled here and there.
**S5, medium. Corner and upper limit say less than section 7 has them say.** "1 to 4 in 100 as long as the piece is full of rings" is at a hop of 0.03 and 0.10 of a shut wall. The foam has 0.27 (comment in fp_corner.py), and there the miss is 16 and 18 in 100, because the corner has gone dark. So the corner does not test the ring sum at the foam's own ratio, and the note does not say so. "Both errors speak against the rings, so the margin should be larger" does not follow for the foam: there the sampled dark vacuum is LOWER than such sums by some 0.3, not higher. "By area the upper limit lies 0.65 under the dark sum, with nothing else needed": the dark sum is no lower limit; with my dark estimate (-27.4 +-0.3) only some 0.2 is left.
**S6, low. Openness and price.** X = 0.965 and 0.970 against 0.940(1) sampled in the simple table; the price at which the electron is light is then 13.2, not 13.55 (60 J less of 2,620 J). It would help the rings by some 0.4. The rule itself is right.
**S7, low. "Halves at every second wall, in 2,370 J".** That is the start of the sum and not the vacuum: sampled, 35 walls in 100 are lit, some 1,640 J. The ledger closes, as the 950 J given back hold the difference, but the words describe the start.
**S8, low. "Some 17 to 18 kinds" for the dark vacuum's hanging on** is an estimate for other lines. In my mimic it still stays dark at 20 kinds and slides over at 24 in both runs. So the reserve up to 24 is smaller than the text lets one think.

## 6. Read but not run by me
Scripts fp_common, fp_balance, fp_full, fp_dark, fp_limit, fp_corner read; fp_small and fp_foams only by their outputs. The code does what its headers say. The numbers in sections 1, 5 and 6 of the note are those of the outputs. Sums of the ledger checked by hand: 12.25 x 193.6 = 2,372 J; 4.89 x 193.6 = 947; 10.20 x 193.6 = 1,975; 2.83 x 193.6 = 548; area likewise. A price of 13.55 is 2,623 J, 3/4 A is 339 J, 2,620/8.2e-14 = 3.2e16.

## 7. Verified directly, and only inferred
Directly: simple table by sampling (energies, X, rings, price of an end, hanging on); loss of sign of the full table; second order of the turning in the ring state; one voxel with 14 walls in full; Q2128's and Q2129's stored numbers from the json files.
Inferred: every full-table energy (second order times a one-voxel factor), the crossing at 16 (mimic with a cheaper lit wall), everything for r=1.5 and other inertias (mimic).
Not done: 54 voxels; foams without order; r=2; full table for the price; free or weightless kinds with real masses; Q2125, Q2126, Q2130 (others' scope, outputs only seen).
