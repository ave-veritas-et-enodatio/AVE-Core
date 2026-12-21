# Derivation 4, run part — does a turning sphere or the ring vibration hold with every sphere free? — PREREG

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** standalone time-stepped calculation on at most 512 spheres, hypothesis level.
A single script with numpy. Not the engine: no engine code is imported, called or changed. No
KB or manuscript edit, no claim minted, no matrix row, no status changed.

**What this is.** The frozen part of the run that the paper part of derivation 4 left open
(`research/2026-12-21_derivation-04-turning-lock_result.md` §6), committed before anything is
run. The result goes in a separate note in a later commit.

**Grant's GO.** *Grant* (2026-12-21, on the choice put to him after the paper part): he chose
the option "Run it once, off the engine", described to him as a standalone script of a few
hundred spheres, not the engine, with its pass tests frozen first. This note is that freeze.
The GO covers this one run. A change of assumption after the result is seen would be a new
attempt and would need his word again.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 1. Claim

As approved for derivation 4: "Existence of a turning lock. Find a time-periodic, non-leaking
solution, which the static theorem doesn't forbid. Its energy sets the electron mass as a
calibration." This part asks two things: whether a sphere turning in whole turns keeps
turning and keeps its energy when every sphere is free, and whether the ten-sphere ring
vibration survives at large amplitude with marked points.

## 2. Model (frozen)

**R1. The block.** $4^3$ cubic cells of srs, 512 spheres, periodic walls, centres held. Each
sphere is a rigid body with the same inertia $I$ about every axis and an orientation $R_i$.

**R2. The contact.** Marked points, as in derivation 2. At a contact from sphere $i$ to
sphere $j$ with direction $n$: $s = d\,n - \tfrac{d}{2}(R_i + R_j)\,n$. Full spring (G1b):
energy $\tfrac12 k_t|s|^2$. Slide-only spring (G1a): energy
$\tfrac12 k_t|s - n\,(n\cdot s)|^2$. With $F$ equal to $s$ (G1b) or its part perpendicular to
$n$ (G1a), the torque on $i$ is $\tfrac{d}{2}k_t\,(R_i n)\times F$ and on $j$ is
$\tfrac{d}{2}k_t\,(R_j n)\times F$.

**R3. Motion.** $I\,\dot\omega_i = $ torque, $\dot R_i = [\omega_i]_\times R_i$. No added law
inside the block.

**R4. The wall.** Spheres farther than $3.5\,d$ from the centre of the object (shortest
distance across the periodic walls) carry a damping torque $-g(r)\,I\,\omega$, with
$g = 0.5\,[(r - 3.5)/2]^2$ up to $r = 5.5\,d$ and $0.5$ beyond, in units $\sqrt{k_t/I}$. Its
only purpose is to absorb waves that leave, so that they do not come back through the
periodic walls. It is a numerical device, not part of the medium. The energy it removes is
recorded.

**R5. Units.** $d = k_t = I = 1$. Top of the band of travelling waves: $\sqrt{8/7} = 1.069$.

## 3. Method (frozen)

**Integrator.** Velocity Verlet on $(\omega, R)$, with the exact rotation
$\exp(\Delta t\,[\omega]_\times)$ for the orientation step. Step $\Delta t = 0.01$.

**Validation, done first and reported whatever it shows.**
- V1. One sphere with every other sphere held, full spring, energy 2.0: the mean rate of
  turning must equal the pendulum value of the paper part, 1.456791, to a relative $10^{-4}$.
- V2. Every sphere free, wall damping off, one sphere started at kinetic energy 3.0, full
  spring, 50 turns: total energy steady to a relative $10^{-5}$.

**Cases.**
- **T, turning sphere.** Everything at rest in the reference state; one sphere given an
  angular velocity about the axis normal to the plane of its contacts. Starting kinetic
  energies in units $k_t d^2$: full spring 1.7, 2, 3, 5, 10; slide-only spring 0.5, 0.8, 1.5,
  3, 6. Each runs for 300 whole turns, or until the sphere's rate about that axis changes
  sign, or to a time of 4000, whichever comes first.
