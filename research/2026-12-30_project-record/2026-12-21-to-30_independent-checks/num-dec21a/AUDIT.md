# Numerical audit: charter (C), calibration audit (A), hardware (H), kill-tests (K)
Script: recompute.py ; raw output: out.txt (same folder).
CODATA 2022: c=299792458, h=6.62607015e-34, e=1.602176634e-19, alpha=7.2973525643e-3, m_e=9.1093837139e-31,
G=6.67430e-11, mu0=1.25663706127e-6, m_mu/m_e=206.7682827, m_e c^2=0.51099895069 MeV. m_tau=1776.86 MeV (not CODATA; as the charter states).

## Things that do not hold
| id | sev | where | note says | recomputed | verdict |
|---|---|---|---|---|---|
| F1 | medium | K:327-328 (s.5) | to pass the matter lines of the ladder, pitch/l_node < ~4e-8 | 4e-8 is only the 40 TeV line; LEP speed-limit lines (K:316) need 3.4e-11 or 9.8e-13 | wrong (too loose); those lines are conditional on a quadratic term, which C3/C4 assert |
| F2 | medium | C:137-138 (T6.5) | any grain below 6e-18 m, citing kill-test note | that note: 1.6e-20 (40 TeV, K:315), headline ~1e-20 (K:46); H:202 'far below 1e-27' | looser bound than source's strongest unconditional-on-speed bound |
| F3 | low | K:285-287 (4.3), K:43 | 0.45c massive band and 0.66c massless 'at the same momentum' | 0.45c is at matched kinetic energy (k l=2.046); at same momentum (1.707) massive band = 0.548c; shortfall 37% not 48% | mixed comparison |
| F4 | low | H:453 (S2.4) | central forces only: longitudinal sqrt3 times shear | true only for isotropic Cauchy average; fcc nearest-neighbour springs: L/T = 1.41 [100], 1.58/2.24 [110], 2.0 [111] | overgeneral |
| F5 | low | H:265 (B6) | muon lives 3.5e17 of its own cycles | omega*tau=3.53e17 radians; cycles=5.6e16 | 2 pi slip (corpus wording repeated) |
| F6 | low | H:120-121 (A2) | at least twenty orders better than any material | with tan d 5e-12: 18.4 orders at 160 GHz bound, 21 at 1550 nm | holds only near optical |
| F7 | low | A:34-35 | about a dozen structural choices (s.6.3) | s.6.3 table has 10 rows, one 'not yet chosen' (9 corpus) | count overstated |
| F8 | low | C:130,224 vs what-law result:125,330 | tau ratio 3477.23 (C) | 3477.37 used in result note that the charter's register cites; 1776.86 MeV gives 3477.23 | two values; no verdict change |

