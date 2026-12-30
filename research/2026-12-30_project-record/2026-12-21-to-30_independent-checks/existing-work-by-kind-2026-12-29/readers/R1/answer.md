# R1: saved sums run again

## Verdict on the numbers
All numbers that a script computes came out as printed, except two last-digit roundings (nos. 22 and 27). Several printed numbers have no script behind them, or cannot be rebuilt from the folder as shipped (slips below). No verdict on physics.

## How it was run
- Copies only, in /home/user/audit57/run/R1 (sort/, ws/, t/). OMP_NUM_THREADS=1. Scripts run with "python3" inside the copied folders. About 25 minutes of compute in all.
- Sort: paths in the copies were pointed to local files. build.py needs branch_rows.tsv and closed_rows.tsv, which are not shipped. I rebuilt them from the output tables' text column, so the text columns are not an independent check (ids and codes are). leans_on.tsv came from /mnt/project-files (read only), claims.jsonl from the ave-core repo.
- melted_skin and edge load constants.py, which is not in /tree. I copied it from /home/user/ave-veritas-et-enodatio/ave-core.
- One departure from "same settings": holdtime does not record how ht_solid.py was called. To find it I ran trial pair counts 400 and 240 (and a one-round check) before 250 reproduced the saved rows. The values below are from 9 rounds, 250 pairs, "slow". Those trial runs stayed in my copies.

## Table
| No | Number | Where printed | Came out here | Status |
|---|---|---|---|---|
| 1 | tracker 15 of 110; findings 28 of 215; closed 93 of 592; claims 3 of 331 | result.md count table | the same, all pile columns too | same (all 5 tables byte-identical to src/tables) |
| 2 | 139 rows = 30 strikes; 11 on map, 19 not | result.md | 139 distinct rows, 30, 11/19 | same |
| 3 | 197 down to 139 | result.md | first pass 15+38+128+16=197; final 139 | same |
| 4 | second reader 43 of 75, 51 of 75; "7 of my 29" | result.md | 43, 51, 7 of 29 | same |
| 5 | 1 voxel result in 7 (mine) | result.md | 121/807 = 1 in 6.7 | same |
| 6 | 1 voxel result in 10 (second reader) | result.md | no script computes it. My arithmetic, weighting the sample by first-pass stratum: 1 in 10.6 (raw sample 5/44 = 1 in 8.8) | same under that weighting |
| 7 | "seven in ten" one design; claims 235 / 28 / 3 | result.md | 888/1248 = 71%; 235/28/3 | same |
| 8 | weight push mean 0.0479, 0.0488, 0.0494 (64, 125, 216) | strain note s.5 | 0.04786, 0.04884, 0.04936 | same |
| 9 | box to box 0.0019, 0.0018, 0.0022; longest waves 0.0101, 0.0096, 0.0094 | s.5 | 1.88, 1.81, 2.19e-3; 10.1, 9.59, 9.38e-3 | same (343, 512: saved only) |
| 10 | level box to box 4.3, 2.1, 2.0e-6; waves 6.9, 4.7, 3.5e-6 | s.5 | 4.29, 2.09, 2.00; 6.93, 4.69, 3.52 | same |
| 11 | level 4.0, 2.4, 2.0e-6 (64, 125, 216) | own-field note s.6 | 4.00, 2.39, 1.97 | same |
| 12 | 24 patterns to 19,683: 2.0 ± 0.3; 1.7 to 2.0 | s.6 | 1.70, 1.81, 1.89, 1.94, 1.97 | same |
| 13 | strain flight, weight 1.3e-11 to 4e-10 m; Planck 0.03 to 0.9 mm; size 2e-53 m | s.5 | 1.31e-11 to 4.05e-10; 2.8e-5 to 8.8e-4 m; 2.07e-53 | same |
| 14 | level 0.03 to 0.6 mm; 60 m to 1.2 km; 3e-47 m | s.5 | 2.75e-5 to 5.61e-4 m; 59.5 m to 1.21 km; 2.87e-47 | same |
| 15 | step 250 to 280 m; 2.5 to 2.6e-33 m; bare 1.1e15 m, 3.8e-29 m | s.5 | 247, 268, 282 m; 2.49 to 2.60e-33; 1.08e15, 3.84e-29 | same |
| 16 | LEP (104.5 GeV) 0.6 to 20 cm | s.5 | 0.63 to 19.6 cm | same |
| 17 | 2.3 PeV 0.03 to 0.34 mm; Planck 60 to 740 m | s.6 | 2.75e-5 to 3.41e-4 m; 59.7 to 739 m | same |
| 18 | LEP (98 GeV) 15 to 190 km | s.6 | 15.2 to 188 km | same |
| 19 | alike to 1.4e-15 (2e-12 at Planck) | s.5, s.6 | 1.389e-15, 2.04e-12 | same |
| 20 | "seen": 7e14 m and 5e12 m | s.6 | 6.85e14 is TURN = E/(cB); 5e12 is in no script | 7e14 same; 5e12 not run |
| 21 | other ties 1.0, 0.6, 0.4e-3; level 6, 13, 39e-6 | s.5 | 1.04, 0.64, 0.41; 5.8, 12.7, 39 (from saved waves files) | same |
| 22 | weight mean at 512: 0.0499 | s.5 table | saved value 0.049850, rounds to 0.0498 | differs (last digit) |
| 23 | moving one voxel: 3 to 7e-6 | s.6 | lf_move not run; saved move.txt 3.36 to 6.63e-6 | not run |
| 24 | holdtime solid/liquid beats: light none/22.1; light+2 seas none/10.9; 1/12 13.4/15.8; 2 like 32.4/40.7; 2/12 19.4/28.6; 3 like 42.4/57.3; 3/12 25.6/40.5; all 0.3 82.9/149.0; all 0.81 27.3/90.3 | holdtime note s.4 | ht_liquid.py, 45 draws: every value equal to saved and note | same |
| 25 | stray: melts, melts, 0.32, 0.27, 0.22, 0.22, 0.19, 0.12, 0.14 | s.4 | 0.707, 0.753 (melt), 0.321, 0.271, 0.216, 0.219, 0.188, 0.125, 0.145 (ht_solid.py, 9/250/slow) | same |
| 26 | "by 8 beats"; 1/12 "2 beats lower" | s.4 | 8.35; 2.3 | same |
| 27 | pushes "differ by 2e-3 or more" | s.5 | smallest is 1.81e-3 | differs (rounding) |
| 28 | ms_lines: 27.0 times; 0.230 to 0.240 s; 0.632; 9.9; 1e-16; 3.06e-14 and 4.63e-11 m; 0.50/0.25; 71.8; 0.260/0.498/0.097; 9e-6; 76.1; 1.86%; 11.1; 1.2%; 0.913; 115 km; 30.1; 5.7 mm; 1.9e-13; 263; 0.264 | melted-skin note s.2 | lines.json: 616 values identical | same |
| 29 | thin melt: last voxel held, up to 1/8 spacing, time to 6-11%; 377 ohm to 12% | s.3 | 6 to 11% from lines.json; 335 to 424 ohm | same |
| 30 | s.3 power-back table (55, 56, 20, 40, 15, 6, 11, 15) | s.3 | ms_net not run; table matches saved net.json | not run |
| 31 | edge rows at rest and running in ("comes back"), limits 0.884-0.886 drift, 1.9 to 4.0 voxels | edge note (2026-12-25) | eg_rest.py and all of eg_run.py: every saved rest_*/run_* file identical | same |
| 32 | 4.1 eV one voxel out, 9.62 suns | edge note s.4 | no edge script prints it. hand.py: 4.07 eV. eg_skins.py gives share 1.23e-33 = 2N by local meter; skins.json identical | same (by hand) |
| 33 | mirror 1.05 spacings; 11,080 eV; 14.7 km | result.md | 1.05; 11080; 14.7 | same |
| 34 | 0.875 arcsec (task) / 0.88 (strikes.tsv) | hand.py | 0.876 (full 1.751). 0.875 is half of 1.75 | same to rounding |
| 35 | 17.9 instead of 43 (strike 18) | strikes.tsv | no script computes it | not run |

