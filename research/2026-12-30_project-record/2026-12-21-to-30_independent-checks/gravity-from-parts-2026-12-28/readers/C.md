# Sheet C: gravity with one "now"

Marks: [Q] read as a quotation, [S] read as a summary, [A] abstract only, [T] title only, [M] memory, not looked up here, [O] own reasoning, [R] own script (in `/home/user/audit51/run/C_work/`).
All page reading went through a summarizing model. 14 page fetches used (the limit).
Units: c = 1 unless written. "K" = the local growth rate of the volume of space along the now (3 x Hubble rate in a smooth universe).

## Short answer
- One "now" (with free relabelling of time as a whole) allows three new numbers: **lambda, beta (or xi), alpha (or eta)**, besides G and the cosmological constant.
- beta is shut (1e-15). alpha is nearly shut (1e-5 to 1e-7, likely 1e-9 with pulsars). **lambda is open at the level of about 1%.**
- On the line alpha = beta = 0 a body that stands alone shows *nothing* of lambda. This holds with matter, for moving, rotating and collapsing bodies too. Proof below. The now is then "K equal everywhere on the slice", K = 0 for a lone body.
- lambda shows only in the growth of space: G_growth/G_apple = 2/(3 lambda - 1). Best number today: **0.9920 +- 0.0025** (arXiv 2609.40176, Oct 2026), 3.3 sigma off 1. That is a hint, not a finding.
- Health is the weak spot. A recent paper (Jacobson & Pulakkat, 2508.03106) argues against the pure-lambda law. If alpha is small but not zero, the law needs new physics below about sqrt(alpha) x Planck scale.

---
## 1. What may change in the law

Einstein's law, space and time apart (N = pace of clocks, gamma_ij = shape of space, K_ij = rate of change of the shape, a_i = d_i ln N, R = curvature of space):

    S = 1/(16 pi G) * integral N sqrt(gamma) [ K_ij K^ij - K^2 + R - 2 Lambda ] + matter

Allowed when only the labels in space, and the labelling of the now as a whole t -> f(t), are free:

    S = 1/(16 pi G) * integral N sqrt(gamma) [ (1-beta) K_ij K^ij - lambda K^2 + R + alpha a_i a^i - 2 Lambda ] + matter

Note on names. Einstein: lambda = 1, alpha = beta = 0. Papers on the "khronon" write lambda' = lambda - 1 (Einstein: 0). I use lambda with Einstein = 1, and lambda' = lambda - 1.

Why no more [O]: two time derivatives give only K_ijK^ij and K^2. Two space derivatives give only R, a_i a^i and D_i a^i, and N D_i a^i = D_i(N a^i) - N a^2 is a^2 again. One time plus one space derivative leaves an odd index over, so nothing. The list agrees with the action in 2103.00929 [S] and 2307.13039 [S].

| number | Einstein | what it does |
|---|---|---|
| beta (or xi in front of R) | 0 | pace of gravity's waves: c_T^2 = 1/(1-beta) [S 2103.00929] |
| alpha (or eta) | 0 | price for clock pace differing from place to place. Changes Newton's G: G_N = G/(1-alpha/2) [S]. Makes motion against the now visible |
| lambda | 1 | price for change of *volume* against change of *shape*. Sets G in the growth of space |
| G, Lambda | - | as before |

With alpha not 0 and lambda not 1 there is one more swing (a scalar), pace (beta = 0)

    c_S^2 = (lambda-1)/(3 lambda-1) * (2/alpha - 1)

[S 2307.13039; re-derived by script, equal, R `algebra.py`]. Healthy if 0 < alpha < 2 and lambda > 1 (or < 1/3) [S 2307.13039].

**Two side branches**
- *Same clock pace everywhere on a now* (N = N(t), "projectable"). Then no alpha, and Einstein's local energy law becomes one law summed over all space. The extra swing has omega^2 = -k^2 (lambda-1)/(3 lambda-1): it runs away for lambda > 1 [R; S 2307.13039 agrees].
- *Not even the now may be relabelled.* The sheet's wording ("only labels in space") taken strictly allows this. Then every coefficient may be a free *function of N*, plus a potential V(N), plus terms with (dN/dt)^2 that make the clock pace a swing of its own [O]. Example: R -> R(1 + c1 ln N) gives light bending gamma = 1 + c1 [O, two-line sum: vary 2(dpsi)^2 + 4(1+c1) phi lap psi with respect to psi]. Cassini, gamma-1 = (2.1 +- 2.3)e-5 [M, Bertotti et al. 2003], then holds c1 below about 5e-5. So this branch needs many functions set right, not three numbers.

