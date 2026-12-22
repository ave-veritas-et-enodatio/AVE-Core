# Spin one-half on the one-number-per-contact medium, tested in two places — PREREG

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Algebra, one linear least-squares solve and
the eigenvalues of one fixed matrix on each of three finite blocks of the net, eigenvalues of
four-by-four matrices at sampled wave vectors, and sums over small meshes of wave vectors. No
engine code, no time-stepped simulation, no relaxation by repeated steps, no KB or manuscript
edit, no claim minted, no matrix row, no status changed.

**What this is.** The frozen part of the step that follows
`research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md` and
`research/2026-12-22_grain-sized-locks-and-the-missing-second-length_note.md`. Those left a
whole charge that moves with light free, but with no spin, and a suggestion that spin
one-half may have to come before the mass (item 6 of the program before items 5 and 8). Here
two places where this medium may already carry half a unit of turning are tested. It is
committed before anything is computed. The result goes in a separate note in a later commit.

**Grant's choice.** *Grant* (2026-12-22, 14:01Z), on the choice put to him after the
one-angle result: he chose "Spin one-half, brought forward". The text of that option: "On
paper I test two places where this medium may carry half a unit of turning: the two counts
together, and the moving count's two-part waves. Item 6 before items 5 and 8. Frozen note
first, no runs."

**What this is not.** No spin is put in. Nothing is added to the medium. The muon, the
electron's mass and its width are not attempted.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 1. Claim

The one-number-per-contact medium on the srs net, as it stands after the last two steps,
carries half a unit of turning ($\hbar/2$) in at least one of two places, and in that place
the half unit can be the electron's spin.

The two places:

1. **The two counts together.** One unit of the count on a sphere (the charge) near one unit
   of the count in a cell (the pole).
2. **The moving count's two-part waves.** The states of one moving sphere unit at the corner
   point P of the zone of wave vectors, where two of its four levels meet.

The first half of the claim is the tests P1, P2 (place 1) and W1 to W3 (place 2). The second
half is the kill tests K1 to K3 (place 1) and E1 to E4 (place 2). W4 is a reading of the
magnetic moment and decides nothing by itself.

## 2. Model (frozen)

Nothing is changed. Carried in, with their status:

- The medium: one angle $a_{ij}$ on each contact of the srs net, rings of ten, energy
  $\tfrac{\rho}{2}\sum\dot a^2+\tfrac{\kappa}{2}\sum_{\rm rings}(\text{ring sum}-2\pi m)^2$.
  Assumptions M2 (no sphere has a preferred zero) and P (whole turns of a ring cost nothing),
  both *mine*.
- Assumption Q (*mine*): the standard quantum rule on each contact angle, $\hbar$ put in. With
  the count on the spheres as the electron's charge, $g^2=\hbar/\sqrt{\kappa\rho}=4\pi\alpha$.
- Assumption A (*mine*): one angle on each sphere with inertia $I$ and coupling $J$, the
  spheres' angles spread. One sphere unit then hops between touching spheres with amplitude
  $t=JF/2$, and on a contact with angle $a_{ij}$ the hop carries the phase $e^{\pm i a_{ij}}$.
  Its levels on the unbounded net are $-t\,\varepsilon(\mathbf k)$, with $\varepsilon$ the
  eigenvalues of the net's neighbour matrix, between $-3$ and $3$.
- The two units are tied: one sphere unit times one cell unit is one full turn times $\hbar$,
  which is $h$ (whole-turns result, test H2). The cell unit weighs $29.8\,\hbar c/d$.

**What "half a unit" means on a net.** A net has no continuous turns, so "angular momentum
$\hbar/2$" has no exact meaning on it. Three meanings that can be decided are used, and each
test says which:

- (a) *Phase.* A sphere unit carried round a closed path of contacts returns with its phase
  turned by the ring sums the path encloses. Half the lines of a pole is half a turn.
- (b) *The net's own turns.* The net has half-turn and third-turn motions that map it onto
  itself. Two half-turns about perpendicular lines, done in the two orders, agree for anything
  that turns like a whole unit and differ by a sign for anything that turns like a half unit.
  That sign does not depend on how the motions are written down.
