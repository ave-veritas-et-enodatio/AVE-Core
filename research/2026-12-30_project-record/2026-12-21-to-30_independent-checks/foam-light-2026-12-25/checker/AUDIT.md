# Audit of "light through voxels at one potential each" (Q1917 to Q1928), the Volume 9 circuit, and living section 9YB
Order kept: own work and own_verdict.md first (test note only), then scripts and outputs, then the result note, then vol9.md and 9YB.md.
Own code in own/. Saved scripts were only copied to rerun/ and used as a library for one cross-check; the mechanical rerun is another helper's.

## 1. Translation into standard words
Perfectly conducting polyhedral grains, thin dielectric gaps. In a gap: TEM wave, capacitance eps_w/t per area, inductance mu_w t per square. Seam: voltages add to nought,
one common current. Voltage constant on each gap in the long-wave limit: a capacitor network. Magnetic half: in-plane field h = surface gradient, flux mu_w t h kept at seams.
The translation in the note is right.

## 2. Q1917 proof, and its reach
Electric: phi_i = E.x_i gives charge balance if t_f = k|x_j-x_i|, the wall is flat and stands square on x_j-x_i (then the sum is E . sum A n = 0 for a closed cell).
sum A_f h_f n n = V*1 gives eps = eps_w/k. Magnetic: h = projected uniform H is curl- and divergence-free on a flat wall of constant t; at a seam sum t_f nu_f = 0 because the middles
round it close a polygon in the plane square to the seam. Energy gives mu = 2 k mu_w. So n^2 = 2 exactly, isotropic, Z = sqrt2 k eta_w.
Used: FLAT walls, SQUARE on the line of middles. That is Voronoi with its generating points, and power diagrams with their generators. Nothing else is covered:
 40 cells, no order (6 boxes)         n^2              speed by direction   two waves part by up to
 generating points, Voronoi or power  2.000000         0                    0
 centres of mass, thrown points       2.015 to 2.027   1.4 % mean           1.1 %
 centres of mass, evened 3 times      2.0005 to 2.0008 0.18 %               0.11 %
 equal walls, thrown / evened         2.10 / 2.03      4.1 / 3.1 %          2.6 / 2.0 %
 settled Kelvin / Weaire-Phelan, share of centre distance: 2.0042 / 2.0047 (isotropic by symmetry); equal walls 2.014 / 2.015
 settled boxes of 40 (own minimiser, coarse mesh, no neighbour swaps, some walls shrank to nought): 2.014 to 2.016, 2 %, 1 %
Cross-check of the centre-of-mass case with THEIR library on their boxes 1, 2, 6, 7: 2.0244, 2.0275, 2.0009, 2.0009; spread 1.3, 1.9, 0.18, 0.23 %.
Curved walls: no thickness can save the magnetic half exactly, div(t P H) = 0 needs mean curvature nought and t constant, and 120 degrees then needs equal t.
Fog with centre-of-mass middles: g = 0.0136 (thrown), 0.0002 (evened): voxels closer than 4e-36 / 1.7e-35 m for the 3.3 PeV light. The fog is back.
Tolerance with the right middles: 5 % independent error of thickness gives g = 0.0017 (goes with the square). Clear sky at 3.5e-29 m needs g < 2.3e-23, so the share must be kept to 6e-12; at 1e-31 m to 4e-8.

## 3. Two waves and no third
Topological: for k != 0 the constant voltages that close round every seam are potential differences, N of them; at k = 0 there are N-1+3. So exactly two rise, at any thickness of wall. Could not fail.
N motions at rest = charges at rest. A steady even magnetic flux is a separate solution at frequency nought (k = 0 only). No seam or corner modes below about c_w/t.
Beyond the long-wave limit (phase speed, c/c0 - 1 over (k d)^2), own finite elements, and the same from their library:
 cubes   [100] -0.0209 both    [110] -0.0143 and 0       [111] -0.0025 both
 Kelvin  [100] -0.0021 both    [110] -0.0062 and -0.0031 [111] -0.0055 both
 40 evened: -0.0053 to -0.0070, split 0.0001 to 0.0016; 40 thrown: -0.0086 to -0.0116, split 0.0007 to 0.002. No term linear in k.
