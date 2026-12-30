# WORK, second reader, parts 2, 3, 4 by sums

## GUESSES, written Sun Dec 27 16:57:24 UTC 2026 before any sum
- Part 1: all half-odd gears (1/2, 3/2, ...) can do the exact rule, no whole gear can. 1/2 is picked, the cheapest.
- Part 2: gain of the right corner over the corner at rest, four plain neighbors: about D = 0.3 pairs. Run-down window for T=0.05, k=0.005:
  J from about 0.03 to about 0.2. Upper edge by hand: loss of footing at rest, J_up about (T/2) sqrt(D g''/k), so like T/sqrt(k), never above D-2k.
  Lower edge like T, about T/2 to T. Below it: a mixture of gears or gear 1, turns not a third, the exact rule missed by about half of D. Above: rest, ports at zero, D above.
- Part 3: right others: D about 0.3 on four ports, a bit less on five corners; window like in part 2. Plain others: gain smaller, about 0.1, window smaller or gone on one of them.
- Part 4: T works in second order (T^2/16 over a gap), y in first. They add up. y alone to about 0.1-0.2; T alone to about J or 0.3.
- Part 5: 0.1 pair per voxel distance; G mu/c^2 about 4e-14 (big voxel), about 5e-9 (small one): fine for the first, in trouble with pulsar clocks for the second.
- Part 6: electron and neutrino yes; a W crosses twice, q then its inverse, so no sign: ok if the two crossings are by one port.
- Part 7: vacuum pays D, body keeps J, ports 2k, rest D-J-2k goes out. Nothing twice if the price of a wrong corner and D are booked once.
- Fair: a space of turns that comes home after two full turns already has j=1/2 in it, but at rest it is not used. Print: Kitaev honeycomb, Verstraete-Cirac, Levin-Wen, Chen-Kapustin.

## Notes Sun Dec 27 17:05:44 UTC 2026
- star2.py check: j=1/2, thirds, T=J=0 gives -2.489705 = exact rule by star0.py (no body, ends all counting a minus), 4 ends. j=3/2 gives the same, j=0 and j=1 give the plain corner -2.191684. D = 0.2980 (4 ends), 0.3426 (6 ends).
- positron sign: exact rule does not care on the star; plain corner -2.1917 (same sign as electron) or -2.1217 (other). I take the same sign.
- hess.py: j=1/2 alone, small turns: level falls by G/2 w^2 with G = 0.1026 in every direction but the common one. By hand: gain = (D/6) sum over pairs (1-(q_p.q_r)^2), so G = D/3 = 0.099. 
- rest loses footing when (T/4)^2 G/J^2 = k/4: J_up = (T/2) sqrt(G/k) = 0.113; full curvature crosses nought at about 0.105.
- slip: first solver (scipy) far too slow, scipy expm 40 ms a call on this machine; own C++ product and own Davidson now. First stop rule for the way downhill too coarse (stood still at J=0.1), made finer.

## Results so far Sun Dec 27 17:15:59 UTC 2026 (star, 4 ends, T .05 k .005, gears to 3/2; logs scan_a, scan_b)
- J .02 .03 .04: ends at GEAR 1, turns about 52 deg, .051 above the exact rule (rest is .298 above). J .045: seed decides (1 of 3 to gear 1/2). J .05 to .095: gear 1/2, turns 118 deg, .001 above. J .105 and more: rest.
- gears to 2 at J .02: same end.
- closed net of four, others right, ends to 4: all right -5.7015 by the trick and by the program with no body (sectors.py), check good. rest -5.0305 (sign as in commuting words +), D=.671; other positron sign D=.772.
- five corners, carried, sign +: right -7.7129, rest -6.3473, D=1.366; one frame D=.317.
- four corners, others PLAIN: all plain -5.0151, one right corner among plain -4.6477: right corner LOSES .367. 

