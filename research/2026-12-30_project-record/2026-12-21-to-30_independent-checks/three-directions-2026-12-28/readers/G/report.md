# Sheet G: the author's program, line by line

Checked 2026-12-28, 11:25 to 12:05 UTC. My scripts and outputs are in `/home/user/audit54/run/G/work`. Everything below is my own computation or my own reading of the files, unless it says otherwise. No papers were opened.

## Answers in brief
1. **THE PROGRAM IS SOUND.** The four moves, their relinking, the factors in acc(), dS and the hash tables are right. I found no bug that changes a number in nets_out.txt.
2. **DETAILED BALANCE HOLDS** for all four moves, tested against an exact list of all nets up to 8 voxels. It also holds with the rule against pinches (NONECK=2, swaps only). It fails for NONECK=1, which no run in nets_out.txt uses.
3. **THE RUNS CAN'T BE REPEATED FROM WHAT IS WRITTEN, but the missing settings can be found.** ec = 0.005 everywhere I could test. There is also a second hidden number, a price kc on each corner. It is 1.9 in the wish-alone lifetimes (C3) and 0 in "both together" (F). With these, all 36 lines of F3 and 24 lifetimes of C3 repeat exactly.
4. **SO TWO DIFFERENT SETTINGS ARE COMPARED** in "if crooked walls cost something as well it lasts longer". At equal kc the sentence survives, but the gain is smaller for the weakest wish.
5. **"CORNERS NEAR SIX" IS NOT TRUE for the long lifetimes.** At 128 voxels with kc = 0 they sit at 6.2 to 6.8 a voxel (14.4 to 15.7 neighbors).
6. **"LEFT" IS REAL.** Noise alone can't trip it, and 10 of 10 nets I followed stayed out. **"BACK" IS NOT.** The one net of ten that "folded back" only dipped under the mark for one look.
7. **"FALLING TOWARD 3 AS THE NET GROWS" ISN'T SHOWN.** The first step (128 to 432: 3.14) is left out, and in longer runs the numbers stay at 3.13 to 3.19. At the same number of corners a voxel they don't fall either (3.12 to 3.21 in one set, 3.19 to 3.25 in a longer one).
8. **"A FLAT AND A CRUMPLED START AGREE" HOLDS ONLY FOR FREE SWAPS** and the longest b = 0.4 runs. At g = 1 a really crumpled start hasn't come back after 10,000 rounds.
9. **THE "THREADS" NET BEHIND THE NOISE NUMBERS WAS NEVER THROWN WITH DICE.** It is the program's grown start, seed 4, corner for corner.

## 1. nets.c line by line
**Right, checked by reading and by test:**
- 2-3 and 3-2: picked with chance 1/(2 N3) both ways, so the factors N3/(N3+1) and N3/(N3-1) are right. 1-4 and 4-1: 1/N3 both ways, factors N3/(N3+3) and N3/(N3-3), right.
- Relinking: with the three refusals (a = b, line ab there already, seam xyz there already) no outer neighbor can be one of the corners being changed, and no two outer neighbors can be the same corner. So the special cases in the code are never needed and do no harm.
- dS: all changed walls and voxels are in, also a wall or voxel that appears or goes.
- Hash tables: deleting with backward shift is right, and the keys don't overflow at 60,000 voxels.
- pinches() and necks() count each case once.

**Tests in a copy:** the summed dS against S counted afresh, all terms on, up to 432 voxels: biggest gap under 6e-12 (1-4 and 4-1 only in nets of about 8 voxels). A stricter check of my own (right face for each link, neighbor lists, one closed ring round each line) passed all 3,200 times, over about 390,000 moves taken.

**Bugs and oddities:**

| What | Changes a number in nets_out.txt? |
|---|---|
| NONECK=1 is broken: each 2-3 move itself leaves three voxels that touch without a seam, and the way back is often forbidden. No detailed balance | No, never used there |
| NONECK=2 isn't tested in the 1-4 move, which makes a pinch each time | No, only swaps were run |
| The rounds loop asks `k<nT` while nT changes, so looks at the end of a round favor nets that just lost a corner | Hardly: 761.7 instead of 761.9 corners at 128 voxels. At 8 voxels it is 16.77 instead of 16.88 |
| shells() counts the voxel itself (distance 0) and divides by N. The starting voxels are picked fairly | Ways are low by 1/N (0.8 percent at 128). The flat values use the same count. "Directions" shift by 0.05 or less for laid-out nets, by up to 0.3 for the ball |
| STOPWAY and STOPLOW runs end before the final check() | No number, but see part 6 |
| check() doesn't test that a link sits at the right face, nor the ring round a line | No, my stricter check passes |
| The price kc and the switches (NONECK, PRE, PREG, STOPWAY, STOPLOW, MEAS, EVERY, DUMP) aren't explained in the head | Yes in effect, see part 3 |
| STOPLOW prints "STILL IN THREADS" whatever the net looks like | Wording only |
| "swaps taken for each voxel" leaves out the MEAS part | Not printed in nets_out.txt |
| `few` and `qb` are worked out and never used; kelvin(2) isn't a proper net and is refused | No |
| numbers.py has the name of a Python library, so noise.py and balls.py crash if run where they lie (Python 3.13) | No. From another folder the first 12 lines of noise_out.txt repeat exactly |

