# WORK (blind reader 'foams': parts 3, 4, 5 and fairness)

## Guess before any sum, Sun Dec 27 11:13:52 UTC 2026
Readings: Q = as in the scripts of the work before (exclusion and (- - +): plain +-1 round an odd wall; the two ways with a plus between corners: +-i). N = the other way round. P = plain signs for everybody.
- Tree at price 3: exclusion -1.2551; I expect (+ - +) near -1.10, (- - +) near -1.03, (+ - -) near -0.95 (from the F-list's hints).
- Part 3 (120-cell, Q): exclusion lowest, lead some 0.15 to 0.19 at price 3 and some 0.025 at price 6. Next is (+ - +).
- Part 4 (N): exclusion still lowest, lead shrinks to about 0.10 to 0.13 at price 3, 0.02 at price 6. A five-sided wall comes in at 1/x^4, with a t^3 and a t piece, too weak to turn 6/x^3.
- Reading P: in between.
- Part 5 (Weaire-Phelan): same picture as the 120-cell within 0.01 to 0.02.
- Carrying the spin: Levi-Civita (straight carrying) against a left-turning frame: changes in the third decimal or less (the carrying turns by only 15.5 degrees a seam, and a wall's defect is 7.4 degrees).
- Quarter form: hop a->b i u, back -i u, pair i u M(n)[e_a p_b - e_b p_a] is NOT independent of the drawing (turning the arrow and u both leaves the pair with the wrong sign). The form with PLUS between the two halves is independent. Expect the test to show it.
- Pieces up to five seams: at price 3 probably off by 0.02 to 0.05 for exclusion, too high (less deep) for all; rivals less since they fluctuate less.
- slip: numpy integer overflow in my mod-2 solver, first run stopped; mended.

## Sums, exclusion (exact) Sun Dec 27 11:22:27 UTC 2026
- quad.py: tests met: tree -1.2551215, box of four -1.5718778 (best signs).
- 120-cell built from the icosahedral turnings: 600 corners, 1200 seams (15.52 deg), 720 walls. Three ways to carry a spin: left frame (no turn round a wall), middle (straight carrying, 7.356 deg round a wall), right frame.
- sym120.py + scan64.txt: all 64 sign patterns that repeat over the 120 turnings. (Slip while testing: slow full matrix 2400x2400, went to the symmetric way.)
- full 2400x2400 matrix (scipy) agrees with sym120: -1.3213898 (middle, all walls +, price 3). Slips: numpy's own solver hung on it for 5 min (stopped, own pid 17599); the imaginary-time tree code (tree.py) works but is slow, five states a seam give only -1.170; replaced by a lowest-state search on the tree (btree.py).
- btree.py (Sun Dec 27 11:37:22 UTC 2026): endless tree as a lowest-state search with D states a seam. Exclusion price 3: D=5 -1.17088, 11 -1.24898, 16 -1.25133 (exact -1.25512). Slip: with states picked by weight alone it stuck at -1.172 (never found the two-end states); now a fixed number for each charge.
- ring.py: one wall in the endless tree, corners with two branches each, blocks. Bare wall agrees with the quadratic sums to 5e-6. Two slips found by such checks: blocks could not grow (stuck 0.3 too high) until a little of the seam moves was mixed in; the row's minus signs left out the branches (0.8 too high).
- ring.py test with exclusion, price 3, D=11, K=120, chi=240 (Sun Dec 27 11:54:33 UTC 2026): E(+) -12.160751, E(-) -12.070773, E(i) -12.116624. Written as A + b1 cos f + b2 cos 2f: b1 = -0.04499 (exact -0.04541), b2 = +0.00043 (exact +0.00042), A = the wall-less line (exact: to 1e-6). The blocks meet the exact one-wall numbers to 0.0005. K=60 gave b1 -0.0461.
- nlce.py (open pieces): slip, right half's matrix was turned over (0.012 too high from three seams on); found against quadratic sums, mended.
- wp.py, wp2.py (exclusion exact, price 3, plain, all walls +): Weaire-Phelan straight seams -1.3136, seams bent to exact tetrahedral corners -1.3147 (tree with these angles -1.25477 / -1.25512); quarter for exclusion: -1.2576 / -1.2582. Price 6: -0.66041 / -0.66055; with the quarter -0.6556 / -0.6557. k-mesh 2 against 3: 0.0003.
- One wall in the endless tree, price 3, K=120 (E(+), E(-)): exclusion -12.16075/-12.07077; (+ - +) -10.20121/-10.22335; (- - +) -9.36138/-9.33134; (+ - -) -8.60067/-8.61113. Sign part per wall: 0.0450, 0.0111, 0.0150, 0.0052. The ways with a plus between corners like the OTHER sign round a five-sided wall.
- Same at price 6 (K=80): 0.00447 (exact 0.00447), (+ - +) 0.00135, (- - +) 0.00287.
- line8.py: part of a wall that does not hang on its sign, from rings of 8 against 5: exclusion -0.0027 (true value 0), (+ - +) -0.0028, (- - +) -0.0015: nothing beyond the cut-off error, so 0 +- 0.002.
- six.py: six-sided wall, sign part: exclusion 0.0157, (+ - +) 0.0030.
- greedy.py: exclusion WITH the quarter, best way round found: 120-cell -1.2601 (price 3), -0.65569 (price 6); Weaire-Phelan -1.2623.
- quarter on a rival wall, (+ - +): E(i) lies 0.0004 above the mean of + and -: nothing.
- Point noticed ($(date)): an open piece from three seams on DOES depend on how its corners are turned against each other round a seam (path of five corners, exclusion, price 3: -2.57331 flat, -2.57193 staggered). The endless tree of exclusion does not (120-cell's, Weaire-Phelan's and the staggered one all -1.255122), because three seams at tetrahedral angles add up to minus the fourth. To be checked for the rivals.
- The rivals' endless trees do not hang on the turning round the seams either (twist.py: same to 1e-6 for 0, 90, 180 degrees).
- bare2.py: bare flat wall less its own FLAT pieces, sign part at price 3: exclusion 0.0608, (+ - +) 0.0174, (- - +) 0.0352, (+ - -) 0.0132; in the endless tree only 0.0450, 0.0111, 0.0150, 0.0052. So a bare wall brings a third to 2.5 times too much. Slip on the way: I first took staggered pieces off a flat wall, which left a false part without a sign.
- nl120.py, exclusion on the 120-cell itself, all pieces: price 3 up to 3,4,5,6 seams -1.25621, -1.25489, -1.32735, -1.30243; exact -1.32139. Price 6: -0.65562 (4), -0.66146 (5), -0.66094 (6); exact -0.66117. Seven seams not finished in 110 s, dropped.
- runnl.py (staggered pieces) stopped half way, replaced by pieces.py with the 120-cell's own turnings.
- Endless trees with 16 states a seam: price 3 (+ - +) -1.10767, (- - +) -1.03101, (+ - -) -0.96600; price 6 (+ - +) -0.63081 (11 states: -0.63041; pieces up to four seams -0.63112).
- pieces.py on the 120-cell's own pieces, price 3, sums to 1,2,3,4 seams: (+ - +) -1.298,-1.051,-1.135,-1.102; (- - +) -1.365,-0.824,-1.184,-0.911; (+ - -) -1.373,-0.653,-1.258,-0.676. The last two swing without settling. At price 6 they settle: (+ - +) -0.6311, (- - +) -0.6109, (+ - -) -0.592.
- drawing.py: quarter with PLUS between the halves of the pair: same level however the seams are drawn; with MINUS (copying the plain formula): changes by 0.003 a corner on 54 corners. So that form is no Hamiltonian of the net.
- costly.py: a costly end, signs plus or minus only: one five-sided wall brings (A t^3 + B t)/x^4 for exclusion and (- - +), but only |A t^3 - B t|/x^4 for the two ways with a plus between corners (and they want the other sign round the wall). Fitted A = 5.4433 = 20 sqrt6/9, B = 6.1237 = 5 sqrt6/2 (120-cell's walls, straight carrying; read off numbers, not derived). Each corner has 6/5 of a wall. With positrons of the other sign (s=-1): nothing, and that is proved: trading electron and positron turns the sign of every seam, so a wall with an odd number of sides can't tell + from -.
- small.py: smaller closed spaces with nothing but five-sided walls (the 120-cell folded), exclusion, price 3: 5 corners -1.0918, 25: -1.3061, 60: -1.2903, 100: -1.3180, 150: -1.32079, 300: -1.321390, 600: -1.321390. So 600 is far big enough; five or 25 corners are not a stand-in.
- 20 states a seam, exclusion, price 3: tree -1.25190 (exact -1.25512).
- Seen by accident in a process list: names and switches of other people's running programs (treeg.py, all5d.py, strong.py, queue6.sh). No numbers, nothing opened.
- 20 states a seam: (+ - +) price 3 tree -1.11020 (16: -1.10767). Exclusion's remaining error at 11/16/20 states: 0.0061/0.0038/0.0032. So I take -1.113 +- 0.003 for (+ - +), -1.035 +- 0.004 for (- - +), -0.971 +- 0.005 for (+ - -). These trees are states one can write down, so each printed number should lie above the true one.

## Results (energy a corner, pair = 1; rivals = tree + 1.2 x one wall + about -6 x (one wall)^2 for the walls together, a factor taken from exclusion)
120-cell, step 0.75, straight carrying, best signs, positrons s=+1 best for every way
| reading | exclusion | (+ - +) | (- - +) | (+ - -) | lead |
|---|---|---|---|---|---|
| Q price 3 (quarter as in the scripts) | -1.32139 exact | -1.114(4) | -1.054(5) | -0.971(5) | 0.207(4) |
| N price 3 (other way round) | -1.2601 best found | -1.127(4) | -1.035(5) | -0.978(6) | 0.133(5) |
| P price 3 (plain for all) | -1.32139 exact | -1.127(4) | -1.054(5) | -0.978(6) | 0.194(4) |
| Q price 6 | -0.66117 | -0.6312(4) | -0.6148(8) | -0.5935(10) | 0.0300(4) |
| N price 6 | -0.65569 | -0.6327(4) | -0.6113(6) | -0.5941(10) | 0.0230(5) |
| P price 6 | -0.66117 | -0.6327(4) | -0.6148(8) | -0.5941(10) | 0.0284(5) |
Weaire-Phelan price 3 (straight / bent seams): exclusion plain -1.3136 / -1.3147, with quarter -1.2623 best found (straight); (+ - +) plain -1.1255(40), with quarter -1.1135(40). Leads Q 0.20, N 0.137, P 0.188. Price 6: 0.029, 0.023, 0.028.
Left or right frame in place of straight carrying: exclusion -1.30966 (price 3), -0.66035 (price 6): 0.012 and 0.0008 less; order of the ways unchanged.
- pieces.py, (+ - +), price 3, up to five seams: -1.13704 (open pieces -1.11620, walls -0.02084). My own number -1.127, so five seams lie about 0.01 too deep, of which 0.0075 is the bare wall's excess. Sun Dec 27 12:58:26 UTC 2026
- pieces.py, price 3, up to five seams on the 120-cell: (- - +) -1.18031 (my number -1.055), (+ - -) -1.30828 (my number -0.978). Orders 1 to 5: +-0.54, 0.36, 0.27, 0.27 and 0.72, 0.61, 0.58, 0.63: no settling. Read as it stands, a five-seam sum would put the WORST way second, and without the quarter even lowest (exclusion there -1.260).
- greedy.py, Weaire-Phelan, price 6, exclusion with the quarter: -0.65577 best found.
- Compared with my guess: the lead at price 3 is larger than guessed in Q (0.207, guess 0.15 to 0.19); carrying the spin matters more (0.012, guess third decimal); five seams err to the deep side, guess was the shallow side. Order of the ways as guessed.
- Not done: a cluster of two walls for a rival (its many-wall part, 0.001 to 0.004, is scaled from exclusion); a rival worked on the closed 120-cell itself; seven seams; Weaire-Phelan with minus six-sided walls. Nothing stepped in time in the numbers used (a first tree code in imaginary time was dropped). End Sun Dec 27 13:22:34 UTC 2026
