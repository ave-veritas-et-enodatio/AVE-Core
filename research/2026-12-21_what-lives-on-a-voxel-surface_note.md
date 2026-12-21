# What can live on the surface of a voxel — HYPOTHESIS NOTE

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper analysis, hypothesis level. No driver, no engine run, no KB or manuscript
edit, no claim minted, no status changed. Nothing here is frozen.

**What this is.** One question Grant typed on 2026-12-21 (17:49 UTC), the answer he was given,
and a check of it. He has NOT chosen what lives on the surface. **Nothing in this note is a
ruling.** It follows his ruling of the same day that the electron is a pattern which exists
only on the surfaces of voxels
(`research/2026-12-21_surface-pattern-ruling-and-twist-question_note.md` §1).

**Labels.** *Grant*, *Answer given*, *Checked*, *Added*, *Corpus*, *Standard*, *Measured*,
*Mine*: as in the other notes on this branch.

---

## 0. One screen

1. **"Just phase space?"** The surface of a sphere can be read two ways. As a phase space, it
   is the phase space of exactly one thing: a spin of fixed size. It has one degree of freedom,
   its area must be a whole number of $h$, and the smallest case, area $h$, is spin one-half.
   As a real surface, it is a place where a field can live, and then what the field is decides
   everything (§2).
2. **The standard facts he was given all check out.** One of them needs its conditions stated:
   four special points at the corners of a tetrahedron is the lowest state of a headless field
   only in the simplest case. Experiments on such shells find two, three or four points.
3. **The suggestion, checked.** A surface strain is headless, as suggested. But "four points
   per sphere for free" does not follow for strain. The count of four needs a field of fixed
   strength, and a strain can fade to zero at no cost. For a strain made by pressing on the
   sphere at its contacts, the rule that the indices add to 2 is satisfied for ANY number of
   contacts: it turns into Euler's formula for the polyhedron of contacts (§3.2).
4. **Which option can be charge.** Of the surface options, only one gives a signed whole number
   that can differ from sphere to sphere: an arrow free to point anywhere in space, counted by
   how many times it wraps. The headless option gives the same total, 2, on every sphere, so it
   can supply a valence but not a charge (§2).

---

## 1. "What can you say about the surface of an object/sphere, just phase space?"

**Answer given (summary).** Standard facts: the Gauss–Bonnet and Poincaré–Hopf theorems
(arrows tangent to a sphere have total index 2); the sphere as the phase space of a spin, with
area $4\pi J$, so spin one-half has area $h$; a headless field on a sphere has total index 2,
typically as four half-strength points at the corners of a tetrahedron (Lubensky and Prost
1992, Nelson 2002, experiments on nematic shells); the outward normal is the one-wrap
hedgehog; a phase has forced vortices only when it is twisted by something enclosed, and then
their number equals what is enclosed (Dirac). Suggestion: surface strain is a headless tensor
quantity, so the natural surface variable is of the headless kind, which would give four
tetrahedral points per sphere for free. Could those be the four contact or bond sites? The srs
net has three contacts per site, which is a tension.

### 1.1 The surface as a phase space (*checked: right*)

- *Standard.* A phase space needs pairs: a position-like quantity and its momentum. A sphere
  is two-dimensional, so it is the phase space of ONE degree of freedom. That degree of freedom
  is the direction of an angular momentum of fixed size $J$. The pair is the angle round an
  axis and the component of $J$ along that axis. The total area is $4\pi J$.
- *Standard.* The quantum rule is that this area is a whole number of $h$. Then $J$ is a whole
  number of $\hbar/2$. The smallest case has area exactly $h$ and is spin one-half, with two
  states. So "one $h$ per sphere surface" and "spin one-half" are the same statement.
- *Standard.* Carrying a spin-half state once round the equator of that sphere turns its phase
  by half a turn. This is the same fact as "two full turns to come back" (hardware note B4).
- *Mine.* Two cautions. This reading does not derive $h$: the rule "area is a whole number of
  $h$" is where $h$ comes in. And in this reading a point on the surface is a STATE of the
  sphere's spin, so a "pattern on the surface" is a spread over states, not a shape in space.
