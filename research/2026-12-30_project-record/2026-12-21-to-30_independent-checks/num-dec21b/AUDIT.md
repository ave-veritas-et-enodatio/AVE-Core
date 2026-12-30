# Numeric audit, key num-dec21b

Constants (CODATA 2022): c=299792458; h=6.62607015e-34; e=1.602176634e-19; alpha=7.2973525643e-3; m_e=9.1093837139e-31;
G=6.67430e-11; eps0=8.8541878188e-12; Z0=376.730313412; mu0=1.25663706127e-6.
Scripts: c.py (constants), g.py (rank counts, nets), r.py (ten-rings, singlets, (2,3) steps), p.py (pyrochlore).
Short names: VOX voxel-size; BACK back-reaction; SPK spoken; TWO two-layer; SUR what-lives-on-surface; RUL rulings; PAT surface-pattern.

| Statement | Where | Note value | Recomputed | Verdict |
|---|---|---|---|---|
| l_node | VOX/TWO | 3.8616e-13 m | 3.86159e-13 | ok |
| alpha_G, N, xi, lnN, alpha lnN | VOX s3,s6 | 2.389e22; 8.155e43; 51.528; 0.37602 | 2.38922e22; 8.1548e43; 51.5278; 0.376017 | ok |
| 1+sqrt(3/2) | VOX s1 | 2.2247 | 2.224745 | ok |
| d table (seven rows), alpha^k l (k=1..7) | VOX s1,s6 | as printed | match | ok |
| LEP failure factor | VOX | 29,000 | 28,929 | ok |
| lock at least 64,000 times smaller than l_node | VOX s0 | 64,000 | span=2.2247d<=1.33e-17 m gives 28,900; 64,360 is l/d | WRONG |
| field energy outside lock of diameter d = alpha hbar c/2d | VOX s1 | 235; 88,000; 8.7e19 | radius d/2 gives alpha hbar c/d: 470; 176,000; 1.74e20 | WRONG (factor 2) |
| exceeds m_e c^2 for d below 2.8e-15 | VOX s1 | 2.8e-15 | with printed formula 1.41e-15 | inconsistent |
| Weisskopf 18% at Planck length | VOX | 18% | 17.95% | ok (formula itself not checked) |
| Schwinger, yield field | VOX | 1.3233e18; 1.13e17 | 1.32329e18; 1.13041e17 | ok |
| N bounds 6.4e4, 2.4e7, 4e14 | VOX | | 6.44e4; 2.41e7; 3.86e14 | ok |
| sqrt(d/l) at Planck | VOX s2 / s6 | 6e-12 / 6.5e-12 | 6.47e-12 | body slip |
| 90pi/28alpha^2 | VOX | 1.9e5 | 1.896e5 (7-unit; 3.3e5 for 4-unit) | ok |
| e^{3/8a}/N, G miss | VOX s3 | 0.870; 13%; ~30% | 0.8699; 32% | ok |
| H from corpus formula | VOX | 2.2466e-18; 69.32 | 2.24656e-18; 69.32 | ok |
| hedgehog energy 4 pi K R | BACK 1.2 | | same | ok |
| 2/3, 3/4 alpha l; 300x, 1e5x | BACK 1.3 | 1.88e-15; 2.11e-15 | 1.879; 2.113; 313-352; 1.2-1.3e5 | ok |
| saturation radii, field energy | BACK 1.3 | 3.30e-14; 1.13e-13; 4.3%; 1.2% | 3.299e-14; 1.129e-13; 4.27%; 1.25% | ok |
| U 1s field | BACK | 5.752e-13; 4.004e17; 3.542; 0.3026; A2 12.55 | same (nonrelativistic radius) | ok |
| Born-Infeld | BACK | 1.2360; 3.483e-15; 1.187e20; 89.7 | same (integral done) | ok |
| 100 GeV scale vs ceiling | BACK | 3.8e10; >1e8 | 3.83e10; 4.3e8 | ok |
| short antenna 789 (L/lambda)^2 ohm | BACK 1.5 | 789 | 789 is uniform-current; bare short dipole 197 | assumption unstated |
| Chu: stored/radiated per cycle >= (lambda/2 pi a)^3 | BACK 1.5 | | Q=2pi stored/radiated-per-cycle, so per cycle bound is smaller by 2pi | slip |
| drain times | BACK 1.5 | 2 ns; 0.3 ms; 1e19 yr | 2.19 ns; 0.308 ms; 9.6e18 yr (Larmor, linear) | ok |
| index per J/m3; G/c4; 4e7 m | BACK 1.6 | 1.3e-29, 2.3e-29; 8.3e-45 | 1.33, 2.33; 8.26; 4.0e7 (5.3e7 for 7) | ok (order of magnitude) |
| 7.83 Hz quantum | BACK 2.1 | 3.2e-14 eV | 3.238e-14 | ok |
| exp(-pi^2 64000) | BACK 2.2 | 1e-274,000 | 1e-274,324 | ok |
| one-cell barrier ~1/1000 rest energy, ~keV | BACK 2.2 | keV | bare exp(-pi^2)=5.2e-5 -> 26 eV; needs unstated prefactor ~20 | not supported by stated formula |
| hbar c/d | BACK 2.3 | 33 GeV; 12 TeV; 1.2e19 GeV | 32.9; 12.33; 1.22e19 | ok |
| whole-lump step | BACK 2.4 | 5.452; 2.726; 0.367 | same | ok |
| cap of one gives 1/(e^x+1) | BACK 2.4 | | correct | ok |
| Z0/2R_K; Z0 e2/l2; h/l2; hbar/l2; Z0 e2=4 pi a hbar | TWO | | 0.0072973526; 6.485e-11; 4.443e-9; 7.072e-10 | ok |
| torque/angular velocity = J s; inertia 1/10, 1/6 | TWO | | correct | ok |
| sqrt6 from 8/3, 32 | TWO | | 32/(2*8/3)=6 | ok |
| Planck shares | SPK 4,5 | 4.9/26.4/68.5; 15.7; 27.8/72.2; +-0.1 | 4.93/26.4/68.5; 15.73; 27.83/72.17; 0.125 | ok |
| dark energy density; ratio | SPK 4 | 5.3e-10; 1.4e24; 2.7e33 | 5.25e-10; 1.42e24; 2.71e33 | ok |
| srs fill 18.5/81.5; quarter of densest | SPK 5 | | 0.18512; ratio 0.2500 | ok |
| g(n) sphere average, sign change | SPK 8 | 0.106 | 3/(20 sqrt2)=0.10607, Monte Carlo 0.10605 | ok (g(n) itself from another note) |
| mixed hands bound | SPK 8 | 3e-25 m | 2.95e-25 | ok |
| ten-ring shape | SPK 10 | 1.32-1.50 d; 1.94 d; +-half d | 1.323-1.500; 1.936; +-0.500 | ok |
| alpha/2 outside l_node | SPK 11 | 0.36% | 0.365% | ok |
| solar bending | SPK 14.3 | 1.75" | 1.751" | ok |
| n spins zero total 2n-6; 4 spin-half 2 states | SUR 1.2 | | dim ok; singlets=2 | ok |
| index table 3,4,8,12 contacts; V+F-E=2 | SUR 3.2 | | rebuilt | ok |
| 132,132,96 = 2x(66,66,48) | SUR 3.1 | | sums 360 | ok |
| cluster counts | RUL 3.2, PAT 2.1 | | all rebuilt, match | ok |
| chains n+2/3; rings n, n+1, 1, 3 | PAT 2.1 | | n=2,3,5,8 and 3-12 match | ok |
| srs 3,9,23,45; 4L2-6L+5 | RUL, PAT | | also L=5:75, L=6:113 as predicted | ok |
| diamond 3,7,11,15; bcc 3; fcc 0; Kelvin 0; gripped 0 | RUL 3.2 | | match | ok |
| fills 0.3401, 0.6802, 0.7405; pi sqrt2/24; 8 pi a; 0.94% | RUL | | match | ok |
| srs cell-uniform motion locked, K4 joins | RUL 3.2 | 0 | 6 class bonds form K4; 0 free | ok |
| touching-tetrahedra packings fill 74% or 100% | RUL s0.6, s3.3 | | pyrochlore: fill pi sqrt2/12=0.370, 6 contacts, contains tetrahedra, 0 free (L=1,2,3) | FALSE |
| "Five corpus lines" vs "six lines" | RUL s0 / s1.3 | | five statements plus one prediction | consistent enough |
| 15 ten-rings per sphere, 10 per contact, none of 4,6,8 | PAT 3.3 | | 15, 10, only length 10 up to 10 | ok |
| E-V+1 = V/2+1; fraction 1/6L; 3n=2E | PAT | | ok | ok |
| Hertz a2=R delta/2; twist/slip ~ delta/2R | PAT 2.3 | | ok | ok |
| (2,3): 7 nodes, or 8 with steps under 90 deg; ring of 10 long enough | PAT 3.3 | 7; 8 | 7 ok (<180). With <90 per winding step, 3-winding needs 13; ring 10 has 108 deg. Quaternion-angle reading needs 9. 8 gives exactly 90/135 | 8 NOT REPRODUCED |
| 72 and 108 deg per step | PAT | | ok | ok |
| toy relaxation 390/390; 11 / 13 nodes | PAT | | not on branch | could not check |

Not recomputed: published measurements; bounds banked in other branch notes (6e-18, 1.6e-20, 1e-27, 5e-28, 3.2e-51, loss <1e-7 per turn, R5 etc.); corpus quotes.
