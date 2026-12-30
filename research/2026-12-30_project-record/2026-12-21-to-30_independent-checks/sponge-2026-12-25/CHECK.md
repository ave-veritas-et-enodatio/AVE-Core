# The sponge of plus and minus voxels: the independent check, one settled list

25 December 2026, thread "Audit branch results independently". The check is the coordinator's pick, not Grant's. A blind reader with own code (checker/AUDIT.md), then a second reader who tried to refute the first (challenge/CHALLENGE.md). Where the two differ, this page follows the second. No person has checked this. Nothing on the branch was changed. The blending of left and right has its own page: `../sponge-blending-2026-12-25/CHECK.md`. x is the size of a voxel in depths.

## What stands
- Exactly four waves at rest, on every sponge in balance, at every strength. Each is even over plus and minus.
- The two halves (as the sponge makes them) have the same density at every point. Speeds and shares match to about three digits by a separate method.
- The colorings of the two foam patterns, the count of waves on a wall for small slides, and all signs of the energy differences.
- All saved outputs that were rerun came back, except one that is missing (16 voxels); a rerun of it agrees within 0.4 per cent.

## What does not hold as written (settled)
| No. | Where | What the note says | What is true |
|---|---|---|---|
| S1 | title, section 1 | both halves sit on the same walls, for voxels 1 to 12 depths across | equal density yes. On walls only from about 6 depths. At 1 depth the wave is within 10 to 20 per cent of even through all of space, at 2 to 3 it only leans to the walls |
| S2 | title, section 1 | a left and a right half | they are new blends of the old halves. Only section 10 says so. The old left's share in the new left: 95 to 98 per cent at 1 depth, 56 to 66 at 6, 51 to 54 at 12 |
| S3 | section 1, ledger | the weight is the imbalance and nothing else | only if the pattern has a likeness that turns plus into minus, or the bias is weak. The note's own wall with two flips weighs 0.07, 0.34 and 0.90 beats at exactly equal shares (3, 6, 12 depths). 0.9 beats is about 1e16 electron weights |
| S4 | section 1, 4 | the match needed is 3 to 9 parts in 1e17; depth has no say | at exact balance depth has no say. Off balance it sets how much an imbalance weighs. The figure is for unequal room at 1 to 12 depths; at 0.1 depth it is 9e-16; for unequal strength at 12 depths 0.9 to 3.1e-16 |
| S5 | section 8 (Q1631), 11 | slope for unequal strength 0.6 to 2.1; 0.05 to 0.10 of an offset at 12 depths | with sudden walls 0.3 to 2.1, and 0.02 to 0.08. The runs had walls more than one depth thick, and left the three-port sponge out |
| S6 | section 8 (Q1628) | even in three directions to 0.3 per cent, "holds" | the script made for that line gives 1.05, 1.27 and 2.45 per cent at 12 depths on three of four sponges. That is a grid effect and the evenness is sound, but the 0.3 comes from a later script, which the note does not say |
| S7 | section 1, 6 | random signs do not destroy the electron; long waves run farther the longer they are; 0.3 micrometer at 100 GeV | shown at 3 depths and for two waves only (0.5 and 0.7 radian a voxel). The rest is the formula carried over ten powers of ten. Plausible, not shown. "Three times as many slow waves" is about two times |
| S8 | section 1, 6, test note Q1634 | one turn is 6.9e14 m; one misfit in 1e31 voxels | 6.9e14 m is the radius, a turn is 4.3e15 m. 1e31 is for 3 depths a voxel; 1.5 to 2.8e30 at 1 depth, about 2e28 at 0.1 |
| S9 | section 5 | the sea would gain 1.4 to 97 beats; the sponge lies 0.9 to 62 higher | the signs are solid. The sizes follow the grid's cut-off (1.7 to 4 times over the range tried) and have no value of their own |
| S10 | section 5, wall table | the run behind Q1638 | it slid by a quarter of a contact along each axis. From 0.16 on one body closes its gap and changes kind, and the run looked at two points of the surface only, so it does not support the odd count. The table's counts are right for small slides, by another run |
| S11 | section 5 | equal cost by a turn changes an even number of signs | not for a slide along a cube's edge, as the table's own first row shows. The bodies conduct there |
| S12 | section 7 | | say that the bias is taken in one direction only. A part along the second mass matrix gives weight at perfect balance too, unless it is odd about the same point. That matters if the bias is a rotor's angle |
| S13 | section 4 | the layer is weightless at 49, 46 and 40 per cent | that is the four-port sponge; two others give 49, 46 and 39, and 49, 45 and 37 |
| S14 | section 6 | 68 to 70 per cent is the best for foam without order | a lower bound; a longer search gave 71 |

## If light does not slow down alike
1 minus speed is 0.016 to 0.035 times x squared. Light and electron are known to match to about 4e-20 on that side, so x may be at most about 1e-9 unless light is slowed by the same factor. The note says that nothing ties the two speeds. It does not say that this rules out its whole range.

## Taken back from the first reader
The headline "not on the same walls" is about strength, not wrong at 6 to 12 depths. Nothing forbids the weight at any strength. The box average that was taken out in the random runs is harmless. The second mass matrix lies outside the note's own model, so S12 is a condition to state and no error.

## Not checked
Random signs at other strengths. Two electrons at once. Whether anything holds the balance. The new purity note of the same thread (`72894364`, Q1656 to Q1667).

## Added at 22:50Z: the full rerun of the saved scripts (reruns/AUDIT.md)
All scripts but the drawing ones were run again. Every saved number came back, but for solver noise and these:
- `out/pace.txt`, lines 1 to 4, does not come from `pace.py` as saved. The script now gives -0.0026 and -0.0293 where the file has -0.0039 and -0.0337 (four-port sponge, 12 depths). The file was made by an earlier version that took the lowest of the four levels and not their mean.
- Nothing saved holds "15 to 17 voxels by the formula" (section 6), nor the 48.6, 45.9 and 39.7 per cent of the layer. The layer's figures do come out when run (S13); the formula's figure was not traced.
- Q1629, "every wall to 25 per cent": one very small kind of wall on the four-port sponge carries 0.85, 0.43 and 0.08 of its share at 3, 6 and 12 depths. The section does not say so.
- Several grid sizes are not written down (rest, share, pace, layer), so a rerun with the listed commands does not match at first.
The rerun's fault S1 (0.3 per cent "in no output") is settled as S6 above.