- *Standard; already on record.* One sphere's surface cannot hold a (2,3): every closed path on
  a sphere shrinks to a point. A (2,3) needs two angles, which is two degrees of freedom.
- *Corpus.* The corpus's phase space is not a node's surface. It is the phasor space of a pair
  of bonds, and the node itself stores a full orientation:
  - `manuscript/vol_1_foundations/chapters/08_alpha_golden_torus.tex`:28: "The trefoil lives in phase space; the soliton lives in real space."
  - `manuscript/ave-kb/common/translation-tables/translation-phase-space.md`:139: "phasor coordinate space, distinct from real space"
  - `src/ave/topological/k4_quaternion.py`:34: "K4 stores q∈S³ (SU(2) double cover)"

### 1.2 Locking surface phase spaces together (*added; standard mathematics, no claim*)

Grant's earlier phrase was "lock the surface phase space together". Under that exact heading
standard mathematics has one clean result (from memory: Kapovich and Millson 1996; Barbieri
1998). Take $n$ spins, each with a sphere as its phase space, and require their total to be
zero. What is left free, after removing the rotation of the whole, has $2n-6$ dimensions.

| Spins with zero total | Left free |
|---|---|
| 3 | nothing: the three form a rigid triangle |
| 4 | one degree of freedom, with a closed surface of its own as phase space; the four form a tetrahedron whose shape is that freedom |

For four spins of one-half the quantum count is two states. This is a different rule from
rolling contact, so it is not the lock counted elsewhere on this branch. It is recorded because
it is what "four spheres with their surface phase spaces locked" means in the standard
literature: the smallest cluster that is tied together and still has one internal freedom.

---

## 2. The surface as a place where a field lives: the options

*Standard topology, with the last column mine.* "Forced" means present on every sphere whatever
the state. "Free whole number" means a count that can differ from one sphere to the next.

| What lives on the surface | Forced on every sphere | Free whole number per sphere | Could it be charge? |
|---|---|---|---|
| A phase (an angle) | nothing | none, unless something enclosed twists it; then the net vortex count equals what is enclosed | only as a count of something inside |
| An arrow tangent to the surface | special points of total index 2 | none | no: the same on every sphere |
| A headless line tangent to the surface (the principal axis of an in-plane strain is one) | special points of total index 2, half-strength allowed | none | no; it gives a number of special points, a valence |
| An arrow free to point anywhere in space | nothing | the wrapping count, any whole number, with a sign | yes: this is requirement B3 of the hardware note; one wrap is the hedgehog |
| A headless axis free in space | nothing | the wrapping count without a sign | not a signed charge: nothing tells plus from minus |
| A full orientation at each point | nothing | none | no |
| Only the state of each contact | nothing | none per sphere; one per independent ring of the network | only through rings |
| The surface as the spin's own phase space (§1.1) | area a whole number of $h$ | twice the spin | this is spin, not charge |

Three things follow (*mine*).
- A forced number cannot label particles. If every sphere has it, it distinguishes nothing.
- For a signed charge that lives on surfaces, the arrow has to be headed and free to leave the
  tangent plane. That agrees with what the hardware note required of charge from the
  measurement side.
- The headless option and the arrow option are not rivals. One gives every sphere the same
  set of special points. The other gives some spheres a count. A model could need both.

---

## 3. The headless option, checked

### 3.1 What the literature says (*checked: right, with conditions*)

- *Standard.* A headless field tangent to a sphere must have special points whose strengths
  add to 2, and half-strength points are allowed. Four points of strength one-half at the
  corners of a tetrahedron is the lowest state when the two elastic constants are equal and
  the shell is thin and even (Lubensky and Prost 1992 and Nelson 2002, from memory; confirmed
  for the equal-constant case in Shin, Bowick and Xing, arXiv:0712.4012, retrieved today).
