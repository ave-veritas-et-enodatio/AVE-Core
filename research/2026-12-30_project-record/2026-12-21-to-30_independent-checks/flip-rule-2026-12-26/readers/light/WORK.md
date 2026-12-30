# Light electron, t = 0.75, x = 3 (blind reader "light")

## 0. Guess, written before any sum (times: see `date` in log at the end)
Model as I read it. Corner i, end operators e_im, p_im (m = up, down), n_ij from i to j,
H = x*(all ends) + sum over seams u_ij [ t e+_i e_j + s t p+_i p_j + e+_i (n_ij.sigma i sigma_y) p+_j
    + e+_j (n_ji.sigma i sigma_y) p+_i + h.c. ],  u_ij = +-1 fixed (seam flip X_ij is conserved round rings),
s = +1: positron steps with the electron's sign, s = -1: with the other sign.
Ways that favour no direction: b = -1. Two electrons at one corner with b = + sit in the state (ud + du), a member
of the triplet; turning the axis would make uu, which is forbidden. With b = - it is the singlet, which turns into itself.
c is free (e and p at one corner have all 4 spin states). So 4 ways: (- - -), (- - +), (+ - -), (+ - +), times s = +-1: 8 cases.

Reasons for the guess (4th order by eye):
* Two terms on different seams that share a corner commute if a*(sign at the corner) = +1, else they anticommute, and the two
  orders of making two pairs cancel. (- - -): nothing cancels. (- - +): e with p at the corner cancels. (+ - +): e with e
  (up, down) cancels. (+ - -): all cancel. So without steps (- - -) should be lowest, (+ - -) highest.
* A pair made on one seam, whose two ends pass through each other on that seam (two steps) and go, has the sign
  e_i p_j -> e_j p_i with n turned over: energy ~ -(c*s) t^2/x^3 if my signs are right: gain for s*c = +1, i.e. s = -1 for
  the ways with c = -, s = +1 for c = +.
GUESS: s = -1: (- - -) lowest, clearly. s = +1: (- - -) and (- - +) compete, at t = 0.75 I guess (- - -) still just lowest; the
distance to the next is a few hundredths per corner; growing price: distance falls as 1/x^3. Rings of six matter less than that.

## 1. Files (all in this folder; python3 + numpy/scipy + gcc)
    gcc -O3 -march=native -fopenmp -shared -fPIC ed.c -o libed.so -lm
    gcc -O3 -march=native -ffast-math -shared -fPIC ker.c -o libker64.so ; same with -DF32 -> libker32.so
| script | what | output |
|---|---|---|
| ed.py (ed.c) | exact diagonalisation, fixed ring signs; `free_e0` = free fermions | t1.py, t2.py, klein.py print tests |
| edk.py (ker.c) | second, faster diagonaliser (electron part x positron part), run it for its self-test | |
| boxes.py, runbox24.py, runbox6.py, box4scan.py | closed boxes of the diamond net, ALL ring signs (sorted into classes by the symmetry of the box) | out_box24.txt, out_box6.txt, out_box4scan.txt |
| tree.py, tree_all.py | endless tree with 4 branches: tree tensor network (imaginary time), and `exact_tree` = exact (- - -) by branch Green functions | out_tree.txt |
| nlce_count.py, nlce.py, nlce_int.py, scan.py | linked-cluster sums over trees up to 6 (5) corners, exact levels of each cluster | out_nlce6_3.txt, out_scan.txt, out_scan2.txt |
| hexa.py | ring of six, both ring signs, minus its tree part | out_hexa_3.txt |
| diamond_free.py, flux_search.py | (- - -) on the ENDLESS diamond net, exact for given ring signs; search over signs of period 2x2x2 | printed, copied below |
| high.py | coefficient of 1/x^3 | printed, copied below |
| lower.py | strict lower limits from overlapping stars | printed, copied below |

