# C2 blind notes (bare files only; written before page, README, commented source)
## Pair (PairSU.lean 57-63, 119-163; Pair.lean 420-440, 575-611)
- Site a b c d = Fin a x Fin b x Fin c x Fin d, closed on itself in all four directions (finRotate). `line U t y w` = ordered product of the b links in direction 1: a closed loop (Polyakov loop), one lone color charge standing still for the whole "time" b.
- pairCorr = mean of tr(loop at first coord t) * conj tr(loop at first coord t'), weight exp(act), over untwisted box. Loops sit at first coordinate 0 and R, box is 2R long there. So distance = exactly half the box, plus any sideways offset y,w vs y',w'.
- SU_pair_confines: n>=2, any real beta, L even >0, boxDefect(L) < 1/50 => exists sigma>0, l0>0, for all i,j: R = 2^j l0, T = 2^i * 2R, sides 64*2^j*R... c=d=2^(j+5)*2R; |pairCorr| <= 12 n^2 exp(-sigma R T).
- distances: only R = l0*2^j; times only 2R*2^i; one family of shapes; sigma and l0 have no numbers (m comes from exists_pow_lt_of_lt_one, so l0 may be absurdly big; at beta=1/250000 rho=0.819, m about 85 by rho^m, l0 = 2*2^m*L).
- not empty: trivially |pairCorr| <= n^2; with sigma = log(4n)/l0^2 the bound at i=j=0 is n^2/12 for n=3. Left side not zero by symmetry (z cancels between loop and conjugate), except at beta=0.
- energy: -ln|pairCorr|/T >= sigma R - ln(12 n^2)/T; i is free at fixed j, so T to infinity gives E_pair(R) >= sigma R in the box 2R x (64*2^j R)^2, closed on itself. Identification of -ln/T with stored energy = transfer matrix, textbook, not in Lean. Endless grid: not in the theorem.
- BUT on paper from SU_one_box (not from SU_pair_confines): transfer matrix along the separation direction, a = 2^i T to infinity: top eigenvalue of lone sector / top eigenvalue <= exp(-sigma T), so for EVERY integer R, |pairCorr| <= n^2 exp(-sigma R T) in a box endless along the separation, T = 2^j l0, sides 2^(j+4) T. So every distance does follow, by two lines that are not in Lean.
- Strong coupling version: 0<=beta<=1/250000, all n>=2. Known since Osterwalder-Seiler 1978. Includes beta=0 where left side is 0.
## Gap (Gap.lean 199-207, 262-300, 385-403)
- boxMean = normalized mean of any O on untwisted torus. slice U t = the links in directions 1,2,3 at first coordinate t; time links excluded.
- SU_one_box_gap: any n>=1, any beta, L even>0, defect<1/50 => exists m>0, for all j,t with 2t = 2^j L, box 2t x (4t)^3, F,H continuous functions of one slice each at 0 and t: |<FH>-<F><H>| <= sup|F| sup|H| exp(-m t).
- so: separation is exactly half the period; t = L/2*2^j only; one shape; box is hot (time 2t, sides 4t); F,H may be gauge variant. m = -log(max(50 defect,1/2))/L, so never more than log2/L.
- not empty: covariance trivially <= sup sup, so any m t>0 bites; at j=0 factor 0.71.
- "every signal dies off exponentially along the grid": NOT the statement. On paper it does follow from boxDefect_pow (Gap.lean 339-354): defect of box 2^j L falls as rho^(2^j)/50, so 2nd eigenvalue of transfer matrix in space box (2^(j+1)L)^3 is <= about exp(-log(1/rho)/L), uniformly in j. That's a gap at every time distance, long time, box closed in space. Not in Lean.
## Count (Decoy.lean)
- bend k g = 0 if g=1 else -k. Z3 action = SU(3) Wilson action restricted to center elements, same beta (Re tr/3 = cos). Transition really at beta = (2/3) ln(2/(sqrt3-1)) = 0.670 by self-duality.
- count_lone_share: 12|G|exp(-k)<=1, N>=2, all nontrivial powers of z differ from 1, l>0, w>=16 l: loneShare(l,l,w,w) >= 3/8. Any finite commutative group. Time = distance = l.
- count_no_box_passes: same + z^N=1: every even L>0 has defect >= 1/50. By contradiction with one_box_confines. This also proves that the box theorem isn't true for an empty reason.
- count_of_three_lets_go: beta>=5, both statements. Nothing about pairs (no lower bound for pairCorr of the count). 3/8 at time=distance=l means price*l <= log(8/3): no sigma*area.
- count_of_three_melts: exists betac in (0,5]; every 0<=beta<betac has a passing box; at betac none passes. Says nothing for betac<beta<5 (could pass again as far as Lean knows), no value of betac.
- so the count of three does hold at small beta: "counting thirds alone fails" is true only at beta>=5 (or at betac).
## Network
- lone_phase_needs_wire: finite set, permutations e_i, ONE flow f with values in ANY commutative group M, Kirchhoff with source J, J(A)!=0, height function changing by <=1 per step, all other sources at height >=R => at least R links carry nonzero flow. No weights, no energy, no average. Holds as well for ordinary current (M = reals), so it isn't a reason for confinement by itself.
- linear_circuit_spreads: pure arithmetic sum of R*a copies of (1/a)^2 = R/a. No net, no Kirchhoff, no minimum in it. BY LABEL.
- balanced_three_free: zero flow satisfies Kirchhoff when the source at ONE site is 1+1+1 in ZMod 3. i.e. 0=0. Three phases at three places still need links.
- the wire in Decoy is a different thing: turned cells (magnetic, a vortex) through every layer of the box; the wire in Network is electric flux between charges.
## Balanced
- reads_zero_iff_balanced: one matrix g of SU(3): tr g=0 iff char. polynomial is that of 1,w,w^2. Per matrix, not on average. Average reading zero does NOT mean balanced: Haar-distributed loops average zero and are almost never balanced.
## Textbook
- act_is_wilson: act = -beta sum_x sum_{mu<nu}(1 - Re tr U_p/n), each cell once, factor two right; untwisted only. weight exp(act)=exp(-S). beta = 2n/g^2, 6/g^2 for n=3; g never occurs in Lean.
## uniform_turn_is_central (Critical.lean)
- hypothesis: links turned on the RIGHT, u_i -> u_i v_i. Then w central. COUNTER-CASE: turn the first link on the LEFT, u1 -> v u1: loop becomes v*(loop) for any v in any group. So the statement depends on the side; it doesn't prove that only the phase can do a uniform turn. To be tested in Lean.
