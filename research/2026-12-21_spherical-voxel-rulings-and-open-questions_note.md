# Spherical-voxel program — rulings of 2026-12-21 and the questions they leave open — RECORD NOTE

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** record of rulings plus paper analysis. No driver, no engine run, no KB or
manuscript edit, no claim minted, no status changed. The counts in §3 are plain linear algebra
on small matrices, described so they can be redone by hand.

**What this is.** Grant's five typed answers of 2026-12-21 to five questions put to him that
day, recorded in his words, with what each one changes on this branch. Three are rulings (§1).
Two are questions back (§2), and his answer to the third also carries a question. §3 records a
conflict between two things this program has been leaning on, as an open question.

**What this is NOT.** Not an edit to any canon line. The rulings in §1 make some corpus lines
out of date; they are listed and left as they are.

**Labels.** *Grant*: his typed words. *Corpus*: a quote with path and line, read at
`73e324b5ab`. *Measured*, *Standard*, *Mine*: as in the other notes on this branch. The wording
of each QUESTION below is a summary of what was put to him; his ANSWERS are verbatim.

---

## 0. One screen

1. **Charter terms: accepted, with a standing qualifier.** Pass within 0.23%, fail beyond 1%,
   the same model must give the tau, and the model is frozen before the number is computed.
   Grant: *"Yes, but let's evaluate each time we use the limits"*.
2. **What charge is: not decided.** Hedgehog winding or (2,3) winding. Grant: *"Idk, keep both
   open and look for ways to derive?"*
3. **Waves slow under strain: yes.** Grant: *"Yes, but uniformly?"* The sign is ruled. This
   reverses the corpus position adopted on 2026-05-18. Five corpus lines now say the opposite
   of the ruling (§1.3). His question "uniformly?" has a two-part answer in standard physics
   (§2.1).
4. **Do voxel centres move, or only spin?** Grant: *"Universe is expanding no?"* Expansion does
   not settle it: centres moving apart, and centres fixed with every pattern shrinking together,
   are the same observations (§2.2).
5. **Spheres with gaps, or space-filling cells?** Grant: *"What has to be true?"* Seven
   requirements are collected in §2.3. The sharpest: with point contacts that are free to twist,
   a packing locks only if its contact rings can be odd.
6. **Open question recorded (§3).** The srs net is the packing whose touching spheres fill
   18.5%, close to $8\pi\alpha$. It contains no triangle and no tetrahedron of touching
   spheres, and with free twist it does not lock. The packings that do contain touching
   tetrahedra fill 74% or all of space. One new fact may matter: on srs the spin motion that is
   the same in every cell IS locked, with exactly the count of four touching spheres, because
   the net's four classes of sphere are joined like the corners of a tetrahedron.

## 1. The three rulings

### 1.1 Charter terms

**Question (summary).** Are the charter's terms accepted: pass within 0.23%, fail beyond 1%, the
same model gives the tau, the model is frozen before the calculation?

**Grant:** *"Yes, but let's evaluate each time we use the limits"*

**Reading.** Charter T4 (freeze first), T5 (the two limits) and T6.2 (the tau) are accepted.
The limits are defaults, not constants: each time they are applied, they are examined again and
the reasons are written down. In practice each attempt's frozen note carries a paragraph headed
"limits evaluated" that states the limits it will be held to and why those are right for that
model, before the number is computed. If an attempt argues for a different limit, the argument
is made there, in advance, and Grant decides.

**Not covered by this answer, and still proposals:** T3.4 (whether a new measured number of
the sphere model may count as a characterization), T6.3 to T6.6, T7 (the ratio must depend on a
sphere property), T8 (what "prove" requires), T9 (the stopping rule), and the confirmation of
the criterion's wording.

### 1.2 What charge is

**Question (summary).** Is charge the hedgehog winding or the (2,3) winding?

**Grant:** *"Idk, keep both open and look for ways to derive?"*

**Reading.** No selection. Both stay candidates, with a standing instruction to look for a
derivation that decides between them. For the charter this means an attempt must say which
reading it uses, list the other as the alternative (T2.3), and may not treat the choice as
settled. The paper test already on this branch that can separate candidates is the far-field
energy test in the hardware note (B3): whatever carries the charge must leave only the Coulomb
field's energy at long range. It has not been run on either reading.

