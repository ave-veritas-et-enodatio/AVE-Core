# Derivation 4, run part — does a turning sphere or the ring vibration hold with every sphere free? — RESULT: by the frozen rule LOCK CANDIDATE STANDS, but a finer read-out shows the cases that passed are slowly tipping over; the ring vibration is lost at every amplitude run

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** standalone time-stepped calculation on at most 512 spheres, hypothesis level.
A single script with numpy. Not the engine: no engine code was imported, called or changed. No
KB or manuscript edit, no claim minted, no matrix row, no status changed.

Prereg-file: research/2026-12-21_derivation-04-turning-lock-run_prereg.md
Prereg-commit: 9fa47ea351b2110ab78ee42c9f619808e313b63b

**What this is.** The result of the one run that the paper part of derivation 4 left open.
The model, the cases, the validation and the pass tests were committed before anything was
run (commit `9fa47ea`). Nothing in the frozen part was changed afterwards. Everything that
was run or read out beyond the frozen list is named in §1 and marked "added".

**Grant's GO.** *Grant* (2026-12-21) chose "Run it once, off the engine". This note reports
that one run. It is not a GO for the engine, for a second run with changed assumptions, for
edits to existing files, a pull request or a merge.

**Standing.** The provisional medium *Grant* chose, with its three open debts; derivations 1
to 3 did not pass on it.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch. Everything computed here is mine and has not been checked by anyone else.

---

## 0. One screen

1. **By the letter of the frozen rule the outcome is LOCK CANDIDATE STANDS. I do not think
   the label is earned.** With the slide-only spring, a sphere started at 3 and at 6
   $k_t d^2$ completed 300 whole turns, kept its energy to within 3 parts in ten
   thousand between turn 100 and turn 300, and stayed within 0.0006 rad of its axis. Tests
   T1, T2 and T3 hold for both.
2. **Why it is not earned.** Printed more finely, the angle between the sphere and its
   turning axis grows by a steady factor in every turning case, including those two: by
   $e$ every 11 turns at the lower energy and every 44 turns at the higher. The run started
   the sphere exactly on its axis, so the growth began from rounding error
   ($10^{-15}$ rad), and the 300 turns ended before it could be seen. The fitted line
   reaches 0.1 rad near turn 360 at the lower energy and near turn 1,300 at the higher.
   Those two figures are extrapolations; they were not run.
3. **What does stand: a fast-turning sphere does not leak.** With every sphere free, after
   a start-up loss of 0.3 to 1.4 per cent, the two cases lost less than $10^{-5}$ of their
   energy over their last 100 turns. The swinging control lost 99.97 per cent in 100
   periods. A sphere turning at between one and two times the top of the band did leak, at
   about 0.1 per cent per turn.
4. **Full spring: the sphere tips over at every energy run**, after 59, 124 and 278 turns
   at 3, 5 and 10 $k_t d^2$. The growth is the same at half the step, the same in the
   smaller block, and is already present with the neighbours held. It is a property of one
   sphere and its three contacts.
5. **The ring vibration fails at every frozen amplitude, and my expectation X5 was wrong.**
   Even at 0.1 rad, between 87 and 99.9 per cent of its energy has gone after 200 periods.
   The script does hold it at 0.001 rad (added check), so the loss comes from the
   marked-point contact and not from an error. The exact confined vibration of the paper
   part belongs to the rolling reading only.
6. **Where derivation 4 stands after the run (mine).** On this medium, with either
   marked-point reading, the run found nothing that is at once confined, free of leaks,
   turning and stable. The best it found is a family of long-lived turning states whose
   life grows with the energy, with a free rate and pinned to its site.
7. **One validation missed its own mark.** V2 asked for total energy steady to $10^{-5}$;
   the run gave $1.9\times10^{-5}$ ($4.7\times10^{-6}$ at half the step). I kept the frozen
   step. The margins of the pass tests are a thousand times larger, and the repeats at half
   the step agree (§6).

## 1. What was run, and what was added

Run exactly as written in the frozen note: validations V1 and V2; ten turning cases (T); the swinging control
(S); sixteen ring cases (R); the repeats at half the step and in the block of 216 spheres.
The largest block is 512 spheres.

Added, none of it frozen in advance, each a check on the numerics or a finer print of a
frozen read-out, with no assumption changed:

- **A1.** V2 repeated at half the step, after V2 missed its mark.
- **A2.** A static check, with no time stepping, that the script's torque is minus the
  gradient of its energy, and that the ring starting state is the vibration of the paper
  part (torque equal to $-\omega^2$ times the turn on the ring spheres, zero on every
  sphere outside).
- **A3.** The ring at 0.001 rad, both frequencies, both readings, after the ring results at
  0.1 rad contradicted my expectation. Purpose: to tell a script error from a real loss.
- **A4.** Six turning cases run again unchanged, only to print the tip angle every ten turns
  and with a formula that resolves small angles (the first print could not resolve below
  $1.5\times10^{-8}$ rad). All six reproduce the first batch exactly, figure for figure.
- **A5.** The frozen repeats were to be made for the turning case that "does best" in each
  reading. For the slide-only spring that wording fits either case that passed, so both
  were repeated.

Two changes were made to the script after the first batch, both to what it prints and not to
what it computes; the difference is printed in the appendix. The frozen wording "repeated
with the step halved and with a block of $3^3$ cells" was read as two separate repeats.

One slip in the freeze: the slide-only case at 0.5 $k_t d^2$ starts below that reading's
barrier (0.75), so it could never complete a turn. It was run as frozen and it did not.

## 2. Validation

| Check | Asked | Found | |
|---|---|---|---|
| V1, one sphere, others held, full spring, energy 2.0 | mean rate 1.456791 to a relative $10^{-4}$ | 1.456811, relative difference $1.4\times10^{-5}$ | holds |
| V2, all free, wall off, energy 3.0, 50 turns | total energy steady to a relative $10^{-5}$ | $1.9\times10^{-5}$ | **misses, by a factor of 1.9** |
| A1, V2 at half the step | | $4.7\times10^{-6}$ | a quarter of the error, as a second-order method should give |
| A2, torque against energy gradient | | differences below $5\times10^{-9}$ | |

In every case below, at the frozen step, the total energy, counting what the wall removed,
is steady to between $6\times10^{-6}$ and $2.5\times10^{-5}$; at half the step the error is
about four times smaller.

## 3. The turning sphere

Units $d = k_t = I = 1$. Top of the band of travelling waves: 1.069. "Energy held" is the
sphere's kinetic energy plus the energy of its three contacts, read at the end of a turn.

**Full spring** (barrier 1.5).

| Start | Whole turns | How it ended | Mean rate | Removed by the wall | Largest tip |
|---|---|---|---|---|---|
| 1.7 | 0 | reversed at time 3.8 | | 0 | 0 |
| 2 | 1 | reversed at time 6.8; held 1.546 after turn 1 | 1.30 | 0 | 0 |
| 3 | 59 | tipped over, then reversed at time 189 | 2.03 | 0.031 | 2.90 rad |
| 5 | 124 | tipped over, then reversed at time 277 | 2.89 | 0.012 | 2.81 rad |
| 10 | 278 | tipped over, then reversed at time 415 | 4.29 | 0.006 | 2.96 rad |

**Slide-only spring** (barrier 0.75).

| Start | Whole turns | Energy held at turn 100, at turn 300 | Ratio | Mean rate | Removed by the wall at turn 100, at turn 300 | Largest tip |
|---|---|---|---|---|---|---|
| 0.5 | 0 (below the barrier; reversed at time 5.2) | | | | 0 | 0 |
| 0.8 | 0 (reversed at time 4.4) | | | | 0 | 0 |
| 1.5 | 300 | 1.2286, 1.0643 | 0.866 | 1.53 falling to 1.37 | 0.165, 0.396 | 1.81 rad (tipped between turns 100 and 120, then went on turning) |
| 3 | 300 | 2.95817, 2.95889 | 1.00024 | 2.348 | 0.02055, 0.02069 | 0.0006 rad |
| 6 | 300 | 5.98241, 5.98232 | 0.99999 | 3.402 | 0.00870, 0.00882 | $5\times10^{-12}$ rad |

**The leak, read from what the wall removed.** The wall can lag, because waves take time to
reach it, so these are rates over the stated turns and not limits for all time.

| Case | Mean rate, in tops of the band | Lost per turn, as a share of the energy held |
|---|---|---|
| slide-only 1.5 | 1.3 to 1.4 | $1\times10^{-3}$ (turns 100 to 300) |
| full 3 | 1.90 | $1.5\times10^{-4}$ (turns 20 to 50) |
| slide-only 3 | 2.20 | $5\times10^{-8}$ (turns 200 to 300) |
| full 5 | 2.70 | $4\times10^{-6}$ (turns 50 to 100) |
| slide-only 6 | 3.18 | $1.2\times10^{-8}$ (turns 200 to 300) |
| full 10 | 4.02 | $1.3\times10^{-7}$ (turns 150 to 250) |

Within each reading the loss falls steeply as the rate rises: by four orders of magnitude
between 1.3 and 2.2 tops of the band for the slide-only spring, and by three orders between
1.9 and 4.0 for the full spring. The two readings do not lie on one curve, and the earlier
windows may still contain start-up loss. The paper part showed only that the first-order
leak stops above the top of the band. *Mine, a reading and not a result:* a turning sphere
can shed energy as two waves whose frequencies add up to its rate, which is possible only
below twice the top of the band, and that would explain why the loss is largest there. The
condition is the standard one for three waves to exchange energy (*Standard*, from memory,
not retrieved today). The run does not test it.

## 4. The tip (the frozen read-out, printed every ten turns: A4)

The angle between the direction fixed in the sphere that starts along the turning axis and
that axis. In every case it grows by a steady factor per turn, from about $10^{-15}$ rad. A
straight line through its logarithm against the turn number gives:

| Reading | Start | Block, step | Mean rate $\Omega$ | Turns for the tip to grow by $e$ | Growth per unit time | Tip at the last print | Line reaches 0.1 rad at turn |
|---|---|---|---|---|---|---|---|
| full | 3 | 512, 0.01 | 2.028 | 1.7 | 0.190 | reversed after turn 59 | 55 |
| full | 5 | 512, 0.01 | 2.887 | 3.5 | 0.131 | reversed after turn 124 | 116 |
| full | 10 | 512, 0.01 | 4.293 | 7.9 | 0.0869 | reversed after turn 278 | 257 |
| full | 10 | 512, 0.005 | 4.293 | 7.9 | 0.0867 | reversed after turn 276 | 255 |
| full | 10 | 216, 0.01 | 4.293 | 7.9 | 0.0868 | reversed after turn 280 | 259 |
| slide-only | 1.5 | 512, 0.01 | 1.461 | 3.3 | 0.0709 | tipped by turn 120 | 111 |
| slide-only | 3 | 512, 0.01 | 2.348 | 11.0 | 0.0341 | $5.7\times10^{-4}$ at turn 300 | 357 (not run) |
| slide-only | 3 | 512, 0.005 | 2.348 | 10.9 | 0.0342 | $9.1\times10^{-4}$ at turn 300 | 351 (not run) |
| slide-only | 3 | 216, 0.01 | 2.348 | 14.8 | 0.0252 | $2.7\times10^{-6}$ at turn 300 | 456 (not run) |
| slide-only | 6 | 512, 0.01 | 3.402 | 43.5 | 0.0124 | $5.0\times10^{-12}$ at turn 300 | 1,330 (not run) |
| slide-only | 6 | 512, 0.005 | 3.402 | 44.4 | 0.0122 | $2.5\times10^{-12}$ at turn 300 | 1,383 (not run) |
| slide-only | 6 | 216, 0.01 | 3.402 | 57.5 | 0.0094 | $4.4\times10^{-13}$ at turn 300 | 1,804 (not run) |

What the table shows:

- **It is not the time step.** Halving the step leaves the growth unchanged in all three
  cases where it was done.
- **Full spring: a property of one sphere.** The growth is the same in both blocks, and the
  validation run V1, with every other sphere held, already shows a tip of
  $7.6\times10^{-7}$ rad after 20 turns. The growth per unit time, multiplied by the rate,
  is 0.386, 0.379 and 0.373 at the three energies. That is close to $3/8$, the size of the
  stiffness against tipping that the paper part found for this reading, which is negative
  over half of each turn (paper-part result §4). I have not derived the growth rate; the
  agreement is noted, not claimed.
- **Slide-only spring: it involves the neighbours.** The growth is slower in the smaller
  block, where the absorbing wall starts nearer the sphere (2.6 $d$ against 3.5 $d$). The
  wall slows the growth, so the wall is not its cause. Multiplied by the square of the rate
  the growth is 0.15, 0.19 and 0.14 in the larger block: it falls roughly as one over the
  square of the rate, faster than for the full spring.
- **No rate in the range run makes it stop.** Turning faster makes the state live longer,
  not for ever. A sphere disturbed by $10^{-3}$ rad instead of $10^{-15}$ would, by the
  same lines, reach 0.1 rad in about 50 turns at 3 $k_t d^2$ and about 200 turns at 6
  (extrapolated, not run).
- **What happens after the tip was seen only once.** The slide-only case at 1.5 tipped to
  about 1.6 rad and went on turning about the starting axis, leaking slowly. The full-spring
  cases reversed, and the frozen rule stops a case there. What becomes of the two slide-only
  cases that passed, after they tip, was not run.

## 5. The swinging control and the ring

**Swinging control (S).** Starting energy 0.75. Mean energy held over periods 1, 2, 5, 10,
20, 50 and 100: 0.542, 0.327, 0.134, 0.0151, 0.0095, 0.0031, 0.00022. After 100 periods it
holds 0.0003 of its starting energy. It leaks, as the paper part said it must.

**Ring (R).** "Held" is the kinetic energy of the ten ring spheres plus the energy of their
twenty contacts, averaged over one period of the small-turn vibration, as a share of the
starting energy.

