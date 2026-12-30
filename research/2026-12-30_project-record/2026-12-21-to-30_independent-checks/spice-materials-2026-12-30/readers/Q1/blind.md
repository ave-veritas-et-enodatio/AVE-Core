# Q1 blind (written before page, notes and scripts were opened). Code: net.py, b1.py, b2.py, b3.py; output b3.out
Units: a = 1e-31 m, 471.113 ohms, c = 299,792,458 m/s. C = eps*wall area/centre distance, L = mu*area of the ring of voxel centres/seam length.
- Cube: C = 7.0803e-43 F a wall, L = 1.57146e-37 H a seam. (3 walls, 3 seams a voxel.)
- Kelvin, same volume: seam 0.44545 a; square wall 1.1151e-43 F, hexagon wall 3.3453e-43 F (3 : 1), seam 1.9799e-37 H. 7 walls, 12 seams, 6 corners a voxel.
- Waves: cube 2 of 3 levels at every wavelength, third exactly 0 (held charge). Kelvin 7 levels: 1 zero, 2 light, 4 more at 4.5 to 5.2 c/a for long waves, never under 3.17 c/a; so 6 with a beat at every wavelength.
- Lag at 20 voxels a wave, both swings: cube 0.4107 / 0.2055 / 0.1370 %. Kelvin edge 0.1019 / 0.1019, face diagonal 0.1431 / 0.1021, corner 0.1292 / 0.1292 %.
- Diamond, coil round each ring of six, all equal, voxel = one node: 2 waves at EVERY wavelength (4 links minus 2 nodes a cell), lag 0.411 / 0.512 / 0.547 %, the pair never splits.
- Voronoi foams, 120 voxels, 3 seeds, Bloch waves: chance points by shape 0.225 to 0.294 %, evened points 0.140 to 0.158 %; long-wave pace exactly c, no split. Same foams with values off the shape: lag 0.23 to 0.78 %, long-wave pace moves by up to some 7 %, depends on direction, and the two swings SPLIT by 0.1 to 4.5 %.
- Lag of visible light along an edge: 1.03e-49 (400 nm), 5.4e-50 (550 nm), 3.4e-50 (700 nm).
- Zero-point: cube 2.3876 hbar c/a = 754,850 J; Kelvin 11.82 hbar c/a = 3.737e6 J (0.80e6 of it in the two light levels); diamond 0.27e6 J a node; Voronoi foam 5e6 (evened) to 8e6 J (chance).
- Theorem expected: for any closed 3D tiling of a big box, walls minus voxels levels move, V - W + S - corners = 0, and exactly three slow branches start from the three even fields, one is the held-charge field, so 2 are light. Rests on "the coils see only the sum of voltages round the seam" (that IS the curl, Faraday's law) and on d of d = 0. Put in: the curl. Comes out: number of waves, no push-pull wave, no loose charge.
- Equal pace in every direction and for both swings does NOT come from the rule: it needs the by-shape values (sum of C d d over the walls = volume, exact for Voronoi) or a symmetric grid.
- Other nets: one node voltage, coil in each wire: 1 wave. Beads: 3. Voxel store to ground alone: still 2 waves (the store never gets current). Store plus a coil across every wall: 3 waves, all with a floor. So the walls' missing coil plus the missing store decide.
- Walls of one voxel sharing a store (capacitance matrix not diagonal, as in finite elements): lag along an edge goes 0.41 %, 0.002 %, -0.41 %. So lag's size AND sign rest on "one farad per wall and no tie inside a voxel".
- A coil round a seam has no two terminals of its own: it is a flux-sum round 3 or 4 walls; a real net of wires has mutual inductances of long reach, not one henry per ring.
