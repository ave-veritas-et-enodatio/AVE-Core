# WORK, blind second reader, parts 1, 5, 6 and fairness

## Guess, written Sun Dec 27 06:47:00 UTC 2026 before any program and any written-out sum (after reading the three sheets and thinking them through once)
- Part 1: with strings from body to body one sign stays for good, F_tot = product of the full turns of all corners in one connected piece, whatever T. All right needs F_tot = (-1)^(number of corners V). So only the parity of V counts. Guess of the changes of V: voxel in a wall 0, on a seam +2, at a corner +3, a swap +1 or -1, whole Kelvin voxel +6, foam without order a coin toss. Left over = one wrong corner, goes only with the next odd event / a second left-over / a ground.
- Other kept things I expect: each corner's dark position (clicks never change it), common turn of all bodies from the other side (a whole SU(2)), charge, at T = 0 also every corner's F and the ring signs; with T > 0 ring signs gone. Signs of strings round a wall / round a handle of space if strings can be tied on with a full turn in them.
- With ties to something fixed: F_tot gone, nothing left over for good.
- Part 5: ground = something big and locked in itself. A loose voxel pays a spin-1/2 turner's level, 3 hbar^2/(8 I); N locked ones pay N times less or better. So a big locked frame needs no holder.
- Part 6: nothing unpaid in energy. Guess: with a ground T/2 stays in the tie; without one the price of a wrong corner is kept as stored energy and comes out when two meet.
- Fairness: nothing can notice a full turn of everything; light and walls certainly not. The ground is fair only as a big thing.

## Slip in my guess / first find (06:51Z; I first wrote 06:55 by mistake)
The commutant program (kept.py, two corners, four seams) shows MORE blocks with strings than the two of F_tot. By hand after that: my guess missed
- D = "all seams dark <-> lit, bodies and ends left as they are". Each corner has four seams, so its lit number n -> 4-n keeps its parity, the clicks stay forward/back as before, and any cost that feels only the bodies' places is unchanged. So D is kept for good, for ANY T, with strings AND with ties.
- R_q = turning all bodies from the other side by a half turn q about a common axis, and flipping at every corner the two seams that belong to q. Kept with strings if all corners have a common two-fold axis (net of four ports: all three axes; the test pieces too), not with ties. R_q^2 = F_tot.

