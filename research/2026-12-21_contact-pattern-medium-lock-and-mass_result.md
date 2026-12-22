# The lock and its mass on the one-number-per-contact medium: one unit of count — RESULT: LOCK STANDS; NOT YET A PARTICLE

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Sums over wave vectors, and least-squares
solves on a block of 768 contacts. No engine code, no time-stepped simulation, no relaxation
by repeated steps, no KB or manuscript edit, no claim minted, no matrix row, no status
changed.

Prereg-file: research/2026-12-21_contact-pattern-medium-lock-and-mass_prereg.md
Prereg-commit: 5a1d04d7d4ddd41cce3ae415144ea7d19634b55d

**What this is.** The result of a new attempt at derivation 4 (the lock), with the parts of
derivation 5 that can be read off at rest, on the medium of
`research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`. The claim,
model, method and pass tests were committed before anything was computed (commit `5a1d04d`).
Nothing in the frozen part was changed afterwards. Read-outs that the frozen part did not
list are marked "extra".

**Grant's choice.** *Grant* (2026-12-21), on the choice put to him after the previous
result: "The lock and its mass". The two assumptions the medium rests on, M2 (no sphere has
a preferred zero) and P (the number is an angle), are mine and stay provisional.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch. Everything computed here is mine and has not been checked by anyone else.

---

## 0. One screen

1. **LOCK STANDS.** One unit of count sitting in one cell is an exact state of least energy
   with every number free. It is stable. It has one energy, $15.44\,\kappa$, with nothing
   adjustable. Away from its own cell it is a Coulomb field and nothing else. This is the
   first object in the program to exist, be stable, be confined and have one energy all at
   once. The turning sphere and the ring vibration of derivation 4 did not. It fails the
   fifth lock test, which the frozen rule reports apart: it does not turn.
2. **NOT YET A PARTICLE.** Four things an electron does, this unit does not do.
   - **It cannot move.** Passing to the next cell costs $\pi^2\kappa/6$, which is 10.7 per
     cent of the unit's own energy. The frozen limit was 0.1 per cent. Only a field about as
     strong as another unit's field at 1.6 contact lengths pushes it over the step. For any
     grain the measurements allow, that is above $10^{25}$ volts per metre.
   - **It is far too heavy.** Its energy is $0.869\,\alpha\hbar c/d$. That is the electron's
     rest energy only for a contact length of 2.45 fm. The grain allowed by the arrival
     times of light is $5\times10^{12}$ times finer, and there the unit weighs
     $5\times10^{12}$ electrons.
   - **It does not turn.** At rest nothing in it moves, so it has no angular momentum.
   - **It has no motions of its own.** Small motions round it are exactly those of the
     empty medium. Light passes through it unchanged, and it has no vibration that could be
     a heavier copy. On this medium the muon cannot be this lock in another state of motion.
3. **The medium is exactly linear below half a turn** (§5). So, with the ring energy as it
   stands, it has no bend at all: derivation 2 would fail here as it did on the gear
   medium. The previous result's remark that P "supplies a bend" was loose.
4. **What the whole numbers allow** (§8). No cell can hold two units. A unit and an
   opposite unit stay apart only from three steps of the net of cells (2.24 $d$); nearer,
   they fall together.
5. **What this medium is in standard terms** (§10). It is compact lattice electrodynamics, a
   textbook model, here on the srs net. The unit of this note is what that literature names
   a magnetic monopole of the lattice. I should have said so in the previous result. In that
   theory such objects move only through the quantum rule, and with that rule the medium has
   two whole-number counts tied by Dirac's relation. Followed through (algebra, mine, outside
   the frozen tests), the count in the cells could then not be the electron's charge; the
   count on the spheres could, and it would be whole because the number is an angle with
   one full turn as its period, which is close to what *Grant* proposed.
6. **Every frozen expectation was right this time** (§9), including the two failures.

The next step is *Grant's* to choose.

## 1. The frozen tests and how each came out

The lock:

- Frozen (L1): "L1 exists: one unit in one cell, with every number free, is a state of least energy under P, with every ring holding less than half a turn" **Holds.** No ring exceeds one third of a turn; the gradient of the energy is zero to $5\times10^{-14}$ on the block (§2).
- Frozen (L2): "L2 stable: no small change of the numbers lowers the energy, the only changes that cost nothing are shifts of zero marks, and no ring can lower the energy by gaining or losing a whole turn" **Holds.** The matrix of second derivatives is the empty medium's; no whole-turn change lowers the energy, and the three that cost nothing are the unit in a neighbouring cell (§3).
- Frozen (L3): "L3 one energy: its energy is a fixed multiple of kappa with no free amplitude, the same to 1 per cent from the two grids of wave vectors" **Holds.** $15.44\,\kappa$; the two grids differ by 0.78 per cent before extrapolation (§2).
- Frozen (L4): "L4 finite: its energy is finite, and the part outside radius R falls as 1/R with R times that part within 5 per cent of 2 sqrt(2) pi kappa d at every sampled R from 8 d to 16 d" **Holds.** Within 0.4 per cent at 8, 10, 12, 14 and 16 $d$ (§2).
- Frozen (L5): "L5 turns: it carries angular momentum, which reverses when time is reversed" **Fails.** At rest every rate is zero (§7).

The particle:

- Frozen (U1): "U1 moves freely: the least energy with the unit held half way to a neighbouring cell exceeds its energy at rest by less than one part in a thousand" **Fails.** The step is 10.65 per cent of the unit's energy (§4).
- Frozen (U2): "U2 mass: its energy equals the electron's rest energy for a contact length d below the bound that light sets on this medium, about 5e-28 m" **Fails.** It needs $d = 2.448$ fm, $4.9\times10^{12}$ times the bound (§6).

Overall:

- Frozen (Lock): "LOCK STANDS if L1 to L4 hold; FAIL otherwise. L5 is reported apart" **LOCK STANDS.** L5, reported apart, fails.
- Frozen (Particle): "PARTICLE STANDS if the lock stands and U1 and U2 both hold; otherwise NOT YET A PARTICLE, with the size of each failure" **NOT YET A PARTICLE.** U1 misses by a factor of about 107; U2 by a factor of $4.9\times10^{12}$.

Reported whatever the outcome: motions of its own, none (§5); the field needed to push it
over the step (§4.3); the least distance at which a pair holds, three steps (§8).

## 2. The unit at rest

Units $d = \kappa = 1$ unless written out. "Field" of a ring means its ring sum less its
whole number of turns, and is given in turns.

**The state.** With the whole numbers fixed, the energy is quadratic in the contact numbers,
and its least value is found by one linear solve. The field is then the difference, across
each ring, of a potential that the count sets on the net of cells, exactly as the charge on
a net of resistors sets its voltages (previous result, §4.3).

**The unit's own rings.** Each of the three rings of the unit's cell carries one third of a
turn, outward. That is forced: the three together carry the whole turn, and a threefold
axis of the net passes through the cell. Each of the three neighbouring cells passes its
third on through its other two rings, one sixth of a turn each, again by symmetry. The next
largest is 0.0853. No ring exceeds one third.

| read-out | value |
|---|---|
| field on the unit's three rings | 0.33333 turn each ($\tfrac13 - 4\times10^{-7}$ on the $96^3$ grid) |
| next six rings | 0.16667 turn each |
| largest of all the others | 0.0853 turn |
| energy, $48^3$ and $96^3$ grids extrapolated | $15.43997\,\kappa$ |
| energy, $64^3$ and $96^3$ grids extrapolated (extra) | $15.43996\,\kappa$ |
| energy on the $48^3$ and $96^3$ grids before extrapolating | 15.2017 and 15.3208, apart by 0.78 per cent |
| the same as $\tfrac12(2\pi)^2 G(0)$ | $G(0) = 0.782198$, as in the previous result |

**Where the energy sits** (extra). Counted outward by steps of the net of cells:

| rings | how many | share of the energy | running total |
|---|---|---|---|
| the unit's own | 3 | 42.6 per cent | 42.6 |
| one step on | 6 | 21.3 per cent | 63.9 |
| two steps on | 12 | 10.7 per cent | 74.6 |
| three steps on | 24 | 5.5 per cent | 80.0 |

**The tail.** The energy outside radius $R$, taken as the total less the part on rings whose
middles lie within $R$ of the cell's centre, against the Coulomb value $2\sqrt2\,\pi\,\kappa
d/R$:

| $R/d$ | 8 | 10 | 12 | 14 | 16 | 20 (extra) | 24 (extra) |
|---|---|---|---|---|---|---|---|
| $R\times$ energy outside, over $2\sqrt2\,\pi\,\kappa d$ | 0.9993 | 0.9986 | 1.0039 | 0.9986 | 1.0000 | 1.0049 | 1.0054 |