- (c) *Long waves.* Close to a point where levels meet, or far from a pole, continuous turns
  exist to first order, and the half unit shows as a twofold lowest level, levels in groups
  of 2, 4, 6, and a two-part wave that turns with its wave vector.

**Standard results leaned on** (*Standard*; retrieved 2026-12-22 unless marked):

- A charge $e$ and a pole $g$ at rest carry angular momentum $eg/c$ (Gaussian units) in their
  joint field, along the line joining them, whatever their distance; it is a whole number of
  half units when $eg=n\hbar c/2$. J. J. Thomson 1904; K. A. Milton, "Theoretical and
  experimental status of magnetic monopoles", arXiv:hep-ex/0602040, eqs. 2.3 and 2.4.
- A spinless charge with a spinless pole "may bear net half-integer spin", and the pair then
  obeys the usual connection of spin and statistics. A. S. Goldhaber, Phys. Rev. Lett. 36,
  1122 (1976). See also R. Jackiw and C. Rebbi, Phys. Rev. Lett. 36, 1116 (1976) and
  P. Hasenfratz and G. 't Hooft, Phys. Rev. Lett. 36, 1119 (1976) (titles and places only;
  not read).
- On any net with local, translation-invariant hopping, handed two-part waves come in sets
  whose hands cancel. H. B. Nielsen and M. Ninomiya, Nucl. Phys. B 185, 20 (1981);
  B 193, 173 (1981); Phys. Lett. B 105, 219 (1981).
- The srs net's space group ($I4_132$, number 214) at the corner point P: with spin put in,
  the levels there turn like a whole unit, because the translation phases "have effectively
  converted a half-integer spin representation into an integer-spin representation".
  B. Bradlyn and others, "Beyond Dirac and Weyl fermions", arXiv:1603.03093. The same
  phases acting on a wave with no spin is what test W3 looks at.
- The magnetic moment of a wave packet from its own circulating flow,
  $\mathbf m=-i\,(e/2\hbar)\,\langle\nabla u|\times(H-\varepsilon)|\nabla u\rangle$, which for
  the positive-energy states of Dirac's equation gives the Bohr magneton. D. Xiao, M.-C.
  Chang and Q. Niu, "Berry phase effects on electronic properties", arXiv:0907.2021, §IV.A.
- The neighbour matrix of the srs net: levels $\pm\sqrt3$, each twofold, at P; threefold
  levels at the zone centre and at H. M. Tsuchiizu, Phys. Rev. B 94, 195426 (2016),
  arXiv:1609.09762 (retrieved for the last step).

## 3. Method (frozen)

Units: $d=1$ (sphere diameter), hop $t=1$ unless said. Everything is static linear algebra.

**Place 1.**

1. *The block.* Take one cell of the net (its three rings of ten and fourteen spheres) and
   all cells whose centres lie within a radius $R$ of its centre, for $R=4$, $6$ and $8$. The
   block is those cells, with their rings, contacts and spheres. A block made of whole cells
   is used so that every closed path of contacts in it is a sum of its rings; this is checked
   by counting (rank of the ring matrix against contacts minus spheres plus one).
2. *The pole's field.* Put one cell unit in the middle cell by a string of whole turns on
   rings leading out of the block, and find the contact angles that make the ring energy
   least. This is one linear least-squares solve. The ring sums less the string are the
   pole's lines.
3. *The hop matrix.* For one sphere unit, the matrix with $-t\,e^{i a_{ij}}$ on each contact of
   the block. Its lowest twelve eigenvalues, with the pole and with no pole. Nothing else is
   varied.
4. *The pole is held still.* It weighs $29.8\,\hbar c/d$ against a hop of less than
   $0.6\,\hbar c/d$, and it passes between cells with a factor $e^{-7.03}$.

**Place 2.**

5. *The crossing.* At $\mathbf P=(\pi/A)(1,1,1)$ and at $-\mathbf P$ ($A=2\sqrt2\,d$ the cube
   side), for each of the levels $\pm\sqrt3$: the two-by-two matrix of the first-order
   problem in the offset $\mathbf q$, written as $\sum_{ij}q_iM_{ij}\sigma_j$ plus a common
   slope. $MM^{\mathsf T}$, the common slope and $\det M$.