### 1.3 The sign: waves slow under strain

**Question (summary).** Do all waves slow under strain?

**Grant:** *"Yes, but uniformly?"*

**Reading.** The sign is ruled: slower. The question "uniformly?" is taken up in §2.1. This
agrees with requirement A1 of the hardware note, which found three independent reasons for
that sign.

**What it reverses.** The corpus took the opposite position on 2026-05-18 and says so:

- `manuscript/ave-kb/common/two-engine-architecture-a027.md`:30: "Correct picture: wave speed RISES inside the saturated core"
- `manuscript/ave-kb/common/two-engine-architecture-a027.md`:28: "(thinner dielectric → faster propagation)"
- `manuscript/ave-kb/vol1/dynamics/ch4-continuum-electrodynamics/master-equation.md`:90: "the wave speed *increases* as permittivity drops"
- `manuscript/vol_1_foundations/chapters/04_continuum_electrodynamics.tex`:88: "Note: the wave speed \emph{increases} as permittivity drops"
- `manuscript/vol_1_foundations/chapters/04_continuum_electrodynamics.tex`:82: "c_{eff}(V) = c_0 \left(1 - \left(\frac{V}{V_{yield}}\right)^2\right)^{-1/4}"
- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:100: "This is negative, $E^2$-leading"

The last line is a prediction that follows from the old sign: a refractive-index shift below
zero in a strong field. Under the ruling its sign is wrong, and the prediction built on it needs
re-deriving. These six lines are found, not swept for; a pattern search for the same statement
elsewhere has not been done. None was edited. Editing them needs Grant's GO.

One distinction the corpus makes should survive any rewording. It treats two responses
separately: the transverse permittivity, which it has falling (hence "faster"), and the
longitudinal bond compliance, which it has rising (hence slower). The ruling says all waves
slow. Whether the corpus's two-sector split stays, with the transverse sign flipped, or is
replaced, is a question for the walk that precedes any edit.

## 2. The three questions Grant asked back

The answers in this section are mine, from standard physics. They are not rulings.

### 2.1 "uniformly?"

Two different kinds of slowing are in play, and the answer differs.

**Gravity-type slowing (the common mode): uniform across everything, by measurement.** At any
one place, every wave and every pattern must be slowed by the same factor. *Measured:* bodies
of different composition fall alike to $10^{-15}$, and gravity waves and light that crossed the
same 130 million light-years arrived within two seconds of each other (hardware note §12). It
is not uniform from place to place: the change from place to place is what gravity is.

**Strong-field slowing (the nonlinearity): not uniform, by prediction.** *Standard, from
memory.* In a strong magnetic field the vacuum's index rises by 4 units for light of one
polarization and 7 units for the other, the unit being $(\alpha/90\pi)(B/B_c)^2$, and light
travelling along the field is not slowed at all. The strained vacuum behaves as a doubly
refracting crystal. This has not been measured directly in the laboratory.

**Hardware consequence (mine).** The contact law's nonlinearity cannot be one number. It has
to depend on how the wave's polarization sits relative to the strain, and for the vacuum the
two slowings must come out in the ratio 7 to 4. That ratio is a numerical target that needs no
fitted input, and it is a kill test for any candidate cell: compute the two index shifts and
take the ratio.

### 2.2 "Universe is expanding no?"

*Standard (from memory).* Cosmic expansion can be written in two ways that give the same
observations. In one, distances between galaxies grow and atoms keep their size. In the other,
distances stay fixed and every atom, clock and ruler shrinks together as time goes on. Light
from far away is redshifted in both, by the same amount. The second description is the common
mode of the hardware note (C1, C2) changing in time instead of from place to place.

So expansion does not by itself say that voxel centres move. Three readings are open (mine):

| Reading | What it needs | What tests it |
|---|---|---|
| Centres move apart; patterns keep their size | A pattern's size is not a fixed number of cells, which agrees with the 2026-12-21 ruling on $\ell_{node}$. The ratio of pattern size to cell spacing then changes by a factor of about a thousand since the earliest light, and nothing measured may depend on it | Atomic physics in old light is the same as now (measured, from memory) |
| Centres fixed; the common mode drifts in time | Every pattern rescales by the fixed powers in C2 | The same test as C2 |
| New cells are made between old ones | A cell-creation process that leaves no trace in old light | Not examined here; the corpus's genesis account was not read for this note |