With the bookkeeping of the previous result ($4\sqrt2\,\pi\,\kappa d = \alpha\hbar c$) the
Coulomb value is $\alpha\hbar c/2R$, the textbook energy of a unit charge's field outside
$R$.

**For this energy the number 15.44 is exact.** The previous result cautioned that its 0.87
was "good to a factor of order one" because it used the small-signal energy up to the unit's
own cell. With the ring energy as frozen, the energy is quadratic all the way up to half a
turn, so there is no correction. The caution applies only to a different shape of ring
energy, which is not in this note.

## 3. Stability (L2)

**Small changes.** With every ring under half a turn, the whole numbers cannot change, and
the energy as a function of the contact numbers is the same quadratic as in the empty
medium, shifted. So the matrix of second derivatives is the empty medium's own. It has no
negative direction. Its directions of no cost are the shifts of zero marks. Checked on the
corpus's $4^3$ block from the energy written as a function of the contact numbers alone:
second differences along 40 random directions agree with the empty medium's matrix to
$2\times10^{-8}$, and the least eigenvalue is zero to $4\times10^{-14}$. On that block the
directions of no cost number 514: the 511 shifts of zero marks, and three patterns that run
right round the closed block, which an unbounded net does not have.

**A ring gaining or losing a whole turn.** Let one ring's whole number change by one and the
numbers settle again. On the unbounded net the energy changes by

$$\Delta E = (2\pi)^2\,\kappa\,\bigl(\tfrac13 \mp t\bigr),$$

