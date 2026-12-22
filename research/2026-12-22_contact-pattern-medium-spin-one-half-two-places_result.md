# Spin one-half on the one-number-per-contact medium, tested in two places — RESULT: A HALF UNIT IS FOUND IN BOTH PLACES; THE ELECTRON'S SPIN NOT YET IN EITHER

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Algebra, one linear least-squares solve and
the eigenvalues of one fixed matrix on each of three finite blocks of the net, eigenvalues of
four-by-four matrices at sampled wave vectors, and sums over small meshes of wave vectors. No
engine code, no time-stepped simulation, no relaxation by repeated steps, no KB or manuscript
edit, no claim minted, no matrix row, no status changed.

Prereg-file: research/2026-12-22_contact-pattern-medium-spin-one-half-two-places_prereg.md
Prereg-commit: 51f349bfc75d1789438ea3f5e469ac1e37c1fe6d

**What this is.** The result of the step that follows
`research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md`. The claim,
the meanings of "half a unit" on a net, the method and the pass tests were committed before
anything was computed (commit `51f349b`). Nothing in the frozen part was changed afterwards.
Read-outs that the frozen part did not list are marked "extra".

**Grant's choice.** *Grant* (2026-12-22, 14:01Z): "Spin one-half, brought forward", on the
choice put to him after the one-angle result.

**What this is not.** No spin was put in and nothing was added to the medium. The electron's
mass, its width and the muon were not attempted.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch. Everything computed here is mine and has not been checked by anyone else.

---

## 0. One screen

- **The medium already carries half a unit of turning in both places that were tested, and in
  neither can it be the electron's spin as the medium stands.**
- **Place 1, the two counts together.** A charge near a pole is the textbook case, and the net
  shows it cleanly. One cell unit sends a third of a turn of ring sum through each of the
  three rings of its cell. A sphere unit hopping near it has a lowest level that is twofold,
  on all three blocks, to one part in $10^{15}$; with no pole it is single. Above it the
  levels come in groups of 2, 4, 6, where a plain particle has 1, 3, 5, and the spacing
  matches a charge in the field of a pole in a round box to 0.1 per cent. This half unit is
  the real thing: $\hbar/2$ of angular momentum in the joint field, and by a standard result
  the pair also obeys the exclusion rule. **But the pair is not the electron.** It carries a
  whole pole, 68.5 times $e$ in strength. It weighs at least $29.8\,\hbar c/d$, which is the
  electron's rest energy only at a grain of $1.15\times10^{-11}$ m, two million times the
  loosest bound. And the pole does not hold the charge: no level lies below that of a free
  charge. A pair with no net pole has no half unit.
- **Place 2, the moving count's two-part waves.** At the corner point P of the zone the moving
  unit's levels meet in pairs, and close to P each pair is a two-part wave with one speed in
  every direction, $v=\sqrt{2/3}\,t\,d/\hbar$, and a hand. The net's own half-turns about x and
  about y, done in the two orders, differ by a sign on these waves, exactly, which is how a
  half unit turns. The wave's own circulating flow gives the magnetic moment of a spin
  one-half with $g=2$. **But it is not the electron's spin.** The lowest state of the charge
  is single and sits elsewhere, 1.27 hops below the nearer crossing. Both crossings at one
  level have the same hand, so no rest energy can join them. The speed is set by the hop and
  equals light's only by choice, and then other waves of the same charge go at twice the
  speed of light. And the count is any whole number: nothing excludes two units from one
  state.
- **Where the sign in place 2 comes from.** The net's two half-turns do not commute: done in
  the two orders they land one step of the net apart, one cube side. A wave at P has half a
  wavelength in a cube side. The sign is that half wavelength. It belongs to where the wave
  sits in the zone, and nothing is turning in space.
- **What has to be true** (no mechanism named): the charge has to obey exclusion; its lowest
  states have to be two-part, with both hands at one level; and the speed of those waves has
  to be light's. There is a published model of the same kind of medium (an angle on each link
  of a net, a ring term, a cost for the count) in which the first two hold once a sign is put
  into the ring term: Levin and Wen's rotor model (§5). It reports the same two limits found
  here: the plain model's charges are not fermions, and the fermions' speed equals light's
  only by tuning.
- All nine frozen expectations came out as written.

## 1. The frozen tests and how each came out

**Place 1: the two counts together.**

- Frozen (P1): "P1 phase round the unit's own rings: with one cell unit in the middle cell of a block made of whole cells, the lowest-energy field sends a third of a turn of ring sum through each of the three rings of that cell, to within 1e-9 of a turn, so that a sphere unit carried once round any one of them returns with its phase turned by a third of a turn" **Holds**, to $1.2\times10^{-15}$ of a turn on all three blocks (§2.1).
- Frozen (P2): "P2 twofold lowest state: for one sphere unit hopping on that block in the field of the cell unit, the lowest level is twofold (its two energies equal to within 1e-8 of the hop t) and the next level lies at least a hundred times that tolerance above, at each of the three block sizes; with no cell unit the lowest level on the same blocks is single" **Holds**: twofold to $2\times10^{-15}$ of a hop, with gaps of 0.16, 0.095 and 0.062 hops above it; single with no cell unit (§2.2).
- Frozen (K1): "K1 no pole on the electron: the object that carries the half unit carries no net cell unit" **Fails**: the pair carries one cell unit, and a pair with none has no half unit (§2.4).
- Frozen (K2): "K2 weight: the object's rest energy can equal the electron's 0.510999 MeV at a grain no larger than 6e-18 m" **Fails**: the pair weighs at least $29.8\,\hbar c/d$, which needs $d\ge1.15\times10^{-11}$ m (§2.4).
- Frozen (K3): "K3 holds together: the sphere unit has a state bound to the cell unit, that is a level below the lowest level of a free sphere unit, which lies 3 hops below the middle of its range" **Fails**: no level lies below that of a free unit, on any block and in general (§2.4).

**Place 2: the moving count's two-part waves.**

- Frozen (W1): "W1 two parts, one speed: at the zone corner P the moving unit's levels at plus and minus root-3 hops are each twofold, and to first order in the offset from P each splits in two with the same speed in every direction: the three-by-three matrix M of the first-order problem satisfies M times its transpose equal to v squared times the unit matrix to within 1e-9, with no common slope" **Holds**, with $v=\sqrt{2/3}\,t\,d/\hbar$, to $1.1\times10^{-15}$ (§3.1).
- Frozen (W2): "W2 handed: the determinant of M is not zero, the turning number of the upper branch on a small sphere round the point is plus or minus 1, and for the same level it has the same sign at P and at minus P" **Holds**: $-1$ at both P and $-$P at the level $\sqrt3$, $+1$ at both at the level $-\sqrt3$ (§3.2).
- Frozen (W3): "W3 a full turn reverses the sign: on each twofold level at P, the net's own half-turn motions about a line along x and a line along y, both of which keep P, give results that differ by a factor of exactly minus 1 when applied in the two orders, to within 1e-9" **Holds**: the factor is $-1$ on both twofold levels, to $6\times10^{-16}$ (§3.3).
- Frozen (W4): "W4 moment: the circulating flow of the two-part wave gives a magnetic moment of size e times v over twice the offset, along the line of the offset, which is that of a spin one-half with g = 2 and an inertia equal to its energy from the level at P divided by v squared: the computed size times twice the offset over e times v lies within 5 per cent of 1 at an offset of 0.01/d along [100], [110] and [111]" **Holds**: 0.985 to 1.015 at $0.01/d$ (§3.4).
- Frozen (E1): "E1 at rest: the lowest state of one sphere unit is two-part" **Fails**: the lowest state is single (§3.5).
- Frozen (E2): "E2 both hands: two-part waves of opposite hand meet at one level and one wave vector, so that a rest energy can join them" **Fails**: one hand only at each level (§3.5).
- Frozen (E3): "E3 speed: the two-part wave's speed v can be set equal to light's without any wave of the same unit going faster than light" **Fails**: $v=c$ needs $t=1.2247\,\hbar c/d$, and the fastest wave of the same unit then goes at twice the speed of light (§3.5).
- Frozen (E4): "E4 exclusion: two units cannot be put in the same state" **Fails**: the count is any whole number (§3.5).

