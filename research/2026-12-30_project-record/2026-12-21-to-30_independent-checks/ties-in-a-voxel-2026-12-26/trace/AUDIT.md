# Trace of figures and sources, 9CV (no scripts of the note rerun; saved outputs, git log, pages)

## Faults
| id | sev | where | what |
|---|---|---|---|
| F1 | high | result s5 heading; living 9CV "No other pull does better" | Note's own outputs: thread pull -0.49/-0.11/-0.14, loop -0.13/-0.11/-0.16, ring -0.37/-0.00/+0.14 (1/2/3 lines) against B -0.11/+0.12/+0.22, A 0/+0.20/+0.29. Weighted as for B at 27 of 100 walls: thread -0.48, ring -0.31, loop -0.24 (B -0.13, A +0.04). None stays at -1, but several do better. (pulls_*.json, vacuum weighting by /home/user/audit24/run/trace/pv.py) |
| F2 | medium | s6 Q1866; living "What failed" | Line also had make A, 10 draws: 10 of 10 kept the rule (table.txt, count_4_A_0_10_2). Only B's 7, 8, 4 of 20 reported; "misses" reads as if all plain ties failed. |
| F3 | medium | s12, living "Not new", prereg s3 | Read and Chakraborty 1989 abstract: hole excitations are spinless fermions, spin excitations are spin-1/2 BOSONS. Cited for loose halves excluding: opposite. |
| F4 | medium | s12, living "Not new" | cond-mat/0302460 has no crossings that read neighbors (hops act on own site/link; 3D model has 4-state sites). That construction is in Levin-Wen hep-th/0507118. Read through a page reader. |
| F5 | medium | s4 vacuum figures; living | A averaged by probability only, B weighted by move size. A move sizes 1,2,5. A weighted as B: -0.36 (not -0.57) at 10, +0.05 (not -0.12) at 20, +0.16 (not +0.04) at 27. Not stated. (vac.py) |
| F6 | medium | s8 and living: 9CL "asks for no part of the voxel's own, exact on any net" | 9CL: condition that two charges changing places on one voxel already count minus; voxel's own rule for two charges is put in. Not said. |
| F7 | medium | s9, living energy bullet | "the lower one that its check leaves": CHECK.md R5 and the 10:22Z note say quote no joules a voxel. 40,000-63,000 (CHECK R5) is the net against dark, replacing 83,000-92,000, not the gross 92,000-99,000 it is set against. |
| F8 | medium | s5 soft voxel -(1-r^2)/(1+3r^2) "and by numbers" | No script or saved output found. |
| F9 | low | s5, living | "0 of 826 ... on five, six and seven ports": 826 and 462/1358 are seven ports only (5: 0/195, 80/290; 6: 0/426, 210/672). |
| F10 | low | s6 | Not said that test note marked Q1854, Q1855, Q1859 (and Q1860) "could hardly fail"; Q1865 five-voxel value 0.023 was seen before its line. |
| F11 | low | s6 Q1857 row | "one with the extra minus" only on six voxels at steps >= ring moves (4 voxels at 0.3: 0 of 20). The line says so, the row does not. |
| F12 | low | picture and caption | B crosses "no rule" at about 4.9 lit walls, not about four. At 35/100 B average counts 4 and 5 lines as 3 (output says so, note does not). |
| F13 | low | s4 | Turned ties "any number of other lines +1.00 to +1.05": only 0 to 3 computed. s5 turned "+0.7 to +1.0": with no other line +0.3, +0.5. |
| F14 | low | s6 Q1854; s12 | "2e-14" is from the first run; saved same.txt says 0. Second run also changed sign-change counts (19888->20684, 4036->3582). |
| F15 | low | s11 | 11:02Z and second reader's -0.11, +0.13, +0.25 (and the 11:56Z mean formula as its find) not traceable in files; +0.25 vs +0.22 called agreeing. Formula itself checks against row A. |
| F16 | low | s6 remarks; living Q1863 | "spins right in every one of those cases" includes Q1864, no spin computed. Living gives five-voxel counts only (six: A 4/8, B 4/16). |

## Lines that hold: could they have failed?
Q1854 hardly (a relabelling of signs). Q1855 hardly (algebra). Q1857 yes, though equal strengths seen. Q1858 yes (B open). Q1859 hardly (seen 0 to 5 in 100). Q1861 yes, window wide, inputs partly seen. Q1862 yes. Q1865 five voxels seen beforehand; six could fail. Q1867 (one sign) yes.

## Traced and matching
s4 table and its draw counts; vacuum figures as printed; 500 draws 2e-16; 2,000 draws; 364 choices; ten pulls ranges; all s6 numbers; 83-94 lost; 32-35, 20-22, 14-15 times; 16,384; 9CG four ports; 9GN four seams; 9PM 3.2 times; 27 in 100 (end of a jump 4 to 27, CHECK note R1). Commit order fd9250cd (10:12) < 9de208b5 (10:57) < b7175c79 (12:04); prereg changed once after fd9250c (marked sentence, section 8), note says so. ht_count.py first appears in b7175c79 with its outputs. Saved out/ equals b7175c79.

## Sources
0902.0378: opened; supports (kagome). Ryu 0811.2036: opened; four-coordinated diamond net, four states a site; no statement about charges excluding; use acceptable.
