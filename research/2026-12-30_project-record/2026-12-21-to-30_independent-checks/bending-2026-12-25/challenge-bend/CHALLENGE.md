# Challenge of the bending check, 2026-12-26

Everything here is my own run unless it says "note" or "checker". Scripts and logs lie beside this file. Copies of the saved scripts ran in rerun/. Nothing was stepped in time.
Units: s = 1, beats hbar c/s; bending number kappa per voxel and R s^2; sliding number C.

## What I ran
- a1_refit.py: refit of the note's stored table with 1, 2, 3 powers; leftover by power; plain chance, exact, at the same sizes and weights; the room.
- a2_smooth.py: smooth light, halves, plain waves, by algebra.
- b1_free.py, b2_check.py: the sliding number once with every voxel carried evenly (as the note) and once with the voxels free to choose the cheapest motion at the same mean slide.
- c1_even.py: corners thrown at 0.8 and moved k times to the middle of their rooms; the note's own code for noise, whole lines and sliding; the moves are my code.
- c2_stir.py: the note's stirring at 0.95 with 200 and with 3,000 rounds.
- d1_ticks.py: the note's tick formula at ticks between 0 and 0.25.
- e1_cube.py: cubic net that keeps its neighbors, with a standing wave of the metric; own sum by chains.
- f1_data.py: the checker's stored nets (read only): wave in a box, and how noise goes with count from net to net.

## BE-C3, the one that moves the headline
The note carries every voxel evenly (it says so in section 11, one sentence, and not in the living text). I built the whole table of light's inertia for the five even slides and for each voxel's three single moves, and took the least cost at a given mean slide (nothing else holds the voxels, walls under 0.2 by themselves with whole lines, as in the note).

| voxels | nets | even | freest |
|---|---|---|---|
| 40 | 165 | 3.17(8) | 0.274(2) |
| 64 | 59 | 3.37(9) | 0.276(2) |
| 125 | 16 | 3.63(31) | 0.273(3) |

Cut 0.1, 0.15, 0.3 on 50 voxels: even 2.2, 3.1, 3.6; freest 0.271, 0.274, 0.283. The best motion put in as one finite change of the net, priced by the note's own cost(), gives the same to four digits. The small walls hold 3 per cent of the freest cost, 81 of the even one.
So bending over sliding is 0.51 if voxels are locked to the even motion and about 6 if nothing but light's inertia rules them. With the freest motion gravity's waves would run ahead by 7.7e-12 (limit on that side 7e-16, some 11,000 times), 9 hours early. "No match by itself" stands; "half" and "lag" hang on the even motion.
Limits: a voxel that must hold a distance, or must swap to stay as it fell, can cost more than the freest motion, and even more than the even one. Neither end is a bound for every rule.
10 and 60 moves to the middle: freest 0.240(2), 0.213(1), so with their bending 1.56 and 1.25 the ratio is about 6 there too. With free voxels evenness is no dial again.
0.273 lies between the 0.119 and 0.443 of the foam in good order. So "7.5 to 28 times harder than a foam in good order" also hangs on the even motion.

## B3, BE-C1 and the answer's part (b): the room
The checker takes noise A/s for ONE voxel: side changed by c R s^2 shifts the slope by -A c. But gravity's law is an energy for a cubic meter of the given space, and there are 1/s^3 voxels in it: u = A/s^4 + kappa R/s^2, so the shift is -4 A c.
Smooth light proves the 4: given edge -1/24pi^2, the number of waves then falls by R/(2 L^2), and (4/3) U times that is 1/12pi^2, which gives exactly +1/24pi^2 at given number. With the checker's rule the known answer does not come out.
So 2.5 per cent of the side (7.5 per cent in the number of voxels) for each R s^2 undoes the sign, and 2.4 per cent the other way gives the match (whole lines). 7.5 per cent is just the share of light's waves that is lost.
"Drops out only if the total energy is at its least" is too strong. It also drops out for a wave that keeps each room of space the same size, if no voxel is born or lost: the changes of density then add up to nought in first order.
The room is listed as put in, not derived (result, head; test note, head). Its weight is not given.