## 2. Detailed balance by exact counting
My own list (exact.py): 1, 2, 5 and 39 kinds of nets with 5, 6, 7 and 8 voxels (1, 25, 2,145 and 529,977 labelled ones). The number of moves there and back matches for all 234 pairs. Then nets.c, looked at after a fixed number of tries, sorted by voxels, corners, neighbor numbers and sides:

| Run | Looks | chi2 / classes | Biggest gap |
|---|---|---|---|
| Swaps, 7 voxels, g, b, well on | 2 million | 9.4 / 5 | 2.0 sigma |
| Swaps, 8 voxels, g, b, well on | 3 million | 40.7 / 37 | 2.7 |
| Swaps, 8 voxels, all alike | 3 million | 32.3 / 37 | 2.1 |
| Swaps, 8 voxels, author's q0, z0, ec | 3 million | 20.6 / 13 | 1.9 |
| All four moves, everything on, five seeds | 4 million each | 64.0, 23.5, 33.1, 23.4, 59.2 / 33 | 3.2 |
| The last four of those seeds together | 16 million | 31.3 / 39 | 2.3 |
| All four moves, price on voxels only | 4 million | 41.0 / 44 | 2.4 |

Two of the five single seeds are high (64 and 59). I ran the four fresh seeds because the first was high. Together they fit, so I take it as noise: the classes move together and the errors come from only 50 blocks. The same test with looks at the ends of rounds fails clearly (chi2 23,678), so the test can see a small fault.
NONECK=2, swaps only: every allowed move among pinch-free nets has an equal way back (7 and 8 voxels), and none leads out of that set.

## 3. Can the runs be repeated?
Not from what is written. Missing: ec, kc, the number of rounds, looks and spacing for the averaged runs, most seeds, and the settings of section E. result.md also says 5.10 where the runs used 5.1043.

| Section | Settings found | Repeats? |
|---|---|---|
| F3 (g 0.1, b 0.1, seed 1: 9,100 rounds, way 3.32) | ec 0.005, **kc 0**, q0 5.1043, C0 768, seed as printed | All 36 lines exactly |
| C3, g 0.15, 0.2, 0.3, 0.4 (128 voxels) | ec 0.005, **kc 1.9**, seeds 1 to 6 in order | All 24 numbers exactly. g 0.5 also, seeds 1 to 4 |
| F4 | as F3; STOPWAY 4.6 for 432 | The 3 lines I ran exactly (432, 0.3 0.2 seed 1; 128, 0.1 0.3 seed 1 and 0.3 0.4 seed 2) |
| F5 | as F3, PRE 12000, PREG 0.1, STOPLOW 2.45 | The 3 lines I tried exactly (0 0.4 seeds 1 and 2; 0.1 0.4 seed 2) |
| A, C averages | kc 1.9, ec 0.005 fit the corners a voxel within scatter | Not exactly. I tried some 150 mixes of rounds, prints and spacing |
| B averages | kc 0 is ruled out (6.59 corners against 6.03, b 0.4, 128 voxels) | Not tried further |
| F1 | kc 0 fits (6.254 against 6.264 corners); kc 1.9 doesn't (6.03) | Not exactly |
| C2, D, E, F6, F7 | not tried | |

**What the hidden kc does.** Free nets pull towards more corners with a strength of about 1.9. With kc = 1.9 the well sits near 6. With kc = 0 it doesn't: 7.4 corners a voxel for free swaps at 128 voxels, 6.83 (g 0.1, b 0.1), 6.50 (0.1, 0.3), 6.33 (0.1, 0.4), 6.22 (0.3, 0.4).

**Fair comparison** (128 voxels, seeds 1 to 4, up to 200,000 rounds, thousands of rounds until LEFT):