## Sun Dec 27 17:20:21 UTC 2026 closed net of four, others right (sign -1 in fermion words = plain steps in commuting words), 4 ends
- J .01: gear 3/2, turns 94 deg, exact rule reached (.0002 above). J .02: gear 1, 54 deg, .165 above. J .04 to .18: gear 1/2, 117-120 deg, exact rule. J .20 and up: rest, .671 above.
- others plain: J .03, .06: gear 1/2 but ports turn in PAIRS (0 with 1, 2 with 3), 72 deg, not the exact rule; ends .08 below the all-plain net. J .1: rest. Right corner among plain ones: .367 above rest.
- star, rest loses footing (sum / by hand (T/2)sqrt(G/k)): T.05 k.005: .108/.113; T.1 k.005: .208/.226; T.05 k.02: .054/.057.
- slip: curvature program is of no use on the closed net: rest there is a degenerate level (ring signs through a plain corner do not agree with each other), the level falls LINEARLY with small turns of gear 1/2. No true rest: ports sit at about 1 degree.

## Sun Dec 27 17:27:44 UTC 2026 more
- five corners carried, others right, 4 ends: J .02 .05 .15 gear 1/2, 117-122 deg, exact rule reached; J .25 .35 rest (1.366 above right).
- star T=.1 k=.005: J .04 .05 .06 .08 all gear 1/2, .003 above. T=.05 k=.02: J .03 .04 .045 gear 1 (52 deg, .051 above); .05 stood still at 3 deg (stop rule near the edge, sum edge .053-.055). T=.025 k=.005: J .035 .045 gear 1.
  So: upper edge follows T/sqrt(k); lower edge does not follow T, about .045 = D/6.6, less for a large T; window closes when the upper edge falls to about .05.
- by hand, lower edge: turns about one common axis, two ports +a two -a: gear 1/2 gains (2D/3) sin^2 a, gear 1 (2D/3) sin^2 2a. When gear 1/2 has just paid its J, gear 1 has paid its 8J/3 too if cos^2 a > 2/3, that is J < 2D/9 = .066. For turns spread like the seams gear 1 never wins there. So the lower edge is between 0 and 2D/9 and hangs on the path. (argued with the pair law)
- in a closed net with right neighbors small turns pay in first order, gear j gains like 2j and costs 4j(j+1)/3: gear 1/2 wins from the start. So the lower edge falls.

## Sun Dec 27 17:31:59 UTC 2026 closed nets, more
- four corners, all right, y on (y4.py): pull per step between two test half units .0001 .0015 .007 .020 .069 .136 .29 at y .05 .1 .15 .2 .3 .4 .6; lit seams 4.0 -> 3.2 (y .1) -> 2.1 (.2) -> 1.1 (.4). Lets go at about y = .15 (steepest fall of lit seams .10 to .15).
- upper edge four corners between .18 and .19; five corners between .225 and .25; lower edge four corners between .02 and .03, five corners below .02.
- five corners, others plain: rest -6.2939, one right corner -5.4864 (loses .81). Body stays at rest at J .02 .05 .1.
- five corners, all right: only with the best phase of lit seams (quarter turns in commuting words) -7.713; with plain real signs in commuting words only -5.888, and there five PLAIN corners (-6.294) lie lower. Plain with quarter-turn phases -4.924.
- one frame: all right -6.006, all plain -5.386 (real signs).
- two corners joined by four seams (two.py): right and plain have the same level -3.14376. That net cannot tell them apart: no use for T.

## Sun Dec 27 17:38:57 UTC 2026 part 4 (ty4.py: four corners, body with gears 0,1/2,1 at one corner, others right, J .1, 4 ends; ty_a.log)
- check at y .1, gear 1/2: -5.3367 against -5.3368 of y4.py (no body).
- y 0: T .05 .3 .6 1.0: gear 1/2 share 1.000 .992 .966 .908; level lower than J+T/2+2k+right by .065 T^2. Lit seams stay 4 of 8: ties alone do not hold a line.
- rotor.py, by hand: right corner stands while D > J + T/2 + 2k - e0(J,T), e0 = body at rest.