| $\omega^2$ | Reading | Amplitude, rad | Starting energy | Held over period 10 | Period 50 | Period 200 | Q1 ratio (period 200 to period 50) | Largest turn of a ring sphere off its axis, rad | Largest turn of an outside sphere, rad |
|---|---|---|---|---|---|---|---|---|---|
| 1/4 | slide-only | 0.1 | 0.0125 | 0.597 | 0.113 | 0.0011 | 0.010 | 0.16 | 0.14 |
| 1/4 | slide-only | 0.5 | 0.2939 | 0.0329 | 0.0014 | 0.00062 | 0.445 | 2.93 | 3.02 |
| 1/4 | slide-only | 1.0 | 0.9775 | 0.0742 | 0.00051 | 0.000052 | 0.101 | 3.08 | 3.14 |
| 1/4 | slide-only | 2.0 | 1.9109 | 0.0364 | 0.000072 | 0.000012 | 0.172 | 2.65 | 3.14 |
| 1/4 | full | 0.1 | 0.0125 | 0.786 | 0.278 | 0.0465 | 0.167 | 0.10 | 0.08 |
| 1/4 | full | 0.5 | 0.3360 | 0.283 | 0.0479 | 0.0020 | 0.042 | 0.36 | 0.29 |
| 1/4 | full | 1.0 | 1.5719 | 0.403 | 0.0325 | 0.0013 | 0.041 | 0.59 | 0.51 |
| 1/4 | full | 2.0 | 7.5513 | 0.180 | 0.0070 | 0.00037 | 0.052 | 2.69 | 1.41 |
| 1/2 | slide-only | 0.1 | 0.0248 | 0.870 | 0.284 | 0.0049 | 0.017 | 0.21 | 0.19 |
| 1/2 | slide-only | 0.5 | 0.5604 | 0.0824 | 0.00091 | 0.00017 | 0.186 | 2.26 | 2.98 |
| 1/2 | slide-only | 1.0 | 1.7259 | 0.0945 | 0.0020 | 0.000064 | 0.031 | 2.59 | 3.14 |
| 1/2 | slide-only | 2.0 | 2.4892 | 0.0947 | 0.00096 | 0.000005 | 0.005 | 2.83 | 3.14 |
| 1/2 | full | 0.1 | 0.0248 | 0.940 | 0.478 | 0.128 | 0.269 | 0.10 | 0.09 |
| 1/2 | full | 0.5 | 0.6026 | 0.707 | 0.402 | 0.0219 | 0.054 | 0.43 | 0.31 |
| 1/2 | full | 1.0 | 2.3202 | 0.539 | 0.250 | 0.0309 | 0.123 | 0.61 | 0.70 |
| 1/2 | full | 2.0 | 8.1296 | 0.279 | 0.0093 | 0.00089 | 0.095 | 2.28 | 1.71 |

A turn is measured as the angle of the rotation away from the starting orientation, so it
cannot exceed 3.14 rad (half a turn).

- **Every case fails.** At 0.1 rad the loss starts slowly and speeds up: at
  $\omega^2 = \tfrac12$, slide-only, the share held is 0.997, 0.983, 0.870, 0.535 over
  periods 2, 5, 10 and 21. At 0.5 rad and above the slide-only cases have lost three quarters
  or more of their energy within five periods; the full-spring cases take longer, up to
  about a hundred periods at $\omega^2 = \tfrac12$.
- **The script holds the vibration at 0.001 rad (A3).** Over 200 periods the share held is
  0.9997 at $\omega^2 = \tfrac14$ and 0.99998 at $\omega^2 = \tfrac12$, in both readings.
  The starting state checks against the paper part: at $10^{-4}$ rad the torque on the ring
  spheres equals $-\omega^2$ times the turn to 5 parts in $10^5$, the torque on every outside
  sphere is zero to rounding at every amplitude, and the energy is $5I\omega^2A^2$ (A2).
- **What goes wrong, as far as the run shows.** The spheres drift. The largest turn of a
  ring sphere away from its outward axis, and of a sphere outside the ring, both grow
  steadily, and they scale as the square of the amplitude: at period 5 they are
  $8\times10^{-2}$ rad at an amplitude of 0.1 rad and $7\times10^{-6}$ rad at 0.001 rad, ten
  thousand times apart for a hundred times in amplitude. At 0.1 rad the drift has reached
  the size of the vibration itself by period 10, which is when the energy starts to go.
  *Mine, a reading:* with marked points the contact gives each ring sphere a small steady
  torque of second order, and the medium has turning motions that cost no energy, so nothing
  resists it. At 0.001 rad the drift is still growing at period 200, so I expect the
  vibration to be lost there too, about a hundred times later. That was not run.
- **So the exact confined vibration is a property of the rolling reading alone.** There the
  equations are exactly linear and the vibration is exact at any amplitude, with any
  amplitude allowed. With marked points it is not kept at any amplitude run.

## 6. The repeats (numerics)

| Case | Frozen settings | Half the step | Block of 216 |
|---|---|---|---|
| slide-only 6: turns; energy ratio turn 300 to turn 100; removed by the wall | 300; 0.99999; 0.00882 | 300; 0.99999; 0.00882 | 300; 1.00024; 0.00883 |
| slide-only 3 (A5): the same three | 300; 1.00024; 0.02069 | 300; 1.00024; 0.02069 | 300; 0.99943; 0.02070 |
| full 10: turns before it reversed | 278 | 276 | 280 |
| ring, 0.5 rad, $\omega^2 = \tfrac14$, slide-only: mean energy over periods 1, 2, 5, 10 | 0.28138, 0.18692, 0.05145, 0.00967 | 0.28139, 0.18695, 0.05146, 0.00967 | 0.28146, 0.18796, 0.05426, 0.01014 |
| the same ring case: Q1 ratio | 0.445 | 0.444 | 0.041 |

The verdicts do not change with the step or the block. The ring's Q1 ratio differs in the
smaller block because by period 50 only about one part in a thousand of the energy is left,
and that remnant depends on the block.

## 7. The frozen tests, one by one

- Frozen (T1): "T1 keeps turning: the sphere completes 300 whole turns without its rate about the starting axis changing sign" **Holds** for slide-only 1.5, 3 and 6. **Fails** for slide-only 0.5 and 0.8 and for every full-spring case.
- Frozen (T2): "T2 holds its energy: the energy held in the sphere and its three contacts at the end of turn 300 is at least 0.98 of its value at the end of turn 100" **Holds** for slide-only 3 (1.00024) and 6 (0.99999). **Fails** for slide-only 1.5 (0.866). Not reached by the others.
- Frozen (T3): "T3 does not tip: the direction fixed in the sphere that starts along the turning axis stays within 0.1 rad of that axis for all 300 turns" **Holds** for slide-only 3 (0.0006 rad) and 6 ($5\times10^{-12}$ rad). **Fails** for slide-only 1.5 (1.81 rad) and for full 3, 5 and 10 (2.8 to 3.0 rad). §4 shows why a pass here is weaker than it reads.
- Frozen (T4): "T4 control leaks: the swinging sphere of case S holds less than half its starting energy after 100 periods" **Holds**: 0.0003 of its starting energy.
- Frozen (Q1): "Q1 ring holds: the energy held in the ten ring spheres and their twenty contacts, averaged over period 200, is at least 0.985 of its average over period 50" **Fails** in all sixteen cases; the ratios run from 0.005 to 0.44.
- Frozen (overall): "LOCK CANDIDATE STANDS if T1, T2 and T3 hold for at least one starting energy in at least one reading; NO LOCK if for every starting energy the sphere stops turning before turn 300 or fails T2 by holding less than 0.8; otherwise LEAKS SLOWLY, with the rate recorded" **LOCK CANDIDATE STANDS, by the letter**: T1, T2 and T3 hold for the slide-only spring at 3 and at 6.

**Why I do not think the label is earned (mine).** T3 asked whether the sphere stays within
0.1 rad of its axis for 300 turns, starting exactly on the axis. I froze that test without
foreseeing that a perfect start would hide a slow growth. The read-out that T3 itself names,
printed more finely, shows the growth in both passing cases, at a rate that does not depend
on the step. The frozen label is recorded because the rule was frozen. The finding I would
stand behind is the one in §0 item 6.

## 8. What was expected, against what was found

| | Expected (frozen) | Found |
|---|---|---|
| X1 | start-up loss of a few to a few tens of per cent | **Partly right.** 23 per cent in the first turn at full 2, and the cases at 1.7, 2 and 0.8 stopped. At the higher energies the loss was 0.1 to 2.4 per cent, less than I expected |
| X2 | full spring tips at the lower energies; unknown at 5 and 10 | **Right, and it tips at 5 and 10 as well** |
| X3 | slide-only: no tipping; stops at 0.5 and 0.8; T1 to T3 hold at 3 and 6 (low confidence) | **Wrong on tipping**: it tips at 1.5 and is on its way at 3 and 6. Right that 0.5 and 0.8 stop. Right by the letter on T1 to T3 |
| X4 | the control loses more than half well within 100 periods | **Right** (by period 2) |
| X5 | ring holds at 0.1 rad; leaks at 1 and 2; unknown at 0.5 | **Wrong at 0.1 rad.** It is lost at every amplitude run |
| X6 | LOCK CANDIDATE STANDS on slide-only at the higher energies; LEAKS SLOWLY would not surprise | **Right by the letter.** What happened is neither of the two: it does not leak, it tips |

## 9. What this says (mine)

1. **The no-leak half of a lock is real in this medium.** A single sphere turning faster
   than about twice the top of the band keeps its energy with every sphere free, to the
   accuracy of the run. That is more than the paper part could show.
2. **The other half is missing: nothing holds the axis.** In the frozen model the only
   things that act on the axis of a turning sphere are its three contact springs and its own
   spin. The run integrates both in full, and together they do not hold it, in either
   reading, at any energy run.
3. **Three of the paper part's limits remain and one is sharper.** The rate is free above
   its threshold, so there is no single energy (test K5 of the paper part). The sphere is
   pinned to its site. Any length-to-energy conversion still needs a law the model does not
   have. And the ring vibration, the one exact confined motion found, now belongs to the
   rolling reading only, where it rocks, does not turn and has a free amplitude.
4. **For derivation 5.** Nothing found so far can be set moving: the turning sphere is
   pinned because the centres are held, and the ring vibration sits on a flat branch, which
   cannot travel. Inertia and contraction have no object to act on in this medium as it
   stands.
5. **What would have to be true for a lock here.** Something must hold a turning sphere's
   axis for every turn, not for most of them, and something must pick one rate out of the
   continuum. I name no mechanism for either; none is in the model, and none was tested.

## 10. Limits

- One run. One sphere, one axis (the normal to its contact plane), one ring. Started exactly
  on axis and at rest elsewhere.
- 300 turns and 200 periods. A run can show a leak or bound one over its length; it cannot
  show that an exact solution exists. The electron's measured life asks for no leak at all.
- 512 spheres with periodic walls and an absorbing layer, which is a numerical device. The
  slide-only tip growth depends on where that layer starts, so its value in an unbounded
  medium is not known; the comparison of the two blocks says only that it is not smaller.
- Centres held, marked-point springs, no added law: the frozen model. The rolling reading
  was not run, because it is exactly linear and the paper part covers it.
- The growth laws in §4 rest on three rates in each reading. The turn numbers marked "not
  run" are straight-line extrapolations.
- V2 missed its mark by a factor of 1.9 (§2).
- Everything here is mine and has not been checked by anyone else.

## 11. Sources