6. *Turning number.* The flux of the level's curvature through a sphere of radius $0.05/d$
   round each point where levels meet (P, $-$P, the zone centre and H), on a mesh of the
   sphere, by the standard product of overlaps round each mesh cell.
7. *The net's own motions.* All motions (a turn of the cube group with a shift) that map the
   net onto itself are found from the positions of the four spheres of the repeating cell.
   Those that keep P are written as four-by-four matrices on the waves at P. For the
   half-turns about lines along x and y, the product "first, second, first undone, second
   undone" is formed on each twofold level at P, and for comparison on the levels at H.
8. *Moment.* The formula of Xiao, Chang and Niu with the hop matrix in true positions, at
   offsets of $0.01/d$ and $0.001/d$ from P along [100], [110] and [111], on the upper branch.
9. *Speeds and levels.* The speed $v$ at the crossing against light's
   ($c^2=32\kappa d^2/\rho$), the fastest wave of the same unit (from the last step), and the
   place of the two crossings above the unit's lowest level.

## 4. Pass tests (frozen)

Each is decided as written. A test that fails is reported as failed.

**Place 1: the two counts together.**

- P1: "P1 phase round the unit's own rings: with one cell unit in the middle cell of a block made of whole cells, the lowest-energy field sends a third of a turn of ring sum through each of the three rings of that cell, to within 1e-9 of a turn, so that a sphere unit carried once round any one of them returns with its phase turned by a third of a turn"
- P2: "P2 twofold lowest state: for one sphere unit hopping on that block in the field of the cell unit, the lowest level is twofold (its two energies equal to within 1e-8 of the hop t) and the next level lies at least a hundred times that tolerance above, at each of the three block sizes; with no cell unit the lowest level on the same blocks is single"
- K1: "K1 no pole on the electron: the object that carries the half unit carries no net cell unit"
- K2: "K2 weight: the object's rest energy can equal the electron's 0.510999 MeV at a grain no larger than 6e-18 m"
- K3: "K3 holds together: the sphere unit has a state bound to the cell unit, that is a level below the lowest level of a free sphere unit, which lies 3 hops below the middle of its range"

**Place 2: the moving count's two-part waves.**

- W1: "W1 two parts, one speed: at the zone corner P the moving unit's levels at plus and minus root-3 hops are each twofold, and to first order in the offset from P each splits in two with the same speed in every direction: the three-by-three matrix M of the first-order problem satisfies M times its transpose equal to v squared times the unit matrix to within 1e-9, with no common slope"
- W2: "W2 handed: the determinant of M is not zero, the turning number of the upper branch on a small sphere round the point is plus or minus 1, and for the same level it has the same sign at P and at minus P"
- W3: "W3 a full turn reverses the sign: on each twofold level at P, the net's own half-turn motions about a line along x and a line along y, both of which keep P, give results that differ by a factor of exactly minus 1 when applied in the two orders, to within 1e-9"
- W4: "W4 moment: the circulating flow of the two-part wave gives a magnetic moment of size e times v over twice the offset, along the line of the offset, which is that of a spin one-half with g = 2 and an inertia equal to its energy from the level at P divided by v squared: the computed size times twice the offset over e times v lies within 5 per cent of 1 at an offset of 0.01/d along [100], [110] and [111]"
- E1: "E1 at rest: the lowest state of one sphere unit is two-part"
- E2: "E2 both hands: two-part waves of opposite hand meet at one level and one wave vector, so that a rest energy can join them"
- E3: "E3 speed: the two-part wave's speed v can be set equal to light's without any wave of the same unit going faster than light"
- E4: "E4 exclusion: two units cannot be put in the same state"

**Verdicts.**

- Half: "A HALF UNIT IS FOUND in the two counts together if P1 and P2 hold, and in the two-part waves if W1, W2 and W3 hold; otherwise NOT FOUND there"
- Electron: "THE ELECTRON'S SPIN IS FOUND in a place only if the half unit is found there and every kill test of that place holds (K1 to K3 for the two counts together, E1 to E4 for the two-part waves); otherwise NOT YET, with what is missing"

