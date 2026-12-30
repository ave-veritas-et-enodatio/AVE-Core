# WORK, trying to break K1 (one seat for each charge, light electron at step .75). Times from date -u.
Mon Dec 28 00:12:32 UTC 2026 began; read CHECK_draft K1, turned6, way2, charge_box8, spec6, base, sig9, both skeptics' WORK.
nine.cpp/nine.py = own program (electron and positron fillings kept apart, all states or a cut in pairs; Lanczos). CHECKS (check.py): 6 corners, x=3, no wave: level -0.90251, lone .5322 (known: the same); 2.25: -1.11221, .2167 (same); wave (.2,.2,-.2): -.91364/.5922 and -1.13472/.3276 (same as turned6); flip rule (all 16 fillings) x=3.5: charge 0 -.886093 (exact -.886091), charge 1 -.795393 (exact -.795393). Four ports 8 corners, all 9,004,545 states: .64 s a step.
ladder.py (contact pull g between e and p on one corner, flip rule's own bands): pull needed to bind two at cost nought each: Kelvin 6.7 to 8.8, four ports 6.5 to 8.5 pair x corner; if ALL weight sat in the lowest band (an under-estimate on purpose) 2.9 and 4.3.
Slip: ladder.py ran 15 s beside three others (4 programs).
Mon Dec 28 00:19:04 UTC 2026 kelvin12 with a cut stopped by id: at price 2.5 the lowest level still falls -11.474, -13.343, -14.135 with 2, 3, 4 pairs (the pair state -8.20, -11.60, -13.17): the cut is far from closed, no use. Four ports 10 corners with 5 pairs instead (shape by d12.box).
ports8.out: price 3: charge 0 -8.4537, -7.1909, -7.1064 (ends 1.87, 3.56, 3.53); charge 1 -7.7781 (2.70), -5.5186; charge 2 -6.0421 (3.45): lone .6756, pair 1.2628 = 2 lone -.088 (x8 = .71); two electrons 2 lone +1.060 (x8 = 8.5). Kelvin 6 (spec6): -.080 (x6 = .48), +1.35 (x6 = 8.1).
selfe.py = own program: endless net by sums of the self-energy at frequency nought (exact where the cost is nought, exact at every order for the flip rule). CHECKS: self-energy meets sig9.sigma to 1e-10, flip rule's self-energy 1e-11, level likewise; turning time round (half the work) meets the full sum to 1e-10.
Slip: first check2 ran 3 min beside three others, on more than one thread (OMP not set in that shell); stopped by id 22913.
Stopped ports8 by id after price 2.0 (enough). four ports 8 (cube), ALL 9,004,545 states, over the thin vacuum:
 price 3   : lone  .6756, pair 1.2628, pull .088 (x8  .71), two electrons push 1.060 (x8 8.5)
 price 2.5 : lone  .2748, pair  .4393, pull .110 (x8  .88), push 1.099 (8.8)
 price 2.25: lone  .0869, pair  .0462, pull .128 (x8 1.02), push 1.119 (9.0); two electrons + one positron +.908 over three lone ones (x8 7.3; push less two pulls = 6.9)
 price 2.0 : lone -.0852, pair -.3262, pull .156 (x8 1.25), push 1.133 (9.1)
 lone nought at 2.12, pair at 2.22 (a tenth apart; Kelvin 6: 2.38 and 2.45 = .07)
small6.out, 6 corners, pull x corners at 3, 2.5, 2.25, 2.0: Kelvin .48 .58 .65 .78; four ports round shape (ports6b) .78 (.8829, the .002 is a copy of the vacuum) .91 .99 1.13; four ports 1x1x3 (doubled seams, almost a wire) 1.50 1.99 2.41 3.23. push x corners 8.1 to 8.4. HEAP of 2+2 at 2.25: Kelvin 6 +2.38 over four lone ones (x6 14), ports6b +2.29 (14): a heap pushes itself apart.
self_p5.out four ports, 5 seams (6 corners a piece), price 2.0: cost by self-energy at 1..5 seams -.1325 -.0276 -.0157 -.0104 -.0096.
self_p5.out, four ports, 5 seams, cost by self-energy at 1..5 seams: price 3 .682 .777 .784 .785 .786; 2.25 .063 .168 .177 .181 .182; 2.0 -.133 -.028 -.016 -.010 -.010; 1.75 -.321 -.219 -.203 -.196 -.195. Nought at price 2.01; settled to about .001 a step, and smooth through nought (slope .77, .77, .74).
levref.py (level, 4 seams; "long waves out" / plain sums): four ports price 3 -1.108/-1.097, 2.25 -1.348/-1.321, 2.0 -1.450/-1.414, 1.75 -1.565/-1.516, 1.5 -1.695/-1.631; Kelvin 3 -1.143/-1.123, 2.25 -1.401/-1.364, 2.0 -1.511/-1.465, 1.75 -1.636/-1.577, 1.5 -1.778/-1.704.
twist8.out four ports 8, all states, wave .2 a side (.15 a seam): price 2.5/2.25/2.0/1.75/1.5: level -1.198 -1.287 -1.400 -1.532 -1.676, lone .376 .290 .338 .458 .548, ends a corner .317 .401 .498 .555 .599.
band.py check: sums of sig9 with my own solver, all frequencies, meets sig9.sigma to 1e-10.
self_k5.out, Kelvin, 5 seams, price 2.0, cost by self-energy at 1..5 seams: -.133 -.028 -.016 +.067 +.060 (the rings of four come in at 4 seams).
ports10.out (four ports, 10 corners, at most 10 / 9 / 10 ends for charge 0 / 1 / 2; levels at the last three cuts):
 price 3   : vacuum -9.9805 -10.1863 -10.2123; pair -8.205 -8.8874 -9.0128; lone -8.6285 -9.4083 -9.5686; two electrons -7.4329 -8.0654 -8.1753
 price 2.5 : vacuum -11.0020 -11.3321 -11.3867; pair -9.9063 -10.8153 -11.0246; lone -9.8509 -10.8828 -11.1440; two -9.1207 -9.9693 -10.1520
 price 2.25: vacuum -11.565 -11.9807 -12.0609; pair -10.7848 -11.8245 -12.1075; lone -10.4895 -11.6721 -12.0040; two -9.9922 -10.972 (last below)
ports10 two electrons at 2.25 last cut -11.2069. cal8.out = the same cuts at 8 corners against the full values, to put a number on what the cut leaves out (rest / last step: .1 to .27). With that, four ports 10 corners in full (+-.01):
 price 3   : lone .624, pair 1.187, pull .061 (x10 .61), push .780 (7.8)
 price 2.5 : lone .201, pair  .336, pull .065 (x10 .65), push .815 (8.2)
 price 2.25: lone -.004, pair -.090, pull .083 (x10 .83), push .836 (8.4). Lone nought at 2.25, pair at 2.30.
So pull x corners at 3 / 2.5 / 2.25: 6 corners .78 .91 .99, 8 corners .71 .88 1.02, 10 corners .61 .65 .83 (+-.1): level or falling = a short pull. Push 8 to 9 at all sizes.
self_k5.out Kelvin 5 seams: price 2.25 .063 .168 .177 .248 .245; 2.0 .060; 1.75 -.321 -.219 -.203 -.105 -.120 (nought at 1.92).
ring6.out: *** rings of six, one order further, are NOT small: they add +.070 (four ports) and +.038 (Kelvin) to the lone cost at price 2.0.
tail.py: the flip rule's own ends a corner (exact .422 four ports, .447 Kelvin at its light price) are missed by .034 / .033 by the same pieces up to 5 seams + rings of six: rings longer than six hold them. A ring carries 3.5 (four) to 4.4 (six) of cost for each end it brings, so longer rings should add about +.15 more (a guess from one ratio). That would put the nought LOWER than 2.0 / 1.9. To be tested by twist-averaged boxes (twav.py).
band_p4.out four ports 4 seams price 2.0: Z .879, lone electron E/k 1.23 (edge and diagonal, waves .1 to .6: a straight line), over the zone the least cost grows with the wave (.31, .61, 1.04, 1.18 for waves of 0-.4, .4-.7, .7-1, 1-1.5 a seam, 300 waves): the even wave IS the lowest.
twist8 wave .4 a side: price 2.5/2.25/2.0/1.75 level -1.219 -1.311 -1.421 -1.547, lone .557 .490 .491 .535, ends .339 .404 .474 .535. Stopped by id before 1.5.
*** twav.py (third road, all rings of the box and, by averaging over waves, the long ones too; flip rule: self-energy 0 exactly, checked). Four ports, cost at rest, price 2.0: 2 corners .143 (grid 8), 4 corners .125 (grid 6; .1115 grid 4). Price 1.75: 2 corners -.028, 4 corners -.039 (grid 6). So nought near 1.8 on four ports, NOT 2.0: the sums by self-energy (2.01) left the rings out.
Slip: for about 1.5 min four programs ran (band_k3 had started by itself).
second.py: self-energy further off than one seam: -.001 of a cost of 1.0: twav.py's "corner + seam" leaves out nothing that counts.
tw_k6.out *** Kelvin's 6 corners, twist average (grid 4, 64 waves): price 2.0 cost .1415, level -1.4918, ends .439; price 1.75 cost -.0208, level -1.6076, ends .487. NOUGHT AT 1.78 on Kelvin's net, rings and all.
band_k3.out Kelvin 3 seams price 2.0: Z .881, E/k 1.23, least cost over the zone by waves 0-.4 .18, .4-.7 .49, .7-1 .86, 1-1.5 1.14, 1.5-3 1.33: even wave lowest.
zone.out Kelvin 6, 40 waves: price 2.5/2.0/1.75: mean level -1.279 -1.478 -1.594, ends .350 .443 .492 (smooth); least lone cost at 2.0 by waves 0-.5 .43, .5-.8 .77, .8-1.1 1.13, 1.1-1.4 1.45, more 1.67: even wave lowest. ("least next vacuum" there counts copies, no use.)
tw_p6.out four ports 6 corners grid 4: price 2.0 cost .0997 (2 corners .145, 4 corners .1115 on the same grid).
at18.out price 1.8 over the thin vacuum: Kelvin 6 lone -.427, pull .177 (x6 1.06), push 1.370 (8.2); ports6b lone -.453, pull .248 (x6 1.49), push 1.339 (8.0).
Thought: the big thing is the PUSH of two alike (8 to 9 pair x corner). In a light net such a push pulls an electron and a positron of the vacuum's own ends together in the magnetic way (spins lining up): needed for order is 1/(the net's own response). So test the vacuum's response to spin fields, charge fields, in boxes against the flip rule: resp.py.
tw_p6.out four ports 6 corners grid 4: 1.75 cost -.0662, level -1.5847, ends .479: nought at 1.85 (4 corners 1.83, 2 corners 1.79 on the same grid 4). Stopped by id 23287.
resp.py first run (one-sided field; the 'turned' ones have a linear part, redone two-sided): spin e+p even: narrow/flip 1.57 at price 3, 2.30 at 2.25, 2.28 at 1.85 (4 corners), 2.17 at 1.85 (2 corners); price even .69 to .76 at 1.85.
resp.py two-sided, price 1.85, narrow / flip rule at 2.85: spin e+p even .481/.214 (2.25) 2 corners, .461/.211 (2.18) 4 corners; spin e-p even 2.2 / 1.8; turned spins 1.3 to 1.5; charge turned 1.16 / 1.07; price even .73 / .70; price turned ~1. Nothing runs away, nothing grows with size.
field.py (4 corners, 60 waves, 1.85): spins lined up a corner between fields 0 .025 .05 .1 .2 .4 .8: .0057 .0170 .0337 .0662 .127 .244 (flip .0027 .0082 .0165 .033 .066 .136): a straight line, no jump.
at18.out four ports 8, price 1.8, charge 0: thin vacuum -11.3768 (3.29 ends), pair -11.9706, -11.8452.
Mon Dec 28 00:48:48 UTC 2026
tw_k6g3/g5.out Kelvin 6: grid 3 .1436 / -.0185, grid 5 .1409 / -0.0214 at 2.0 / 1.75: the grid of waves doesn't matter; nought at 1.78. Four ports 4 corners grid 8: .1284 / -.0357 -> 1.80. So: Kelvin 1.78; four ports 1.80 (2), 1.80 (4), 1.85 (6 corners, coarse grid).
resp_k6/p6.out, 6 corners, 24 waves, narrow / flip: spins alike 1.66 (Kelvin), 2.16 (four ports) at 1.85; 1.63 and 2.01 at 2.25; price even .63 and .61. Four ports 2, 4, 6 corners: 2.25 2.18 2.16: level.
at18.out four ports 8 at 1.8: lone -.196, pull .201 (x8 1.61), push 1.126 (9.0).
Pull needed with the electron's own band (Z .88): 5.8 to 7.5 pair x corner; at the very least (all weight in the lowest band) 3.7 four ports, 2.5 Kelvin. Measured at rest .6 to 1.6.
VERDICT: stands with a limit. In closed boxes the pair does come first, always, by .05 to .10 in price (6, 8, 10 corners), but the pull times corners is level (a short pull) and 4 to 10 times too weak; heaps push themselves apart (+14 pair x corner for 2+2); no field makes the vacuum run away; the even wave is lowest; the cost goes smoothly through nought. What moves: four ports' price, 1.8 to 1.85 not 1.9 to 2.0; the self-energy road's 2.0 left closed rings of six out (+.07).
NOT shown: a proof for the endless net; the strongest channel (spins alike) is a bit over half way to a change-over on four ports (1-1/2.2 = .54), .4 on Kelvin, so the margin there is about two, not ten. Kelvin's 12 corners not reached (cut too coarse).
END.
Mon Dec 28 00:48:57 UTC 2026 Slip: importing left Python's own cache files outside my folder: skeptic1/__pycache__ (taken away again, it was mine) and mine/lone/__pycache__/band.cpython-313.pyc (left; harmless, may have been there before). No source or output file of others was changed.
