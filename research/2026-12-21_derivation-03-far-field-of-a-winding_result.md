# Derivation 3 — the far field of a winding: inverse square, Coulomb's energy, and the behaviour under time reversal — RESULT: FAIL (and not rescued by letting a contact re-seat)

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Vector calculus on paper and linear algebra
on matrices of at most 36 by 24. No engine code, no time-stepped simulation, no KB or
manuscript edit, no claim minted, no matrix row, no status changed.

Prereg-file: research/2026-12-21_derivation-03-far-field-of-a-winding_prereg.md
Prereg-commit: e5b4f7b8764f06ac9a66f6657a3a431cbfc5be49

**What this is.** The result of derivation 3 of the program in
`research/2026-12-21_spherical-voxel-derivation-program_note.md`. The claim, model, method and
pass tests were committed before anything was computed (commit `e5b4f7b`). Nothing in the
frozen part was changed afterwards. Read-outs that the frozen part did not list are marked
"extra". One of them (§5) overturns a frozen expectation of mine and decides the outcome.

**Status of the choice.** *Grant* (2026-12-21, on the choice put to him after the follow-up to
derivation 1): he chose the option "Go on to derivations 2 and 3", that is, to go on with the
single-handed srs gear model as a provisional medium that carries its three open debts. The
frozen note was written before he chose.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch. Everything computed here is mine and has not been checked by anyone else.

---

## 0. One screen

1. **Outcome: FAIL.** Neither candidate carries a Coulomb field in the provisional medium.
   Letting a contact re-seat does not rescue it, so by the frozen rule the outcome is FAIL and
   not "way-out only".
2. **Hedgehog of the turn field (C1): no.** Its strain is zero at first order. Nothing fixes
   the length of its arrows in a linear medium, so its count can shrink away continuously. At
   the next order it does carry an inverse-square strain, but the strength depends on
   direction: two such objects would attract or repel along a cube edge and not at all along a
   body diagonal.
3. **Centre of twist (C2), on paper, for an energy that depends on the curl alone: the field
   and its energy are Coulomb's.** Inverse-square field, energy $\kappa\Phi^2/8\pi R$ outside radius $R$,
   two centres interact as $\kappa\Phi_1\Phi_2/4\pi R$, sign unchanged when time is reversed.
   The eight-sphere cell confirms the pieces this rests on: three locked-in strain states,
   which are the three uniform states of the strain field, and one re-seated contact per cell
   leaves exactly the strain that formula predicts (§4).
4. **But the gear medium does not keep that field (extra, and my frozen expectation E3 was
   wrong).** The medium is exactly balanced: three slide conditions per sphere against three
   turning freedoms. At every wave vector except zero and four special planes it has no
   locked-in state at all. Its lengthwise turn, the slow third wave of derivation 1, produces
   a lengthwise strain at second order, and the medium uses it to cancel the field of any
   re-seated contact. In a block $L$ cells across, one re-seated contact leaves about
   $k_t p^2/12L$: nothing, in a large medium. The ends of a row of re-seated contacts hold no
   Coulomb energy (§5).
5. **Without re-seating the centre of twist cannot be made at all.** The flux of a curl
   through a closed surface is zero whenever the turn field is smooth on that surface.
6. **Whole numbers.** In the rolling reading a contact could re-seat by any amount. In the
   marked-point reading one full turn of a sphere re-seats its three contacts together, and
   the three cancel exactly: one full turn of one gear leaves no field. A whole-number count
   would need a contact that can re-seat alone, by a fixed step (§6).
7. **Time reversal.** Any pattern of angles at rest keeps its sign when velocities are
   reversed, so both candidates are charge-like and not spin-like. This is the only test that
   holds without qualification, and there is no object left to apply it to.
8. **What has to be true (mine).** Coulomb's law in a medium of this kind needs two things.
   First, the lengthwise turn must cost exactly nothing at every wavelength, or be forbidden
   outright; the gear medium has this to second order only. Second, a contact must re-seat by
   fixed steps. The first is the same property that gave light two polarizations in
   derivation 1, now needed to all orders (§8).

---

## 1. What was run

Paper work for steps (a), (b) and (d) of the frozen method. Two small scripts, in the appendix
exactly as run: `d3.py` (step (c) and the whole-turn check of step (d), on the eight-sphere
cubic cell of srs) and `d3b.py` (extra read-outs: the count, the rank of the rolling
conditions away from zero wave vector, the lengthwise coefficient $a$, and the energy left
after re-seating in blocks of up to $24^3$ cubic cells, by a sum over wave vectors). Units:
$d = 1$, $k_t = 1$.

The first run of `d3.py` stopped at a self-check of mine. Its tolerance ($10^{-9}$) was
tighter than the accuracy of one of its inputs ($2\times10^{-8}$, because the strain patterns
were read from a wave at $kd = 10^{-3}$). Everything before the check had printed. The check
was changed to compare against the exact projector (agreement $2\times10^{-16}$), the other
comparison was given a tolerance of $10^{-6}$ (largest mismatch found $3\times10^{-8}$), and
the script was rerun in full. No frozen quantity was affected.

## 2. The frozen tests, one by one

- Frozen (F1): "F1 inverse square: the strain field of the object has the same nonzero flux through every closed surface around it" **C1: fails.** Its first-order strain is zero, and its second-order strain has a flux that depends on the shape of the surface (§3). **C2 with no added law: fails**, the object cannot be made (§4.1). **C2 with re-seating: fails in this medium**, the strain is cancelled (§5); it would hold for an energy that depends on the curl alone (§4.2).
- Frozen (F2): "F2 Coulomb energy: the energy density of its far field falls as the fourth power of the distance, and two such objects at distance R have an interaction energy proportional to the product of their counts over R, the same for every orientation of the net" **C1: fails.** The energy density does fall as the fourth power, but the interaction is $1/R$ times a factor that is $3/64$ along a cube edge, $27/1024$ along a face diagonal and zero along a body diagonal (§3). **C2 with re-seating: fails in this medium**: the energy left falls with the size of the block and has no Coulomb term (§5).
- Frozen (F3): "F3 whole number: the count cannot change continuously, with no added law and no tuning" **C1: fails**, the arrow length is free. **C2: fails**: rolling contacts could re-seat by any amount, and a whole turn of a marked sphere carries no flux (§6).
- Frozen (F4): "F4 time reversal: the count and its field keep their sign when every velocity is reversed" **Holds for both**, as far as it goes: both are patterns of angles at rest (§7).
- Frozen (F5): "F5 nothing else: apart from its far field the object leaves no line or sheet that stores energy" **C1: holds**, the field is smooth outside the core. **C2 with re-seating: not as stated in this medium.** What is left after relaxation is stress along straight lines parallel to the body diagonals, from wall to wall of the block, which fades as the block grows (§5.3).
- Frozen (overall): "PASS if F1 to F5 all hold for C1 or for C2 in the provisional medium with no added law; WAY-OUT ONLY if they hold only when a contact is allowed to re-seat; FAIL otherwise" **FAIL.** With no added law neither candidate passes F1. With re-seating allowed, C2 still fails F1 and F2 in this medium.

## 3. Step (a): the hedgehog of the turn field (C1)

