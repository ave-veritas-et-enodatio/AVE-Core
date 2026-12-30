# Own verdict on the frozen tests H1 to H6 (written BEFORE opening the result note, the saved scripts or the saved output)

Item: Whole turns and h (key whole-turns). Auditor's own work only.
Frozen file read: research/2026-12-22_contact-pattern-medium-whole-turns-and-h_prereg.md.
For definitions only I also read the two earlier frozen notes it leans on
(2026-12-21 ...wave-and-charge-count_prereg.md, 2026-12-21 ...lock-and-mass_prereg.md) and the six-row
table W1 to W6 (lines 373-380) of 2026-12-21_boundary-backreaction-and-whole-turns_note.md.
I have NOT opened the result note, wh_sums.py, lk_field.py, cp_bloch.py, corpus_loader.py or sums.json.

Own code (all in /home/user/audit/run2/whole-turns/own/):
- aud_net.py   own srs net from the textbook description (I4_1 32, positions 8a, cube side 2 sqrt2 d),
               own search for ten-rings and for cells, own Bloch matrices d0 (4->6), d1 (6->6), d2 (6->4).
- aud_sums.py  long-wave speed, S and T on grids, Green functions of the two nets. Log: aud_sums.log, numbers: aud_sums.json.
- aud_block.py own real-space block of 4x4x4 cubes (512 spheres, 768 contacts, 768 ten-rings), integer matrices. Numbers: aud_block.json.

Units d = kappa = rho = 1 unless shown.

## What my own net gives (structure, needed by everything else)

- 4 spheres, 6 contacts, 6 ten-rings, 4 cells per repeating cell. No closed loop shorter than ten. Every contact on 10 ten-rings.
- Each cell is bounded by 3 rings, each ring belongs to 2 cells. d1 d0 = 0 and d2 d1 = 0 to 1e-14; ranks 4, 2, 4 at a general wave vector.
- The net of cells has the same Laplacian spectrum as the net of spheres at every sampled wave vector (difference 5e-15).
- 1 - P(image of d1) = P(image of d2^dagger) to 9e-16, so the least ring energy at fixed whole numbers is the Coulomb sum on the net of cells.
- Long waves: lambda/(kd)^2 -> 32.000000 for both waves in [100], [110], [111], [210], [321] and one random direction (to 1e-11). So c^2 = 32 kappa d^2 / rho holds in my work.
- Real block: 254 moving patterns = 768 - 511 - 3, d1 d0 = 0 exactly in whole numbers.

## Readings I took where the frozen text is open

A1. "Averaged over the same two grids" does not say whether the grid of wave vectors passes through k = 0. S does not care (k = 0 adds zero). T has a 1/k peak there. I ran both a grid through zero with the k = 0 point left out, and a grid shifted by half a step. They agree to 5e-6 at 96^3.
A2. "G_s ... over grids of 48^3 and 96^3 ... read at R >= 8 d" does not say how the two grids are combined. A finite grid is a periodic block, whose Green function is offset by a term in 1/N and bent by a term in R^2/N^3. I took 2 G_96 - G_48 (removes the 1/N term) as the frozen reading, and separately added a 192^3 grid to remove the R^2/N^3 term as my own better estimate. I report both.
A3. R "along [100], [110], [111]" I read as two units on the same kind of sphere (or cell), one lattice step apart n times: steps of 2.828 d, 4 d, 2.449 d. The four kinds of sphere are not all alike for a given direction, so I report the spread over them.
A4. "A state is unchanged when any one contact number gains a whole turn" I read as: the wave function itself is unchanged (no phase). If only the state up to a phase is meant, each partner takes the values hbar (n + theta/2pi) with a fixed theta on each contact, and the count at a sphere is offset by a fixed non-whole amount. Whole-ness in H1 needs the strict reading.
A5. H5 and H6 speak of "an admitted count". I apply them to whichever count H3/H4 admits.
A6. "Whatever kappa, rho and d are" in H2 I take as: the product is a pure number (kappa, rho, d and hbar cancel), which is a matter of algebra, not of sampling.

## Verdicts

### H1 whole: PASS, on paper. True by construction once Q and P are put in.
- With [a, p] = i hbar on a contact and the wave function unchanged under a -> a + 2 pi, p has only the values n hbar. The sphere count is a signed sum of three such p, so it is a whole multiple of hbar.
- The sphere count Q_i is the generator of the shift of the zero mark of sphere i. The kinetic energy commutes with every p. The ring energy depends on the contact numbers only through ring sums (M2), and every ring through sphere i enters by one contact and leaves by another, so exp(i ring sum) commutes with Q_i. My integer check: d1 d0 = 0 exactly on the 768-contact block. So Q_i is kept in time on each sphere separately.
- Nothing in this could have come out otherwise. It is the Gauss law of any angle-valued field with this freedom. The whole-ness is put in by the two clauses "the number is an angle" (P) and "a state is unchanged by a whole turn" (Q); the conservation is M2 restated. See A4 for the reading it depends on.