**Verdicts.**

- Frozen (Half): "A HALF UNIT IS FOUND in the two counts together if P1 and P2 hold, and in the two-part waves if W1, W2 and W3 hold; otherwise NOT FOUND there" **A HALF UNIT IS FOUND in both places**: by P1 and P2 in the two counts together, and by W1, W2 and W3 in the two-part waves.
- Frozen (Electron): "THE ELECTRON'S SPIN IS FOUND in a place only if the half unit is found there and every kill test of that place holds (K1 to K3 for the two counts together, E1 to E4 for the two-part waves); otherwise NOT YET, with what is missing" **NOT YET, in either place.** Missing in the two counts together: an object with no pole (K1), an allowed weight (K2) and a hold between the two units (K3). Missing in the two-part waves: that they be the charge's lowest states (E1), both hands at one level (E2), light's speed with nothing faster (E3) and exclusion (E4).

## 2. Place 1: the two counts together

### 2.1 The blocks and the pole's lines (P1)

Each block is one cell and every cell whose centre lies within $R$ of its centre, with all
their rings, contacts and spheres. A cell of this net has three rings of ten and fourteen
spheres; two of the spheres lie on the cell's three-fold line and belong to all three rings.

| $R$ | cells | spheres | contacts | rings | independent closed paths | rank of the ring matrix |
|---|---|---|---|---|---|---|
| 4 | 99 | 238 | 315 | 177 | 78 | 78 |
| 6 | 302 | 576 | 786 | 513 | 211 | 211 |
| 8 | 757 | 1,232 | 1,719 | 1,245 | 488 | 488 |

The last two columns agree, so in each block every closed path of contacts is a sum of the
block's rings, and the phase a charge gathers on any closed path is fixed by the ring sums.

With one cell unit in the middle cell, the least-energy field sends exactly one turn out of
that cell and nothing out of any other, and a third of a turn through each of the middle
cell's three rings (largest departure from a third: $1.2\times10^{-15}$ of a turn). The ring
energy of the field on the three blocks is 13.39, 14.01 and 14.37 $\kappa$, rising towards
the $15.44\,\kappa$ of the unbounded net as the block grows.

So a sphere unit carried once round any ring of the pole's own cell comes back with its phase
turned by a third of a turn. P1 holds.

### 2.2 The lowest state is twofold (P2)

One sphere unit hopping on the block, each hop carrying the phase of its contact's angle.
Energies in hops; the free unit's range on the unbounded net runs from $-3$ to $3$.

| $R$ | lowest two levels, pole | their difference | gap to the next | lowest level, no pole | its gap to the next |
|---|---|---|---|---|---|
| 4 | $-2.809352$, $-2.809352$ | $9\times10^{-16}$ | 0.1614 | $-2.853316$ | 0.1438 |
| 6 | $-2.888291$, $-2.888291$ | $1.3\times10^{-15}$ | 0.0954 | $-2.915295$ | 0.0846 |
| 8 | $-2.930652$, $-2.930652$ | $1.8\times10^{-15}$ | 0.0616 | $-2.947862$ | 0.0531 |

With the pole the lowest level is twofold at every size. With no pole it is single. P2 holds.

*Extra: the groups above it.* Counting levels that lie within a quarter of the first gap of
each other:

| $R$ | group sizes, pole | group sizes, no pole | second group over first, pole | the same, no pole |
|---|---|---|---|---|
| 4 | 2, 4, 8 | 1, 3, 5, 1 | 1.907 | 1.986 |
| 6 | 2, 4, 6, 2 | 1, 3, 5, 1 | 1.911 | 2.008 |
| 8 | 2, 4, 6, 2 | 1, 3, 5, 1 | 1.917 | 2.025 |
| round box, continuum | 2, 4, 6, 2 | 1, 3, 5, 1 | 1.918 | 2.046 |

The last two columns are the height of the second group above the bottom of the free range
($-3$) over the height of the first. The continuum row is the textbook problem of a charge in
a round box: with no pole the states have whole units of turning, 0, 1, 2, and come in groups
of 1, 3, 5; with a pole of this strength they have 1/2, 3/2, 5/2 and come in groups of 2, 4,
6 (the heights are the squares of the first zeros of Bessel functions of order 0.866, 1.936
and 2.958 with the pole and 1/2, 3/2, 5/2 without). At $R=4$ the groups of 6 and 2 are not
yet apart. The net reproduces the half-unit ladder, groups and spacing both.

On the net the groups of 4 and 6 are split a little (by $4\times10^{-3}$ of a hop at $R=8$),
because the net has only a three-fold turn and three half-turns about the cell. The lowest
pair is not split at all: those turns keep it exactly twofold.

*Check: where the string goes does not matter.* The pole is put in by a string of whole turns
led out of the block. Led out by a different way, the lowest twelve levels change by less
than $5\times10^{-15}$.

### 2.3 The standard result behind it

*Standard.* A charge and a pole at rest carry angular momentum in their joint field, along
the line joining them, the same at every distance (Thomson 1904). In this medium's terms the
charge's lines are the contact momentum, of which a sphere unit sends out $\hbar$ in all, and
the pole's lines are the ring sum, of which a cell unit sends out one full turn, $2\pi$.
Thomson's integral gives the product of the two over $4\pi$:

$$L=\frac{\hbar\cdot2\pi}{4\pi}=\frac{\hbar}{2}.$$

No $\kappa$, $\rho$ or $d$ is in it. It rests on the two units being tied (their product is
$h$; whole-turns result, test H2) and on both fields falling as the inverse square at long
distance, which the same test found (the product of the two coefficients is 1/4 to within
1.2 per cent on the three directions tried). §2.2 is the same statement seen on the net
itself: a lowest level of two states, then four, then six.

*Standard.* A spinless charge with a spinless pole "may bear net half-integer spin", and the
pair then obeys the usual connection of spin and statistics (Goldhaber 1976). So this pair is
the one object found on this branch so far that would obey the exclusion rule.

### 2.4 The kill tests (K1 to K3)

- **K1, no pole on the electron: fails.** The pair carries one cell unit, which is 68.5 times
  $e$ in the same units of force. No way round it exists within this place: with a cell unit
  and its opposite the net lines through any far path are zero, the phase round it is a whole
  number of turns, and the half unit is gone.
- **K2, weight: fails.** The pair weighs at least the cell unit's $29.8\,\hbar c/d$. That is
  the electron's 0.510999 MeV only at $d\ge1.15\times10^{-11}$ m, which is $1.9\times10^{6}$
  times the loosest bound on the grain ($6\times10^{-18}$ m).
- **K3, holds together: fails.** On every block the lowest level with the pole lies above the
  lowest level without it (by 0.044, 0.027 and 0.017 hops) and both lie above $-3$. This is
  general: giving the hops phases can only raise the lowest level, because the sum of the hop
  terms is largest when every term has the same sign. A pole by itself pushes a spinless
  charge away from it; it does not bind it.

## 3. Place 2: the moving count's two-part waves

### 3.1 Two parts, one speed (W1)