**Side remark for the project's proof question** [O]. For any lambda, beta, alpha the action keeps its form if N -> c N with constant c (a_i doesn't change). So the energy H is of first degree in N, so H = integral N (dH/dN) + edge term, and dH/dN = 0 is the clock-pace equation. So the total energy is **still read at the edge**. Giving up the sameness for all observers doesn't by itself remove that property. It goes away only when the relabelling of the now is given up too (then V(N) spoils the degree).

Matter adds numbers of its own: each kind of matter could have its own top speed. I assume all matter sees one and the same space-time metric.

---
## 2. What measurements allow

| number | test | limit | source |
|---|---|---|---|
| beta | gravity's waves against light, GW170817 | pace difference between -3e-15 and +7e-16, so abs(beta) < about 1e-15 | 1710.05834, Oct 2017 [Q, abstract]; beta: 2103.00929 [S] |
| alpha | sun and planets, motion against the now | abs(alpha) < about 1e-7; or < 0.25e-4 on the special line lambda' = alpha/(1-2 alpha) | 2103.00929, Mar 2021 [S] |
| alpha | same, other cut | 4 alpha < 1e-5 and alpha_2 < 1e-7 | 2307.13039, Jul 2023 [S] |
| alpha | pulsars | alpha_1 = -0.4 (+3.7/-3.1)e-5 (PSR J1738+0333, 95%); alpha_2 < 1.6e-9 (lone pulsars, 95%) | 1209.4503 (2012) and 1307.2552 (2013) [M] |
| lambda | sun, planets, pulsars, black holes | **none**, if alpha = beta = 0 | 2103.00929 [S]; proof in section 3 |
| lambda | light elements | G_growth/G_0 = 0.99 (+0.06/-0.05), 95% -> lambda-1 = 0.007 +- 0.037 (95%) | 1910.10730, Oct 2019 [S]; conversion [O] |
| lambda | helium 2026 | Y = 0.2458 +- 0.0013 -> G ratio 0.986 +- 0.016 -> lambda-1 = 0.009 +- 0.011 (68%) | Y: 2601.22239, Jan 2026 [Q, abstract]; conversion is **my own estimate** [O] |
| lambda | sky glow + sound ruler (DESI DR2) | **lambda-1 = 0.0054 +- 0.0017** (68%) | 2609.40176, Oct 2026 [S] |
| lambda | older reviews | 0 <= lambda' < 0.01 to 0.1 | 2103.00929, 2307.13039 [S] |

