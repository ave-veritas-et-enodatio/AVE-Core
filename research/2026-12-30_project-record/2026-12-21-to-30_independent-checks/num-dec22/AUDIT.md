# Numbers audit, key num-dec22

Constants (CODATA 2022): h=6.62607015e-34 J s, c=299792458 m/s, e=1.602176634e-19 C, k_B=1.380649e-23 J/K (exact);
alpha=7.2973525643e-3, m_e=9.1093837139e-31 kg, eps0=8.8541878188e-12, mu0=1.25663706127e-6, G=6.67430e-11, l_P=1.616255e-35 m; M_Z=91.188 GeV.
Scripts: const.py, srs.py, shells.py, topo.py (own construction of the srs net; no repository code run).
Short names: GRAIN = grain-sized-locks note; TKI = topo-kinematic note; BACK = back-reaction note; CENTRE = centre-of-energy note; BG = fixed-background note; DEF = definitions note.
Verdicts: OK = reproduced; SLIP / WRONG = see findings; NC = not computable here.

| statement | where | note | recomputed | verdict |
|---|---|---|---|---|
| hbar c | GRAIN §8 | 1.97327e-16 GeV m | 1.9732698e-16 | OK |
| reduced Compton length | GRAIN §8 | 3.8616e-13 m | 3.861593e-13 | OK |
| classical electron radius | GRAIN §8 | 2.8179e-15 m | 2.817940e-15 | OK |
| hbar c/d at 5e-28 | GRAIN §2, TKI | 3.9e11 GeV | 3.947e11 | OK |
| m_e c^2 / (hbar c/d) | GRAIN, TKI | 1.3e-15 | 1.295e-15 | OK |
| lambda/d | all | 7.7e14 | 7.723e14 | OK |
| d for lock mass | GRAIN §2 | 2.448 fm = 0.8688 r_e | 2.4482 fm | OK |
| shell charge of mass m_e radius | GRAIN §2 | 1.41 fm | r_e/2 = 1.409 | OK |
| step pi^2 kappa/6, share | GRAIN, CENTRE | 10.65 % | 1/(12 G0)=10.654 % | OK |
| flux per ring h/2e | GRAIN §8 | 2.0678e-15 Wb | 2.06783e-15 | OK |
| ten-ring area bound | GRAIN §8 | <= 7.96 d^2 | circle 7.958; planar decagon 7.694 | OK (upper bound) |
| B for h/2e through ring | GRAIN §2 | >1e39 T | 1.04e39 | OK |
| Schwinger-scale field | GRAIN §2,§8 | 4.4e9 T, 1.323e18 V/m | 4.414e9, 1.3233e18 | OK |
| gap in orders | GRAIN §2 | 29 | 29.4 | OK |
| V_yield, E_yield | GRAIN §2 | 43.65 kV, 1.13e17 | 43.652 kV, 1.130e17 | OK |
| 3a/2pi; ln; product | GRAIN §4,§8 | .003484; 34.28; .119 | .0034842; 34.280; .1194 | OK |
| excluded by five orders (1e-13 vs 1e-18) | GRAIN §4 | 1e5 | 1e5 | OK |
| xi, hbar/e^2, Z0, ratio | TKI §7 | 4.1490e-7; 4108.236; 376.730; 10.90498 | same | OK |
| L', C' | TKI | 1.370e-5 H/m; 8.119e-13 F/m | 1.37036e-5; 8.11940e-13 | OK |
| L, C at l_node | TKI §3.1 | 5.292e-18 H; 3.135e-25 F | 5.2918e-18; 3.1354e-25 | OK |
| mu0 xi^2, m_e/l, ratio | TKI | 2.163e-19; 2.359e-18; .0917 | same | OK |
| level table V, I, Z, P, E | TKI §3.2 | 5.110e5/3.95e20 V; 124.4/9.6e16 A; 6.36e7/3.8e37 W; 1.7e-30 | 510999/3.9465e20; 124.384/9.606e16; 6.356e7/3.79e37; 1.68e-30 | OK |
| contact impedance = Z0 | TKI §3.3, DEF §6.7 | 376.73 | g^2 hbar/e^2 = 1/(eps0 c) | OK |
| table 4.3 C, L, g^2 | TKI §4.3 | pi/a=430.5; 4 pi a=.0917; product 4 pi^2 | derived same | OK |
| alpha running ratio | TKI §5 | >=7 % | 137.036/127.955=1.0710 | OK |
| hbar c/M_Z | TKI §5, DEF | 2.2e-18 m | 2.164e-18 | OK |
| ln(lambda/l_P); alpha^7; 1/(4a) | TKI | 51.528; 1.10e-15; 34.26 | 51.528; 1.102e-15; 34.259 (a^6=1.5e-13) | OK |
| thermal = zero-point | BACK §7 | 7.1e11 rad/s, 2.6 mm | 7.136e11, 2.64 mm | OK |
| shortfall | BACK §7 | 2.4e-4 optical; 9e-10 at w_C | at w=2.97e15; 9.19e-10 | OK |
| Casimir 100 nm | BACK §7, §0 | .0036 vs 13.0 Pa; 3600x | .0036; 13.00; 3612 | OK (formulae standard) |
| Welton smear | BACK §4.5 | .036 l^2; .19 l; 7.3e-14 m | .0359 (Ebar=16.64 Ry); .189; 7.31e-14 | OK |
| "shifts the 2S level by 1,058 MHz" | BACK §0, §4.5 | 1058 | 1058 is the 2S1/2-2P1/2 splitting; 2S alone ~1045 (leading terms 1039) | SLIP |
| ring jitter | BACK, DEF | .0457 turn | S=1.798536 (own net) -> .04570 | OK |
| background strength for cell count | BACK §4.2 | .0457/2a = 3.1 turns | 3.13 | OK |
| hbar c/d^4; over dark energy | BACK §6, DEF §6.4 | 5e83 J/m^3; 93 orders | 5.06e83; 92.98 (rho_DE 5.3e-10) | OK |
| 6 rings/prim cell, 10 rings per contact, girth 10 | CENTRE §3 | - | reproduced | OK |
| cells: 216 on 3^3, 3 rings, ring in 2 cells, 14 spheres, 1.2247 d | CENTRE §3 | - | reproduced | OK |
| seat symmetry: one 3-fold, three 2-fold | CENTRE §3.2 | - | site group order 6 (D3) at sphere and cell centre | OK |
| c^2=32, equal two waves, w_max about c/d | DEF §6.7 | 1.22 c/d | 32.000; 4 sqrt3/sqrt32=1.225 | OK |
| unit energy | CENTRE (lock) | 15.44 kappa | 15.43997 | OK |
| shell shares | CENTRE §3.2 | 42.6/21.3/10.7/5.5; 80.0 | 42.61/21.31/10.66/5.46; 80.04 | OK |
| fields of rings | CENTRE §3.1 | 1/3 turn | .33333, .16667, .0853 | OK |
| tail coefficient | CENTRE §3.2 | .5755 d/R, 0.4 % at 8-16 d | .5755; ratios .9993,.9986,1.0039,1.0000 | OK |
| beyond 10, 100, 7.7e14 grains | CENTRE | 5.8 %, .58 %, 7.5e-16 | 5.75 %, .576 %, 7.45e-16 | OK |
| 0.869 a hbar c/d = 4.9e12 m_e | CENTRE | | .86880; 4.896e12 | OK |
| 2 parts in 1e13 | CENTRE §6 | 2e-13 | 2.04e-13 | OK |
| Moller radius, hbar/2mc | CENTRE §4.2 | 1.931e-13; 3.862e-13 | same | OK (bound uses outer radius) |
| seat vs spread factor | CENTRE | 3.9e5 | lambda/1e-18=3.86e5 | OK |
| hbar c/10 TeV; lambda/1e-19 | CENTRE §4.2 | 2.0e-20; 3.9e6 | 1.97e-20; 3.86e6 | OK |
| pair least radius | CENTRE §4.2 | d/59.6 | E=29.77 hbar c/d -> d/59.5 | SLIP |
| Darwin smear | CENTRE §4.3 | 3/4 l^2; 3.34e-13 | same | OK |
| Dirac jitter amplitude | CENTRE §4.3, DEF §4.1 | hbar/mc | Heisenberg solution: hbar/2mc; CENTRE §5 says "up to hbar/2mc" | WRONG (faithful to encyclopaedia page) |
| field energy beyond 1e-18 m | CENTRE §4.4, DEF C2 | 720 MeV; 1409 m_e | 719.98; 1408.97 | OK |
| Weisskopf shares | CENTRE §4.4 | 4.5 %, 11.9 % | 4.48, 11.94 | OK |
| g=2 picture radii | CENTRE §3.3 | 1/q vs 1/2q | consistent | OK |
| 3/5 N a hbar c/R per unit | BG §2 | | electrostatics | OK |
| closed block total count zero; 8 and 4 levels; bipartite | BG §3,§4 | | srs bipartite confirmed | OK |
| electric/gravity e-e | BG §5 | 4e42 | 4.17e42 | OK |
| Bohr row | DEF §4.1 | 5.29e-11; 1.8e-19; 5.7e18; 3.73 keV | 5.292e-11; 1.77e-19; 5.67e18; 3.729 | OK |
| l_node, l/2 rows | DEF §4.1 | | 1.288e-21, 7.763e20; 6.4e-22, 1.553e21, 1.022 MeV | OK |
| r_e, Z, 1e-19, d rows | DEF §4.1 | 70 MeV; 91 GeV; 2 TeV; 3.9e11 GeV | 70.0; 91.2; 1.97; 3.95e11; times and w agree | OK |
| 8 to 9 orders unmeasured | DEF §4.1 | | 8.3 | OK |
| knee radii | DEF §4.2 | .841/.314/.292/.0854 l | .8409/.3141/.2923/.08542 | OK |
| "a unit's field reaches [full scale] on its own rings" | DEF §4.2 | full scale | own rings 1/3 turn; knee 1/2 turn | WRONG |
| Thomson cross-section | DEF §3.3 | .665 barn | .66525 | OK |
| half of energy within about a grain | DEF §5 | ~1 d | half-energy radius 1.32 d (ring middles) | OK |
| width = half-energy radius, "at least l_node/2 if it carries the half unit" | DEF §2, §3.1, §5 | | bound constrains mean/outer radius, not half-energy radius | WRONG (non sequitur) |
| product of units = h; tile h; sphere phase space N h -> N+1 states; 2,4,6 | DEF §6 | | standard | OK |
| l_node^3 holds at least 4.6e44 grains | DEF §11.3 | 4.6e44 | d-cubes 4.6e44; net has 2.83 d^3 per sphere -> 1.6e44 spheres | SLIP |
| captured = still field "which is lengthwise" + driven transverse | DEF §14 | | omits its own row "still magnet: transverse, captured" | SLIP |
| field of moving charge E/H | DEF §14 | 377 c/v or more | 1/(eps0 v sin th) | OK |
| 12 assumptions; 20 quotes; 11 quotes; 8 quotes | DEF, CENTRE, BACK | | counted | OK |
| muon ratio | DEF §7 | 206.768 | 206.76828 (CODATA) | OK |
| 1.3-1.4 alpha inertia; J=U/6; exponents 7.03, .0015; W3 anticommutation; hop/S-tests | DEF §9, §6.2; TKI §5 | | from other result notes | NC |
