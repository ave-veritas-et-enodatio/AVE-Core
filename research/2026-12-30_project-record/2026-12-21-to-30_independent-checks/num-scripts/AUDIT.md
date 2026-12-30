# Numeric audit: electrical review (E), impedance ratios (I), ten spheres (T)

Constants (CODATA 2022): c=299792458; h=6.62607015e-34; e=1.602176634e-19; alpha^-1=137.035999177(21);
eps0=8.8541878188e-12; mu0=1.25663706127e-6; m_e=9.1093837139e-31; l_node=hbar/(m_e c)=3.8615926744e-13 m;
Planck length 1.616255e-35 m.
Own scripts: net.py (srs from scratch), bloch.py, g0.py, geo.py, grp.py, ten.py, cp.py, num.py. Saved scripts rerun in rerun/.

## E: electrical review
| statement | where | note | recomputed | verdict |
|---|---|---|---|---|
| area of ten-ring (vector area, all rings) | 0,2.1 | sqrt32 d^2 | 5.656854 (all 15) | ok |
| C, L | 2.1 | 2.50e-38 F, 3.55e-33 H | 2.5043e-38, 3.5543e-33 | ok |
| impedance, 1/sqrt(LC) | 2.1 | 376.73, 1.06e35 | 376.730, 1.0599e35 | ok |
| one unit on contact | 2.1 | 6.4e18 V, 3.2e18 eV | 6.398e18, 3.199e18 | ok |
| h/e; cell pole | 2.1 | 4.136e-15; 68.5 e | 4.1357e-15; 68.518 | ok |
| kappa, hbar^2/rho, hc/d | 2 | 1.9277, 0.016211, 3.95e20 eV | 1.92775, 0.0162106, 3.9465e20 | ok |
| long-wave speed = c | net | - | 0.99998 | ok |
| Ic per unit J; hbar^2/2rho | 2.2 | 9.6e16 A; 0.0081 | 9.61e16; 0.008105 | ok |
| hbar wp, lambda | 2.2 | 0.127 sqrtJ; 7.85/sqrtJ | 0.12732; 7.8542 | ok |
| screening depth | 4.2 | 5.55 d sqrtU | Laplacian coeff 0.5 -> 5.5537 | ok |
| F=exp(-g2T/4) | 2.2 | 0.9985 | <a2>=0.0029956, exp(-a2/2)=0.99850 | ok |
| Z0/(hbar/e2), R_K | 2.3 | 0.0917, 25812.807 | 0.091701, 25812.8075 | ok |
| phase/charge spread; ring jitter | 2.3 | 0.21 rad, 2.3; 0.0457 turn | 0.2141, 2.335; 0.045704 | ok |
| dual | 2.3 | pi/alpha=430.5 | 430.511 | ok |
| tank L, C; ratios; R; Q | 2.4 | 5.29e-18, 3.14e-25, 10.905, 0.0917, 29.98, 137.04 | same | ok |
| reflection phases | 3 | 179,169,120,52 | 178.85,168.5,120,51.7 | ok |
| Chu Q for pattern "one l_node across" | 3 | about 2 | 2 if a=l_node (radius); 10 if diameter | ambiguous (F) |
| ring energies/currents | 4.3 | 1.910J,0.588; 6.910J,0.951 | same | ok |
| flux fractions | 4.3 | .05,.9,4.9,34 % | linearised .052,.87,4.93,34.2; sine law .049,.82,4.66,33.5 | approx (F) |
| "thinner than penetration depth unless J>34" | 4.3 | 34 | equals lambda=sqrt(area/pi)=1.342 (radius); diameter gives 8.6 | convention (F) |
| moment coefficient; at bound | 4.3 | 6.65; 1.5e-15 muB | 6.650; 1.46e-15 | ok |
| "smaller by ratio grain/l_node, at least 1e15" | 0 | >=1e15 | l/d=7.72e14 | FAILS (F) |
| island field energies | 4.5 | 1.41e-15 m; 1864 eV; 7.2 GeV; 14000; 1e4 | 1.409e-15; 1864.5; 7.20; 14090 | ok |
| closeness to edge | 0,4.6 | 1.7e-30 | 1.677e-30 | ok |
| lambda if J=U/6, U=2mc2 | 4.6 | 13.6 sqrt(d l); 1.9e-19 | 13.604; 1.890e-19 | ok |
| J for lambda=l_node | 4.6 | 1.03e-28; /kappa 5.4e-29 | 1.034e-28; 5.36e-29 | ok |
| U bound; orders below rest energy | 4.6 | 2.4e-7 eV; 13 | 2.45e-7; log10=12.32 | second FAILS (F) |
| Josephson impedances | 9.2 | 0.31/1280; 1.27/5230; yardstick J=.0162 | 0.3119/1281; 1.273/5231; .01621 | ok |
| reflection 377 on 4108 | 9.2 | 83% | 83.2% | ok |
| Z0 and uncertainty | 9.3 | 376.730313412(59), 1.6e-10 | rel 1.57e-10; alpha 1.53e-10 | ok |
| 511 kV gap | 2.1 | 1e13 | 1.25e13 | ok |