**The flux of the first-order strain is zero.** For any closed surface, Stokes' theorem gives
$\oint (\nabla\times\varphi)\cdot dA = 0$ as soon as $\varphi$ is smooth and single-valued on
the surface itself, because a closed surface has no edge. Nothing needs to be assumed about
the inside. For the hedgehog, $\varphi = \varphi_0\hat r = \varphi_0\nabla r$ is a gradient,
so $S = \nabla\times\varphi = 0$ everywhere outside the core.

**The other field.** $\nabla\cdot\varphi = 2\varphi_0/r$ and
$G = \nabla(\nabla\cdot\varphi) = -2\varphi_0\,\hat r/r^2$: inverse square, flux
$-8\pi\varphi_0$ through every closed surface around the core, as expected in E2.

**What the lattice does with it (extra, from `d3b.py`).** A lengthwise turn, one whose
direction is along its own wave vector, is not free on the lattice. With every other turn
relaxed it leaves a lengthwise strain of second order in the wave vector,

$$S_L = a(\hat k)\,k^2\,\varphi_L, \qquad a(\hat n) = \frac{d}{2\sqrt2}\Big(2\sum_i n_i^4 - 1\Big),$$

with nothing left in the sideways directions at this order. The closed form was found by
inspection and agrees with the lattice in ten directions to $1.3\times10^{-6}$ at
$kd = 0.01$. So $a = +d/2\sqrt2$ along a cube edge, $-d/6\sqrt2$ along a body diagonal, and
zero on the four planes perpendicular to the body diagonals, changing sign across them. Its
average over all directions is $d/10\sqrt2$. The third wave of derivation 1 is this strain:
$\omega^2 = c^2a^2k^4$, so $\eta = (2\sum n_i^4 - 1)^2/128$ in units $k_t d^6/I$, which is
$1/128$ along [100] and $1/1152$ along [111], the two values derivation 1 reported as 0.0078
and 0.00087.

A hedgehog is a lengthwise field through and through, so the strain it stores is
$a$ acting on $G$: inverse square in size, energy density falling as $1/r^4$, but with a
strength that depends on direction and changes sign.

- **Flux (paper).** The divergence of that strain is not confined to the core. Outside it,
  the divergence falls as $1/r^3$ with a pattern of cubic symmetry, positive in some
  directions and negative in others. Spheres centred on the core all see the same flux,
  $8\pi\varphi_0$ times the average of $a$; a cube, or a sphere off centre, sees a different
  one. F1 asks for every closed surface.
- **Two of them (paper, leading order, with the lattice average from `d3b.py`).** Held at
  fixed arrow lengths $\varphi_1$, $\varphi_2$ a distance $R$ apart, their interaction energy
  is $16\pi\kappa\,\varphi_1\varphi_2\,\langle a^2\rangle_\perp/R$, where
  $\langle a^2\rangle_\perp$ is the average of $a^2$ around the great circle of directions
  perpendicular to the line joining them. That average is $3d^2/64$ for a line along a cube
  edge, $27d^2/1024$ along a face diagonal, and exactly zero along a body diagonal, because
  that great circle lies in one of the four planes. The lattice and the closed form agree on
  all three.
- **Count.** A headed-arrow count needs an arrow of fixed length. In a linear medium the
  arrows can shorten together to zero and the energy falls all the way. Nothing holds the
  count.

## 4. Steps (b) and (c): the centre of twist (C2)

### 4.1 It cannot be made from a smooth turn field

By the same use of Stokes' theorem, a net flux of $S$ through a closed surface needs a place
on that surface where $\varphi$ is not smooth. Since that holds for every surface around the
centre, there must be a line running in from far away. On the lattice the only way to make
such a line is to let contacts along it re-seat: the spring at a contact takes a new zero,
shifted by a slip $p$. With the frozen rule M4, no added law, the object does not exist.

### 4.2 On paper, for an energy that depends on the curl alone

With re-seats, the strain the springs hold is $S = \nabla\times\varphi - m$, where $m$ is the
re-seat moment per unit volume. If the energy is $\tfrac12\kappa|S|^2$ and nothing else,
balance requires $\nabla\times S = 0$, and $\nabla\cdot S = -\nabla\cdot m$ follows from the
definition. That is electrostatics with $m$ in the part of a permanent polarization. A line
of re-seats laid evenly, with moments along the line, has $\nabla\cdot m = 0$ along its length
and a point source at its end, like the pole of a long thin magnet. Then:

- $S = \Phi\,\hat r/4\pi r^2$, the same flux $\Phi$ through every closed surface around the
  end;
- energy outside radius $R$: $\kappa\Phi^2/8\pi R$; two ends at distance $R$:
  $\kappa\Phi_1\Phi_2/4\pi R$, with no dependence on direction;
- the line stores nothing along its length in the continuum limit (lumpiness at the scale of
  the spacing was not examined);
- under time reversal $S$ and $\Phi$ keep their sign, since they are built from angles and
  slips and not from rates. In a mirror, which is a symmetry of this energy though not of the
  net, $\varphi$ is a turn and so an axial vector, $S$ is then an ordinary vector like the
  electric field, and $\Phi$ a true scalar like charge. Reversing every turn and every
  re-seat turns $\Phi$ into $-\Phi$ at the same energy, so the two signs are treated alike.

This is E3 as frozen, and it is correct for that energy. *Standard, from memory:* it is
Larmor's centre of rotational strain in MacCullagh's medium.

### 4.3 On the lattice at zero wave vector (frozen step (c), `d3.py`)

| Read-out | Found |
|---|---|
| Spheres, contacts, slide conditions, turning freedoms in the cubic cell | 8, 12, 24, 24 |
| Rank of the rolling conditions | 21 |
| Turns that slip nothing | 3, the three uniform alternating turns (residual 0) |
| States of self-stress (locked-in slip patterns in balance with no sphere turned) | 3 |
| Are they the uniform states of $S$? | Yes. The slip pattern of a long wave lies in that space to $1.5\times10^{-4}$ at $kd = 10^{-3}$, and the three patterns for $S$ along $x$, $y$, $z$ span it (residual $6.6\times10^{-8}$). Waves along [110] and [111] and the other polarization along [100] give the same map to $3\times10^{-4}$ |
| Slip at a contact with normal $n$ in a uniform $S$ | $(d^2/4)\,(S - n\,(n\cdot S))$, to $1.9\times10^{-8}$ |
| Energy | $\tau^{\mathsf T}\tau = 0.5\cdot 1$, which is $\tfrac12\kappa|S|^2$ per volume with $\kappa = k_t d/32\sqrt2$: the value derivation 1 gave, found here from statics alone, and the same in all directions |
| One contact per cell re-seated by a tangential slip $p$ | leaves $S = -p/2d^2$; $S$ times the cell volume is $8\sqrt2\,d\,|p|$ for all 24 unit re-seats (11.313708 to 11.313709); energy left $k_t|p|^2/16$ per cell |

So each re-seated contact carries a moment $8\sqrt2\,d\,p$ along its slip. A row of them along
a cube edge, one per cell (cell edge $2\sqrt2\,d$), has a moment of $4p$ per unit length, and
its end would be a source of flux $\Phi = 4p$. E5 holds.

## 5. Extra: the gear medium cancels the field (`d3b.py`)

The frozen model M1 lists the fourth-order term of the third branch. I did not think through
what it does to a centre of twist before freezing E3. This section does.

### 5.1 The count

