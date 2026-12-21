# Derivation 4 — existence of a turning lock: a time-periodic pattern that does not leak — PREREG (paper part)

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Algebra on paper and linear algebra on
matrices of at most 36 by 24. No engine code, no time-stepped simulation, no KB or manuscript
edit, no claim minted, no matrix row, no status changed.

**What this is.** The frozen part of derivation 4 of the program in
`research/2026-12-21_spherical-voxel-derivation-program_note.md`, committed before it is
computed. The result goes in a separate note in a later commit.

**Standing.** *Grant* (2026-12-21) chose to go on with the single-handed srs gear model as a
provisional medium that carries its three open debts. Derivations 1 to 3 did not pass on it.
The program note said that nothing after them is meaningful until they pass. This derivation
is therefore limited to one question that can still be asked of the medium as it stands:
whether it can hold a lock at all, and if not, what is missing.

**Scope: the paper part only.** The program note says item 4 "may reach" the point where a
time-stepped calculation is needed, and that such a calculation needs Grant's GO. This note
goes as far as paper and small matrices allow and stops there. Its possible outcomes include
"open, needs a run".

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 1. Claim

As approved: "Existence of a turning lock. Find a time-periodic, non-leaking solution, which
the static theorem doesn't forbid. Its energy sets the electron mass as a calibration."

## 2. Model (frozen)

**M1. The medium.** The gear medium of derivation 1: spheres of diameter $d$ and inertia $I$
on one srs net, centres held, twist and roll free, slide stiffness $k_t$. Three readings of
the slide spring, as in derivation 2: rolling (G0), marked points with a slide-only spring
(G1a), marked points with a full spring (G1b). All three have the same equations for small
turns.

**M2. No added law.**

**M3. What a lock is.** A solution of the full equations, not the small-turn ones, with every
sphere free, that is periodic in time, has a finite energy held in a finite region, and sends
no energy away.

**M4. Candidates.**

| | Reading | Object |
|---|---|---|
| C0 | G0 | A confined vibration of the medium. G0 is exactly linear (derivation 2), so this exists only if one of the medium's frequency branches is flat: the same frequency at every wave vector |
| C1 | G1a, G1b | **A swinging sphere.** One sphere swinging to and fro about the axis normal to the plane of its three contacts, without going over the top |
| C2 | G1a, G1b | **A turning sphere.** The same sphere going round and round about that axis in whole turns |

Objects made of several spheres, and other axes, are not examined here.

**M5. Two levels.** *Neighbours held:* the three neighbours of the sphere are fixed in their
rest positions. This is an exact problem for one sphere and is solved on paper. *Neighbours
free:* only the first-order condition for not leaking is examined, by comparing the
frequencies at which the sphere pushes its neighbours with the frequencies of the medium's
travelling waves. Whether the solution survives with every sphere free is not decided in
this note.

## 3. Method (frozen)

**(a) The medium's frequencies.** The 24 branches of the small-turn equations in the
eight-sphere cubic cell, on a grid of wave vectors and along [100], [110], [111]. The highest
frequency $\omega_{max}$. Any gap. Whether any branch is flat (the same frequency, to
$10^{-9}$, at every wave vector sampled).

**(b) One sphere, neighbours held.** The exact energy as a function of its orientation, for
G1a and G1b. Whether the torque stays on the axis when the sphere is turned about the axis
normal to the plane of its contacts. The energy as a function of the angle $\alpha$ about that
axis: its period, its barrier, the frequency of small swings, and the relation between
energy and period for swinging and for turning.

**(c) The leak condition at first order.** The frequencies present in the push of a swinging
or turning sphere on its neighbours. The range of rates for which none of them lies inside
the band of (a). The least energy in that range, in units $k_t d^2$ and $Ic^2/d^2$, and the
angular momentum.

**(d) What is left undecided,** stated plainly.

## 4. Pass tests (frozen)

- K1: "K1 exists: an exact solution of the full equations with every sphere free, periodic in time"
- K2: "K2 confined: its energy is finite and held within a finite region"
- K3: "K3 does not leak: no multiple of its frequency equals a frequency of a travelling wave of the medium, or its coupling to those waves vanishes exactly"
- K4: "K4 turns: it carries angular momentum, which reverses when time is reversed"
- K5: "K5 one energy: its energy is a fixed multiple of k_t d^2, with no free amplitude"
- Overall: "PASS if K1 to K5 hold for one candidate with no added law, shown on paper; OPEN, NEEDS A RUN if a candidate meets K3 and K4 with its neighbours held and K1 and K2 cannot be decided without integrating the full equations in time; FAIL if no candidate meets K3 with its neighbours held"

K5 is recorded for every candidate whatever the overall outcome.

## 5. What the result is held against

*Measured, retrieved today (from a stored copy of the abstract).* The electron's mean life is
longer than $6.6\times10^{28}$ years at 90% confidence, from the search for its decay to a
neutrino and a photon (Borexino Collaboration, arXiv:1509.01223, Phys. Rev. Lett. 115, 231802).
*Standard.* An electron at rest does not radiate. Its mass has one value.

*Standard, retrieved today (abstract).* In lattices with nonlinear springs, confined
time-periodic vibrations (discrete breathers) are known, and their energies "have a positive
lower bound if the lattice dimension" is at or above a critical value (Flach, Kladko and
MacKay, Phys. Rev. Lett. 78, 1207 (1997), arXiv:patt-sol/9701003). *From memory, not
retrieved today:* such a vibration persists when its frequency and all its multiples lie
outside the band of the lattice's waves (MacKay and Aubry 1994); the turning kind, in lattices
of coupled rotors, is called a rotobreather (Takeno and Peyrard 1996).

## 6. What is expected, written before computing (mine)

- **E1.** G0 has no flat branch at a frequency above zero, so C0 does not exist. I am not
  confident of this: balanced frames are known for flat branches. In any case an exactly
  linear medium allows every amplitude, so K5 would fail for C0.
- **E2.** With neighbours held, the torque stays on the axis by the three-fold symmetry of
  the contacts. For G1b the energy is $\tfrac34 k_t d^2(1-\cos\alpha)$: exactly a pendulum,
  with barrier $\tfrac32 k_t d^2$ at half a turn. For G1a it is
  $\tfrac38 k_t d^2\sin^2\alpha$: barrier $\tfrac38 k_t d^2$ at a quarter turn, and a second
  rest position at half a turn. Small swings in both: $\omega_0^2 = \tfrac34 k_t d^2/I$.
- **E3.** The band runs from zero up to $\omega_{max}$ with
  $\tfrac34 \le \omega_{max}^2 I/k_t d^2 \le \tfrac32$, and has no gap at the bottom.
- **E4.** A swinging sphere has a frequency at or below $\omega_0$, inside the band. It
  leaks. C1 fails K3.
- **E5.** A turning sphere can turn faster than $\omega_{max}$. Then every frequency in its
  push lies above the band and K3 holds at first order. It carries angular momentum, so K4
  holds. Its rate is free above the threshold, so K5 fails; but there is a least energy, of
  order $k_t d^2$, that is, some tens of $Ic^2/d^2$.
- **E6.** Overall: OPEN, NEEDS A RUN, on the turning sphere in G1; FAIL for G0.

**What the outcomes would mean, stated in advance.** If E4 and E5 hold, the candidates that
do not leak are exactly the ones in which a sphere makes whole turns. That would bear on
item 10 of the program (why only whole turns detach) and on *Grant's* question of
2026-12-21, "There must be a minimum energy required to reach another voxel? Is that the
quanta?". It would not by itself give one mass: a family with a least energy is not a single
value.