In all three, light is carried by rotation between cells (A5), and the expansion is carried by
something common to all cells. Which reading the program takes is Grant's to rule.

### 2.3 "What has to be true?" (spheres with gaps, or cells that fill space)

Collected from the hardware note, with one new item (4).

1. **Isotropy (A4).** The packing's shear waves must go at the same speed in every direction to
   18 decimal places, or light must not be an elastic shear wave of the packing.
2. **Transverse only (A5).** Contacts must pass torque. The stiffness light runs on is
   resistance to relative rotation.
3. **A soft, sharp wall (A1; hardware note §6a).** Contacts that weaken under strain, and a wall
   thinner than a quarter wavelength.
4. **Lock (new; §3).** No free spin motions, unless a free motion costs no energy and can never
   be observed. With point contacts free to twist, this requires contact rings of odd length. A
   packing whose spheres split into two sets, each touching only the other, never locks.
5. **Charge (B3).** Each cell carries a direction, and a charge leaves only the Coulomb field's
   energy far away.
6. **Common mode (C1).** Stiffness and inertia must be able to change together so that
   impedance holds while speed falls. Elastic spheres of fixed mass cannot do this.
7. **Nothing free.** If the fill fraction, the pre-compression or the cell size enters a
   prediction, it is derived or it is counted as a measured input.

On the choice itself (mine): "spheres with gaps or cells that fill space" is largely the same
question as "twist free or twist gripped". Spheres touch at points, and a point contact can be
free to twist. Flat-faced cells touch across faces, and a face contact cannot twist or roll at
all. So the choice of cell shape decides the contact rule, and the contact rule decides
requirement 4 (§3).

## 3. Open question: the srs net against the four-sphere lock

### 3.1 The two things in tension

**The fill fraction.** Touching equal spheres centred on the srs net fill
$\pi\sqrt2/24 = 0.18512$ of space. The corpus's packing fraction is $8\pi\alpha = 0.18340$.
They differ by 0.94%. No mechanism connects them and the match is not exact (mine).

**The lock.** The smallest cluster of touching spheres in which no sphere can spin is four, in a
tetrahedron (§3.2). The idea under test in this program is that a particle is such a lock.

**The conflict.** On the srs net every sphere touches three others, the shortest closed ring of
contacts has ten spheres, and there is no triangle and no tetrahedron anywhere. The four-sphere
lock cannot be built from touching spheres on srs. The corpus names the four:

- `manuscript/backmatter/03_geometric_inevitability.tex`:533: "of the SRS lattice (the chiral rod packing that defines the vacuum)."

but the four there are the four classes of site in the repeating unit, not four spheres that
touch each other in space.

### 3.2 The counts (mine; method below)

Spheres are rigid, centres fixed, contacts do not slip. Each sphere has three spin freedoms. A
contact along the unit vector $n$ between spheres $i$ and $j$ requires
$(\omega_i + \omega_j)\times n = 0$ (rolling; two conditions). "Twist gripped" adds
$(\omega_i - \omega_j)\cdot n = 0$ (one condition). The number of free spin motions is the
number of unknowns minus the rank of these conditions.

Small clusters:

| Cluster | Contacts | Free, twist free | Free, twist gripped |
|---|---|---|---|
| one sphere | 0 | 3 | 3 |
| pair | 1 | 4 | 3 |
| triangle | 3 | 3 | 1 |
| square | 4 | 5 | 3 |
| tetrahedron | 6 | **0** | **0** |

Packings, on periodic blocks of the cubic cell (free motions counted are those that fit the
block):

| Packing | Touch | Fill | Two-set? | Shortest ring | Free, twist free | Free, twist gripped |
|---|---|---|---|---|---|---|
| srs spheres | 3 | 0.1851 | yes | 10 | 3, 9, 23, 45 on blocks of 1, 8, 27, 64 cells | 0 |
| diamond spheres | 4 | 0.3401 | yes | 6 | 3, 7, 11, 15 | 0 |
| bcc spheres | 8 | 0.6802 | yes | 4 | 3 | 0 |
| fcc spheres | 12 | 0.7405 | no | 3 | **0** | 0 |
| flat-faced 14-sided cells on bcc points | 14 | 1 | no | 3 | **0** | 0 |

