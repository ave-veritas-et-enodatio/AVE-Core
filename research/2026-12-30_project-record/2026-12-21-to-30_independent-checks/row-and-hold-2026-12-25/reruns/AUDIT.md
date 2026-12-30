# Rerun and number check (26 Dec 2026)

**Reruns.** 15 stage JSON files, check_out.txt and row_out.txt: all reproduced, largest relative difference 0. All jobs run, no subset. Scripts unmodified; drv.py swaps multiprocessing.Pool for a resumable one-worker map (about 88 min wall in all). As given, the folders do not import: fn_common.py, wh_lib.py and mv_net.py are absent; I copied them from /mnt/project-files into rerun/. st_mknote.py and st_pictures.py not run.

**Frozen lines.** All 12 are word for word as in preregs/row.md.
Verdicts against numbers: Q1430 holds (identity, could not fail). Q1431 fails both figures, conclusion holds (could fail, did). Q1432 half (could). Q1433 even holds, twisted on bubbles only (could). Q1434 3 of 4 sets (could). Q1435 holds (first half could in principle; second half arithmetic). Q1436 one figure out, 0.347 against 0.34 (could). Q1437 holds (could). Q1438 two nets out (could). Q1439 holds at the trial's ties, see F4 (could). Q1440 holds (gap closing under area tie: identity; 1/width form near certain, its 4 to 12 could fail). Q1441 fog on bubbles out (could). Count "5 whole, 6 in part, 1 fail" is right.

| id | sev | where | says | saved output / what is true |
|---|---|---|---|---|
| F1 | high | framing, "as passed on" | under 40,000 to a million for gravity | check_out at 3.5e-29: gravity 4.3e4, 3.1e5, 1.9e11; the 1.5e6 is the fast-electron cap. Size not stated: at 1e-31 gravity 120 to 870 (hops 1.5e6), at 2e-32 25 to 170 (hops 6.1e4). Partly replaced by the 23:06Z update |
| F2 | medium | row.md 1 | 14 places 63 to 66 dB, 28 places 125 to 139 dB on bubbles | only tie by area. By area over gap: 62 to 78 and 118 to 124 (noise.json) |
| F3 | medium | row.md 3, Q1435 | goes as the fourth power of the wave number | flight.json ports area mean .0011,.0083,.052,.434 at ks .02,.05,.1,.2: powers 2.2, 2.7, 3.1. Bubbles 3.2 to 3.6 |
| F4 | medium | row.md 3, Q1439 | Holds (line: 3 to 14 beats, either tie, 2,000 to 9,500, tie 0.1 to 1) | at tie 1, area over gap: 15.8 a place, 10,600 for all. Reported but not flagged |
| F5 | medium | row.md 4 | question 210 open by the letter because the fog misses | the rule also needs first half of Q1431 (both figures missed) and Q1433 (part missed) |
| F6 | medium | row.md 10 | without order the start is three times the tie | area tie only (2.9 to 3.0 at r .81). Gap tie 2.5 to 2.8; ports over all r 1.4 to 3.5 |
| F7 | medium | row.md 1 | noise takes nothing away; area tie serves as well | even row only (twisted loses 4 to 16 dB). Area tie: fog 35x thicker on bubbles, and jumps 0.0006 to 0.005 beat on four ports (sea_jolt) |
| F8 | medium | row.md 6 | 9 to 11 places would do | st_short assumes half the places see left-half noise, half light's; extrapolated from 6 and 12 places on 6 nets. Not said |
| F9 | medium | row.md 2, 6, 9 | 260; 115 (hence 130 to 300); 508; 13.6; 3 to 9 parts in 1e17; 1 in 1e31 | not in any saved output of these sets (other sections; 508 is typed into st_short.py) |
| F10 | medium | row.md 5, 7 | 59 and 113 dB; next level 0.40; best cube 1.0e-31 near 0.78 | in no saved output. I get 59.0/113.2; next level 0.40 for 14 places, 0.38 for 28; 1.0e-31 by interpolating direct.json |
| F11 | medium | scripts | run as saved | ModuleNotFoundError: fn_common (also wh_lib, mv_net needed) in the folders given |
| F12 | medium | framing, update | 2.3e32 per second (spin); supersolid files | not in supersolid/. The arithmetic from it (37,000; 1.3e7; 8e10; 5,900) is right |
| F13 | low | row.md 1 | first odd wave at 1.9 to 2.4 beats | lowest is 1.85 (1.847, rounds to 1.8) |
| F14 | low | row.md 4 | start at more than twice the reach | thrown nets without noise only: with noise 1.73 (1.94x); large bubble, gap tie 0.71 |
| F15 | low | row.md 2, 3 | 4.5 beats; 410; 264,000 | 4.448; 415; 264,537 |
| F16 | low | row.md 5 | a bubble of 8 times the room would hold a second light wave | worst of 12 nets (0.88); middle net 0.96, above reach 0.89 |
| F17 | low | row.md 7 | cube that keeps pace, one value | the favourable sign of the pull; other sign 1.5 and 1.7e-32 (area), best 7.2 and 7.7e-32 |
| F18 | low | row.md 8; check.py | 3.5e-29 m | in st_flight it is the neighbour distance (cube 4.0e-29); check.py uses 3.5e-29 as the cube (beat 903 J) |
| F19 | low | framing | about 100 beats; one voxel per 300,000 years | 100 is the 0.8-beat case (0.09 needs about 30); the years hold for 3.5e-29 m voxels only |
| F20 | low | row.md 3 end | could / could not have failed | first half of Q1435 and the outer parts of Q1440 are in neither list |
| F21 | low | st_mknote.py | guard holds figures against saved ones | it compares hand-typed values at 2 per cent, not the printed words |

**Changed during the run:** src/framing/window_author.md (23:06Z); checked in its new form.
**Not checked:** published quotes and the 2.3 and 3.7 PeV figures; pictures; sources outside the three sets; physics; convergence of row.py's time steps.
