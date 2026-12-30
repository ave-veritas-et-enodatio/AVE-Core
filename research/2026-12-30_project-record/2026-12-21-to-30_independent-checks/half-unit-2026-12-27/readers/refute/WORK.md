# Skeptic's work, folder run/refute

## Guess before any machine sum, Sun Dec 27 01:31:05 UTC 2026
Set-up by hand: at a corner a crossing over seam e is X_e = c0 tx - s ty (n_e.sigma) (t = parity of ends, sigma = half unit,
c0 = cos phi/2, s = sin phi/2). X_e = u_e.Gamma, four anticommuting Gammas, u_e = (c0, -s n_e), overlap c = u_e.u_f = 1-(4/3)s^2.
- (i) Trade word (X_2 X_3 X_1)^2, real part 1 - 2 det(Gram of the three u) = -1+6c^2-4c^3. Zero at c = 1/2, i.e. cos phi = 1/4. I expect this holds.
- (ii) Fourth order by hand: words T_f T_e T_f T_e = -1 and T_e T_f T_f T_e = +1 cancel, left over is +g^2/(4x^3), g=4 -> 4/x^3 at any U. I expect this holds.
  BUT the same word count holds for unlike ends of ONE kind (12 of 16 pairings): +3/x^3 per pair of neighbouring seams already at K=1.
  So "for one kind no rule is needed" should FAIL for the vacuum (18/x^3 per corner = 0.67 at x=3, against a sea of -1.2).
  And a cost between two ALIKE only, with the minus between unlike, should stay harmless for any number of kinds (each kind stays by itself in fixed ring signs).
- "No sign at 120 deg, very many kinds" is the same Majorana problem as "0 deg with the minus": one Majorana per corner. Pairs should win at leading order (provable:
  A antisymmetric, A^2=-1, supported on the net, two corners share at most one neighbour => one entry per row).
- (iii) Ends only: L^-7 and exact nothing for k,-k should hold. With pairs flickering I expect it to FAIL: generic force between alike ones ~ k^2/L^3 = L^-5, and k,-k notice each other.
- (iv) jump near 20-26 deg: expect it holds to a degree. The labels of the positron's sign look swapped between readers 2 and 3 (-1.204/-1.289 against -1.290 for t'=+t).
- (v) hands: 120 deg exact; delta^2 off it holds for non-degenerate levels; where ring patterns lie level at 120 a first-order (delta) split is possible.
- (vi) 5b, 5c: expect to hold; 5b needs the full turning symmetry of the four voxels (any unlike push splits the pair).

## Log
- (i) trade.py/.out: explicit forward/back words with explicit half units at all four corners. Formula, zero at 75.52/284.48, clean only 120/240, any three directions (2000 random, 1e-15), star levels 2cos((+-w+360k)/6), marks/hands/bystander no effect: HOLDS.
- star2.py: two seams at one corner, exact. x^3*(E-E_minus): plus only between kinds 2.006 (no spin, x=20), as hand (2). But plus among ALL unlike ends of ONE kind with spin: 5.718 (x=20), 5.752 (x=40).
  So one kind with plus among its own unlike ends pays 5.76/x^3 per pair of neighbouring seams, more than a second kind (4/x^3). My guess 3/x^3 was wrong (forgot the exchange terms), direction right.
- mf.py, mf1.py: own mean field (4 Majoranas a corner): diamond, 120 deg, x=3: -1.2901 for t'=+t in the all-real form t c+c + t' d+d + c+ (n.s) d+, -1.2043 for t'=-t.
  Reader 2 calls -1.204 "with the electron's sign", reader 3 calls -1.290 "t'=+t": the two labels in the pack are opposite.
- mf2/mf3 (random starts, 8-corner cell, 24 starts an angle; prim cell): diamond x=3: pairs win up to 20-22 deg (t'=+t), 26-28 (t'=-t); x=6 between 20 and 26; above it all-alike, up to 180. Same numbers as reader 3 (0.756 at 60, 1.127 at 90, 0.866-0.868 at 180). HOLDS.
- two_diamond.py: SLIP: first version counted pairs (i,j) half, gave -10.27; put right: see .out. (sqrt2 step for two alike assumed; with step 1 the numbers and the -6t change, to -7t.)
- flick1d*.py, flick_pt.py: ring, fermion form at fixed ring sign, two alike allowed at a corner. Ends only: k,-k exactly 0; 0,k falls as L^-5 (1D twin of the L^-7).
  Pairs flickering, exact second order in the pair strength up to L=40: k,-k is NOT nought, shift falls with power 4.27, 4.11, 3.87, 3.62, 3.46, 3.32, 3.20 -> 3, the ordinary law (k^2/L). Control "never two alike": 1e-14.
  So the exact nothing for k,-k and the L^-7 belong to ends only. In three dimensions the ordinary law for two alike with pairs on is k^2/L^3 = L^-5.