## 2. Tests
* ED against free fermions for (- - -): equal to 1e-9 on random graphs with 2-4 corners, rings of six, boxes of 4 and 6 (t1.py, hexa.py, runbox*.py). The two diagonalisers agree for all ways, Q = 0,1,2 (edk.py).
* Tree sums (- - -), t = .75, x = 3, s = +1: Shanks step at 6 corners -1.255122, exact tree -1.255122. s = -1: 7 corners -1.1997/-1.2130, exact -1.204824.
* Tree tensor network for (- - -): off by 0.006 (s=+1) and 0.008 (s=-1) at bond size 15; it always lies above, as it must. For the other ways it agrees with the tree sums, which use another code and another form of the signs.
* Part 1 by numbers (t2.py): turning all seams together leaves the level alone for b = -, changes it in the 2nd digit for b = +. So b = - and four ways: (- - -), (- - +), (+ - -), (+ - +).
* klein.py: only the product (e with p at one corner)*(e with p at two corners) matters. So c is named relative to a.

## 3. Results
All per corner, pair strength 1. t = .75, x = 3 unless said.

**3.1 Endless tree with four branches** (every net with 4 seams per corner looks like this as long as no ring closes)

| way | s | exact | tree sums, Shanks at 5 / 6 corners | tensor network (upper limit on the tree), bond 15-16 | my value |
|---|---|---|---|---|---|
| (- - -) | + | -1.25512 | -1.25506 / -1.25512 | -1.2497 | -1.25512 |
| (+ - +) | + | | -1.1112 / -1.1118 | -1.1053, -1.1087 at bond 24 | -1.112(2) |
| (- - +) | + | | -1.0286 / -1.0352 | -1.0285 | -1.032(5) |
| (+ - -) | + | | -0.9616 / -0.9757 | -0.9633 | -0.969(8) |
| (- - -) | - | -1.20482 | -1.2036 / -1.2051 | -1.1969 | -1.20482 |
| (+ - +) | - | | -1.0803 / -1.0832 | -1.0781 | -1.083(3) |
| (- - +) | - | | -1.0071 / -1.0121 | -1.0033 | -1.010(6) |
| (+ - -) | - | | -0.9435 / -0.9532 | -0.9454 | -0.950(7) |

**3.2 Endless diamond net.** (- - -), exact for given ring signs: s = +: all rings of six + : -1.2901 (nk = 4,5), all - : -1.2361;
best of 12 searches over signs of period 2x2x2: all +. s = -: all +: -1.2043, all -: -1.2028, best found -1.2063 (half the rings +).
Ring of six for the other ways (hexa.py; two rings per corner): s = +: (- - +) 0.016, (+ - -) 0.008-0.011, (+ - +) 0.013; s = -: all below 0.003.
The same estimate gives -0.038/+0.039 for (- - -) where the exact shift is -0.035/+0.019, so I take the shift as good to about its own size.
=> next way (+ - +): -1.125(12) for s = +, -1.084(6) for s = -. Distance to (- - -): 0.165(12) and 0.122(6).

**3.3 Closed boxes** (all ring signs): 2 corners: all four ways EQUAL (-1.571878): the best ring signs there switch off all steps.
4 corners (two shapes), 6 corners (three shapes): (- - -) always lowest, next always (+ - +); tables in out_box24.txt, out_box6.txt.
Distances: 0.045 and 0.122 (4 corners, s=+), 0.142 and 0.122 (s=-); 6 corners: 0.070, 0.161, 0.108 (s=+), 0.092, 0.113, 0.108 (s=-). The two last ways change places on one box.

**3.4 High price** (high.py, angle4.py): on a net without rings of 3 and 4,
E = -4/x + (A - B t^2)/x^3, A = 7, 13, 19, 25 for (- - -), (+ - +), (- - +), (+ - -); B = 8 for s = +, 4 for s = -.
So the distances are 6, 12, 18 /x^3, whatever t, s, and the angles (each pair of seams at a corner gives 1 for (+ - +)).
With rings of four (flat squares, half a square per corner, ring4high.py) the ring part is -|1+2 s t^2|/x^3 for a = -, -|1-2 s t^2|/x^3 for a = +
when the ring sign is free; the distance then lies between 4 and 8 /x^3. (fitted to t = 0,1,2, not derived)