Each sphere has three contacts. Each contact sets two slide conditions and is shared by two
spheres. That is three conditions per sphere, against three turning freedoms per sphere. The
medium is exactly balanced, neither over-braced nor under-braced. *Standard, from memory
(Maxwell 1864; Calladine 1978):* for such a frame, at each wave vector, the number of
zero-cost motions less the number of locked-in stress states equals freedoms less conditions,
here zero.

| Wave vector | Rank (of 24) | Locked-in states |
|---|---|---|
| zero | 21 | 3 |
| general direction, $kd$ = 0.01 and 0.7 | 24 | 0 |
| along [100], $kd$ = 0.3 | 24 | 0 |
| along [111], $kd$ = 0.3 | 24 | 0 |
| in a plane perpendicular to a body diagonal ([110], [1,1,−2], and one at $kd$ = 1.9) | 23 | 1 |
| 200 random wave vectors, $kd$ from 0.05 to 3 | 24 in all 200 | 0 |

A Coulomb field is a lengthwise strain, locked in at every wave vector. This medium has
locked-in states only at zero wave vector and on the four planes.

### 5.2 What does the cancelling

At a general wave vector the three strain components can all be reached by turning: the two
sideways ones at first order (that is the light of derivation 1) and the lengthwise one at
second order, $S_L = a k^2\varphi_L$ (§3). So for any pattern of re-seats the spheres can
turn until the springs hold nothing: sideways turns of size $m/k$ and a lengthwise turn of
size $m_L/ak^2$. For a point source the lengthwise turn that does it is a hedgehog-like
pattern, the field of candidate C1. In this medium the two candidates are each other's
cancellation. The exact shape was not computed in real space; it is not simple, because $a$
changes sign across the four planes.

### 5.3 The energy left, in blocks of increasing size

Block of $L^3$ cubic cells with periodic walls. One contact (normal $(0,-1,1)/\sqrt2$)
re-seated by a slip $p$ along $x$, or a row of $n$ such contacts along $x$, one per cell.
The energy is a sum over the allowed wave vectors of the part of the re-seat pattern that
the turns cannot reach. Energies in units $k_t p^2$.

| $L$ | wave vectors with a locked-in state (not counting zero) | $n$ = 1 | $n$ = 2 | $n$ = 4 | $n$ = 8 | $E\cdot L$ for $n$ = 1 |
|---|---|---|---|---|---|---|
| 2 | 3 of 8 | 0.023437 | (fills the block) | | | 0.047 |
| 4 | 27 of 64 | 0.014648 | 0.019531 | (fills the block) | | 0.059 |
| 8 | 171 of 512 | 0.008667 | 0.011323 | 0.013765 | (fills the block) | 0.069 |
| 12 | 443 of 1728 | 0.006137 | 0.008116 | 0.009761 | 0.011497 | 0.074 |
| 16 | 843 of 4096 | 0.004745 | 0.006334 | 0.007659 | 0.008873 | 0.076 |
| 24 | 2027 of 13824 | 0.003263 | 0.004402 | 0.005389 | 0.006208 | 0.078 |

- The energy falls as the block grows, roughly as $1/L$. For one re-seat, $E\cdot L$ is
  heading for about 0.083 (a straight line in $1/L$ through the last two points; not a
  proof), that is about $k_t p^2/12L$.
- Were the field kept, the energy of a row would tend to a constant as the block grows: the
  self-energy of its two ends less $\kappa\Phi^2/4\pi R = 0.0099\,k_t p^2/n$. Nothing of that
  form is present. At $L = 24$ the energy rises by about 0.001 for each doubling of the row.
- All of what is left sits at wave vectors on the four planes (the part from zero wave
  vector is $4.5\times10^{-6}\,k_t p^2$ at $L = 24$ for one re-seat). Wave vectors confined to a plane describe a
  pattern that does not vary along the perpendicular direction, so in real space this is
  stress along straight lines parallel to the body diagonals, running from wall to wall. It
  is spread over a length $L$, which is why it fades as $1/L$. This real-space reading is
  inferred from the wave vectors and was not computed separately.

**So, with re-seating allowed, F1 and F2 fail in this medium.** In a large medium a re-seated
contact, or any finite pattern of them, relaxes to nothing.

## 6. Step (d): what would fix the amount of a re-seat

- **Rolling reading (G0).** The spring adds up slip. A re-seat is a change of the spring's
  zero. Nothing in the reading allows it, and nothing would fix its size if it were allowed.
  The flux would then take any value.
- **Marked-point reading (G1).** The spring joins marked points on the two surfaces. One full
  turn of a sphere brings every marked point back, so it is no change at all. Counted as
  slip it is a re-seat of that sphere's three contacts together, of total size $4.44\,d$,
  $5.44\,d$ or $3.86\,d$ for the three axes tried. Its part in the locked-in space is below
  $2\times10^{-15}$: the three cancel exactly and no flux is made. **One full turn of one
  gear leaves no field.**
- **What a whole-number flux would take.** A contact that can re-seat alone, by a fixed
  step. Featureless spheres have no such step. A surface with a repeating pattern at the
  contact would have one, its pitch $p_0$, and the simplest row would then carry
  $\Phi = 4p_0$. By §5 that is needed but, in this medium, not enough.

## 7. Time reversal

Both candidates are patterns of angles and slips at rest. Reversing every velocity changes
nothing in them, so their fields and counts keep their sign, as a charge does. A spin-like
object in this medium would be a steady turning, which does reverse. F4 holds, with nothing
to apply it to.

## 8. What was expected, against what was found

| | Expected (frozen) | Found |
|---|---|---|
| E1 | Flux of $S$ zero for smooth $\varphi$; C1 has $S = 0$ | Holds at first order. Extra: at second order the hedgehog does store a lengthwise strain |
| E2 | $G$ inverse square; coefficient depends on direction and vanishes on four planes; $\varphi_0$ not fixed | Holds, now with the closed form for $a$ and the three interaction factors |
| E3 | C2 passes F1, F2, F4 on paper | **Wrong for this medium.** True for an energy that depends on the curl alone (§4.2). The medium's own fourth-order term, which the frozen model lists, lets the lengthwise turn cancel the field (§5) |
| E4 | C2 needs a line of re-seats; overall FAIL with a way out, "a contact that re-seats only by whole periods" | The first part holds. **The way out is not enough**: even with re-seating the field is not kept |
| E5 | Three locked-in states at zero wave vector, the uniform states of $S$, alike | Holds |

The frozen note said that if E1 to E5 held, whole-number charge would be a statement about
the contact alone. E3 and E4 did not hold in full, so that reading is too narrow: there is a
second requirement, on the medium.

## 9. What this says, and what it suggests (mine)

**9.1 What has to be true for a Coulomb field.** By the count of §5.1, a locked-in lengthwise
strain at a given wave vector exists exactly when there is a zero-cost motion at that wave
vector. At long waves the only candidate is the lengthwise turn. So:

> A medium of this kind keeps the field of a charge only if the lengthwise turn costs exactly
> nothing at every wavelength, to every order. Any cost, however small and at whatever
> order, is a handle by which the medium can undo the field.

The other possibility is that lengthwise turning is forbidden outright, which adds
conditions and so adds locked-in states. The gear medium is neither: its lengthwise turn is
free at second order in the wave vector and costs something at fourth.