## 5. What the result is held against

- *Measured.* The electron has two spin states at rest and $g/2=1.001\,159\,652\,180\,59(13)$
  (as cited in `research/2026-12-21_spoken-discussion-after-the-turning-lock-run_note.md`).
- *Measured.* No magnetic charge has been found on the electron or on ordinary matter (from
  memory, not retrieved today; no number is used). One cell unit is 68.5 times the size of
  $e$ in the same units of force, so K1 does not turn on the size of any limit.
- *Measured.* Electrons obey the exclusion rule: the chance of a breach is below
  $4.2\times10^{-29}$ (VIP-2: C. Curceanu and others, arXiv:1705.02165, retrieved 2026-12-22).
- *Measured.* Electrons exist as free particles at 104.5 GeV, which bounds any grain at
  about $6\times10^{-18}$ m (`research/2026-12-21_voxel-pitch-node-locked-matter-kill-tests_note.md`);
  with light on the same net the bound is about $5\times10^{-28}$ m. K2 uses the looser one.
- *Measured.* The top speed of electrons equals light's to about $5\times10^{-15}$ (Altschul
  2009, as cited in the one-angle result).
- *Branch.* From the one-angle result: the fastest wave of a sphere unit goes at
  $1.633\,t\,d/\hbar$; the unit's lowest level is single, at the zone centre.

## 6. What is expected, written before computing (mine)

- X1. P1 holds exactly, by the three-fold turn of the net about the cell.
- X2. P2 holds at all three sizes. Above the twofold lowest level the levels come in near
  groups of 4 and then 6 states, against 1, 3, 5 with no pole. For a round box in the
  continuum the second group's height above the bottom of the range is 1.92 times the
  first's with the pole and 2.05 without; the blocks should give these within 15 per cent
  at the largest size.
- X3. K1 fails by construction: the pair carries one cell unit. A sphere unit with a cell
  unit and its opposite would have no net pole, and then no half unit either, since no net
  lines pass through a far path. K2 fails: the pair weighs at least $29.8\,\hbar c/d$, which
  is the electron's rest energy only at $d\ge1.15\times10^{-11}$ m. K3 fails: turning the
  phases of the hops can only raise the lowest level, so no level lies below that of a free
  unit.
- X4. W1 holds with $v=\sqrt{2/3}\,t\,d/\hbar=0.8165$.
- X5. W2 holds. At the threefold points the outer branches carry turning numbers of size 2
  and the middle branch 0, and for each gap the numbers over the whole zone add to zero.
- X6. W3 holds on both twofold levels. At H the same two motions agree (factor plus 1) on
  every level.
- X7. W4 holds.
- X8. E1 fails: the lowest state is single. E2 fails: P and $-$P carry the same hand at one
  level, and the opposite hand sits at the other level, $2\sqrt3$ hops away, and in the
  threefold points. E3 fails: $v=c$ needs $t=1.2247\,\hbar c/d$, and the fastest wave of the
  same unit then goes at twice the speed of light. E4 fails: the count on a sphere is any
  whole number.
- X9. Verdicts: a half unit is found in both places; the electron's spin is not yet found
  in either.

If P2 or W3 comes out the other way, the half unit is not there in that place and the
result will say so.

## 7. What this does not attempt

- A third place is not tested: a spin put on each sphere from the start. That is the
  corpus's own position, and Grant's lean of 2026-12-21 on the surface of a sphere as the
  phase space of its spin points the same way. It would be a new assumption and a new
  frozen note.
  - `manuscript/ave-kb/vol1/axioms-and-lattice/ch1-fundamental-axioms/axiom-definitions.md`:16: "The Cosserat microrotational DOF *is* the substrate-native origin of intrinsic spin"
- The measured $g-2$, the muon, the electron's mass and its width.
- Whether the pole can be made light or hidden. No mechanism is proposed for either.
- Motion of the pole, and the quantum state of the pole and the charge together beyond the
  charge moving in the pole's fixed field.