- many_alike.py: 3 alike -36.37, -39.32 (L=3,4) *L^-7; 4 alike -0.2328, -0.0253: reader 2's numbers hold (ends only, sqrt2 step).
- star2/star4: ONE kind, plus among its own unlike ends: star of 4 seams at x=3: -2.541 (minus) against -2.097 (plus), -2.068 (plus, cost 5), -2.031 (room for one). So for the vacuum of one kind the rule is NOT free.
- square.py: a ring of four with strength 1/sqrt2 each also fills sum w^2=1. Kelvin's corners HAVE rings of four, so there the pairs tie with squares at leading order; x=6: -0.1655 (pairs) vs -0.1644; x=3: -0.3246 vs -0.3166. Pairs still win, by 1-3 percent.
- voxel.py, quarter.py: 5b, 5c hold (16 of 4096, 8 of each hand; only wall pair: 0). Split for unlike phases is |eps vector|/sqrt3 (0.58 to 1.15 eps), not one number.
  Half unit always turned FORWARD (no back when odd) at 120: +1 one way round the trio, -1 the other. So "back when odd" is needed.
- k5.py: reader 1's five-corner numbers for hands reproduced (0.31 dphi^2; 9.66e-3 at 110; 3.59e-2 at 100).
- lot.py: trade by lot numbers hold; many-kinds depth lost at 20 deg 5.2+-0.6 (corner), 2.8+-0.2 (seam) percent.
  Hands by lot in the many-kinds vacuum: NO change at any angle (120,110,100,90,60), to 1e-5. By hand: turning a hand is Gamma_i -> -Gamma_i (i=1..3) at that corner, a mirror in the four Majoranas, which leaves the split problem as it is; only the parity bookkeeping of that corner turns over.
- boundK.py: no moving bound pair of two alike at U=0 for 216 total momenta (none >0.01 below its own continuum). Claim "no bound state" survives; its proof as given (level above N(-4t)) covers only the net without turned rings.
- room1.py: room for one, very many kinds: -0.8123/-0.8095, one electron 1.267/1.240, neighbours gain 0.342/0.264: HOLDS. Missed: only neighbours (+0.26) and corners of the other sort (+0.066) pull; two on corners of the SAME sort push (-0.05 to -0.10).
- twocorner.out: x=3, t'=+t: 66/67 to 155/156 deg: HOLDS.
- ringsign2.py: for t'=-t (all-real form; reader 2's -1.204) the plain net of ring signs is NOT the lowest at 120 deg: a pattern in the 8-corner cell with half of the six-rings turned gives -1.206304 (mesh 8) against -1.204311 (mesh 16); x=6: -0.646627 against -0.646602. For t'=+t plain is lowest (-1.290138).
- commute.py: two alike allowed at a corner, minus between kinds, 120 deg: all crossings of different kinds commute to 0.0. So a cost between two ALIKE only is harmless for any number of kinds, exactly. With plus they anticommute exactly.
- kflat.py: flat Kelvin corners: mean w 0.9786, loss 4.0-4.3 percent at 120: HOLDS.
- trade_ring.py: 2c^2-1 and -1+6c^2-4c^3 as levels' real parts: HOLDS.
- 3 deg per component on seam directions: mean -0.984: HOLDS.
- k5free2.py (Sun Dec 27 02:14:02 UTC 2026): SLIP of mine: first took the wrong sense of carriage on the five corners (eta=+1); eta=-1 gives reader 3's -3.9396/-3.8785/-8.8257 exactly. First k5run.out is therefore void; stopped (my own two pids, found by the open output file). New run k5run2.out.
- k5room.py: reader 1's room-for-one vacuum on five corners reproduced to 1e-6: -4.622297/-4.553778 belong to t'=-t in the all-real form, -4.762819/-4.782628 to t'=+t.
  So readers 1 and 2 use "with the electron's sign" for what reader 3 calls t'=-t.
- kelvin.py: jump between 16 and 18 (x=3,+), about 18 (x=6,+), above 20 for t'=-t: agrees with reader 3; search with 40 starts missed the best even pattern at 24-26 deg, so not pinned closer.
- onekind_net.py: CORRECTION of my "5.76 per pair of neighbouring seams": that number held two own-seam parts. Split: per pair of neighbouring seams 2.6 (t' raw +) / 3.35 (t' raw -), per own seam +1.57 / -0.68, all /x^3.
  Per corner of the net (6 neighbouring pairs, 2 seams): about 18.8/x^3 for both signs (my guess before the sums: 18). At x=3 0.70 against a sea of -1.2 to -1.3 (series no longer good there), x=6 0.087 against -0.65.
  So one kind with plus among its own unlike ends pays about 0.8 of what a second kind with plus costs (24/x^3).
- k5run3.out (at most 6 ends, torsion-free, x=3, t'=+t): four classes of ring signs. 120: two and two level. 108: class A -3.5356, D -3.5311, B -3.5269, C -3.5243. 137: C -3.51671, D -3.51662, A -3.51653, B -3.4916.
  So the two outer crossings near 107 and 137 hold, but the lowest class INSIDE changes from A (below 120) to C (at 137): "keeps its ring signs" is true only up to that swap.
- Not finished: k5run3 beyond 137, two corners at x=6 (time), the one-frame five-corner window, the bigger net with one kind.
## Verdict in short
Trade formula, clean angle, 5b/5c, L^-7 and L^-3 (ends only), many-kinds sums, jump angles, hands at 120, numbers by lot: could not be refuted.
Fail or need words: "for one kind no rule is needed" (vacuum), "a mere cost is not harmless" (true between unlike, false between two alike), k,-k notice nothing (ends only), L^-7 with pairs on (ordinary law instead),
"two electrons attract" in room for one (only on opposite sorts of corner), sea -1.204 (plain ring signs not lowest for that positron sign), labels of the positron's sign opposite between readers 1+2 and 3.
Sun Dec 27 02:36:38 UTC 2026
