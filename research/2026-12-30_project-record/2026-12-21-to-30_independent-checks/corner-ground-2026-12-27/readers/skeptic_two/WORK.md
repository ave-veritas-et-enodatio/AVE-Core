# skeptic_two, WORK.md. Written in order. Times by the clock of the machine.

## 0. My guess, before the draft was opened (author's note, question sheets, co_ground.py read only)

Guess: most of the author's own arithmetic stands. Weak places I expect, in order:
 a. D in the slow passage: "D up to two pairs" gives 1e-32 s, but the same D gives ~46,000 eV for one second, not 24,000. Two different D's, not said.
 b. The levels in the case "weak tie" do not pass each other, they start (nearly) level and part. Zener's formula is for levels that pass. A start at the closest place leaves a power, not an exponential, unless the start is smooth.
 c. The piece: every corner of the four-corner piece has three seams, walls of three; a foam's corner has four. The author says so (table, sections 7 and 9: "one corner with three seams").
 d. "All of that as work": a jerk or a real drive.
 e. A loose voxel pays 300 J, but the one left over costs 190 to 1,700 J: for part of the table the loose voxel is the CHEAPER place, so "no ground" is too short.
 f. Section 5, "wherever two that trade count a clear minus the one left over costs something": on one piece only, and square 0.5 has -0.85 with 0.066 pairs. By likeness beyond.
 g. The grid of nine shares can step over a closer place.
 h. "Its sign is kept also while voxels come in": hangs on the new corner coming in at rest AGAINST ITS NEIGHBORS. If it comes in at rest against the room, it's half of each.
 i. "More kinds should bear more / make it heavier": not run, the author says so.
 j. "locked voxels share it and it costs nothing": how far does the lock reach? A lock that is itself a string is the same story again.
 k. three swaps healing: only "can", needs the wrong one to be next to the swap.
Sun Dec 27 09:00:47 UTC 2026

## 1. After opening the draft: first notes
- P2 holds an unfilled placeholder, "YOURRUN". The run for it (auth/my_grow.py on ports4) is still going (not mine, not touched).
- arith.py: Clemm/Fisher 0.3125, 0.1604, 0.1008 right. 300 J right (ball of width d). 1e-32 s and 80,000 right with D = 2 pairs (9.8e-33 s, 83,800). 24,000 eV does NOT follow from the same D (46,000), it needs D = 0.55 pair. 10^96.8 to 10^97.75 right.
- Stored outputs against the note's tables: all agree. Verdicts Q2447-Q2453 against co_table.py rules: agree.
- Quotes: P9 "It has no definite sign there either" is not in the note (line 80: "Then an electron alone has no definite sign there either"). P12's quoted words are not in the note at all.

## 2. Against our own files
- P2 "Within each half the next level does stay away, 0.30 to 0.38 of T0": WRONG for the lost half. refute/way.out, D=-1 half: 0.50 .44 .35 .23 .08 .023 of T0, 1.2 T0^2 at full strength; refute/WORK.md Results 5 says so in words. mine/grow5_2.txt, lost half, T0 .01: 0.176 of T0 at the end.
- P2 "comes out right to 0.997 and better": 0.997 is the mean full turn <F0> on the four-port net (T0 .02), i.e. share 0.9985. On five corners the lost half has 0.109 wrong at T0 .05 and 0.035 at T0 .01 (grow5_2.txt).
- P5 "forced by counting alone": the bound -(1-2/n) is on the state WITH the one left over. The author's column is read in the all-right vacuum (table_ground.txt: -0.883 there, -0.004 with one over). So counting doesn't force his statement. K5 cos T .08: vacuum trade -.75, cost .026 (strings/WORK).
- P5 "Four readers' numbers agree with yours": only the strings reader ran all ends at half a pair (0.376). Others: at most 4 ends (0.09 there) or T = 0.
- P6 "straight line: 4e-9 pair, 4e13 eV": that is for the author's way in, good half only (wayin/WORK.md sec. 8). For P4's clean way the same file has 6e-21 pair = 66 eV, LESS than the author's 24,000. So summary line 6 is wrong for the way the draft recommends.
- P6 "1e-14 electron volts (5e-10 K)": 7.57e-33 J = 4.7e-14 eV = 5.5e-10 K. The two don't match by a factor 4 to 5.
- P4 "next one stays about T0 above it": weak ties only. wayin/WORK.md sec. 5: at T0 .2 on five corners the least distance is 0.0033 at the end.
- P9 one electron alone: strings reader's own doubt (a fixed end had to be put in as partner) left out.

## 3. Sums of my own
- swap.py, the AUTHOR'S program: on 'four' (3 seams a corner) the swap leaves the even rule; on 'ports4' (4 seams) it commutes with his H at share .5, T 0 and .25, both laws, to 1.6e-14. So P2's proved part holds in his program.
- kelvin4.py: one wrong seam 0.291, 0.366, 0.384 of a pair at 96, 324, 768 corners (step of 1.113), so still growing a little; 0.065, 0.041, 0.041 for the other.
- quotes.py: every quotation looked up. Clipped so that the sense shifts: P10 ("gives off nothing as heat" -> "gives off nothing"; "closes, on paper and for the corners" -> "closes"). P2 cuts "On four corners tied to the voxels". Not in the note: P9, P12, "one corner in 10^98 of the wrong sort".
- Slip: the first command that started kelvin4/halves waited 100 s in the foreground; nothing lost.
- My first idea that a straight-line start on the author's own piece errs only as (1/t)^4 (from Q2453's 16-fold steps) was wrong: two lit new seams couple at second order there, too, as in wayin's sum. Dropped.
- FOUND: co_twist.py `lowest` starts both searches from the same noise (seed 2440). If the lowest level is exactly twofold, the second search has nought of the partner in it and steps over it. The run auth/my_grow.py shows just that: ports4, share 0, "next ones +0.125383" where P2 says 0. My halves.py (each half of the swap by itself) decides. fresh.py: the author's own four corners with other noise.
- halves.py stopped by me (pids 10923, 10932, my own): skeptic_one runs the same sum; its swap_levels.out has both halves at -2.81233032 at share 0. I take that number from there. Next: fresh.py, then end.py (share 1 only).
- hand/t3_tie_cos.out: at a tie of .2 pair the lost half has <F> -0.844, i.e. 92 in 100 right, not 99.7. "0.997" is for a tie of 0.02 only.
- With ties of a quarter pair (his 10^-32 s): smooth start 1.7e-35 s an e-fold, 5e-35 s for the best whole way; strengths in a straight line about 2e-12 s (wayin's coefficient 1.61, five corners, at most 2 ends: order of size only).
- fresh.py: on his four corners other noise gives the same next levels (0.06178, 0.04194, 0.18175, 0.16324). His Q2452 numbers stand.
- end.py (his program, ports4, tie .25 cos, full strength): lost half -5.054487, right share 0.9463 at each corner. skeptic_one has the same and the good half at -5.799245, right 0.9973, and the next level in the lost half at +0.0355 = 0.14 of the tie. So the lost half lies 0.745 pair, 1,320 J, higher in his own program. I stopped end.py before its second half (my own pids 11387, 11677), as skeptic_one has it.
## 4. My guess against the outcome
a yes (46,000 against 24,000). b yes, already in the draft (P6). c yes. e yes, only as a remark. f yes. g not found: the values are smooth, no closer place seen, not searched finely. h yes, and the draft leaves it out although answer_sealed.md has it. Not guessed: the misplaced 4e13 eV, the wrong "within each half", the search that starts from the same noise.