The moving unit's levels are $-t\,\varepsilon(\mathbf k)$, with $\varepsilon$ the eigenvalues of
the net's neighbour matrix. At the points where they meet:

| Point | $\varepsilon$ |
|---|---|
| Zone centre | 3 (single), $-1$ (threefold) |
| H | $-3$ (single), 1 (threefold) |
| P and $-$P | $\sqrt3$ (twofold), $-\sqrt3$ (twofold) |

Close to P the two states of a twofold level are governed, to first order in the offset
$\mathbf q$, by a two-by-two matrix $\sum_{ij}q_iM_{ij}\sigma_j$ plus a common slope. At both
levels, at P and at $-$P:

- $MM^{\mathsf T}=v^2\cdot1$ with $v=0.8164966=\sqrt{2/3}$ (in $t\,d/\hbar$), to $1.1\times10^{-15}$;
- the common slope is zero, to $5\times10^{-16}$.

So the first-order problem is $v\,\mathbf q\cdot\boldsymbol\sigma'$ with $\boldsymbol\sigma'$ the
three two-by-two matrices in a turned frame: the two levels part as $\pm v|\mathbf q|$, the
same in every direction. This is the massless two-part wave equation (Weyl's). It is
unchanged when the offset and the two-part index are turned together, and the index then
turns as a half unit. W1 holds.

### 3.2 Handed (W2)

$\det M/v^3$ is $-1$ at the level $\sqrt3$ and $+1$ at the level $-\sqrt3$, and the same at P
and at $-$P. The turning number of each branch on a small sphere (radius $0.05/d$) round each
meeting point, in the convention in which the upper branch of $\mathbf q\cdot\boldsymbol\sigma$
counts $+1$, branches numbered from the lowest $\varepsilon$:

| Point | branch 1 | branch 2 | branch 3 | branch 4 |
|---|---|---|---|---|
| P | $-1$ | $+1$ | $+1$ | $-1$ |
| $-$P | $-1$ | $+1$ | $+1$ | $-1$ |
| Zone centre | $+2$ | 0 | $-2$ | 0 |
| H | 0 | $-2$ | 0 | $+2$ |
| Sum | 0 | 0 | 0 | 0 |

All are whole numbers to $10^{-14}$. The upper branch of the crossing at $\sqrt3$ (branch 4)
has $-1$ at both P and $-$P, and the upper branch of the crossing at $-\sqrt3$ (branch 2) has
$+1$ at both. W2 holds.

*Extra.* Every column adds to zero, as the theorem of Nielsen and Ninomiya requires, and the
table shows how: the two two-part crossings of one hand at a level are paid for by one
threefold point of size 2 and the other hand, at the zone centre or at H. The threefold points
are three-part waves with speeds $\pm\sqrt2$ and 0, which turn as a whole unit.

### 3.3 A full turn reverses the sign (W3)

The motions that map the net onto itself were found from the positions of the four spheres
of the repeating cell: 24 of them up to steps of the net, as the net's space group has.
Twelve keep P. Each commutes with the neighbour matrix at its point (to $3\times10^{-15}$).

For the half-turns about a line along x and a line along y, the product "first, second, first
undone, second undone" on each level:

| Point | Level | Factor |
|---|---|---|
| P | $-\sqrt3$ (twofold) | $-1$ (to $6\times10^{-16}$) |
| P | $+\sqrt3$ (twofold) | $-1$ (to $4\times10^{-16}$) |
| H | $-3$ (single), $+1$ (threefold) | $+1$ |
| Zone centre | $-1$ (threefold), $+3$ (single) | $+1$ |

W3 holds. On the two-part waves at P the net's two half-turns give opposite signs in the two
orders, which is how a half unit turns, and on every other level tried they agree, which is
how a whole unit turns.

*Where the sign comes from (extra).* The two motions themselves do not commute. Done in the
two orders they land the net shifted by one of its own steps, $A(1,-1,-1)$, which up to steps
that cost a whole turn of phase at P is one cube side along one axis. A wave at P has
wavelength $2A$ along each axis, so over one cube side it changes sign. At H and at the zone
centre the same step costs a whole turn. So the sign is the wave's own half wavelength across
a step of the net. This is the same fact that the literature states from the other side: on
this net, at P, the translation phases turn a half unit into a whole one for a wave that has
spin (Bradlyn and others). Here the wave has none, and they turn a whole unit into a half.

### 3.4 The moment (W4)

The magnetic moment of the two-part wave from its own circulating flow of charge, by the
formula of Xiao, Chang and Niu, as a multiple of $e\,v/(2|\mathbf q|)$:

| Offset | [100] | [110] | [111] |
|---|---|---|---|
| $0.01/d$ | 0.9988 to 1.0011 | 0.9988 to 1.0011 | 0.9848 to 1.0154 |
| $0.001/d$ | 0.9999 to 1.0001 | 0.9999 to 1.0001 | 0.9985 to 1.0015 |

(the range is over the two branches of each of the two crossings). It lies along the line of
the offset, against it at the level $\sqrt3$ and with it at the level $-\sqrt3$ (for the sign
of charge the formula is written for), the same for both branches of a crossing. W4 holds: within 1.6 per cent at $0.01/d$.

Read as the moment of a spin one-half with inertia $E/v^2$, where $E=v\hbar|\mathbf q|$ is the
energy from the level at P, that is $g=2$. Read as a plain circulation with $g=1$ it would be
a whole unit of turning. The moment alone cannot tell the two apart; W1 and W3 are what say
half.

### 3.5 The kill tests (E1 to E4)

- **E1, at rest: fails.** The lowest state of one sphere unit is the single state at the zone
  centre ($\varepsilon=3$). The two crossings lie 1.268 and 4.732 hops above it. With the sign
  of the hop reversed the lowest state is the single state at H. Either way it is single
  and turns as a whole unit (§3.3).
- **E2, both hands: fails.** At one level the crossings at P and at $-$P have the same hand.
  The other hand sits at the other level, $2\sqrt3=3.46$ hops away, and in the threefold
  points. A rest energy is a term that joins the two hands at one level and one wave vector,
  and there is nothing here for it to join.
- **E3, speed: fails.** $v=c$ needs $t=1.2247\,\hbar c/d$. The fastest wave of the same unit,
  $1.633\,t\,d/\hbar$, then goes at 2.0 times the speed of light.
- **E4, exclusion: fails.** The count on a sphere is any whole number, and two units can
  share a state. Measured: the chance that electrons breach the exclusion rule is below
  $4.2\times10^{-29}$.

## 4. What the two half units are (mine)

- The half unit of place 1 is an angular momentum in the plain sense: it sits in the joint
  field of the two units, it is $\hbar/2$ at every distance, it shows in the levels as groups
  of 2, 4, 6, and it brings the exclusion rule with it. It is the right kind of thing and it
  is on the wrong object, one that carries a pole.
- The half unit of place 2 is a property of where a wave sits in the zone. In every algebraic
  respect it is spin one-half: two parts, one speed, a sign under the net's turns, a joint
  turning of the offset and the index, $g=2$. It is how nets are known to give relativistic
  two-part particles. It is on the right object, the charge, and in the wrong states: high
  ones, of one hand, with no exclusion.
- The two do not add up to an electron as the medium stands. Each has what the other lacks,
  which is worth saying plainly and not building on: nothing here shows they can be combined.
- Neither touches the scale problem. A two-part wave of this kind has no rest energy at all.
  *Standard* (from memory, not retrieved today): for such waves a rest energy is the term
  that joins the two hands, and it can be small without tuning. That is the usual reason the
  electron's mass can be small against the scale of the grain, and it is why the earlier note
  suggested that spin may have to come before the mass. This result does not weaken that
  suggestion. It shows that the spin does not come for free.

## 5. What has to be true (no mechanism named)

For the charge of this medium to have the electron's spin:

1. the charge obeys the exclusion rule (E4);
2. the charge's lowest states are two-part waves (E1), with both hands at one level (E2);
3. those waves go at the speed of light, and nothing of the same charge goes faster (E3);
4. no net pole goes with it (K1).

*Standard, published* (retrieved 2026-12-22; read through a summarising tool, not line by
line). M. Levin and X.-G. Wen, "Quantum ether: photons and electrons from a rotor model",
arXiv:hep-th/0507118. Their medium is of the same kind as this branch's: "a quantum rotor
model with rotors on the links of a cubic lattice", with a cost for the count at each vertex,
a cost for the whole number on each link, and a ring term round each square. Its long waves
are light. What they report, in their own section numbers:

- As it stands the charges are bosons (their §II.E). That agrees with E4.
- With a sign put into the ring term that depends on the whole numbers on the links at the
  ring, the hopping algebra gains a minus sign, "This sign makes all the difference", and the
  charges are fermions (their §III). That is requirement 1.
- With further changes, among them half a turn of phase through each doubled square, the
  fermions' levels meet at points at the top of their filled states and the long-wave theory
  is "QED with four species of massless Dirac fermions" (their §IV). That is requirement 2.
- The speed of light and the speed of the fermions "are not the same"; they are made equal
  by tuning the hop (their §IV). That agrees with E3, and requirement 3 is not met there
  either.
- They state that they do not know how to get one-handed particles such as neutrinos this
  way, and that the masslessness of the fermions is a difficulty.

That model is on a cubic net with rings of four. Whether its sign can be put on the srs net
with rings of ten, and what it does there, has not been looked at. It would be a changed
assumption (it alters the ring term, assumption P) and needs its own frozen note. It is named
here as a published case, not proposed as this medium's law.

The corpus's own position is a third place, not tested here: Axiom 1 holds that each node's
rotational freedom is the origin of spin, and Grant's lean of 2026-12-21 on a sphere's
surface as the phase space of its spin points the same way.

- `manuscript/ave-kb/vol1/axioms-and-lattice/ch1-fundamental-axioms/axiom-definitions.md`:16: "The Cosserat microrotational DOF *is* the substrate-native origin of intrinsic spin"

## 6. The frozen expectations

| | Expected | Found |
|---|---|---|
| X1 | P1 holds exactly | right |
| X2 | P2 holds at all sizes; groups 2, 4, 6 against 1, 3, 5; ratios near 1.92 and 2.05 | right (1.917 and 2.025 at $R=8$) |
| X3 | K1, K2, K3 fail | right |
| X4 | W1 holds with $v=0.8165$ | right |
| X5 | W2 holds; threefold points carry 2, 0; sums vanish | right |
| X6 | W3 holds on both twofold levels; plus 1 at H | right |
| X7 | W4 holds | right |
| X8 | E1 to E4 fail | right |
| X9 | A half unit in both places; the electron's spin in neither | right |

## 7. Checks, and departures from the frozen method

- The radius of a block is measured between cell centres. The block is the union of whole
  cells, as written.
- "Upper branch" in W2 and in §3.2 is the upper branch of the neighbour matrix's eigenvalue
  $\varepsilon$. The energy is $-t\varepsilon$, so in energy it is the lower one. The test
  compares signs at P and $-$P and is not affected.
- W4 was read on both branches of both crossings, and also at $0.001/d$, which the frozen
  method lists. The frozen test names the offset $0.01/d$; the range there is 0.985 to 1.015.
- The mesh on the small sphere is 48 by 96; the turning numbers are whole to $10^{-14}$.
- The pole's field is the least-energy field of the block with nothing imposed at its edge.
  The lowest level's twofoldness is exact on such a block because the block has the cell's
  three-fold turn and half-turns; it would be split on a block cut without them.
- The neighbour matrix was checked against the motions of the net: every motion that keeps
  a point commutes with the matrix there.
- The cube of the net's third-turn about [111] is $+1$ on every level at P, H and the zone
  centre; it decides nothing and is not used.
- An option of the script that leads the string out by another way was added for the check
  in §2.2. The output printed below is from the script as printed, with that option off, and
  is identical to the first output.
- The pole is held still. Its own motion, and the state of the pole and the charge together,
  were not worked.

## 8. Sources

Retrieved 2026-12-22 unless marked.

- J. J. Thomson 1904, as given in K. A. Milton, "Theoretical and experimental status of
  magnetic monopoles", arXiv:hep-ex/0602040, eqs. 2.3 and 2.4.
- A. S. Goldhaber, "Connection of spin and statistics for charge-monopole composites", Phys.
  Rev. Lett. 36, 1122 (1976) (abstract).
- R. Jackiw and C. Rebbi, Phys. Rev. Lett. 36, 1116 (1976); P. Hasenfratz and G. 't Hooft,
  Phys. Rev. Lett. 36, 1119 (1976) (titles and places only; not read).
- H. B. Nielsen and M. Ninomiya, Nucl. Phys. B 185, 20 (1981); B 193, 173 (1981); Phys. Lett.
  B 105, 219 (1981) (statement of the theorem from an encyclopaedia page; papers not read).
- B. Bradlyn, J. Cano, Z. Wang, M. G. Vergniory, C. Felser, R. J. Cava and B. A. Bernevig,
  "Beyond Dirac and Weyl fermions: Unconventional quasiparticles in conventional crystals",
  arXiv:1603.03093 (read in part).
- D. Xiao, M.-C. Chang and Q. Niu, "Berry phase effects on electronic properties",
  arXiv:0907.2021, §IV.A (read in part).
- M. Tsuchiizu, Phys. Rev. B 94, 195426 (2016), arXiv:1609.09762 (retrieved for the last
  step).
- M. Levin and X.-G. Wen, "Quantum ether: photons and electrons from a rotor model",
  arXiv:hep-th/0507118 (read through a summarising tool); M. Levin and X.-G. Wen, "Fermions,
  strings, and gauge fields in lattice spin models", Phys. Rev. B 67, 245316 (2003),
  arXiv:cond-mat/0302460 (abstract).
- C. Curceanu and others, "Test of the Pauli Exclusion Principle in the VIP-2 underground
  experiment", arXiv:1705.02165.
- Zeros of Bessel functions for the round box: computed with the standard library routine.
- Branch notes named in the text.

## Appendix: script and output

Run with the corpus's source folder unchanged. Python 3.13, numpy 2.5 (the zeros of Bessel
functions quoted in §2.2 were found separately with scipy 1.18). The script uses the loader
and the repeating-cell builder printed in the appendix of the first result on this medium
(corpus_loader.py, cp_bloch.py). Run as: python3 sp_sums.py 4 6 8.

