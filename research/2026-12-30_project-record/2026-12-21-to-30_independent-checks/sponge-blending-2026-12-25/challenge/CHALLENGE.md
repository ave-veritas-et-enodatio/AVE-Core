# Challenge of the blending check (own code: own.py, law.py, chiral.py, small.py; outputs n45.txt; rerun/new/weight_level_G23.txt)

## Method
H = alpha.p + beta M. With chi(+-) = R +- iL the zero waves split: (sigma.p - iM) chi+ = 0, chi- = i sigma_y conj(chi+).
Two components, GMRES. In the basis (chi+, chi-) gamma5 and beta are both off-diagonal with the same overlap C = <chi-|chi+>, so
"share of a uniform offset that is felt = c" is a theorem. Densities: psi+^dagger psi- = 0 at every point, so both new halves have equal density (theorem).

## Numbers reproduced (N = 45; worker N = 63)
c at x = 1, 3, 6, 12: D 0.9437 0.6336 0.2652 0.0646; G 0.9026 0.4610 0.1239 0.0240; C 0.9614 0.7388 0.4421 0.2230.
Small x: (1-c)/2x^2 = 0.0295 (D), 0.0526 (G), 0.0201 (C on grid), exact sum for C 0.0201685. Note's own sponges: K = 0.0519 (Voronoi G), 0.0238 (K1), 0.0341 (K2).
(2+c)/3 for the speed: 2e-6 to 1e-4 on G, C; on Voronoi G 0.004 low, D 0.030 low at 12.
True-left flow on the new right half: (1-c)/6. Confirmed. True-left flow on new left (1+c)/2; over the speed this gives the axial shift (1-c)/3.

## W limit
174.10 GeV times y. J=0 bound m^2 < 4 sqrt2 pi/G_F = (1234 GeV)^2 is in print (Chanowitz, Furman, Hinchliffe, opened), and 1.0 TeV for a charged lepton with a weightless neutrino.
x = 3.09e-11 / 8.8e-14 (174), 2.2e-10 / 6.3e-13 (1234), 3.9e-10 / 1.1e-12 (2188). Reproduced.
Loop only: stiffness = |M|^2/(16 pi^2) [ln(L^2/G^2) + C - 5/3]. With the voxel as the cut the bracket has no fixed sign, so 2.2 TeV is a size and not a bound.
To reach x = 1 the W's weight would have to cancel to 1.5e-19. That is the only way round and it is a setting by hand.
Like labels: no cap at all, and that is what the note says it has (sections 3 and 10; "not the measured 174 GeV one").

## Measured limits
Opened: Z listing (g_V^e -0.03817(47), g_A^e -0.50111(35)), TWIST Table VIII (0.017, 0.023, 0.105) and VII (Q_RR < 0.30e-3, Q_LR < 0.63e-3), HFLAV 1.0002(11), PDG 2026 m_W 80.3625(77), PDG 2025 fit WITHOUT m_W 80.356(6) (worker used 80.359).
With 80.356: 1-c <= 0.0028. The axial row assumes G_F itself is not blended; muon alike and plain neutrinos make G_F weaker by (1-c)/2 and the axial shift falls to (1-c)/12, limit 0.017. The two rows are not independent. Order 0.002 to 0.004 stands.
First-row sum 0.9983(7) (PDG): if leptons are blended, quarks and neutrinos not, 1-c <= about 0.001. Conditional.
Speeds: worker's 8e-17 rests on 80 TeV photons, delta = 2 m^2/E^2. A 1.42 PeV photon has been seen since: 2.6e-19, so 1-c <= 8e-19, x <= 3 to 4e-9.
If light is retuned to the electron's speed, the plain neutrino is the faster one: 5.6e-19 (same paper), x <= 4 to 7e-9. So one retuning hides nothing.
Crab electrons, Lorentz factor 3e9: 6e-20 in print (hep-th/0507258); 2.3 PeV gives 2.5e-20 by arithmetic: x <= about 1e-9.

## What this does to "any strength is allowed" with like labels
It is not. At x = 1 the electron is 1.3 to 3.3 per cent slower than the filling. Everything whose speed is measured (light, quarks, other leptons) must be slowed alike to about 1e-19, or x <= about 1e-9.
A bias that commutes with the weak SU(2) is the same on both members of the doublet, so the neutrino is in the same sponge by itself. BL-5's case arises only with unlike labels, where the W's cap is ten times tighter already.
Adding a like-labelled right doublet alone, or a left partner to e_R alone, spoils the sums that keep the weak force consistent: sum Y^3 = 1/4 or -1, sum over doublets of Y = 1/2 (one family: 0, 0).

## Ways out looked for
1. Plus and minus that do not join the halves (potential +-V on the left half): halves pure at every strength, W untouched, no weight at zero (chiral.py). Speed 0.96, 0.68, 0.30 of v at 1, 3, 6 (D). Wave sits in the voxels' middles (fifth nearest walls 0.197, 0.172, 0.081). Gives no weight, walls hold nothing, speed limit applies. A gap in the list, not a rescue.
2. Bigger voxels: x = 1 at 174 GeV needs s = 1.1e-18 m, but 1-c is 0.04 to 0.10 there. Closed at every spacing by the couplings.
3. What unlike labels at the cap do give: M0 of 174 GeV to 2.2 TeV averages down to 0.511 MeV with an imbalance of 2.9e-6 to 2.3e-7, 1e10 times looser than the note's 3 to 9e-17. Same small number moved from a coupling to a balance. Any pattern of zero mean does it.

## Faults
BL-4: line Q1631 as fixed is about p+ - p-, the share of space; that run exists for G (mu 1.0 to 1.5) and lies inside. What fails is the note's "0.6 to 2.1 for unequal strength" and section 11's numbers. My rerun at grid 23: 1.38, 0.82, 0.35.
BL-6: note's own output (rest_G.txt) at 1 depth: "share of the wave within a depth of a wall 1.00 on 1.00 of space", so it could not show anything there. Density max/min is 1.18 to 1.36 at x = 1.
BL-C5: at x = 0.2 density max/min is 1.007 to 1.013 (rms 0.0017 to 0.0036), about a per cent and not a part in a thousand.
BL-C6: 11.3 dB and 16.3 dB for the cube at 2 depths (he: 10.9, 15.9). G at 12: 0.6745 (gyroid) or 0.6705 (Voronoi) against 0.6747. 2/3 is no floor: D is at 0.658.

## Could not open
LEP/SLD coupling table; TWIST limits on a right-handed W; the PDG 2025 Standard Model review's own fit table (80.359).