| g, b | kc 0 (the author's for "both") | kc 1.9 (the author's for "wish alone") |
|---|---|---|
| 0.3, 0 | 12.9, 12.4, 5.9, 9.8 | 14.8, 9.0, 8.1, 14.8 |
| 0.5, 0 | 10.2, 17.2, 26.2, 61.6 | 39.6, 15.7, 24.5, 139.5 |
| 0.1, 0.1 | 9.1, 12.0, 26.2, 22.5 | 9.7, 11.0, 7.5, 12.0 |
| 0.1, 0.2 | 95.2, 149.8, 68.1, 55.7 | 46.4, 33.4, 32.5, 43.7 |
| 0.2, 0.1 | 62.1, 32.7, 16.9, 36.4 | 29.5, 68.9, 25.5, 21.9 |
| 0.3, 0.1 | 113.0, 154.8, 75.5, 18.0 | 142.2, 46.0, 42.2, 142.9 |
| 0.1, 0.3 | four over 200 | over 200, 192.1, 132.2, over 200 |
| 0.3, 0.2 | 38.5, over 200, 102.6, over 200 | four over 200 |
| 0.1, 0.4 and 0.3, 0.4 | in F4: none in 600 | eight over 200 |

So the price on crooked walls does make it last longer at either setting. But at g = 0.1, b = 0.3, one of the "firmer settings" where none let go, two of four let go within 200,000 rounds once the corners are really held near six.

## 4. The end of the laid-out state
- **Noise alone:** no. In the laid-out state the way over 8 starts scatters by 0.02 to 0.06 round 2.27 to 2.35 (20,000 to 40,000 rounds, a look every 100 or 200). The mark 3.2 is some 15 scatters away or more. At weak settings the real way itself wanders up as the net starts to leave.
- **Does LEFT end in threads?** I followed 10 nets (5 settings, b 0.05 to 0.2, kc 0) for 20,000 more rounds. The last 5,000 averaged 2.90 to 3.65. None went back to the laid-out 2.3; single looks under 2.6 were 0 to 3 percent. Not followed: b = 0, and 432 voxels.
- **Leaving towards the ball would go unnoticed,** since only a longer way stops the run. At 128 voxels one printed way can't tell the two apart: laid out 2.27 to 2.35, ball 2.21 (kc 1.9) or 2.11 (kc 0), and 8 starts in a ball scatter by 0.1. The "STILL THERE" lines end at 2.20 to 2.42. The biggest neighbor number does tell: 16 to 27 laid out, 42 to 60 in the ball. In the runs I followed nothing went to the ball. At 432 voxels the way tells them apart (3.3 to 3.4 against 2.63).
- **"BACK" (F5) is a single dip.** I repeated "0.1 0.4 2 BACK after 369400, way 2.41" and went on for 6,000 rounds: the mean way was 2.52, with 29 of 30 looks above the mark of 2.45. The laid-out net at that setting has 2.294 +- 0.009. The two "0 0.4" lines do the same (2.46 to 2.71 and 2.40 to 2.61 afterwards), but there a longer run (100,000 rounds) does come down to 2.33, against 2.21 from the flat start.

