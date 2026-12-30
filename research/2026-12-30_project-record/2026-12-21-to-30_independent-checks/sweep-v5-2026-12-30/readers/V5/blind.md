# V5 blind notes (written before opening anything in src/ but the sheet)
Program: blind.py (own, no input from the sweep).

## Electron on an uneven lossless foam
Setup: steady speed, permittivity 1+d(r), d independent from voxel to voxel (flat noise at long waves), size l. First Born step.
- The electron's field is a pack of virtual light (Weizsaecker, Williams). Each voxel's difference scatters it into real light. No static foam can hand over more than the electron has, so light above E/hbar is forbidden. Then only the long-wave tail of the unevenness counts, never the voxel edge.
- light: 1/length = k^4 <d^2> l^3 / (6 pi). Electron: 1/length = 0.21 (alpha/2pi) 2 ln(E/m) times the light figure at k=E/hbar c, about 1/90 of it.
- So the electron ALWAYS goes about 90 times FARTHER than light of its own energy. l=1e-31, d of order one, 2.3 PeV: light 1.0e6 m, electron 9e7 m. Not 1/3 mm. Both go as E^-4 l^-3 d^-2.
- PeV light (1.4 PeV, 1.4 kpc) then has optical depth 6e12 d^2: independent voxels of 1e-31 m are put out by LIGHT already, and more strongly than by the Crab's electrons.
- The opposite: if the differences are not independent (neat rows, or a sum kept so noise falls as q^2), a factor (q l)^2 = 1e-18 rescues both. So the verdict hangs on the noise at long waves, not on "electron against light".
- Without the quantum limit the loss is alpha hbar c d^2/l^2 = 1.4e53 eV/m: nonsense, the light quantum would exceed the electron's energy.
- Neat rows: hbar G > 2E, forbidden, no loss at all.
- Cosmic rays of 1e20 eV would be far stricter than the Crab (E^-4).
- If the electron's own wave also feels the voxels, it scatters like light, without loss, but turned.
Shown: scaling, 1/90, forbidden region. Guessed: size of d, independence, that the foam answers linearly at PeV.

## Ladder
Two weights fix nought and step; 9 charged + 3 neutrinos = 12, minus 2 = 10, minus the unread lightest neutrino = 9.
My ladder (nought at e, one rung mu/e): mean miss 0.303, root mean square 0.343. Dice: mean 0.25 +- 0.048, rms 0.289 +- 0.043. So 0.31 against 0.29 can mix a mean with an rms: check. Finer steps (1/2 .. 1/12): no better than dice either way.
Quark weights run with the energy: "miss" depends on where they're read. "None hits" needs a stated tolerance.

## Counts, 46, depth, meter
- 67 bits: depends on the alphabet; a length of description is fixed only up to a constant. I'd get 50 to 80. No physical meaning by itself.
- 46: Coleman and Glashow 1998, TCP-even, renormalizable, turning-symmetric in one frame. TCP-odd ones and the non-turning ones (SME, over 100) come on top. So "46" is a floor.
- depth: alpha about 1e-8, electron/proton about 1e-7, light quarks worse. The weak strength, the Higgs' weight, neutrinos: never tested against depth. "No pure number" is too wide.
- 2 g/c^2 = 2.18e-16 per meter: light's pace against far-away rods and clocks; a clock alone 1.09e-16.

## Real materials
A "must miss" test is a test only if (1) the calculated number itself is pinned to an independent reference to 1e-4 (argon a/sigma 1.0902, 8.610 eps), and (2) the miss is boxed on both sides with sign. Otherwise any broken program passes. Argon's miss should be about 10 % too strongly bound, and the zero-point motion pays for nearly all of it.

## A4, A10, A9, A1, A2 (names only)
Guess: A4 = Maxwell's law and others are borrowed, so a "calculate" may be the law's work, not the drawing's. A10 = one sort of part: with two sorts, new ratios to turn, and more counts.