- **S, swinging control.** Full spring, starting kinetic energy 0.75 (half the barrier). Runs
  for 100 periods of the pendulum at that energy (period 8.564).
- **R, ring.** The ring pattern of the paper part on one ten-sphere ring: each ring sphere
  turned about its outward contact by the angle amplitude times its sign in the pattern, all
  at rest. Amplitudes 0.1, 0.5, 1.0, 2.0 rad; both frequencies ($\omega^2 = 1/4$ and $1/2$);
  both readings. Each runs for 200 periods of the small-turn vibration.

**Read-outs.** The energy held in the object: for cases T and S, the sphere's kinetic energy
plus the energy of its three contacts; for case R, the kinetic energy of the ten ring spheres
plus the energy of their twenty contacts. The energy removed by the wall. Whole turns
completed. The angle between the direction, fixed in the sphere, that starts along the turning
axis and that starting axis. For the ring, the largest turn of a ring sphere away from its
outward axis, and the largest turn of any sphere outside the ring.

**Repeats that test the numerics.** The two turning cases that do best (highest energy kept
at the end, one for each reading) and the ring case at 0.5 rad, $\omega^2 = 1/4$, slide-only,
are repeated with the step halved and with a block of $3^3$ cells (216 spheres; wall from
$2.6\,d$, full strength from $4.1\,d$).

## 4. Pass tests (frozen)

- T1: "T1 keeps turning: the sphere completes 300 whole turns without its rate about the starting axis changing sign"
- T2: "T2 holds its energy: the energy held in the sphere and its three contacts at the end of turn 300 is at least 0.98 of its value at the end of turn 100"
- T3: "T3 does not tip: the direction fixed in the sphere that starts along the turning axis stays within 0.1 rad of that axis for all 300 turns"
- T4: "T4 control leaks: the swinging sphere of case S holds less than half its starting energy after 100 periods"
- Q1: "Q1 ring holds: the energy held in the ten ring spheres and their twenty contacts, averaged over period 200, is at least 0.985 of its average over period 50"
- Overall: "LOCK CANDIDATE STANDS if T1, T2 and T3 hold for at least one starting energy in at least one reading; NO LOCK if for every starting energy the sphere stops turning before turn 300 or fails T2 by holding less than 0.8; otherwise LEAKS SLOWLY, with the rate recorded"

T2 allows a loss of $10^{-4}$ of the energy per turn. A run cannot prove that an exact
solution exists. It can show a leak, or bound one. The electron's measured life
(longer than $6.6\times10^{28}$ years; frozen note of the paper part, §5) asks for no leak
at all, which no run can show.

## 5. What is expected, written before running (mine)

- **X1.** Start-up loss. A bare spinning sphere among neighbours at rest is not the settled
  motion. I expect it to shed between a few per cent and a few tens of per cent of its energy
  in the first turns. This is why T2 starts at turn 100.
- **X2.** Full spring: the sphere tips at the lower starting energies, because the stiffness
  against tipping is negative over the far half of each turn and the sphere lingers there. I
  do not know what happens at 5 and 10.
- **X3.** Slide-only spring: no tipping. At the lowest starting energies (0.5, 0.8) the
  start-up loss takes the rate below the top of the band and the sphere stops turning. At 3
  and 6 the neighbours are pushed far above the band and move little, and I expect T1 to T3
  to hold. Low confidence.
- **X4.** The swinging control loses more than half its energy well within 100 periods.
- **X5.** The ring holds at 0.1 rad in both readings. At 1 and 2 rad it leaks, because its
  frequency lies inside the band and the marked-point spring is not linear. I do not know
  about 0.5 rad.
- **X6.** Overall: LOCK CANDIDATE STANDS, on the slide-only reading at the higher energies.
  Low confidence; LEAKS SLOWLY would not surprise me.

**What the outcomes would mean, stated in advance.** If a candidate stands, it is a family
with a free rate, not one mass, and it is pinned to its site: the paper part's limits remain.
If none stands, the gear medium with marked points has no single-sphere lock, and the only
confined motion found in this medium is the ring vibration of the rolling reading, which
rocks and does not turn.