where $t$ is the field that ring held, in turns. The $\tfrac13$ is the same third as in §2.
Since no ring holds more than a third, no such change lowers the energy. Exactly three cost
nothing: a turn lost by one of the unit's own rings, which is the unit sitting in the
neighbouring cell instead. Every other costs at least $(2\pi)^2\kappa/6 = 6.58\,\kappa$. The
general form of this (with the block's own ring share in place of the third) was checked
against direct solves on the block to $2\times10^{-14}$.

So the unit is stable, and the only states level with it are itself in another cell. What
lies between two such states is §4.

## 4. Stepping to the next cell (U1)

### 4.1 On paper

Hold the field on the ring shared with a neighbouring cell at a value $s$ and let every
number settle. With the whole numbers fixed the energy is quadratic, so

$$E(s) = E_1 + \frac{(s - s_0)^2}{2\,p},$$

where $s_0 = 2\pi/3$ is the ring's field at rest and $p$ is the share of that ring in the
patterns that contact numbers can make. Those patterns are the two waves: two for every six
rings, and all rings alike, so $p = \tfrac13$. At $s = \pi$, half a turn, the ring's whole
number can change at no cost, and beyond it the unit is counted in the neighbouring cell. So
the least energy on the way across is

$$E(\pi) - E_1 = \frac{3}{2}\Bigl(\frac{\pi}{3}\Bigr)^2\kappa = \frac{\pi^2}{6}\,\kappa = 1.645\,\kappa .$$

The state half way is simple: half of the unit's field from each of the two cells, and half
a turn on the ring between them. Its other rings hold at most a quarter of a turn, so no
other whole number is in play there. Any way out of the resting state has to carry some ring
through half a turn, and by the same formula that costs
$\tfrac32(2\pi)^2(\tfrac12 - t)^2\kappa$ for a ring at field $t$, which is least for the
unit's own rings. So $\pi^2\kappa/6$ is the lowest pass on any way across.

The step does not depend on $G(0)$. As a fraction of the unit's energy it is
$1/(12\,G(0)) = 10.65$ per cent.

### 4.2 Numbers

| check | result |
|---|---|
| share of each of the six rings, summed over $96^3$ wave vectors | 0.333334 each |
| step to each of the three neighbouring cells, $96^3$ grid | $1.644938 = 1.000002\times\pi^2/6$ |
| field on the shared ring half way | 0.500000 turn |
| largest other ring half way | 0.250000 turn |
| step over the unit's energy | 0.10654 |

On the corpus's $4^3$ block, with an opposite unit twelve steps away, by least squares with
the one ring held (an independent route: the corpus's operators, no wave vectors, no use of
the formula): the share is $254/768$ for every ring, and the energy at five values of $s$
follows $(s-s_0)^2/2p$ to $2\times10^{-14}$, with no other ring crossing half a turn. In so
small a closed block the far unit shifts the three rest fields to 0.349, 0.334 and 0.317
turn, and the three steps are then 1.366, 1.647 and 1.989, each as the formula gives.

### 4.3 The field needed to push it over (reported)

The step vanishes when something else adds one sixth of a turn to the ring. A uniform flow
of count $J$ per unit area puts $4\sqrt2\,J\,d^2$ of a turn on a ring that faces it (from the
conductance $\sqrt2/8$ of the previous result). One sixth of a turn therefore needs the flow
that a single unit's far field would make at 1.64 $d$ from it. With the previous result's bookkeeping
(unit count = unit charge) that is an electric field of

| contact length $d$ | field needed |
|---|---|
| $5\times10^{-28}$ m (bound from light) | $2\times10^{45}$ V/m |
| $6\times10^{-18}$ m (weaker bound from fast electrons) | $1.5\times10^{25}$ V/m |

*Measured and standard, from memory, not retrieved today.* Electrons are steered by fields
of a volt per metre and less. The strongest laboratory fields are near $10^{15}$ V/m. The
field at which the vacuum itself should break down into pairs is $1.3\times10^{18}$ V/m.

**U1 fails, by a factor of about 107 against a limit that was already generous.** A trapped cold
electron moves with a kinetic energy below one part in $10^{9}$ of its rest energy.

### 4.4 What this does not show

The step is for a unit at rest being pushed slowly. Whether a unit already moving fast
would keep going was not examined; that needs stepping in time. The step has a sharp top
because the frozen ring energy has a corner at half a turn. A smooth ring energy would
change the number, by how much is not known, and is a different assumption. Quantum rules
are not in this model (§10).

## 5. Motions of its own, light, and the bend

With the whole numbers fixed, write each contact number as its value in the resting state
plus a change. The equation for the change is exactly the empty medium's wave equation. It
is exact, not a small-signal statement, for as long as no ring is carried through half a
turn. Three consequences.

- **No motions of its own.** The unit has no vibration that the empty medium lacks: the two
  matrices of second derivatives are the same matrix (§3).
- **Light passes through.** A wave crossing the unit is not scattered, slowed or turned,
  until its own ring fields reach one sixth of a turn at the unit, which is the strength
  that moves it (§4.3). *Measured, from memory:* an electron scatters light at every
  strength, because it moves in the wave's field. This is the failure of §4 seen from the
  other side.
- **No bend.** The same holds for a wave crossing any resting field. So on this medium, with
  the ring energy as frozen, the speed of light in a strong field is exactly $c$:
  derivation 2 (waves slow under strain, in the ratio 7 to 4) would fail here outright, as
  it did for the rolling contact of the gear medium. The previous result's table said that P
  "supplies a bend in the ring energy". That was loose: the frozen form of P supplies only
  the corner at half a turn.

**Heavier resting states** (extra). There is no heavier state of this one lock. There are
heavier resting states of total count one made of several units: a unit, an opposite unit
three or four steps off, and a second unit beyond. Of 1,260 such arrangements tried (on the
$48^3$ grid), 1,206 are held with every ring under half a turn, at 82 different energies
between 2.25 and 2.96 times the unit's. They exist only because every unit is stuck. They are many, their
energies are a few times the unit's and not 206.77 times, and nothing picks one out.

## 6. The mass (U2)

$$E_1 = \tfrac12(2\pi)^2\,G(0)\,\kappa = 15.44\,\kappa = \frac{\pi\,G(0)}{2\sqrt2}\,\frac{\alpha\hbar c}{d} = 0.8688\,\frac{\alpha\hbar c}{d},$$

using $\kappa = \alpha\hbar c/(4\sqrt2\,\pi\,d)$ from the previous result (unit count = unit
charge).

| contact length $d$ | energy of the unit |
|---|---|
| 2.448 fm | 0.511 MeV, the electron's |
| $6\times10^{-18}$ m | 208.5 MeV, 408 electrons |
| $5\times10^{-28}$ m | $2.5\times10^{12}$ MeV, $4.9\times10^{12}$ electrons |

The contact length that would give the electron's mass is 0.87 of the classical electron
radius, and $4.9\times10^{12}$ times the bound that the arrival times of light put on this
medium's grain. **U2 fails.**

*Standard, from memory, not retrieved today.* This is the oldest difficulty of the electron:
a charge whose field runs in to a small radius stores $\alpha\hbar c/2R$ outside $R$, which
already exceeds the electron's whole rest energy for $R$ below 1.4 fm. Quantum
electrodynamics does not remove the field. It finds that pair effects soften the growth to a
logarithm, and takes the measured mass as given.

**What has to be true** (no mechanism named). For the unit of this medium to weigh what an
electron weighs at an allowed grain, all but one part in $5\times10^{12}$ of the energy
found here must be absent or cancelled.

## 7. Turning (L5)

The state is at rest. Every rate is zero, and the only momenta this medium has are the
rates. So the unit carries no angular momentum of any kind, and nothing about it reverses
with time. **L5 fails**, as expected. This medium has nothing that turns: the rigid turn of
a sphere, the variable of derivations 1 to 4, is not in it.

## 8. Pairs and doubles (reported)

A unit at the origin cell and an opposite unit $n$ steps of the net of cells away, numbers
settled, $96^3$ grid. "Held" means every ring is under half a turn, so that the state exists
under P.

| steps | distance, $d$ | largest ring, turns | energy, $\kappa$ | held |
|---|---|---|---|---|
| 1 | 1.000 | 0.667 | (13.16) | no |
| 2 | 1.732 | 0.500 | (19.74) | no: exactly at the edge |
| 3 | 2.236 | 0.415 | 22.95 | yes |
| 3 | 2.449 | 0.419 | 23.11 | yes |
| 4 | 2.646 to 3.317 | 0.371 to 0.385 | 24.44 to 25.14 | yes |
| 5 | 2.449 to 4.123 | 0.333 to 0.371 | 24.44 to 26.37 | yes |
| 6 | 3.873 to 4.899 | 0.349 to 0.366 | 26.31 to 27.14 | yes |

Two separate units have $30.88\,\kappa$.

- **The least distance at which a pair holds is three steps, 2.24 $d$.** One or two steps
  apart, the ring between them is at or over half a turn and they fall together.
- **The cheapest pair that holds costs $22.95\,\kappa$**, 1.49 times one unit's energy.
- In every held pair but one placement (two cells on a common threefold axis, where the
  largest ring is exactly one third), some ring holds more than a third of a turn. By §3 a
  whole-turn change there lowers the energy: the two attract. They do not close up, because
  each is held by its own step.
- **Doubles** (extra). Two units in one cell would put two thirds of a turn on each of its
  rings. That is not a state under P: no cell can hold two. Two like units in neighbouring
  cells put exactly half a turn on four rings, the edge again.

## 9. The frozen expectations

| | Expectation | Outcome |
|---|---|---|
| E1 | energy $15.4\,\kappa = 0.87\,\alpha\hbar c/d$; L3 holds | right |
| E2 | L1 and L2 hold; one third of a turn on each own ring | right |
| E3 | about 43 per cent of the energy on the unit's own three rings | right: 42.6 |
| E4 | L4 holds | right |
| E5 | L5 fails | right |
| E6 | U1 fails; step $\pi^2\kappa/6$, about 10.7 per cent | right |
| E7 | U2 fails; $d = 2.4$ fm, $5\times10^{12}$ times the bound | right |
| E8 | no motions of its own; light passes | right |

## 10. What this medium is in standard terms (outside the frozen tests)

### 10.1 The identification (the mapping is mine; the literature is cited in §13)

One angle on every link of a net; an energy that depends only on the sum of the angles
round each smallest loop and is unchanged when that sum gains a whole turn; no preferred
zero at any node. That is compact lattice electrodynamics in its Villain form. Here it sits
on the srs net with the ten-rings as the smallest loops, and with time continuous.

| this branch | the standard name |
|---|---|
| the number on a contact | the vector potential on a link |
| M2, no preferred zero on a sphere | gauge invariance |
| P, the number is an angle | the theory is "compact" |
| ring sum | magnetic flux through a loop |
| rate of the number | electric field on a link |
| count in a cell (reading S) | magnetic monopole of the lattice |
| count on a sphere (reading R) | electric charge at a node |

The names electric and magnetic are exchanged between the two columns. The previous result
took the number to keep its sign when time is reversed, which makes the ring sum
electric-like; a vector potential changes sign. The medium alone is the same under that
exchange, so nothing computed on this branch changes. But the unit studied in this note is,
in standard terms, the lattice's monopole, and I should have said so when the previous
result was written.

What that literature has established, for quantum rules on cubic grids in four dimensions:

- There are two regimes. At weak coupling light is free and the monopoles are separate heavy
  objects. At strong coupling the monopoles fill the vacuum and there is no free light.
- The change-over is at a coupling of order one: $1/g^2 = 0.643$ for the Villain form, that
  is, where the strength $g^2/4\pi$ of the electric unit is about 0.12.
- The monopole's mass is set by the grain.

The srs net's own change-over value is not known to me. The third point is what §6 found.

### 10.2 What the quantum rule would do here (mine; algebra only; a hypothesis)

*Standard:* a variable that is an angle has a partner that comes in whole multiples of
$\hbar$. Here the partner of the contact number is $\rho\dot a$.

1. **The count on a sphere becomes whole.** It is the sum of $\rho\dot a$ over the sphere's
   three contacts, so it is a whole multiple of $\hbar$. The previous result failed reading R
   on exactly this (F3: "the count is any real number"). *Grant* (2026-12-21), on what could
   set a least amount: "I e one full turn of the gear". This is close to that statement, in
   the place where the standard theory has it.
2. **The two counts are tied.** From the two Coulomb energies of the previous result, the
   strengths of the two units are

   $$\alpha_{\text{cell}} = \frac{\pi\sqrt{\kappa\rho}}{\hbar},\qquad \alpha_{\text{sphere}} = \frac{\hbar}{4\pi\sqrt{\kappa\rho}},\qquad \alpha_{\text{cell}}\;\alpha_{\text{sphere}} = \frac14 .$$

   That product is Dirac's relation between a unit of electric and a unit of magnetic
   charge. The medium's coupling is $g^2 = \hbar/\sqrt{\kappa\rho} = 4\pi\,\alpha_{\text{sphere}}$.
3. **The cell unit could then not be the electron's charge.** If it were,
   $\alpha_{\text{cell}} = 1/137$ gives $\alpha_{\text{sphere}} = 137/4 = 34$ ($g^2 = 430$),
   about 280 times past the change-over found for cubic grids, on the side where there is no
   free light.
4. **The sphere unit could.** Then $\alpha_{\text{sphere}} = 1/137$ ($g^2 = 0.092$), 17 times
   below the change-over, on the weak side, with free light. The
   cell unit would be a magnetic unit of 68.5 electron charges, with the energy of §6
   multiplied by $137^2/4$: about $10^{13}$ GeV at the grain bound. None has been seen;
   that is not in conflict with one so heavy.
5. **Neither count moves by the medium alone.** The cell unit is held by the step (§4);
   quantum rules would let it through, as they let an electron through the rows of atoms in
   a crystal. The count on a sphere is kept at each sphere separately, by M2, so it cannot
   pass from sphere to sphere at all. In the standard theory the charged particles are a
   further ingredient that sits at the nodes.

None of this was frozen or tested here. Item 3 leans on the literature for cubic grids. It
is recorded because it changes what the next step should be, and that is *Grant's* choice.

## 11. Where this leaves the medium

Against the requirements of
`research/2026-12-21_what-derivations-1-to-4-require-of-the-medium_note.md`:

| | Requirement | On this medium, after this note |
|---|---|---|
| R1 | exactly two sideways waves, no rest frequency | met, given M2 |
| R2 | no handedness | met |
| R3 | a bend, and the ratio 7 to 4 | not met: with the ring energy of the frozen note the medium is exactly linear (§5) |
| R4 | a kept Coulomb field and a count | met, given P |
| R5 | a lock that is steady, has one energy and can move | steady and one energy: met. Can move: not met (§4) |

Against the program's success test (the muon's mass ratio from a spherical-voxel model): the
test needs an object that moves freely, weighs what an electron weighs, has spin one half,
and has a heavier copy at 206.77. The unit of this medium has none of the four.

**My reading** (a suggestion, not a ruling). This medium supplies light and the law that
charge comes in whole numbers. It does not supply the electron. In the standard theory it
corresponds to, that is also so. *Grant's* ruling of 2026-12-21, that the electron is a
"Pattern, which can only exists on surfaces of voxels", points at the spheres themselves,
which this medium's energy, by M2, cannot see.

Debts carried forward, all *Grant's* to rule on: M2; P; what the number is, and whether it
keeps or changes its sign when time is reversed; whether quantum rules belong in the
medium; the shape of the ring energy near half a turn.

## 12. Checks, and departures from the frozen method

- **A sign error of mine, caught before any number was used.** The first version of the
  script for §4 and §8 took the four cells of the repeating unit with mixed orientations, so
  that "a unit and an opposite unit" was in some places two like units. The half-way field
  came out at 0.83 turn, which cannot be. The cells are now oriented alike (every ring seen
  with opposite signs from its two cells, asserted in the script), and the step then agrees
  with the paper value to $2\times10^{-6}$ and with the independent block route.