### Script: sp_sums.py

```python
"""Spin one-half in two places, on the one-number-per-contact medium on the srs net.
Place 1: one sphere unit hopping on a finite block of whole cells in the fixed field of one cell unit.
Place 2: the moving unit's two-part waves at the zone corner P.
Static linear algebra only: one least-squares solve and one eigenvalue problem per block,
four-by-four matrices at sampled wave vectors. Units d = t = hbar = 1."""
import os, sys, json, collections, itertools
import numpy as np
from cp_bloch import Cell, PRIM, PINV, A_CUBE
C = Cell(); TWO_PI = 2 * np.pi
out = {}

# ---------------- geometry from labels (as in the lock's field script) ----------------
def ring_labels(g):
    pts = set()
    for (e, s, R) in C.rings[g]:
        a, b, T = C.edges[e]
        pts.add((a, tuple(R))); pts.add((b, tuple(int(x + y) for x, y in zip(R, T))))
    return pts
def lab_pos(lab):
    a, R = lab
    return C.bpos[a] + np.array(R) @ PRIM
cell_ctr = []
for trip in C.cells:
    pts = set()
    for (g, S) in trip:
        for (a, R) in ring_labels(g): pts.add((a, tuple(int(x + y) for x, y in zip(R, S))))
    assert len(pts) == 14
    cell_ctr.append(np.mean([lab_pos(l) for l in pts], axis=0))
cell_ctr = np.array(cell_ctr)
k0 = np.array([0.123, 0.456, 0.789]); M0 = C.d2(k0)
ENT = []                                   # (cell, ring, shift S, sign)
for c, trip in enumerate(C.cells):
    for (g, S) in trip:
        ph0 = np.exp(1j * (k0 @ (np.array(S) @ PRIM)))
        ENT.append((c, g, tuple(S), float(np.round(np.real(M0[c, g] / ph0)))))
eps = {0: 1.0}; todo = [0]
while todo:
    c = todo.pop()
    for (cc, g, S, s) in ENT:
        if cc != c: continue
        for (c2, g2, S2, s2) in ENT:
            if g2 == g and (c2, S2) != (c, S):
                want = -eps[c] * s * s2
                if c2 in eps: assert eps[c2] == want
                else: eps[c2] = want; todo.append(c2)
ENT = [(c, g, S, s * eps[c]) for (c, g, S, s) in ENT]
add = lambda X, Y: tuple(int(x + y) for x, y in zip(X, Y))

# ---------------- place 1: block of whole cells ----------------
def block(Rad):
    n = int(np.ceil(Rad / 2.0)) + 3
    ctr0 = cell_ctr[0]
    cells = []
    for U in itertools.product(range(-n, n + 1), repeat=3):
        sh = np.array(U) @ PRIM
        for c in range(4):
            if np.linalg.norm(cell_ctr[c] + sh - ctr0) <= Rad + 1e-9: cells.append((c, U))
    cidx = {x: i for i, x in enumerate(cells)}
    ridx = {}; rows2 = []                     # cells x rings
    for ci, (c, U) in enumerate(cells):
        for (cc, g, S, s) in ENT:
            if cc != c: continue
            key = (g, add(S, U))
            if key not in ridx: ridx[key] = len(ridx)
            rows2.append((ci, ridx[key], s))
    eidx = {}; vidx = {}; rows1 = []          # rings x contacts
    for (g, S), ri in ridx.items():
        for (e, s, R) in C.rings[g]:
            key = (e, add(R, S))
            if key not in eidx: eidx[key] = len(eidx)
            rows1.append((ri, eidx[key], s))
    ends = []
    for (e, R), ei in sorted(eidx.items(), key=lambda kv: kv[1]):
        a, b, T = C.edges[e]
        la = (a, tuple(R)); lb = (b, add(R, T))
        for l in (la, lb):
            if l not in vidx: vidx[l] = len(vidx)
        ends.append((vidx[la], vidx[lb]))
    nc, nr, ne, nv = len(cells), len(ridx), len(eidx), len(vidx)
    D2 = np.zeros((nc, nr)); D1 = np.zeros((nr, ne))
    for (i, j, s) in rows2: D2[i, j] += s
    for (i, j, s) in rows1: D1[i, j] += s
    assert np.abs(D2 @ D1).max() < 1e-12
    # the string: from the middle cell to the edge of the block, along a chain of cells
    c0 = cidx[(0, (0, 0, 0))]
    holders = collections.defaultdict(list)
    for (i, j, s) in rows2: holders[j].append((i, s))
    ringsof = collections.defaultdict(list)
    for (i, j, s) in rows2: ringsof[i].append((j, s))
    par = {c0: None}; queue = [c0]; end = None; skip = int(os.environ.get("SKIP_EXITS", "0"))
    while queue and end is None:
        ci = queue.pop(0)
        for (rj, s) in ringsof[ci]:
            if len(holders[rj]) == 1:
                if skip > 0: skip -= 1; continue        # check only: lead the string out somewhere else
                end = (ci, rj, s); break
            for (cj, s2) in holders[rj]:
                if cj != ci and cj not in par: par[cj] = (ci, rj); queue.append(cj)
    nstr = np.zeros(nr)
    ci, rj, s = end; nstr[rj] = s
    while par[ci] is not None:
        pi, rj = par[ci]
        nstr[rj] = [s for (r, s) in ringsof[pi] if r == rj][0]
        ci = pi
    m = D2 @ nstr
    assert abs(m[c0] - 1) < 1e-12 and np.abs(np.delete(m, c0)).max() < 1e-12
    return dict(D1=D1, D2=D2, nstr=nstr, ends=ends, c0=c0, ringsof=ringsof, n=(nc, nr, ne, nv),
                vpos=np.array([lab_pos(l) for l, _ in sorted(vidx.items(), key=lambda kv: kv[1])]))

def levels(B, a):
    nv = B["n"][3]; H = np.zeros((nv, nv), complex)
    for ei, (i, j) in enumerate(B["ends"]):
        H[j, i] += -np.exp(1j * a[ei]); H[i, j] += -np.exp(-1j * a[ei])
    return np.linalg.eigvalsh(H)

def groups(w, tol):
    g = [[w[0]]]
    for x in w[1:]:
        if x - g[-1][-1] < tol: g[-1].append(x)
        else: g.append([x])
    return g

out["place1"] = {}
radii = [float(x) for x in sys.argv[1:]] or [4.0, 6.0, 8.0]
for Rad in radii:
    B = block(Rad); nc, nr, ne, nv = B["n"]
    D1 = B["D1"]
    rank = int(np.linalg.matrix_rank(D1))
    a, *_ = np.linalg.lstsq(D1, TWO_PI * B["nstr"], rcond=None)
    tau = D1 @ a - TWO_PI * B["nstr"]                      # the pole's lines, ring by ring
    own = [(s * tau[rj]) / TWO_PI for (rj, s) in B["ringsof"][B["c0"]]]
    div = B["D2"] @ tau / TWO_PI
    w1 = levels(B, a); w0 = levels(B, np.zeros(ne))
    res = dict(cells=nc, rings=nr, contacts=ne, spheres=nv, rank_ring_matrix=rank,
               independent_closed_paths=ne - nv + 1,
               own_rings_turns=own, own_rings_dev_from_third=float(max(abs(abs(x) - 1 / 3) for x in own)),
               lines_out_of_middle_cell_turns=float(div[B["c0"]]),
               lines_out_of_other_cells_max=float(np.abs(np.delete(div, B["c0"])).max()),
               field_energy_over_kappa=float(0.5 * tau @ tau),
               lowest12_with_pole=[float(x) for x in w1[:12]], lowest12_no_pole=[float(x) for x in w0[:12]],
               split_lowest_pair_with_pole=float(w1[1] - w1[0]), next_gap_with_pole=float(w1[2] - w1[1]),
               gap_no_pole=float(w0[1] - w0[0]),
               lowest_with_pole_minus_free_bottom=float(w1[0] + 3), lowest_no_pole_minus_free_bottom=float(w0[0] + 3),
               group_sizes_with_pole=[len(g) for g in groups(list(w1[:14]), 0.25 * (w1[2] - w1[1]))][:4],
               group_sizes_no_pole=[len(g) for g in groups(list(w0[:11]), 0.25 * (w0[1] - w0[0]))][:4])
    g1 = groups(list(w1[:14]), 0.25 * (w1[2] - w1[1])); g0 = groups(list(w0[:11]), 0.25 * (w0[1] - w0[0]))
    res["height_ratio_second_to_first_with_pole"] = float((np.mean(g1[1]) + 3) / (np.mean(g1[0]) + 3))
    res["height_ratio_second_to_first_no_pole"] = float((np.mean(g0[1]) + 3) / (np.mean(g0[0]) + 3))
    out["place1"][f"R={Rad:g}"] = res
    print(f"block R={Rad:g} done", file=sys.stderr)

# ---------------- place 2: the two-part waves at P ----------------
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex), np.array([[1, 0], [0, -1]], complex)]
def Amat(k):
    A = np.zeros((4, 4), complex); dA = np.zeros((3, 4, 4), complex)
    for (a, b, T) in C.edges:
        v = np.array(T) @ PRIM; ph = np.exp(1j * (k @ v))
        A[a, b] += ph; A[b, a] += np.conj(ph)
        for i in range(3):
            dA[i][a, b] += 1j * v[i] * ph; dA[i][b, a] += -1j * v[i] * np.conj(ph)
    return A, dA
def Hpos(k):
    """hop matrix -A with true positions in the phases, and its three derivatives"""
    H = np.zeros((4, 4), complex); dH = np.zeros((3, 4, 4), complex)
    for (a, b, T), v in zip(C.edges, C.evec):
        ph = np.exp(1j * (k @ v))
        H[a, b] += -ph; H[b, a] += -np.conj(ph)
        for i in range(3):
            dH[i][a, b] += -1j * v[i] * ph; dH[i][b, a] += 1j * v[i] * np.conj(ph)
    return H, dH
P = (np.pi / A_CUBE) * np.array([1.0, 1.0, 1.0]); Hpt = (TWO_PI / A_CUBE) * np.array([1.0, 0.0, 0.0])
pts = {"P": P, "-P": -P, "zone centre": np.zeros(3), "H": Hpt}
out["levels"] = {name: [float(x) for x in np.linalg.eigvalsh(Amat(k)[0])] for name, k in pts.items()}

def first_order(k, lev):
    A, dA = Amat(k); w, V = np.linalg.eigh(A)
    sel = np.where(np.abs(w - lev) < 1e-8)[0]; assert len(sel) == 2
    U = V[:, sel]
    M = np.zeros((3, 3)); c = np.zeros(3)
    for i in range(3):
        h = U.conj().T @ dA[i] @ U
        c[i] = np.real(np.trace(h)) / 2
        for j in range(3): M[i, j] = np.real(np.trace(SIG[j] @ h)) / 2
    return M, c
out["W1_W2"] = {}
for name in ("P", "-P"):
    for lev in (np.sqrt(3), -np.sqrt(3)):
        M, c = first_order(pts[name], lev)
        v2 = np.trace(M @ M.T) / 3
        out["W1_W2"][f"{name}, level {lev:+.4f}"] = dict(
            speed=float(np.sqrt(v2)), MMt_dev=float(np.abs(M @ M.T - v2 * np.eye(3)).max()),
            common_slope=float(np.abs(c).max()), det_over_v3=float(np.linalg.det(M) / v2 ** 1.5))

def turning(k0, band, rad=0.05, nth=48, nph=96, mat=None):
    """flux of the band's curvature out of a small sphere, over 2 pi (product of overlaps round each mesh cell)"""
    f = (lambda k: Amat(k)[0]) if mat is None else mat
    th = np.linspace(0, np.pi, nth + 1); ph = np.linspace(0, TWO_PI, nph + 1)
    u = np.zeros((nth + 1, nph, 4 if mat is None else 2), complex)
    for i, t in enumerate(th):
        for j in range(nph):
            q = rad * np.array([np.sin(t) * np.cos(ph[j]), np.sin(t) * np.sin(ph[j]), np.cos(t)])
            w, V = np.linalg.eigh(f(k0 + q)); u[i, j] = V[:, band]
    tot = 0.0
    for i in range(nth):
        for j in range(nph):
            j2 = (j + 1) % nph
            z = (np.vdot(u[i, j], u[i + 1, j]) * np.vdot(u[i + 1, j], u[i + 1, j2])
                 * np.vdot(u[i + 1, j2], u[i, j2]) * np.vdot(u[i, j2], u[i, j]))
            tot += np.angle(z)
    return tot / TWO_PI
weyl = lambda k: sum(k[i] * SIG[i] for i in range(3))
out["turning_convention_check_upper_branch_of_sigma_dot_q"] = float(turning(np.zeros(3), 1, mat=weyl))
out["turning"] = {}
for name, k in pts.items():
    w = np.linalg.eigvalsh(Amat(k)[0])
    out["turning"][name] = {f"branch {b + 1} (level at the point {w[b]:+.4f})": float(turning(k, b)) for b in range(4)}

# the net's own motions
ROTS = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=3):
        R = np.zeros((3, 3))
        for i in range(3): R[i, perm[i]] = sg[i]
        if abs(np.linalg.det(R) - 1) < 1e-9: ROTS.append(R)
def is_lat(v):
    c = v @ PINV
    return np.abs(c - np.round(c)).max() < 1e-6
OPS = []
for R in ROTS:
    for b0 in range(4):
        tau = C.bpos[b0] - R @ C.bpos[0]
        perm = []; delta = []
        for a in range(4):
            x = R @ C.bpos[a] + tau
            hit = [b for b in range(4) if is_lat(x - C.bpos[b])]
            if len(hit) != 1: break
            perm.append(hit[0]); delta.append(x - C.bpos[hit[0]])
        else:
            if sorted(perm) == [0, 1, 2, 3]: OPS.append((R, tau, perm, np.array(delta)))
out["motions_of_the_net_found"] = len(OPS)
def Uop(op, k):
    R, tau, perm, delta = op
    U = np.zeros((4, 4), complex); Rk = R @ k
    for a in range(4): U[perm[a], a] = np.exp(-1j * (Rk @ delta[a]))
    return U
def keeps(op, k): return is_lat_rec((op[0] @ k) - k)
BREC = TWO_PI * PINV.T
def is_lat_rec(g):
    c = g @ np.linalg.inv(BREC)
    return np.abs(c - np.round(c)).max() < 1e-6
def find(R): return [op for op in OPS if np.abs(op[0] - R).max() < 1e-9]
C2x = find(np.diag([1.0, -1, -1])); C2y = find(np.diag([-1.0, 1, -1])); C2z = find(np.diag([-1.0, -1, 1]))
C3 = find(np.array([[0.0, 0, 1], [1, 0, 0], [0, 1, 0]]))
out["half_turns_found"] = dict(x=len(C2x), y=len(C2y), z=len(C2z), third_turn_111=len(C3))
out["W3"] = {}
for name in ("P", "H", "zone centre"):
    k = pts[name]; A = Amat(k)[0]
    little = [op for op in OPS if keeps(op, k)]
    comm_err = max(float(np.abs(Uop(op, k) @ A - A @ Uop(op, k)).max()) for op in little)
    Ux, Uy = Uop(C2x[0], k), Uop(C2y[0], k)
    assert keeps(C2x[0], k) and keeps(C2y[0], k)
    W = Ux @ Uy @ np.linalg.inv(Ux) @ np.linalg.inv(Uy)
    w, V = np.linalg.eigh(A)
    per = {}
    for lev in sorted(set(np.round(w, 8))):
        sel = np.where(np.abs(w - lev) < 1e-7)[0]; Usub = V[:, sel]
        Wsub = Usub.conj().T @ W @ Usub
        f = Wsub[0, 0]
        per[f"level {lev:+.4f} ({len(sel)}-fold)"] = dict(factor_real=float(f.real), factor_imag=float(f.imag),
            dev_from_multiple_of_unit=float(np.abs(Wsub - f * np.eye(len(sel))).max()))
    # the third-turn: its cube on each level, and the step the two half-turns differ by
    U3 = Uop(C3[0], k) if keeps(C3[0], k) else None
    cube = None
    if U3 is not None:
        W3 = U3 @ U3 @ U3
        cube = [complex(W3[0, 0]).real, complex(W3[0, 0]).imag, float(np.abs(W3 - W3[0, 0] * np.eye(4)).max())]
    out["W3"][name] = dict(motions_that_keep_the_point=len(little), max_dev_motion_vs_neighbour_matrix=comm_err,
                           order_factor=per, third_turn_cubed=cube)
# the lattice step by which "x then y" and "y then x" differ
def compose(g1, g2):                                   # x -> R1 (R2 x + t2) + t1
    return g1[0] @ g2[0], g1[0] @ g2[1] + g1[1]
def inv(g): Ri = g[0].T; return Ri, -Ri @ g[1]
gx, gy = (C2x[0][0], C2x[0][1]), (C2y[0][0], C2y[0][1])
gc = compose(compose(gx, gy), compose(inv(gx), inv(gy)))
out["step_between_the_two_orders_over_cube_side"] = [float(x) for x in gc[1] / A_CUBE]
out["step_rotation_is_identity"] = bool(np.abs(gc[0] - np.eye(3)).max() < 1e-12)
out["phase_of_that_step_at_P_over_pi"] = float((P @ gc[1]) / np.pi)

# moment of the two-part wave from its circulating flow (formula of Xiao, Chang and Niu)
def moment(k, n):
    H, dH = Hpos(k); w, V = np.linalg.eigh(H)
    vm = [V.conj().T @ dH[i] @ V for i in range(3)]
    m = np.zeros(3)
    for l, (i, j) in enumerate(((1, 2), (2, 0), (0, 1))):
        X = sum(vm[i][n, mm] * vm[j][mm, n] / (w[n] - w[mm]) for mm in range(4) if mm != n)
        m[l] = -np.imag(X)
    return m, w
vP = float(np.sqrt(2 / 3)); out["W4"] = {}
for qmag in (0.01, 0.001):
    for dname, dvec in (("[100]", [1, 0, 0]), ("[110]", [1, 1, 0]), ("[111]", [1, 1, 1])):
        qh = np.array(dvec, float); qh /= np.linalg.norm(qh)
        for lev, pair in (("+root3", (0, 1)), ("-root3", (2, 3))):     # energies are -eps: ascending order of H
            for n in pair:
                m, w = moment(P + qmag * qh, n)
                out["W4"][f"offset {qmag} along {dname}, level {lev}, energy {w[n]:+.5f}"] = dict(
                    size_times_2q_over_ev=float(np.linalg.norm(m) * 2 * qmag / vP),
                    along_offset=float((m @ qh) / np.linalg.norm(m)))
out["speeds"] = dict(v_at_P=vP, hop_for_v_equal_c_in_hbar_c_over_d=float(1 / vP),
                     fastest_wave_of_the_unit_then_over_c=float(np.sqrt(8 / 3) / vP),
                     crossings_above_lowest_level_in_hops=[float(3 - np.sqrt(3)), float(3 + np.sqrt(3))])
json.dump(out, open("sums.json", "w"), indent=1)
print(json.dumps(out, indent=1))
```

