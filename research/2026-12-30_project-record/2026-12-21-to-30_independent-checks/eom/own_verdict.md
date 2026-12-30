# Own verdicts, written BEFORE opening the saved script or its output

All numbers below come from my own code in WORK/own/ (net built from the textbook description:
I4_1 32, Wyckoff 8a, bcc primitive cell, nearest neighbours at sqrt(2)/4 of the cubic edge).
Net sanity (own/srs_own.py): every sphere has 3 contacts, no closed path shorter than 10, 15
ten-rings through each sphere, 6 contact classes and 6 ten-rings per primitive cell.

## (a) identity, ranks, counts on blocks  -> HOLDS   (own/a_blocks.json)
| block (primitive cells) | spheres | contacts | rings | max|D K^T| | rank D | rank K | contacts - ranks |
| 2^3 | 32 | 48 | 48 | 0 | 31 | 14 | 3 |
| 3^3 | 108 | 162 | 162 | 0 | 107 | 52 | 3 |
| 4^3 | 256 | 384 | 384 | 0 | 255 | 126 | 3 |
| 5^3 | 500 | 750 | 750 | 0 | 499 | 248 | 3 |
| 6^3 | 864 | 1296 | 1296 | 0 | 863 | 430 | 3 |
| 3x4x5 | 240 | 360 | 360 | 0 | 239 | 118 | 3 |
Ranks are exact (Gaussian elimination mod two primes, and SVD; all three agree). Integer tables,
so "to the last digit" is literally zero. On the 4^3 and 5^3 blocks a direct search in the
closed block finds 15 ten-cycles per sphere and nothing shorter, so the block has no extra
rings that wrap round it.
Counts: 4 cells per repeat (108, 256, 500 cells on 3^3, 4^3, 5^3), each cell = 3 rings whose
signed rows add to zero, each ring in exactly 2 cells (with opposite sense), each contact in 10
rings, each ring 10 contacts. Left null space of K = (cells - 1) + 3.
Bloch form: rank D(k) = 4, rank K(k) = 2 for k != 0; rank D(0) = 3, rank K(0) = 0. So
126 = 2 x (64 - 1), 248 = 2 x (125 - 1). "4 fixed by the node law, 2 free" holds at k != 0.

## (b) what kind of fact is it  -> MATHEMATICAL IDENTITY, not a finding about the medium
D K^T = 0 says only that a closed path enters each sphere as often as it leaves it. It holds
for any net and any set of closed paths: I get 0 for a simple cubic block with square rings
and for a random 3-regular graph with a cycle basis. rank D = spheres - 1 holds for any
connected net. The "3" is the number of independent ways round a three-dimensional closed
block (first Betti number of the 3-torus): the simple cubic 4^3 block gives 192 - 63 - 126 = 3
as well; a random graph with all its cycles as rings gives 0. The only content specific to
this net is (i) the counts (10, 10, 3, 2; 4/6/6/4 per repeat) and (ii) that the ten-rings
alone span every closed path that does not wrap round the block (so the difference is 3 and
not more). (ii) is what the rank numbers 126 and 248 test, and it holds.

## (c) long-wavelength limit  -> MAXWELL, EXACTLY, with a stronger result than the note states
(own/c_waves.json, own/c2_exact.json)
Exact algebra on K(k) as a 6x6 matrix of Laurent polynomials with integer coefficients:
- e3 = e4 = e5 = e6 = 0 identically: K^T K has at most two non-zero eigenvalues at every k.
- e1^2 - 4 e2 = 0 identically: the two are EQUAL at every k, not only at long wavelength.
- closed form (cubic edge a = 2 sqrt2 d):
  lambda(k) = 30 - 24 cos(kx a/2) cos(ky a/2) cos(kz a/2) - 2[cos kx a + cos ky a + cos kz a],
  omega^2 = (kappa/rho) lambda(k). Checked against numerical eigenvalues at 20000 random k
  (max deviation 6e-14). Top of the band lambda = 48.