- The frozen note of this run and the paper part:
  `research/2026-12-21_derivation-04-turning-lock-run_prereg.md`,
  `research/2026-12-21_derivation-04-turning-lock_result.md` (flat branches, the ring
  vibration, the pendulum forms, the stiffness against tipping, the sources retrieved for
  confined vibrations in lattices and for the electron's measured life).
- *Standard*, from memory, not retrieved today: three waves exchange energy only when their
  frequencies add up; a motion whose stiffness changes sign during each cycle can grow
  without limit (parametric instability; Landau and Lifshitz, *Mechanics*, §27).
- No corpus line is quoted in this note.


## Appendix. The scripts, exactly as run

Python 3 with numpy. `d4r.py` imports the net of `d1.py`, which is in the appendix of
`research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`, and nothing else.
No engine code. Copies of the scripts and of every output file are kept with the project's
working files.

**`d4r.py`** — the run script, as it stood for the ring cases at $\omega^2 = \tfrac12$, the
added checks and the repeats.

```python
"""Derivation 4, run part: standalone time-stepped calculation of the gear medium with marked-point springs (not the engine).
Rigid spheres on srs with centres held; orientation R_i, angular velocity w_i; velocity Verlet with the exact rotation for the
orientation step. Model, wall, cases and pass tests are those of research/2026-12-21_derivation-04-turning-lock-run_prereg.md.
Units d = k_t = I = 1. Imports only the net geometry of derivation 1 (d1.py).
usage: python3 d4r.py <case> [key=value ...]   prints one JSON line per case."""
import numpy as np, itertools, sys, json, time
from math import sqrt, pi, cos, sin
from d1 import net, bonds

def skew(v): return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0.0]])
def rot(m, al):
    m = np.array(m, float)/np.linalg.norm(m); K = skew(m); return np.eye(3) + sin(al)*K + (1 - cos(al))*(K @ K)

class Block:
    def __init__(self, L):
        A8, B8 = net('srs8'); bl = bonds(A8, B8); self.L = L; self.side = L*A8[0, 0]
        con = [(a, b, v) for (a, b, v) in bl if a < b]; assert len(con) == 12
        cells = list(itertools.product(range(L), repeat=3)); idx = {(s, c): n for n, (s, c) in enumerate((s, c) for c in cells for s in range(8))}
        self.NS = len(idx); Ainv = np.linalg.inv(A8); ci, cj, nv = [], [], []
        self.pos = np.array([B8[s] + np.array(c) @ A8 for c in cells for s in range(8)])
        for c in cells:
            for (a, b, v) in con:
                off = np.rint((v - (B8[b] - B8[a])) @ Ainv).astype(int)
                ci.append(idx[(a, c)]); cj.append(idx[(b, tuple((np.array(c) + off) % L))]); nv.append(v)
        self.ci, self.cj, self.nv = np.array(ci), np.array(cj), np.array(nv); self.NC = len(ci)
        slots = [[] for _ in range(self.NS)]
        for c in range(self.NC): slots[self.ci[c]].append(c); slots[self.cj[c]].append(self.NC + c)
        assert all(len(s) == 3 for s in slots); self.idx3 = np.array(slots)
        self.nbr = [[] for _ in range(self.NS)]                       # (neighbour, unit vector pointing to it, contact number)
        for c in range(self.NC):
            self.nbr[self.ci[c]].append((self.cj[c], self.nv[c], c)); self.nbr[self.cj[c]].append((self.ci[c], -self.nv[c], c))
    def dist_from(self, x0):
        dvec = self.pos - x0; dvec -= self.side*np.rint(dvec/self.side); return np.linalg.norm(dvec, axis=1)
    def torques(self, R, full):
        ai = np.einsum('cab,cb->ca', R[self.ci], self.nv); aj = np.einsum('cab,cb->ca', R[self.cj], self.nv)
        s = self.nv - 0.5*(ai + aj)
        if not full: s = s - self.nv*np.sum(self.nv*s, axis=1)[:, None]
        T = np.concatenate([0.5*np.cross(ai, s), 0.5*np.cross(aj, s)])
        return T[self.idx3].sum(axis=1), 0.5*np.sum(s*s, axis=1)
    def ring_through(self, start=0):
        found = []
        def walk(path, disp):
            if found: return
            i = path[-1]
            for (j, n, c) in self.nbr[i]:
                if found: return
                if len(path) == 10:
                    if j == path[0] and np.linalg.norm(disp + n) < 1e-9: found.append(list(path))
                    continue
                if j in path: continue
                walk(path + [j], disp + n)
        walk([start], np.zeros(3)); r = found[0]
        out = []; pts = [self.pos[r[0]].copy()]
        for t, i in enumerate(r):
            o = [n for (j, n, c) in self.nbr[i] if j not in (r[t - 1], r[(t + 1) % 10])]; assert len(o) == 1; out.append(o[0])
            if t < 9: pts.append(pts[-1] + [n for (j, n, c) in self.nbr[i] if j == r[t + 1]][0])
        M = np.zeros((10, 10))
        for a, i in enumerate(r):
            Dii = sum(0.25*(np.eye(3) - np.outer(n, n)) for (j, n, c) in self.nbr[i])
            for b, j in enumerate(r):
                if a == b: M[a, b] = out[a] @ Dii @ out[b]
                else:
                    for (jj, n, c) in self.nbr[i]:
                        if jj == j: M[a, b] = out[a] @ (0.25*(np.eye(3) - np.outer(n, n))) @ out[b]
        w, V = np.linalg.eigh(M); pat = {}
        for target in (0.25, 0.5):
            q = [q for q in range(10) if abs(w[q] - target) < 1e-9]; assert len(q) == 1; v = V[:, q[0]]; pat[target] = np.sign(v)*1.0; assert np.allclose(np.abs(v), np.abs(v[0]))
        return r, np.array(out), pat, np.mean(pts, axis=0)

def expm_rot(v):
    th = np.linalg.norm(v, axis=1); k = v/np.where(th < 1e-12, 1.0, th)[:, None]; c = np.cos(th); s = np.sin(th)
    E = np.zeros((len(v), 3, 3)); kk = k[:, :, None]*k[:, None, :]
    E += (1 - c)[:, None, None]*kk
    E[:, 0, 0] += c; E[:, 1, 1] += c; E[:, 2, 2] += c
    E[:, 0, 1] -= s*k[:, 2]; E[:, 0, 2] += s*k[:, 1]; E[:, 1, 0] += s*k[:, 2]; E[:, 1, 2] -= s*k[:, 0]; E[:, 2, 0] -= s*k[:, 1]; E[:, 2, 1] += s*k[:, 0]
    return E

def run(kind, full, param, L=4, dt=0.01, wall=True, hold_others=False, turns=300, tmax=4000.0, periods=None, which=0.25, period=None, every=None):
    B = Block(L); NS = B.NS; R = np.tile(np.eye(3), (NS, 1, 1)); w = np.zeros((NS, 3)); free = np.ones(NS, bool)
    rs, rf = (3.5, 5.5) if L == 4 else (2.6, 4.1)
    out = dict(kind=kind, full=bool(full), param=param, L=L, dt=dt, wall=bool(wall), spheres=NS)
    if kind in ('T', 'S'):
        i0 = 0; ns = [n for (j, n, c) in B.nbr[i0]]; m = np.cross(ns[0], ns[1]); m /= np.linalg.norm(m)
        w[i0] = sqrt(2*param)*m; obj_s = np.array([i0]); obj_c = np.array([c for (j, n, c) in B.nbr[i0]]); centre = B.pos[i0]
        if hold_others: free[:] = False; free[i0] = True
    else:
        r, axes, pat, centre = B.ring_through(0); sg = pat[which]
        for t, i in enumerate(r): R[i] = rot(axes[t], param*sg[t])
        obj_s = np.array(r); obj_c = np.array(sorted({c for i in r for (j, n, c) in B.nbr[i]})); assert len(obj_c) == 20
        outside = np.array(sorted(set(range(NS)) - set(r))); T0 = 2*pi/sqrt(which)
    dist = B.dist_from(centre); g = np.where(dist > rs, 0.5*np.clip((dist - rs)/(rf - rs), 0, 1)**2, 0.0) if wall else np.zeros(NS)
    fac = np.exp(-g*dt); near = dist <= 2.5; near_c = near[B.ci] & near[B.cj]
    out['undamped_spheres'] = int((g == 0).sum())
    tau, Vc = B.torques(R, full); absorbed = 0.0
    def e_obj(): return 0.5*np.sum(w[obj_s]**2) + Vc[obj_c].sum()
    def e_tot(): return 0.5*np.sum(w*w) + Vc.sum()
    E0 = e_obj(); Etot0 = e_tot(); out['E_start'] = E0
    t = 0.0; phi = 0.0; nturn = 0; tilt_max = 0.0; rec = []; etot_dev = 0.0; last_t = 0.0
    per_sum = 0.0; per_n = 0; per_idx = 0; per_mean = []; off_axis = 0.0; out_turn = 0.0; stopped = None; step = 0
    nper = periods if periods is not None else None; drift = []
    while True:
        if kind in ('T',): rate_before = w[i0] @ m
        w += 0.5*dt*tau; w *= free[:, None]
        R = np.matmul(expm_rot(dt*w), R)
        tau, Vc = B.torques(R, full)
        w += 0.5*dt*tau; w *= free[:, None]
        if wall:
            k0 = 0.5*np.sum(w*w); w *= fac[:, None]; absorbed += k0 - 0.5*np.sum(w*w)
        t += dt; step += 1
        if step % 20 == 0: etot_dev = max(etot_dev, abs(e_tot() + absorbed - Etot0))
        if kind == 'T':
            rate = w[i0] @ m; dphi = 0.5*dt*(rate_before + rate); phi_new = phi + dphi
            tilt_max = max(tilt_max, float(np.arccos(np.clip((R[i0] @ m) @ m, -1, 1))))
            if int(phi_new//(2*pi)) > nturn:
                nturn = int(phi_new//(2*pi)); tc = t - dt*(phi_new - 2*pi*nturn)/dphi
                if nturn in (1, 2, 3, 5, 10, 20, 50, 100, 150, 200, 250, 300) or hold_others or (every and nturn % every == 0):
                    bm = R[i0] @ m                                    # finer print of the same tip angle (arccos cannot resolve below 1.5e-8)
                    rec.append(dict(turn=nturn, t=round(tc, 4), E_obj=e_obj(), E_near=0.5*np.sum(w[near]**2) + Vc[near_c].sum(), absorbed=absorbed, tilt_max=tilt_max, rate_last=2*pi/(tc - last_t) if nturn > 1 else None,
                                    tilt_now=float(np.arctan2(np.linalg.norm(np.cross(bm, m)), bm @ m))))
                last_t = tc
            phi = phi_new
            if rate < 0 and stopped is None: stopped = dict(t=round(t, 3), turns_completed=nturn); break
            if nturn >= turns or t >= tmax: break
        else:
            per_sum += e_obj(); per_n += 1
            if kind == 'R' and step % 10 == 0:
                off_axis = max(off_axis, float(np.arccos(np.clip(np.einsum('ab,ab->a', np.einsum('tab,tb->ta', R[obj_s], axes), axes), -1, 1)).max()))
                if step % 50 == 0: out_turn = max(out_turn, float(np.arccos(np.clip((np.trace(R[outside], axis1=1, axis2=2) - 1)/2, -1, 1)).max()))
            Tper = T0 if kind == 'R' else period
            if t >= (per_idx + 1)*Tper:
                per_idx += 1; per_mean.append(per_sum/per_n); per_sum = 0.0; per_n = 0; drift.append((off_axis, out_turn))
                if per_idx >= nper: break
    out.update(t_end=round(t, 3), steps=step, absorbed=absorbed, etot_dev_rel=etot_dev/Etot0, orth_err=float(np.abs(np.einsum('nab,ncb->nac', R, R) - np.eye(3)).max()))
    if kind == 'T': out.update(turns=nturn, stopped=stopped, tilt_max=tilt_max, records=rec, mean_rate=2*pi*nturn/last_t if nturn else None)
    else:
        sel = [1, 2, 5, 10, 20, 50, 100, 150, 200]
        out.update(periods=per_idx, period_means={k: per_mean[k - 1] for k in sel if k <= per_idx}, E_end_inst=e_obj())
        if kind == 'R': out.update(off_axis_max=off_axis, outside_turn_max=out_turn, which=which, period_means_all=[float(f'{x:.6e}') for x in per_mean],
                                   drift_by_period={k: drift[k - 1] for k in sel if k <= per_idx})   # print only: every period's mean, and the two largest turns so far
    return out

if __name__ == '__main__':
    kind = sys.argv[1]; kw = {}
    for a in sys.argv[2:]:
        k, v = a.split('='); kw[k] = (v == 'True') if v in ('True', 'False') else (int(v) if v.lstrip('-').isdigit() else float(v))
    full = kw.pop('full'); param = kw.pop('param')
    if 'periods' in kw: kw['periods'] = int(kw['periods'])
    t0 = time.time(); o = run(kind, full, param, **kw); o['wall_seconds'] = round(time.time() - t0, 1)
    print(json.dumps(o))
```

**What changed in `d4r.py` after the first batch** (validations, turning cases and the
swinging control ran with the left-hand version; the ring cases at $\omega^2 = \tfrac14$ ran
with the first change only). Both changes add to what is printed and leave the calculation
alone; six turning cases run again with the later version reproduce the first batch exactly
(output below).

```diff
78c78
< def run(kind, full, param, L=4, dt=0.01, wall=True, hold_others=False, turns=300, tmax=4000.0, periods=None, which=0.25, period=None):
---
> def run(kind, full, param, L=4, dt=0.01, wall=True, hold_others=False, turns=300, tmax=4000.0, periods=None, which=0.25, period=None, every=None):
100c100
<     nper = periods if periods is not None else None
---
>     nper = periods if periods is not None else None; drift = []
116,117c116,119
<                 if nturn in (1, 2, 3, 5, 10, 20, 50, 100, 150, 200, 250, 300) or hold_others:
<                     rec.append(dict(turn=nturn, t=round(tc, 4), E_obj=e_obj(), E_near=0.5*np.sum(w[near]**2) + Vc[near_c].sum(), absorbed=absorbed, tilt_max=tilt_max, rate_last=2*pi/(tc - last_t) if nturn > 1 else None))
---
>                 if nturn in (1, 2, 3, 5, 10, 20, 50, 100, 150, 200, 250, 300) or hold_others or (every and nturn % every == 0):
>                     bm = R[i0] @ m                                    # finer print of the same tip angle (arccos cannot resolve below 1.5e-8)
>                     rec.append(dict(turn=nturn, t=round(tc, 4), E_obj=e_obj(), E_near=0.5*np.sum(w[near]**2) + Vc[near_c].sum(), absorbed=absorbed, tilt_max=tilt_max, rate_last=2*pi/(tc - last_t) if nturn > 1 else None,
>                                     tilt_now=float(np.arctan2(np.linalg.norm(np.cross(bm, m)), bm @ m))))
129c131
<                 per_idx += 1; per_mean.append(per_sum/per_n); per_sum = 0.0; per_n = 0
---
>                 per_idx += 1; per_mean.append(per_sum/per_n); per_sum = 0.0; per_n = 0; drift.append((off_axis, out_turn))
136c138,139
<         if kind == 'R': out.update(off_axis_max=off_axis, outside_turn_max=out_turn, which=which)
---
>         if kind == 'R': out.update(off_axis_max=off_axis, outside_turn_max=out_turn, which=which, period_means_all=[float(f'{x:.6e}') for x in per_mean],
>                                    drift_by_period={k: drift[k - 1] for k in sel if k <= per_idx})   # print only: every period's mean, and the two largest turns so far
```

**`d4r_static.py`** — static checks, no time stepping (A2).

```python
"""static checks of the run script, with no time stepping: (1) the torque is minus the gradient of the energy; (2) the ring starting state is the vibration of the paper part"""
import sys; sys.path.insert(0, '/tmp/calc')
import numpy as np, d4r
B = d4r.Block(4); print('spheres', B.NS, 'contacts', B.NC, 'contact length', np.linalg.norm(B.nv, axis=1).min(), np.linalg.norm(B.nv, axis=1).max())
R = np.tile(np.eye(3), (B.NS, 1, 1)); rng = np.random.default_rng(1)
for i in range(B.NS): R[i] = d4r.rot(rng.normal(size=3), rng.uniform(0, 1.0))
for full in (True, False):
    tau, Vc = B.torques(R, full); worst = 0
    for i in (0, 7, 100, 333):
        for e in np.eye(3):
            h = 1e-6; Rp = R.copy(); Rm = R.copy(); Rp[i] = d4r.rot(e, h) @ R[i]; Rm[i] = d4r.rot(e, -h) @ R[i]
            num = -(B.torques(Rp, full)[1].sum() - B.torques(Rm, full)[1].sum())/(2*h); worst = max(worst, abs(num - tau[i] @ e))
    print('full spring' if full else 'slide-only', ': largest difference between the torque and minus the energy gradient, random orientations up to 1 rad:', f'{worst:.1e}')
r, axes, pat, ctr = B.ring_through(0)
print('ring through sphere 0:', [int(i) for i in r]); print('sign patterns:', pat[0.25], pat[0.5]); print('distance of ring spheres from the ring centre:', np.round(B.dist_from(ctr)[r], 4))
for which in (0.25, 0.5):
    for full in (False, True):
        for A in (1e-4, 1e-2, 0.1):
            R = np.tile(np.eye(3), (B.NS, 1, 1)); phi = np.zeros((B.NS, 3))
            for t, i in enumerate(r): R[i] = d4r.rot(axes[t], A*pat[which][t]); phi[i] = A*pat[which][t]*axes[t]
            tau, Vc = B.torques(R, full); res = tau + which*phi; out = np.ones(B.NS, bool); out[r] = False
            print(f'w^2 {which}, {"full spring" if full else "slide-only"}, turn {A:g}: |torque + w^2 turn| on ring spheres / (w^2 A) = {np.abs(res[r]).max()/(which*A):.2e}; torque on outside spheres / (w^2 A) = {np.abs(tau[out]).max()/(which*A):.2e}; energy {Vc.sum():.6e} against 5 w^2 A^2 = {5*which*A*A:.6e}')
```

**`d4r_valid.py`**, **`d4r_show.py`**, **`d4r_tip.py`** — they only read the saved output files
and print them; `d4r_tip.py` also fits the growth of the tip angle.

```python
"""prints the two validations and the added half-step copy of V2"""
import json
v1 = json.loads(open('/tmp/calc/v1.json').read()); v2 = json.loads(open('/tmp/calc/v2.json').read()); v2h = json.loads(open('/tmp/calc/runs/b1_12.json').read())
print('V1: turns', v1['turns'], '; mean rate', v1['mean_rate'], '; target 1.456791; relative difference', abs(v1['mean_rate']/1.456791 - 1), '; largest total-energy error (relative)', v1['etot_dev_rel'])
for name, v in (('V2 (step 0.01)', v2), ('V2 at half step (added)', v2h)):
    print(name + ': turns', v['turns'], '; stopped', v['stopped'], '; largest total-energy error (relative)', v['etot_dev_rel'], '; orthogonality error of the rotation matrices', v.get('orth_err'), '; steps', v['steps'])
```

```python
"""prints the read-outs of the run files given on the command line"""
import json, sys
for f in sys.argv[1:]:
    o = json.loads(open(f).read()); k = o['kind']
    head = f"{f.split('/')[-1]}: case {k}, {'full spring' if o['full'] else 'slide-only'}, start {o['param']}, block {o['L']}^3 ({o['spheres']} spheres, {o['undamped_spheres']} undamped), step {o['dt']}, wall {'on' if o['wall'] else 'off'}; ended t = {o['t_end']} after {o['steps']} steps; absorbed by wall {o['absorbed']:.5f}; largest total-energy error {o['etot_dev_rel']:.1e}; {o['wall_seconds']} s"
    print(head)
    if k == 'T':
        print(f"   turns {o['turns']}; stopped: {o['stopped']}; largest tip angle {o['tilt_max']:.4f} rad; mean rate {o['mean_rate'] if o['mean_rate'] is None else round(o['mean_rate'], 5)}")
        for r in o['records']: print(f"      turn {r['turn']:3d}: t {r['t']:9.3f}  E in sphere and its contacts {r['E_obj']:.5f}  E within 2.5 d {r['E_near']:.5f}  absorbed {r['absorbed']:.5f}  tip so far {r['tilt_max']:.4f}{('  tip now %.2e' % r['tilt_now']) if 'tilt_now' in r else ''}  rate over last turn {r['rate_last'] if r['rate_last'] is None else round(r['rate_last'], 5)}")
        rec = {r['turn']: r for r in o['records']}
        if 100 in rec and 300 in rec: print(f"   E(turn 300)/E(turn 100) = {rec[300]['E_obj']/rec[100]['E_obj']:.5f}; within 2.5 d: {rec[300]['E_near']/rec[100]['E_near']:.5f}")
    else:
        pm = o['period_means']; print(f"   start energy {o['E_start']:.6f}; periods {o['periods']}; mean energy held, by period: " + ", ".join(f"{p}: {v:.6f}" for p, v in pm.items()))
        if k == 'S' and '100' in pm: print(f"   held after 100 periods / start = {pm['100']/o['E_start']:.4f}")
        if k == 'R':
            if '200' in pm and '50' in pm: print(f"   mean over period 200 / mean over period 50 = {pm['200']/pm['50']:.5f}; mean over period 200 / start = {pm['200']/o['E_start']:.5f}")
            if 'drift_by_period' in o: print("   largest turn so far (ring sphere off its axis, outside sphere), by period: " + ", ".join(f"{p}: ({v[0]:.1e}, {v[1]:.1e})" for p, v in o['drift_by_period'].items()))
            if 'period_means_all' in o: print("   mean energy held / start, periods 1 to 30: " + " ".join(f"{x/o['E_start']:.3f}" for x in o['period_means_all'][:30]))
            print(f"   frequency squared {o['which']}; largest turn of a ring sphere off its outward axis {o['off_axis_max']:.2e} rad; largest turn of a sphere outside the ring {o['outside_turn_max']:.2e} rad")
```

```python
"""read-outs of the repeats and of the unchanged re-runs printed every ten turns; growth of the tip angle by a least-squares line through ln(tip) against turn number"""
import json
import numpy as np
from math import pi, log
J = lambda f: json.loads(open('/tmp/calc/runs/' + f + '.json').read())
print('V1 (every other sphere held, full spring, energy 2.0, 20 turns): largest tip angle', J('../v1')['tilt_max'])
for new, old in (('b4_7', 'b1_9'), ('b4_8', 'b1_10'), ('b4_9', 'b1_5'), ('b4_10', 'b1_8'), ('b4_12', 'b1_4'), ('b4_13', 'b1_3')):
    a, b = J(new), J(old); ra = {r['turn']: r for r in a['records']}
    same = all(all(ra[r['turn']][k] == r[k] for k in r) for r in b['records']) and all(a[k] == b[k] for k in ('turns', 't_end', 'absorbed', 'tilt_max', 'stopped', 'steps'))
    print(new, 'reproduces', old, 'of the first batch exactly:', same)
for f in ('b4_13', 'b4_12', 'b4_9', 'b4_3', 'b4_4', 'b4_10', 'b4_7', 'b4_11', 'b4_14', 'b4_8', 'b4_1', 'b4_2'):
    o = J(f); print(f"{f}: {'full spring' if o['full'] else 'slide-only'} start {o['param']} block {o['L']}^3 ({o['spheres']} spheres) step {o['dt']}: turns {o['turns']}, stopped {o['stopped']}, largest tip {o['tilt_max']:.4f}, absorbed {o['absorbed']:.5f}, energy error {o['etot_dev_rel']:.1e}")
    rec = {r['turn']: r for r in o['records']}
    if 100 in rec and 300 in rec: print(f"     E(turn 300)/E(turn 100) = {rec[300]['E_obj']/rec[100]['E_obj']:.5f}; E(turn 300) = {rec[300]['E_obj']:.5f}; absorbed at turns 100, 200, 300: {rec[100]['absorbed']:.5f}, {rec[200]['absorbed']:.5f}, {rec[300]['absorbed']:.5f}; rate over turn 300: {rec[300]['rate_last']:.5f}")
    print('     tip now by turn: ' + ' '.join(f"{r['turn']}:{r['tilt_now']:.1e}" for r in o['records'] if r['turn'] % 10 == 0))
print()
for f, lo, hi in (('b4_13', 10, 50), ('b4_12', 20, 110), ('b4_9', 30, 250), ('b4_3', 30, 250), ('b4_4', 30, 250), ('b4_10', 20, 100), ('b4_7', 50, 300), ('b4_11', 50, 300), ('b4_14', 50, 300), ('b4_8', 110, 300), ('b4_1', 150, 300), ('b4_2', 200, 300)):
    o = J(f); rec = [r for r in o['records'] if r['turn'] % 10 == 0 and lo <= r['turn'] <= hi]
    n = np.array([r['turn'] for r in rec]); y = np.log([r['tilt_now'] for r in rec]); t = np.array([r['t'] for r in rec])
    g, c = np.polyfit(n, y, 1); gt = np.polyfit(t, y, 1)[0]; W = 2*pi*(n[-1] - n[0])/(t[-1] - t[0]); last = rec[-1]
    more = (log(0.1) - (g*last['turn'] + c))/g
    print(f"{f}: {'full spring' if o['full'] else 'slide-only '} start {o['param']:4}  block {o['L']}^3  step {o['dt']}: turns {lo} to {hi}: mean rate {W:.4f}; tip grows by e every {1/g:6.1f} turns ({gt:.4f} per unit time; times rate {gt*W:.3f}; times rate squared {gt*W*W:.3f}); tip at turn {last['turn']} = {last['tilt_now']:.1e}; line reaches 0.1 rad at turn {last['turn'] + more:6.0f}")
```

**Output.** Batch 1 is the turning cases, the swinging control and the half-step copy of V2
(line 12). Batch 2 is the ring at $\omega^2 = \tfrac14$. Batch 3 is the ring at
$\omega^2 = \tfrac12$ (lines 1 to 8) and the small-turn check (lines 9 to 12). Batch 4 is the
repeats (lines 1 to 6, 11 and 14) and the unchanged re-runs printed every ten turns (lines 7
to 10, 12 and 13).

```text
$ python3 d4r_static.py
spheres 512 contacts 768 contact length 0.9999999999999999 1.0000000000000002
full spring : largest difference between the torque and minus the energy gradient, random orientations up to 1 rad: 3.8e-09
slide-only : largest difference between the torque and minus the energy gradient, random orientations up to 1 rad: 4.9e-09
ring through sphere 0: [0, 389, 386, 388, 387, 397, 8, 6, 97, 103]
sign patterns: [-1.  1.  1. -1.  1.  1. -1. -1.  1. -1.] [-1. -1.  1.  1.  1. -1. -1.  1.  1.  1.]
distance of ring spheres from the ring centre: [1.5    1.5    1.3229 1.5    1.3229 1.5    1.5    1.3229 1.5    1.3229]
w^2 0.25, slide-only, turn 0.0001: |torque + w^2 turn| on ring spheres / (w^2 A) = 5.00e-05; torque on outside spheres / (w^2 A) = 4.79e-17; energy 1.250000e-08 against 5 w^2 A^2 = 1.250000e-08
w^2 0.25, slide-only, turn 0.01: |torque + w^2 turn| on ring spheres / (w^2 A) = 5.04e-03; torque on outside spheres / (w^2 A) = 0.00e+00; energy 1.249969e-04 against 5 w^2 A^2 = 1.250000e-04
w^2 0.25, slide-only, turn 0.1: |torque + w^2 turn| on ring spheres / (w^2 A) = 5.37e-02; torque on outside spheres / (w^2 A) = 4.91e-17; energy 1.246931e-02 against 5 w^2 A^2 = 1.250000e-02
w^2 0.25, full spring, turn 0.0001: |torque + w^2 turn| on ring spheres / (w^2 A) = 5.00e-05; torque on outside spheres / (w^2 A) = 4.79e-17; energy 1.250000e-08 against 5 w^2 A^2 = 1.250000e-08
w^2 0.25, full spring, turn 0.01: |torque + w^2 turn| on ring spheres / (w^2 A) = 5.05e-03; torque on outside spheres / (w^2 A) = 0.00e+00; energy 1.250040e-04 against 5 w^2 A^2 = 1.250000e-04
w^2 0.25, full spring, turn 0.1: |torque + w^2 turn| on ring spheres / (w^2 A) = 5.48e-02; torque on outside spheres / (w^2 A) = 4.91e-17; energy 1.253950e-02 against 5 w^2 A^2 = 1.250000e-02
w^2 0.5, slide-only, turn 0.0001: |torque + w^2 turn| on ring spheres / (w^2 A) = 3.75e-05; torque on outside spheres / (w^2 A) = 2.40e-17; energy 2.499982e-08 against 5 w^2 A^2 = 2.500000e-08
w^2 0.5, slide-only, turn 0.01: |torque + w^2 turn| on ring spheres / (w^2 A) = 3.79e-03; torque on outside spheres / (w^2 A) = 0.00e+00; energy 2.498160e-04 against 5 w^2 A^2 = 2.500000e-04
w^2 0.5, slide-only, turn 0.1: |torque + w^2 turn| on ring spheres / (w^2 A) = 4.16e-02; torque on outside spheres / (w^2 A) = 2.45e-17; energy 2.475136e-02 against 5 w^2 A^2 = 2.500000e-02
w^2 0.5, full spring, turn 0.0001: |torque + w^2 turn| on ring spheres / (w^2 A) = 3.75e-05; torque on outside spheres / (w^2 A) = 2.40e-17; energy 2.499982e-08 against 5 w^2 A^2 = 2.500000e-08
w^2 0.5, full spring, turn 0.01: |torque + w^2 turn| on ring spheres / (w^2 A) = 3.75e-03; torque on outside spheres / (w^2 A) = 0.00e+00; energy 2.498230e-04 against 5 w^2 A^2 = 2.500000e-04
w^2 0.5, full spring, turn 0.1: |torque + w^2 turn| on ring spheres / (w^2 A) = 3.76e-02; torque on outside spheres / (w^2 A) = 2.45e-17; energy 2.482156e-02 against 5 w^2 A^2 = 2.500000e-02

$ python3 d4r.py T full=True param=2.0 hold_others=True turns=20 wall=False > v1.json
$ python3 d4r.py T full=True param=3.0 wall=False turns=50 > v2.json
$ python3 d4r_valid.py
V1: turns 20 ; mean rate 1.45681071406948 ; target 1.456791; relative difference 1.3532531076831944e-05 ; largest total-energy error (relative) 1.6276439718465596e-05
V2 (step 0.01): turns 50 ; stopped None ; largest total-energy error (relative) 1.8729262685350065e-05 ; orthogonality error of the rotation matrices 7.80486786311485e-14 ; steps 15479
V2 at half step (added): turns 50 ; stopped None ; largest total-energy error (relative) 4.682213346670259e-06 ; orthogonality error of the rotation matrices 2.0528023725319144e-13 ; steps 30957

--- batch 1: one line per case, run as  python3 d4r.py <line> > runs/b1_<line number>.json
     1	T full=True param=1.7
     2	T full=True param=2.0
     3	T full=True param=3.0
     4	T full=True param=5.0
     5	T full=True param=10.0
     6	T full=False param=0.5
     7	T full=False param=0.8
     8	T full=False param=1.5
     9	T full=False param=3.0
    10	T full=False param=6.0
    11	S full=True param=0.75 period=8.564 periods=100
    12	T full=True param=3.0 wall=False turns=50 dt=0.005
--- batch 2: one line per case, run as  python3 d4r.py <line> > runs/b2_<line number>.json
     1	R full=False param=0.1 which=0.25 periods=200
     2	R full=False param=0.5 which=0.25 periods=200
     3	R full=False param=1.0 which=0.25 periods=200
     4	R full=False param=2.0 which=0.25 periods=200
     5	R full=True param=0.1 which=0.25 periods=200
     6	R full=True param=0.5 which=0.25 periods=200
     7	R full=True param=1.0 which=0.25 periods=200
     8	R full=True param=2.0 which=0.25 periods=200
--- batch 3: one line per case, run as  python3 d4r.py <line> > runs/b3_<line number>.json
     1	R full=False param=0.1 which=0.5 periods=200
     2	R full=False param=0.5 which=0.5 periods=200
     3	R full=False param=1.0 which=0.5 periods=200
     4	R full=False param=2.0 which=0.5 periods=200
     5	R full=True param=0.1 which=0.5 periods=200
     6	R full=True param=0.5 which=0.5 periods=200
     7	R full=True param=1.0 which=0.5 periods=200
     8	R full=True param=2.0 which=0.5 periods=200
     9	R full=False param=0.001 which=0.25 periods=200
    10	R full=True param=0.001 which=0.25 periods=200
    11	R full=False param=0.001 which=0.5 periods=200
    12	R full=True param=0.001 which=0.5 periods=200
--- batch 4: one line per case, run as  python3 d4r.py <line> > runs/b4_<line number>.json
     1	T full=False param=6.0 dt=0.005 every=10
     2	T full=False param=6.0 L=3 every=10
     3	T full=True param=10.0 dt=0.005 every=10
     4	T full=True param=10.0 L=3 every=10
     5	R full=False param=0.5 which=0.25 periods=200 dt=0.005
     6	R full=False param=0.5 which=0.25 periods=200 L=3
     7	T full=False param=3.0 every=10
     8	T full=False param=6.0 every=10
     9	T full=True param=10.0 every=10
    10	T full=False param=1.5 every=10
    11	T full=False param=3.0 dt=0.005 every=10
    12	T full=True param=5.0 every=10
    13	T full=True param=3.0 every=10
    14	T full=False param=3.0 L=3 every=10

$ python3 d4r_show.py runs/b1_*.json runs/b2_*.json runs/b3_*.json runs/b4_5.json runs/b4_6.json
b1_1.json: case T, full spring, start 1.7, block 4^3 (512 spheres, 57 undamped), step 0.01, wall on; ended t = 3.79 after 379 steps; absorbed by wall 0.00000; largest total-energy error 1.4e-05; 0.2 s
   turns 0; stopped: {'t': 3.79, 'turns_completed': 0}; largest tip angle 0.0000 rad; mean rate None
b1_2.json: case T, full spring, start 2.0, block 4^3 (512 spheres, 57 undamped), step 0.01, wall on; ended t = 6.81 after 681 steps; absorbed by wall 0.00000; largest total-energy error 1.7e-05; 0.6 s
   turns 1; stopped: {'t': 6.81, 'turns_completed': 1}; largest tip angle 0.0000 rad; mean rate 1.2965
      turn   1: t     4.846  E in sphere and its contacts 1.54599  E within 2.5 d 1.99850  absorbed 0.00000  tip so far 0.0000  rate over last turn None
b1_3.json: case T, full spring, start 3.0, block 4^3 (512 spheres, 57 undamped), step 0.01, wall on; ended t = 189.25 after 18925 steps; absorbed by wall 0.03097; largest total-energy error 1.9e-05; 9.0 s
   turns 59; stopped: {'t': 189.25, 'turns_completed': 59}; largest tip angle 2.9003 rad; mean rate 2.0229
      turn   1: t     3.099  E in sphere and its contacts 2.88620  E within 2.5 d 2.99997  absorbed 0.00000  tip so far 0.0000  rate over last turn None
      turn   2: t     6.165  E in sphere and its contacts 2.97797  E within 2.5 d 2.99858  absorbed 0.00000  tip so far 0.0000  rate over last turn 2.04926
      turn   3: t     9.261  E in sphere and its contacts 2.93776  E within 2.5 d 2.99551  absorbed 0.00001  tip so far 0.0000  rate over last turn 2.02961
      turn   5: t    15.425  E in sphere and its contacts 2.94274  E within 2.5 d 2.99331  absorbed 0.00032  tip so far 0.0000  rate over last turn 2.03511
      turn  10: t    30.896  E in sphere and its contacts 2.95738  E within 2.5 d 2.98093  absorbed 0.00460  tip so far 0.0000  rate over last turn 2.02663
      turn  20: t    61.812  E in sphere and its contacts 2.90960  E within 2.5 d 2.97383  absorbed 0.01663  tip so far 0.0000  rate over last turn 2.03604
      turn  50: t   154.842  E in sphere and its contacts 2.92774  E within 2.5 d 2.96748  absorbed 0.02991  tip so far 0.0055  rate over last turn 2.02962
b1_4.json: case T, full spring, start 5.0, block 4^3 (512 spheres, 57 undamped), step 0.01, wall on; ended t = 277.05 after 27705 steps; absorbed by wall 0.01220; largest total-energy error 2.1e-05; 13.2 s
   turns 124; stopped: {'t': 277.05, 'turns_completed': 124}; largest tip angle 2.8104 rad; mean rate 2.87216
      turn   1: t     2.181  E in sphere and its contacts 4.97725  E within 2.5 d 4.99999  absorbed 0.00000  tip so far 0.0000  rate over last turn None
      turn   2: t     4.351  E in sphere and its contacts 4.95399  E within 2.5 d 4.99976  absorbed 0.00000  tip so far 0.0000  rate over last turn 2.89468
      turn   3: t     6.527  E in sphere and its contacts 4.99040  E within 2.5 d 4.99926  absorbed 0.00000  tip so far 0.0000  rate over last turn 2.88788
      turn   5: t    10.883  E in sphere and its contacts 4.96642  E within 2.5 d 4.99780  absorbed 0.00003  tip so far 0.0000  rate over last turn 2.88791
      turn  10: t    21.761  E in sphere and its contacts 4.97303  E within 2.5 d 4.99372  absorbed 0.00071  tip so far 0.0000  rate over last turn 2.89092
      turn  20: t    43.527  E in sphere and its contacts 4.96553  E within 2.5 d 4.99105  absorbed 0.00538  tip so far 0.0000  rate over last turn 2.8884
      turn  50: t   108.816  E in sphere and its contacts 4.97470  E within 2.5 d 4.98863  absorbed 0.01070  tip so far 0.0000  rate over last turn 2.88609
      turn 100: t   217.630  E in sphere and its contacts 4.97278  E within 2.5 d 4.98812  absorbed 0.01167  tip so far 0.0015  rate over last turn 2.88707
b1_5.json: case T, full spring, start 10.0, block 4^3 (512 spheres, 57 undamped), step 0.01, wall on; ended t = 414.76 after 41476 steps; absorbed by wall 0.00571; largest total-energy error 2.3e-05; 18.4 s
   turns 278; stopped: {'t': 414.76, 'turns_completed': 278}; largest tip angle 2.9560 rad; mean rate 4.24135
      turn   1: t     1.464  E in sphere and its contacts 9.99665  E within 2.5 d 10.00000  absorbed 0.00000  tip so far 0.0000  rate over last turn None
      turn   2: t     2.928  E in sphere and its contacts 9.98384  E within 2.5 d 9.99999  absorbed 0.00000  tip so far 0.0000  rate over last turn 4.29316
      turn   3: t     4.391  E in sphere and its contacts 9.98115  E within 2.5 d 9.99988  absorbed 0.00000  tip so far 0.0000  rate over last turn 4.29496
      turn   5: t     7.318  E in sphere and its contacts 9.99618  E within 2.5 d 9.99969  absorbed 0.00000  tip so far 0.0000  rate over last turn 4.29162
      turn  10: t    14.637  E in sphere and its contacts 9.99176  E within 2.5 d 9.99867  absorbed 0.00006  tip so far 0.0000  rate over last turn 4.29269
      turn  20: t    29.273  E in sphere and its contacts 9.98569  E within 2.5 d 9.99675  absorbed 0.00090  tip so far 0.0000  rate over last turn 4.29389
      turn  50: t    73.184  E in sphere and its contacts 9.99124  E within 2.5 d 9.99562  absorbed 0.00381  tip so far 0.0000  rate over last turn 4.29243
      turn 100: t   146.368  E in sphere and its contacts 9.98796  E within 2.5 d 9.99512  absorbed 0.00471  tip so far 0.0000  rate over last turn 4.29315
      turn 150: t   219.552  E in sphere and its contacts 9.98811  E within 2.5 d 9.99494  absorbed 0.00498  tip so far 0.0000  rate over last turn 4.2929
      turn 200: t   292.736  E in sphere and its contacts 9.98918  E within 2.5 d 9.99488  absorbed 0.00507  tip so far 0.0001  rate over last turn 4.29262
      turn 250: t   365.922  E in sphere and its contacts 9.98957  E within 2.5 d 9.99485  absorbed 0.00511  tip so far 0.0515  rate over last turn 4.2914
b1_6.json: case T, slide-only, start 0.5, block 4^3 (512 spheres, 57 undamped), step 0.01, wall on; ended t = 5.17 after 517 steps; absorbed by wall 0.00000; largest total-energy error 1.7e-05; 0.3 s
   turns 0; stopped: {'t': 5.17, 'turns_completed': 0}; largest tip angle 0.0000 rad; mean rate None
b1_7.json: case T, slide-only, start 0.8, block 4^3 (512 spheres, 57 undamped), step 0.01, wall on; ended t = 4.44 after 444 steps; absorbed by wall 0.00000; largest total-energy error 1.9e-05; 0.2 s
   turns 0; stopped: {'t': 4.44, 'turns_completed': 0}; largest tip angle 0.0000 rad; mean rate None
b1_8.json: case T, slide-only, start 1.5, block 4^3 (512 spheres, 57 undamped), step 0.01, wall on; ended t = 1327.8 after 132780 steps; absorbed by wall 0.39611; largest total-energy error 2.2e-05; 61.4 s
   turns 300; stopped: None; largest tip angle 1.8105 rad; mean rate 1.41961
      turn   1: t     4.210  E in sphere and its contacts 1.29332  E within 2.5 d 1.49943  absorbed 0.00000  tip so far 0.0000  rate over last turn None
      turn   2: t     8.326  E in sphere and its contacts 1.40017  E within 2.5 d 1.49127  absorbed 0.00001  tip so far 0.0000  rate over last turn 1.52637
      turn   3: t    12.524  E in sphere and its contacts 1.41157  E within 2.5 d 1.47891  absorbed 0.00057  tip so far 0.0000  rate over last turn 1.49663
      turn   5: t    20.863  E in sphere and its contacts 1.40739  E within 2.5 d 1.46205  absorbed 0.00599  tip so far 0.0000  rate over last turn 1.48503
      turn  10: t    41.688  E in sphere and its contacts 1.38846  E within 2.5 d 1.44991  absorbed 0.03114  tip so far 0.0000  rate over last turn 1.47614
      turn  20: t    83.284  E in sphere and its contacts 1.33842  E within 2.5 d 1.43937  absorbed 0.05187  tip so far 0.0000  rate over last turn 1.51535
      turn  50: t   209.532  E in sphere and its contacts 1.33806  E within 2.5 d 1.40156  absorbed 0.08134  tip so far 0.0000  rate over last turn 1.48819
      turn 100: t   427.361  E in sphere and its contacts 1.22864  E within 2.5 d 1.31160  absorbed 0.16507  tip so far 0.0041  rate over last turn 1.41012
      turn 150: t   648.690  E in sphere and its contacts 1.15438  E within 2.5 d 1.17894  absorbed 0.31154  tip so far 1.8105  rate over last turn 1.4123
      turn 200: t   872.242  E in sphere and its contacts 1.10355  E within 2.5 d 1.14083  absorbed 0.35079  tip so far 1.8105  rate over last turn 1.39048
      turn 250: t  1098.767  E in sphere and its contacts 1.07517  E within 2.5 d 1.11643  absorbed 0.37724  tip so far 1.8105  rate over last turn 1.37818
      turn 300: t  1327.799  E in sphere and its contacts 1.06428  E within 2.5 d 1.09943  absorbed 0.39611  tip so far 1.8105  rate over last turn 1.36801
   E(turn 300)/E(turn 100) = 0.86622; within 2.5 d: 0.83823
b1_9.json: case T, slide-only, start 3.0, block 4^3 (512 spheres, 57 undamped), step 0.01, wall on; ended t = 802.72 after 80272 steps; absorbed by wall 0.02069; largest total-energy error 2.5e-05; 36.3 s
   turns 300; stopped: None; largest tip angle 0.0006 rad; mean rate 2.34822
      turn   1: t     2.689  E in sphere and its contacts 2.96717  E within 2.5 d 2.99999  absorbed 0.00000  tip so far 0.0000  rate over last turn None
      turn   2: t     5.352  E in sphere and its contacts 2.93348  E within 2.5 d 2.99833  absorbed 0.00000  tip so far 0.0000  rate over last turn 2.35967
      turn   3: t     8.023  E in sphere and its contacts 2.96687  E within 2.5 d 2.99706  absorbed 0.00000  tip so far 0.0000  rate over last turn 2.35268
      turn   5: t    13.385  E in sphere and its contacts 2.96746  E within 2.5 d 2.99297  absorbed 0.00033  tip so far 0.0000  rate over last turn 2.34249
      turn  10: t    26.755  E in sphere and its contacts 2.95838  E within 2.5 d 2.98608  absorbed 0.00468  tip so far 0.0000  rate over last turn 2.35262
      turn  20: t    53.517  E in sphere and its contacts 2.95965  E within 2.5 d 2.98266  absorbed 0.01402  tip so far 0.0000  rate over last turn 2.34765
      turn  50: t   133.787  E in sphere and its contacts 2.95711  E within 2.5 d 2.97975  absorbed 0.01971  tip so far 0.0000  rate over last turn 2.35017
      turn 100: t   267.575  E in sphere and its contacts 2.95817  E within 2.5 d 2.97936  absorbed 0.02055  tip so far 0.0000  rate over last turn 2.34814
      turn 150: t   401.361  E in sphere and its contacts 2.95912  E within 2.5 d 2.97931  absorbed 0.02065  tip so far 0.0000  rate over last turn 2.3481
      turn 200: t   535.147  E in sphere and its contacts 2.95895  E within 2.5 d 2.97930  absorbed 0.02067  tip so far 0.0000  rate over last turn 2.34822
      turn 250: t   668.933  E in sphere and its contacts 2.95886  E within 2.5 d 2.97930  absorbed 0.02068  tip so far 0.0000  rate over last turn 2.34825
      turn 300: t   802.718  E in sphere and its contacts 2.95889  E within 2.5 d 2.97929  absorbed 0.02069  tip so far 0.0006  rate over last turn 2.34822
   E(turn 300)/E(turn 100) = 1.00024; within 2.5 d: 0.99998
b1_10.json: case T, slide-only, start 6.0, block 4^3 (512 spheres, 57 undamped), step 0.01, wall on; ended t = 554.0 after 55400 steps; absorbed by wall 0.00882; largest total-energy error 2.5e-05; 25.6 s
   turns 300; stopped: None; largest tip angle 0.0000 rad; mean rate 3.40246
      turn   1: t     1.849  E in sphere and its contacts 5.99368  E within 2.5 d 6.00000  absorbed 0.00000  tip so far 0.0000  rate over last turn None
      turn   2: t     3.695  E in sphere and its contacts 5.97642  E within 2.5 d 5.99992  absorbed 0.00000  tip so far 0.0000  rate over last turn 3.40319
      turn   3: t     5.540  E in sphere and its contacts 5.97182  E within 2.5 d 5.99912  absorbed 0.00000  tip so far 0.0000  rate over last turn 3.40609
      turn   5: t     9.232  E in sphere and its contacts 5.98703  E within 2.5 d 5.99804  absorbed 0.00001  tip so far 0.0000  rate over last turn 3.40209
      turn  10: t    18.466  E in sphere and its contacts 5.98272  E within 2.5 d 5.99572  absorbed 0.00070  tip so far 0.0000  rate over last turn 3.40377
      turn  20: t    36.932  E in sphere and its contacts 5.97922  E within 2.5 d 5.99304  absorbed 0.00425  tip so far 0.0000  rate over last turn 3.40419
      turn  50: t    92.333  E in sphere and its contacts 5.98104  E within 2.5 d 5.99150  absorbed 0.00809  tip so far 0.0000  rate over last turn 3.40276
      turn 100: t   184.666  E in sphere and its contacts 5.98241  E within 2.5 d 5.99123  absorbed 0.00870  tip so far 0.0000  rate over last turn 3.40256
      turn 150: t   276.999  E in sphere and its contacts 5.98235  E within 2.5 d 5.99118  absorbed 0.00879  tip so far 0.0000  rate over last turn 3.40241
      turn 200: t   369.332  E in sphere and its contacts 5.98229  E within 2.5 d 5.99117  absorbed 0.00882  tip so far 0.0000  rate over last turn 3.40249
      turn 250: t   461.665  E in sphere and its contacts 5.98238  E within 2.5 d 5.99117  absorbed 0.00882  tip so far 0.0000  rate over last turn 3.40245
      turn 300: t   553.998  E in sphere and its contacts 5.98232  E within 2.5 d 5.99117  absorbed 0.00882  tip so far 0.0000  rate over last turn 3.40247
   E(turn 300)/E(turn 100) = 0.99999; within 2.5 d: 0.99999
b1_11.json: case S, full spring, start 0.75, block 4^3 (512 spheres, 57 undamped), step 0.01, wall on; ended t = 856.41 after 85641 steps; absorbed by wall 0.73584; largest total-energy error 1.8e-05; 35.0 s
   start energy 0.750000; periods 100; mean energy held, by period: 1: 0.541504, 2: 0.326594, 5: 0.134055, 10: 0.015108, 20: 0.009476, 50: 0.003064, 100: 0.000220
   held after 100 periods / start = 0.0003
b1_12.json: case T, full spring, start 3.0, block 4^3 (512 spheres, 512 undamped), step 0.005, wall off; ended t = 154.785 after 30957 steps; absorbed by wall 0.00000; largest total-energy error 4.7e-06; 12.4 s
   turns 50; stopped: None; largest tip angle 0.0024 rad; mean rate 2.02968
      turn   1: t     3.099  E in sphere and its contacts 2.88620  E within 2.5 d 2.99998  absorbed 0.00000  tip so far 0.0000  rate over last turn None
      turn   2: t     6.165  E in sphere and its contacts 2.97797  E within 2.5 d 2.99858  absorbed 0.00000  tip so far 0.0000  rate over last turn 2.04925
      turn   3: t     9.261  E in sphere and its contacts 2.93775  E within 2.5 d 2.99552  absorbed 0.00000  tip so far 0.0000  rate over last turn 2.02959
      turn   5: t    15.425  E in sphere and its contacts 2.94275  E within 2.5 d 2.99328  absorbed 0.00000  tip so far 0.0000  rate over last turn 2.03509
      turn  10: t    30.896  E in sphere and its contacts 2.95727  E within 2.5 d 2.98099  absorbed 0.00000  tip so far 0.0000  rate over last turn 2.02655
      turn  20: t    61.813  E in sphere and its contacts 2.90773  E within 2.5 d 2.97372  absorbed 0.00000  tip so far 0.0000  rate over last turn 2.03573
      turn  50: t   154.782  E in sphere and its contacts 2.92559  E within 2.5 d 2.97076  absorbed 0.00000  tip so far 0.0024  rate over last turn 2.03509
b2_1.json: case R, slide-only, start 0.1, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 2513.28 after 251328 steps; absorbed by wall 0.01244; largest total-energy error 6.4e-06; 99.4 s
   start energy 0.012469; periods 200; mean energy held, by period: 1: 0.012450, 2: 0.012350, 5: 0.011408, 10: 0.007447, 20: 0.004310, 50: 0.001406, 100: 0.000169, 150: 0.000057, 200: 0.000014
   mean over period 200 / mean over period 50 = 0.01015; mean over period 200 / start = 0.00114
   frequency squared 0.25; largest turn of a ring sphere off its outward axis 1.55e-01 rad; largest turn of a sphere outside the ring 1.36e-01 rad
b2_2.json: case R, slide-only, start 0.5, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 2513.28 after 251328 steps; absorbed by wall 0.29278; largest total-energy error 5.7e-06; 99.3 s
   start energy 0.293867; periods 200; mean energy held, by period: 1: 0.281380, 2: 0.186919, 5: 0.051453, 10: 0.009668, 20: 0.001903, 50: 0.000412, 100: 0.000314, 150: 0.000261, 200: 0.000183
   mean over period 200 / mean over period 50 = 0.44463; mean over period 200 / start = 0.00062
   frequency squared 0.25; largest turn of a ring sphere off its outward axis 2.93e+00 rad; largest turn of a sphere outside the ring 3.02e+00 rad
b2_3.json: case R, slide-only, start 1.0, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 2513.28 after 251328 steps; absorbed by wall 0.97699; largest total-energy error 6.3e-06; 100.3 s
   start energy 0.977545; periods 200; mean energy held, by period: 1: 0.837793, 2: 0.544171, 5: 0.181687, 10: 0.072556, 20: 0.006566, 50: 0.000502, 100: 0.000162, 150: 0.000083, 200: 0.000051
   mean over period 200 / mean over period 50 = 0.10085; mean over period 200 / start = 0.00005
   frequency squared 0.25; largest turn of a ring sphere off its outward axis 3.08e+00 rad; largest turn of a sphere outside the ring 3.14e+00 rad
b2_4.json: case R, slide-only, start 2.0, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 2513.28 after 251328 steps; absorbed by wall 1.91022; largest total-energy error 6.8e-06; 100.8 s
   start energy 1.910921; periods 200; mean energy held, by period: 1: 1.686883, 2: 1.033202, 5: 0.280882, 10: 0.069648, 20: 0.003800, 50: 0.000138, 100: 0.000044, 150: 0.000031, 200: 0.000024
   mean over period 200 / mean over period 50 = 0.17184; mean over period 200 / start = 0.00001
   frequency squared 0.25; largest turn of a ring sphere off its outward axis 2.65e+00 rad; largest turn of a sphere outside the ring 3.14e+00 rad
b2_5.json: case R, full spring, start 0.1, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 2513.28 after 251328 steps; absorbed by wall 0.01182; largest total-energy error 7.5e-06; 93.4 s
   start energy 0.012540; periods 200; mean energy held, by period: 1: 0.012521, 2: 0.012430, 5: 0.011739, 10: 0.009859, 20: 0.005645, 50: 0.003481, 100: 0.001778, 150: 0.000936, 200: 0.000583
   mean over period 200 / mean over period 50 = 0.16738; mean over period 200 / start = 0.04646
   frequency squared 0.25; largest turn of a ring sphere off its outward axis 9.56e-02 rad; largest turn of a sphere outside the ring 8.05e-02 rad
b2_6.json: case R, full spring, start 0.5, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 2513.28 after 251328 steps; absorbed by wall 0.33455; largest total-energy error 1.3e-05; 93.6 s
   start energy 0.336016; periods 200; mean energy held, by period: 1: 0.330190, 2: 0.303657, 5: 0.146878, 10: 0.095232, 20: 0.046220, 50: 0.016080, 100: 0.003835, 150: 0.001497, 200: 0.000679
   mean over period 200 / mean over period 50 = 0.04221; mean over period 200 / start = 0.00202
   frequency squared 0.25; largest turn of a ring sphere off its outward axis 3.64e-01 rad; largest turn of a sphere outside the ring 2.85e-01 rad
b2_7.json: case R, full spring, start 1.0, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 2513.28 after 251328 steps; absorbed by wall 1.56618; largest total-energy error 1.7e-05; 93.9 s
   start energy 1.571888; periods 200; mean energy held, by period: 1: 1.545285, 2: 1.425454, 5: 0.960001, 10: 0.633689, 20: 0.272762, 50: 0.051109, 100: 0.008614, 150: 0.003988, 200: 0.002083
   mean over period 200 / mean over period 50 = 0.04075; mean over period 200 / start = 0.00132
   frequency squared 0.25; largest turn of a ring sphere off its outward axis 5.85e-01 rad; largest turn of a sphere outside the ring 5.10e-01 rad
b2_8.json: case R, full spring, start 2.0, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 2513.28 after 251328 steps; absorbed by wall 7.53070; largest total-energy error 1.1e-05; 94.3 s
   start energy 7.551311; periods 200; mean energy held, by period: 1: 7.437411, 2: 6.161241, 5: 3.055161, 10: 1.355670, 20: 0.453498, 50: 0.052672, 100: 0.015870, 150: 0.007779, 200: 0.002763
   mean over period 200 / mean over period 50 = 0.05245; mean over period 200 / start = 0.00037
   frequency squared 0.25; largest turn of a ring sphere off its outward axis 2.69e+00 rad; largest turn of a sphere outside the ring 1.41e+00 rad
b3_1.json: case R, slide-only, start 0.1, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 1777.16 after 177716 steps; absorbed by wall 0.02458; largest total-energy error 1.2e-05; 66.6 s
   start energy 0.024751; periods 200; mean energy held, by period: 1: 0.024741, 2: 0.024675, 5: 0.024326, 10: 0.021525, 20: 0.013480, 50: 0.007033, 100: 0.001784, 150: 0.000486, 200: 0.000122
   mean over period 200 / mean over period 50 = 0.01732; mean over period 200 / start = 0.00492
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (1.1e-02, 7.1e-03), 2: (2.3e-02, 2.0e-02), 5: (8.7e-02, 8.0e-02), 10: (1.9e-01, 1.6e-01), 20: (2.1e-01, 1.9e-01), 50: (2.1e-01, 1.9e-01), 100: (2.1e-01, 1.9e-01), 150: (2.1e-01, 1.9e-01), 200: (2.1e-01, 1.9e-01)
   mean energy held / start, periods 1 to 30: 1.000 0.997 0.994 0.990 0.983 0.973 0.957 0.936 0.906 0.870 0.828 0.781 0.735 0.690 0.652 0.618 0.592 0.571 0.557 0.545 0.535 0.526 0.518 0.509 0.500 0.491 0.483 0.476 0.470 0.465
   frequency squared 0.5; largest turn of a ring sphere off its outward axis 2.11e-01 rad; largest turn of a sphere outside the ring 1.89e-01 rad
b3_2.json: case R, slide-only, start 0.5, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 1777.16 after 177716 steps; absorbed by wall 0.56029; largest total-energy error 1.1e-05; 67.4 s
   start energy 0.560428; periods 200; mean energy held, by period: 1: 0.553412, 2: 0.421229, 5: 0.143238, 10: 0.046161, 20: 0.011325, 50: 0.000512, 100: 0.000214, 150: 0.000137, 200: 0.000095
   mean over period 200 / mean over period 50 = 0.18566; mean over period 200 / start = 0.00017
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (3.5e-01, 1.9e-01), 2: (9.6e-01, 8.3e-01), 5: (2.3e+00, 2.5e+00), 10: (2.3e+00, 2.5e+00), 20: (2.3e+00, 2.8e+00), 50: (2.3e+00, 2.9e+00), 100: (2.3e+00, 2.9e+00), 150: (2.3e+00, 3.0e+00), 200: (2.3e+00, 3.0e+00)
   mean energy held / start, periods 1 to 30: 0.987 0.752 0.283 0.231 0.256 0.240 0.163 0.101 0.104 0.082 0.078 0.061 0.051 0.041 0.043 0.034 0.032 0.034 0.031 0.020 0.018 0.018 0.016 0.013 0.011 0.010 0.010 0.009 0.007 0.005
   frequency squared 0.5; largest turn of a ring sphere off its outward axis 2.26e+00 rad; largest turn of a sphere outside the ring 2.98e+00 rad
b3_3.json: case R, slide-only, start 1.0, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 1777.16 after 177716 steps; absorbed by wall 1.72318; largest total-energy error 6.0e-06; 69.0 s
   start energy 1.725875; periods 200; mean energy held, by period: 1: 1.642683, 2: 1.083190, 5: 0.298778, 10: 0.163104, 20: 0.048074, 50: 0.003533, 100: 0.000395, 150: 0.000207, 200: 0.000110
   mean over period 200 / mean over period 50 = 0.03119; mean over period 200 / start = 0.00006
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (6.4e-01, 7.0e-01), 2: (2.1e+00, 2.0e+00), 5: (2.4e+00, 3.1e+00), 10: (2.6e+00, 3.1e+00), 20: (2.6e+00, 3.1e+00), 50: (2.6e+00, 3.1e+00), 100: (2.6e+00, 3.1e+00), 150: (2.6e+00, 3.1e+00), 200: (2.6e+00, 3.1e+00)
   mean energy held / start, periods 1 to 30: 0.952 0.628 0.309 0.241 0.173 0.177 0.116 0.103 0.111 0.095 0.093 0.088 0.076 0.054 0.041 0.043 0.044 0.033 0.032 0.028 0.031 0.032 0.025 0.022 0.021 0.020 0.019 0.016 0.016 0.012
   frequency squared 0.5; largest turn of a ring sphere off its outward axis 2.59e+00 rad; largest turn of a sphere outside the ring 3.14e+00 rad
b3_4.json: case R, slide-only, start 2.0, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 1777.16 after 177716 steps; absorbed by wall 2.48646; largest total-energy error 7.8e-06; 65.7 s
   start energy 2.489178; periods 200; mean energy held, by period: 1: 2.221697, 2: 1.738918, 5: 0.536841, 10: 0.235639, 20: 0.057893, 50: 0.002397, 100: 0.000196, 150: 0.000029, 200: 0.000011
   mean over period 200 / mean over period 50 = 0.00470; mean over period 200 / start = 0.00000
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (2.2e+00, 1.0e+00), 2: (2.8e+00, 1.3e+00), 5: (2.8e+00, 3.1e+00), 10: (2.8e+00, 3.1e+00), 20: (2.8e+00, 3.1e+00), 50: (2.8e+00, 3.1e+00), 100: (2.8e+00, 3.1e+00), 150: (2.8e+00, 3.1e+00), 200: (2.8e+00, 3.1e+00)
   mean energy held / start, periods 1 to 30: 0.893 0.699 0.281 0.185 0.216 0.202 0.162 0.146 0.124 0.095 0.102 0.078 0.076 0.052 0.039 0.027 0.032 0.023 0.021 0.023 0.020 0.020 0.019 0.016 0.016 0.014 0.014 0.011 0.010 0.008
   frequency squared 0.5; largest turn of a ring sphere off its outward axis 2.83e+00 rad; largest turn of a sphere outside the ring 3.14e+00 rad
b3_5.json: case R, full spring, start 0.1, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 1777.16 after 177716 steps; absorbed by wall 0.02096; largest total-energy error 1.2e-05; 65.2 s
   start energy 0.024822; periods 200; mean energy held, by period: 1: 0.024811, 2: 0.024748, 5: 0.024484, 10: 0.023339, 20: 0.018762, 50: 0.011852, 100: 0.007377, 150: 0.004058, 200: 0.003186
   mean over period 200 / mean over period 50 = 0.26877; mean over period 200 / start = 0.12834
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (1.0e-02, 7.0e-03), 2: (2.2e-02, 1.9e-02), 5: (7.3e-02, 6.6e-02), 10: (8.7e-02, 7.8e-02), 20: (1.0e-01, 8.5e-02), 50: (1.0e-01, 8.6e-02), 100: (1.0e-01, 8.6e-02), 150: (1.0e-01, 8.6e-02), 200: (1.0e-01, 8.6e-02)
   mean energy held / start, periods 1 to 30: 1.000 0.997 0.995 0.991 0.986 0.980 0.972 0.963 0.952 0.940 0.928 0.915 0.900 0.883 0.865 0.843 0.822 0.800 0.778 0.756 0.735 0.715 0.694 0.674 0.655 0.635 0.617 0.601 0.586 0.572
   frequency squared 0.5; largest turn of a ring sphere off its outward axis 1.01e-01 rad; largest turn of a sphere outside the ring 8.60e-02 rad
b3_6.json: case R, full spring, start 0.5, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 1777.16 after 177716 steps; absorbed by wall 0.58591; largest total-energy error 1.2e-05; 68.5 s
   start energy 0.602577; periods 200; mean energy held, by period: 1: 0.598313, 2: 0.578103, 5: 0.522518, 10: 0.426178, 20: 0.372247, 50: 0.242444, 100: 0.100047, 150: 0.036347, 200: 0.013206
   mean over period 200 / mean over period 50 = 0.05447; mean over period 200 / start = 0.02192
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (2.1e-01, 1.5e-01), 2: (2.6e-01, 2.6e-01), 5: (3.8e-01, 3.1e-01), 10: (4.3e-01, 3.1e-01), 20: (4.3e-01, 3.1e-01), 50: (4.3e-01, 3.1e-01), 100: (4.3e-01, 3.1e-01), 150: (4.3e-01, 3.1e-01), 200: (4.3e-01, 3.1e-01)
   mean energy held / start, periods 1 to 30: 0.993 0.959 0.941 0.912 0.867 0.809 0.769 0.744 0.725 0.707 0.713 0.713 0.710 0.706 0.692 0.680 0.653 0.647 0.627 0.618 0.609 0.613 0.616 0.614 0.608 0.594 0.579 0.563 0.548 0.526
   frequency squared 0.5; largest turn of a ring sphere off its outward axis 4.28e-01 rad; largest turn of a sphere outside the ring 3.14e-01 rad
b3_7.json: case R, full spring, start 1.0, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 1777.16 after 177716 steps; absorbed by wall 2.20671; largest total-energy error 1.3e-05; 65.6 s
   start energy 2.320218; periods 200; mean energy held, by period: 1: 2.290714, 2: 2.180442, 5: 1.789080, 10: 1.249777, 20: 0.906812, 50: 0.581101, 100: 0.296128, 150: 0.133438, 200: 0.071765
   mean over period 200 / mean over period 50 = 0.12350; mean over period 200 / start = 0.03093
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (4.1e-01, 3.0e-01), 2: (4.1e-01, 3.0e-01), 5: (4.6e-01, 4.1e-01), 10: (6.1e-01, 7.0e-01), 20: (6.1e-01, 7.0e-01), 50: (6.1e-01, 7.0e-01), 100: (6.1e-01, 7.0e-01), 150: (6.1e-01, 7.0e-01), 200: (6.1e-01, 7.0e-01)
   mean energy held / start, periods 1 to 30: 0.987 0.940 0.900 0.824 0.771 0.728 0.639 0.599 0.581 0.539 0.528 0.502 0.483 0.450 0.423 0.404 0.399 0.405 0.394 0.391 0.365 0.368 0.350 0.360 0.353 0.351 0.353 0.350 0.336 0.331
   frequency squared 0.5; largest turn of a ring sphere off its outward axis 6.10e-01 rad; largest turn of a sphere outside the ring 6.95e-01 rad
b3_8.json: case R, full spring, start 2.0, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 1777.16 after 177716 steps; absorbed by wall 8.11043; largest total-energy error 1.1e-05; 65.6 s
   start energy 8.129568; periods 200; mean energy held, by period: 1: 8.015262, 2: 7.076024, 5: 3.555705, 10: 2.267669, 20: 0.649403, 50: 0.075793, 100: 0.022270, 150: 0.010041, 200: 0.007218
   mean over period 200 / mean over period 50 = 0.09523; mean over period 200 / start = 0.00089
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (1.3e+00, 5.4e-01), 2: (1.4e+00, 6.4e-01), 5: (2.3e+00, 1.7e+00), 10: (2.3e+00, 1.7e+00), 20: (2.3e+00, 1.7e+00), 50: (2.3e+00, 1.7e+00), 100: (2.3e+00, 1.7e+00), 150: (2.3e+00, 1.7e+00), 200: (2.3e+00, 1.7e+00)
   mean energy held / start, periods 1 to 30: 0.986 0.870 0.759 0.561 0.437 0.384 0.341 0.287 0.279 0.279 0.228 0.193 0.155 0.138 0.108 0.113 0.073 0.091 0.095 0.080 0.054 0.055 0.056 0.045 0.030 0.029 0.029 0.022 0.019 0.021
   frequency squared 0.5; largest turn of a ring sphere off its outward axis 2.28e+00 rad; largest turn of a sphere outside the ring 1.71e+00 rad
b3_9.json: case R, slide-only, start 0.001, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 2513.28 after 251328 steps; absorbed by wall 0.00000; largest total-energy error 6.3e-06; 101.4 s
   start energy 0.000001; periods 200; mean energy held, by period: 1: 0.000001, 2: 0.000001, 5: 0.000001, 10: 0.000001, 20: 0.000001, 50: 0.000001, 100: 0.000001, 150: 0.000001, 200: 0.000001
   mean over period 200 / mean over period 50 = 0.99976; mean over period 200 / start = 0.99969
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (1.3e-06, 1.2e-06), 2: (3.4e-06, 3.5e-06), 5: (1.0e-05, 1.1e-05), 10: (1.3e-05, 1.3e-05), 20: (1.6e-05, 1.7e-05), 50: (2.5e-05, 2.5e-05), 100: (3.8e-05, 3.8e-05), 150: (5.1e-05, 5.0e-05), 200: (6.5e-05, 6.3e-05)
   mean energy held / start, periods 1 to 30: 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000
   frequency squared 0.25; largest turn of a ring sphere off its outward axis 6.47e-05 rad; largest turn of a sphere outside the ring 6.33e-05 rad
b3_10.json: case R, full spring, start 0.001, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 2513.28 after 251328 steps; absorbed by wall 0.00000; largest total-energy error 6.3e-06; 94.7 s
   start energy 0.000001; periods 200; mean energy held, by period: 1: 0.000001, 2: 0.000001, 5: 0.000001, 10: 0.000001, 20: 0.000001, 50: 0.000001, 100: 0.000001, 150: 0.000001, 200: 0.000001
   mean over period 200 / mean over period 50 = 0.99976; mean over period 200 / start = 0.99969
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (1.3e-06, 1.2e-06), 2: (3.4e-06, 3.5e-06), 5: (1.0e-05, 1.1e-05), 10: (1.3e-05, 1.3e-05), 20: (1.6e-05, 1.7e-05), 50: (2.5e-05, 2.5e-05), 100: (3.8e-05, 3.8e-05), 150: (5.1e-05, 5.0e-05), 200: (6.5e-05, 6.3e-05)
   mean energy held / start, periods 1 to 30: 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000
   frequency squared 0.25; largest turn of a ring sphere off its outward axis 6.47e-05 rad; largest turn of a sphere outside the ring 6.33e-05 rad
b3_11.json: case R, slide-only, start 0.001, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 1777.16 after 177716 steps; absorbed by wall 0.00000; largest total-energy error 1.2e-05; 74.8 s
   start energy 0.000002; periods 200; mean energy held, by period: 1: 0.000002, 2: 0.000002, 5: 0.000002, 10: 0.000002, 20: 0.000002, 50: 0.000002, 100: 0.000002, 150: 0.000002, 200: 0.000002
   mean over period 200 / mean over period 50 = 0.99999; mean over period 200 / start = 0.99998
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (1.1e-06, 7.1e-07), 2: (2.2e-06, 1.9e-06), 5: (7.7e-06, 7.4e-06), 10: (1.3e-05, 1.3e-05), 20: (1.4e-05, 1.4e-05), 50: (2.1e-05, 2.0e-05), 100: (3.0e-05, 3.0e-05), 150: (3.9e-05, 3.9e-05), 200: (4.8e-05, 4.8e-05)
   mean energy held / start, periods 1 to 30: 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000
   frequency squared 0.5; largest turn of a ring sphere off its outward axis 4.84e-05 rad; largest turn of a sphere outside the ring 4.79e-05 rad
b3_12.json: case R, full spring, start 0.001, block 4^3 (512 spheres, 64 undamped), step 0.01, wall on; ended t = 1777.16 after 177716 steps; absorbed by wall 0.00000; largest total-energy error 1.2e-05; 67.9 s
   start energy 0.000002; periods 200; mean energy held, by period: 1: 0.000002, 2: 0.000002, 5: 0.000002, 10: 0.000002, 20: 0.000002, 50: 0.000002, 100: 0.000002, 150: 0.000002, 200: 0.000002
   mean over period 200 / mean over period 50 = 0.99999; mean over period 200 / start = 0.99998
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (1.1e-06, 7.1e-07), 2: (2.2e-06, 1.9e-06), 5: (7.7e-06, 7.4e-06), 10: (1.3e-05, 1.3e-05), 20: (1.4e-05, 1.4e-05), 50: (2.1e-05, 2.0e-05), 100: (3.0e-05, 3.0e-05), 150: (3.9e-05, 3.9e-05), 200: (4.8e-05, 4.8e-05)
   mean energy held / start, periods 1 to 30: 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000 1.000
   frequency squared 0.5; largest turn of a ring sphere off its outward axis 4.84e-05 rad; largest turn of a sphere outside the ring 4.79e-05 rad
b4_5.json: case R, slide-only, start 0.5, block 4^3 (512 spheres, 64 undamped), step 0.005, wall on; ended t = 2513.275 after 502655 steps; absorbed by wall 0.29278; largest total-energy error 1.4e-06; 191.7 s
   start energy 0.293867; periods 200; mean energy held, by period: 1: 0.281392, 2: 0.186951, 5: 0.051459, 10: 0.009674, 20: 0.001907, 50: 0.000412, 100: 0.000314, 150: 0.000261, 200: 0.000183
   mean over period 200 / mean over period 50 = 0.44437; mean over period 200 / start = 0.00062
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (5.6e-01, 3.5e-01), 2: (7.8e-01, 8.4e-01), 5: (2.3e+00, 2.6e+00), 10: (2.8e+00, 3.0e+00), 20: (2.9e+00, 3.0e+00), 50: (2.9e+00, 3.0e+00), 100: (2.9e+00, 3.0e+00), 150: (2.9e+00, 3.0e+00), 200: (2.9e+00, 3.0e+00)
   mean energy held / start, periods 1 to 30: 0.958 0.636 0.366 0.212 0.175 0.133 0.086 0.068 0.046 0.033 0.021 0.019 0.015 0.015 0.017 0.015 0.012 0.011 0.008 0.006 0.005 0.006 0.006 0.006 0.005 0.004 0.003 0.003 0.002 0.003
   frequency squared 0.25; largest turn of a ring sphere off its outward axis 2.93e+00 rad; largest turn of a sphere outside the ring 3.02e+00 rad
b4_6.json: case R, slide-only, start 0.5, block 3^3 (216 spheres, 24 undamped), step 0.01, wall on; ended t = 2513.28 after 251328 steps; absorbed by wall 0.29380; largest total-energy error 5.8e-06; 58.6 s
   start energy 0.293867; periods 200; mean energy held, by period: 1: 0.281458, 2: 0.187960, 5: 0.054260, 10: 0.010138, 20: 0.003495, 50: 0.000545, 100: 0.000070, 150: 0.000027, 200: 0.000022
   mean over period 200 / mean over period 50 = 0.04125; mean over period 200 / start = 0.00008
   largest turn so far (ring sphere off its axis, outside sphere), by period: 1: (5.5e-01, 3.4e-01), 2: (7.4e-01, 7.5e-01), 5: (1.5e+00, 1.2e+00), 10: (1.5e+00, 1.2e+00), 20: (1.5e+00, 1.2e+00), 50: (1.5e+00, 1.2e+00), 100: (1.5e+00, 1.2e+00), 150: (1.5e+00, 1.2e+00), 200: (1.5e+00, 1.2e+00)
   mean energy held / start, periods 1 to 30: 0.958 0.640 0.416 0.255 0.185 0.094 0.066 0.055 0.042 0.034 0.033 0.029 0.022 0.019 0.018 0.015 0.014 0.014 0.013 0.012 0.011 0.010 0.010 0.008 0.008 0.008 0.007 0.006 0.006 0.006
   frequency squared 0.25; largest turn of a ring sphere off its outward axis 1.46e+00 rad; largest turn of a sphere outside the ring 1.16e+00 rad

$ python3 d4r_tip.py
V1 (every other sphere held, full spring, energy 2.0, 20 turns): largest tip angle 7.601052966628763e-07
b4_7 reproduces b1_9 of the first batch exactly: True
b4_8 reproduces b1_10 of the first batch exactly: True
b4_9 reproduces b1_5 of the first batch exactly: True
b4_10 reproduces b1_8 of the first batch exactly: True
b4_12 reproduces b1_4 of the first batch exactly: True
b4_13 reproduces b1_3 of the first batch exactly: True
b4_13: full spring start 3.0 block 4^3 (512 spheres) step 0.01: turns 59, stopped {'t': 189.25, 'turns_completed': 59}, largest tip 2.9003, absorbed 0.03097, energy error 1.9e-05
     tip now by turn: 10:2.7e-13 20:9.5e-11 30:3.5e-08 40:1.3e-05 50:4.6e-03
b4_12: full spring start 5.0 block 4^3 (512 spheres) step 0.01: turns 124, stopped {'t': 277.05, 'turns_completed': 124}, largest tip 2.8104, absorbed 0.01220, energy error 2.1e-05
     tip now by turn: 10:1.0e-14 20:1.5e-13 30:2.5e-12 40:4.3e-11 50:7.6e-10 60:1.3e-08 70:2.3e-07 80:4.0e-06 90:6.9e-05 100:1.2e-03 110:2.1e-02 120:3.1e-01
b4_9: full spring start 10.0 block 4^3 (512 spheres) step 0.01: turns 278, stopped {'t': 414.76, 'turns_completed': 278}, largest tip 2.9560, absorbed 0.00571, energy error 2.3e-05
     tip now by turn: 10:1.5e-15 20:6.6e-15 30:2.7e-14 40:1.0e-13 50:3.8e-13 60:1.3e-12 70:4.8e-12 80:1.7e-11 90:6.0e-11 100:2.2e-10 110:7.7e-10 120:2.7e-09 130:9.8e-09 140:3.5e-08 150:1.2e-07 160:4.5e-07 170:1.6e-06 180:5.6e-06 190:2.0e-05 200:7.1e-05 210:2.5e-04 220:9.1e-04 230:3.2e-03 240:1.1e-02 250:4.1e-02 260:1.4e-01 270:1.0e-01
b4_3: full spring start 10.0 block 4^3 (512 spheres) step 0.005: turns 276, stopped {'t': 411.84, 'turns_completed': 276}, largest tip 2.9422, absorbed 0.00572, energy error 5.7e-06
     tip now by turn: 10:6.8e-16 20:1.1e-14 30:4.1e-14 40:1.4e-13 50:5.0e-13 60:1.7e-12 70:6.2e-12 80:2.2e-11 90:7.8e-11 100:2.8e-10 110:9.9e-10 120:3.5e-09 130:1.3e-08 140:4.5e-08 150:1.6e-07 160:5.7e-07 170:2.0e-06 180:7.3e-06 190:2.6e-05 200:9.2e-05 210:3.3e-04 220:1.2e-03 230:4.2e-03 240:1.5e-02 250:5.2e-02 260:1.7e-01 270:3.0e-01
b4_4: full spring start 10.0 block 3^3 (216 spheres) step 0.01: turns 280, stopped {'t': 417.69, 'turns_completed': 280}, largest tip 2.9673, absorbed 0.00642, energy error 2.3e-05
     tip now by turn: 10:4.1e-16 20:7.3e-15 30:2.3e-14 40:8.3e-14 50:2.9e-13 60:1.0e-12 70:3.8e-12 80:1.3e-11 90:4.7e-11 100:1.7e-10 110:6.1e-10 120:2.2e-09 130:7.8e-09 140:2.7e-08 150:9.7e-08 160:3.5e-07 170:1.2e-06 180:4.4e-06 190:1.6e-05 200:5.6e-05 210:2.0e-04 220:7.2e-04 230:2.5e-03 240:9.0e-03 250:3.2e-02 260:1.1e-01 270:2.2e-01 280:2.0e+00
b4_10: slide-only start 1.5 block 4^3 (512 spheres) step 0.01: turns 300, stopped None, largest tip 1.8105, absorbed 0.39611, energy error 2.2e-05
     E(turn 300)/E(turn 100) = 0.86622; E(turn 300) = 1.06428; absorbed at turns 100, 200, 300: 0.16507, 0.35079, 0.39611; rate over turn 300: 1.36801
     tip now by turn: 10:9.8e-15 20:1.1e-13 30:2.0e-12 40:3.9e-11 50:7.2e-10 60:1.5e-08 70:3.2e-07 80:7.6e-06 90:1.8e-04 100:4.1e-03 110:1.0e-01 120:1.4e+00 130:1.5e+00 140:1.5e+00 150:1.6e+00 160:1.6e+00 170:1.6e+00 180:1.6e+00 190:1.6e+00 200:1.7e+00 210:1.6e+00 220:1.6e+00 230:1.6e+00 240:1.6e+00 250:1.7e+00 260:1.6e+00 270:1.6e+00 280:1.6e+00 290:1.6e+00 300:1.6e+00
b4_7: slide-only start 3.0 block 4^3 (512 spheres) step 0.01: turns 300, stopped None, largest tip 0.0006, absorbed 0.02069, energy error 2.5e-05
     E(turn 300)/E(turn 100) = 1.00024; E(turn 300) = 2.95889; absorbed at turns 100, 200, 300: 0.02055, 0.02067, 0.02069; rate over turn 300: 2.34822
     tip now by turn: 10:5.6e-15 20:6.3e-15 30:9.3e-15 40:3.7e-14 50:8.1e-14 60:1.7e-13 70:4.4e-13 80:1.1e-12 90:2.6e-12 100:6.5e-12 110:1.6e-11 120:4.0e-11 130:1.0e-10 140:2.5e-10 150:6.3e-10 160:1.6e-09 170:3.9e-09 180:9.8e-09 190:2.4e-08 200:6.1e-08 210:1.5e-07 220:3.8e-07 230:9.4e-07 240:2.4e-06 250:5.9e-06 260:1.5e-05 270:3.7e-05 280:9.2e-05 290:2.3e-04 300:5.7e-04
b4_11: slide-only start 3.0 block 4^3 (512 spheres) step 0.005: turns 300, stopped None, largest tip 0.0009, absorbed 0.02069, energy error 6.3e-06
     E(turn 300)/E(turn 100) = 1.00024; E(turn 300) = 2.95889; absorbed at turns 100, 200, 300: 0.02055, 0.02068, 0.02069; rate over turn 300: 2.34821
     tip now by turn: 10:7.6e-15 20:6.9e-15 30:2.3e-14 40:5.9e-14 50:9.8e-14 60:2.5e-13 70:6.9e-13 80:1.6e-12 90:4.2e-12 100:1.0e-11 110:2.6e-11 120:6.5e-11 130:1.6e-10 140:4.0e-10 150:1.0e-09 160:2.5e-09 170:6.3e-09 180:1.6e-08 190:3.9e-08 200:9.7e-08 210:2.4e-07 220:6.1e-07 230:1.5e-06 240:3.8e-06 250:9.4e-06 260:2.4e-05 270:5.9e-05 280:1.5e-04 290:3.7e-04 300:9.1e-04
b4_14: slide-only start 3.0 block 3^3 (216 spheres) step 0.01: turns 300, stopped None, largest tip 0.0000, absorbed 0.02070, energy error 2.5e-05
     E(turn 300)/E(turn 100) = 0.99943; E(turn 300) = 2.95891; absorbed at turns 100, 200, 300: 0.02056, 0.02069, 0.02070; rate over turn 300: 2.34823
     tip now by turn: 10:2.8e-15 20:1.1e-14 30:2.9e-14 40:8.1e-14 50:1.3e-13 60:2.5e-13 70:5.3e-13 80:1.0e-12 90:2.0e-12 100:3.8e-12 110:7.4e-12 120:1.5e-11 130:2.9e-11 140:5.6e-11 150:1.1e-10 160:2.2e-10 170:4.2e-10 180:8.3e-10 190:1.6e-09 200:3.2e-09 210:6.3e-09 220:1.2e-08 230:2.4e-08 240:4.7e-08 250:9.3e-08 260:1.8e-07 270:3.6e-07 280:7.1e-07 290:1.4e-06 300:2.7e-06
b4_8: slide-only start 6.0 block 4^3 (512 spheres) step 0.01: turns 300, stopped None, largest tip 0.0000, absorbed 0.00882, energy error 2.5e-05
     E(turn 300)/E(turn 100) = 0.99999; E(turn 300) = 5.98232; absorbed at turns 100, 200, 300: 0.00870, 0.00882, 0.00882; rate over turn 300: 3.40247
     tip now by turn: 10:1.4e-15 20:1.1e-15 30:4.1e-15 40:7.8e-15 50:1.8e-14 60:2.5e-14 70:2.7e-14 80:2.4e-14 90:2.7e-14 100:3.9e-14 110:5.9e-14 120:9.0e-14 130:1.1e-13 140:1.3e-13 150:1.5e-13 160:1.9e-13 170:2.5e-13 180:3.3e-13 190:4.3e-13 200:5.4e-13 210:6.8e-13 220:8.4e-13 230:1.1e-12 240:1.3e-12 250:1.7e-12 260:2.1e-12 270:2.6e-12 280:3.2e-12 290:4.0e-12 300:5.0e-12
b4_1: slide-only start 6.0 block 4^3 (512 spheres) step 0.005: turns 300, stopped None, largest tip 0.0000, absorbed 0.00882, energy error 6.4e-06
     E(turn 300)/E(turn 100) = 0.99999; E(turn 300) = 5.98232; absorbed at turns 100, 200, 300: 0.00870, 0.00882, 0.00882; rate over turn 300: 3.40245
     tip now by turn: 10:1.7e-15 20:3.2e-15 30:1.1e-14 40:1.6e-14 50:1.2e-14 60:5.2e-15 70:1.0e-15 80:1.1e-14 90:2.8e-14 100:3.9e-14 110:4.8e-14 120:4.9e-14 130:3.9e-14 140:5.1e-14 150:8.4e-14 160:1.1e-13 170:1.4e-13 180:1.6e-13 190:2.0e-13 200:2.6e-13 210:3.4e-13 220:4.3e-13 230:5.3e-13 240:6.4e-13 250:8.0e-13 260:1.0e-12 270:1.3e-12 280:1.6e-12 290:2.0e-12 300:2.5e-12
b4_2: slide-only start 6.0 block 3^3 (216 spheres) step 0.01: turns 300, stopped None, largest tip 0.0000, absorbed 0.00883, energy error 2.5e-05
     E(turn 300)/E(turn 100) = 1.00024; E(turn 300) = 5.98231; absorbed at turns 100, 200, 300: 0.00866, 0.00882, 0.00883; rate over turn 300: 3.40247
     tip now by turn: 10:4.4e-16 20:1.2e-15 30:4.7e-15 40:4.1e-15 50:1.5e-15 60:3.1e-15 70:2.1e-15 80:5.5e-15 90:6.9e-15 100:1.3e-14 110:1.9e-14 120:3.2e-14 130:3.9e-14 140:3.3e-14 150:2.1e-14 160:7.9e-15 170:2.8e-14 180:5.4e-14 190:7.7e-14 200:9.1e-14 210:1.0e-13 220:1.0e-13 230:1.0e-13 240:1.2e-13 250:1.7e-13 260:2.2e-13 270:2.7e-13 280:3.2e-13 290:3.8e-13 300:4.4e-13

b4_13: full spring start  3.0  block 4^3  step 0.01: turns 10 to 50: mean rate 2.0277; tip grows by e every    1.7 turns (0.1902 per unit time; times rate 0.386; times rate squared 0.782); tip at turn 50 = 4.6e-03; line reaches 0.1 rad at turn     55
b4_12: full spring start  5.0  block 4^3  step 0.01: turns 20 to 110: mean rate 2.8871; tip grows by e every    3.5 turns (0.1311 per unit time; times rate 0.379; times rate squared 1.093); tip at turn 110 = 2.1e-02; line reaches 0.1 rad at turn    116
b4_9: full spring start 10.0  block 4^3  step 0.01: turns 30 to 250: mean rate 4.2927; tip grows by e every    7.9 turns (0.0869 per unit time; times rate 0.373; times rate squared 1.601); tip at turn 250 = 4.1e-02; line reaches 0.1 rad at turn    257
b4_3: full spring start 10.0  block 4^3  step 0.005: turns 30 to 250: mean rate 4.2927; tip grows by e every    7.9 turns (0.0867 per unit time; times rate 0.372; times rate squared 1.597); tip at turn 250 = 5.2e-02; line reaches 0.1 rad at turn    255
b4_4: full spring start 10.0  block 3^3  step 0.01: turns 30 to 250: mean rate 4.2927; tip grows by e every    7.9 turns (0.0868 per unit time; times rate 0.373; times rate squared 1.600); tip at turn 250 = 3.2e-02; line reaches 0.1 rad at turn    259
b4_10: slide-only  start  1.5  block 4^3  step 0.01: turns 20 to 100: mean rate 1.4609; tip grows by e every    3.3 turns (0.0709 per unit time; times rate 0.104; times rate squared 0.151); tip at turn 100 = 4.1e-03; line reaches 0.1 rad at turn    111
b4_7: slide-only  start  3.0  block 4^3  step 0.01: turns 50 to 300: mean rate 2.3482; tip grows by e every   11.0 turns (0.0341 per unit time; times rate 0.080; times rate squared 0.188); tip at turn 300 = 5.7e-04; line reaches 0.1 rad at turn    357
b4_11: slide-only  start  3.0  block 4^3  step 0.005: turns 50 to 300: mean rate 2.3482; tip grows by e every   10.9 turns (0.0342 per unit time; times rate 0.080; times rate squared 0.189); tip at turn 300 = 9.1e-04; line reaches 0.1 rad at turn    351
b4_14: slide-only  start  3.0  block 3^3  step 0.01: turns 50 to 300: mean rate 2.3482; tip grows by e every   14.8 turns (0.0252 per unit time; times rate 0.059; times rate squared 0.139); tip at turn 300 = 2.7e-06; line reaches 0.1 rad at turn    456
b4_8: slide-only  start  6.0  block 4^3  step 0.01: turns 110 to 300: mean rate 3.4025; tip grows by e every   43.5 turns (0.0124 per unit time; times rate 0.042; times rate squared 0.144); tip at turn 300 = 5.0e-12; line reaches 0.1 rad at turn   1330
b4_1: slide-only  start  6.0  block 4^3  step 0.005: turns 150 to 300: mean rate 3.4024; tip grows by e every   44.4 turns (0.0122 per unit time; times rate 0.042; times rate squared 0.141); tip at turn 300 = 2.5e-12; line reaches 0.1 rad at turn   1383
b4_2: slide-only  start  6.0  block 3^3  step 0.01: turns 200 to 300: mean rate 3.4025; tip grows by e every   57.5 turns (0.0094 per unit time; times rate 0.032; times rate squared 0.109); tip at turn 300 = 4.4e-13; line reaches 0.1 rad at turn   1804
```