## Recomputed and holds
| statement | where | note | mine |
|---|---|---|---|
| alpha_G | C,A | 1.75/1.752e-45 | 1.7518e-45 |
| Planck length l*sqrt(aG) | A:180 | 1.616e-35 | 1.616255e-35 |
| c^4/G ; T_EM ; ratio=1/aG | A:148,481 | 1.21e44; 0.212; 5.708e44 | 1.2103e44; 0.212014; 5.7084e44 |
| R_K, Z0, Z0/R_K=2a | A:137,475 | 25812.807;376.7303;0.014594705 | same |
| e^2Z0=2 a h ; 4 pi a in deg | A:261-268 | 5.254 | 5.2541 |
| Z0 e ; h/e | A:266 | 6.036e-17; 4.1357e-15 | same |
| hbar=(T/c)l^2 ; xi^2 Z0 | A:271-273 | 6.485e-11 | 6.4851e-11 |
| q_zp/e ; (e/q)^2=8 pi a | A:279 | 2.335; 0.183402 | same |
| m_e precision | A:119 | 3e-10 | 3.07e-10 |
| alpha from 4pi e-7 ; mu0 diff ; 2018 vs 2022 | A:409-414 | 6.5e-11;1.3e-10;7e-10 | 6.53e-11;1.32e-10;6.85e-10 |
| proton mass AVE vs CODATA | A:340 | 0.002% | 0.0019% |
| constants.py lines 111,114,127,131,158,163,281,291-300,588,626,650,862,1134 | A,K | | match |
| closed forms and % off (6 rows) | C:166-171 | | all match (209.326, 205.554, 206.554, 207.826, 206.754, 206.111) |
| 8pi/a ; off | C:188 | 3444.09; -0.953 | 3444.090; -0.953 |
| a/pi, a/2pi ; windows 0.23%,1% | C:117-123 | | match |
| blind chance, 50 tries, 105 tries | C:108,195 | 1e-3; 5%; 0.5 | 0.999e-3; 4.9%; 0.46 |
| 100.8 GeV ratio | C:133 | 197,261 | 197,261 |
| Barut tau | C:217 | 1786.08 | 1786.155 (0.004% diff, constants vintage not checked; not raised) |
| lone-ring ratios 10/14/16 | C:194 | 211.53, 1401.9 | 211.51, 1401.7 (formula; note uses exact hop) |
| needed exponent ; hop/ceiling | C:288 | 0.2501; 2.35 | 0.25015; 2.350 |
| srs packing vs 8 pi a | C:279 | 0.94% | pi/(12 sqrt2)=0.18512; 0.937% |
| srs loop lengths | C:288 | 10,14,16,18 no 12 | own graph: per node 15,21,168,423 rings/cycles; none 12 |
| (2 pi)^2/3 vs 13.26 kappa | C:292 | | consistent with source notes (13.159 unbounded) |
| charter table lists all 63 notes | C:229-295 | | all 63 present |
| k l=gamma beta; 212 keV | K:76-80 | | 211.7 keV |
| edges table | K:93-95 | | all match (0.99/1.17/1.82 MeV) |
| v(kl=1), 14% | K:103 | .607/.707 | .6074/.7071 |
| 0.45c, 0.863c, band end 0.63 MeV | K:104 | | match at matched energy |
| srs sphere radius | K:89 | 2.76 | 2.756 |
| m c^2/(8 pi a); 37,000 cells; 33 wide; 9e-19 m | K:116-119 | | 5.452; 37,506; 33.5; 9.44e-19 |
| electron size 0.64..3 l ; 1.9e-18 | K:127-132 | | match |
| data table gamma-beta and factors past | K:137-142 | | all match |
| arms A/B/C ; rings 10 and 6 | K:221-244 | | match (diamond 6 standard) |
| proton 1/459 | K:258 | | 459.3 |
| 2S-2P formula, -9.7, -18 GHz, 10x | K:276-280 | | -c2/3 a^4 mc^2 derived; 9.73; 18.25 (c2=0.156) |
| ladder: 4e-16, 6e-18, 1.6e-20, 1e-23/4e-25, 1e-27 | K:312-317 | | 3.6e-16, 5.9e-18, 1.55e-20, 1.3e-23/3.8e-25, 9.3e-28 |
| QED index 4,7 x a/(90 pi); B_c | H:97-98 | | from Euler-Heisenberg form (recalled) ; 4.414e9 T |
| loss tangents; fibre | H:119,584 | | 2.3e-30, 7.3e-34, 5.4e-12 |
| K=2G speeds sqrt(10/3), sqrt2 | H:161-163 | | match |
| l/gamma at 40 TeV; proton radius/gamma | H:199,201 | | 4.93e-21; 2.47e-27 |
| Coulomb energy a hbar c/2R; defect table | H:212-228 | | correct |
| Q>1e57; radiative 8.6e-22, 1.9e-7, 28 orders | H:248,588 | | 1.62e57; 8.54e-22; 1.91e-7; 1.6e-28 |
| 2e-20 m; hbar c/l^4; 33 orders | H:281,335 | | 1.97e-20; 1.42e24; 33.4 |
| C2 powers n^-1/2, n^-1/2, n^3/2 | H:309 | | consistent |
| Hertz shifts -A^2/24, -A^2/64 | H:449 | | Lindstedt: same |
| LC ladder dispersion, massive case | H:79-90 | | correct |

## Not checked
Outside measured values themselves (other checker); sign side of the LEP electron-light limits for a slowed electron; corpus quotes; numbers in charter s.7 rows summarising other notes were only spot-compared with those notes (grep), not recomputed, except those listed.
