# Challenge to run/light_bound (Q3 by the parts: half, charge, contact)

Units p = s = hbar = 1, c = 4/3. One kind of half, r = 0.8 p, X = 1. Own code, nothing imported from theirs (their files were read, not run).
Read: QUESTION.md, prereg.md, run/light_bound, sections 9PA and parts of 9CM 9PL 9PM 9PN. Nothing else of the project.

**Verdict: upheld with corrections.** Small pieces, inequality, single energies and "no working setting on the foam" stand. What is wrong: why it fails on the foam, what step strength it needs, the margin at a light half, and both cures.

## Checked, by claim
| claim | result | how |
|---|---|---|
| strict hard contact, 4 voxels | confirmed: P0* = -2.1293, -1.3570, +0.0212 at t = .1, .6, 1.5; all other contents above | c1_ed.py (h, k written directly; 40 contents) |
| same, 5 voxels | confirmed: -1.5731, -0.3352; bare charge 3.925, 5.146. Charge + 2 halves and two electrons not reached (time) | c1b_five.py |
| one-to-one without the count | confirmed: charge + 2 halves -0.692, two electrons -1.232 | c1c_other.py match |
| plain contact, 4 voxels, t .1 | confirmed: -0.579 and -2.218; charge-only count: two charges on one half -0.319 | c1c_other.py |
| 6-ring, Ph 2.4 | confirmed: v/(2t) = .0890, .0994 at t = 1.6, 3.2 | c14_ring.py 6 1.5 |
| 2 E1 >= E0 + E2 | proof read and right; 0 of 150 histories break its step, both controls do; exact draws 0 of 17 broken, counting broken 1 of 1 | c2b, c2 |
| Kelvin, strict: 17.5 / 14.4 / 12.8 p, 24 seams | confirmed to 0.01 | c3_hard.py |
| two-body contact .543 .900 2.80 5.32; level at the note's W | confirmed (.542 .897 2.79 5.30; -.405 -.524 -1.205 -2.130) | c5_two.py |
| bare half's speed and cap | confirmed; group speed adds 0.8 and 2.9 in 100 over at r = .80, .85 | c6_cap.py |
| table with own pairs has no light level for t <= .3 | confirmed, also away from rest | c15_table.py |
| foam without order, one price | confirmed; the left-over is real: 1e-5 to 5e-5 p, 1e-3 on a rough foam | c7_noorder.py |
| like charges clump, still | confirmed: -1.4 to -0.45 p with one half, -2.8 to -1.0 with two at Ph 4.0 | c10_two.py |

## Wrong or too strong
1. **The margin under the bare charge is capped by the free half's price.** Bare-charge sector <= electron + far opposite half. At Ph = 3.2 = 4r the half is free, so the margin is NOUGHT, not .12 to .23: their box has twisted ends, where a free half costs 1.20 p. With its true price: Ph 4.0: .08 .14 .21 .31 (U .5 1 2 4), .09 .15 .22 .32 in the box of 54 voxels, theirs .11 .18 .27 .40. Ph 4.8: .14 .25 .41 .64, and it goes on: .94, 1.34, 1.87 at U 8, 16, 32. (c4_count.py, c9d_box3.py)
   For the same reason the inequality says nothing about a light electron when the half is light: all three floors then coincide on an endless foam.
2. **Free steps do not eat the margin as said.** "6 to 7 p more for each p of t" is the plain contact's. With the counting contact and W set anew the electron stays under both rivals up to t = .7 p at least (Ph 4.0, U 4: .32 -> .12; one-charge trial). What kills it is the bare charge's own PAIRS: 14 t B0 must stay under the margin. (c9_steps.py, c9b_read.py)
3. **Counting bound taken as an estimate.** B under the counting contact is not .15. First order: see table. (c10_two.py, c12_hand.py)
4. **Tied steps are no cure on the foam.** They cut the electron's pairs as much as the bare charge's.

| Ph 4.0 | margin | free: t needed / allowed | tied: t needed / allowed |
|---|---|---|---|
| U 1 | .14 | .31 / .020 | 3.2 / .20 |
| U 2 | .21 | .42 / .038 | 3.9 / .35 |
| U 4 | .31 | .68 / .051 | 5.5 / .40 |
| U 16 | .66 | 1.7 / .12 | 9.1 / .61 |
| strict, hard | 1.1 | 22 / .57 | 27 / .59 |

   Short by 9 to 45 times everywhere (Ph 4.8 alike). First order in t, square walls taken like six-sided ones, B good to a factor of about 2.
5. **Strict contact: the vacuum fills itself first.** Two counted charges at (0,1,1)a share two dead seams: electron + opposite there cost -1.48 / -1.08 / -0.87 p at Ph 3.2 / 4.0 / 4.8 (exact, t = 0). Their list has wall neighbours only. A neutral crystal that obeys both their rules costs 10.7 / 10.1 / 10.2 p a charge against 17.5 / 14.4 / 12.8 for one electron; upper bound at every t. (c3_hard.py, c3b_crystal.py)
6. **Clumping is decided for soft counting.** U = 1, tied steps, t 0 to .7: every voxel charged costs -1.1 to -1.5 p a charge at Ph 4.0 and -3.2 at 4.8. Light's own push left out; with layers of opposite charge (neutral) still -.7 to -1.25 at Ph 4.8. U = 4, Ph 4.8: -.7, -.4, -.1 at t = 0, .4, .7 (the last too close to call). U = 4 at Ph 4.0 and U >= 16: not shown. (c11_crowd.py)
7. **A push between neighbour charges** of the kind J Q Q' pulls opposite ones by the same J. Like ones need 1.0 to 2.8 p, unlike ones have only .07 to .65 to spare. Only a push between like charges would do.
8. **Three prices for three light things:** for the floors two do, since with a free half "electron at nought" and "charge at nought" are one condition. Three only if bound electron and bare charge are to be separate things.

## What I got wrong on the way
I expected the untouched sea to give B near .15 for the strict contact at larger t. It does not: B into the lowest pair stays .003 to .008.
My first pair runs left out the made states with the right spin (B came out 0); mended, old output overwritten.

## Not checked
7-ring (t16) and 5 voxels beyond three contents: my runs did not finish on the full machine. Speed table t19. A contact that counts at one corner alone also breaks the inequality (1 of 2 draws), not followed up. 24 kinds, seams that switch, corners that turn.