Dv = 2 k E^2: cubes at 3.5e-29 m k = 2.2e-28 /GeV^2, Kelvin 5e-29; gamma-ray bursts allow about 1e-32 (Kostelecky, Mewes 2013, GRB 100826A, d = 6 table). So ordered foam at that spacing is out by
 5,000 to 20,000; at 1e-31 m it passes (1.8e-33, 4e-34). Largest spacing about 2e-31 (cubes), 5e-31 m (Kelvin). For foam without order the split averages out (inferred), the slowing does not: quadratic scale
 5e13 GeV at 3.5e-29 m (cubes on axis 2.8e13), against 7e11 (LHAASO burst timing) and 1.7e13 (air showers, slower photons): passes by 2 to 3 only. None of this is in either note, although their stored count file shows the split.

## 4. 377 ohms
Z = sqrt2 k eta_w, so k eta_w = 266.6 ohm is chosen: eps_w = k eps0, mu_w = mu0/2k. Only n^2 = 2 is an outcome. The note says it does not explain 377: right.
The share is sufficient, not needed: cubes, rhombic dodecahedra and Kelvin with equal walls have one number of ohms too; without order only t/eps_w ~ h and mu_w t ~ h are needed.
Uniform index and ohms remove the k^4 scattering only. What is left goes as k^4 (kd)^4: about 1e-27 per m at 3.3 PeV, 3.5e-29 m (estimate): nothing seen.
Fog bound for equal walls: own 60 boxes each: g = 0.101 and 0.023, d < 2.1e-36 and 3.5e-36 m. Agrees with 0.097 and 0.020 to 0.022.

## 5. The two pictures
Thin walls lump to C = eps_w A/(k h) = eps0 A/h and one coil per seam L = 2 k mu_w A_tri/l = mu0 A_tri/l (A_tri: area spanned by the middles round the seam, l: seam length), because sum h_f*dist(foot, seam) = 2 A_tri.
Same long waves and ohms. Different circuits beyond: seam circuit on cubes -0.0416/-0.0208/-0.0139 with NO split; end of light on cubes 0.318 against 0.354, Kelvin axis 0.58 against 0.70 (their stored numbers).
In the thin-wall foam the magnetic half is IN THE WALLS; seams hold nothing. As a circuit each wall couples its seams (mutual coils). On cubes along an axis: single coils -1/24, with mutual coils and one voltage a wall 0, truth -1/48 (by hand).
Coil size matters: right capacitors with all coils alike: 6 % by direction, two waves part by 5 % (own, 40 evened). Neither note states the coil's size; it is only in the scripts.

## 6. Inside even up to light's end
Must hold from the lowest radio beat up, so the inside is a perfect conductor; a steady field that is switched on is then kept out too, and flows in the walls. Neither note says what this asks: a London depth below k d with charges of e and speed c
needs about 200/k^3 mobile electrons a voxel (own estimate; k = 0.1: 2e5), or some 11/k^2 plain charges, against "one plain charge to a voxel" in Q1926. That none of them crosses the wall is a separate assumption.

## 7. The lock
Cost: own 1.588, 1.786, 1.792, evened 1.70, thrown 1.55 to 1.57; three contacts 1.2285, four ports 1.408: agrees. Self-consistent phonons, cubes in closed form: can stand 0.609, lies lower 0.896: agrees. Published 0.299 -> 1.196: agrees.
But 0.61 is where a state can first stand, not an edge; in the only tried case the truth 1.196 lies above averages (1) and above 0.88. With the loose state's second-order gain counted cubes go from 0.90 to about 1.08 (own). So "0.61 to 1.03" likely misses the edge.
400 to 850: arithmetic right (518 to 850 cubes, 404 to 593 Kelvin).
"What does is that electrons share no place" does not follow. Electrons at one a voxel with the note's own freedom to cross (t = hbar c/2a) are a half-filled band, a metal: f-sum rule, -<Tx>/t = 0.668, plasma floor 2.4e35 Hz at 3.5e-29 m
against 4.1e35 Hz for the note's plain charges in step. Light is mirrored either way. Needed is no mobile charge at rest energy: full bands with a gap, or none there. The note's own source on grains has a metallic side for normal electrons.
A plain charge with a rest cost above the hops would also stay out.
Q1925 second order at the edge is an extrapolation, fine as said. Q1927 assumes a continuous edge.
Front: at a crossing of four walls the load is three lines in series, half goes on: 6 dB a seam: right.

## 8. Faults: see the list returned (F1 to F11).
## 9. Directly verified / inferred / not checked
Direct: everything with "own" above. Inferred: averaging out of the split without order, the residual scattering, London-depth count, settled boxes (coarse). Not checked: sections 9CE, 9TD, 9GN, 9PA, 9WB; "metal grains do all of this"; the "opposite" row for WP and boxes (Kelvin 14/6, fcc 12/4 by hand agree); vol9 sections 3.1, 3.2, 4, 5; book lines.