- **A rank cut-off.** The block script first used a library default that let rounding-level
  values through, which showed as a state "at rest" that was not at least energy. The
  cut-off is now explicit; the gap in the values is from 3.0 down to $5\times10^{-14}$.
- **Tail radii.** Frozen as 8 to 16 $d$; 20 and 24 are extras.
- **Pairs.** Frozen as "on the $4^3$ block". Done on the $96^3$ grid of wave vectors
  instead, which is nearer the unbounded net; the block was used for §3 and §4.
- **Third grid.** $64^3$ was added as a check on the extrapolation.
- **No frozen test was changed.** No frozen expectation was wrong.
- No engine code was run and nothing was stepped in time. No relaxation by repeated steps.

## 13. Sources

On this branch: the frozen note; the previous result and its frozen note; the result notes
of derivations 1 to 4; the stock-take.

*Retrieved 2026-12-22* (the second and third as stored copies of unknown date):

- A. H. Guth, "Existence proof of a nonconfining phase in four-dimensional U(1) lattice
  gauge theory", Phys. Rev. D 21, 2291 (1980). Villain form; a weak-coupling regime in which
  charges are not confined.
- T. A. DeGrand and D. Toussaint, "Topological excitations and Monte Carlo simulation of
  Abelian gauge theory", Phys. Rev. D 22, 2478 (1980). Monopoles of the lattice; a massless
  photon at weak coupling.
- J. Jersák, T. Neuhaus and H. Pfeiffer, "Scaling of magnetic monopoles in the pure compact
  QED", arXiv:hep-lat/9909084. Villain form; the two regimes; change-over at
  $\beta = 0.6424(9)$ and $0.6438(1)$; monopole mass in the weak-coupling regime.

*From memory, not retrieved today:* that $\beta$ in the last paper is $1/g^2$; Dirac's
relation in the form $\alpha_e\alpha_g = \tfrac14$; the quantum rule for an angle; the
softening of the electron's field energy to a logarithm (Weisskopf, 1939); the classical
electron radius 2.818 fm; $\alpha\hbar c = 1.43996$ MeV fm; $m_ec^2 = 0.51100$ MeV;
$\hbar c = 197.327$ MeV fm; the breakdown field $1.3\times10^{18}$ V/m; laboratory field
strengths; the energies of trapped electrons; that no magnetic monopole has been observed.

Scripts and outputs: appendix below; copies are kept with the project's working files.

---

## Appendix: scripts and outputs

Run with the corpus's source folder unchanged. Python 3.13, numpy 2.5. The scripts use
the loader and the repeating-cell builder (corpus_loader.py, cp_bloch.py) printed in the appendix of the
previous result.

### Script: lk_field.py

