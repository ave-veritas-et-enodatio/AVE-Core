# The lock and its mass on the one-number-per-contact medium: one unit of count — PREREG

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Linear algebra on small matrices, sums
over wave vectors, and single linear solves on blocks of at most a few thousand contacts. No
engine code, no time-stepped simulation, no relaxation by repeated steps, no KB or manuscript
edit, no claim minted, no matrix row, no status changed.

**What this is.** The frozen part of a new attempt at derivation 4 (the lock), with the
parts of derivation 5 that can be read off at rest (can it move freely, what does it weigh),
on the medium of
`research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`. It is committed
before anything is computed. The result goes in a separate note in a later commit.

**Grant's choice.** *Grant* (2026-12-21), on the choice put to him after that result: he
chose "The lock and its mass". The text of that option: "On paper I take one unit of count
as the lock and work out its energy, its stability and how it moves, keeping my two
assumptions as provisional. Frozen note first, no runs." The two assumptions are M2 (no
sphere has a preferred zero for its pattern) and P (the number is an angle) of the earlier
frozen note. Both stay mine and provisional.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 1. Claim

One unit of count, sitting in one cell of the medium, is a lock: a state of least energy
with every number free, stable, with one energy and nothing adjustable. And it is a
particle: it can pass from cell to cell without an energy barrier, and its energy is the
electron's rest energy for a contact length that the measurements allow.

The first sentence is tested by L1 to L5, the second by U1 and U2.

## 2. Model (frozen)

**The medium.** M0 to M3 and P of
`research/2026-12-21_contact-pattern-medium-wave-and-charge-count_prereg.md`, unchanged: the
srs net, one real number per contact, no preferred zero on a sphere, energy
$\tfrac12\rho\sum\dot a^2$ over contacts and, for each ten-ring,
$\tfrac12\kappa\,(\text{ring sum} - 2\pi m)^2$ with $m$ the whole number that makes it least.
The count in a cell is the sum of the $m$ of its three rings, outward (reading S).

**The object.** One cell holds a count of one. Every other cell within reach holds none.
Units $d = \kappa = \rho = 1$.

**What is not in the model.** A ring energy that is smooth through half a turn (a cosine,
say). With the energy above, the force on a ring jumps at half a turn. A smooth form is a
different assumption and would need a relaxation by repeated steps; it is not attempted
here and would be put to Grant first.

## 3. Method (frozen)

1. **Field and energy of one unit.** On the unbounded net, from the 4 by 4 matrix of the
   net of cells summed over grids of $48^3$ and $96^3$ wave vectors, extrapolated in the
   grid size as in the earlier result. The field on a ring is $2\pi$ times the difference of
   the potential between the two cells it separates. Read out: the energy; the field on the
   three rings of the unit's own cell; the share of the energy on those three rings and
   within one and two further steps of the net of cells; the energy outside radius $R$,
   taken as the total less the part on rings whose middles lie within $R$ of the unit's
   cell, for $R$ = 8, 10, 12, 14, 16 $d$.
2. **Stability.** Against small changes: the matrix of second derivatives of the energy
   with the whole numbers fixed. Against a ring gaining or losing a turn: the largest ring
   field, which must stay under half a turn.
3. **Stepping to the next cell.** The least energy with the field on the ring shared with a
   neighbouring cell held at a value $s$, for $s$ from its value at rest up to half a turn,
   where the unit is half way. On paper for the unbounded net, from the share of each ring
   in the moving patterns; and by linear solves with one constraint on the corpus's $4^3$
   block with an opposite unit as far away as the block allows.
4. **Motions of its own.** Whether the unit has any vibration that the bare medium does not
   have: comparison of the matrix of second derivatives with and without the unit.
5. **Mass.** The energy in units of $\alpha\hbar c/d$, using the Coulomb coefficient of the
   earlier result, against the electron's rest energy, for the contact lengths the
   measurements allow.
6. **Pairs.** On the $4^3$ block: least energy of a unit and an opposite unit 1 to 6 cells
   apart, and whether each such state is allowed by P (every ring under half a turn).