## I: impedance ratios
| statement | where | note | recomputed | verdict |
|---|---|---|---|---|
| hbar/e2; R_K; ratio; inverse | 3 | 4108.236; 25812.807; 0.091701; 10.905 | same | ok |
| packing fraction; 8 pi alpha; gap | 0,5 | 0.18512; 0.18340; 0.94% | 0.185120; 0.183402; 0.937% | ok |
| gap / uncertainty of alpha | 0 | 6e7 | 6.11e7 | ok |
| alpha if equal | 5 | sqrt2/192; 135.76; 1.27 | 135.765; 1.271 | ok |
| family size, hits | 5 | 1575, 3 (+.20,-.52,+.94) | same, all distinct | ok |
| expected by chance | 5 | about two | local density gives 2.7-3.0 | low (F) |
| 4pi^3+pi^2+pi | 5 | 137.0363; 2ppm; 14000x | 137.036304; 2.22ppm; 14505x | ok |
| 91 GeV | 5 | 2e-18 m; 0.196; 6% | 2.17e-18; 0.1963; 6.1% | ok (128 itself from memory) |
| screening shift; needed d; grain value | 5 | 1.82; 1.5e-23; 3e4; 0.18587; .40% | 1.819; 1.506e-23; 30130; .185869; .405% | ok |
| one/eight spin-half from Planck | 6 | 10.9; 87 | 10.93; 87.48 | ok |
| xenon..helium | 6 | .06..3 | .063..2.68 with h (LJ parameters from memory) | ok |
| graphene | 6 | about 2 | 2.19 | ok |
| lattice sum; still energy | 4 | 0.78227; 0.8689 | 0.782197 (Richardson 40/80/160); 0.86880 | 4th digit wrong (F) |
| 3,10,15,14; sqrt32; 1/32 | 4 | | 3,10,15,14; 5.65685; 0.03125 | ok |
| sorting geometry/identification/units/coincidence | 4 | | judged correct; no near-match oversold | ok |
| count spread round cage: (R/r)^2 | 2 | | holds only if centroid at centre; else R/r | low (F) |

## T: ten spheres
| statement | where | note | recomputed | verdict |
|---|---|---|---|---|
| ring: 15 per sphere, 10 per contact, bends 120, M2 20.5, parts 1,9.5,10, radii | 2.1 | | identical | ok |
| two cells of 14 per sphere, one per sphere | 2.1 | | 2 as end; in 14 cells | ok |
| table of seven tens (contacts, degrees, M2, parts, room) | 2.2 | | all identical; capped: M2 7.95697 | ok |
| least M2 = 31.8279 (R=1) | 2.3 | | unconstrained search 31.82790 | ok |
| 25 contacts, three hcp pieces | 2.3 | | hcp beam search: max 25, 3 shapes | ok |
| "only tens with all alike are two rings of five" | 0 | | plain rings too (said in 2.4); twisted D5 family also 3 contacts | low (F) |
| ring centre = mirror contact midpoint, along axis | 3 | | all 15 | ok |
| cell centre; 1.2247/1.5811; 0.2247; 1.4495 | 3 | | same, centre = mirror site | ok |
| flat ring 1.618, 0.618; six | 3 | | ok | ok |
| 0.886, 0.9428; 13 spheres 36 contacts | 4 | | 0.8856, 0.9428; 36 | ok |
| shells 3,6,12,24,35; walls 17 | 4 | | same; 17 | ok |
| 24 elements, traces; 48 with quarter turn | 5.1,5.2 | | same | ok |
| levels at G,H,P,-P | 5.3 | | same | ok |
| 24 turns, 12 keep P, site 6; r2=s3=-1, anticommute, 24 | 5.3,5.4 | | same | ok |
| 4.8 contacts; factor 1.6-2 | 6 | | 4.8; lambda_max stack 5.16 -> 1.72 (ring would give 1.5 vs 6-12 observed) | weak (F) |
| stack 3.45 across vs cage "3 across"; J>6.8 | 6 | | 3.449; 6.85 (5.19 with 3.45) | (F) |
| "where the bulk would be in step too" | 6 | | needs U<41 hc/d; U open | unsupported (F) |
| dipole ex/2..ex | 6 | | needs pole not lighter than charge; else 0..ex | unstated (F) |
| 2.5e-26; 6000; 8e-32 m | 6 | | 2.5e-26; 6098; 8.2e-32 | ok |
| 0.116% | 7.1 | | a_e=0.0011597 | ok |
| 4.9e12; 30 places | 7.2 | | 4.90e12 (12.7 places linear; 27.6 for mass^2) | low (F) |
| 11.9% | 7.2 | | 11.944 | ok |
| exp 34.03, 1.7e-15, ~60 | 7.3 | | 34.035, 1.655e-15, 59.8 | ok |
| 34.3; d ~6e-28 "at today's bound"; 60 below Planck | 7.3 | | 34.28; 6.39e-28 (above 5e-28 bound); 3.4e-39 | low (F) |

## Saved scripts
ee_numbers, ratios, ten_geom, ten_group, ten_numbers rerun unmodified (python -B): JSON identical (rel 1e-8). ten_hand2 runs, has no saved output
(note says "and their outputs"). ee_numbers.py imports /mnt/project-files/contact-pattern/cp_bloch.py, not in the saved folder;
it uses CODATA 2018 alpha and m_e (no visible effect). ratios.py takes 0.78227 as input, so its 0.8689 is not independent.
ratios.json "expected hits" 2.15 assumes log-uniform density over 1e-3..1e3.

## Not checked
Corpus quotes, published-paper statements, clock-drift limit, photon mass bound, EDM limit 4.1e-30, 1/alpha(91 GeV), spin-ice value.