```python
"""One unit of count in one cell, on the unbounded net (sums over an N^3 grid of wave vectors).
Net of cells: 4 cells and 6 rings per repeating cell. Units d = kappa = 1. Static sums only.
Reads out: energy, field on the unit's own rings, where the energy sits, the tail, the share of
each ring in the moving patterns, the state half way to the next cell, and pairs."""
import sys, json, collections, itertools
import numpy as np
from cp_bloch import Cell, PRIM, PINV
C = Cell(); B = 2 * np.pi * PINV.T
TWO_PI = 2 * np.pi

# ---------- geometry from labels ----------
def ring_labels(g):
    pts = set()
    for (e, s, R) in C.rings[g]:
        a, b, T = C.edges[e]
        pts.add((a, tuple(R))); pts.add((b, tuple(int(x + y) for x, y in zip(R, T))))
    return pts
def lab_pos(lab):
    a, R = lab
    return C.bpos[a] + np.array(R) @ PRIM
ring_mid = np.array([np.mean([lab_pos(l) for l in ring_labels(g)], axis=0) for g in range(6)])
cell_ctr = []
for trip in C.cells:
    pts = set()
    for (g, S) in trip:
        for (a, R) in ring_labels(g): pts.add((a, tuple(int(x + y) for x, y in zip(R, S))))
    assert len(pts) == 14
    cell_ctr.append(np.mean([lab_pos(l) for l in pts], axis=0))
cell_ctr = np.array(cell_ctr)

# signs of the rings in each cell (so that cells close), read once from the wave-vector matrix
k0 = np.array([0.123, 0.456, 0.789]); M0 = C.d2(k0)
ENT = []                                   # (cell, ring, shift S, sign)
for c, trip in enumerate(C.cells):
    for (g, S) in trip:
        ph0 = np.exp(1j * (k0 @ (np.array(S) @ PRIM)))
        ENT.append((c, g, tuple(S), float(np.round(np.real(M0[c, g] / ph0)))))
assert all(abs(abs(s) - 1) < 1e-9 for (_, _, _, s) in ENT)
# orient the four cells alike, so that every ring is seen with opposite signs from its two cells
eps = {0: 1.0}; todo = [0]
while todo:
    c = todo.pop()
    for (cc, g, S, s) in ENT:
        if cc != c: continue
        for (c2, g2, S2, s2) in ENT:
            if g2 == g and (c2, S2) != (c, S):
                want = -eps[c] * s * s2
                if c2 in eps: assert eps[c2] == want, "cells cannot be oriented alike"
                else: eps[c2] = want; todo.append(c2)
ENT = [(c, g, S, s * eps[c]) for (c, g, S, s) in ENT]
for g in range(6):
    assert abs(sum(s for (c, gg, S, s) in ENT if gg == g)) < 1e-12

# the net of cells: which two cells hold each ring
holder = collections.defaultdict(list)     # ring g at translation 0 is held by cell (c, -S)
for (c, g, S, s) in ENT: holder[g].append((c, tuple(-x for x in S)))
assert all(len(v) == 2 for v in holder.values())
def neighbours(c, R):
    out = []
    for (cc, g, S, s) in ENT:
        if cc != c: continue
        RS = tuple(x + y for x, y in zip(R, S))
        for (c2, off) in holder[g]:
            R2 = tuple(x + y for x, y in zip(RS, off))
            if (c2, R2) != (c, tuple(R)): out.append(((c2, R2), (g, RS)))
    return out

def solve(N):
    """returns tau[c0] = oriented field (in turns) of one unit in cell (c0, 0), array (N,N,N,6); and G(0)"""
    idx = np.arange(N) / N
    n1, n2, n3 = np.meshgrid(idx, idx, idx, indexing="ij")
    k = np.stack([n1, n2, n3], axis=-1).reshape(-1, 3) @ B
    M = len(k)
    phase = {S: np.exp(1j * (k @ (np.array(S) @ PRIM))) for S in set(S for (_, _, S, _) in ENT)}
    Lc = np.zeros((M, 4, 4), complex)
    for (c, g, S, s) in ENT:
        for (c2, g2, S2, s2) in ENT:
            if g2 == g: Lc[:, c, c2] += s * s2 * phase[S] * np.conj(phase[S2])
    Lc[0] = np.eye(4)
    Gk = np.linalg.inv(Lc); Gk[0] = 0.0
    del Lc
    tau = []; G0 = []
    for c0 in range(4):
        tk = np.zeros((M, 6), complex)
        for (c, g, S, s) in ENT:
            tk[:, g] += s * np.conj(phase[S]) * Gk[:, c, c0]
        tau.append(np.fft.ifftn(tk.reshape(N, N, N, 6), axes=(0, 1, 2)).real)
        G0.append(float(Gk[:, c0, c0].real.mean()))
    # share of each ring in the moving patterns: diagonal of (1 - cells^T G cells), averaged over wave vectors
    Pdiag = np.ones(6)
    for (c, g, S, s) in ENT:
        for (c2, g2, S2, s2) in ENT:
            if g2 == g:
                Pdiag[g] -= float((s * s2 * np.conj(phase[S]) * phase[S2] * Gk[:, c, c2]).real.sum() / M)
    return tau, G0, Pdiag

def shifted(arr, R):
    return np.roll(arr, shift=tuple(R), axis=(0, 1, 2))

def report(N, full):
    tau, G0, Pdiag = solve(N)
    tA = tau[0]
    o = {"N": N, "G0_four_cells": G0, "energy_on_this_grid": float(0.5 * TWO_PI ** 2 * (tA ** 2).sum()),
         "share_of_each_ring_in_moving_patterns": [float(x) for x in Pdiag]}
    own = [(g, S) for (c, g, S, s) in ENT if c == 0]
    o["own_ring_fields_in_turns"] = [float(tA[S[0] % N, S[1] % N, S[2] % N, g]) for (g, S) in own]
    o["largest_ring_field_in_turns"] = float(np.abs(tA).max())
    srt = np.sort(np.abs(tA).ravel())[::-1]
    o["ten_largest_ring_fields_in_turns"] = [float(x) for x in srt[:10]]
    if not full: return o, tA, tau
    # ---- half way to a neighbouring cell ----
    hops = []
    for ((c2, R2), (g, RS)) in neighbours(0, (0, 0, 0)):
        tB = shifted(tau[c2], R2)
        f = (RS[0] % N, RS[1] % N, RS[2] % N, g)
        delta = -np.sign(tA[f])
        sad = -0.5 * (tA + tB); sad[f] += 0.5 * delta          # field in turns at the half-way state
        e_sad = 0.5 * TWO_PI ** 2 * (sad ** 2).sum()
        others = np.abs(sad).copy(); others[f] = 0.0
        hops.append({"neighbour": [c2, list(R2)], "ring": [g, list(RS)], "field_of_A_on_ring_turns": float(tA[f]), "field_of_B_on_ring_turns": float(tB[f]),
                     "shared_ring_field_half_way_turns": float(sad[f]), "largest_other_ring_half_way_turns": float(others.max()),
                     "energy_half_way": float(e_sad), "step": float(e_sad - o["energy_on_this_grid"]),
                     "step_over_pi2_over_6": float((e_sad - o["energy_on_this_grid"]) / (np.pi ** 2 / 6)),
                     "distance_between_cell_centres": float(np.linalg.norm(cell_ctr[c2] + np.array(R2) @ PRIM - cell_ctr[0]))})
    o["hops"] = hops
    # ---- energy by steps of the net of cells ----
    dist = {(0, (0, 0, 0)): 0}; q = collections.deque([(0, (0, 0, 0))]); ring_step = {}
    while q:
        u = q.popleft()
        if dist[u] >= 6: continue
        for v, ring in neighbours(*u):
            ring_step[ring] = min(ring_step.get(ring, 99), dist[u] + 1)
            if v not in dist: dist[v] = dist[u] + 1; q.append(v)
    shell = collections.defaultdict(float); cnt = collections.defaultdict(int)
    for (g, RS), st in ring_step.items():
        if st > 4: continue
        shell[st] += 0.5 * TWO_PI ** 2 * tA[RS[0] % N, RS[1] % N, RS[2] % N, g] ** 2; cnt[st] += 1
    o["rings_by_step"] = {str(s): cnt[s] for s in sorted(cnt)}
    o["energy_by_step"] = {str(s): float(shell[s]) for s in sorted(shell)}
    o["cells_by_step"] = {str(d): sum(1 for v in dist.values() if v == d) for d in range(7)}
    # ---- pairs: a unit at the origin cell and an opposite unit n steps away ----
    pairs = collections.defaultdict(list)
    for (c2, R2), n in dist.items():
        if n == 0 or n > 6: continue
        tB = shifted(tau[c2], R2)
        tot = tA - tB
        sep = float(np.linalg.norm(cell_ctr[c2] + np.array(R2) @ PRIM - cell_ctr[0]))
        pairs[(n, round(sep, 4))].append((float(np.abs(tot).max()), float(0.5 * TWO_PI ** 2 * (tot ** 2).sum())))
    o["pairs"] = [{"steps": n, "distance": sep, "placements": len(v), "largest_ring_field_turns_min": min(x[0] for x in v),
                   "largest_ring_field_turns_max": max(x[0] for x in v), "energy_min": min(x[1] for x in v), "energy_max": max(x[1] for x in v)}
                  for (n, sep), v in sorted(pairs.items())]
    # ---- two units of the same sign in neighbouring cells, and two in one cell ----
    (c2, R2), _ = neighbours(0, (0, 0, 0))[0]
    o["same_sign_neighbours_largest_ring_turns"] = float(np.abs(tA + shifted(tau[c2], R2)).max())
    o["two_in_one_cell_largest_ring_turns"] = float(np.abs(2 * tA).max())
    return o, tA, tau

if __name__ == "__main__":
    grids = [int(x) for x in sys.argv[1:]]
    res = {}
    big = max(grids)
    E = {}
    for N in grids:
        o, tA, tau = report(N, full=(N == big))
        res["grid_%d" % N] = o; E[N] = o["energy_on_this_grid"]
    N1, N2 = min(grids), big
    res["energy_extrapolated_%d_%d" % (N1, N2)] = float((N2 * E[N2] - N1 * E[N1]) / (N2 - N1))
    for N in grids:
        if N not in (N1, N2): res["energy_extrapolated_%d_%d" % (N, N2)] = float((N2 * E[N2] - N * E[N]) / (N2 - N))
    Einf = res["energy_extrapolated_%d_%d" % (N1, N2)]
    res["energy_two_grids_relative_difference"] = float(abs(E[N2] - E[N1]) / E[N2])
    res["G0_extrapolated"] = float(Einf / (0.5 * TWO_PI ** 2))
    res["energy_in_alpha_hbar_c_over_d"] = float(Einf / (4 * np.sqrt(2) * np.pi))
    o = res["grid_%d" % big]
    res["share_by_step"] = {s: v / Einf for s, v in o["energy_by_step"].items()}
    res["step_over_energy"] = [h["step"] / Einf for h in o["hops"]]
    # ---- tail: total less the part on rings whose middles lie within R of the unit's cell ----
    N = big
    ii = np.arange(N); ii = np.where(ii >= N // 2, ii - N, ii)
    m1, m2, m3 = np.meshgrid(ii, ii, ii, indexing="ij")
    Rcart = np.stack([m1, m2, m3], axis=-1) @ PRIM
    dd = np.stack([np.linalg.norm(Rcart + ring_mid[g] - cell_ctr[0], axis=-1) for g in range(6)], axis=-1)
    e_ring = 0.5 * TWO_PI ** 2 * tA ** 2
    tails = []
    for Rcut in (4, 6, 8, 10, 12, 14, 16, 20, 24):
        out_e = Einf - float(e_ring[dd < Rcut].sum())
        tails.append({"R": Rcut, "energy_outside": out_e, "R_times_energy_outside_over_2sqrt2pi": float(Rcut * out_e / (2 * np.sqrt(2) * np.pi))})
    res["tail"] = tails
    res["distance_from_cell_centre_to_its_own_ring_middles"] = [float(dd[S[0] % N, S[1] % N, S[2] % N, g]) for (c, g, S, s) in ENT if c == 0]
    json.dump(res, open("field.json", "w"), indent=1)
    print("done")
```

### Script: lk_block.py