## Program kept3.py, triangle with doubled seams, at most 2 ends (all strengths per seam random, so only things kept for every strength count)
- F_tot and D commute with every crossing and every string (checked entry by entry); D also leaves every tie as it is; F_tot doesn't.
- strings, corners with frames of their own: exactly F_tot x D, times one split 896|288 = pair with spins to 1 or to 0; that split is a thing of "at most 2 ends" (a pair is always made with spins to 1), I test it with 4 ends below.
- strings, frames alike: one more split by 2 in each (that's R_q). strings + tie on one corner: only D (and the 896|288 one) is left.

## Program lev.py / t1.py (box of four corners, at most 4 ends; my program hit the time limit in the all-ends part, that part is run again as t2.py)
- all right: -5.70150356, the settled number, met at the first try. It lies at D = +1. Lowest all-right level with D = -1: -5.18676994 (positron step +), -5.10002582 (step -): the OTHER kept sign wrong costs 0.515 / 0.601 pair.
- one wrong corner, at most 4 ends: +0.671 / +0.772, the same for D = + and D = -.
So a second kind of left-over exists (D wrong, a wrong set of ring signs), and here it is cheaper than a wrong corner. Ties to something fixed can't take it away, since D leaves every body where it is.
- all ends, positron step +: all right -6.28751118 (settled number met) at D=+1; D=-1: -5.59033823, costs 0.697; one wrong corner -5.29267915, costs 0.995 (settled number met), D=+ and D=- alike.

## Part 1 by hand
Closed space, voxels = balls, walls = discs, seams = intervals: V - E + W - C = 0; four seams a corner: E = 2V. So V = W - C (V corners, W walls, C voxels). Checked event by event:
| event | dV | dW | dC | dV = dW - dC | V+W+C |
| voxel in a wall (lens, its rim a seam without a corner) | 0 | (rim: Euler with a ring seam and an annulus) | 1 | - | - |
| voxel on a seam (three walls, two corners) | +2 | +3 | +1 | ok | +6 |
| voxel at a corner (small tetrahedron, 4 corners for 1) | +3 | +4 | +1 | ok | +8 |
| swap, seam -> three-sided wall (2 corners -> 3) | +1 | +1 | 0 | ok | +2 |
| swap back | -1 | -1 | 0 | ok | -2 |
| voxel split by a new wall with k sides | +k | k+1 | +1 | ok | 2k+2 |
| whole Kelvin voxel (24 corners shared by 4) | +6 | +7 | +1 | ok | +14 |
| disordered foam, z walls a voxel | z/2-1, z=13.4..13.7: 5.7..5.85 | | | | |
F_tot is kept, all right needs (-1)^V: odd dV leaves one wrong corner. V+W+C is even in every event (V+W+C = 2W): if every wall and every voxel carried one odd body too, no event would ever leave anything over.
Swap and back: dV = 0, nothing over IF the wrong corner is still there; if it has walked off, the swap back makes a second one, two are left, they go when they meet.
Weaire-Phelan: 8 voxels 2x12 + 6x14 walls = 54 walls, V = 54-8 = 46 per 8.
Total number of ends in a closed foam is even by itself (sum over corners of lit + ends, each seam counted twice), so ends of the known kinds can't pay an odd F_tot.

## Program t3.py: box, at most 4 ends, positron step -, strings of cost T(1-cos(theta/2))/2 on each of the 8 seams (t3_string_cos.out)
price of F_tot wrong / of D wrong: T=0: 0.772 / 0.601; 0.5: 0.091 / 0.082; 1: 0.0060 / 0.0047; 2: 0.0011 / 0.0010; 4: 0.0002 / 0.0002. Mean F of a corner in the lowest state: -1, -0.449, -0.055, -0.018, -0.004.
So both left-overs get cheap together, and just when the corners stop being of one sort. (Another reader's program t6.py was seen running in the process list; I did not look at it. My table of V+W+C fails for the lens: its rim makes the wall a ring; count a wall with a hole as nought and the sum is even again, 0+1+1.)

## Program t4.py: which D does the lowest all-right level want? (V=2,4: at most 4 ends; V=6: at most 2 ends)
V2: D=-; V4 box: D=+; V4 with 3+1 seams: D=- for positron step +, D=+ for step -; V6: -, +, + and so on by net (t4.out). So the wanted D hangs on the net, not on V. An event with even dV can thus still leave the ring kind of left-over. (Small nets; not shown for a big foam.)

## Part 5 by hand
Full turn felt only by something odd under it. One body on strings to a frame with a turning inertia I of its own: F_body x F_frame is kept, odd => J = 1/2 somewhere. Loose frame: hbar^2 J(J+1)/(2I) = 3 hbar^2/(8I) (for J=1/2 exact: (hbar^2/8)(1/I1+1/I2+1/I3)). Ball I = 0.4 M r^2: 0.94 hbar^2/(M r^2); shell 0.56.
N locked: each turning in place, inertia N I: price/N. Turning as one stiff lump: I ~ N^(5/3): price/N^(5/3).
Size of voxel isn't on my sheets. With pair = 1770 J: hbar c/pair = 1.79e-29 m, hbar/pair = 5.96e-38 s. A voxel of that size and of one pair's energy: 0.94 pair. A voxel of Planck size and Planck mass (my example): 1.8e9 J = 1.0e6 pair, so a loose one would rather leave the corner wrong (0.2-1.1 pair).
Rule: ground is good if N locked voxels > (price of one loose voxel)/(price of the wrong corner), 1e6-5e6 in the example.
How strong the lock: middle-field sum for turners with coupling K(1-cos(half angle)) between neighbors, z neighbors: first level J=1/2, gap d=3hbar^2/8I, <0|n|1/2>^2=1/4 -> locks when z K > 2 d, K > 3 hbar^2/(4 z I). For corners with 120 degree clicks: H = price*(wrong) - (T/2) m^2 s s': one wrong corner costs price*sqrt(1 - 4 T m^2/price), nought at T ~ price/(4 m^2) (real nets a bit higher, some 1.3 times). Box with 1.113/0.772: order T ~ 0.2-0.3 for m near 1; the box program: 0.772 -> 0.091 at T = 0.5 fits "gone at some tenths of a pair", no sharp point on 4 corners.
Beyond that the two values of F_tot differ by exp(-c V) only: the foam is its own ground. But there a corner is no longer of one sort (<F> goes from -1 to 0).

## Part 6 by hand
With ground, slow: corner at rest (g=1, half right half wrong), nothing in for the turn. In: nought by the tie. As crossings grow the level goes down by the flicker of the new seams (box -6.29/4 = -1.57 pair = 2,780 J a corner), this comes OUT to whatever lets the crossings grow. Stored in the tie: right sort has s = + and - alike, so <T(1-s f)/2> = T/2, first order in T; for the angle rule T/2 (dark), 5T/18 (1 or 3 lit), T/4 (2 lit). At T = 4e-36 pair (one second, if the miss is exp(-pi T tau/hbar), a guess) that is nought. Frame gets J=1/2: 3hbar^2/8I_frame -> 0.
Without ground, dV odd: the level reached lies the price above: 1.113 or 0.995 (box, all ends), 0.317, 0.194 (five corners) = 1,970, 1,760, 561, 343 J. Whoever drives gets that much less out; it stays stored; two that meet give back 2 x price as pairs or light. Nothing unpaid.
Sudden: half the time wrong, mean price/2, and the 1.57 pair stay in the foam as heat, more than a wrong corner costs.
Not on the sheet: who pays the wall and volume of a new voxel, and who takes 1.57 pair a corner (9.4 pair a Kelvin voxel).

## Programs t3 (ties), t5w, t7
- ties of cost T on all corners, box, at most 4 ends, step -: D wrong costs 0.600 (T=0.02), 0.526 (T=0.2, corners still right: <F>=-0.992), 0.054 (T=1), 0.0006 (T=4). A weak ground heals the corner's sort, not D.
- t5w: spins-to-0 pairs are cut off only by "at most 2 ends" or by equal strengths; with seams of unequal strength and 4 ends they come in. So no further kept thing there.
- t7: new corner = one corner of the box, crossings over its four seams times lam, tie 0.1, at most 2 ends: D- minus D+ = 0.000000 at lam=0, 0.0067, 0.063, 0.250 at lam 0.25, 0.5, 1. By hand: at lam=0 "seam lit or dark" is kept for each new seam and turns D over, so EVERY level there is at least twofold, whatever T. No crossing-over between the two, as D is kept; but "four new seams dark" is half D=+ and half D=-, so half of the time the ring kind is left over at the end, however slow and with a ground. Coming in with D as before (seam cut in two, both halves lit or dark together, all four seams of the new corner lit or all dark, body at rest: costs no tie) avoids it, if the new net wants the same D as the old.
- odd thing in t7: with at most 2 ends corner 0 leans to the wrong sort (<F> +0.456 at lam 1, T 0.1): cut too hard, don't use for sorts.

## Fairness by hand
- Full turn of ALL bodies: seams, walls, light, any place in space come back after one turn; every law that is one-valued under a turn of everything keeps the total sign. An end that takes a body's half unit along keeps F_tot x (-1)^(number of such ends): no ground, but a way for the left-over to leave as a new light neutral end, if one exists. Known ends are always even in number.
- "Fixed ports in a locked frame are the ground": right as a limit. The frame's own F takes the sign, price 3hbar^2/(8 I) or less, nought for a big one; it needs no holder. It must be locked in the sense that a full turn is felt through it.
- "Nought if they sit alike" presumes one can say of two far corners that they sit alike incl. the full turn. A string newly tied knows only where it was tied. Then each closed ring (wall) carries one more kept sign (and one round each handle of space); a wall of k sides with a full turn left in it costs T/k (angle squared) or k T (1-cos(180/k))/2.
- "A lit seam costs nothing" exactly is what keeps D: any price on a lit seam lets D go.
Sun Dec 27 07:15:53 UTC 2026
