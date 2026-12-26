# What an independent check corrects in the ties inside a voxel: the "no" stands, its reasons change

**Date:** 2026-12-26, 13:41Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** correction note, hypothesis level. It goes with section 9CV of the living document and with
`research/2026-12-26_half-units-that-cancel-inside-a-voxel-cannot-keep-two-electrons-apart-since-one-wall-does-not-notice-what-crosses-another-and-the-rule-needs-a-part-that-every-crossing-turns_result.md`. No engine, nothing followed in time, no file on `main` edited, no claim minted.

**Who checked:** the thread "Audit branch results independently", asked by me, *not Grant's pick.* Three blind readers with their own code, three challengers, one rerun of everything; its list of 13:25Z has 21 points, H1 to H21. Of 12,368 stored numbers all but 72 came back in its rerun, and those 72 are H1. **I take over all 21.** *Worked again by me* are H1, H2, H3 (for a dark start), H12 and H21; the others I looked up in its scripts and outputs. No person has checked any of it.

## 1. In short

- **The "no" stands:** half units that cancel inside a voxel do not keep electrons apart. For ties all alike it is certain if their ends run free. For ties that favor near walls it is likely and not proved. For a large vacuum it is shown for neither.
- **The best reason is new, and it is the check's.** Two electrons on such ties look just like two that exclude. A third and a fourth give it away.
- **My short reason covers less than I said.** "One wall does not notice what crosses another" is proved for a voxel with no other lit wall, and for ties all alike in any crowd.
- **"The rule goes where the electron begins to run" is taken back.** So are all prices in joules.
- *What a maker has to have* stays as it was: two crossings act on one shared thing that minds their order. The list of such makers is not closed.

## 2. The points

| | what stood | what is right |
|---|---|---|
| **H1** | Q1863: ties all alike pass in 0 of 60 and 4 of 8 cases, near first in 17 of 60 and 4 of 16 | **59 of 60 and 8 of 8; 17 of 60 and 8 of 16.** My search dropped copies of equal levels in tables of 1,500 states and up. Repaired (each state found is taken out before the next is looked for) and all counted again, with the same numbers. *So by the line that was to decide, ties all alike pass.* My second slip, found while repairing: the yardstick took the third level of one electron, and in a crowd that level comes four times. It moves no count |
| **H2** | *not in the note* | **Three and four electrons.** Put a minus in by hand for each trade: ends that exclude then share, and all spins alike must lie lowest. The check: 0 of 110 with ties, 12 of 12 with ends that really exclude. Mine (ht_more.py): with two electrons all 60 cases pass; with three and four, ties all alike 0 of 45, near first 3 of 57 (all three on four voxels with the strongest steps), ends that really exclude 75 of 75 |
| **H3** | "One wall does not notice what crosses another", "however it is tied" | Proved with no other lit wall. With ties all alike exact in any crowd. With near first the two orders count opposite in 22, 26 and 35 of 100 choices of walls with 2, 4 and 6 others lit (7, 10, 18 of 100 of the weight), and alike on the mean, +0.85, +0.75, +0.62 (mine, ht_dark.py crowd; the check has +0.56 to +0.86) |
| H4 | "anything else that is ordinary and sits at a wall" | A pair part with a plus where it lights a wall and a minus where it puts one out gives the minus for every two of 14 dark walls, and still ends share. The sign at a dark voxel is no test of sharing, either way. The 500 random ties of ht_dark.py could not fail |
| **H5** | the trade goes from −1 to +1 as walls light up | That holds for the two ends of one line. Over all starts it is a plus from the outset, +0.42 to +0.44 (all alike), +0.21 to +0.25 (near first). The curve and the picture are replaced |
| H6 | an electron runs free from 27 in 100 lit walls | That is for bare lines. With ties all alike ends run free from some 5 in 100, by trial states |
| H7 | "what is left is of two kinds" | Two are worked out here. A third is in section 9CN, a line's end beside its partner line's end, which is no light electron (section 9PK). Rings that read their lines while steps stay blind make no rule by themselves on 4 to 6 voxels; no proof |
| H8 | a mean near nought is "no rule" | It is a mix of clean cases: 41 to 43 in 100 keep apart, 35 to 38 share, 19 do neither (near first, one other line). The trade of two electrons far apart has been worked for neither |
| H9 | "the mean is fixed, whatever the ties" | True for a swap of two halves in a finished cancelled state, so for ties all alike. Near first has −0.11 where the formula says nought |
| H10 | three lit walls are enough | They are, if two halves alone on a voxel cancel plainly and a half has two states a wall. Without the first a pull exists that makes every trade a minus on three walls, on four, and in one run on five, but never the full one |
| H11 | "no other pull does better" | Three of my ten do. None keeps the full minus |
| H12 | Q1866 "misses" | Near first misses, 7, 8 and 4 of 20. *Ties all alike passed all ten draws, and I had not said so.* It proves nothing for them, since an even number of standing lines cancels among itself |
| H13 | 32 to 35, 20 to 22, 14 to 15 times 903 J, or less by a lower ring current | No joule figure stands. In ring moves a tie has to be worth 3.8, 2.3 and 1.6. Q1861 is not decided |
| H14 | the list of what is put in | Missing: that a voxel costs the same whichever of its walls are lit. Near first differs by 1.3 to 1.6 ring moves by itself |
| H15 | Read and Chakraborty 1989 for halves that exclude | They say the opposite. Replaced; one more source added |
| H16 | section 9CL is exact on any net | If never two electrons are on one voxel, or a rule for those two is put in |
| H17 | 64 states for 14 walls | For the full minus. Eight states give 85 in 100 of it for every two of 14 walls |
| H18 | "it is Grant's bond" | As I read it |
| H19 | an end keeps its half unit | Shown for the crossing that reads the walls only |
| H20 | rows Q1857, Q1860 | Q1857 holds only as asked, for strong steps. The 16.5 in 100 of ties all alike is a figure without a crowd |
| H21 | 826 moves "on five, six and seven ports" | 195, 426 and 826; with positrons 80 of 290, 210 of 672 and 462 of 1,358 clash. (C) was worked with up to three other lines |

**The fixed lines, put right.** Hold: Q1854, 1855, 1857, 1858, 1859, 1862, 1865. For one sign of the steps: Q1867. Ties all alike pass and near first fails: Q1863, 1866. Not decided: Q1861. Miss: Q1856, 1860, 1864.

## 3. Energy in, stored and out

Nothing changes for the minus: nothing in, nothing stored, nothing out. *What changes is the bill for the ties.* They would have to be worth 1.6 to 3.8 of a bare line's ring move each, and nothing found is. There is no figure in joules, because the ring current of a voxel is not known.

## 4. For the next steps

Any new maker is tested with three and four electrons, on whole pieces, with rings, steps and pairs together, and equal levels are counted one spin at a time. That goes for question 155.

## 5. Where

The check's list and scripts are in the project's own folder and not on this branch. Mine: `research/2026-12-23_spherical-voxel-working-scripts/halfties/` (ht_count.py, ht_more.py, ht_dark.py, ht_picture.py).