The last row treats each face contact as a rolling contact at the face centre, which is
generous; a real face contact grips completely.

Three things follow.

1. **Any two-set packing has at least three free motions when twist is free.** Spin every
   sphere of one set one way and every sphere of the other set the opposite way. Each contact
   then has $\omega_i + \omega_j = 0$ and is satisfied. This is a gear train, and it is exact
   for srs, diamond and bcc. srs is two-set because every closed ring in it has even length
   (*standard* for this net; confirmed on every block).
2. **srs sits exactly on the edge.** With twist free, each sphere has 3 spin freedoms and 3
   contacts supplying 2 conditions each, shared between two spheres: 3 conditions per sphere.
   Freedoms and conditions balance exactly. In such balanced networks the number of free
   motions grows with the surface of the block and not with its volume (*standard* for
   balanced frameworks, from memory). The counts 3, 9, 23, 45 do that.
3. **The cell-uniform motion on srs is locked.** Restrict to spin motions that are the same in
   every repeating unit. There are four classes of sphere, 12 unknowns, and six class-to-class
   contacts, which join the four classes like the corners of a tetrahedron. The count is 0 free
   under both rules, the same as four touching spheres. Every free motion of srs differs from
   one cell to the next.

### 3.3 The ways out, each with its cost

| Way out | Cost |
|---|---|
| Grip the twist | srs then locks everywhere, on every block tested. The lock is a property of the whole net, so it marks no particle, and the free-twist structure that the hardware note (S4) connects to charge is given up |
| Change to a packing with touching tetrahedra | The fill becomes 74% or 100%. The 18.5% figure is lost, and in closest packing everything is locked, so again the lock marks no particle |
| Read "four" as the four classes of srs | The lock is then a lock of the cell-uniform motion only (point 3). Motions that vary from cell to cell stay free. Whether that split means anything physically is not known |
| Drop the fill-fraction match | It was never derived |

No way out is chosen here. Point 3 is reported as arithmetic. It is not offered as a mechanism.

### 3.4 Kill tests this suggests (paper)

1. For any proposed particle on srs with free twist: show which of the free motions it removes
   and why the rest are unobservable. If a free motion carries energy or can be excited by a
   passing wave, requirement A2 (no loss) fails.
2. For gripped twist: show what distinguishes the place where a particle is from everywhere
   else, since everything is locked.

## 4. What changes in the other notes on this branch

- **Charter.** T4, T5 and T6.2 are accepted with the qualifier in §1.1. A dated status line is
  added at its top. Its other terms stay proposals.
- **Hardware note.** Its question 3 for Grant (the sign) is answered: slower. A dated line is
  added to its §11. Requirement 4 of §2.3 above is new and is not yet in that note's list.
- **Site map.** Unchanged. The six lines in §1.3 are a separate list from the site map's.

## 5. Still open with Grant

1. Charter: the criterion's wording, T3.4, T7, T8, T9.
2. The contact rule: twist free or gripped (now tied to the choice of cell shape, §2.3).
3. Which of the three readings of expansion (§2.2).
4. GO or no-GO to edit the six lines in §1.3 and the lines in the site map.
5. From the audit note: the structural register, the neutron mass, what $m_e$ now measures,
   $\mathcal{A}_g$, and whether the universality of $\hbar$ is listed as an import.

## 6. Added later the same day: a fourth ruling (17:33 UTC)

**Question put to him (summary).** Does "smallest lock" mean four cells sitting together, or a
pattern spread over many cells?

> **Grant, 2026-12-21:** "2. Pattern, which can only exists on surfaces of voxels"

In the same message he asked a question back on the twist rule, which is item 2 of §5 above:

> **Grant, 2026-12-21:** "The locks seems like it's interdependent on other voxels, what does that imply for 1?"

So item 2 of §5 stays open. The ruling, its reading, what it settles, and the check of the
answers he was given are in
`research/2026-12-21_surface-pattern-ruling-and-twist-question_note.md`. Two results from that
check bear on §3 of this note. Under both contact rules no single contact locks, and a lock is
a property of rings. And the free motions of srs with free twist number $4L^2-6L+5$ on the four
block sizes of §3.2, which grows as the square of the block size, not the cube.
