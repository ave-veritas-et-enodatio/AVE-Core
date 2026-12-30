# C1 blind reading (bare files only, written before page, README or commented source), started 17:08 UTC

## Objects
- Grid: Site a b c d = Fin a x Fin b x Fin c x Fin d (Torus 9). Neighbor step tsh is finRotate in each of the 4 directions (Torus 11-15): closes on itself in ALL FOUR. Direction 0 is not special in the weight.
- Link: U : Site x Fin 4 -> G (Lattice 13-14). Cell: plaq = U U U^-1 U^-1.
- Weight: exp(act), act = sum over x, mu, nu of s(tw * plaq) (Lattice 16-18), ordered pairs incl mu = nu (s(1)). Each cell counted twice, wilson has beta/2 (SU 101): total exp(-beta(1 - Re tr/n)), the textbook weight.
- torZ (Torus 23): integral of the weight over all links, product measure, with a center element z on the cells of the 0-1 plane at t = a-1, x = b-1, all y and w. a, b = sides of twisted plane; c, d = transverse.
- lone (Facts 194) = Z(1) - average over k of Z(z^k); loneShare = lone / Z(1) (OneBox 42). = share of the thermal state in which a non-zero n-ality of flux winds the box in direction 1 (length b) at time length a. NO sources, no charges.
- boxDefect (OneBox 45) = 1 - Z(2L,2L,2L,2L)/Z(L,2L,2L,2L)^2 = 1 - purity of the thermal state of a box with side 2L at temperature 1/L.
- haarSU = Haar measure of mass 1 on SU(n). phase n = exp(2 pi i/n) 1.
- GoodBoxOfFixedSize step (Explicit 92): exists l, beta0, for all beta >= beta0 exists even L > 0 with L*step(beta) <= l and defect <= 1/100. step is ANY real function; no scale setting in the code.
- physical_tension (Explicit 81): arithmetic, L a <= l implies log12/(64 l)^2 <= log12/(64L)^2/a^2. a is any positive real. No physics inside.

## Theorems
- one_box_confines: any compact 2nd countable Hausdorff group, prob. left- and inv-invariant measure, s continuous, class, s(g^-1)=s(g), z central with z^N=1, L even > 0, defect < 1/50. Concl: exists sigma>0, l0>0, for all i,j: loneShare(2^i b, b, 2^(j+4) b, 2^(j+4) b) <= exp(-sigma a b), b = 2^j l0. sigma, l0 depend on everything (group, s, L, defect); no size given.
- SU_one_box: same for SU(n), n >= 1, any real beta (also negative).
- SU3_explicit: n=3, defect <= 1/100: l0 = 64 L, sigma = log12/(64L)^2, width 16*2^j*b, time 2^i b.
- SU_strong_coupling: n>=1, 0<=beta<=1/250000, L=2 box passes by counting (4096 beta <= 0.0164). sigma,l0 depend on beta,n.
- SU_first_failure: EITHER every beta>=0 has a passing box OR there is a first beta_c>0 where none passes. Which one is not said. Continuity + defect 0 at beta 0. "No box passes" is not "color let go".
- color_held_if_good_box: kappa and beta0 before for all beta, but l0 after beta and NO bound on l0*step(beta) in the statement (the proof has l0 = 64L, so l0*step <= 64 l, but it is dropped).

## Not said
Not two sources; no endless grid (boxes grow, no limit is taken); not all distances (only 2^j l0; nothing between L and 64L); time only 2^i b with i>=0; width grows as 2^(j+4) b, 4^j; same lower bound on mean stored energy per length, not the same pull; no upper bound; no fine-grid limit; energy statement needs i to infinity, not taken here.

## Attack
- n=1: z=1, loneShare = 0: true, empty. n=1 defect 0 at all beta (first alternative of first_failure holds trivially).
- Trivial phase: one_box_confines permits z=1: empty for that z. For SU(n) phase has order n: not empty for n>=2.
- L=2: allowed, box 2x4x4x4 and 4^4; 2-periodic links distinct, cells not degenerate.
- beta<0: theorem holds since even lengths only need symmetric transfer kernel. Harmless; unphysical.
- Does constant eat bound? At i=j=0 bound is 1/(4n), trivial ceiling 1-1/n: not empty for n>=2 and gets sharper with area. Coulomb phase would violate it (flux spreads in the wide box, share goes to 1-1/n): so it discriminates.
- silly step: step=beta (or |beta|+1) makes GoodBox FALSE (L>=2). step(beta) = 1/L(beta) makes GoodBox TRUE as soon as each large beta has some passing box, of any size: "fixed size" then says nothing. The theorem stays true but kappa is in units of that silly step. Only the real spacing gives the physical reading; code neither defines nor demands it.
- Recursion: D(2l) <= 50 D(l)^2 is Scales.D_double (not Recursion), under D(l) <= 1/50 and l even. Recursion has the pieces. At D = 1/50 exactly nothing shrinks.
- strength: sigma L^2 = 6.1e-4; for L a = 1.5 fm about 9 N against 1.5e5 N.
- fixed L, beta to infinity: free gluons give defect 1 - 4e-12: any fixed L fails on fine grids.
- mirror: s(g^-1)=s(g), one-cell weights, same weight in all four directions are hypotheses.