## Sun Dec 27 17:45:18 UTC 2026
- yD.py: gain per corner when all four turn right together: 4 ends .1716 (y 0) .1695 (y .1) .1612 (y .2); 6 ends .2465 .2434 .2296. So y hardly touches it. joint.py: largest T for that, k .005: 4 ends J .05: .48, J .1: .41; 6 ends J .05: .73, J .1: .71; at y .2: .68 and .65.
- ty_a.log, J .1, one corner with ties T, lit seams at y .1: 3.21 (T .05) 3.16 (.3) 3.02 (.6) 2.73 (1.0); at y .2: 2.07 .. 1.84 (.6) 1.65 (1.0): ties push the same way as y.
- six ends: D .3426 star, .9067 four corners. Star J .04 and .05 now BOTH go to gear 1 (.076 above right): lower edge goes up with D.
- slip: near the upper edge the way downhill stood still too early from 3 degrees (steps lost in the last digits); near.py repeats from 10 degrees.

## Sun Dec 27 17:52:58 UTC 2026
- near.py (starts of ten degrees): J .100 .104 run down to gear 1/2, .112 stays; T .05 k .02 J .05 runs down (111 deg). Six ends, star: J .06 .09 gear 1/2. So six ends: lower edge .05 to .06, upper about .115.
- six ends: four corners J .03 .20 gear 1/2 exact, .22 rest; five corners D 1.748.
- ty4 tests, y .1, T .6 on one corner: pull per step .0057 (T 0: .0015; y .15: .0070). At y 0, T .6: pull .0000. One corner's ties act like more y: lit seams say +.044 T^2 per corner.

## Sun Dec 27 18:02:35 UTC 2026 all4.py: a real body (gears 0, 1/2) on EVERY corner of the net of four, plain ends, 17 million states, J .1, ports at thirds
- T 0: -5.7014 at y 0, -5.3367 at y .1: the same as exclusion without any body (-5.7015, -5.3368). Best check of the trick.
- ties, level below J+T/2 each: y 0: .0084 (T .3), .0380 (T .6), .130 (T 1.0). y .1: .0105 (T .3), .0630 (T .6). One corner alone with the same two gears, times four: .033 and .060. So corners add up to about 10 to 15 percent.
- same net at rest (hand for the bodies, e0): y .1, T .3: right -4.307 against rest -4.238; T .6: right -3.760 against rest -3.988. So with four ends the four corners let go between T .3 and .6; hand says .40.
- lower edge star seeds, J .04: 1 of 4 seeds to gear 1/2, others gear 1. J .045: 1 of 3.
- T .1 k .005 star: .02 .03 gear 1; .04 to .18 gear 1/2; .20 rest.
- closed four, k .02: .05 to .12 gear 1/2 (114 deg); T .1 k .005: .30 gear 1/2, .35 rest.

## Sun Dec 27 18:03:10 UTC 2026 last sums and close
- closed four, starts: J .185 and .20 run down from seeds 2,3; seed 1 stops at .19. k .02: .12 runs, .135 not. T .1: .30 runs, .325 not. Fits J_up = .25 (T^2/k)^(1/3), not T/sqrt(k).
- slope.py: at a plain corner among right ones gear 1/2 splits in FIRST order with small turns, slope c = .240 (four), .397 (five). Hand (c^2T^2/2k)^(1/3) = .243, .153, .387 (four), .34 (five); found about four fifths of it (.19-.20, .12-.135, .30-.325; five .225-.25).
- Guesses against sums: upper edge guessed .2, found .11 (star); lower .03, found .045; below it gear 1 right, but it misses only a sixth of D, not half; plain others: guessed small gain, found LOSS (-.37, -.81); y .1-.2 right on four corners, .4-.45 on five; T guess .3, hand .4-.7.
- NOT DONE: six ends with gears above 1; more than four ends for others plain; T on all corners with gear 1 and with ports free; five corners with T; no endless net.
