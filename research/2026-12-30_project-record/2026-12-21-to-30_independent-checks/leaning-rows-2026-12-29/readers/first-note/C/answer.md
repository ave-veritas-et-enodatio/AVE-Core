# Sheet C, answers
I already knew the two-body terms, Kelvin's solution, the alpha formulas and the measurements. "+" means with the motion, n = direction from the mass.

**C1. Sure.** Resetting clocks by chi(x) adds the gradient of chi to v. So signals read, at first order, only the loop sum: difference between the two ways round = (2/c) x (sum of v dl). A steady lean with no loop sum shows only at order v^2 (there and back 2L/c(1-v^2)), so its sign is hidden while v < 1. Test: a ring splits its levels by 2wv, an open row shifts by v^2. Part-short waves can read more.

**C2.** Let F(p) = lowest of [E + sum v p] (or the free energy at fixed temperature). F is a lowest value of straight lines in p, so it is concave, and v = dF/dp. Hence (p1-p2).(v1-v2) <= 0.
- (a) **Against. Sure**, if v = 0 at p = 0. It holds for the sum over the links holding momentum, not each link. 260 random makers: no violation.
- (b) **No fixed sign. Sure.** For small leans v = -Gp, G positive as a matrix, but its far entries may have either sign.
  - Fluid that can't be squeezed: v = -(p/4 pi rho r^3)(3nn-1): against ahead, with beside. Add shear stiffness eta: beside flips at r = 1.79 sqrt(eta/rho).
  - Local maker E = eps D^2/2 + lam(div D)^2/2, v = -lam div D: strongly against on its own link, with everywhere else, as +eps e^(-r/l)/(4 pi r), l^2 = lam/eps. Whole sum nought.
  - But a true 1/r tail in an even 3D medium is **against in every direction**: p.v = -(1/8 pi^2 r) x (ring integral of a positive quantity).
- (c) No fixed sign. Fluid: nought. Isotropic 1/r tail: against (near leg), or nought if the tail has no loop part. The local maker above: with.
- Given speed: same state, v = -mu/(K-m), same sign while stable (K > m).
- Frozen arrows: v itself can be anything; only settled changes obey. Fast: above the maker's own beat, or faster than its waves, the sign flips. Top level: with. Pumped: anything.

**C3. Sure.** Makers where p is a stored quantity, not just a push: E = eps D^2/2 with div D = p forced. Then E = +pGp/2 and v = dE/dp = +Gp. Like a capacitor net: charge one node and every uncharged node gets the same sign. Same as a stiff term lam(p - div D)^2/2, that is, "v p" plus a p^2 term. Passive, stable, reaches as 1/r. With "v p" alone, the with sign needs a big own-link push against, and has finite range. To copy Einstein's strength, I estimate the range stays under c/sqrt(16 pi G rho): 7e10 m at Earth's density, 11 km if momentum sits in nuclei (likely).

**C4. Sure.** H contains +(G/2c^2 r)[7 p1.p2 + (n.p1)(n.p2)], so v = +(G/2c^2 r)[7p + n(n.p)]: **with**, 4Gp/c^2r ahead, 3.5 beside. I rebuilt it from the field's stress energy, 16 pi G (stress)^2 with div(stress) = -p/2: a C3 maker, not a C2 one. Evidence: Gravity Probe B (-37 +- 7 against -39 milliarcsec a year), LAGEOS/LARES orbits dragged with the spin; Moon ranging and pulsar orbits for moving masses.

**C5. Sure.** Kelvin: [(3-4nu) + nn]/(16 pi mu(1-nu) r). 7:1 needs nu = -1: **no stiffness against squeezing**, only shear. mu = c^2/16 pi G = 2.68e25 kg/m (2.41e42 N if the lean is a share of c). A loop reads only the sideways part, 1/mu, so not the other constant.

**C6.**
- Equator: 2GJ/c^2r^2 = 2.14e-7 m/s = 7.1e-16 c, eastward.
- 370 km/s: about 1.0e-3 m/s ahead, 0.9e-3 beside (3.4e-12, 3.0e-12 c). Not readable alone.
- Turning Earth: 10GJ^2/7c^2R^3 = 1.4e20 J if even, 1.6e20 layered: 7e-10 of the turning, positive at given J.
- One part: c^4 s/32 pi G = 1.2e11 J, lean changing by one across it. Shape may raise it tenfold (guess).
- 1e-15 at 1 m: 1.0e20 kg m/s (1.15e20 beside).
- LHC: p = 1.2 kg m/s. All at one point 1 m away: 3.6e-27 m/s = 1.2e-35 c. Spread round the ring: about 1e-38 c.

**C7.** Usual clock setting: 7 + alpha_1 - alpha_2 = 7(1+e), 1 + alpha_2 = 1+e: **alpha_1 = 8e, alpha_2 = e**. So e < 5e-6 and < 1.6e-9. In general, with shares e_T (loop part) and e_L (rest): alpha_1 = 8e_T, alpha_2 = 4e_T - 3e_L. **Yes, a blind way**: e_L = 4e_T/3, an extra lean equal ahead and beside. Then only e_T < 5e-6 binds. No lean gives alpha_1 = -8, opposite lean -16: both excluded. Assumes the rows rest in the sky-glow frame.

**C8. Sure.** I2 = -M F1/(L1L2-M^2): opposite if M > 0 (stacked, same sense), same if M < 0 (side by side, or meshes sharing a branch). Passivity only demands M^2 < L1L2. A third shorted coil can flip M. So "a mutual inductance between passive parts" is **not enough**.

**Badly put.** C2(b,c) has no single answer without the tail or the kind of tie. C6: an even lean stores nothing. C7: "whole lean" depends on clock setting; scaling it in the harmonic setting gives alpha_2 = 0.

**Would change it:** a direct p^2 tie, a pump, or a maker with a rest frame of its own.

