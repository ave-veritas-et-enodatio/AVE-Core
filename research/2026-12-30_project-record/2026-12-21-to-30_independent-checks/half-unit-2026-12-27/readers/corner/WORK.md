# Part 2 (corner), blind reader. Started; guess written Sun Dec 27 00:10:48 UTC 2026, before any machine sum

## Hand work done before any machine sum
Algebra. At one corner, let P=+-1 be the parity of the ends (even/odd), tau_z=P, sigma = half unit. A crossing of seam e acts there as
A_e = cos(phi/2) tau_x - sin(phi/2) tau_y (n_e.sigma) (forward if even, back if odd). A_e^2=1 and
{A_e,A_f}=2[cos^2(phi/2)+sin^2(phi/2) n_e.n_f] = 2[c^2 - s^2/3] for tetrahedral corners -> 0 exactly at phi=120 deg (tan^2(phi/2)=3).
So at the clean angle W_e = X_e A_(u,e) A_(v,e): W_e^2=1, W's on seams that share ONE corner anticommute, others commute.
(Convention 1, the +-i per crossing, only multiplies by a phase that follows the charge; on nets with even rings it can be gauged away.)
Write W_e = i g_u g_v with one Majorana g_v per corner (ring signs = signs per seam). H = sum_e (i g_u g_v)(b+_u b_v + pairs) + price.
f_(v,s) = g_v b_(v,s): fermions at different corners ALWAYS; at one corner they have whatever algebra the b's have there.
 (R) Room for one: only |0>,|s> at a corner -> matrix elements identical to fermions f with "never two at one corner" (infinite repulsion). Exact for all numbers, all levels,
     ring sign by ring sign. It is NOT the free-fermion spectrum.
 (A) Two alike, N electrons, ends only: extra state D_v (two at v) couples to sum_seams psi(v,u_e): for orbitals i,j of the step matrix this is
     sqrt2-ish * (eps_i - eps_j) phi_i(v) phi_j(v). So orbitals of the same energy (k and -k: total momentum nought) notice NOTHING, exactly;
     else second order (eps_i-eps_j)^2/M ~ L^-4 * L^-3 = L^-7 (3 dim).
 (B) No bound state for U>=0: Perron-Frobenius, signs can only raise the level: E_N >= boson level at U=0 = N*eps_min. Any ring signs, any N (ends only).
 (P) "plus" for unlike: the pair at one corner couples to the triplet m=0, no longer to the singlet; the singlet gets a hard core; breaks turning (m=0 only) unless two alike are allowed as well.
     Singlet at rest pair: shift ~ 1/L^3 (contact). Triplet: like (A), L^-7, nought for total momentum nought.
 (2b) Two pairs, kinds a on e, b on f, sharing a corner. Per seam and kind 4 pair states (2 spins x 2 ways), second order -4/(2x) = -2/x per seam = -4/x per corner, same for every rule.
     4th order, cross term of (a on e, b on f): renormalisation +4/x^3, four paths -1/x^3 each if everything commutes. minus between all unlike: total 0.
     no sign: two paths change sign, paths cancel, total +4/x^3 -- whatever U is, since the paths cancel. room for one: +4/x^3 too.
     minus with cost U: 4U/(x^3(4x+U)). Same seam, two kinds: no sign/no cost 0; cost U: 4U/(x^3(2x+U)); room for one 4/x^3.
     Per corner: no sign +24 Nf(Nf-1)/x^3; + cost: further +4U/(2x+U) Nf(Nf-1)/x^3; room for one 28 Nf(Nf-1)/x^3; minus 0.
     Very many kinds: sum over kinds S_e becomes a number; W_e in a state of the Majoranas; E/Nf = min over reachable w_e=<i g_u g_v> of E_1[w] (one kind, bosons between corners).
     sum_(e at v) w_e^2 <= 1 (four anticommuting W). So E/Nf per corner -> about -1/x (dimers w=1,0,0,0) against -4/x with the minus. 
     In that vacuum the c-number w_e carries no sign for a trade: electron = boson b, the minus has gone into g, which costs ~Nf. 
## GUESS (before machine)
1. One kind: rule at corner harmless; alike differences L^-7 (0 at total momentum 0), unlike L^-3; no bound state for U>=0; bound only for U below about -6.5 t.
2. Many kinds: minus lowest, by factor ~4 at large x; no sign: vacuum pairs up seams (dimers) or 4-rings; cost U fixed: energy per kind falls to 0 like Nf^(-1/3); room for one like Nf^(-1/2).
   Electron in the no-sign or cost vacuum is a boson beyond Nf* ~ 1+x^2/8. Room for one keeps exact exclusion but vacuum energy per kind is lost.
3. A mere cost is NOT harmless for many kinds. The minus between all unlike ends at one corner is still needed (or room for one).

