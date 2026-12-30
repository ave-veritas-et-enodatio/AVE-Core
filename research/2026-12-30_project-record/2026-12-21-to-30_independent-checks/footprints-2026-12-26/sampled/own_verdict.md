# Own verdict, written before opening the test note, the scripts, the outputs, the result note or the living document (11:06, 26 Dec 2026)

Question: Kelvin's foam, table of QUESTION.md. Which vacuum lies lower at N like kinds, the ring-filled or the dark one, by how much a voxel, and from how many kinds on?

## What I could and could not sample
* Code: own/dq.c (own determinant sampler: X=+-1 in every slice, exact exponential of the one-particle table, |det|^N). Net: 16 voxels, ends with a quarter turn of phase across each side of the box (kinds in pairs +/-, so the weight is |det|^N, never below nought); with that phase the X=1 sum on 16 voxels is off the endless net by only 0.009 a kind and voxel.
* FULL table (whole turning by a random turning R_v of SU(2) with the SO(3) heat kernel): works in principle, checked on two voxels, but the sign is lost at once: mean sign 0.019(5) on TWO voxels with one wall at 1/T=1; 0.12(5) at 1/T=0.1 and -0.02(4) at 1/T=0.2 on 16 voxels at N=24. Reason: a wall's leap from the tied state to one of the three others and back carries the sign of the product of two independent small turnings, and the weight of such leaps is of order A dt a slice, not dt^2. So the full table can NOT be sampled this way. This is a plain "not done".
* SIMPLE table (every lit wall costs 1.5 A, only the tied state, no other turning): no sign trouble, sampled. The simple state is allowed in the full table, so (simple energy + first-order term) is an upper bound for the full one IN EACH STATE. Then the rest of the turning in second order, measured in the sampled vacuum, with a one-voxel exact count (14 walls in a steady push, 3060 states) to see how far second order overshoots (x 0.75 for walls alone, x 0.6 to 0.7 with the ends' halves counted in).

## Numbers, N=24, r=1, walls alike, E=13.55, A=7/3, steps of energy a voxel
| | ring-filled | dark |
|---|---|---|
| simple table, dt 0.05 | -22.95(3) | -22.45(9) |
| simple table, dt 0.025 | -22.81(3) | -22.50(8) |
| to the endless net | +0.21 | 0 (short reach) |
| X, ring sign, lit | 0.94, 0.84, 0.35 | 0, 0.10, 0.11 |
| turning, first order | -0.16 | -0.05 |
| turning, second order | -4.2(2) (walls -1.9, end with wall -1.9, ends -0.4) | about -0.75 |
| turning, resummed guess | -3.0 (range -2.6 to -4.3) | -0.8 |
| full table, best guess | about -25.6 | about -23.3 |
Simple table: a tie within the error (ring lower by 0.1(1)). Full table: ring lower by about 2.3 (range 1.8 to 3.5). So which one is lower at 24 kinds with a clear margin hangs on the turning beyond 1.5 A a lit wall.
The two states both hang on through a whole run at N=24 and N=20 (first-order like).

## How many kinds
Simple table: N=20 (E 13.1) ring -18.85, dark -19.41(9): dark lower. N=16 (E 12.6): the ring state falls apart into the dark one within some 300 sweeps. Crossing 23 to 24.
Full table: I mimic the turning with a lit wall costing 2.4 instead of 3.5 (this gives both corrections above at N=24). N=20: ring lower by 1.5; N=16: ring lower by 0.6 at E=12.8, a tie at the E that makes the electron light (13.3); N=12: ring still hangs on, dark lower by about 1 at the light E. Crossing about 16, +-2 or 3 (not a measurement).

## The rule E = r sum t_w <X_w>
With the SAMPLED X it is right to 0.1 or so in the simple table: N=24, X=0.94, 14 X = 13.17; an extra end at rest has a price of +0.3(0.05) at E=13.55, so light at about 13.25. With X from a steady-push (mean-field) count X would be 0.98 to 0.99, too large: E=13.55 belongs to X=0.968, and that X is not what the simple table has.

## Settings
Finite size: twice-turned box (antiperiodic) shifts the raw energy by -8.1, my correction brings it back to within 0.1. r=1.5 at N=24, E=20.4: ring state does not hold on in the simple table (rings fall from 1 to 0.3 and on).