**3.5 Order against x and t** (tree, tree sums at 5 corners; out_scan.txt, out_scan2.txt; (- - -) exact). Distance of (+ - +), s = + / -:
x = 10: .0057/.0056, 8: .0109/.0105, 6: .0245/.0229, 5: .0402/.0368, 4: .0719/.0641, 3: .144/.124.
t at x = 3: 0: .099, .25: .103/.101, .5: .115/.109, .75: .144/.124, 1: .209/.164, 1.25: .385/.345.
The order (- - -), (+ - +), (- - +), (+ - -) is the same at every point of the scan; at t >= 1.25 the sums no longer converge for (- - -) (exact value used) and are weak for the rest.
Boxes of 4 at x = 3, t = 1, 1.5, 2, 3 (out_box4scan.txt): (- - -) lowest each time; the ways behind it change places.

**3.6 Strict limits.** Exact (- - -) on the diamond net is a strict upper limit for the lowest over ring signs. Strict lower limits for the other ways from
stars of 5 corners (lower.py): about -1.63, -1.47, -1.63 (s = +): far below -1.29, so they do NOT prove the order. The order at x = 3 is computed, not proved.

**3.7 The point itself.** On the diamond net with all rings + the 8x8 matrix at wave vector 0 has levels +-(x-4t), because sum of n = 0.
t = .75, x = 3 is exactly 4t = x: the gap of (- - -) closes there. The question does not say so.
Ring of four at this point (ring4.py): s = -, half a square per corner: (+ - +) gains .053, (- - -) only .011: on Kelvin's net the distance for s = - would shrink from .12 to about .08. Estimate only.

## 4. How the guess did
Right: (- - -) lowest for both s; t = 0 order (last is (+ - -)); distance ~1/x^3; rings of six smaller than the distance.
Wrong: "a close race for s = +". The gain from passing through each other on one seam is there on two corners, but on a net whose seams add up
to nought it is cancelled by the paths through the neighbours: the t^2 term does not know the way to count. The next one is (+ - +), not (- - +), and the distance is 0.12-0.17, not a few hundredths.

## 5. Weak places
No proof at x = 3. The tree sums for a or c changed swing (last steps 0.1 to 0.6) and live on the Shanks step; the tensor network is the independent check (one-sided).
Ring shifts for the three interacting ways come from single rings only. Search over ring signs on the endless net only for (- - -) and period 2. Kelvin's net not done as an endless net.
First version of the single-precision sums was wrong by 1e-4 (caught by the free check); out_box6.txt is from the repaired version.
Runs were on a shared machine; no run over 20 min. Longest: tree sums at 6 corners, about 5 min per way.

## 6. Commands (OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1)
    python3 t1.py; python3 t2.py; python3 klein.py; python3 edk.py          # tests
    python3 runbox24.py; python3 runbox6.py BOX S .75 3   (BOX 0,1,2; S 1,-1); python3 box4scan.py 1,3 1.5,3 2,3 3,3 .75,6 .75,10
    python3 tree_all.py .75 3 S WAY 5,12,16   (WAY 0..3 = (---),(--+),(+--),(+-+)); for bond 24: chis 11,24
    python3 nlce.py 7; python3 nlce_int.py 6 .75 3 S; python3 scan.py .75,10 .75,8 .75,6 .75,5 .75,4 .75,3 0,3 .25,3 .5,3 1,3 1.25,3 1.5,3
    python3 diamond_free.py; python3 flux_search.py .75 3 12; python3 hexa.py .75 3; python3 high.py; python3 angle4.py; python3 ring4.py; python3 ring4high.py; python3 lower.py .75 3
prefill.py only puts free-fermion values for (- - -), s = -, n = 6 into the cache file of nlce_int.py. Boxes are listed in the order BOX = 0,1,2.
Bond 24 for (- - -), s = +: see last line of out_tree.txt.
