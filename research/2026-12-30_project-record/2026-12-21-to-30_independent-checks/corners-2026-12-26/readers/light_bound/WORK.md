# Q3 by the parts: a half, a charge, a contact at a corner. Working account

Folder: /home/user/audit28/run/light_bound. Read: QUESTION.md, prereg.md, sections 9CA 9CG 9CJ 9CK 9CL 9CM 9CN 9CR 9CS 9CU 9CV 9GN 9PA 9PF 9PL 9PM 9PN,
scripts fp_corner, fp_common, fp_full. Nothing else of the project was opened.

Units: p = 1 (a pair of halves made on a seam), s = 1 (a seam), hbar = 1. So a = 2 sqrt2, light's speed c = 4/3.

## The model as I set it up (H = halves + charges + contact)
- half h and its opposite k: fermions on corners, two states each, price Ph each, step r along every seam, pairs made on a seam with sigma.n.
  Written with eta = k^+ : one-body table [[M, D],[-D, -M]], M = Ph - r*A, D = sum sigma.n one way minus the other way. Same levels as the sheet's q = M - D.
- charge: a whole number Q_V in every voxel, price Pc*Q^2; through a wall -t (R_V L_V' + turned round). One operator steps a charge, makes a pair across
  the wall and takes a pair away; "steps but no pairs" would need a strength that looks at the voxel's own count.
- contact at a corner, plain: -W for a half on a corner of a voxel with Q = -1, and for an opposite half with Q = +1; +W for the two unlike cases.
  In one line: H_con = W * sum_V Q_V * (N_h - N_k on the corners of V). Other makes of contact are tried further down and named there.
- electron: Q = -1, one half more than opposites (n = +1). Bare charge: Q = -1, n = 0. Bare half (neutrino): Q = 0, n = 1.
- X = 1 on all seams (vacuum full of footprints), turning put into the price. One kind only.

## Expected before any computing (written 26 Dec, before the scripts)
E1. A pair of electrons made on a seam with both charges in one voxel has Q = 0 there: it IS a pair of bare halves. It costs 2 Ph, no charge price, no
    contact. Apart the two cost 2 (Ph + Pc - W). So "pairs of its own on a seam" are the neutrino's pairs, and one state a seam, not three.
E2. At t = 0 every Q_V stands still, so the electron cannot move at all: its speed goes to nothing with t. I expect that light's speed asks t of about
    0.1 to 0.3 p, and that a bare charge with that t outruns light by 2 or more.
E3. A light bare charge with pairs of its own needs Pc near 28 t (not 14 t), and t = 0.045 p for light's speed.
E4. The note's match W = r + 11 t: too much. The state spread evenly over the (V,v) has level 0 there but is no eigenstate, so the true level is under 0.
E5. The plain contact does not saturate: a charge holds a second half as gladly as the first. By a Schwarz argument with positive weights I expect
    2 E(charge + 1 half) >= E(charge) + E(charge + 2 halves), exactly, with all pairs and steps on. Then a light electron with a plain contact forces the
    bare charge and the charge with two halves to nothing too (or under it). If the exact pieces break this, the argument is wrong.
E6. With a contact that holds ONE half only the electron can be brought to nothing with one number, with charge heavy. Since it excludes, its level can go
    through nothing and out on the other side; a charge's cannot (it condenses).
E7. On a foam without order the electron's price differs from voxel to voxel by more than its steps win; one price does not serve.

---
# Results (second sitting, 26 Dec 15:25 to 16:35Z)
The first sitting was cut off after t1, t2 (box 2), t3, t3b, t4 and part of t5, t7. Nothing above this line was changed. Its cut-off outputs are in out/partial_first_attempt.
Marks: PROVED (argument given), EXACT (diagonalised, error under 1e-3 unless said), TRIAL (upper bound for each energy, differences not bounded), FIRST ORDER (in t), GUESS.
Everything: one kind of half, r = 0.8 p, X = 1 on all seams, turning only inside the price.

## 1. What a pair of electrons on one seam is
PROVED by counting. electron at (V,v) = half at v and one step down of Q_V; its opposite at (V,w) = opposite half at w and one step up of Q_V. Both in one voxel: down then up is nothing,
so what is left is a half and an opposite half on the seam, Q = 0 everywhere. The three voxels round a seam give the same state, not three. It costs 2 Ph, no charge price, no contact.
Such a pair is a pair of BARE halves (neutrino's kind). At t = 0 each Q_V is fixed, so no electron moves and no electron-opposite pair ever comes apart: speed exactly 0. Electron pairs come only through a wall, strength t x B.
The table the note seems to use ((V,v) one particle, pairs of its own on V's three seams; t12): the even state is no level (three of four seam directions do not cancel, |q u| = 1.000 p);
no price makes a level nought for t up to 0.3 p; from t = 0.5 p it can, but the speed is 0.80, 0.86, 0.90, 0.96 p s at t = 0.5, 0.8, 1.2, 3 (light 1.333). EXACT for that table. So Q1879 for the electron holds only without pairs (then price 3r + 3t, even wave).

## 2. An inequality (PROVED)
Contact linear in the halves given the charges (plain -W Q (N_h - N_k), or like ones only), hops real, pairs sigma.n, any prices from place to place, any forces between charges, any t > 0, X fixed:
      2 E(Q; n) >= E(Q; n-1) + E(Q; n+1),  n odd.
Proof. In the Q basis all charge steps have weight +t, so exp(-beta H) is a sum with weights >= 0 over charge histories. For each history the halves are free, with one-body tables that commute with T = (sigma_y K on h, -sigma_y K on eta), T^2 = -1.
Take Phi = pairs (phi, T phi) filled plus one more orbital chi. With M the overlaps in the space of those pairs + chi + T chi (a table of quaternions): D0 = det M' >= 0, D2 = det M' (|a|^2+|b|^2), D1 = det M' a, so |D1|^2 <= D0 D2 for every history.
Cauchy-Schwarz over histories gives <1>^2 <= <0><2>; beta -> endless gives the line (such Phi span the whole space, so one of them meets the lowest state). QED. Other kinds only multiply by numbers >= 0.
Meaning: if the electron (n = 1) is brought to nought, the bare charge or the charge with two halves lies at or under nought. A contact that does not count cannot make the electron alone light.
Checks: 0 of 48 random draws break it (t5; plain, own). Controls: a contact that counts breaks it in 23 of 24; one state of the half unit in place of two breaks it too (t8a: -2.4 p). In the full sea t21 at U = 0 gives margin 0.000.

## 3. The bare charge
Vacuum without charges needs Pc > 28 t (mean field; 27.9 with two voxels exact, t10; true value some 2 to 8 in 100 lower, GUESS), not 14 t: pairs double it. At 28 t its speed is 29.9 t s: light's at t = 0.045 p. Far above, top speed 17.5 t s and more: under light only for t < 0.08 p.
Note's match W = r + 11 t: even without any pairs too strong. Just binding needs W = 0.543, 0.900, 2.80, 5.32 p at t = 0.0445, 0.1, 0.4, 0.8 (lattice sum, +- 0.002), the note has 1.29, 1.90, 5.2, 9.6; there the level is -0.405, -0.524, -1.205, -2.129 p. (t7, t7b, agree to 1e-10 in a box.)

## 4. The bare half
Price 4r (before turning): speed 4/3 p s exactly for any r, every direction. Under light at all waves up to r = 0.75 p; 0.4 and 1.4 in 100 over at 0.80 and 0.85 (t1, mesh of directions). It does not get in the way; one price.

## 5. Small closed pieces, all pairs of everything on (EXACT)
4 corners, 6 seams, 4 voxels (t8, t14, t15, t17), and the smallest closed foam, 5 corners, 10 seams, 5 voxels (t15).
- plain: electron at 0 -> charge+2 halves -0.58, -1.72, -3.32, two electrons -2.2, -3.8, -6.0 p (t = .1, .3, .6). Collapse.
- "a charge counts its halves" only: one half then holds two or three charges, -0.32, -0.45 p (t = .1); on a ring -3.0 p. Collapse.
- one to one, but charge minds no extra halves: light halves: charge+2 halves -0.69, two electrons -1.24 p. Collapse. (Heavier halves, W finite: two electrons -0.16, 0.00, +0.29 at t = .1, .3, .6.)
- strict (exactly one net half on the charged voxel AND no half used by two charges), hard: the electron goes through nought ALONE and smoothly, one number (P0 = Pc - W):
  4 voxels, light half: P0* = -2.13, -1.82, -1.36, -0.75, +0.02 at t = .1, .3, .6, 1, 1.5; bare charge >= 2.55, charge+2 halves >= 2.46, two electrons >= 3.07, bare half <= 0.17 p.
  5 voxels: P0* = -1.57 (t = .3); bare charge 3.93, charge+2 3.65, two electrons 5.89, half 0.01 p. t = .8: P0* = -0.33, the rest as in t15c.txt (a first reading of -0.66 here was a sign slip, found by computing it directly).
  With W = 2, 4, 8 p it still works on 4 voxels, free or tied steps (t17): least obstacle 0.42 to 1.9 p.
- rings, one seam a voxel: for t <= 0.4 p the vacuum itself changes before the electron is light (t16). So "one number is enough" is not a law for every net.

## 6. The foam is not like the small piece: 24 seams leave a voxel, 3 there
- strict and hard on Kelvin's foam (t20, EXACT for the free sea, t = 0): count frozen, all 24 outer seams dead: 17.5, 14.4, 12.8 p at Ph = 3.2, 4.0, 4.8 (box 54 voxels; box 16 differs by 0.03). Overlap of a made pair 0.003 to 0.005: speed 0.05 t. Light's speed would ask t of some 25 to 30 p. Out.
- strict at finite W (t21, TRIAL): the bare charge lies UNDER the electron up to W some 20 to 40 p (Ph 3.2, 4.0), 10 to 20 (Ph 4.8). Out.
- counting contact -W m + (U/2) m(m-1), m net halves on the voxel (t21, TRIAL; at U = 0 it repeats the exact plain numbers to 0.05 p up to W = 2, up to 1 p at W = 3, Ph 3.2). Best W: the electron lies under bare charge and charge+2 halves by
  Ph 3.2: .12 .18 .23 (U = .5, 1, 2; beyond that the trial is too poor); Ph 4.0: .11 .18 .27 .40 (U = .5, 1, 2, 4); Ph 4.8: .15 .27 .45 .70 p. W then 2.7 to 7.4 p, Pc 2 to 7 p.
  Reason: with 3 to 5 halves of its own kind on the voxel at any time a charge finds one anyway (chance of net +1 there .20 to .22, t3b).
- two like charges side by side (t22, TRIAL, t = 0), Pc set so that one electron is nought: with one half -0.7 to -1.4, with two halves -1.0 to -2.8 p, at every U from 0 to 16. Light's own push between them is .004 p.
  So still charges clump. Steps work against it (each electron loses its own gain when it clumps; section 5 shows it turn at t about .3), but on the foam this is NOT decided. A push of 1 to 3 p between neighbour charges, or the rule that no half serves two, would do.
- charge and opposite side by side: +0.03 to +1.4 p, not under nought.

## 7. How strongly must the charge step (FIRST ORDER)
Electron pairs through a wall: amplitude t B; speed = t (8 x 2.449 B6 + 6 x 2.828 B4)/3. For 4/3: t B = 0.109 p a wall.
- plain contact near its crossing (t3b): speed 1.56, 3.42, 2.79 t -> t = .86, .39, .48 p (Ph 3.2, 4.0, 4.8).
- contact that asks for count 1: B <= root(p11/2) = .142 to .156 (sea unchanged) -> t >= .77, .70, .72 p.
- check on rings, exact in t (t16): 7-ring, Ph 2.4: v/(2t) = .053, .051, .052 at t = .8, 1.6, 3.2: speed in step with t; .75 of the bound. Ph 3.2: .3 to .8 of it, not steady. 6-ring, Ph 2.4: 1.4 to 1.6 times the bound (small-ring effect or the bound's sea changed). So t = .4 to 1 p, good to a factor of some 2.
Free steps then clash: bare charge would run at 7 to 20 light speeds; it needs Pc > 28 t = 11 to 28 p; and each p of t lowers the bare charge by 6 to 7 p more than the electron, against a margin of .1 to .7 p: it allows t < .02 to .1 p.
At the t where the bare charge is light and runs at c (.045 p) the electron creeps at .05 to .12 c.
Tied steps (a charge steps only where its count is right before and after) take the clash away: the bare charge then has next to no steps of its own. They work on 4 voxels (t17).
The electron itself outruns light at shorter waves by 0, 11 (19 in group speed), 32 (52) in 100 (t19, table from first-order numbers).

## 8. Directions, and a foam without order
Kelvin: the lowest state is a doublet; the only term linear in k that the cube's group allows is sigma.k: alike in all directions at long waves. PROVED given one lone doublet.
Without order (t13; simple table on own Voronoi foams of 128, 128, 250 voxels, 10 to 19 walls a voxel, O = .29, B = .28, t = .4): rest level differs from voxel to voxel by .16 to .21 p; one price still brings the lowest level to 1e-6 to 1e-5 p. So one price serves the mean.
That is a table, not the full problem, and patches still differ at long lengths as one over the root of the number of voxels.

## Expectations, checked
E1 right. E2 wrong in size: t is .4 to 1 p, not .1 to .3. E3 right (.0448). E4 right. E5 right, now proved. E6 right on closed pieces of 4 and 5 voxels, not on rings at small t, and on the foam only with small margins and an open question (clumps). E7 wrong in the simple table.

## Slips caught on the way
t7b first had steps through six-sided walls diagonal in the cell's corners (gave -.4125 for -.4051): found by the box test, now a test in the script. t9 first ran on 16 voxels, where square neighbours touch twice. t8 first looked for a crossing past a change of the vacuum.
t14's first outputs for t >= .6 sit on the changed vacuum and are not used. t18 (projected trial, "at most 23 p") was dropped for t20. t11 rings: twists on halves and on charges disagree there; only the t16 fits are used.

## How to run (OMP_NUM_THREADS=1, in this folder; none over 15 minutes)
sh run_all.sh