**9.2 The link with derivation 1.** Light had two polarizations there because the third,
lengthwise, wave cost nothing at second order. Coulomb's law asks for the same property at
every order. In the language of field theory this is the freedom to add a gradient to the
potential without changing anything; this lattice of turning spheres has it only approximately.
*Standard, from memory:* lattice models that keep Gauss's law exactly carry their variable on
the links between sites and their energy on closed loops (Wilson 1974; Kogut and Susskind
1975), and spin ice gets its Coulomb law from a hard local rule (two in, two out), as the
hardware note on this branch records.

**9.3 A hypothesis to test later, not a proposal.** In those models the variable belongs to
the link, not to the site. In the sphere picture a link is a contact. *Grant* has ruled that
the electron is a "Pattern, which can only exists on surfaces of voxels". If what turns is a
pattern at each contact and not the sphere as a rigid whole, the count of §5.1 changes, and
so might the answer to 9.1. Whether it does is a calculation, not done here.

**9.4 Where the program stands after three derivations.** The gear medium gives the
small-signal form of light to second order (derivation 1, with three debts). With bare
contacts it gives no bend (derivation 2), no kept field and no whole number (this note). Each
missing piece points at the same place: what a contact is and what lives on the surface.

## 10. Against the corpus (at `main` @ `73e324b5ab`)

Nothing here was edited. Two points, flagged and not adjudicated.

- `manuscript/ave-kb/vol1/dynamics/ch4-continuum-electrodynamics/photon-identification.md`:11: "The $A_1$ scalar/longitudinal sector dissipates monotonically"
- `manuscript/ave-kb/vol1/dynamics/ch4-continuum-electrodynamics/photon-identification.md`:47: "the $A_1$ mode empties by a power-conserving unitary scatter"
- `manuscript/ave-kb/vol1/claim-quality.md`:1287: "Does NOT derive Gauss's law from the four axioms"
- `manuscript/ave-kb/vol4/claim-quality.md`:1889: "Yukawa screening ⇒ no source-free far-field" / "Only the SIGN STRUCTURE is claimed; NO magnitude, NO ratio."
- `manuscript/ave-kb/vol4/claim-quality.md`:1890: "artifact-scale, not a substrate prediction"

**First.** The corpus removes lengthwise light by having a sector it calls scalar or
longitudinal empty out. A later reading-note on the same leaf (the second line above) says
this is to be read as a transfer into the sideways sector with power conserved, not as a loss
from the system. *Standard:* in Maxwell's theory the static field of a charge is itself a
lengthwise field; Gauss's law does not forbid it, it ties it to the charge. So the question
for the corpus is what keeps a charge's static field from emptying in the same way. I did not
check whether the corpus's sector is the one that would carry such a field in its model. The
third line above shows the corpus does not claim to have derived Gauss's law.

**Second.** The corpus's own measured force between two windings is screened and falls by a
factor of $2.6\times10^5$ between separations of 34 and 44 cells. It claims the sign rule
only, and says the range is an artefact of a host setting. So the corpus does not have an
inverse-square far field between windings either. *Measured, from memory, not retrieved
today:* Coulomb's exponent is 2 to within about $10^{-16}$. I did not rerun anything.

Both are the same gap as §9.1, seen from the corpus's side: no derived statement that a
lengthwise field is kept exactly.

## 11. Limits

- The medium is provisional and carries the three open failures of derivation 1.
- Statics only. How fast the lengthwise turn would undo a field (its frequency goes as $k^2$)
  was not worked out, and the model has no loss, so "relaxes to nothing" means the state of
  least energy, not a computed history.
- Centres held; rolling contacts; linear throughout. The marked-point reading was used only
  for the whole-turn check.
- Blocks with periodic walls up to $24^3$ cells; the limit of a large block is an
  extrapolation. Free walls were not tried.
- The closed form for $a$ was found by inspection and checked in ten directions; it is not
  derived.
- The hedgehog's flux and interaction (§3) are paper results at leading order, with only the
  great-circle averages checked on the lattice. The real-space shape of the cancelling turn
  field (§5.2) and of the line stresses (§5.3) is inferred, not computed.
- §4.2 is a continuum argument. Whether an evenly laid line of re-seats is free of energy at
  the scale of its spacing was not examined.