- *Retrieved today.* It is not the only state.
  - With unequal constants the four points leave the tetrahedron. Simulations of hard rods on
    a sphere put them on a great circle, and in either extreme limit there is a family of
    equally good arrangements (Shin, Bowick and Xing).
  - Experiments on shells find three arrangements, each adding to 2: four half-strength points
    in a tetrahedron in the thinnest shells; two half-strength points and one full-strength
    point; two full-strength points at opposite ends. Which one appears is set by how uneven
    the shell's thickness is (Lopez-Leon and others, Nature Physics 2011).
  - The three-point state has its points on a great circle, 132°, 132° and 96° apart. It is
    never the lowest state, and it lasts because the barriers between states are large (Koning
    and others, arXiv:1502.03742).
- So a sphere with a headless surface field can show two, three or four special points. Four
  at tetrahedral corners is the simplest case, not a law.

### 3.2 Is a surface strain that kind of field? (*checked: partly*)

- *Standard.* The stretch of a surface within itself is a symmetric tensor. Its principal axis
  is a line without a head. So far the suggestion is right, and the total-index rule applies:
  wherever the surface is sheared, the points of no shear have strengths adding to 2.
- *Mine: the difference that matters.* A liquid-crystal field has a fixed strength. It cannot
  fade away, so its special points are forced and cost energy. A strain has no fixed strength.
  It can be zero over the whole sphere, and where it passes through zero nothing is paid. So
  "four points for free" does not carry over. The points exist only where and while the
  surface is strained.
- *Mine: symmetry bookkeeping, not a computed strain field.* Suppose the strain is made by
  pressing on the sphere at its contacts. Near each contact the pattern is the same all the
  way round, which is a point of strength $+1$. In each gap between contacts, a gap with $k$
  contacts round it and $k$-fold symmetry has strength $1 - k/2$ at its centre. Add them up for
  a polyhedron of contacts with $V$ corners, $E$ edges and $F$ faces:
  $V + \sum_{faces}(1 - k/2) = V + F - E = 2$.
  The rule is Euler's formula. It is satisfied by any number of contacts, so it does not pick
  four.

  | Contacts per sphere | At the contacts | In the gaps | Total |
  |---|---|---|---|
  | 3 in a plane (srs) | $3\times(+1)$ | 2 gaps of three: $2\times(-\tfrac12)$ | 2 |
  | 4, tetrahedral (diamond) | $4\times(+1)$ | 4 gaps of three: $4\times(-\tfrac12)$ | 2 |
  | 8 (bcc) | $8\times(+1)$ | 6 gaps of four: $6\times(-1)$ | 2 |
  | 12 (fcc) | $12\times(+1)$ | 8 gaps of three and 6 of four: $-4-6$ | 2 |

- So there are two different pictures, and they give different numbers. A free headless field
  of fixed strength: four half-strength points in the simplest case. A strain made by the
  contacts: full-strength points at the contacts, as many as there are contacts, and negative
  points in the gaps.

### 3.3 Could the four points be the bond sites? (*checked: a known proposal for four, a tension for three*)

- *Standard (from memory).* For four it is a published idea: coat a small sphere with a
  headless field and use its four special points as bonding sites, to make particles that bond
  like carbon (Nelson 2002). So the suggestion has a precedent for a net with four contacts per
  site, such as diamond.
- *Standard (from memory).* A half-strength point looks like a comet. It has no three-fold
  symmetry. In diamond each bond direction is a three-fold axis of the site. So putting a
  half-strength point on each bond breaks the site's symmetry: the pattern on the sphere is
  that of the seam of a tennis ball, not of a tetrahedron.
- *srs.* Three contacts per site, in one plane, 120° apart, all alike. The headless field's
  three-point state exists (§3.1) and is also in one plane. But its points are unequal, one
  full and two half, at 132°, 132° and 96°, and it is not the lowest state. The tension the
  suggestion flagged stands.
- *Reminder.* On this branch diamond with free twist keeps free motions and has fill 0.34. The
  figure the corpus leans on, 0.185, is srs's (rulings note §3).

---

## 4. For Grant

1. Which reading do you mean by the surface: a real surface carrying a field, or the phase
   space of the voxel's own spin? They are different objects (§1.1, §2).
2. If a field: is it headed or headless, and may it point out of the surface? Only a headed
   arrow free in space gives a signed count that could be charge (§2).