```python
"""One unit of count on the corpus's 4-cube block (512 spheres, 768 contacts, 768 ten-rings, 512 cells),
with an opposite unit as far away as the block allows. Assumption P: ring energy
(1/2)(ring sum - 2 pi m)^2 with m the whole number that makes it least. Units d = kappa = 1.
Linear solves only: least squares, and least squares with one linear constraint."""
import itertools, json, collections
import numpy as np
from corpus_loader import build_srs_dec

TWO_PI = 2 * np.pi
dec = build_srs_dec(L=4)
D2 = dec.D2.toarray()                       # contacts x rings
E, F = D2.shape
eidx = {e: i for i, e in enumerate(dec.edges)}
esets = []
for ring in dec.faces:
    n = len(ring)
    esets.append(frozenset(eidx[(min(ring[i], ring[(i + 1) % n]), max(ring[i], ring[(i + 1) % n]))] for i in range(n)))
by_edge = collections.defaultdict(list)
for f, es in enumerate(esets):
    for e in es: by_edge[e].append(f)
key2ring = {es: f for f, es in enumerate(esets)}
cells = set()
for f in range(F):
    for g in set(g for e in esets[f] for g in by_edge[e] if g > f):
        h = key2ring.get(frozenset(esets[f] ^ esets[g]))
        if h is not None: cells.add(tuple(sorted((f, g, h))))
cells = sorted(cells); NC = len(cells)
D3 = np.zeros((F, NC))
for c, (f, g, h) in enumerate(cells):
    for sg, sh in itertools.product((1, -1), repeat=2):
        if np.abs(D2[:, f] + sg * D2[:, g] + sh * D2[:, h]).max() == 0:
            D3[f, c], D3[g, c], D3[h, c] = 1, sg, sh; break
ring_cells = [np.nonzero(D3[f])[0] for f in range(F)]
nb = [[] for _ in range(NC)]
for f in range(F):
    u, v = ring_cells[f]; nb[u].append((v, f)); nb[v].append((u, f))
seen = {0}; queue = collections.deque([0])
while queue:
    u = queue.popleft()
    for v, f in nb[u]:
        if v not in seen:
            if D3[f, v] == D3[f, u]: D3[:, v] *= -1
            seen.add(v); queue.append(v)
assert np.abs(D3.sum(axis=1)).max() == 0 and np.abs(D2 @ D3).max() == 0
dist = {0: 0}; q = collections.deque([0])
while q:
    u = q.popleft()
    for v, f in nb[u]:
        if v not in dist: dist[v] = dist[u] + 1; q.append(v)
def path(src, dst):
    prev = {src: None}; qq = collections.deque([src])
    while qq:
        u = qq.popleft()
        if u == dst: break
        for v, f in nb[u]:
            if v not in prev: prev[v] = (u, f); qq.append(v)
    p = []; u = dst
    while prev[u] is not None: p.append(prev[u]); u = prev[u][0]
    return p[::-1]
def row(p):
    m = np.zeros(F)
    for (u, f) in p: m[f] += D3[f, u]
    return m

A = D2.T                                    # rings x contacts: ring sums of the contact numbers
out = {"contacts": E, "rings": F, "cells": NC}
far = max(dist, key=lambda c: dist[c]); out["steps_to_the_opposite_unit"] = dist[far]
qv = np.zeros(NC); qv[0] = 1; qv[far] = -1
m = row(path(0, far)); assert np.abs(D3.T @ m - qv).max() == 0
U_, sv, Vt_ = np.linalg.svd(A)
keep = sv > 1e-8
out["singular_values_gap"] = [float(sv[keep].min()), float(sv[~keep].max())]
Apinv = (Vt_[keep].T / sv[keep]) @ U_[:, keep].T
P = U_[:, keep] @ U_[:, keep].T             # projector on the ring sums that contact numbers can make
out["rank_of_ring_sums"] = int(round(np.trace(P)))
out["contact_patterns_with_no_ring_sum"] = int(E - round(np.trace(P)))
out["share_of_a_ring_in_moving_patterns_min_max"] = [float(np.diag(P).min()), float(np.diag(P).max())]

def wrap(x): return x - TWO_PI * np.round(x / TWO_PI)
def V(a):                                    # the energy under P, as a function of the contact numbers alone
    return 0.5 * float((wrap(A @ a) ** 2).sum())

# --- the state of least energy with the whole numbers m ---
a0 = TWO_PI * (Apinv @ m)
r0 = A @ a0 - TWO_PI * m
E0 = 0.5 * float(r0 @ r0)
m_seen = np.round(A @ a0 / TWO_PI)
out["energy"] = E0
out["energy_from_the_energy_function_of_the_contact_numbers"] = V(a0)
out["whole_numbers_recovered"] = bool(np.abs(m_seen - m).max() == 0)
out["counts_recovered"] = bool(np.abs(D3.T @ m_seen - qv).max() == 0)
out["largest_ring_field_turns"] = float(np.abs(r0).max() / TWO_PI)
own = [f for f in range(F) if D3[f, 0] != 0]
out["own_ring_fields_turns"] = [float(-r0[f] * D3[f, 0] / TWO_PI) for f in own]
out["gradient_max"] = float(np.abs(D2 @ r0).max())

# --- small changes: second differences of the energy function, at the unit and in the empty medium ---
rng = np.random.default_rng(7); eps = 1e-3; dev = 0.0; dev_vac = 0.0
H = D2 @ D2.T
for _ in range(40):
    u = rng.normal(size=E); u /= np.linalg.norm(u)
    exact = float(u @ H @ u)
    dev = max(dev, abs((V(a0 + eps * u) + V(a0 - eps * u) - 2 * V(a0)) / eps ** 2 - exact))
    dev_vac = max(dev_vac, abs((V(eps * u) + V(-eps * u)) / eps ** 2 - exact))
out["second_difference_vs_empty_medium_matrix_max_dev_at_unit"] = dev
out["second_difference_vs_empty_medium_matrix_max_dev_in_empty_medium"] = dev_vac
w = np.linalg.eigvalsh(H)
out["matrix_of_second_derivatives_least_eigenvalue"] = float(w.min())
out["matrix_of_second_derivatives_zero_eigenvalues"] = int((np.abs(w) < 1e-9).sum())
out["shifts_of_zero_marks"] = 512 - 1

# --- a single ring gaining or losing a whole turn, the numbers then left to settle ---
Q = np.eye(F) - P
base = float(m @ Q @ m)
dE = np.zeros((F, 2))
for j, dlt in enumerate((1.0, -1.0)):
    dE[:, j] = 0.5 * TWO_PI ** 2 * (np.diag(Q) + 2 * dlt * (Q @ m))
order = np.argsort(dE.min(axis=1))
out["whole_turn_changes_lowest_six"] = [{"ring": int(f), "is_own_ring": bool(f in own), "energy_change": float(dE[f].min()),
                                         "ring_field_turns": float(abs(r0[f]) / TWO_PI)} for f in order[:6]]
out["whole_turn_changes_lowest_not_own_ring_nor_of_the_far_unit"] = float(min(dE[f].min() for f in range(F) if D3[f, 0] == 0 and D3[f, far] == 0))
# direct check of that formula for the six lowest
chk = 0.0
for f in order[:6]:
    dlt = 1.0 if dE[f, 0] < dE[f, 1] else -1.0
    m2 = m.copy(); m2[f] += dlt
    r2 = A @ (TWO_PI * (Apinv @ m2)) - TWO_PI * m2
    chk = max(chk, abs(0.5 * float(r2 @ r2) - E0 - dE[f].min()))
out["whole_turn_formula_vs_direct_solve_max_dev"] = chk

# --- stepping to a neighbouring cell: least energy with the shared ring's field held at s ---
steps = []
for f in own:
    s0 = r0[f]; sgn = np.sign(s0)
    Kmat = np.zeros((E + 1, E + 1)); Kmat[:E, :E] = H; Kmat[:E, E] = D2[:, f]; Kmat[E, :E] = D2[:, f]
    rec = {"ring": int(f), "field_at_rest_turns": float(abs(s0) / TWO_PI), "stiffness_1_over_share": float(1 / P[f, f]), "table": []}
    for frac in (0.0, 0.25, 0.5, 0.75, 1.0):
        s = s0 + frac * (sgn * np.pi - s0)
        rhs = np.concatenate([D2 @ (TWO_PI * m), [s + TWO_PI * m[f]]])
        sol, *_ = np.linalg.lstsq(Kmat, rhs, rcond=None)
        a = sol[:E]; r = A @ a - TWO_PI * m
        others = np.abs(r).copy(); others[f] = 0
        rec["table"].append({"ring_field_turns": float(abs(r[f]) / TWO_PI), "energy_above_rest": float(0.5 * r @ r - E0),
                             "half_stiffness_times_square": float(0.5 * (s - s0) ** 2 / P[f, f]),
                             "largest_other_ring_turns": float(others.max() / TWO_PI),
                             "energy_function_minus_fixed_whole_numbers": float(V(a) - 0.5 * r @ r)})
    v, = [c for c in ring_cells[f] if c != 0]
    q2 = np.zeros(NC); q2[v] = 1; q2[far] = -1
    m2 = m.copy(); m2[f] -= D3[f, 0]                    # the unit now counted in the neighbouring cell
    assert np.abs(D3.T @ m2 - q2).max() == 0
    r2 = A @ (TWO_PI * (Apinv @ m2)) - TWO_PI * m2
    rec["energy_in_neighbouring_cell_minus_rest"] = float(0.5 * r2 @ r2 - E0)
    rec["step_height"] = rec["table"][-1]["energy_above_rest"]
    rec["step_height_over_pi2_over_6"] = rec["step_height"] / (np.pi ** 2 / 6)
    rec["step_height_over_energy_of_the_pair_state"] = rec["step_height"] / E0
    steps.append(rec)
out["steps"] = steps
json.dump(out, open("block.json", "w"), indent=1)
print(json.dumps(out, indent=1))
```

### Script: lk_extra.py

```python
"""Extra read-out: resting states of total count one made of a unit, an opposite unit and a second unit,
all held by the step (every ring under half a turn). Static sums on a 48^3 grid of wave vectors."""
import json, collections
import numpy as np
from lk_field import solve, neighbours, shifted, TWO_PI
N = 48
tau, G0, Pdiag = solve(N)
E1 = 0.5 * TWO_PI ** 2 * float((tau[0] ** 2).sum())
def field(cell):
    c, R = cell
    return shifted(tau[c], R)
def ball(src, nmax):
    dist = {src: 0}; q = collections.deque([src])
    while q:
        u = q.popleft()
        if dist[u] >= nmax: continue
        for v, ring in neighbours(*u):
            if v not in dist: dist[v] = dist[u] + 1; q.append(v)
    return dist
A = (0, (0, 0, 0)); tA = field(A)
found = []; tried = 0
for B, nB in ball(A, 4).items():
    if nB < 3: continue
    tAB = tA - field(B)
    if np.abs(tAB).max() >= 0.5: continue
    for Cc, nC in ball(B, 4).items():
        if nC < 3 or Cc == A: continue
        tried += 1
        tot = tAB + field(Cc)
        big = float(np.abs(tot).max())
        if big < 0.5:
            found.append((0.5 * TWO_PI ** 2 * float((tot ** 2).sum()), big, nB, nC))
found.sort()
out = {"grid": N, "energy_of_one_unit_on_this_grid": E1, "arrangements_tried": tried, "arrangements_held": len(found),
       "lowest_five": [{"energy_over_one_unit": e / E1, "largest_ring_turns": b, "steps_A_to_B": nB, "steps_B_to_C": nC} for (e, b, nB, nC) in found[:5]],
       "highest": {"energy_over_one_unit": found[-1][0] / E1},
       "distinct_energies_to_6_digits": len(set(round(e / E1, 6) for (e, b, nB, nC) in found))}
json.dump(out, open("extra.json", "w"), indent=1); print(json.dumps(out, indent=1))
```