- §9.3 is a hypothesis. No model with patterns at contacts was built.
- The measured facts of the frozen note (Coulomb's exponent, neutrality of matter) were not
  retrieved, because no candidate passed far enough for the numbers to matter.
- Numerical work with numpy only; nobody else has checked it.

## 12. Sources

*From memory, not retrieved today.* Larmor's centre of rotational strain in MacCullagh's
medium (Larmor, *Aether and Matter*, 1900). Maxwell's count for frames (Maxwell 1864) and its
extension to states of self-stress (Calladine 1978). Lattice models with exact Gauss's law
(Wilson 1974; Kogut and Susskind 1975). Spin ice (Castelnovo, Moessner and Sondhi 2008).
Coulomb's exponent (Williams, Faller and Hill 1971). Stokes' theorem and the electrostatics of
a polarized needle are textbook material.

*Corpus lines.* Quoted where used, at `main` @ `73e324b5ab`.

---

## Appendix. The scripts, exactly as run

Both import the nets of `d1.py`, which is in the appendix of
`research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`. Python 3 with numpy.

**`d3.py`** — step (c) of the frozen method and the whole-turn check of step (d).

```python
"""Derivation 3, step (c): states of self-stress of the rolling conditions on the eight-sphere cubic cell of srs,
their identification with uniform states of the strain field S = curl(phi), and the uniform S produced by one re-seated contact.
Linear algebra on matrices of at most 36 by 24. Units d = 1, k_t = 1. Imports the nets of derivation 1 (d1.py)."""
import numpy as np
from math import sqrt
from d1 import net, bonds
np.set_printoptions(precision=6, suppress=True, linewidth=220)
def skew(v): return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0.0]])
A8, B8 = net('srs8'); bl = bonds(A8, B8); N = len(B8)
con = [(a, b, v) for (a, b, v) in bl if a < b]; assert len(con) == 12
eps = {0: 1}; stack = [0]
while stack:
    s_ = stack.pop()
    for (a, b, v) in bl:
        if a == s_ and b not in eps: eps[b] = -eps[s_]; stack.append(b)
eps = np.array([eps[i] for i in range(N)], float)
Vcell = abs(np.linalg.det(A8)); kappaV = (1/(32*sqrt(2)))*Vcell     # kappa = k_t d /(32 sqrt 2) from derivation 1 (c^2 = k_t d^4/16 I, one sphere per 2 sqrt2 d^3)

def Cmat(k):
    """slip at each contact (3 components, tangential by construction) from the turns of the 8 spheres, wave vector k; phase referred to the contact midpoint"""
    C = np.zeros((36, 24), complex)
    for c, (i, j, n) in enumerate(con):
        X = -0.5*skew(n)                                     # (1/2) theta x n = -(1/2) n x theta
        C[3*c:3*c + 3, 3*i:3*i + 3] += X*np.exp(-0.5j*(k @ n)); C[3*c:3*c + 3, 3*j:3*j + 3] += X*np.exp(0.5j*(k @ n))
    return C
C0 = Cmat(np.zeros(3)).real
U_, sv, Vt = np.linalg.svd(C0); rank = int((sv > 1e-10).sum())
zero_modes = Vt[rank:].T                                    # turns that slip nothing
# tangential subspace (24-dimensional) and the states of self-stress inside it: tangential slip patterns orthogonal to the range of C0
Tproj = np.zeros((36, 36))
for c, (i, j, n) in enumerate(con): Tproj[3*c:3*c + 3, 3*c:3*c + 3] = np.eye(3) - np.outer(n, n)
rangeC = U_[:, :rank]
Mss = Tproj - rangeC @ rangeC.T                              # projector onto tangential slips outside the range: the self-stress space
w, Vss = np.linalg.eigh(Mss); SS = Vss[:, w > 0.5]
alt = np.concatenate([eps[i]*np.eye(3) for i in range(N)], axis=0)/sqrt(N)     # the three uniform alternating turns
print("spheres 8, contacts 12, tangential slip components 24, turn components 24")
print("rank of the rolling conditions at zero wave vector:", rank, "; turns that slip nothing:", 24 - rank, "; states of self-stress:", SS.shape[1])
print("the uniform alternating turns are among the zero-slip turns: residual", f"{np.abs(C0 @ alt).max():.1e}")

def longwave_slip(khat, pol, q=1e-3):
    """slip pattern of a long wave of the alternating turn, polarization pol (perpendicular to khat), other turns relaxed statically"""
    k = q*np.array(khat, float)/np.linalg.norm(khat); pol = np.array(pol, float); pol /= np.linalg.norm(pol)
    C = Cmat(k); th0 = alt @ (pol*sqrt(N))                   # theta_i = eps_i * pol
    Qc = np.linalg.svd(np.eye(24) - alt @ alt.T)[0][:, :21]  # all turns other than the three uniform alternating ones
    y = np.linalg.lstsq(C @ Qc, -(C @ th0), rcond=None)[0]
    s = C @ (th0 + Qc @ y); S = 1j*np.cross(k, pol)          # continuum strain field of the same wave, same phase reference
    return s, S, q
# the map tau from a uniform S to the slip pattern, from waves with S along x, y, z
tau = np.zeros((36, 3))
for a, (kh, pol) in enumerate((([0, 1, 0], [0, 0, 1]), ([0, 0, 1], [1, 0, 0]), ([1, 0, 0], [0, 1, 0]))):
    s, S, q = longwave_slip(kh, pol); tau[:, a] = (s/(1j*q)).real
    print(f"wave along {kh}, turn along {pol}: S/(iq) = {np.round((S/(1j*q)).real, 6)}; part of the slip pattern outside the self-stress space: {np.linalg.norm(s - SS @ (SS.T @ s))/np.linalg.norm(s):.1e}; imaginary/real mismatch {np.linalg.norm((s/(1j*q)).imag)/np.linalg.norm(s/q):.1e}")
print("tau^T tau (should be (kappa V / k_t) * identity = %.6f * identity if the energy is (1/2) kappa |S|^2 per volume):" % kappaV); print(tau.T @ tau)
print("do the three tau columns span the self-stress space? residual:", f"{np.linalg.norm(tau - SS @ (SS.T @ tau)):.1e}", "; dimension of self-stress space", SS.shape[1])
# check on the other frozen directions: slip of a long wave equals tau applied to its S
for kh, pol in (([1, 1, 0], [0, 0, 1]), ([1, 1, 0], [1, -1, 0]), ([1, 1, 1], [1, -1, 0]), ([1, 1, 1], [1, 1, -2]), ([1, 0, 0], [0, 0, 1])):
    s, S, q = longwave_slip(kh, pol); pred = tau @ (S/(1j*q)).real
    print(f"   wave along {kh}, turn along {pol}: |slip/(iq) - tau S| / |tau S| = {np.linalg.norm((s/(1j*q)) - pred)/np.linalg.norm(pred):.1e}")
# form of tau at each contact
print("form of tau at each contact: compare with g * (1 - n n^T) and with g * [n]x")
for c, (i, j, n) in enumerate(con[:4]):
    t = tau[3*c:3*c + 3, :]; P = np.eye(3) - np.outer(n, n)
    gP = np.trace(t.T @ P)/np.trace(P.T @ P); gX = np.trace(t.T @ skew(n))/np.trace(skew(n).T @ skew(n))
    print(f"   contact {c} (spheres {i},{j}, colours {int(eps[i])},{int(eps[j])}), n = {np.round(n, 4)}: best g for projector form {gP:+.6f} (misfit {np.linalg.norm(t - gP*P):.1e}); best g for cross form {gX:+.6f} (misfit {np.linalg.norm(t - gX*skew(n)):.1e})")
# one re-seated contact per cell: uniform S it leaves, S = - (tau^T tau)^-1 tau^T p ; moment = S * Vcell
print("uniform strain field left by re-seating one contact per cell by a unit tangential slip p (S times cell volume, in units d * |p|):")
G = np.linalg.inv(tau.T @ tau)
moms = []; chk = []; par = []
for c, (i, j, n) in enumerate(con):
    e1 = np.cross(n, [0.3, 0.5, 0.81]); e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1)
    for e in (e1, e2):
        p = np.zeros(36); p[3*c:3*c + 3] = e
        S = -G @ (tau.T @ p); moms.append(np.linalg.norm(S)*Vcell); par.append(np.linalg.norm(S + 0.5*e))
        # direct check by least squares over all turns: what the turns cannot relax is the part of p in the self-stress space
        th = np.linalg.lstsq(C0, p, rcond=None)[0]; res = C0 @ th - p
        chk.append((np.linalg.norm(res - tau @ S), abs(res @ res - np.linalg.norm(SS.T @ p)**2), res @ res))
chk = np.array(chk)
# tau comes from a wave at q = 1e-3, so it is good to about 1e-7; the comparison with the exact self-stress projector is good to rounding
assert chk[:, 0].max() < 1e-6 and chk[:, 1].max() < 1e-12
print("   magnitude for the 24 unit re-seats: min %.6f, max %.6f   (8 sqrt 2 = %.6f)" % (min(moms), max(moms), 8*sqrt(2)))
print("   S = -(1/2) p / d^3-per-cell normalisation, i.e. S left behind is minus one half of the re-seat direction: largest |S + p/2| = %.1e" % max(par))
print("   direct least-squares check: largest |residual - tau S| = %.1e; largest ||residual|^2 - |self-stress part of p|^2| = %.1e; energy left per re-seat (1/2) k_t |residual|^2 = %.6f to %.6f k_t |p|^2" % (chk[:, 0].max(), chk[:, 1].max(), 0.5*chk[:, 2].min(), 0.5*chk[:, 2].max()))
# (d) a whole turn of one sphere: the eigen-slip it is equivalent to at its three contacts, and its part in the self-stress space
for m in ([1, 0, 0], [1, 1, 1], [0.2, -0.7, 0.4]):
    m = np.array(m, float); m /= np.linalg.norm(m); th = np.zeros(24); th[0:3] = 2*np.pi*m
    p = C0 @ th
    print(f"whole turn of sphere 0 about {np.round(m, 3)}: equivalent re-seat of its three contacts has size {np.linalg.norm(p):.4f}; its part in the self-stress space: {np.linalg.norm(SS.T @ p):.1e}")
```

Output of `d3.py`:

```text
spheres 8, contacts 12, tangential slip components 24, turn components 24
rank of the rolling conditions at zero wave vector: 21 ; turns that slip nothing: 3 ; states of self-stress: 3
the uniform alternating turns are among the zero-slip turns: residual 0.0e+00
wave along [0, 1, 0], turn along [0, 0, 1]: S/(iq) = [1. 0. 0.]; part of the slip pattern outside the self-stress space: 1.5e-04; imaginary/real mismatch 1.8e-04
wave along [0, 0, 1], turn along [1, 0, 0]: S/(iq) = [0. 1. 0.]; part of the slip pattern outside the self-stress space: 1.5e-04; imaginary/real mismatch 1.8e-04
wave along [1, 0, 0], turn along [0, 1, 0]: S/(iq) = [0. 0. 1.]; part of the slip pattern outside the self-stress space: 1.5e-04; imaginary/real mismatch 1.8e-04
tau^T tau (should be (kappa V / k_t) * identity = 0.500000 * identity if the energy is (1/2) kappa |S|^2 per volume):
[[ 0.5 -0.   0. ]
 [-0.   0.5 -0. ]
 [ 0.  -0.   0.5]]
do the three tau columns span the self-stress space? residual: 6.6e-08 ; dimension of self-stress space 3
   wave along [1, 1, 0], turn along [0, 0, 1]: |slip/(iq) - tau S| / |tau S| = 3.3e-04
   wave along [1, 1, 0], turn along [1, -1, 0]: |slip/(iq) - tau S| / |tau S| = 3.1e-04
   wave along [1, 1, 1], turn along [1, -1, 0]: |slip/(iq) - tau S| / |tau S| = 3.1e-04
   wave along [1, 1, 1], turn along [1, 1, -2]: |slip/(iq) - tau S| / |tau S| = 3.1e-04
   wave along [1, 0, 0], turn along [0, 0, 1]: |slip/(iq) - tau S| / |tau S| = 1.8e-04
form of tau at each contact: compare with g * (1 - n n^T) and with g * [n]x
   contact 0 (spheres 0,5, colours 1,-1), n = [-0.7071  0.7071  0.    ]: best g for projector form +0.250000 (misfit 1.9e-08); best g for cross form -0.000000 (misfit 3.5e-01)
   contact 1 (spheres 0,6, colours 1,-1), n = [ 0.7071  0.     -0.7071]: best g for projector form +0.250000 (misfit 1.9e-08); best g for cross form -0.000000 (misfit 3.5e-01)
   contact 2 (spheres 0,7, colours 1,-1), n = [ 0.     -0.7071  0.7071]: best g for projector form +0.250000 (misfit 1.9e-08); best g for cross form -0.000000 (misfit 3.5e-01)
   contact 3 (spheres 1,4, colours 1,-1), n = [ 0.7071 -0.7071  0.    ]: best g for projector form +0.250000 (misfit 1.9e-08); best g for cross form -0.000000 (misfit 3.5e-01)
uniform strain field left by re-seating one contact per cell by a unit tangential slip p (S times cell volume, in units d * |p|):
   magnitude for the 24 unit re-seats: min 11.313708, max 11.313709   (8 sqrt 2 = 11.313708)
   S = -(1/2) p / d^3-per-cell normalisation, i.e. S left behind is minus one half of the re-seat direction: largest |S + p/2| = 3.2e-08
   direct least-squares check: largest |residual - tau S| = 3.1e-08; largest ||residual|^2 - |self-stress part of p|^2| = 1.7e-16; energy left per re-seat (1/2) k_t |residual|^2 = 0.062500 to 0.062500 k_t |p|^2
whole turn of sphere 0 about [1. 0. 0.]: equivalent re-seat of its three contacts has size 4.4429; its part in the self-stress space: 2.3e-16
whole turn of sphere 0 about [0.577 0.577 0.577]: equivalent re-seat of its three contacts has size 5.4414; its part in the self-stress space: 1.1e-15
whole turn of sphere 0 about [ 0.241 -0.843  0.482]: equivalent re-seat of its three contacts has size 3.8569; its part in the self-stress space: 1.5e-15
```

**`d3b.py`** — extra read-outs: the count and ranks, the lengthwise coefficient, the energy left after re-seating in blocks.

```python
"""Derivation 3, extra read-outs (not listed in the frozen method; the model is the frozen one, M1 with its fourth-order term).
(1) Count of conditions and freedoms; rank of the rolling conditions at wave vectors other than zero.
(2) The lengthwise turn makes a lengthwise strain at second order in the wave vector: S_L = a(khat) k^2 phi_L; a(khat) by direction.
(3) Energy left in the springs after one contact, or a row of contacts, is re-seated in a block of L x L x L cubic cells with
    periodic walls, by a sum over the allowed wave vectors. Linear algebra on matrices of 36 by 24. Units d = 1, k_t = 1."""
import numpy as np
from math import sqrt, pi
from d1 import net, bonds
np.set_printoptions(precision=6, suppress=True, linewidth=220)
def skew(v): return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0.0]])
A8, B8 = net('srs8'); bl = bonds(A8, B8); N = len(B8); acell = A8[0, 0]
con = [(a, b, v) for (a, b, v) in bl if a < b]; assert len(con) == 12
eps = {0: 1}; stack = [0]
while stack:
    s_ = stack.pop()
    for (a, b, v) in bl:
        if a == s_ and b not in eps: eps[b] = -eps[s_]; stack.append(b)
eps = np.array([eps[i] for i in range(N)], float)
def Cmat(k):
    C = np.zeros((36, 24), complex)
    for c, (i, j, n) in enumerate(con):
        X = -0.5*skew(n)
        C[3*c:3*c + 3, 3*i:3*i + 3] += X*np.exp(-0.5j*(k @ n)); C[3*c:3*c + 3, 3*j:3*j + 3] += X*np.exp(0.5j*(k @ n))
    return C
alt = np.concatenate([eps[i]*np.eye(3) for i in range(N)], axis=0)       # theta_i = eps_i * phi
tau = np.zeros((36, 3))                                                   # slip pattern of a uniform S: (1/4)(1 - n n^T) S at each contact (d3.py)
for c, (i, j, n) in enumerate(con): tau[3*c:3*c + 3, :] = 0.25*(np.eye(3) - np.outer(n, n))
assert np.allclose(tau.T @ tau, 0.5*np.eye(3))

print("(1) count per sphere: 3 contacts x 2 slide conditions / 2 spheres = 3 conditions, against 3 turning freedoms (balanced)")
rng = np.random.default_rng(3)
for lab, k in (("k = 0", np.zeros(3)), ("generic, |k| = 0.01", 0.01*np.array([0.31, 0.52, 0.80])/np.linalg.norm([0.31, 0.52, 0.80])),
               ("generic, |k| = 0.7", 0.7*np.array([0.31, 0.52, 0.80])/np.linalg.norm([0.31, 0.52, 0.80])),
               ("along [100], |k| = 0.3", np.array([0.3, 0, 0])), ("along [111], |k| = 0.3", 0.3*np.ones(3)/sqrt(3)),
               ("along [110], |k| = 0.3 (in a plane perpendicular to a body diagonal)", 0.3*np.array([1, 1, 0])/sqrt(2)),
               ("along [1,1,-2], |k| = 0.3 (same)", 0.3*np.array([1, 1, -2])/sqrt(6)),
               ("in such a plane, |k| = 1.9", 1.9*np.array([2, -3, 1])/sqrt(14))):
    sv = np.linalg.svd(Cmat(k), compute_uv=False)
    r = int((sv > 1e-9).sum()); print(f"   {lab}: rank {r} of 24; states of self-stress {24 - r}; smallest three singular values {np.round(sv[-3:], 6)}")
cnt = 0
for t in range(200):
    k = rng.normal(size=3); k *= rng.uniform(0.05, 3.0)/np.linalg.norm(k)
    cnt += int((np.linalg.svd(Cmat(k), compute_uv=False) > 1e-9).sum() == 24)
print(f"   200 random wave vectors: rank 24 (no state of self-stress) in {cnt}")

print("(2) lengthwise turn phi = khat at wave vector q*khat, every other turn relaxed: the slip left over, as a strain")
def a_of(khat, q):
    khat = np.array(khat, float); khat /= np.linalg.norm(khat); C = Cmat(q*khat)
    th0 = alt @ khat
    Qc = np.linalg.svd(np.eye(24) - np.outer(th0, th0)/(th0 @ th0))[0][:, :23]          # all other turns, including the two sideways ones
    y = np.linalg.lstsq(C @ Qc, -(C @ th0), rcond=None)[0]; s = C @ (th0 + Qc @ y)
    S = 2*(tau.T @ s)                                                                 # (tau^T tau)^-1 = 2
    out = np.linalg.norm(s - tau @ S)/max(np.linalg.norm(s), 1e-300)
    return S, khat, np.linalg.norm(s), out
def closed(kh): return (2*np.sum(np.array(kh)**4) - 1)/(2*sqrt(2))                      # closed form found by inspection: a = (d / 2 sqrt 2)(2 sum n_i^4 - 1)
worst = 0.0
for khat in ([1, 0, 0], [1, 1, 1], [1, 1, 0], [1, 1, -2], [2, 1, 0], [3, 1, 1], [1, 2, 3], [0.31, 0.52, 0.80], [-0.7, 0.2, 0.4], [0.1, 0.9, -0.3]):
    vals = []
    for q in (0.02, 0.01):
        S, kh, ns, out = a_of(khat, q); SL = S @ kh; vals.append((SL.real/q**2, SL.imag/q**2, np.linalg.norm(S - SL*kh)/q**2, ns**2/(8*q**4)))
    worst = max(worst, abs(vals[1][0] - closed(kh)))
    print(f"   khat {khat}: a = S_L/q^2 = {vals[0][0]:+.6f} (q=0.02), {vals[1][0]:+.6f} (q=0.01), imaginary part {vals[1][1]:.1e}; closed form {closed(kh):+.6f}; sideways part/q^2 = {vals[1][2]:.1e}; eta = |slip|^2/(8 q^4) = {vals[1][3]:.6f}; a^2/16 = {vals[1][0]**2/16:.6f}")
print(f"   a against the closed form (2 sum n_i^4 - 1)/(2 sqrt 2): largest difference at q = 0.01 over the ten directions {worst:.1e};  1/(2 sqrt 2) = {1/(2*sqrt(2)):.6f}, 1/(6 sqrt 2) = {1/(6*sqrt(2)):.6f}")
print("   average of a^2 around the great circle perpendicular to a direction R (it sets the 1/R energy of two hedgehogs of the turn field along R), units d^2:")
for Rh in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 1, -1], [2, 1, 0]):
    Rh_ = np.array(Rh, float)/np.linalg.norm(Rh); e1 = np.cross(Rh_, [0.3, 0.5, 0.81]); e1 /= np.linalg.norm(e1); e2 = np.cross(Rh_, e1)
    ts = np.linspace(0, 2*pi, 96, endpoint=False)
    lat = np.mean([abs(a_of(np.cos(t)*e1 + np.sin(t)*e2, 0.01)[0] @ (np.cos(t)*e1 + np.sin(t)*e2))**2/0.01**4 for t in ts])
    cf = np.mean([closed(np.cos(t)*e1 + np.sin(t)*e2)**2 for t in ts])
    print(f"      R along {Rh}: lattice {lat:.6f}; closed form {cf:.6f}   (3/64 = {3/64:.6f}, 27/1024 = {27/1024:.6f})")
print("(3) energy left after re-seating, block of L^3 cubic cells, periodic walls: E = (1/2) k_t (1/L^3) sum_k |part of p(k) outside the range of C(k)|^2")
c0 = [c for c, (i, j, n) in enumerate(con) if abs(n[0]) < 1e-9][0]; n0 = con[c0][2]
print(f"   contact used: number {c0}, spheres {con[c0][0]},{con[c0][1]}, n = {np.round(n0, 4)}; re-seat direction x (tangential); rows run along x, one re-seated contact per cubic cell, cell edge {acell:.6f}")
phat = np.zeros(36); phat[3*c0] = 1.0
def block(L, rows_n):
    """returns for each n in rows_n: (total energy, part from k = 0, part from other wave vectors that have a state of self-stress, their number)"""
    E = {n: [0.0, 0.0, 0.0, 0] for n in rows_n}
    for n1 in range(L):
        for n2 in range(L):
            for n3 in range(L):
                k = 2*pi/(L*acell)*np.array([n1, n2, n3], float)
                U, sv, Vt = np.linalg.svd(Cmat(k)); r = int((sv > 1e-9).sum())
                if r == 24: continue
                res = phat - U[:, :r] @ (U[:, :r].conj().T @ phat); w = (res.conj() @ res).real
                for n in rows_n:
                    f = abs(sum(np.exp(-1j*k[0]*acell*j) for j in range(n)))**2
                    e = 0.5*w*f/L**3; E[n][0] += e
                    if n1 == n2 == n3 == 0: E[n][1] += e
                    else: E[n][2] += e; E[n][3] += 1
    return E
kappaPhi2 = (1/(32*sqrt(2)))*16.0          # kappa * Phi^2 for Phi = 4 p (moment 8 sqrt2 d p per re-seat, one per cell edge 2 sqrt2 d)
print("   for comparison, were the field not cancelled: kappa Phi^2 = %.6f k_t p^2 d, and two ends n cells apart would hold -kappa Phi^2/(4 pi n a) = -%.6f/n" % (kappaPhi2, kappaPhi2/(4*pi*acell)))
rows_n = (1, 2, 4, 8)
print("   L    wave vectors with a state of self-stress (other than k=0)    energy for a row of n = 1, 2, 4, 8 re-seated contacts (k_t p^2)       E*L for n = 1, 2, 4, 8")
for L in (2, 4, 8, 12, 16, 24):
    E = block(L, rows_n)
    print(f"   {L:2d}   {E[1][3]:6d} of {L**3:6d}   " + "  ".join(f"{E[n][0]:.6f}" for n in rows_n) + "    " + "  ".join(f"{E[n][0]*L:.4f}" for n in rows_n) + f"    (k=0 part for n=1: {E[1][1]:.2e})")
```

Output of `d3b.py`:

```text
(1) count per sphere: 3 contacts x 2 slide conditions / 2 spheres = 3 conditions, against 3 turning freedoms (balanced)
   k = 0: rank 21 of 24; states of self-stress 3; smallest three singular values [0. 0. 0.]
   generic, |k| = 0.01: rank 24 of 24; states of self-stress 0; smallest three singular values [0.002502 0.002498 0.      ]
   generic, |k| = 0.7: rank 24 of 24; states of self-stress 0; smallest three singular values [0.15779  0.156298 0.001247]
   along [100], |k| = 0.3: rank 24 of 24; states of self-stress 0; smallest three singular values [0.076717 0.072737 0.007903]
   along [111], |k| = 0.3: rank 24 of 24; states of self-stress 0; smallest three singular values [0.077605 0.070909 0.002671]
   along [110], |k| = 0.3 (in a plane perpendicular to a body diagonal): rank 23 of 24; states of self-stress 1; smallest three singular values [0.076476 0.072477 0.      ]
   along [1,1,-2], |k| = 0.3 (same): rank 23 of 24; states of self-stress 1; smallest three singular values [0.076479 0.07248  0.      ]
   in such a plane, |k| = 1.9: rank 23 of 24; states of self-stress 1; smallest three singular values [0.226036 0.021161 0.      ]
   200 random wave vectors: rank 24 (no state of self-stress) in 200
(2) lengthwise turn phi = khat at wave vector q*khat, every other turn relaxed: the slip left over, as a strain
   khat [1, 0, 0]: a = S_L/q^2 = +0.353552 (q=0.02), +0.353553 (q=0.01), imaginary part -3.2e-15; closed form +0.353553; sideways part/q^2 = 6.7e-15; eta = |slip|^2/(8 q^4) = 0.007813; a^2/16 = 0.007812
   khat [1, 1, 1]: a = S_L/q^2 = -0.117856 (q=0.02), -0.117852 (q=0.01), imaginary part 8.1e-15; closed form -0.117851; sideways part/q^2 = 1.7e-13; eta = |slip|^2/(8 q^4) = 0.000868; a^2/16 = 0.000868
   khat [1, 1, 0]: a = S_L/q^2 = +0.000000 (q=0.02), -0.000000 (q=0.01), imaginary part -3.1e-16; closed form -0.000000; sideways part/q^2 = 4.5e-13; eta = |slip|^2/(8 q^4) = 0.000000; a^2/16 = 0.000000
   khat [1, 1, -2]: a = S_L/q^2 = +0.000000 (q=0.02), +0.000000 (q=0.01), imaginary part -1.5e-15; closed form +0.000000; sideways part/q^2 = 7.2e-14; eta = |slip|^2/(8 q^4) = 0.000000; a^2/16 = 0.000000
   khat [2, 1, 0]: a = S_L/q^2 = +0.127279 (q=0.02), +0.127279 (q=0.01), imaginary part -2.1e-15; closed form +0.127279; sideways part/q^2 = 2.2e-04; eta = |slip|^2/(8 q^4) = 0.001013; a^2/16 = 0.001012
   khat [3, 1, 1]: a = S_L/q^2 = +0.131486 (q=0.02), +0.131487 (q=0.01), imaginary part 2.4e-15; closed form +0.131487; sideways part/q^2 = 2.6e-04; eta = |slip|^2/(8 q^4) = 0.001081; a^2/16 = 0.001081
   khat [1, 2, 3]: a = S_L/q^2 = +0.000000 (q=0.02), -0.000000 (q=0.01), imaginary part 3.8e-15; closed form +0.000000; sideways part/q^2 = 7.0e-13; eta = |slip|^2/(8 q^4) = 0.000000; a^2/16 = 0.000000
   khat [0.31, 0.52, 0.8]: a = S_L/q^2 = -0.010170 (q=0.02), -0.010170 (q=0.01), imaginary part 7.7e-15; closed form -0.010170; sideways part/q^2 = 1.5e-05; eta = |slip|^2/(8 q^4) = 0.000006; a^2/16 = 0.000006
   khat [-0.7, 0.2, 0.4]: a = S_L/q^2 = +0.043443 (q=0.02), +0.043442 (q=0.01), imaginary part 8.9e-16; closed form +0.043442; sideways part/q^2 = 7.2e-05; eta = |slip|^2/(8 q^4) = 0.000118; a^2/16 = 0.000118
   khat [0.1, 0.9, -0.3]: a = S_L/q^2 = +0.213684 (q=0.02), +0.213686 (q=0.01), imaginary part -2.6e-16; closed form +0.213686; sideways part/q^2 = 3.8e-04; eta = |slip|^2/(8 q^4) = 0.002854; a^2/16 = 0.002854
   a against the closed form (2 sum n_i^4 - 1)/(2 sqrt 2): largest difference at q = 0.01 over the ten directions 1.3e-06;  1/(2 sqrt 2) = 0.353553, 1/(6 sqrt 2) = 0.117851
   average of a^2 around the great circle perpendicular to a direction R (it sets the 1/R energy of two hedgehogs of the turn field along R), units d^2:
      R along [1, 0, 0]: lattice 0.046875; closed form 0.046875   (3/64 = 0.046875, 27/1024 = 0.026367)
      R along [1, 1, 0]: lattice 0.026367; closed form 0.026367   (3/64 = 0.046875, 27/1024 = 0.026367)
      R along [1, 1, 1]: lattice 0.000000; closed form 0.000000   (3/64 = 0.046875, 27/1024 = 0.026367)
      R along [1, 1, -1]: lattice 0.000000; closed form 0.000000   (3/64 = 0.046875, 27/1024 = 0.026367)
      R along [2, 1, 0]: lattice 0.025875; closed form 0.025875   (3/64 = 0.046875, 27/1024 = 0.026367)
(3) energy left after re-seating, block of L^3 cubic cells, periodic walls: E = (1/2) k_t (1/L^3) sum_k |part of p(k) outside the range of C(k)|^2
   contact used: number 2, spheres 0,7, n = [ 0.     -0.7071  0.7071]; re-seat direction x (tangential); rows run along x, one re-seated contact per cubic cell, cell edge 2.828427
   for comparison, were the field not cancelled: kappa Phi^2 = 0.353553 k_t p^2 d, and two ends n cells apart would hold -kappa Phi^2/(4 pi n a) = -0.009947/n
   L    wave vectors with a state of self-stress (other than k=0)    energy for a row of n = 1, 2, 4, 8 re-seated contacts (k_t p^2)       E*L for n = 1, 2, 4, 8
    2        3 of      8   0.023437  0.031250  0.125000  0.500000    0.0469  0.0625  0.2500  1.0000    (k=0 part for n=1: 7.81e-03)
    4       27 of     64   0.014648  0.019531  0.015625  0.062500    0.0586  0.0781  0.0625  0.2500    (k=0 part for n=1: 9.77e-04)
    8      171 of    512   0.008667  0.011323  0.013765  0.007812    0.0693  0.0906  0.1101  0.0625    (k=0 part for n=1: 1.22e-04)
   12      443 of   1728   0.006137  0.008116  0.009761  0.011497    0.0736  0.0974  0.1171  0.1380    (k=0 part for n=1: 3.62e-05)
   16      843 of   4096   0.004745  0.006334  0.007659  0.008873    0.0759  0.1013  0.1225  0.1420    (k=0 part for n=1: 1.53e-05)
   24     2027 of  13824   0.003263  0.004402  0.005389  0.006208    0.0783  0.1056  0.1293  0.1490    (k=0 part for n=1: 4.52e-06)
```