*How alpha follows* [R]: with beta = 0, alpha_1 = -4 alpha and alpha_2 = -alpha/(2-alpha) * [1 - alpha(1+2 lambda')/lambda'] (formula form [M], agrees with the bound in 2307.13039). For small alpha, alpha_2 = -alpha/2, so 1.6e-9 gives alpha < 3.2e-9. This uses the pulsar value as if the pulsar were a weak body, so it's a guide only.

*Helium sum*: standard value 0.2469 [M]; difference -0.0011; 0.0132 in Y per extra neutrino kind [M]; so -0.083 +- 0.100 kinds; one kind = 1.75/10.75 = 16.3% of the density then; so G ratio 1 - 0.0136 +- 0.016.

**Gravity's waves, number of ways to swing.** LIGO-Virgo-KAGRA GWTC-5.0 (2607.19293, 22 July 2026) [S]: log10 of the odds for each case over the two tensor swings alone (minus = disfavoured): only scalar -19.50 +- 0.73, only vector -6.39 +- 0.72, tensor+scalar 0.01 +- 0.71, tensor+vector 0.91 +- 0.71. So pure other kinds are out. A small *admixture* isn't decided. In this law the extra swing is either absent (alpha = 0) or very fast (lambda-1 = 0.0054: 231 c for alpha = 1e-7) [R].

**Bodies.** PSR J1738+0333 was used again for the sister theory (Einstein-aether), Phys. Rev. D 114, 104021, 5 Nov 2026 [A]: "the most stringent strong-field bounds" from one binary, no numbers in the abstract.

---
## 3. A direction that a lone body doesn't show

There are three layers.

**(a) A body at rest in the now: lambda and beta don't show at all, alpha hardly** [O, short proof].
At rest nothing changes, so K_ij = 0. lambda and beta stand only before terms *quadratic* in K_ij. Their part in every equation is zero. This holds with and without matter and at any strength.
What's left is alpha. Put gamma_ij = e^(-2 phi) h_ij, N = e^phi. Then N sqrt(gamma)(R + alpha a^2) = sqrt(h)[R_h - (2-alpha)(d phi)^2]. That is Einstein's static law with phi rescaled by sqrt(1-alpha/2). So the outside field of a round body is exact, and expanded in M/x [R `numbers.py`]:

    N^2 = 1 - 2M/x + 2 M^2/x^2 - (18-alpha)/12 M^3/x^3 ...
    space part = 1 + 2M/x + (6+alpha)/4 M^2/x^2 ...

Light bending and perihelion terms are as in Einstein's law. alpha first shows at order alpha (M/x)^2 in the shape of space. For the sun that's 1e-7 x 4e-12.

**(b) Bodies that move, slowly and with weak pull.** alpha_1 is zero on alpha = 2 beta, and alpha_2 with it [M for the formulas]. So the plane alpha = 2 beta hides from sun-and-planet tests. The pace of gravity's waves then closes beta, and so alpha.

**(c) The line alpha = beta = 0, lambda free: nothing shows, for any body.**

*Proof* [O; the parts checked by script in `spherical_check.py`]. Write the law as Einstein's plus (1-lambda) K^2/(16 pi G). The extra term acts as an extra matter with (c0 = (1-lambda)/(16 pi G), K' = dK/dt along the now's normal)

    density   rho_x = c0 K^2
    flow      J_i   ~ 2 c0 d_i K
    pressure  p_x   = -c0 (K^2 + 2 K')

1. Matter sees only the common space-time metric, so its energy and momentum are kept. The left side of Einstein's law is kept by identity. So the extra part must be kept by itself.
2. Along the normal that reads K'(2 c0 K) + K(rho_x + p_x) + (1/N^2) D_i(N^2 J^i) = 0. The first two cancel identically (script, with N, shift and shape free functions of time and radius; the energy-balance formula itself is standard [M]). What's left: **D_i(N^2 D^i K) = 0**.
3. Multiply by K and sum over the now: integral N^2 (dK)^2 = edge term. If space is closed, or K settles to one value far away and nothing singular sits inside, the edge term is zero. (Around an eternal hole the slices end where N -> 0; there the edge term N^2 dK vanishes if dK stays finite.) So **dK = 0: K is the same all over the now.**
4. Lone body: K -> 0 far away. So K = 0 everywhere. Then rho_x = J = p_x = 0. **All ten of Einstein's equations hold exactly, for every lambda.** The other way round: any solution of Einstein's law that can be cut into slices with K = 0 solves this law.

No step used rest, roundness, weak pull or emptiness. So:

- *With matter / without*: same result.
- *Two bodies that move*: same as Einstein, all orders, waves included. No dipole waves. Agrees with 2103.00929 [S].
- *Rotating body*: the usual t = const slices of a steady rotating field have K = 0, because the shift runs around the axis and doesn't depend on the angle [O]. Dragging is Einstein's.
- *Collapsing body*: Einstein's collapse, cut along K = 0. See below.

*Which now?* The now with **K equal everywhere** ("the same growth rate all over"). For a lone body K = 0. But flat space far away can be cut by *any* tilted plane with K = 0. So a lone body does **not** single out one state of rest; the choice stays open and can't be measured [O]. In a universe that grows, K = 3H(t) is not zero, and the slices with K = const are unique under usual conditions on matter (Marsden & Tipler 1980 [M]). So the now is tied to the growth of space, near the rest frame of the sky glow.

*K not zero*. K constant in time: rho_x = -p_x, only a shifted cosmological constant, Einstein again [O; S 2508.03106 says the same]. K changing: density uniform, pressure differs with the clock pace. This is the only place where lambda acts. Size near us [R]: extra pull = 1.5 (lambda-1) (growth acceleration) r. Earth-Sun with lambda-1 = 0.0054: 3e-27 m/s^2, a share of 5e-25 of the sun's pull. Not measurable.

*A collapsing one, worked out* [R `shell.py`]. Thin dust shell, flat inside, mass M outside, K = 0, clocks normal far away. Matching gives the slice constant C = m R |dR/dtau|. The slice still reaches far away as long as C hasn't hit 3 sqrt(3)/4 M^2. Results:

| shell | last radius on the outside now | 
|---|---|
| falling from rest far away | 1.4375 GM/c^2 (by hand: M sqrt(MR + M^2/4) = 1.299 M^2) |
| energy 1.5 x rest mass | 1.363 GM/c^2 |
| released at 10 GM/c^2 | 1.452 GM/c^2 |

The slices pile up at r = 1.5 GM/c^2, inside the horizon (2 GM/c^2). The clock pace inside falls as exp(-t/1.837 M); the script gives 1.8372, known value 3 sqrt(6)/4 = 1.8371. So for outside observers **the shell never reaches a point**; r = 1.5 GM/c^2 is an edge that even instant signals don't cross outward. Jacobson & Pulakkat (2508.03106) left open whether the slices pile up [Q]. My sum says yes for K = 0 and a shell. For K = 3H not zero I expect the same (H M = 1e-22) but haven't shown it.

*Limits of the proof.* It needs: alpha = beta = 0 exactly; no higher terms; matter that doesn't feel the now; smooth slices with N > 0. Where N -> 0 the step "dK = 0" can fail. That's the root of the quarrel in print: Bellorin & Restuccia (1004.0055 [T]) and Loll & Pires (1407.1259 [T]) say "same as Einstein" for lone bodies; Henneaux et al. (2010) object by N = 0; 2103.00929 sides with "not the same theory" [S]. 1809.03436 (2018) [S] shows not the same when K is not 0, with two local swings as in Einstein's law. Also, some solutions of Einstein's law have no K = const slicing (examples in print [M]); those are not solutions here.

---
## 4. Is it healthy?

**alpha > 0, lambda > 1 (the full law).** One extra swing, no ghost, stable at long waves [S 2307.13039]. But it becomes strongly coupled at about min(sqrt(alpha), sqrt(lambda-1)) x Planck scale. New terms must come in below that. The review gives a window 1e11 GeV < M* < 1e15 GeV [S]. My numbers, sqrt(alpha) x 2.4e18 GeV [R]: alpha = 1e-7 -> 8e14 GeV; alpha = 3.2e-9 -> 1.4e14 GeV. The window narrows but stays open.

**alpha -> 0 with lambda not 1.** The extra swing's pace goes to infinity and its strong-coupling scale to zero. 2103.00929 [S]: strongly coupled at low energies even on curved backgrounds; the tensor waves aren't touched; not a proof that the law is dead, but linear sums on flat or smooth backgrounds may mislead.

**alpha = 0 exactly.** No extra swing at long waves [R; S 1809.03436]. But:
- Nothing I know of protects alpha = 0 when small-scale terms are added [O]. With the next term, alpha -> sigma k^2/M*^2, the swing comes back at omega^2 = 2(lambda-1)/((3 lambda-1) sigma) M*^2 for long waves [R]. For lambda-1 = 0.0054 that's 0.07 M*/sqrt(sigma): heavy, so harmless at long waves in this linear sum. A nonlinear check is missing.
- 2508.03106 ("On the viability of minimal Horava gravity", Jacobson & Pulakkat, Aug 2025): a "half-mode" exists where K is not constant on the slice; it "is unstable at high frequencies and strongly coupled at low frequencies" [Q]. They remove it by *demanding* K = const. After that the clock pace obeys an equation without delay. In their shell collapse in a growing space the future isn't fixed after the shell reaches a point. "This provides evidence that m^2Hg is not a physically viable theory" [Q]. They add that a hidden edge would at least shield far observers [Q]. My shell sum supports that shield for K = 0.

**Same clock pace everywhere (projectable).** Runs away at long waves, or gets strongly coupled; "flat space is not a stable vacuum" [Q 2307.13039]. For lambda-1 = 0.0054 the growth rate is 0.05 k c [R]. But it's the version with the best quantum standing: proven renormalizable, weakly coupled at high energy [S 2307.13039; 1512.02250 T; running of the numbers in 3+1: 2411.13574 T].

**Quantum standing of the version with varying clock pace.** "A complete proof of renormalizability is not available yet" [Q 2307.13039, 2023]. 2512.14864 (Dec 2025) [S]: one loop in 2+1 dimensions, the dangerous divergences in the shift part cancel, lambda runs with energy, open steps to a proof are listed. I found no 2026 paper that completes it.

**Matter.** The now can leak into matter through loops and give each particle its own top speed. The review names a possible protection [S]; I couldn't read the details.

My verdict: classical long-wave law on the lambda line: consistent, and as good as Einstein's outside black holes. As a full theory: not shown healthy, one serious paper against it, no paper found that repairs it.

---
## 5. Gravity's strength in the growth of space against the falling apple

With lambda: 3H^2 = 8 pi G rho + (9/2)(1-lambda) H^2, so H^2 = (8 pi/3) G rho x 2/(3 lambda-1) [R]. For the apple the law is Einstein's with G. So **G_growth/G_apple = 2/(3 lambda-1)**, or G_apple/G_growth = 1 + 1.5(lambda-1).

| epoch / data | G_growth/G_apple | source |
|---|---|---|
| light elements (minutes) | 0.99 +0.06/-0.05 (95%) | 1910.10730 [S] |
| helium 2026 alone | 0.986 +- 0.016 (68%), my estimate | 2601.22239 + [O] |
| sky glow + ruler + light elements, one G all through | (6.75 +- 0.12)e-11 against 6.6743e-11: 1.011 +- 0.018 | 2407.15553, Nov 2024 version [Q]. Its closing section gives 6.82 +- 0.14 instead, so it doesn't agree with itself [S] |
| Planck+ACT+SPT + DESI DR2, growth only | **0.9920 +- 0.0025** (3.3 sigma) | 2609.40176 [S] |
| same + lensing + supernovae | 0.9928 +- 0.0022 (3.3 sigma) | same [S] |
| sky glow alone (first light only) | Omega_g = -0.0073 +- 0.0036 (2.1 sigma) | same [S] |
| older Planck-only versions | 1.3 to 1.9 sigma | same [S] |

The apple itself: G is known to 2.2e-5 (CODATA) [Q in 2407.15553].

Why the last kind is seven times sharper [O/R]: clumps are pulled by G_apple while space grows by G_growth. In the matter era clumps grow as a^p, p = (-1 + sqrt(1+24 r))/4 with r = G_apple/G_growth, so p = 1 + 0.6(r-1), piled up over a factor 1100. For r = 1.0081 my sum gives clumps today +3.0%, clump speed measure (f x size) +3.5%. The paper says about 3% for the latter [S]. That's a clean forecast to test.

**Plain answer**: the same to about 1%. The most exact reading prefers growth weaker by 0.8 +- 0.25%. I don't count it as shown:
- dark energy that changes fits the same data equally well (gain in log evidence +3.2 for both), and better once lensing and supernovae join (+2.2 against +1.1) [S];
- it needs the sky glow and the sound ruler together; the sky glow alone gives 2.1 sigma, older Planck-only versions less [S]. The authors themselves say it isn't a detection of this law as a complete theory [S];
- it assumes flat space and a fixed content otherwise; if the extra part may clump (its sound speed left free), the value moves to -0.0147 (+0.0079/-0.0035) [S].
In its favour: the sign is the one the healthy branch needs (lambda > 1), and helium 2026 leans the same way, at below 1 sigma.

---
## How sure
- List of three numbers: very sure (98%).
- Proof that a lone body hides lambda at alpha = beta = 0, under the stated conditions: 95%. It agrees with print for the parts print covers.
- Collapse sum (last radius, pile-up) for K = 0: 93%. Carry-over to a growing universe: 80%.
- beta, G ratio and light-element limits: 95% that the sources say this. The pulsar limits for alpha are from memory: 90%.
- That the 0.8% offset is real: I'd give it 15 to 20%.
- "No healthy full theory shown up to Dec 2026": 85%; one search round, no sweep of all papers.

## Not found or not read
- No 2026 update of alpha_1 and alpha_2 with numbers.
- No answer in print to 2508.03106. My searches returned titles only, so one may exist.
- GWTC-5.0: the part on dispersion and pace wasn't in the stretch I could read.
- No paper with a nonlinear computer run of two bodies in this law. By the proof it would be Einstein's in K = 0 slices.
- 2103.00929: last sixth of the page not read. 2307.13039: section on leaking into matter not read.
- 2005.14705 (cosmology of the three numbers with neutrino mass) seen as title only.

Scripts: `algebra.py`, `spherical_check.py`, `shell.py`, `numbers.py`. All ran under 100 s, one thread.