3. If the special points of a headless field are to be bond sites, the net has four contacts
   per site, not srs's three. Is the net itself open to change?

## 5. Sources

*Retrieved today:* Shin, Bowick and Xing, "Topological Defects in Spherical Nematics",
arXiv:0712.4012; Koning, Lopez-Leon, Darmon, Fernandez-Nieves and Vitelli, "Spherical nematics
with a threefold valence", arXiv:1502.03742; Lopez-Leon and others, "Frustrated nematic order
in spherical geometries", Nature Physics 2011 (article page).

*Standard, from memory, not retrieved today:* the Gauss–Bonnet and Poincaré–Hopf theorems and
their form for headless fields; the sphere as the phase space of a spin and its whole-number
rule; the phase picked up by a spin carried round a loop; vortices of a twisted phase and the
enclosed count (Dirac); the wrapping counts of arrows and axes; Lubensky and Prost 1992;
Nelson 2002; the tennis-ball pattern of the four-point state; Kapovich and Millson 1996;
Barbieri 1998; the symmetry of half-strength and negative points.

*Mine:* the bookkeeping of §3.2 (strength $1 - k/2$ at a $k$-fold gap, the lowest strength that
symmetry allows there) and the last column of the table in §2. Arcs of the three-point state:
twice the triangle's angles of 66°, 66° and 48°.

## 6. Added 2026-12-21, 18:10 UTC: Grant's lean, and the view he was given

**Question put to him (§4, question 1).** By "surface", a real surface carrying a field, or the
phase space of the voxel's own spin?

> **Grant, 2026-12-21:** "I think the latter, but what do you think?"

This is recorded as his lean toward the spin-phase-space reading. It is not a ruling: he asked
for a view in the same sentence. The view given follows. It is a suggestion (*mine*).

**For the reading.**
1. It makes "lock the surface phase spaces together" exact. *Standard:* a spinning body with a
   fixed amount of spin has, as its state, the direction of its spin axis. That direction is a
   point on a sphere, and that sphere is the body's phase space (Euler's equations for a
   spinning body, in their reduced form). Locking is then a coupling between those directions.
2. It meets three requirements of the hardware note together. Light as a pure rotation wave
   with no longitudinal partner (A5): a medium of spinning flywheels held in a frame resists
   rotation and nothing else, which is Kelvin's gyrostatic model of the 1880s (his 1884 address
   describes the flywheel-and-link model, retrieved today; the rotation-only property is from
   memory). Spin one-half (B4): the smallest allowed sphere. And $h$ enters at exactly one
   place, the area of the sphere (D1).
3. A pattern across voxels is then a field of headed arrows free in space, which is the one
   option in §2 with a signed whole-number count.

**Against, or to be paid.**
- $h$ is put in, not derived: each voxel's spin is exactly $\hbar/2$. That is a
  characterization and belongs on the audit note's list.
- What the spin is has to be said. A classical flywheel has no reason for its sphere to have a
  whole number of $h$ as area. A true quantum spin makes the hardware quantum at the bottom, so
  quantum mechanics is assumed and not explained. This is the hardware-against-software
  question of the hardware note §6, now in its sharpest form.
- *Paper test.* Spin reverses under time reversal and charge does not. The wrapping count of a
  field of spin directions changes sign when every spin is reversed. So that count has to be
  shown to behave as charge does, or charge has to be something else.

**The nearest published hardware (a pointer, not a proposal).** Spins of one-half on a net of
corner-sharing tetrahedra, with the rule that the four spins on each tetrahedron cancel
("quantum spin ice"; lattice and rule from memory). It has a wave that behaves as light, has
charges sitting on the tetrahedra where the rule is broken, and has a fine-structure constant
that can be computed. The computed value is more than an order of magnitude larger than 1/137
(Pace, Morampudi, Moessner and Laumann, Phys. Rev. Lett. 127, 117205, 2021; arXiv:2009.04499,
abstract retrieved today). It is useful as a map of what the spin reading can and cannot do.
It is not offered as the vacuum. Note two points of contact with this branch: the unit is a
tetrahedron of four, as in the lock counts, and its rule is the zero-total rule of §1.2, not
the rolling rule.