### H2 tie: PASS. Product = 1/4 exactly in the far field; within 2 per cent at every sampled R >= 8 d.
- Sphere units: energy Q1 Q2 G_s(R)/rho with Q = hbar. Cell units: (2 pi)^2 kappa G_c(R) (derived above from the projector identity).
- R G(R) -> sqrt2/pi = 0.450158 d for both nets. My numbers, own three-grid estimate, means over the four kinds of site: [100] 0.44882, 0.44934, 0.44962, 0.44977 at R = 8.49, 11.31, 14.14, 16.97; [110] 0.45031, 0.45029, 0.45025 at R = 8, 12, 16; [111] 0.45122, 0.45076, 0.45055, 0.45044 at R = 9.80, 12.25, 14.70, 17.15.
- Strengths: alpha_sphere = hbar R G_s /(rho c) -> g^2/(4 pi); alpha_cell = (2 pi)^2 kappa R G_c /(hbar c) -> pi/g^2, with g^2 = hbar/sqrt(kappa rho) and c = sqrt(32).
- Product = (2 pi)^2 (R G_s)(R G_c)/32. Far field: (2 pi)^2 (2/pi^2)/32 = 1/4 exactly. At the sampled R >= 8 d: 0.2485 to 0.2512 (three-grid, site means); 0.2466 to 0.2506 with the plain 48/96 combination (the low end is the finite-block bend at the largest R, not the net). Over all pairs of site kinds: 0.2459 to 0.2530. Largest departure from 1/4: 1.7 per cent (48/96), 1.2 per cent (three-grid). Inside the frozen 2 per cent.
- kappa, rho, d and hbar cancel from the product by algebra.
- Could it have failed? Only in the weak sense that the net's short-range corrections at 8 d might have exceeded 2 per cent. The value 1/4 itself is forced: for any angle-valued field with a wave limit, the two strengths are hbar/(4 pi eps c) and pi/(mu hbar c) and their product is 1/(4 eps mu c^2) = 1/4. It is Dirac's condition. The "units multiply to h" statement (expected in X2) is 2 pi times hbar, i.e. the two assumptions P and Q multiplied; it is not a finding.

### H3 light with the cell unit as the charge: FAIL.
- S = 1.798535 (48^3 and 96^3 agree to 3e-8; grids through zero and shifted agree to 2e-8). Own block of 768 contacts: S = 1.796352, and every one of the 768 rings has that same swing.
- I re-derived sigma^2 = (g^2/2) S from the zero-point spread of each moving pattern.
- g^2 = pi/alpha = 430.511. sigma = 19.676 rad = 3.132 turns. Threshold 0.1 turn. Fails by a factor 31.
- Opposite limit: lowest excitation one unit of p round one ten-ring, 10 x hbar^2/(2 rho) = 5 hbar^2/rho = (5/(4 sqrt2)) g^2 hbar c/d = 380.5 hbar c/d. The ring energy as an addition: its matrix element to that state is kappa (first Fourier term of the ring energy), against a gap 5 g^4 kappa; ratio 1/(5 g^4) = 1.1e-6. The limit applies.

### H4 light with the sphere unit as the charge: PASS.
- g^2 = 4 pi alpha = 0.0917012. sigma = 0.28717 rad = 0.045704 turn (block: 0.045676). Threshold 0.1 turn. Passes by a factor 2.2 in swing, 4.8 in g^2 (the swing reaches 0.1 turn at g^2 = 0.439).
- The frozen "for scale" figure reproduces: 4D cubic grid, 1/g^2 = 0.643, equal sharing gives 0.1403 turn.

### H5 moves: FAIL for the admitted count (the sphere count).
- By H1 the sphere count is kept on each sphere separately; no term of the energy moves it. So a sphere unit cannot pass to a neighbouring sphere under the medium's own rule. This is by construction (the model has nothing that carries the count).
- Reported number for the cell unit, which is NOT the admitted count: T = 0.065333 (96^3 shifted), 0.065328 (96^3 through zero, k = 0 left out), limit 0.065335; block 0.062964. I re-derived exp(-pi^2 T/g^2) as the overlap of the two resting Gaussians and checked it by direct matrix algebra on the block. Exponent at g^2 = 0.0917012: 7.032 (overlap 8.8e-4).

### H6 mass: FAIL.
- G(0) = 0.782197 on both nets (48/96: 0.782198; 96/192: 0.782197). Energy of one unit = pi G(0)/(2 sqrt2) = 0.868802 in units of its own strength times hbar c/d; the same number for the sphere unit and the cell unit.
- Electron: d = 0.8688 x alpha hbar c/(m_e c^2) = 0.8688 x 2.81794 fm = 2.448 fm = 2.448e-15 m. That is 4.9e12 times the bound 5e-28 m. At d = 5e-28 m one unit weighs 2.5e12 MeV.

### Overall (frozen wording)
- Whole: WHOLE AND TIED (H1 and H2 hold) - both true by construction.
- Which: cell count RULED OUT (H3 fails), sphere count ADMITTED (H4 holds).
- Charge: NOT YET. Missing: motion (H5) and the weight (H6, by a factor 4.9e12 in d).

## Reported items, my own answers
- Lowest excitation where light does not survive: 5 hbar^2/rho = 380.5 hbar c/d at g^2 = 430.5.
- Exponent for a cell unit's passage: 7.03 at g^2 = 0.0917.
- Time reversal: if the number a is unchanged by time reversal, p flips, so the sphere count flips and the cell count keeps its sign. If a flips, the sphere count keeps its sign and the cell count flips. So the sphere count can be an electric charge only if the number itself reverses with time.
- Strong reading of M2: every sphere count is zero; reading R counts nothing. Only the cell count is left and H3 rules it out, so no count is admitted.
- W1 to W6 from Q alone: Q makes every wave a quantum oscillator, so W1 (same h at all frequencies the wave theory covers), W2 (the black-body law), W5 and the single-unit states of W6 are the standard consequences of the rule that was put in. W3 needs rotation symmetry, which the net has only for long waves. W4 and the "never counted twice" half of W6 are statements about the absorber, which this model does not contain. None of this is derived; it is Q restated.

## Could not decide
Nothing among H1 to H6. What I cannot check from here: the bound 5e-28 m itself (taken from the frozen text), and the place of the change-over on the srs net (the frozen note does not attempt it).
