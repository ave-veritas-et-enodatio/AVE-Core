# Own verdicts, written after reading ONLY the test note (before results, scripts, outputs, living document)
All code own (own/*.py): periodic Voronoi/power diagrams from a lifted hull, wall-wave FEM with Bloch phase (P2), statics by network + surface FEM,
own soap-film minimiser, own lattice sums. Units: d=1, thin walls, c_w = wall's own speed, c = c_w/sqrt2.

Q1917 PROVED, but only for a class. Physics: PEC grains, thin gaps t_f = k h_f. Electric: phi_i = E.x_i balances each cell if t_f = k|x_j-x_i|, x_j-x_i
 parallel to wall normal, walls flat, cell closed. Magnetic: h = in-plane part of uniform H solves the sheet problem if t constant on each flat wall and
 sum_f t_f nu_f = 0 at each seam = closed triangle of middles. So the proof needs FLAT walls standing SQUARE on the line between the two middles
 (orthogonal dual) = Voronoi with GENERATING points, or power diagram with ITS generators. eps=eps_w/k, mu=2k mu_w, tensor identity sum A h nn = V*1.
 Checked: cubes, Kelvin, WP, 40-cell raw and evened Voronoi, power diagrams: n2 = 2.000000, direction spread < 1e-8.
 NOT covered, numbers for 40 cells without order (6 boxes): same Voronoi cells, thickness = share of distance between CENTRES OF MASS:
 raw: n2 2.021 (2.015-2.027), ohms +0.7%, speed by direction 1.4%, birefringence 0.7-1.1%; evened 3x: n2 2.0007, 0.18%, 0.09-0.11%.
 equal walls: raw 2.10, 4.1%, 2.0%; evened 2.033, 3.1%, 1.6%.
 Settled Kelvin (curved, no pressure difference) with centre distance: n2 2.0042, Weaire-Phelan settled (pressures differ): 2.0047; settled boxes of 40 (topology
 frozen, some walls shrink to nought, coarse): n2 2.014-2.016, 2% by direction, 1% birefringence. "On any foam" does not survive; "on any Voronoi foam round its own generating points" does.
 Two and no third: topological: at k != 0 N modes at rest (one a cell, charges at rest) and at k=0 N+2; so exactly two rise. Holds for any thickness. Could not have failed.
 A net steady flux is the k=0 magnetic partner, frequency nought, not seen by the voltage formulation.
 Next order (phase speed, c/c0-1 over (kd)^2): cubes [100] -0.0208 both (= -1/48), [110] -0.0143 and 0.0000, [111] -0.0025; Kelvin [100] -.0021, [110] -.0062/-.0031, [111] -.0055;
 40 cells evened about -0.0065 (split .0001-.0016), raw about -0.0104 (split .0007-.002). No term linear in k (no optical rotation).
 GRB birefringence d=6: |k|<~1e-32 GeV^-2 (Kostelecky-Mewes 2013, 100826A). dv = 2 k E^2. Cubes at 3.5e-29 m: k=2.2e-28, excluded by 2e4; Kelvin 5e-29, by 5e3.
 At 1e-31 m: 1.8e-33 and 4e-34: allowed. Edge: 2.3e-31 (cubes), 5e-31 m (Kelvin). Foam without order: split averages out, only -0.0065..-0.0104 dispersion left:
 E_QG2 = 5e13 GeV at 3.5e-29 m against 7e11 (LHAASO time) and 1.7e13 (air showers, subluminal): allowed by about 3.
 So an ORDERED foam at the four-port spacing is dead by birefringence. This is not in the test note.
Q1918 holds: raw 2.08-2.12, evened 2.03; Kelvin settled 2.0135-2.0140, mu = 2/3 of area to 1e-4. 2/3 is an identity for equal pressures, 120 degrees (could not fail); size could.
Q1919: equal walls, 60 boxes of 20: g_e+g_m = 0.10 raw, 0.023 evened; d_max 2.1e-36, 3.5e-36 m < Planck 1.6e-35: holds. Spread ohms/speed 2.5 (raw), 3.6 (evened) for traces, 1.9-2.1 for
 one ray's polarisation: "at least three times" is likely to fail on thrown boxes. Same formula with centre-of-mass middles: 4.2e-36 raw, 1.7e-35 evened: fog back.
 Tolerance: 5% independent error of thickness gives g=0.0017; so at 3.5e-29 m each wall must keep its share to about 6e-12, at 1e-31 m to 4e-8.
Q1920 cubes holds exactly. Kelvin [110] 0.450, [111] 0.568, [100] 0.703 c/d: line FAILS in [100].
Q1921 holds: 0.1: 1.842; 0.5: 1.23. General words "between 1 and 1.414" only for cubes: equal walls on thrown foam give 1.45.
Q1922 identity (operator + constant*mass). -1 only deep under the floor: r=(Z-1)/(Z+1) with Z imaginary; |r|=1, phase goes to +1 AT the floor.
Q1923 cost: cubes 1.588, Kelvin 1.786, WP 1.792, evened 1.70, thrown 1.55-1.57 (single cells 1.36): holds, thrown close to the lower rim. Edge: averages 1.0 (on-site), self-consistent
 phonons cubes 0.609, Kelvin 0.69 => 0.6-1.0; holds. True edge not known; for on-site cubes both methods are too low by 1.2 / 1.36.
Q1924 own number not possible without the older net's definition.
Q1925 second order: cubes .036 (at .61) to .096 (at 1.0), Kelvin .015-.032: under a fifth; second order AT the edge is an extrapolation.
Q1926 cubes 518x cost, Kelvin 404x; over edge 400-850: holds. But "only a rule that keeps charges out of each other's place does" does not follow: fermions with one a voxel in a half-filled
 band are a METAL (f-sum: plasma floor about 0.03 c/a) and mirror light as well; needed is a FILLED band / empty vacuum; and a large own cost (mass) of a plain charge works too.
Q1927 f at the edge ~2e34 Hz -> (2.4e-4/2e34)^2 ~ 2e-76: holds if the change is continuous.
Q1928 identity (equal stores, S = U v_g for any lossless Bloch wave).
377 ohms: Z = sqrt2 k eta_w -> k*eta_w must be 266.6 ohm; nothing predicted: eps_w = k eps0, mu_w = mu0/(2k). Index sqrt2 is the only prediction.
Uniform index+ohms: scattering vanishes at order k^4 only; rest from the spread of the (kd)^2 term, order k^4 (kd)^4: negligible at 3.5e-29 m (1e-27 per m at PeV).
Circuit (d): thin walls lump to C_f = eps0 A_f/h_f (eps_w A/(k h)) and one coil a seam L_s = 2 k mu_w A_tri/l = mu0 A_tri/l, because sum over 3 walls of h_f*dist = 2 A_tri.
 The magnetic half sits IN THE WALLS; seam coil is the sum of three half-walls. Same long waves, ohms; NOT same circuit at (kd)^2: seam circuit cubes -1/24 on axis, no birefringence;
 thin walls -1/48 on axis and birefringent; true sheet has mutual inductance between seams of one wall (adding it alone gives 0 on axis, truth is midway).
(e) even inside for alternating fields down to nought = perfect conductor. Then a steady field is kept out too (switching on is alternating). London depth < k d with whole charges needs of order
 200/k^3 mobile charges a voxel (k=0.1: 2e5). J = 0 between such grains must be put in by hand.
(f) wall speed 1.414 c; on cubes along an axis walls run straight, so a front runs at 1.41 c. Shin-Shen-Fan: eps=a/(a-b), mu=2(a-b)/a, simulated n=1.4.