- both modes obey D(k) p = 0 to rounding (transverse in the net's own sense) at every k;
  the long-wave polarisation vector is perpendicular to k (longitudinal part -> 0 with k).
- lambda = 32 (kd)^2 [1 - beta (kd)^2 + ...], beta = 3/8 - (1/12)(kx^4+ky^4+kz^4)/k^4:
  beta = 7/24 along [100], 1/3 along [110], 25/72 along [111]. So c^2 = 32 kappa d^2/rho exactly,
  one speed in every direction at leading order, and the first correction to omega^2 is
  -(0.292 to 0.347)(kd)^2, direction-dependent (speed -(0.146 to 0.174)(kd)^2).
- no handedness: exact, because the two polarisations are degenerate everywhere.
The speed is NOT the same in every direction beyond leading order (anisotropy of relative
size about 0.03 (kd)^2 in speed); the note's "exact at long wavelength; departs near the grain"
covers that, but its section 2 sentence does not say so and gives no size.
Impedance: see (d).

## (d) element values  -> FOLLOW from the stated inputs   (own/d_elements.json)
Own derivation from energy densities with a = (e/hbar) x line sum of A:
- sum over the 6 contacts of a repeat of e e^T = 2 x identity; the three bond vectors at a
  sphere add to zero (so no internal correction at leading order).
- every ten-ring has vector area of magnitude sqrt(32) d^2; sum over the 6 rings of A A^T =
  64 d^4 x identity. Cell volume 8 sqrt2 d^3.
- eps0 = C x 2 d^2 / V  ->  C/(eps0 d) = 5.656854249 = sqrt(32)
- 1/mu0 = (1/L) x 64 d^4 / V -> L/(mu0 d) = 5.656854249 = sqrt(32)
- hence sqrt(L/C) = Z0 and c^2 = 32 d^2/(LC) = 32 kappa d^2/rho, the same 32 as (c).
Constants: kappa = 1.927746031, hbar^2/rho = 0.016210641601 (units hbar c/d), product 1/32,
hbar/sqrt(kappa rho) = 4 pi alpha = 0.0917012368; 4 pi alpha hbar/e^2 = 376.7303134 ohm;
C/eps0d and L/mu0d unchanged when alpha is replaced by 1/10 or 1/1000.
m_e c d/hbar at d = 5e-28 m is 1.2948e-15; 0.869 alpha / 1.2948e-15 = 4.90e12.

## (e) equations of the further layers  -> FOLLOW from the energy functions (own/e_layers.json)
Finite-difference gradients of H1, H2, H3 on a 108-sphere block at a random point (88 rings
with j != 0) agree with the note's right-hand sides to 3e-7 (the step error). H2 is unchanged
under whole turns on contacts and under a -> a - D^T chi (exactly 0.0). H3 is unchanged under
the joint move of theta and a. D pdot - pidot = 5e-15: the node law is kept. A 4000-step
integration of layer 3 keeps D p - pi to 8e-15.
Angles in step: 10x10 linearised problem at four wave vectors gives a doubly degenerate
omega^2 = (kappa lambda(k) + J)/rho, i.e. omega^2 = c^2k^2(1+...) + J/rho: rest frequency
sqrt(J/rho) at every k. The other four modes sit at J(1/rho + mu/I), mu = Laplacian eigenvalue.
Hopping unit: band within [-3t, 3t] (six hops wide); (3 - top)/(kd)^2 -> 1/2, so inertia
hbar^2/(t d^2).
Unit energies (own/g_green.json): srs lattice Green function at the origin G(0) = 0.782197;
charge: (pi/(2 sqrt2)) G(0) = 0.8688 alpha hbar c/d; pole: 2 pi^2 G(0) = 15.4400 kappa
= 29.764 hbar c/d (the cells joined through shared rings form a net with the same Laplacian
spectrum as srs). Matches 0.869, 15.44, 29.8.
Long range (own/h_coulomb.json): G(R) -> sqrt2 d/(pi r), i.e. energy alpha hbar c / r, but only
asymptotically: 2% off at r = 7 d, 5 to 20% off at r = 2.5 to 5 d.

## (f) named models
- Layer 1 = Maxwell in empty space: SAME at long wavelength (exact limit); on the net it is the
  usual lattice form (non-compact U(1) in temporal gauge on a cell complex).
- Layer 2 = compact U(1) lattice gauge theory, Hamiltonian form, periodic-parabola ring term:
  SAME FAMILY. Not literally Wilson's cosine form, nor the Euclidean Villain model (there the
  whole number is summed over, here it is minimised), and on a non-cubic net. Same variables,
  same symmetry, same whole charges and poles.
- Layer 3 in field language = compact Abelian Higgs model with frozen modulus, unit charge:
  SAME MODEL (same variables and symmetry; lattice and ring-term variants as for layer 2).
- Layer 3 = array of superconducting islands with its own field: SIMILAR, not the same. Same
  charging + weak-link + ring-inductor structure, but a bench array's field is not compact
  (no whole-turn equivalence of ring flux, no poles), carries 2e, and has full capacitance and
  inductance matrices. "The same theory, with charge e in place of 2e" understates the gap.
- whole count + field = point charge and Coulomb's law: the count (Gauss) is exact; the 1/r^2
  law is exact only at r >> d.
- Dirac relation: charge unit e, pole unit h/e, product h: SAME.

## Expected results of the saved script (prediction before running)
D K^T = 0; rank D = 255, 499; rank K = 126, 248; difference 3, 3; C/eps0d = L/mu0d = 5.656854;
kappa = 1.927746, hbar^2/rho = 0.016210642, product 0.03125; Z0 = 376.7303.
