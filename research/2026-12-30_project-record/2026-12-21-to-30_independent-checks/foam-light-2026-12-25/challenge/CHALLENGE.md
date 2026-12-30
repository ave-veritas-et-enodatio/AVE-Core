# Challenge of F1 to F11, FL-C1 to FL-C8, NEXT. Own code in own/ (cf.py, a1 to a9). Nothing outside this folder written.

Method: own periodic Voronoi and power foams, own six-point wall elements, own steady tables, own seam circuit; no code of the checker used. Saved scripts copied to rerun/ and used once (settled Kelvin, a8.py) and the second reader's middles.py once.

## Own numbers
- a1 (6 boxes of 40): generating points n2 = 2.000000, no spread. Thickness = share of centre-of-mass distance: thrown 2.017 to 2.029, speed by direction 1.4 % mean (1.9 most), two waves part 0.7 mean (1.0 most); evened 2.0006 to 2.0011, 0.18 %, 0.09 %. Equal walls: thrown 3.6 % (5.5), 1.7 (2.9); evened 2.2 (2.7), 1.0 (1.3). Largest square by direction 2.226.
  Kelvin and Weaire-Phelan with equal walls: ONE speed and ONE ohms in every direction (cubic symmetry): n2 2.0061, 2.0074; Z 1.2497, 1.2446.
- a7 power diagram with walls at 0.35 to 0.63 of the way: 2.000000 with generator distance. "Halfway" is not needed, "square on the line" is.
- a8 settled Kelvin, share of centre distance: eps 1.00146, mu 2.00133, both even in all directions: n2 2.0042, so ONE speed, index not sqrt2.
- a2 next order (c/c0-1)/(kd)^2: cubes -.02083 (both), [110] -.0142 and 0, [111] -.0025; Kelvin -.00205, [110] -.0062/-.0031, [111] -.0055. a4 evened -.0055 to -.0077, thrown -.0080 to -.0115, splits .0003 to .0024 with no fixed sign or axis.
- a3 seam circuit: cubes -.0417/-.0208/-.0139, no split; Kelvin [110] -.0145/-.0103. Right capacitors with coils alike: evened 3 to 8 % by direction and split, thrown 5 to 13 %. By hand: mutual coils with one voltage a wall give 0 on cubes along an axis (a7).
- a5 (60 boxes of 40): g equal .111/.020, centres .0127/.00019 (largest voxel 4.3e-36, 1.7e-35 m), share off by 5 %: .0026, going with the square. Clear sky at 3.5e-29 m asks g < 2.28e-23: share to 4.7e-12; at 1e-31 m 3.1e-8.
- a6: see below for bursts, band, edge, charges.
- a9: floors with couplings alike on all walls: Kelvin .85 to 1.03, evened .76 to 1.22, thrown .63 to 1.44 of the common one.

## Reasons, id by id
F1 The title says "at one speed on any foam"; the note's own Q1918 has 1.955 to 2.252 for the square with equal walls, and its own table says "no, IF walls go with the spacing". Middles are defined in the test note, which the note adopts for its words; section 7 has "flat walls halfway between the middles". 9YB defines nothing. But 9YB's status line says only "runs free, on any foam": two waves from nought on any foam, which is right. And settled Kelvin / Weaire-Phelan keep one speed by symmetry. So: narrower.
F2 The quotation drops the note's "or walls that hold charge back". The cited section 9CE says the ends "fill up, as electrons do in an insulator". With one state a voxel, one charge a voxel is a FULL band: no floor (own: 0). With two spin states it is half full: -<Tx>/t .668, floor 2.4e35 Hz: mirror. So exclusion alone is not enough, but the metal case needs a second state a voxel.
F3 The split is right. The note does show the end at short waves (Q1920: .450 and .472 on a face diagonal; "a thousand voxels to a wave") and says no limit for foam is worked. The missing piece is the consequence. Published d = 6: about 1e-32 for GRB 100826A, 1e-31 for three others. Own estimate (phase across 70 to 300 keV, z .71, no more than pi): 8e-32. Then cubes are out by 2,800 and Kelvin by 600, against 22,000 and 5,000 with the table. Out either way, for one crystal through all of space.
F4 Confirmed; no sentence in either note gives the coil's size.
F5 Numbers right. But the note says the check was at a thousand voxels to a wave, says the magnetic half is "along the walls; as parts, a coil in the ring", and Vol9 says it did not test thin walls. Each number belongs to its own model.
F6 First half is said in the very next bullet of the note and of 9YB. Value is 266.4 (376.73/sqrt2). Second half right.
F7 Confirmed.
F8 .61 is no edge: right. .299 -> 1.196 is right and stands in section 5, which gives 20 to 30 %; section 8 repeats it. The checker's 1.08 is reproduced, but the same correction moves the one solved case from 1.29 to 1.53, AWAY from 1.196: no evidence. Scaling both numbers of the swinging way by the solved case gives .83 for cubes, .93 for Kelvin; averages 1.2.
F9 Arithmetic right (1.96e5, 1,090) for charge e and top speed c. "At every beat" and "no losses" are both put in, which together are a perfect conductor; section 8 lists the inside as put in and gives a demand. A steady field still passes through the walls with the same mu, so no measured field is lost. The one plain charge of Q1926 is a supposition about what crosses, not about what is inside.
F10 The line's clause is about "such cells", with charge as free to cross as an electron. Walls that hold charge back are not such cells. The note's verdict begins "Holds, for charge that crosses that freely" and names the other way out.
F11 The sentence stands in the bullet on share walls ("that share times the wall's own ohms"); Q1921 is on cubes; 2.252 for equal walls is printed in Q1918.
FL-C1 Holds for the notion of middles. "3.6 per cent by direction" is the spread of the eps table; the speed's is 1.4 mean, 1.9 most. Ohms 1.1 to 1.2 % lower holds for the gap along the wall's normal; for the plain distance they are .7 % higher.
FL-C2 As F3; for boxes without order the split averages out.
FL-C3 True and said: "Inputs: light's speed and 377 ohms", "Why 377 is not explained"; 9YB "Put in". No fault.
FL-C4 Right: diagonal Hodge star on Voronoi/Delaunay. The test note of foamcell says "I can prove"; vol9.md reports it as a finding.
FL-C5 Two pictures, but the parts coincide: eps_w A/(k h) = eps0 A/h and 2 k mu_w A_tri/l = mu0 A_tri/l. Vol9 section 7 names the difference of the gap.
FL-C6 Mostly disclosed (section 8). FL-C7 Estimates disclosed; pairs are not mentioned. FL-C8 Disclosed in section 2 in bold, section 8 and 9YB; a title need not.
NEXT: mostly right. Changes: (1) settled cubic foams keep one speed; "halfway" not needed; (4) the burst limit is an order of magnitude, and holds for one crystal; (5) 266.4; (6) needs two states a voxel; and add NEW1.

## New
NEW1 Light is no difference of voxel potentials. Projection of light's wall voltages on all patterns "one number a voxel": 1e-22 or less (a4, 12 waves). Those patterns are the N motions at rest. If each voxel had one number and a wall's voltage were their difference, the sum round each seam would be nought, no flux could change, and there would be no light. "Each at one potential" must be read as "no field inside". The note never says so.
NEW2 "Every wave is lifted by one and the same floor" needs couplings that go with the capacitors. Section 3 says it; section 1 and 9YB drop it.

Not checked: sections 9TD, 9GN; vol9 sections 3.1, 3.2, 4, 5 against the books; settled boxes without order.