### Outputs

Output file: field.json

```text
grid_48:
  N: 48
  G0_four_cells: [0.7701282172, 0.7701282172, 0.7701282172, 0.7701282172]
  energy_on_this_grid: 15.20172168
  share_of_each_ring_in_moving_patterns: [0.3333393615, 0.3333393615, 0.3333393615, 0.3333393615, 0.3333393615, 0.3333393615]
  own_ring_fields_in_turns: [0.3333303193, 0.3333303193, 0.3333303193]
  largest_ring_field_in_turns: 0.3333303193
  ten_largest_ring_fields_in_turns: [0.3333303193, 0.3333303193, 0.3333303193, 0.1666651596, 0.1666651596, 0.1666651596, 0.1666651596, 0.1666651596, 0.1666651596, 0.08530303783]
grid_64:
  N: 64
  G0_four_cells: [0.773145995, 0.773145995, 0.773145995, 0.773145995]
  energy_on_this_grid: 15.26129023
  share_of_each_ring_in_moving_patterns: [0.3333358765, 0.3333358765, 0.3333358765, 0.3333358765, 0.3333358765, 0.3333358765]
  own_ring_fields_in_turns: [0.3333320618, 0.3333320618, 0.3333320618]
  largest_ring_field_in_turns: 0.3333320618
  ten_largest_ring_fields_in_turns: [0.3333320618, 0.3333320618, 0.3333320618, 0.1666660309, 0.1666660309, 0.1666660309, 0.1666660309, 0.1666660309, 0.1666660309, 0.08530303839]
grid_96:
  N: 96
  G0_four_cells: [0.7761632374, 0.7761632374, 0.7761632374, 0.7761632374]
  energy_on_this_grid: 15.32084821
  share_of_each_ring_in_moving_patterns: [0.3333340869, 0.3333340869, 0.3333340869, 0.3333340869, 0.3333340869, 0.3333340869]
  own_ring_fields_in_turns: [0.3333329566, 0.3333329566, 0.3333329566]
  largest_ring_field_in_turns: 0.3333329566
  ten_largest_ring_fields_in_turns: [0.3333329566, 0.3333329566, 0.3333329566, 0.1666664783, 0.1666664783, 0.1666664783, 0.1666664783, 0.1666664783, 0.1666664783, 0.08530303854]
  hops:
    {neighbour: [1, [0, 0, -1]], ring: [0, [0, 0, 0]], field_of_A_on_ring_turns: 0.3333329566, field_of_B_on_ring_turns: -0.3333329566, shared_ring_field_half_way_turns: -0.5, largest_other_ring_half_way_turns: 0.2499997174, energy_half_way: 16.96578599, step: 1.644937785, step_over_pi2_over_6: 1.000002261, distance_between_cell_centres: 1}
    {neighbour: [3, [0, 1, 0]], ring: [4, [0, 1, 0]], field_of_A_on_ring_turns: 0.3333329566, field_of_B_on_ring_turns: -0.3333329566, shared_ring_field_half_way_turns: -0.5, largest_other_ring_half_way_turns: 0.2499997174, energy_half_way: 16.96578599, step: 1.644937785, step_over_pi2_over_6: 1.000002261, distance_between_cell_centres: 1}
    {neighbour: [2, [0, 0, 0]], ring: [5, [0, 0, 0]], field_of_A_on_ring_turns: 0.3333329566, field_of_B_on_ring_turns: -0.3333329566, shared_ring_field_half_way_turns: -0.5, largest_other_ring_half_way_turns: 0.2499997174, energy_half_way: 16.96578599, step: 1.644937785, step_over_pi2_over_6: 1.000002261, distance_between_cell_centres: 1}
  rings_by_step: {1: 3, 2: 6, 3: 12, 4: 24}
  energy_by_step: {1: 6.579721394, 2: 3.289860697, 3: 1.645849432, 4: 0.8430957916}
  cells_by_step: {0: 1, 1: 3, 2: 6, 3: 12, 4: 24, 5: 35, 6: 48}
  pairs:
    {steps: 1, distance: 1, placements: 3, largest_ring_field_turns_min: 0.6666659131, largest_ring_field_turns_max: 0.6666659131, energy_min: 13.15945766, energy_max: 13.15945766}
    {steps: 2, distance: 1.7321, placements: 6, largest_ring_field_turns_min: 0.4999994349, largest_ring_field_turns_max: 0.4999994349, energy_min: 19.73918649, energy_max: 19.73918649}
    {steps: 3, distance: 2.2361, placements: 6, largest_ring_field_turns_min: 0.4146963963, largest_ring_field_turns_max: 0.4146963963, energy_min: 22.95128634, energy_max: 22.95128634}
    {steps: 3, distance: 2.4495, placements: 6, largest_ring_field_turns_min: 0.4186359951, largest_ring_field_turns_max: 0.4186359951, energy_min: 23.10681547, energy_max: 23.10681547}
    {steps: 4, distance: 2.6458, placements: 12, largest_ring_field_turns_min: 0.3711489724, largest_ring_field_turns_max: 0.3711489724, energy_min: 24.44420281, energy_max: 24.44420281}
    {steps: 4, distance: 2.8284, placements: 6, largest_ring_field_turns_min: 0.3768803805, largest_ring_field_turns_max: 0.3768803805, energy_min: 24.67046973, energy_max: 24.67046973}
    {steps: 4, distance: 3.3166, placements: 6, largest_ring_field_turns_min: 0.3847584478, largest_ring_field_turns_max: 0.3847584478, energy_min: 25.13701249, energy_max: 25.13701249}
    {steps: 5, distance: 2.4495, placements: 2, largest_ring_field_turns_min: 0.3333333333, largest_ring_field_turns_max: 0.3333333333, energy_min: 24.44421768, energy_max: 24.44421768}
    {steps: 5, distance: 3, placements: 9, largest_ring_field_turns_min: 0.3495809499, largest_ring_field_turns_max: 0.3509613803, energy_min: 25.08564788, energy_max: 25.14014508}
    {steps: 5, distance: 3.6056, placements: 18, largest_ring_field_turns_min: 0.3649822345, largest_ring_field_turns_max: 0.3711485957, energy_min: 25.91993314, energy_max: 25.9371044}
    {steps: 5, distance: 4.1231, placements: 6, largest_ring_field_turns_min: 0.3644918828, largest_ring_field_turns_max: 0.3644918828, energy_min: 26.36711759, energy_max: 26.36711759}
    {steps: 6, distance: 3.873, placements: 12, largest_ring_field_turns_min: 0.362858396, largest_ring_field_turns_max: 0.362858396, energy_min: 26.30576271, energy_max: 26.30576271}
    {steps: 6, distance: 4, placements: 12, largest_ring_field_turns_min: 0.3487552031, largest_ring_field_turns_max: 0.3658289433, energy_min: 26.36853801, energy_max: 26.54595029}
    {steps: 6, distance: 4.3589, placements: 18, largest_ring_field_turns_min: 0.3552090574, largest_ring_field_turns_max: 0.3557263492, energy_min: 26.78356698, energy_max: 26.82116011}
    {steps: 6, distance: 4.899, placements: 6, largest_ring_field_turns_min: 0.3529908514, largest_ring_field_turns_max: 0.3529908514, energy_min: 27.14318017, energy_max: 27.14318017}
  same_sign_neighbours_largest_ring_turns: 0.4999994349
  two_in_one_cell_largest_ring_turns: 0.6666659131
energy_extrapolated_48_96: 15.43997473
energy_extrapolated_64_96: 15.43996417
energy_two_grids_relative_difference: 0.007775452315
G0_extrapolated: 0.7821982577
energy_in_alpha_hbar_c_over_d: 0.8688038233
share_by_step: {1: 0.426148456, 2: 0.213074228, 3: 0.1065966402, 4: 0.05460473907}
step_over_energy: [0.1065375957, 0.1065375957, 0.1065375957]
tail:
  {R: 4, energy_outside: 2.187916325, R_times_energy_outside_over_2sqrt2pi: 0.9849083829}
  {R: 6, energy_outside: 1.478584612, R_times_energy_outside_over_2sqrt2pi: 0.9983953879}
  {R: 8, energy_outside: 1.109967636, R_times_energy_outside_over_2sqrt2pi: 0.9993219728}
  {R: 10, energy_outside: 0.8873588113, R_times_energy_outside_over_2sqrt2pi: 0.9986295201}
  {R: 12, energy_outside: 0.7433722303, R_times_energy_outside_over_2sqrt2pi: 1.003905222}
  {R: 14, energy_outside: 0.6338296711, R_times_energy_outside_over_2sqrt2pi: 0.9986325905}
  {R: 16, energy_outside: 0.555366402, R_times_energy_outside_over_2sqrt2pi: 1.000010866}
  {R: 20, energy_outside: 0.4464796976, R_times_energy_outside_over_2sqrt2pi: 1.004932392}
  {R: 24, energy_outside: 0.3722480983, R_times_energy_outside_over_2sqrt2pi: 1.00542311}
distance_from_cell_centre_to_its_own_ring_middles: [0.5, 0.5, 0.5]
```

