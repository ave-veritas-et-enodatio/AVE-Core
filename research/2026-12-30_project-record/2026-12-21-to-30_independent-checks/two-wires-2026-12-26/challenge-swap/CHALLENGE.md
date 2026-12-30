# Attempt to refute the check of section 9PI (swap of the two wires)

All numbers from own code in this folder (ch_*.py, printouts ch_*.out). No saved script and none of the checker's scripts was run; their code and printouts were read. Nothing stepped in time.

## What I tried and what came out
- **No-go for the plain swap.** Could not break it. Totals q1+q2 and m1+m2 are kept by each step; pairs add nought. A sea of foursomes carries total (0,-2) under a plain swap, so it would stop the last light on foam.
- **Film twice = -1.** <-y|x> is antisymmetric in the two pointers (1e-16). Kelvin's foam: walls 3 crossings with -1, 0 with +1; seams 2 and 1 (ch_sign.py). By the numbers alone (ch_sp4.py): for odd t the end (1,1) is a part plus its own film image with odd pairing, so the film twice is forced to -1; for even t no such part exists and the numbers leave it open. Published for the same pair of ends: arXiv 1507.08290, sections VII and VIII (bound state of two film-image dyons is a Kramers doublet fermion).
- **But a film image must exist.** On a foam a literal pure gyrator puts line ends at corners in wire 2, so the wires are no film images and the proof has nothing to act on. Six foams without order, 16 voxels (ch_foam.py; some seams at the box edge unmatched in five of them, none in foam 2): the two lowest levels part by 0.007 to 0.24 steps with the pure gyrator; with the film-alike crossing pairs are equal to 1e-14. So for t = -1 on foam the note's sentence "up and down part" is right, for another reason than the one it gives.
- **Corner numbers** (ch_corner.py): 2.28391, 0.52512, 0.09186 hops reproduced. The sector holds +1 at (seat, wire 1) and -1 at (seat, wire 2). One end held: up and down equal to all digits. An end free to step in the same model: 1.4 to 24.8 hops. No reading makes the printed numbers an up/down energy.
- **Counterexample** (ch_odd.py), with another rule for pairs (section 9PG's two orders, not the four solid angles): prices 5.5918, 6.6310, 8.3631, four levels at nought, speed 0.707 in every direction (the checker's 0.68 to 0.74 comes from a small offset in that code), no other zero. ch_odd2/3.py: it stays with line first and partner line first weighing unlike, down to one way only, if the two wires are exact film images (prices 5.03 to 8.27). If the wires differ by 5 parts in 100 it is lost: least level 0.1225. So a symmetry holds it, and the wires must be exactly alike.
- **What the counterexample is not.** Not a foam. By the mirror of each wire its charge has strength 1/2 under the light left, 68 times 1/137 (by hand).
- **On foam the second sign stays put in.** Like signs, every step crossing: 0 of 25 choices give four straight levels at rest, with unit or natural weights. Extra minus: 19 and 25 of 25 (ch_tables.py).
- **Light** (ch_light.py, ch_light2.py): sum two branches, difference none; least level 4.309 with coils over four walls; with coils round seams only the difference never moves at all.
- **Exchanges** (ch_sp4.py): every part that hands wire 1 wholly to wire 2 has the note's form, one whole number, with no condition on films. Film-alike whole exchanges: 7 with entries up to 4, all pure trades; proof by A(1,1)=0 and g- = -g+.

## New
- **Trail.** Coils round seams of three walls act on both wires of a wall alike (sw_corner.py asserts it: "wires_apart"). So E1-E2 of a wall never changes except when an end crosses. An end that walks leaves an odd E1-E2 on every wall crossed. One corner, own count (ch_trail.py), push 1/137: 83, 140, 185 J after 1, 2, 3 walls, against 64, 77, 64 J with walls that keep the wire. At push 0.14: 4.33, 8.66, 13.00 hops. Long way: at least about half a unit line a wall. Coils over four walls would free line ends and tie single partner ends instead: strengths 1/137 and 8.56 multiply to 1/16, free unit ends need 1/4 (Dirac). The checker has the first half as a side finding in own_verdict.md but not in the result.

## Verdicts
ANSWER partly; SW-1 partly; SW-2 upheld; SW-3 partly; SW-4 upheld; SW-5 upheld; SW-6 partly; SW-7 partly; SW-8 upheld; SW-9 partly; SW-C1 upheld; SW-C2 upheld; SW-C3 upheld; SW-C4 partly; SW-C5 refuted; NEXT partly; WAYS partly; NEW-1.

## By hand or not checked
By hand: strengths under the light left, foursome total, that a corner cannot be labelled, tilts. Not checked: 815/189 counts, real wave ohms of any gyrator wall, uneven corners of the note's table, whether coils over four walls would arise by themselves.
