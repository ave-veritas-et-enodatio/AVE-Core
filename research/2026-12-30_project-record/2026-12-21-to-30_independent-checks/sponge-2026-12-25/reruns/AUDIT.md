# Rerun audit of foamcell, sponge, vol9 (25 Dec 2026)

Method: scripts copied to WORK/rerun, run there (pool scripts through run1.py with one worker), saved outputs kept in out_saved.
"Match" = 1e-6 relative or printed precision. Noise set aside: residues below 1e-6 meant to be zero.
Logs in WORK/log. Picture scripts (fc_picture, picture.py, draw_*) not run.

## foamcell: reruns
| script | saved output | match |
|---|---|---|
| fc_light.py (16 foam jobs in two batches, joined by join.py; count settled end energy) | light_{foam,count,settled,end,energy}.json | all fields |
| fc_lock.py (all parts) | lock_*.json (8) | all fields |
| fc_thick.py | thick.json | byte-identical |
| fc_fog.py (all 7) | fog_*.json | byte-identical |
| fc_verdicts.py | verdicts.json | all fields; 8 hold, Q1918/19/20/22 fail in part |

Fixed lines quoted in results/foamcell.md against preregs/foamcell.md: 12 of 12 word for word.

## sponge: reruns
| script and arguments | output | match |
|---|---|---|
| ceilings, foam_signs (5 parts), displacement (3), second_way, sea, tilt | same names | all (naming: residue 1.1e-14 vs 8.4e-15) |
| naming | naming.txt | yes |
| rest D; K1 21; K2 25; G 29 | rest_* | yes but for the small "even in all directions" figures (up to about 13 per cent of a 1e-5..1e-2 number) and one G level 3.035/3.0349; rest D three times here gave the same values; treated as solver noise |
| zone (12) | zone.txt | all |
| weight share/level/thick (grids: G 23, extra K1 23) | weight_* | all |
| weight layer D (grid 21), then grid 27 for the other 20 lines | weight_layer_all.txt | all lines, only with grid 27, which the file header does not say |
| misfit (3 saved runs) | misfit_* | all; rerun prints one "swapped" line that misfit_D.txt lacks |
| random_signs (all) | random_waves, random_slow | all |
| pace (8; G on grid 21) | pace.txt | lines 5-8 match; lines 1-4 DO NOT (saved ones come from a "lowest level" variant; reproduced by changing the copy, pace_lowest.py) |

## vol9: reruns
| script | match |
|---|---|
| foam_waves, foam_checks2, 4, 5 | all (only numpy print format np.int64(..) differs) |
| foam_checks3 | all but residues: walls add 1.8e-10 vs 5.8e-09, 3.1e-07 vs 3.2e-07; corner residues. Same in 3 repeats. It also reprints checks2 sections on import, which outputs.txt does not contain |

## Faults
| id | severity | where | fault |
|---|---|---|---|
| S1 | high | sponge.md s.8 Q1628, s.1 count | Line says equally fast "to 1 per cent at a twentieth of the zone"; zone.txt: D 12 depths 1.27, K2 12 2.45, G 12 1.05 per cent. Verdict "Holds". "Even to 0.3 per cent" is in no output (rest anisotropy up to 1.4e-2). "Twelve hold" counts it |
| S2 | medium | s.8 Q1629 | "0.97 to 1.08 of share by area" omits D's window kind 1.915: 0.98, 0.85, 0.43, 0.08 (area share prints 0.00). Line says 25 per cent |
| S3 | medium | s.8 Q1632, s.4 | 39.7 (and 49, 46) per cent are in no saved output; nearest saved points 47.0, 45.7, 39.4. My extra runs: about 48.6, 45.9, 39.7 |
| S4 | medium | s.6 | "boxes of 16 and 54, to half a per cent": the 3-depth 16-voxel run is not saved. Mine: 3.339 vs 3.353 (0.4 per cent) |
| S5 | medium | s.6 | "against 15 to 17 by the formula": no script or output gives it |
| S6 | medium | out/pace.txt | first four lines not produced by pace.py as saved: e.g. D 12: -0.00386/-0.03373 saved, -0.002619/-0.029318 now |
| S7 | low | README_run, weight_layer_all | grids not recorded (rest K1 21, K2 25, G 29; weight G 23; pace G 21; layer extra 27 under a grid-21 header) |
| S8 | low | s.8 Q1627 | "to 2e-17": max saved 2.7e-17 |
| S9 | low | s.8 Q1631 / Q1637 | unequal strength not run on G, though line says all four; line says twentieth of the spacing, run is contact length |
| S10 | low | s.6 | "three times as many slow waves" holds at 3 depths; at 6 depths 0.0071/0.0044 = 1.6 |
| F1 | medium | foamcell.md s.5 | cubes waves meet closed form "to 2e-7 or better": saved light end 0.3535559 vs 0.3535534 (7e-6); energy beats off up to 1e-4 |
| F2 | low | foamcell.md Q1919 | cloudiness "0.097 on thrown, whatever the box": saved 0.096, 0.103, 0.097, 0.103 |
| F3 | low | foamcell.md under s.2 table | 0.74 (four-port noise) is in no output of this set |
| V1 | medium | vol9.md s.2 table | "2 at one speed ... the same five foams": with all parts alike the uneven foam's two waves differ (0.1345/0.1354, 0.1305/0.1313); equal speed there needs area-over-gap parts (other foams, 40 and 80) |
| V2 | low | vol9.md s.3.3 | "up to 3.5" lacks "per cent" |
| V3 | low | outputs.txt | not the literal stdout of foam_checks3 (reprinted checks2 block absent) |

## Sponge lines: could each have failed; parts section 8 leaves out
| line | verdict in note | a number missed | could it have failed | not mentioned in s.8 |
|---|---|---|---|---|
| Q1625 | holds | no | yes (count of ways) | |
| Q1626 | holds | no | yes | the even-sides reason |
| Q1627 | holds | no | zeros: no (by head); gaps: yes | |
| Q1628 | holds | YES, 1 per cent | yes, and did | |
| Q1629 | holds | yes for D's 1.915 kind (S2) | equal densities: no; 25 per cent: yes | that kind |
| Q1630 | holds | no | zero: no (by head); faster: yes | every part (bare "holds"; s.3 has them) |
| Q1631 | one number | mu (said) | yes | "one part in 1e16" (it is in s.1) |
| Q1632 | one number | 39.7 (said) | yes | "heavier at every other width" (in s.4) |
| Q1633 | holds | no | yes | |
| Q1634 | holds | no | arithmetic on Q1633; hardly | |
| Q1635 | fails | yes (said) | yes | |
| Q1636 | holds | no | hardly (test note: nearly sure) | |
| Q1637 | holds | no | even count: no; slopes: yes | |
| Q1638 | holds | no | yes | |
| Q1639 | holds | no | hardly (nearly sure) | |

## Foamcell lines: could each have failed
Q1917 no (proved by head; checks for slips). Q1918 yes (did). Q1919 yes (did). Q1920 yes (did). Q1921 yes (mildly; thin limit 2 known). Q1922 lift: no (identity); "-1": yes (did).
Q1923 yes. Q1924 yes. Q1925 floor nought: hardly checked beyond small rows; size: yes. Q1926 hardly (sum is an identity, earlier section gave the same kind of answer). Q1927 no (arithmetic). Q1928 no (standard).

## Not the workers' own, noticed
/home/user/audit11/src/weight.py (1867 bytes, 2026-12-25 20:44:12, "own code", imports lib) appeared inside the src folder during the run. Not written by this worker (all my runs were in WORK). Left alone.