## Flight distances and sizes by hand (formulas as in st_limits.py)
k = E/(hbar c): 2.3 PeV 1.1656e22 /m; 104.5 GeV 5.296e17; 98 GeV 4.966e17. s = 3.5e-29 m (Planck 1.616255e-35). TURN = E0/(cB), B = 112e-10 T: 6.850e14 m. S = scatter of the push, beats a voxel.

- Weight and level: distance L = 2 pi / (S^2 k^2 s); size s_max = 2 pi / (S^2 k^2 TURN).
- Step: w = 6 <|k'.((k+k')/2 . push)|^2>; L = 6 pi / (w k^4 s^3); size = (6 pi / (w k^4 TURN))^(1/3).
- Bare step: L = 6 pi / (w0 k^6 s^5), w0 = 1.322e-4.

| Push | S or w | L at 3.5e-29 | L at Planck | size | L at LEP |
|---|---|---|---|---|---|
| strain weight, high scatter | 1.01e-2 | 1.31e-11 m | 2.83e-5 m | 6.7e-55 m | 6.3 mm (104.5) |
| strain weight, low | 1.81e-3 | 4.05e-10 m | 8.8e-4 m | 2.07e-53 m | 0.196 m |
| strain level, high | 6.93e-6 | 2.75e-5 m | 59.5 m | 1.41e-48 m | 13 km (104.5); 15.2 km (98) |
| strain level, low | 1.53e-6 | 5.61e-4 m | 1.21 km | 2.87e-47 m | 272 km (104.5) |
| own-field level, low | 1.97e-6 | 3.41e-4 m | 739 m | 1.74e-47 m | 188 km (98) |
| step (64, 125, 216) | w 8.89, 8.45, 9.66e-5 | 268, 282, 247 m | | 2.56, 2.60, 2.49e-33 m | |

