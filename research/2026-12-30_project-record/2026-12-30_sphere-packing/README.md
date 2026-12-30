# Sphere packing proofs: scripts and outputs (2026-12-30)

By the thread "Review the sphere packing proofs" (Claude). The write-up is the doc https://claude.ai/artifact/PTADpJRwMudgWzihVnL24j, the short version is `result.md` here.
Whose choice: Grant, typed 2026-12-30 15:08 UTC (what can the breakthrough proofs teach us) and 15:11 UTC (a lane for each proof). Which proofs this lane takes is the coordinator's note. The tests, the sorting and the picks are mine.
Limits: paper and small scripts. No engine, no edit to AVE-Core, no pull request, NO TRY SPENT (no packing or lattice constant was compared with one of the 26 numbers, beyond the comparisons that already stood in the record). Checked by no person. The 2 to 1 on Kelvin's foam was confirmed by another Claude thread with its own program (`/mnt/project-files/one-tile-order/scripts/kelvin_two_to_one.py`).

## Run
`cd scripts && ./run_all.sh` (about two minutes; outputs go to `../out/<name>.txt`). Needs numpy, scipy, mpmath, and sympy for `several_exact.py` only. `PY=/path/to/python ./run_all.sh` picks another Python. Every script also runs alone, from its own folder.
`scripts/bench/nets_copy.py` is a plain copy of the sweep's `engine/nets.py` as of 2026-12-30 16:42 UTC (its version 5; the outputs are the same as with the 14:41 copy). If the sweep's bench changes, copy it again and rerun `counter_case`, `bench_try`, `t9_faults`, `lag_on_bench`, `lag_faults`, `t9_now`, `coil_share`.

## Which script gives which number
| Script | Gives |
|---|---|
| `constants.py` | the shares of the proven and best packings, rebuilt from the lattices (0.9069, 0.7405, 0.6169, 0.4653, 0.3729, 0.2953, 0.2537, 0.00193), 196,560 neighbors, 0.7547, 0.7796, 5.104 and 13.4 walls, 5.3147, 5.3454, 19.09, 20.78, 27 |
| `circuit.py` (`circuit_min.py` is its helper) | a lattice as a four-node network: weakest cut = shortest step squared, tree sum = room squared, on 3,000 random ones |
| `gauss_proof.py` | the whole proof for shifted balls in exact fractions: 31 corners, least tree sum 1/2 |
| `ties.py` (`constants_min.py` is its helper) | ties against settings, and which winners are corners |
| `lp_bound.py` | my own curves for the bound from the other side: 0.08 percent above E8, 5.3 percent above stacked oranges. Ordinary arithmetic, not a proof |
| `ours.py`, `sort_ours.py` | the project's shares, rings of 10, "a quarter of the oranges' share", and how far each match misses |
| `netnumbers.py`, `srs_check.py` | the voltage on a voxel holding one unit for five nets (0.7821968 for the three-port net; the record has 0.78227), light's noise on cubes 2.387602 |
| `pushing.py` | which arrangement stores least under Gaussian and Coulomb pushing |
| `directions.py` | how much the first lag depends on direction, one voxel in each repeat, one kind of link, up to 8 directions; cubes with a second kind of link |
| `longer_links.py` | the attempt with longer links (none up to 60 steps), and Kelvin's foam: 2 to 1 needed, area over gap gives 3 to 1 |
| `several_voxels.py`, `several_exact.py` | several voxels in each repeat: the corners of Kelvin's foam joined by its seams hide their directions exactly (whole fractions). The three-port net, the four-port net, pyrochlore and nbo don't |
| `light_on_kelvin.py`, `light_exact.py`, `light_next_step.py` | light's two waves on Kelvin's foam: first lag 1/72 in every direction at 2 to 1; 5/384, 7/384, 19/1152 at 3 to 1; D4's 24 links as a shadow; where the directions show again |
| `counter_case.py` | the shape drops out of light's strength; doubling coils and halving capacitors doubles it at the same pace; Kelvin's voltage 0.2842979 by a second program |
| `bench_try.py`, `t9_faults.py`, `lag_on_bench.py`, `lag_faults.py` | the four unit tests on the copy of the sweep's bench, with faults put in on purpose, next to the sweep's T9 as it was at 14:41 UTC |
| `t9_now.py` | the sweep's T9 since its version 4 catches both faults: 224 wrong wirings and the wrong ratio of the two kinds of wall |
| `coil_share.py` | the fault that only light's lag sees: coils in the wrong shares at the right pace |

## Words
LAG = the share of pace squared that a short wave loses, over (2 pi a / wavelength)^2, a = the edge of Kelvin's cube (the distance between two voxels through a square). For s = the side of a cube with one voxel's room, divide by 0.62996: 1/72 becomes 0.02205.
SPREAD = (most - least) / mean over directions.