## 5. "Directions"
From nets_out.txt, with errors from half-to-half difference or scatter/sqrt(40), whichever is larger (40 looks is a guess where it isn't written):

| | 128-432 | 432-1024 | 1024-2000 | 2000-3456 | 3456-8192 |
|---|---|---|---|---|---|
| Author, g = 1 | **3.14 +- 0.04 (left out in result.md)** | 3.24 +- 0.03 | 3.13 +- 0.03 | 3.14 +- 0.01 | 3.09 +- 0.01 |
| Same setting, 8,000 rounds first (mine, 1 seed) | 3.13 | 3.18 | 3.19 | 3.14 | 3.13 |
| Same corners a voxel, 6.05 to 6.10 (mine, tight well, 2,000 rounds first, seed 1) | 3.12 | 3.15 | 3.21 | 3.20 | |
| The same, 6.04 to 6.08, 8,000 rounds first, seed 2 | | 3.21 | 3.19 | 3.25 | 3.21 |
| Flat Kelvin foam, same count (exact) | 2.95 | 2.98 | 2.99 | 2.99 | 2.99 |

My rows carry about +- 0.03 (+- 0.01 to 0.02 in the last step).
- **The author's nets aren't alike from size to size:** corners a voxel go 6.24, 6.20, 6.15, 6.11, 6.08, 6.04, because the well is soft. At equal corners the fall is gone, so most likely this produced it.
- **Long enough?** Nearly. At 3,000 rounds (my repeat) there were 172 swaps a voxel at 1,024 and 105 at 3,456. The start is forgotten nearby, but not quite at large: 8,000 rounds give 6.596 instead of 6.619 at 3,456 and 8.687 instead of 8.749 at 8,192.
- **The other rows:** free 6.6 to 15.6, still climbing. Both together 3.08 to 3.26, as written. b = 0.4: 4.0 to 4.1 up to 1,024, then 5.5 and 3.7 from size to size, so "4.0 to 4.4" is an average over uneven steps.
- **File names (my reading):** `eq_L_b_PRE`, `nb_L_g_PRE`, `fs_L_b_PRE_seed`, `lg_` a longer eq, `hy_L_g` from threads, `np_L_g_NONECK`, `size_L_g_b`, `fromball_L_g_b`. The `_0`, `_100`, `_400` are the free rounds before the start (0 = flat).
- **Do a flat and a crumpled start agree?**
  - Free swaps: yes. b = 0.4: yes in the longest runs (4.37 and 4.40; 5.07 and 5.02), no in the shorter ones.
  - b = 0.6: no (4.38 against 3.54 at 1,024). b = 0.2 at 1,024: 3.57, 3.70 and 4.19.
  - g = 1: the "_100" start agrees, but it was hardly crumpled (way 4.1 at 1,024; a ball has 2.85). After 400 free rounds and 10,000 rounds at g = 1 the net is still elsewhere: 3.71 against 3.43 at 432, 4.29 against 4.49 at 1,024, with single voxels of 47 to 51 neighbors against 16 (one seed each).
  - Both together: no (F2, and the author says so there).

## 6. Sentences in result.md that the runs don't carry
1. "Settled values from a flat and from a crumpled start agree": only for free swaps and the longest b = 0.4 runs. Not for the states that hold three directions.
2. "falling toward 3 as the net grows": see part 5.
3. "a soft well that keeps the corners near six a voxel": not at 128 voxels with kc = 0. The price kc isn't mentioned anywhere.
4. "threads folded back into a laid-out net once in ten runs": a dip, see part 4. So it is none in ten.
5. "Own tests, all passed ... at the start and at the end of each run": the lifetime runs (C3, F3 to F6) stop before the end check. My copies did pass it where I ran it.
6. "a net of threads can do with three corners a voxel" and the threads row of the energy table: `n6_thr.txt` is the grown start (`sphere`, 432 voxels, seed 4, no rounds), the same corners exactly. It has the fewest corners possible (3N - 10 = 1,286) and one voxel with 136 neighbors. Nets I did throw with few corners (1,332 and 1,518) give 1.18 to 1.19 a corner (equal) and 1.25 to 1.28 (blocks), so the size of the number stands.
7. "580,000 to 600,000 J for each corner, whatever the net": the author's own noise_out.txt has 1.2866 for the threads with blocks, which is 646,000 J, and up to 1.75 for the tiny nets.
8. "One try in 110 / 90 to 230 / 74 / 220 is a swap": not in nets_out.txt. My runs at 1,024 voxels give 1 in 106, 83 to 226, 75 and about 200, so they are about right there. At 3,456 voxels g = 1 gives 1 in 172.
9. "With the wish alone they never folded back": seven runs (C2), without their number of rounds.
10. "A rule against pinches helps neither": one run for each size and g, without the number of rounds or a lifetime to compare. At 1,024 voxels with g = 0.3 the net hadn't left yet (4.58).
11. cells-line14.tsv says "It stays laid out if ...". result.md itself says that isn't shown for good.
12. The wish-alone lifetimes at 432 voxels are left out of result.md. At g = 0.5 they are 23,500, 24,900, 25,900 and one over 60,000, no longer than at 128.
13. "some 117 digits": numbers_out.txt says 118.

What does stand: the ball for free swaps, that the wish holds a net laid out from a flat start for thousands of rounds while neighbors swap, that the price on crooked walls lengthens this, and that the author calls the long run open.

## Not done
- No exact repeat of the averaged runs (A, B, C, F1). C2, D, E, F6 and F7 weren't tried, nor C3 at g 0.6 and 0.7 or 432 voxels. Of F4 three lines of twelve.
- "Print has the jump near 3.8" wasn't looked up.
- My g = 1 checks of part 5 have one seed for each size and setting. Exact counting stops at 8 voxels.
- questions.md and the paper claims in result.md weren't checked.

## A slip of mine
At 11:46 I ran noise.py from inside the author's folder. Python left a `__pycache__` folder with one file (numbers.cpython-313.pyc) in `author/scripts`. I checked that it was mine and that no file of the author's had changed, then removed it. Only the folder's own time stamp differs now. After that I worked from copies.
