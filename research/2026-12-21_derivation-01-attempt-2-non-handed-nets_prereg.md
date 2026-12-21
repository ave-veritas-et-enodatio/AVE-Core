# Derivation 1, attempt 2 — does the two-wave result survive on a net that is not handed? — PREREG

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Linear algebra on small matrices only. No
engine code, no time-stepped simulation, no KB or manuscript edit, no claim minted, no matrix
row, no status changed.

**What this is.** The frozen part of a second attempt at derivation 1, committed before it is
computed. Attempt 1 failed
(`research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`). Its near miss was
the rotation-only gear model on the srs net, which failed first on handedness.

**Status of the choice.** Which assumption to change after attempt 1 is Grant's choice and has
been put to him. This attempt is the option recommended to him, started while the choice is
with him. It changes one thing only, the net. If he chooses otherwise, this stays on the
branch as a side result and is not the program's attempt 2.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 1. Claim

The claim of derivation 1, unchanged: "Wave equation of the two-layer sphere medium. Get c and
the impedance from contact stiffness and voxel inertia. Pass means exactly two sideways
polarizations, no push-pull light wave, and the same speed in every direction."

The question of this attempt: does the two-wave, curl-only result that attempt 1 found on srs
survive on a three-contact arrangement that is not handed?

## 2. Model (frozen)

**M1.** The contact law, the method and the units of attempt 1, unchanged
(`research/2026-12-21_derivation-01-small-signal-wave-equation_prereg.md` §2 M3, §3).

**M2.** Rotation layer alone: centres held, rotations free. Twist and roll free
($k_w = k_r = 0$). $k_t = 1$; $\beta$ = 1/10 and 1/6. No spin. This is the one case in which
attempt 1 found two waves.

**M3. Arrangements.**

| | Arrangement | Geometry (contact length 1) |
|---|---|---|
| (a) | **ths**, the second three-contact net with ten-sided rings | lattice vectors $(\sqrt3,0,0)$, $(0,\sqrt3,0)$, $(\tfrac{\sqrt3}{2},\tfrac{\sqrt3}{2},3)$; spheres at $(0,0,0)$, $(\tfrac{\sqrt3}{2},0,-\tfrac12)$, $(0,0,1)$, $(0,\tfrac{\sqrt3}{2},\tfrac32)$ |
| (b) | the mirror image of srs, alone | srs of attempt 1 with every position reversed in sign |
| (c) | srs and its mirror image together, interpenetrating | both sets of positions in one cell |

Checked before freezing (geometry only, no wave computed): in (a) every sphere has three
contacts at 120° in one plane, the next distance is $\sqrt3$, and the net equals its own
mirror image, so it is not handed; it is tetragonal, not cubic. In (c) the nearest distance
between a sphere of one net and a sphere of the other is 1.2247 contact lengths, so the two
nets do not touch and no contact joins them.

## 3. Method (frozen)

As attempt 1: scan an 8 by 8 by 8 grid of wave vectors for zero frequency; expand to second
order about the point where neighbours turn opposite ways; 203 directions (the three axes
[100], [110], [111] and 200 random, same seed), with [001] added for (a). Handedness by direct
diagonalization at $kd$ = 0.02, 0.01, 0.005 along [100], [111], and [001] for (a).

## 4. Pass tests (frozen; T1 to T5 are those of attempt 1, word for word)

- T1: "T1 count: in every sampled direction, exactly two branches have frequency going to zero in proportion to |k| as k goes to zero"
- T2: "T2 sideways: each of those two branches has its displacement (variant R: its rotation axis) perpendicular to k, with the squared along-k fraction below 1e-6"
- T3: "T3 no push-pull: no third branch travels at a finite speed as k goes to zero; a third branch at any finite speed is a fail"
- T4: "T4 isotropy: the two speeds are equal to each other and the same in all sampled directions to a relative 1e-9 at leading order in k"
- T5: "T5 handedness: along [100] and [111] the two circular waves have the same speed, with |g| below 1e-6 where (w_plus - w_minus)/w_mean = g k d"
- Overall: "PASS if T1 to T5 all hold for one of the arrangements (a), (b), (c) with centres held and twist and roll free; FAIL otherwise"

A pass here would still be in the class that attempt 1's rule calls a way out, because the
centres are held. It would remove the handedness failure and leave the other two.

## 5. What is expected, written before computing (mine)

- **E1.** ths: in every direction two travelling branches and one that does not travel, if
  what made the curl-only energy on srs is the balance of three rolling conditions against
  three rotational freedoms per sphere. ths has the same balance.
- **E2.** ths is tetragonal, so the two speeds are expected to depend on direction. T4 is
  expected to FAIL on ths.
- **E3.** ths: $g = 0$.
- **E4.** Mirror image of srs: the same two waves with $g$ reversed in sign, $-0.1768$ along
  [100] and $-0.2946$ along [111].
- **E5.** The pair: four travelling branches, two from each net, since nothing joins them. T1
  is expected to FAIL with four.

**What the outcomes would mean, stated in advance.** If E1 to E5 all hold, then in this family
two waves come with three contacts per sphere, the same speed in every direction needs cubic
symmetry, and the one three-contact net of cubic symmetry is handed (from memory: srs is the
only three-contact net with cubic symmetry in which all spheres and all contacts are alike).
The family would then have no arrangement that passes T1 to T5, short of a rule that joins a
net to its mirror image, which pair contacts between spheres of one size do not supply. If
instead ths turned out the same in every direction, it would pass T1 to T5 with centres held.