## Machine results, part 2a, ends only (scripts core.py t1_check.py a1_two.py a2_two.py)
- t1: many-body short form with minus rule = free fermions to 1e-8 for triangle, path of 3, ring of 4, K4, charge 0,1,2, both signs of the positron's step.
- a1/a2, diamond net, box of L^3 cells (2L^3 corners), t=0.75. Formula coupling = sqrt2 (eps_i-eps_j) phi_i phi_j checked against the many-body code (occupancy 2) at 16 corners: 8 digits.
- two alike allowed: total momentum 0: coupling of lowest pairs exactly 0 (1e-15). Total momentum 2pi/L: shift*L^7 -> -20.54 (U=0), -13.69 (U=3), -3.42 (U=30); power 6.998 at L=48.
- one up one down at rest: never at one corner: shift*2L^3 -> 3.40 (L=48; power 3.02); cost 3: 1.595.
- bound state (alike) needs U < -6t (hand: at K=0 the D pair combination obeys E(E-U)=16t^2, at E=-8t gives U=-6t; machine -5.9988 at L=36). For U>=0 none (Perron-Frobenius).
- t2 (explicit half units turned by +-120 deg, 4 parallel seams between 2 corners, spin 1/2, dim 4096): levels = union over ring signs of the short form, 3e-13. (More pieces running.)
- a3: 3 alike, 4 alike in boxes: see a3.out; power -> 7 again.
- b1/b1b: fourth-order cross terms by hand confirmed (x=20,40,80, two seams that share a corner, one seam). SLIP: b1 first subtracted one kind WITHOUT cost; b1b puts it right.
- b3 (one kind before c-number seams = very many kinds, star of 3, spinless, t=.75): the paired pattern w=(1,0,0) lies lowest for x=1,2,3,6 against (1,1,0)/sqrt2 and (1,1,1)/sqrt3.
- HAND, correction of my guess 2 ("electron = boson"): on nets where no two corners share two neighbors, sum_e w_e^2=1 at every corner forces w=0 or 1 (two rows of the orthogonal
  matrix <i g_u g_v> that share a neighbor cannot be orthogonal otherwise): pure pairing of corners. There w_e=0 on all other seams, so an electron cannot cross them unless every other kind
  is turned over as well: amplitude t*q^(2K) with q=<(-1)^ends at a corner>: frozen, and what is left of the motion has everything put back -> trade counts -1 exactly. So: NOT a boson, but a stuck fermion.
  A boson (c-number w on many seams) only where w can spread (rings of four) -> check.
- SLIP/clear-up: without spin the pair strength must be odd under turning the seam round (stand-in for n.sigma); then "straight" (0->1->2) and "outward from the middle" pieces differ. b1 used straight,
  b2,b3,b4 outward. In b4.out the column "minus" is the straight one and must not be compared; right values printed below (b4 fixed).
- b9: star of four with 2 kinds (spin) was KILLED by the kernel for lack of memory (shared machine) -> no numbers for that piece; two-seam piece complete.
- b11: one ring of four: w may spread only with the turned ring sign (orthogonal 2x2 block needs product of signs -1; "sign -" column); two pairs lie lower in all 12 cases, by 1.2-31 %... so pairing wins there as well.
  So my first guess "boson" fails in every case tried: wherever the vacuum pairs up, w_e=0 on the other seams.
- b8: room for one, K->inf: sea -0.81 sqrt(4K) per corner, one electron costs 1.24-1.27 sqrt(4K), two on neighbors gain 0.26-0.34 sqrt(4K): two electrons then ATTRACT (bound).
- b12: E/K for K=1..6 (two seams outward) runs down toward the very-many-kinds value: x=1: -1.915 ... -1.215 -> -1.046 (total minus K times limit stays about -1.0, so the limit is right); x=3: -0.700 ... -0.573 -> -0.343 (slow).
- b13: with weakened seams the lowest level of two electrons more on the star of three is twofold for every rule and K=1,2,3 (x=2,3): trade counts a minus throughout. (b2 prints single values where Lanczos skips a partner: a flaw of b2, not physics; b13 "minus K=2" skips one too.)
- b6/b6b: how fast one electron crosses from one pair of corners to the next, no sign: gap x=1: 0.926, 0.188, 0.026 for K=1,2,3 (q^2=0.133); x=2: 1.012,0.679,0.459 (q^2=0.578); x=3: 0.951,0.786,0.661 (q^2=0.791). minus: does not depend on K.
- b7: sea per corner and kind, diamond net, minus: x=3 -1.204 (step same sign) / -1.289 (other sign); x=6 -0.647/-0.657. Paired corners: -0.343/-0.325; -0.168/-0.166.
- b5 floor (stars, at most 3 pairs in the star, so only nearly a floor): no-sign sea on ANY tetrahedral net >= -0.473 (x=3, same sign), -0.378 (other), -0.211 (same sign), -0.194 (other) (x=6): above the minus sea in each case.
- t2b: explicit half units on a triangle with doubled sides (room for one, plus, minus): short form exact to 2e-13; with rings of three the quarter cycles matter for the levels as a whole (difference 1.05 without), on even rings they are gauge.
- a4 (pairs on, 8 and 16 corners, few pairs allowed): boxes too small and pairs cut off; only shows that rules differ by 0.1-0.4 (alike) and 0.3-0.9 (unlike) there and that the alike difference falls from -0.39 to -0.11 from 8 to 16 corners. Weak.
## Verdict (2c), Sun Dec 27 00:39:06 UTC 2026
One kind: no rule needed for exclusion at a distance; the rule only fixes a contact force (turning symmetry then wants minus, or room for one, or "all alike allowed AND plus").
Many kinds: the half unit makes steps of different kinds on neighboring seams anticommute; only the minus between ALL unlike ends of all kinds (electron or positron, either spin) undoes that. Cost cannot replace a sign.
Without it: energy per kind falls to about a quarter, corners pair up, electrons are stuck. Room for one: exact, but sea per kind -> 0 and electrons clump. So yes, a rule for one corner is still needed.
Comparison with guess: L^-7, L^-3, no bound state, factor 4, K^-1/3, K^-1/2 right; U_c -6t, not -6.5t; "electron becomes a boson" WRONG (it is a stuck fermion).