### Output

Output file: sums.json

```text
place1:
  R=4:
    cells: 99
    rings: 177
    contacts: 315
    spheres: 238
    rank_ring_matrix: 78
    independent_closed_paths: 78
    own_rings_turns: [-0.33333333, -0.33333333, -0.33333333]
    own_rings_dev_from_third: 1.2212453e-15
    lines_out_of_middle_cell_turns: -1
    lines_out_of_other_cells_max: 1.7669748e-16
    field_energy_over_kappa: 13.391816
    lowest12_with_pole: [-2.8093521, -2.8093521, -2.6479273, -2.6334401, -2.6334401, -2.6308858, -2.4658782, -2.4588225, -2.4588225, -2.4510576, -2.4510576, -2.4408048]
    lowest12_no_pole: [-2.8533162, -2.709507, -2.709507, -2.7070279, -2.5428706, -2.5428706, -2.5346727, -2.5336046, -2.5336046, -2.47373, -2.3746751, -2.3548825]
    split_lowest_pair_with_pole: 8.8817842e-16
    next_gap_with_pole: 0.16142475
    gap_no_pole: 0.14380919
    lowest_with_pole_minus_free_bottom: 0.19064793
    lowest_no_pole_minus_free_bottom: 0.14668379
    group_sizes_with_pole: [2, 4, 8]
    group_sizes_no_pole: [1, 3, 5, 1]
    height_ratio_second_to_first_with_pole: 1.9070579
    height_ratio_second_to_first_no_pole: 1.9860364
  R=6:
    cells: 302
    rings: 513
    contacts: 786
    spheres: 576
    rank_ring_matrix: 211
    independent_closed_paths: 211
    own_rings_turns: [-0.33333333, -0.33333333, -0.33333333]
    own_rings_dev_from_third: 4.9960036e-16
    lines_out_of_middle_cell_turns: -1
    lines_out_of_other_cells_max: 1.2368824e-16
    field_energy_over_kappa: 14.014262
    lowest12_with_pole: [-2.8882906, -2.8882906, -2.7929103, -2.7867315, -2.7867315, -2.779824, -2.6813971, -2.6813971, -2.6716262, -2.6716262, -2.6685216, -2.6677008]
    lowest12_no_pole: [-2.9152945, -2.8306476, -2.8295579, -2.8295579, -2.7352999, -2.7261042, -2.7261042, -2.7203162, -2.7203162, -2.6818191, -2.6143677, -2.6125978]
    split_lowest_pair_with_pole: 1.3322676e-15
    next_gap_with_pole: 0.095380265
    gap_no_pole: 0.084646919
    lowest_with_pole_minus_free_bottom: 0.11170939
    lowest_no_pole_minus_free_bottom: 0.084705497
    group_sizes_with_pole: [2, 4, 6, 2]
    group_sizes_no_pole: [1, 3, 5, 1]
    height_ratio_second_to_first_with_pole: 1.9107674
    height_ratio_second_to_first_no_pole: 2.0078847
  R=8:
    cells: 757
    rings: 1245
    contacts: 1719
    spheres: 1232
    rank_ring_matrix: 488
    independent_closed_paths: 488
    own_rings_turns: [-0.33333333, -0.33333333, -0.33333333]
    own_rings_dev_from_third: 4.9960036e-16
    lines_out_of_middle_cell_turns: -1
    lines_out_of_other_cells_max: 1.0601849e-16
    field_energy_over_kappa: 14.374986
    lowest12_with_pole: [-2.930652, -2.930652, -2.8690455, -2.8664856, -2.8664856, -2.8661756, -2.796099, -2.796099, -2.795412, -2.794579, -2.7924749, -2.7924749]
    lowest12_no_pole: [-2.9478622, -2.8947404, -2.8947404, -2.8937346, -2.8292857, -2.8292857, -2.8285474, -2.8285474, -2.8262576, -2.7979982, -2.7557453, -2.7540155]
    split_lowest_pair_with_pole: 1.7763568e-15
    next_gap_with_pole: 0.061606495
    gap_no_pole: 0.05312182
    lowest_with_pole_minus_free_bottom: 0.069348042
    lowest_no_pole_minus_free_bottom: 0.052137783
    group_sizes_with_pole: [2, 4, 6, 2]
    group_sizes_no_pole: [1, 3, 5, 1]
    height_ratio_second_to_first_with_pole: 1.9171688
    height_ratio_second_to_first_no_pole: 2.025304
levels:
  P: [-1.7320508, -1.7320508, 1.7320508, 1.7320508]
  -P: [-1.7320508, -1.7320508, 1.7320508, 1.7320508]
  zone centre: [-1, -1, -1, 3]
  H: [-3, 1, 1, 1]
W1_W2:
  P, level +1.7321:
    speed: 0.81649658
    MMt_dev: 8.1289871e-16
    common_slope: 3.9031278e-16
    det_over_v3: -1
  P, level -1.7321:
    speed: 0.81649658
    MMt_dev: 1.110223e-15
    common_slope: 4.9960036e-16
    det_over_v3: 1
  -P, level +1.7321:
    speed: 0.81649658
    MMt_dev: 8.1289871e-16
    common_slope: 3.9031278e-16
    det_over_v3: -1
  -P, level -1.7321:
    speed: 0.81649658
    MMt_dev: 1.110223e-15
    common_slope: 4.9960036e-16
    det_over_v3: 1
turning_convention_check_upper_branch_of_sigma_dot_q: 1
turning:
  P:
    branch 1 (level at the point -1.7321): -1
    branch 2 (level at the point -1.7321): 1
    branch 3 (level at the point +1.7321): 1
    branch 4 (level at the point +1.7321): -1
  -P:
    branch 1 (level at the point -1.7321): -1
    branch 2 (level at the point -1.7321): 1
    branch 3 (level at the point +1.7321): 1
    branch 4 (level at the point +1.7321): -1
  zone centre:
    branch 1 (level at the point -1.0000): 2
    branch 2 (level at the point -1.0000): 7.4474149e-18
    branch 3 (level at the point -1.0000): -2
    branch 4 (level at the point +3.0000): -3.2203764e-18
  H:
    branch 1 (level at the point -3.0000): -1.4288761e-17
    branch 2 (level at the point +1.0000): -2
    branch 3 (level at the point +1.0000): -2.0027296e-17
    branch 4 (level at the point +1.0000): 2
motions_of_the_net_found: 24
half_turns_found:
  x: 1
  y: 1
  z: 1
  third_turn_111: 1
W3:
  P:
    motions_that_keep_the_point: 12
    max_dev_motion_vs_neighbour_matrix: 1.9755167e-15
    order_factor:
      level -1.7321 (2-fold):
        factor_real: -1
        factor_imag: -9.6371941e-17
        dev_from_multiple_of_unit: 5.9477857e-16
      level +1.7321 (2-fold):
        factor_real: -1
        factor_imag: 1.6101889e-16
        dev_from_multiple_of_unit: 3.7447246e-16
    third_turn_cubed: [1, 0, 0]
  H:
    motions_that_keep_the_point: 24
    max_dev_motion_vs_neighbour_matrix: 2.762875e-15
    order_factor:
      level -3.0000 (1-fold):
        factor_real: 1
        factor_imag: -2.9582284e-31
        dev_from_multiple_of_unit: 0
      level +1.0000 (3-fold):
        factor_real: 1
        factor_imag: 7.7612057e-16
        dev_from_multiple_of_unit: 1.9235317e-15
    third_turn_cubed: [1, 0, 0]
  zone centre:
    motions_that_keep_the_point: 24
    max_dev_motion_vs_neighbour_matrix: 0
    order_factor:
      level -1.0000 (3-fold):
        factor_real: 1
        factor_imag: 0
        dev_from_multiple_of_unit: 3.3306691e-16
      level +3.0000 (1-fold):
        factor_real: 1
        factor_imag: 0
        dev_from_multiple_of_unit: 0
    third_turn_cubed: [1, 0, 0]
step_between_the_two_orders_over_cube_side: [1, -1, -1]
step_rotation_is_identity: True
phase_of_that_step_at_P_over_pi: -1
W4:
  offset 0.01 along [100], level +root3, energy -1.74020:
    size_times_2q_over_ev: 0.99877146
    along_offset: -1
  offset 0.01 along [100], level +root3, energy -1.72387:
    size_times_2q_over_ev: 1.0011285
    along_offset: -1
  offset 0.01 along [100], level -root3, energy +1.72387:
    size_times_2q_over_ev: 1.0011285
    along_offset: 1
  offset 0.01 along [100], level -root3, energy +1.74020:
    size_times_2q_over_ev: 0.99877146
    along_offset: 1
  offset 0.01 along [110], level +root3, energy -1.74020:
    size_times_2q_over_ev: 0.99876322
    along_offset: -0.99999174
  offset 0.01 along [110], level +root3, energy -1.72387:
    size_times_2q_over_ev: 1.0011201
    along_offset: -0.99999159
  offset 0.01 along [110], level -root3, energy +1.72387:
    size_times_2q_over_ev: 1.0011201
    along_offset: 0.99999159
  offset 0.01 along [110], level -root3, energy +1.74020:
    size_times_2q_over_ev: 0.99876322
    along_offset: 0.99999174
  offset 0.01 along [111], level +root3, energy -1.74016:
    size_times_2q_over_ev: 1.0129919
    along_offset: -1
  offset 0.01 along [111], level +root3, energy -1.72391:
    size_times_2q_over_ev: 1.0154155
    along_offset: -1
  offset 0.01 along [111], level -root3, energy +1.72383:
    size_times_2q_over_ev: 0.98706364
    along_offset: 1
  offset 0.01 along [111], level -root3, energy +1.74023:
    size_times_2q_over_ev: 0.98477337
    along_offset: 1
  offset 0.001 along [100], level +root3, energy -1.73287:
    size_times_2q_over_ev: 0.99988165
    along_offset: -1
  offset 0.001 along [100], level +root3, energy -1.73123:
    size_times_2q_over_ev: 1.0001174
    along_offset: -1
  offset 0.001 along [100], level -root3, energy +1.73123:
    size_times_2q_over_ev: 1.0001174
    along_offset: 1
  offset 0.001 along [100], level -root3, energy +1.73287:
    size_times_2q_over_ev: 0.99988165
    along_offset: 1
  offset 0.001 along [110], level +root3, energy -1.73287:
    size_times_2q_over_ev: 0.99988157
    along_offset: -0.99999992
  offset 0.001 along [110], level +root3, energy -1.73123:
    size_times_2q_over_ev: 1.0001173
    along_offset: -0.99999992
  offset 0.001 along [110], level -root3, energy +1.73123:
    size_times_2q_over_ev: 1.0001173
    along_offset: 0.99999992
  offset 0.001 along [110], level -root3, energy +1.73287:
    size_times_2q_over_ev: 0.99988157
    along_offset: 0.99999992
  offset 0.001 along [111], level +root3, energy -1.73287:
    size_times_2q_over_ev: 1.0012966
    along_offset: -1
  offset 0.001 along [111], level +root3, energy -1.73123:
    size_times_2q_over_ev: 1.001533
    along_offset: -1
  offset 0.001 along [111], level -root3, energy +1.73123:
    size_times_2q_over_ev: 0.99870391
    along_offset: 1
  offset 0.001 along [111], level -root3, energy +1.73287:
    size_times_2q_over_ev: 0.99846888
    along_offset: 1
speeds:
  v_at_P: 0.81649658
  hop_for_v_equal_c_in_hbar_c_over_d: 1.2247449
  fastest_wave_of_the_unit_then_over_c: 2
  crossings_above_lowest_level_in_hops: [1.2679492, 4.7320508]
```
