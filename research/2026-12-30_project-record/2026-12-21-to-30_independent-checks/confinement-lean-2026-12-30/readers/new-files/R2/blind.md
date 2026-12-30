# R2 blind view (written before the note and the doc comments were opened)
Read: Lattice, Torus, Slices, Facts, OneBox, PairSU, Gap, Explicit, SU, Strong with comments stripped; statements and the last proofs of LongChain, EverySignal, EveryPair, Critical.

1. Pair. Box a x l x w x w, a = separation axis, l = side the two loops wrap (time), w = the two cross sides.
   l = 2^j l0, w = 2^(j+4) l = 16 l^2 / l0, a = 2^(i+2) l. l0 = 2*2^m*L (64 L for n = 3 at 1 percent). 0 < R <= a/2.
   So: a is free (any doubling), l has one value per j, w is locked to l (quadratic). Not in it: w to infinity at fixed l; other l; a < 4 l; R = 0 with sideways distance. R is distance along one axis only.
   sigma does not depend on i, j, R. Bound 12 n^2 exp(-sigma R l), trivial bound is n^2. So it speaks only when sigma R l > log 12. n = 3: only when R l > (64 L)^2. "Every distance" is true as written, but at R = 1, j = 0 it says corr <= about 108 where 9 is free.
   For fixed R take j large: -log corr / l >= sigma R - log(108)/l, so in the limit of the growing boxes every R >= 1 gets sigma R. That is a real gain.
   In ONE box it is a free energy at time l with a cost log(12 n^2)/l, not the lowest energy.
2. pair_energy: plain logs. Needs x > 0. For beta > 0 that is true (trace of a positive operator in the l direction) but not in Lean. At beta = 0 corr = 0.
3. Gap. Box M^4, M = 2^(k+1) L, 0 < t <= M/2. F, H = any continuous real function of ALL space links of one slice (gauge-invariant or not). No time links, no signal over several slices. Constant 4 MF MH, trivial is 1 MF MH, so it speaks only for t > 2 L (needs M >= 8 L). Rate log 2 / L (at 1 percent). Uniform in M, so passes to an endless grid along M = 2^k L.
4. uniform_turn_is_central: h' left side is the inverse of h left side. So h' says P^-1 w^-1 = w' P^-1 for all P, which IS "w is central". The a's and b's do no work. h alone allows any w (a1 = w, rest 1). One cell. Conclusion "central", not "a third". Better: read the cell by its trace (what a light reading sees): tr(turned) = c tr(cell) for all links gives c^n = 1. To prove in Lean.
5. Empty truth: box_passes route gives defect <= 4096 beta, so beta = 1/409600, L = 2 gives exactly 1/100. To test.
