# Q3 blind (written before page, notes, scripts were opened)
Scripts of mine: b1.py (even nets), foam.py + b2.py (random foams), b3.py, b4.py (one electron half on a foam, matrices only).
## Held charge
Cube 1e-31 m, 471.113 ohm: C = a/(Zc) = 7.080e-43 F on a wall, L = Za/c = 1.571e-37 H round a seam.
One whole e on one voxel: U = (e^2/2C) G0.
- cube: G0 = 0.252731, endless 4,581 J. Box with even counter-charge: 8: 4,072; 16: 4,326; 32: 4,453; 64: 4,517; 128: 4,549 J. Falls short by 0.2258/n of e^2/2C (n = box edge in voxels), so 1.4 % at 64.
- Kelvin, same volume, C = eps A/d (hex 3.345e-43 F, square 1.115e-43 F): endless 5,154 J; box of 64 cubic cells (524,288 voxels) 5,103 J.
- If ohms mean something else for Kelvin's net, 5,154 rescales by that.
- Random foam (Voronoi, 1000 voxels, 3 seeds), box-corrected: Poisson points mean 4,523, rms 461 J (10 %), 3,348 to 6,940; hard-core 0.7: rms 258; relaxed 5 times: 4,943, rms 178 (3.6 %); relaxed 30: 5,056, rms 67 (1.3 %).
U grows as 1/a. It is about 5.6e16 times mc^2.
## Electron in known physics
dm/m = (3 alpha/2 pi)(ln(Lambda lambda_C/hbar c)+1/4). At 1e-31 m: 15.0 % (cutoff hbar c/a), 15.4 % (pi hbar c/a). At 3.5e-29 m: 13.0 and 13.4 %. With the charge itself growing (electrons only) 14.3 to 14.7 %. So "13.4" is right for 3.5e-29 m, "some 15" for 1e-31.
The 1/a part cancels by exclusion: energy (U_i/2)(n_i-1/2)^2 is the same for n_i = 0 and 1 when each place, on average, is half filled: one more charge stores nothing extra on site. Needs: (1) filled levels that are the mirror of the empty ones (n = 1/2 everywhere), (2) fixed counter-charge of 1/2 per state, (3) weight only as a tie between two halves (chiral symmetry). Break (3), as with Wilson's tie, and an alpha hbar c/a push comes back and has to be trimmed. All borrowed (Weisskopf 1939).
What is left on an uneven foam is not U's scatter times 1/2. For a half (one hand) tied by i sigma.n, <n_i>-1/2 is a pseudoscalar of the surroundings: it needs an odd loop that is not flat (triangle round a seam gives zero), so it is small, opposite for the two halves, and zero for every voxel with a mirror. Counter-case to try: a tie between unlike places (voxel to wall to seam, Kahler-Dirac), where every net is two-colored and n = 1/2 exactly on ANY foam.
My size: on-voxel push rms 1.3e-4 hbar c/a; long-wave white level v some 1e-5 to 2e-4 (box-limited).
Free path = 2 pi lambdabar^2/(v^2 a). At 2.3 PeV, a = 1e-31: 0.5 m for v=1e-6, 3 cm for 4e-6, 5 mm for 1e-5, 0.02 mm for 1.5e-4. At fixed v goes as 1/a (350 times longer from 3.5e-29 to 1e-31), and as 1/E^2.
2.3 PeV circle in 112 microgauss (Crab, LHAASO 2021) = 6.85e14 m. Allowed v = 2.6e-14.
Counter-cases that should escape: foam even at long waves (push white level going to 0 as k to 0), trims of each voxel, mirror-symmetric voxels, two-colored tie, foam that reshuffles fast (averages, but then takes or gives energy), nets with no preferred foam.
## Walls off by 10 % (rms), light of 1 PeV
Rayleigh from shape: l = 6 pi/(k^4 a^3 d^2) = 2.9e9 m, walls only; half that with seams as well.
## Third question
Yes: a small island at its half-charge point: E = Ec(n - n_g)^2 with n_g = 1/2 gives the same energy for n = 0 and 1. Single-electron box, Cooper-pair box / charge qubit; quantum dot tied to a filled band (mixed valence) with large quantum capacitance. It has only two rails (the second extra charge pays in full), needs a gate offset of exactly half, kept everywhere, and Pauli exclusion or a big Ec. In SPICE a B source / Q= capacitor can mimic mean energy curve, not the sea's correlations.