## 4. Pass tests (frozen)

The lock (the tests of derivation 4, reworded only where the object differs):

- L1: "L1 exists: one unit in one cell, with every number free, is a state of least energy under P, with every ring holding less than half a turn"
- L2: "L2 stable: no small change of the numbers lowers the energy, the only changes that cost nothing are shifts of zero marks, and no ring can lower the energy by gaining or losing a whole turn"
- L3: "L3 one energy: its energy is a fixed multiple of kappa with no free amplitude, the same to 1 per cent from the two grids of wave vectors"
- L4: "L4 finite: its energy is finite, and the part outside radius R falls as 1/R with R times that part within 5 per cent of 2 sqrt(2) pi kappa d at every sampled R from 8 d to 16 d"
- L5: "L5 turns: it carries angular momentum, which reverses when time is reversed"

The particle:

- U1: "U1 moves freely: the least energy with the unit held half way to a neighbouring cell exceeds its energy at rest by less than one part in a thousand"
- U2: "U2 mass: its energy equals the electron's rest energy for a contact length d below the bound that light sets on this medium, about 5e-28 m"

Overall:

- Lock: "LOCK STANDS if L1 to L4 hold; FAIL otherwise. L5 is reported apart"
- Particle: "PARTICLE STANDS if the lock stands and U1 and U2 both hold; otherwise NOT YET A PARTICLE, with the size of each failure"

Reported whatever the outcome: whether the unit has motions of its own; the field that
would be needed to push it over the step; the least distance at which a pair holds.

## 5. What the result is held against

*Measured, from memory, not retrieved today.* An electron moves freely: it is accelerated
by the weakest fields and keeps a steady speed with no force on it. It scatters light. Its
rest energy is 0.511 MeV. It has spin one half. The muon has the same charge and 206.77
times the mass.

*This branch.* The bound on this medium's contact length from the arrival times of light,
about $5\times10^{-28}$ m, and the weaker one from fast electrons, $6\times10^{-18}$ m
(earlier result, §3.5 and §6.2). Derivation 4 on the gear medium found no lock: the turning
sphere tipped over and had no single energy; nothing found there could move.

## 6. What is expected, written before computing (mine)

What I already have, so that it is not mistaken for a result: the earlier result's energy
sum (0.7822), its pair table, and arguments on paper. Nothing has been computed for this
note.

- **E1.** Energy $\tfrac12(2\pi)^2\,0.7822\,\kappa = 15.4\,\kappa = 0.87\,\alpha\hbar c/d$. L3
  holds.
- **E2.** L1 and L2 hold. By the threefold symmetry of a cell each of its three rings
  carries one third of a turn, under one half. With the whole numbers fixed the energy is
  quadratic and its matrix of second derivatives is the medium's own.
- **E3.** About 43 per cent of the energy sits on the three rings of the unit's own cell
  ($3\times\tfrac12(2\pi/3)^2 = 6.58$).
- **E4.** L4 holds.
- **E5.** L5 fails. The state is at rest; nothing turns.
- **E6.** U1 fails. Each ring's share in the two moving patterns is one third (two patterns,
  six rings per repeating cell, all rings alike), so the stiffness against changing one
  ring's field at fixed counts is $3\kappa$, and the step costs
  $\tfrac12\cdot3\cdot(\pi - 2\pi/3)^2\,\kappa = \pi^2\kappa/6 = 1.645\,\kappa$: about 10.7
  per cent of the unit's own energy.
- **E7.** U2 fails. The energy equals the electron's only for $d = 2.4$ fm, some
  $5\times10^{12}$ times the bound.
- **E8.** The unit has no motions of its own, and while it stays in its cell light passes
  it without being scattered.

So the expected outcome is LOCK STANDS, NOT YET A PARTICLE.

## 7. What this does not attempt

A smooth ring energy. The inertia of a unit in motion, and contraction. Spin. A second lock
for the muon. What the number is.
