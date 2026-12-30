# Blind note, written before opening the author's program, printout or result.md
(Only SHEET2.md read. Papers read: Kikukawa and Usui 1005.3751, Creutz hep-lat/9905024. Known from memory: Osterwalder and Seiler 1978, Luscher 1977, Menotti and Pelissetto 1987, Luscher and Weisz 1984, Jaffe and Janssens 1506.04197.)

Notation: D = on-site part - sum over links of h(d), h(d) = w (r - d.g)/2, d = unit vector of the hop, g = four hermitian spin matrices, g0 along time. G = D^-1. Mirror R: t goes to -t (or 2c - t).

## What must be true (free electron net)
1. Reflection: antilinear, R psi_x = psibar_Rx g0, R psibar_x = g0 psi_Rx. The sign is common to both, because doing R twice has to give back the start.
2. The test: <R(F) F> not below nought for EVERY F made of fields in the whole half t > c. For free electrons that is two one-electron tests, which together are enough for any number of electrons (Wick, Gram determinants):
   electron:  M1(x,y) =  g0 G(Rx, y) >= 0, x and y over the whole half
   opposite:  M2(x,y) = -[G(y, Rx) g0]^T >= 0, same half, SAME overall sign.
   With a rule that has a charge mirror (h(-d)^T = C h(d) C^-1) M2 is M1 seen through C, so one test suffices. For a rule with other spin factors it must be tested apart.
   Blocks x,y with x not equal y are needed: only the block x = y is not enough.
3. If each source is taken in one repeat only: G over repeats = sum_j lam_j^n v_j s_j v_j^+. If the v_j are independent on ONE repeat, positivity on one repeat gives all s_j > 0 and forbids pairs lam, lam*. So one repeat suffices if all its places and all cross blocks are in.
4. Enough (sufficient): fields split into two halves, crossing links make up sum of R(C)C with weights not below nought. For links x to Ry crossing: kernel  -g0 h(x - Ry) >= 0 as a matrix over crossing places. Straight links x to Rx only: w (1 - r g0)/2 >= 0, that is w >= 0 and |r| <= 1 (r real). What is in the inside of the half (weights, mass, negative or huge) does not matter at all.
   So on random points the question is ONLY which links cross the mirror. If links come from the Voronoi cells of a mirror-symmetric set, the mirror plane is a wall of cells: faces between x and Ry (y not x) have area nought. Only straight links cross. Then B is a theorem, not a finding of a sample. If slantwise links cross (a distance rule, or equal weights for all neighbors) it is NOT covered.
   In a time ring there are two mirrors; the second has the other sign unless the ring is antiperiodic for the electron. In endless time no such trouble.
5. ONE clean mirror per repeat is enough in endless time: positivity about mirror B makes the transfer over a repeat hermitian on a good state space: all lam real, all chances >= 0. If the other mirror A is unclean lam may be negative, then two repeats together are clean (lam^2). Test this.
6. The vacuum needs no separate test: bounded G plus positivity gives |lam| <= 1 for all states (OS). Many-electron levels are products of the one-electron ones, all |lam_j| < 1.
7. Reflection through places (Luscher, Creutz): works for cubic Wilson r = 1 since the links up carry (1 - g0)/2 and links down (1 + g0)/2, so each half touches only its own two of the four parts of the mirror layer, and the mirror layer's own matrix must be positive. For |r| < 1 fails through places but passes through links: level lam < 0 (time double), T^2 clean.

## C, mirror part z
Integrate z out: kernel between halves = -(sum w B a)^+ g0 (1/m_z)(sum w B a), B_x = r - u_x.g, u_x from z to x. If all B_x have range in one spin half (straight links, r = 1): clean. If two or more slants: range spans all four parts and g0 has both signs: unclean. So C is not about "on the mirror" but about slantwise links with their own spin. Cubic Wilson grid is the counter-case: it has parts on the mirror and is clean.

## A, the 24 links (D4, links (+-1,+-1,0,0)/sqrt2, time along a cube edge)
Let C = cos p1 + cos p2 + cos p3, X = cos p0 (X = cosh E on a level). P = M^2 + s^2 = a X^2 + b X + c,
  a = 16 w^2 [ (r^2 - 1/2) C^2 + (1/2) sum sin^2 p_i ]   (w with the 1/2 in it).
(i) Sum rule. Tr g0 G at time t: numerator -i s0 is of degree 1 in lam, P of degree 2, so sum over levels of Tr(g0 R_j) = 0 (value just after t = 0, odd in t). So with g0 as the mirror's spin one level is always below nought, for every r, every mass, also a mass or r turned by g5, wherever a is not 0. No scan needed.
(ii) At waves with C = 0: M does not depend on p0, P = M^2 + 8 w^2 sum sin^2 p_i (X + c_i)^2 > 0 for all real X, so the two levels are a complex pair for EVERY r. No other choice of the mirror's spin can mend that. This closes A for all "alike" nearest-link rules with four spin parts and time along a cube edge.
(iii) "Alike" really leaves only r: the matrices commuting with the turns that keep a link fixed are 1, d.g, g5, d.g g5; the last is a rescale of left and right, g5 a turn of the mass.
(iv) Every mirror that maps D4 on itself holds places (R maps origin to 2c n/n^2, must be in D4: gives c whole for (1,0,0,0), (1,1,0,0); even for (1,1,1,1), always a filled layer). So no clean mirror through links exists; that is why a fold (a layer twice) is needed there.
(v) What would work with nearest links: one level needs sum over up-links w_d (S_d) e^{ip.d} of rank 2 for all p. In Minkowski words (r_d, v_d) null and mutually orthogonal, so parallel: ALL up-links must carry the same spin matrix (1 - g0). So: 12 slantwise links carry pure time spin (1 -+ g0)/2, the 12 in-layer links their own (r - d.g)/2. One level per wave, lam = real, sign of C (a relabeling, two layers clean), passes through places. Price: time is singled out, so "24 alike" is given up. Predicts pace error O(1)(p link)^2 since s_i now anisotropic. To be tested.
(vi) A rule that keeps all 24 alike: let hops go further, D = (c + G_cont sampled on the D4 places)^-1. G_cont is clean for any half space, so sampling is clean by construction (sources off the mirror layer), full 24-fold symmetry kept, levels exactly those of the smooth law, pace error NOUGHT. c > 0 makes {g5, D^-1} = 2c g5 for mass 0 (Ginsparg and Wilson 1982, "perfect" rules) so no doubles. Must test: do hops of D fade fast, how much sits outside the 24. If so, "covers every rule that treats the 24 alike" is false without "hops to nearest neighbors only", and no fold is needed for free waves. With light tied on: not shown (Kikukawa and Usui leave it open for overlap too).
(vii) The unclean level is at the link scale: at p = 0, m = 0, r = 1: cosh E2 = (r^2+1/2)/(r^2-1/2) = 3, E2 = 1.763 per layer. As in improved actions (Luscher and Weisz) long waves have a clean level of their own. So "unsound" is a statement on waves near the link, find from which wave on levels turn complex.

## Guesses before running
plain cubic r=1: clean. D4 any r: fails. Random points Voronoi: clean for any inside weights, |r|<=1; fails for r>1, for negative straight weight. Distance rule with slantwise crossing links: may fail. Part on mirror: fails with slants, passes with straight links or with time spin.

---
Added after opening the program (20:48 UTC): sign convention. With exp(-psibar D psi) both tests carry one common extra minus: electron -g0 G(Rx,y), opposite +[G(y,Rx) g0]. The author's "chance" is the second. Everything above the line is as written at 20:41 UTC.