## B1
| moves | sliding (even) | bending, whole lines, line / with square | ratio |
|---|---|---|---|
| 0 | 3.29(9) | 1.54(5) / 1.78(22) | 0.47 / 0.54 |
| 10 | 1.96(8) | 1.37(2) / 1.56(11) | 0.70 / 0.80 |
| 30 | 1.50(5) | 1.25(3) / 1.30(8) | 0.83 / 0.87 |
| 60 | 1.17(5) | 1.25(2) / 1.25(6) | 1.06 / 1.07 |
| 200 | 0.90(4) | 1.34(2) / 1.26(7) | 1.49(7) / 1.40(10) |
Narrow walls 0.70, 0.43, 0.31, 0.26, 0.21 a voxel. The crossing is near 50 to 60 moves with whole lines, near 10 to 30 with plain springs for bending.

## B2
Share of the slope that the count makes: 73 / 75 per cent (power 1, plain / whole), 97 / 100 (4/3), 145 / 149 (2). The sign comes from the count at every power, so the title stands. "Nothing is left" is the power 4/3. From net to net in flat space the noise goes as the 3.8th to 5.2th power of the count, so 4/3 is no law of foams. In smooth light itself 4/3 leaves over as much as the whole, with the other sign. The note names the 4/3 in sections 2 and 9, the living text does not.

## B5 and BE-C2
Plain chance at the same sizes and weights: line -0.5001, square -0.5225, cube -0.5224, true -0.5224. A noise that goes as the 4/3 power of it: -2.042, -2.191, -2.192, true -2.192. So the note's form of fit is off by under one per cent on a known curve. The note did use the square term. Straight lines are ruled out by its own points (chi^2 52 on 6 for the count, 23 on 6 for whole lines). The third power gives 1.47(13) and 1.99(19), 2.0 and 1.3 of its own errors away: scatter, not a shown shift.
"42 errors" becomes 11 with a free third power.

## B4
Ticks: sliding 3.37 to 0.084 (40 times), bending 1.70 to 0.571 (3.0 times). Up to the crossing bending loses 12 per cent and sliding half. The crossing itself: with ticks of 0.05 to 0.25 I get 0.52, 0.61, 0.74, 0.91, 1.13, so 0.22; the note's 0.21 is good.

## B6
Blocks 6.320(3) after 200 rounds (168 nets), 6.297(4) after 3,000 (120 nets). Noise 18.56(8) and 18.28(9) plain, 15.17(6) and 14.95(5) with whole lines: 1.5 per cent.

## B7
A law that is local, reads the net's space only (no memory) and has two slopes can have R alone. So the number holds for a wave. The checker's 183 nets: count -0.480(7), single-contact noise -2.20(18) and with the small rest -2.1; my reanalysis agrees. 8 to 10 per cent is the reach of the test. The result note nowhere says that no wave was worked.

## B8
12 x 5/3 - 45 x 5/12 - 4 x 5/12 = -5/12. Without the last term (tie 1/6) +5/4. 48 halves: -5/3. The note does say "cut at one shortest length". It does not name the tie. "Nearly cancel" stands against 24.

## BE-C10
Cubic net along an axis: kappa -0.066 (right sign; note 0.067), 1.54 times its sliding. The even part: 0.178 beat h_ij^2 a voxel, a shear stiffness of 0.71 beat for each s^3. In gravity's law that is a lowest rate of sqrt(16 pi x 0.71) l_P c/s^2 = 2.4e31 rad/s at 3.5e-29 m. No slower wave of gravity runs at all. A merger's wave has some 10^3. The note names the standing slide as a price, without a size. The body-centered sign I did not work again.

## Not done
Body-centered bending; Nesterov and Solodukhin, Kleinert and Zaanen, Collins. The bound of 2017 was opened: -3e-15 to +7e-16, 1.74 s.