Output file: block.json

```text
contacts: 768
rings: 768
cells: 512
steps_to_the_opposite_unit: 12
singular_values_gap: [3.004902203, 4.922784477e-14]
rank_of_ring_sums: 254
contact_patterns_with_no_ring_sum: 514
share_of_a_ring_in_moving_patterns_min_max: [0.3307291667, 0.3307291667]
energy: 32.25505974
energy_from_the_energy_function_of_the_contact_numbers: 32.25505974
whole_numbers_recovered: True
counts_recovered: True
largest_ring_field_turns: 0.3486958637
own_ring_fields_turns: [0.3486958637, 0.3338582727, 0.3174458637]
gradient_max: 4.710121182e-14
second_difference_vs_empty_medium_matrix_max_dev_at_unit: 1.548977124e-08
second_difference_vs_empty_medium_matrix_max_dev_in_empty_medium: 3.552713679e-15
matrix_of_second_derivatives_least_eigenvalue: -3.587347664e-14
matrix_of_second_derivatives_zero_eigenvalues: 514
shifts_of_zero_marks: 511
whole_turn_changes_lowest_six:
  {ring: 637, is_own_ring: False, energy_change: -0.5550841979, ring_field_turns: 0.3486958637}
  {ring: 0, is_own_ring: True, energy_change: -0.5550841979, ring_field_turns: 0.3486958637}
  {ring: 1, is_own_ring: True, energy_change: 0.03068041443, ring_field_turns: 0.3338582727}
  {ring: 490, is_own_ring: False, energy_change: 0.03068041443, ring_field_turns: 0.3338582727}
  {ring: 2, is_own_ring: True, energy_change: 0.6786163522, ring_field_turns: 0.3174458637}
  {ring: 489, is_own_ring: False, energy_change: 0.6786163522, ring_field_turns: 0.3174458637}
whole_turn_changes_lowest_not_own_ring_nor_of_the_far_unit: 5.355992357
whole_turn_formula_vs_direct_solve_max_dev: 1.953992523e-14
steps:
  ring: 0
  field_at_rest_turns: 0.3486958637
  stiffness_1_over_share: 3.023622047
  table:
    {ring_field_turns: 0.3486958637, energy_above_rest: 0, half_stiffness_times_square: 0, largest_other_ring_turns: 0.3486958637, energy_function_minus_fixed_whole_numbers: 0}
    {ring_field_turns: 0.3865218977, energy_above_rest: 0.08539626252, half_stiffness_times_square: 0.08539626252, largest_other_ring_turns: 0.3484268659, energy_function_minus_fixed_whole_numbers: -1.421085472e-14}
    {ring_field_turns: 0.4243479318, energy_above_rest: 0.3415850501, half_stiffness_times_square: 0.3415850501, largest_other_ring_turns: 0.3481578682, energy_function_minus_fixed_whole_numbers: 0}
    {ring_field_turns: 0.4621739659, energy_above_rest: 0.7685663627, half_stiffness_times_square: 0.7685663627, largest_other_ring_turns: 0.3478888705, energy_function_minus_fixed_whole_numbers: 7.105427358e-15}
    {ring_field_turns: 0.5, energy_above_rest: 1.3663402, half_stiffness_times_square: 1.3663402, largest_other_ring_turns: 0.3476198727, energy_function_minus_fixed_whole_numbers: 0}
  energy_in_neighbouring_cell_minus_rest: -0.5550841979
  step_height: 1.3663402
  step_height_over_pi2_over_6: 0.8306352381
  step_height_over_energy_of_the_pair_state: 0.04236049201
  ring: 1
  field_at_rest_turns: 0.3338582727
  stiffness_1_over_share: 3.023622047
  table:
    {ring_field_turns: 0.3338582727, energy_above_rest: 0, half_stiffness_times_square: 0, largest_other_ring_turns: 0.3486958637, energy_function_minus_fixed_whole_numbers: 7.105427358e-15}
    {ring_field_turns: 0.3753937045, energy_above_rest: 0.1029662046, half_stiffness_times_square: 0.1029662046, largest_other_ring_turns: 0.3485982641, energy_function_minus_fixed_whole_numbers: 0}
    {ring_field_turns: 0.4169291363, energy_above_rest: 0.4118648182, half_stiffness_times_square: 0.4118648182, largest_other_ring_turns: 0.3485006646, energy_function_minus_fixed_whole_numbers: 0}
    {ring_field_turns: 0.4584645682, energy_above_rest: 0.926695841, half_stiffness_times_square: 0.926695841, largest_other_ring_turns: 0.3484030651, energy_function_minus_fixed_whole_numbers: 0}
    {ring_field_turns: 0.5, energy_above_rest: 1.647459273, half_stiffness_times_square: 1.647459273, largest_other_ring_turns: 0.3483054655, energy_function_minus_fixed_whole_numbers: -3.552713679e-14}
  energy_in_neighbouring_cell_minus_rest: 0.03068041443
  step_height: 1.647459273
  step_height_over_pi2_over_6: 1.001535141
  step_height_over_energy_of_the_pair_state: 0.0510759951
  ring: 2
  field_at_rest_turns: 0.3174458637
  stiffness_1_over_share: 3.023622047
  table:
    {ring_field_turns: 0.3174458637, energy_above_rest: 0, half_stiffness_times_square: 0, largest_other_ring_turns: 0.3486958637, energy_function_minus_fixed_whole_numbers: 0}
    {ring_field_turns: 0.3630843977, energy_above_rest: 0.124314165, half_stiffness_times_square: 0.124314165, largest_other_ring_turns: 0.3491276605, energy_function_minus_fixed_whole_numbers: 0}
    {ring_field_turns: 0.4087229318, energy_above_rest: 0.49725666, half_stiffness_times_square: 0.49725666, largest_other_ring_turns: 0.3495594574, energy_function_minus_fixed_whole_numbers: 0}
    {ring_field_turns: 0.4543614659, energy_above_rest: 1.118827485, half_stiffness_times_square: 1.118827485, largest_other_ring_turns: 0.3499912542, energy_function_minus_fixed_whole_numbers: 0}
    {ring_field_turns: 0.5, energy_above_rest: 1.98902664, half_stiffness_times_square: 1.98902664, largest_other_ring_turns: 0.350423051, energy_function_minus_fixed_whole_numbers: 0}
  energy_in_neighbouring_cell_minus_rest: 0.6786163522
  step_height: 1.98902664
  step_height_over_pi2_over_6: 1.209183201
  step_height_over_energy_of_the_pair_state: 0.06166556988
```

Output file: extra.json

```text
grid: 48
energy_of_one_unit_on_this_grid: 15.20172168
arrangements_tried: 1260
arrangements_held: 1206
lowest_five:
  {energy_over_one_unit: 2.254513397, largest_ring_turns: 0.3989781059, steps_A_to_B: 3, steps_B_to_C: 3}
  {energy_over_one_unit: 2.254513397, largest_ring_turns: 0.3989781059, steps_A_to_B: 3, steps_B_to_C: 3}
  {energy_over_one_unit: 2.254513397, largest_ring_turns: 0.3989781059, steps_A_to_B: 3, steps_B_to_C: 3}
  {energy_over_one_unit: 2.254513397, largest_ring_turns: 0.3989781059, steps_A_to_B: 3, steps_B_to_C: 3}
  {energy_over_one_unit: 2.254513397, largest_ring_turns: 0.3989781059, steps_A_to_B: 3, steps_B_to_C: 3}
highest: {energy_over_one_unit: 2.963038188}
distinct_energies_to_6_digits: 82
```