## Settings fixed in the scripts
**Strike 4.** Bubbles thrown at random, standing still, periodic box (seeds 77000+1000n+s; level runs use s+1000). Electron "rule 2", tie r = 1 (saved runs also 0.02, 0.25, 0.5, 1.5). Own field to first order. e^2 = 4 pi/137.036. Twist k = 0.1 for the step. Drawings: waves 128/96/32 (64/125/216); uneven 96/32/16; level 200/80/32. The level numbers of s.6 use 4 stages only. Golden rule, no memory, cube side = the 3.5e-29 m ceiling.

**Strike 5.**
- 24 voxels, one periodic box. Only the middles are free and each room follows from them.
- Wall law: contacts store by area over gap, lines spring by length over area; seas tied by r x area (r = 0.3 or 0.81 in the table).
- Orders: the table uses C15 only. bcc is saved only for area0.3, area0.81 and gap0.3, and those are not the "slow" runs. A15 and fcc are coded, none saved.
- Trial states: solid = best Gaussian with every motion its own width; liquid = pair factor exp(-(b/r)^5/2), b in {0.30, 0.45, 0.58, 0.70, 0.80, 0.92}. b = 0, named in ht_liquid's docstring, is not in the list.
- Cutoffs: walls of width under 0.02 follow the others; run stops at stray > 0.6 ("melts"); no motion slower than a tenth of the mean; walls of area under 0.02 ignored for the nearest gap; contact levels solved with N = 220.
- "slow" = drag at pace 0. ht_solid: 9 rounds, 250 pairs (400 for the saved 4 like, 4/12, 6/12). ht_liquid: 45 draws x 2 seeds, motion cost on every third.

**Strike 12.** Spacing 3.5e-29 m (edge), 5e-28 m (melted skin), ring-down measure 0.632, limit 0.059 in height; rows solved at fixed rates.

## Slips
Sort scripts:
1. Not runnable as shipped: hardcoded /home/user/work/sort; branch_rows.tsv and closed_rows.tsv absent; build.py and mkstrikes.py write straight into /mnt/project-files.
2. Rows with no code get one by default: closed attempts 403 of 592 become ('design','out'), claims 208 of 331 ('book','none'); tracker rows not listed become ('design','none'). result.md says one reader sorted all rows; the files do not show a per-row reading for these.
3. strict.py B_K has 14 ids but changes 13 (uu1qbo was already 'book').
4. result.md says "four small sums" in hand.py; it prints five.
5. hand.py: comment "pace = kappa*distance/c" should be c^2 (code is right); variable R prints "measured None" for the 1.4-sun row; its J0740 radius (12.4 km) is not the one in yield/yi_common.py (12.92 km).
6. "1 in 10" has no script.

Strike 4, script against text:
7. LEP energy is 104.5 GeV in st_limits.py (s.5) and 98 GeV in lf_limits.py (s.6). Each note states its own.
8. s.6 does not say its box numbers are at 4 stages; its "longest waves" row is at 1 stage.
9. 5e12 m "seen" at LEP is in no script. Nos. 22 and 27 above.
10. At r = 0.25 the longest-wave level scatter (12.3e-6) is below the box-to-box one (12.7e-6), although s.5 calls box to box a lower bound.

Strike 5:
11. No run script and no record of ht_solid's arguments; the saved runs mix 250 and 400 pairs. The script's defaults (12 rounds, 400 pairs; ht_liquid 60 draws) do not give the saved files.
12. The table's "best solid, beats" is ht_liquid's estimate over the saved Gaussian, not ht_solid's own final energy (e.g. 13.43 against 15.08; 32.38 against 35.87).
13. The best liquid sits at an end of the b range tried in seven of nine mixes (b = 0.30: light, light+2 seas, 1/12, 2 like; b = 0.92: 3/12, both all-known). Only 2/12 and 3 like have an inner minimum. So the range does not bracket the liquid minimum for those seven. Nothing outside it was run.

Strike 12:
14. The 4.1 eV is a hand figure; no edge script prints it. eg_skins prints one MISSES line (Q1759, 3.5e54 against 2e21), which the edge note reports as failed.

## Not run
st_even, st_light, st_log (saved files used by st_limits); waves at 343, 512 and other ties (saved); lf_even, lf_box, lf_uneven own, lf_move; picture scripts (no matplotlib); ms_net; eg_line, eg_swaps.
