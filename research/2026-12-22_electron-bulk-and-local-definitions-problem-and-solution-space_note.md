# Bulk and local for the electron: the words, a framework, the quantum rule, the problem space and the solution space

Status: hypothesis note and definitions page. The definitions and sortings are mine and are proposals; none is a ruling of Grant's.
Branch `analysis/voxel-pitch-kill-tests`, written 2026-12-22. New note only; no file on main is edited.
Nothing was computed beyond arithmetic with the constants and with figures already on this branch; nothing was stepped in time and no engine code was used.

Read with: `research/2026-12-22_centre-of-energy-and-virtual-neutral_note.md` (the check this page grew from).

## 0. One screen

- **"Bulk" has been carrying four meanings and "local" two.** This page gives each its own word and a test (§2). The one that matters most: a count such as charge is neither. Its source is local, its value is a total, and it reads the same at any distance.
- **The electron has three sizes, not one**, and they answer different questions: the seat of its charge (below about $10^{-19}$ m, measured), the width of the pattern that carries its energy and half unit (about $\ell_{node}$, if it has one), and the spread of its state (anything, from an atom's width to a beam's). Wave-particle duality is about the third only.
- **Framework proposed (§3): source, field and probe, on four axes.** What kind of quantity (a density, a total, a kept count, a collective property). Where (seat, inside the pattern, outside it; and separately, nearer or farther than the radian length of the frequency in question). How fast (against the electron's own frequency). How strong (small or large signal). Duality is a test the framework must pass, not the framework.
- **Near and far do apply to both local and global, as Grant said**, once the words are fixed: densities are read near, totals can be read far, and the far zone carries totals only (§3.2).
- **The boundary values are in §4.** $\ell_{node}$ is, by identity, the radian length of the electron's own frequency. The corpus's own small-signal limit, applied to a point charge's field, falls at $0.84\,\ell_{node}$.
- **The quantum rule (§6)** is local where it is laid and global in what it does. On this branch it was laid on each contact's angle, with $\hbar$ put in. That choice makes the charge whole by the rule and not by geometry, which is not the corpus's kind of whole number. The corpus's stated position is that the rule emerges from a medium that is not local. This branch's medium is local. That is a fork for Grant.
- **The physical picture of the rule (§6.6):** a contact's state is a wave laid round the circle of its possible angles, and the wave must close on itself, so the push comes in whole steps. But the medium has one wave over all its angles at once, not one per contact. And the empty medium in which light is free is not "every contact in its lowest note". It is the opposite: every ring sum held near zero and jittering by a twentieth of a turn.
- **Biquaternions, reactance, stored energy (§6.7).** The rule on one contact needs only complex numbers. The quaternion relation does appear on this branch, found and not put in, at the two-part waves of the spin step. The corpus examined biquaternions on 2026-06-06 and found them a way of writing what is already there, not a new ingredient. The shape of the wave in the empty medium is set by reactance: the medium's impedance comes to 376.73 Ω, against $\hbar/e^2$ of 4,108 Ω. And the wave is a picture of stored energy only for the empty medium at small signal.
- **Problem space (§7) and solution space (§8)** are written out as tables: what is measured at each length and frequency, what a model has to state for each property, the constraints, and the four regions a model can fall in. Every lock on this branch so far is in region A, which is excluded.
- **Twelve unstated assumptions** in the maths already used on this branch are listed in §9. The largest: every pattern found so far is static, so it has no frequency of its own at all.
- **The corpus has discussed this before** in at least nine places, quoted in §10.
- **What it means for the work (§11).** Every result on the branch stands, as a statement about the medium or about an object one grain wide, at rest or at the grain's frequency, at full strength. None is yet a statement about a wide pattern. Inertia and the muon have to be asked of one. No simulation can span the $10^{15}$ between the grain and the electron; that gap needs a law. No run is approved.

## 1. What Grant asked

Typed, in the project's main discussion, 2026-12-22 15:38Z:

> We need to make sure that we are specifically being intentional with our mathematic descriptions. If there's any implications that they're put on that we haven't considered, such as is it a bulk property or not, and for this we have to clearly define what portion of the electron we're saying is bulk versus what portion is local and what makes it local, what times to what frequency, etc. We need to fully define the problem space and the solution space.

15:41Z:

> What makes the most sense as an initial framework? Wave particle duality? There's near and far field of both local and global right?

15:41Z, two messages, the second correcting one word of the first:

> Let's walk the quantum role

> Rule

15:47Z, on the quantum rule:

> Give me the physical picture of what it implies or means?

15:49Z:

> Is it tied to complex biquarternions? Is the standing wave the resonance/reactance of the voxel? Just a bulk projection of the store energy?

15:51Z:

> What does this imply for our current derivations and simulation plus plans for extending both?

15:52Z, in answer to a list of ways to extend whose first two entries were an exact quantum calculation of one small cluster, such as a single ring of ten, and the use of published results:

> Yes I agree, 1 and 2 first

15:53Z:

> Let's also make sure we are committing as we go

He is also reported to have said aloud that this has been discussed before in AVE and that the language should be precise. I have those two at second hand only.

This page is my answer. He was also given answers at the time (not mine, and unchecked when given); §3.3, §6.5, §6.6, §6.7 and §11 check them.

## 2. The words

Each word is given with the test that decides whether it applies.

| word | meaning | test |
|---|---|---|
| **density** | the amount of a quantity per volume at a place in the medium, taken over a region no smaller than one grain | it has a value at each place |
| **local to within $R$** | a quantity that belongs to a region of radius $R$ | (1) it can be worked out from the medium's variables inside the region alone, and (2) nothing done outside can change it sooner than a wave takes to arrive. Both together are what make it local. Always said with its $R$. |
| **total** | the sum of a density over the whole pattern | it has an amount and a distribution, but no place |
| **width** of a property | the radius that holds half of that property's total | each property has its own width; they need not agree |
| **kept count** | a total that takes only whole values and is the same on every closed surface round its seat | unchanged by any wave passing and by the choice of surface |
| **seat** | the smallest region outside which a count's flux has no source | measured by scattering; below about $10^{-19}$ m for the electron's charge |
| **pattern** | everything that would not be there in the empty medium: the large-signal object | — |
| **surround** | the part of the pattern's field that obeys the medium's small-signal law with the pattern's totals as its only source | it would be the same whatever the inside was made of |
| **medium constant** | a property of the empty medium: $c$, the stiffness, the inertia, the grain | the same everywhere |
| **collective property** | one that exists only for the pattern as a whole: position, velocity, momentum, inertia | defined only for probes slower than the pattern's own time and longer than its width |
| **inside / outside** | nearer or farther than a property's width | — |
| **reactive zone / radiating zone** | nearer or farther than the radian length $c/\omega$ of the frequency in question | at $\omega = 0$ the boundary is at infinity: a static field is reactive at every distance |
| **small signal / large signal** | field strength below or above the medium's knee | the corpus's knee is in §4.2 |
| **lumped / distributed** | whether the object is much narrower than the probe's radian length, or not | depends on the probe, not only on the object |
| **own frequency** | (i) a mechanical vibration of the pattern, or (ii) the rate $E/\hbar$ at which a state's phase turns under the quantum rule | these are different things; the corpus means (i), standard theory means (ii) |
| **spread of the state** | under the quantum rule, the region over which the pattern may be found | set by how it was prepared, not by the pattern |

**"Bulk" has been used four ways.** From here on I use four words: a **total** (summed over the pattern), the **surround** (the medium's small-signal response to it), a **medium constant**, and the corpus's **push-pull freedom** (its "bulk" channel as against shear). **"Local" has been used two ways:** for a density (local in the strict sense of the table) and for a count's seat.

**The electron's three sizes.** The seat of the charge. The width of the pattern, if it has one. The spread of the state. A sentence such as "the electron is wide" is true of the third in every atom, is open for the second, and is excluded for the first.

## 3. The framework

### 3.1 Source, field and probe, on four axes

1. **What kind of quantity:** a density, a total, a kept count, or a collective property (§2).
2. **Where:** the seat; inside the pattern; outside it. And separately: the reactive zone and the radiating zone of each frequency.
3. **How fast:** static; slower than the electron's own frequency; at it; faster; up to the grain's.
4. **How strong:** small signal or large signal.

Every statement about the electron should carry a value on each axis. "The mass is a bulk property" then becomes, for instance: "the rest energy is a total, of width at least $\ell_{node}/2$ if it carries the half unit, defined as one number for probes slower than $2\omega_C$".

**On duality as the starting frame.** I advise against it. Duality is two measured facts: one reading gives one whole electron at one place; and where the readings fall follows a wave of wavelength $h/p$. Both are about the spread of the state. Neither says where the charge sits, how wide the pattern is, or what is total and what is local. And nothing in a classical source-and-field picture gives the first fact: it needs the quantum rule (§6). So duality is best kept as a test the framework must pass.

### 3.2 Near and far, for local and for global

Grant's second question: yes, with the words fixed as in §2.

| | read near (inside, or within $c/\omega$) | read far |
|---|---|---|
| **a density or a field value** (local) | the pattern's structure | only what the totals send out: for a static source, the lowest terms (the charge's $1/r^2$, the moment's $1/r^3$); for a moving source, its radiation |
| **a total or a count** (global) | stored energy, turning, the energy of the pattern itself: sums that the inside dominates | the count on any far surface; the moment from its field; the mass from its pull or from its inertia |

The far zone carries totals only. That is the standard result behind the corpus's rule that only three numbers are measurable from outside (§10).

### 3.3 The answer he was given on the framework

In substance: use the antenna and resonator picture with three axes (where, how strong, how fast); local means defined at a point, such as the count; global means existing only as a sum over the pattern, such as mass, inertia, position and spin; near and far apply to both; below the electron's own frequency the pattern is one lumped element and at shorter wavelengths it is distributed; single-electron interference needs the quantum rule on top.

- **The three axes hold**, and are axes 2 to 4 above. I add the first, because without it "local" and "global" get attached to the wrong things.
- **"Local means the count" does not hold as worded.** A count is a total with a local seat (§2). The density is what is local.
- **"Distributed at shorter wavelengths" does not hold for the charge.** *From memory, not retrieved today:* scattering of light by electrons follows the lumped formula below $\omega_C$ (Thomson, 0.665 barn, by arithmetic from $r_e$) and the point-particle formula above it (Klein and Nishina), and electrons scatter from each other as points up to about 200 GeV. No frequency has shown structure in the charge. What changes above $\omega_C$ is recoil; above $2\omega_C$, pairs; and the strength of the charge begins to rise (§4.1).
- **The antenna picture has three limits here.** A static field has no radiating zone. A stable particle radiates nothing at rest, so every radiation quantity of antenna theory is zero for it. And antenna theory is small-signal, while the pattern is the large signal.
- **The caveat on the quantum rule holds**, and is stronger than stated: the spread of the state is a third size that the antenna picture does not contain.

## 4. Boundary values

By arithmetic from the constants (CODATA).

### 4.1 Lengths, times and frequencies

| length | value | time $L/c$ | $\omega = c/L$ (rad/s) | $\hbar\omega$ | what happens there |
|---|---|---|---|---|---|
| Bohr radius, $\ell_{node}/\alpha$ | $5.29\times10^{-11}$ m | $1.8\times10^{-19}$ s | $5.7\times10^{18}$ | 3.73 keV | spread of the state in an atom; not a size of the electron |
| $\ell_{node} = \hbar/m_ec$ | $3.862\times10^{-13}$ m | $1.288\times10^{-21}$ s | $7.763\times10^{20}$ ($\omega_C$) | 0.511 MeV | radian length of the own frequency (identity); the jitter's size (centre-of-energy note §4.3) |
| $\ell_{node}/2$ | $1.931\times10^{-13}$ m | $6.4\times10^{-22}$ s | $1.553\times10^{21}$ ($2\omega_C$) | 1.022 MeV | pairs can be made: one electron stops being a closed system; least radius of a pattern carrying the half unit |
| $r_e = \alpha\,\ell_{node}$ | $2.818\times10^{-15}$ m | $9.4\times10^{-24}$ s | $1.06\times10^{23}$ | 70 MeV | the length in the lumped scattering of light; half of it is where a point charge's field energy equals $m_ec^2$ |
| $\hbar c/M_Z$ | $2.2\times10^{-18}$ m | $7.2\times10^{-27}$ s | $1.4\times10^{26}$ | 91 GeV | $\alpha^{-1}$ has fallen from 137.036 to 127.955 (retrieved for the scale note) |
| scattering limit | about $10^{-19}$ m | $3\times10^{-28}$ s | $3\times10^{27}$ | 2 TeV | the charge's seat is narrower than this (the corpus's figure; centre-of-energy note §2) |
| grain bound $d$ | $\le 5\times10^{-28}$ m | $1.7\times10^{-36}$ s | $\ge 6\times10^{35}$ | $\ge 3.9\times10^{11}$ GeV | this branch's bound; every lock on the branch lives here |

Between the grain bound and the scattering limit lie eight to nine orders in which nothing is measured.

### 4.2 Field strength

The corpus's regime index is the local voltage across one $\ell_{node}$ over $V_{yield} = \sqrt\alpha\,m_ec^2/e = 43.65$ kV, and its small-signal limit is an index of $\sqrt{2\alpha} = 0.121$ (§10). For the field of a point charge e the index at radius $r$ is $\sqrt\alpha\,(\ell_{node}/r)^2$, by arithmetic. So in the corpus's own terms:

| index | meaning in the corpus | radius for a point charge e |
|---|---|---|
| 0.121 | small-signal limit | $0.841\,\ell_{node} = 3.25\times10^{-13}$ m |
| 0.866 | start of the third regime | $0.314\,\ell_{node} = 1.21\times10^{-13}$ m |
| 1 | yield | $0.292\,\ell_{node} = 1.13\times10^{-13}$ m |
| 11.7 | $V_{snap}$ per $\ell_{node}$, the field $1.32\times10^{18}$ V/m | $0.0854\,\ell_{node} = 3.30\times10^{-14}$ m |

On the medium of this branch the knee is at full scale only, which a unit's field reaches on its own rings, about one grain out. The corpus's large-signal zone and this branch's differ by the same $10^{15}$ as everything else.

Whether a hard probe sees the corpus's large-signal zone is the corpus's own open question (§10, gate-0). Measured scattering shows a point charge's field through that whole zone.

## 5. Each property

"Standard" means measured, or standard theory fitted to measurement. "Branch" means the contact-pattern medium as it stands.

| property | kind | local part (where the density is) | how it is read from outside | range in which it is one number | branch |
|---|---|---|---|---|---|
| **charge, the count** | kept count | seat below about $10^{-19}$ m | same on every surface, any distance, any frequency | all | whole and kept; seat is one sphere; whole only by the quantum rule (§6.3) |
| **charge, its strength $\alpha$** | medium constant, altered by the surround | — | the force at a given distance | constant beyond $\ell_{node}$; rises inside it (§4.1) | one number at all lengths (assumed, §9) |
| **electric field** | density | everywhere outside the seat; static, so reactive at every distance | force on a test charge | small signal outside the knee radius | Coulomb's law beyond a few grains |
| **rest energy** | total | not measured. It is not the seat's field energy (centre-of-energy note §4.4). | inertia; pull of gravity | probes slower than $2\omega_C$ | all of it is surround, half of it within about a grain; no energy of the pattern itself |
| **inertia** | collective | none | response of the whole to a slow push | probes slower than $\omega_C$; equals $E/c^2$ only if the long waves have one speed | not tied to the rest energy |
| **position** | collective | none | where a reading finds it | no finer than about $\ell_{node}$ for the centre of energy; the seat is finer; the state's spread is separate | the seat is a site; under the quantum rule the unit is an amplitude over sites |
| **half unit of turning** | total, if it is a flow of energy; otherwise not a density at all | if a flow: spread at least $\ell_{node}/2$ in radius | the moment's field; exclusion; the sign under a full turn | all measured | found in the field of a charge and pole together, and at one wave vector of the moving charge; in neither as the electron's |
| **magnetic moment** | total | the charge's circulation about the centre | a $1/r^3$ field, static, so reactive at every distance | the leading value at all lengths; the $\alpha/2\pi$ part is made at about $\ell_{node}$ | $ev/2q$ for the two-part waves; none for the locks |
| **exclusion** | a property of two or more together | none | no two in one state | all measured | absent |
| **spread of the state** | the quantum rule's | — | interference | — | put in with the rule |

Two readings of the table. First, only two entries are local in the strict sense: the seat and the field. Everything else is a total, a count, or collective. Second, the totals each have their own width, and nothing measured fixes the width of the rest energy or of the half unit. That is the open part of the problem.

## 6. The quantum rule

### 6.1 What it is and what it is laid on

The rule: a variable and its push cannot both be sharp; their product of spreads is at least $\hbar/2$; for an angle, the push then comes in whole multiples of $\hbar$.

On this branch it was laid on **each contact's angle and that angle's push** (assumption Q of the whole-turns step), and then also on **each sphere's angle** (assumption A of the sphere-angle step). $\hbar$ was put in. Nothing in spheres and contacts gives the rule or the number.

### 6.2 What is local and what is not, under the rule

| | kind |
|---|---|
| the rule itself | local: one angle and one push per contact, and different contacts do not disturb each other |
| $\hbar$ | a medium constant: the same at every contact |
| the count on a sphere | a kept count with a local seat |
| the hop from sphere to sphere | local: two spheres and one contact |
| the empty medium's rest state | not local: every contact jitters (each ring by 0.0457 of a turn), and the state is one state of the whole medium, not a list of states of its parts |
| the spread state and the in-step state of the sphere angles | medium-wide phases, with an edge near $J = U/6$ |
| the moving unit's levels, inertia and two-part waves | collective: defined only for packets many grains wide |
| what a reading gives | one whole unit at one sphere, from an amplitude spread over many: duality, put in with the rule |

So the rule is local where it is laid and global in what it does. That is also what the measured violations of Bell's inequality require of any medium that carries it (§6.4).

### 6.3 What it buys, and one thing it changes

It buys a whole count on each sphere, the product of the two units equal to $h$, the spread state in which light stays free while charge moves, the hop, and both half units of the spin step.

It changes what "whole" means. The count in the cells is whole by geometry alone, because an angle closes on itself; that needs no quantum rule. The count on the spheres is whole only by the rule. The whole-turns step found that with the rule laid on the contact angle, the geometric count cannot be the electron's charge and the rule's count can. The corpus's charge is a geometric whole number (a linking number, §10). So laying the rule on the contact angle moves the charge from the corpus's kind of whole number to the other kind. That implication had not been stated.

### 6.4 What it leaves unexplained

- Why the rule holds and what fixes $\hbar$. On the branch $\hbar$ over the medium's own unit of action is $4\pi\alpha$, which relabels $\alpha$.
- Why one reading gives one whole unit at one place.
- Exclusion. The rule on angles gives units that can share a state.
- The weight of the empty medium. With the rule on every contact the empty medium has a rest energy of order $\hbar c/d$ per grain, $5\times10^{83}$ J/m³ at the grain bound, some 93 orders above the measured dark-energy density (*the latter from memory*). Standard theory has the same difficulty. It belongs to item 9.
- An own frequency in sense (i) of §2. Under the rule a state of energy $E$ has the phase rate $E/\hbar$ with nothing moving. The corpus means a mechanical vibration at $\omega_C$ (§10). This branch has only the phase rate.

### 6.5 The walk he was given

In substance: the rule on angle and push with $\hbar$ put in; whole steps because the angle is periodic; the two counts multiplying to $h$; what it buys; that the medium with sphere angles is a Josephson junction array; that nothing in spheres and contacts explains the rule; and the question whether $\hbar$ is an input of the hardware or must emerge, with Bell tests ruling out a local classical origin.

- The first four hold, with §6.3's addition.
- **The Josephson array holds for the spheres' part.** Retrieved 2026-12-22 (Fazio and van der Zant, §13): such arrays are governed by two energies, the Josephson energy and the charging energy, with a transition between a superconducting and an insulating state. On the branch those are $J$ and $U = \hbar^2/I$, the in-step state and the spread state. The difference is that here the field between the islands is itself part of the medium.
- **The Bell statement holds, and the corpus already says so** (§10): it describes itself as a theory that is not local, and it grants that the local branch is killed. So the question for Grant is narrower than it was put. It is §8.3's fork.

### 6.6 The physical picture

**One contact, taken alone.** Its angle can be anywhere on a circle. The rule says its state is a wave laid round that circle. The wave has to close on itself, so it holds a whole number of wavelengths: none, one, two, and so on, running either way round. That whole number, times $\hbar$, is the push. A state with a sharp number is spread evenly round the circle, so its angle is entirely unknown. A state with a sharp angle is a narrow hump, which is a mix of many numbers. That trade is the rule. It is the same trade as between the pitch of a note and the moment it sounds.

**The tile.** In the plane of angle against push, each state takes a band right round the circle and $\hbar$ high. Its area is $2\pi\hbar = h$. So the tile is $h$, not $\hbar$.

**Many contacts.** There is not one wave per contact. There is one wave over all the angles at once. That is why the rest state of §6.2 is not local.

**The empty medium, where light is free.** The rings make it costly for a ring sum to wander. With the medium's own unit of action at $10.9\,\hbar$ the wave is a narrow hump in every ring sum: each sits near zero and jitters by 0.0457 of a turn (whole-turns result, H4). The pushes are unsharp to match. Light is a ripple of those humps. Along one direction the wave is exactly even: re-zeroing a sphere changes nothing (assumption M2). That evenness is the statement that the empty medium holds no charge.

**A charge.** One wrap of the whole wave along one sphere's re-zeroing direction: go once round that circle and the wave has turned once. With an angle on each sphere (assumption A), it is one wavelength round that sphere's own circle of angle. A wrap cannot be smoothed away, which is why the count is kept. It moves when the wrap is handed to the next sphere, and the contact between them takes one step of push. That step is the line of flux.

**What the picture does not say.** What the wave is. Why one reading gives one result. Why two electrons cannot share a state.

**The picture he was given**, in substance: a contact's state is a standing wave on the circle of its possible angles; whole charge because a wave on a closed ring must fit whole wavelengths; angle against push is pitch against timing; the empty vacuum is every contact in its lowest note with the wave spread evenly; a charge is one extra wrap on a sphere's ring, moving when the wrap passes on; $\hbar$ is the tile size of the angle-and-push plane, linked to Grant's lean that a voxel's surface is a phase space; and the picture does not say what the wave is made of.

- **Holds:** the wave on the circle, the whole wavelengths, the trade, the wrap that moves, and the last point.
- **"Standing" is loose.** A state of sharp push runs round the circle one way. A standing wave is two of them, one each way.
- **One wave per contact does not hold** in the medium. See "Many contacts".
- **"Every contact in its lowest note" does not hold for the vacuum with free light.** That state has every push sharp at zero and every angle fully spread. It is the other side of the change-over: no free light, and the lightest thing in it is one step of push round a ring of ten. It is the state the whole-turns step found when the count in the cells was tried as the charge (H3 there). The vacuum that passes is the opposite one, above.
- **"A sphere's ring"** should be a sphere's circle of angle. On this branch a ring is ten spheres in space.
- **The tile is $h$.** And the link to a voxel's surface needs care. The angle-and-push plane of a contact is a band without end: it gives whole numbers without limit. A phase space shaped like a sphere's surface is a different thing. *From memory, standard, not retrieved today:* its area must be a whole number $N$ of $h$, and it then holds exactly $N+1$ states; the smallest, $N=1$, holds two, which is spin one-half. The spin step's first place is a case of this with $N=1$: a charge held round one unit of pole has a lowest level of two states, then four, then six. So Grant's lean, that a voxel's surface is a phase space, has a definite meaning and leads to the half unit. It is not what assumption Q lays the rule on. It is the third place that the spin step named and did not test.

One further choice inside assumption Q, not stated before: the wave was taken to close on itself exactly. A fixed turn of phase on closing would shift every count by the same fraction. It was taken as zero.

### 6.7 Three further questions

**Is it tied to complex biquaternions?** Three parts.

- The rule on one contact needs only complex numbers: a wave round a circle. No quaternion is in it.
- *From memory, standard:* quaternions are the arithmetic of turning in three dimensions, and the two states of a half unit are turned by them. With complex coefficients they become biquaternions, which are the same thing as two-by-two tables of complex numbers, and which also hold the changes of speed of relativity. Maxwell's field can be written as one such object, the electric field as its real part and the magnetic as its imaginary part.
- On this branch the quaternion relation was found, not put in. At the zone corner the net's half-turns about $x$ and about $y$ give opposite signs in the two orders (spin result, W3). That is the rule $ij = -ji$ of two quaternion units. The law of the two-part waves there, $v\,\mathbf q\cdot\boldsymbol\sigma$, is written in the three units of the same algebra. So the tie is to the two-part waves, and through them to the half unit. It is not to the rule on a contact.

The corpus examined this on 2026-06-06 (§10): quaternion structure is forced on any medium that composes turns in three dimensions without loss, and the biquaternion is a way of writing facts already held, "NOT the substrate's newly-discovered number system". I find the same here.

On which part is electric: in terms of the contact's angle, its rate is the electric part and the strain of its rings the magnetic part. In terms of the whole number, which the scale note read as Axiom 2's slip, it is the other way about, as that dictionary has it. Both are right. The variable has to be named each time.

The answer he was given holds, with the corpus's verdict and the W3 finding added.

**Is the standing wave the resonance or reactance of the voxel?** It is not a resonance in space. The wave of the rule is laid over the possible values of the angles (§6.6). But its shape in the empty medium is set by reactance, in this exact sense. Each wave of the medium, one for each wavelength and polarisation, is one resonator: its spring is the rings' stiffness and its inertia is the contacts'. With the scale note's reading those are an inductance $(\hbar/e)^2/\kappa$ and a capacitance $\rho\,(e/\hbar)^2$, and their impedance is

$$\sqrt{L/C} = \frac{\hbar}{e^2}\cdot\frac{\hbar}{\sqrt{\kappa\rho}} = \frac{\hbar}{e^2}\cdot 4\pi\alpha = \frac{1}{\varepsilon_0 c} = 376.73\ \Omega .$$

The width of the hump of §6.6 is that impedance over $\hbar/e^2 = 4{,}108$ Ω, which is 0.0917, and from it the jitter of 0.0457 of a turn. So the reactance sets the shape and $\hbar$ sets the scale, as he was told. Two corrections to the answer he was given. The resonators are the medium's waves, not its contacts: a contact alone has no spring. And their frequencies run from zero to about $c/d$; none is at the electron's own frequency (§9, line 1).

**Is it just a bulk projection of the stored energy?** For the empty medium at small signal, yes, in a limited sense. Its rest state reads the same as a classical random jitter that carries half a quantum, $\hbar\omega/2$, of stored energy in each of the medium's waves (*from memory, standard*). In the words of §2 that jitter is a density in the surround. Two cautions: the half quantum is still put in, and added over all the waves it is the weight of §6.4. Beyond that, no. Stored energy can be any amount, so it gives no whole steps. It gives no single whole reading. And it cannot give the measured strength of correlation between distant readings. The wave of the rule is not a density in space at all, so none of the words of §2 fits it: it is a statement about the configuration of the whole medium. The answer he was given holds, with the first caution added.

## 7. The problem space

What is measured, with the range it is measured in. A model has to give all of it. *Values not marked are from earlier notes on this branch or from memory, not retrieved today.*

| range | probe | what is seen |
|---|---|---|
| beyond $\ell_{node}$; slower than $\omega_C$ | static fields, atoms, slow scattering | charge whole and kept; Coulomb's law at $\alpha = 1/137.036$; rest energy 0.510999 MeV, acting as inertia $E/c^2$; top speed equal to light's to 5 parts in $10^{15}$; half unit; $g/2 = 1.001\,159\,652\,180\,59(13)$; exclusion (breaches below $4.2\times10^{-29}$); no electric dipole; light scattered as by one lumped charge with inertia; readings one at a time, falling as a wave of length $h/p$ |
| $\ell_{node}$ down to $r_e$; $\omega_C$ and above | hard light, fine structure of atoms | recoil as a point; the charge seen from the atom's side as smeared over about $\ell_{node}$; pairs above 1.022 MeV; $\alpha$ begins to rise |
| $r_e$ down to about $10^{-19}$ m | electrons on electrons up to about 200 GeV | the charge is a point; $\alpha^{-1} = 127.955$ at 91 GeV; the two hands of the electron respond differently to the weak force |
| $10^{-19}$ m down to the grain | none direct | only that light's speed does not depend on its energy, which bounds the grain |
| any | — | a heavier copy at 206.768 times the weight, same charge and half unit, that does not turn into an electron and light; no lighter charged thing; nothing radiated at rest |

The program's ten items are this table taken in order of dependence. Its success criterion is the 206.768.

## 8. The solution space

### 8.1 What a model has to state

1. The medium: its variables, where each lives, its law, its constants.
2. What a reading gives: classical values, or the quantum rule, and if the rule, what it is laid on.
3. For each row of §5: the carrier, the kind, the width, and the range.
4. What ties the rows: the seat to the wide part, the rest energy to the inertia, the half unit to the moment.

### 8.2 Constraints

| | constraint | from |
|---|---|---|
| C1 | the charge's seat is narrower than about $10^{-19}$ m, with Coulomb's law outside it | scattering |
| C2 | the rest energy is not the seat's field energy | a point charge's field beyond $10^{-18}$ m alone weighs 1,409 electrons |
| C3 | if the half unit is a flow of energy no faster than light, the pattern is at least $\ell_{node}$ across | the least-width result |
| C4 | matter's top speed is light's | measured to 5 parts in $10^{15}$ |
| C5 | the strength of the charge rises inside $\ell_{node}$ by the measured amount | $\alpha$ at 91 GeV |
| C6 | below $\omega_C$ the whole answers as one lumped charge with one inertia | slow scattering of light |
| C7 | exclusion | measured |
| C8 | nothing is radiated at rest, and there is no lighter charged state to fall to | stability |
| C9 | if the medium is classical it is not local; if it is local it carries the quantum rule | Bell tests |

### 8.3 The regions, and two forks

| region | what it is | status |
|---|---|---|
| A | one object of one size: seat, energy and half unit all at the grain | excluded by C2 (it weighs $4.9\times10^{12}$ electrons at the grain bound) and by C3. **Every lock found on this branch is here.** |
| B | the charge spread over a wide body | excluded by C1 |
| C | a sharp seat with a wide part that carries the energy and the half unit as a flow | allowed by C1 to C3. Needs a second length, the tie between seat and wide part, nearly all of the seat's field energy absent, and a wide part that hard probes do not see. This is the corpus's picture, with the tie underived. |
| D | a sharp seat whose half unit is not a flow; the wide part is the surround's own answer to the seat | allowed. Standard theory is here. Needs exclusion and two-part waves as the charge's lowest states. The first option of the choice now with Grant tests this on the branch's medium. |

C and D differ in one thing, the fork of C3: whether the half unit is carried by moving energy.

The second fork is C9. The corpus says the rule emerges from a medium that is not local. This branch's medium is local and has the rule put in. Either the branch keeps the rule as an input, which departs from the corpus's stated position, or the branch's medium needs the ingredient that makes the corpus's medium not local, which it does not have.

## 9. Unstated bulk or local assumptions in the maths already used here

| | where | the assumption | what kind it is |
|---|---|---|---|
| 1 | every pattern found (locks, units) | the pattern is static | it therefore has no frequency of its own in sense (i); the only frequency in the medium is the grain's. No $\omega_C$ appears anywhere on the branch. |
| 2 | lock and its mass | the rest energy is the whole static field energy and nothing else | "the mass is surround", taken without saying so |
| 3 | lock; whole turns | the small-signal law holds right up to the seat (the ring energy is taken as exactly quadratic up to half a turn) | a medium constant used at full scale |
| 4 | whole turns; scale note | $\alpha$ is one number at every length | measured to rise inside $\ell_{node}$; the grain-scale value is not 1/137 |
| 5 | derivation 1; the changed medium | the centres are held | removes the push-pull freedom, where the corpus puts the rest mass |
| 6 | waves of the medium | an unbounded, perfect, cold net at rest | the net's rest frame is a preferred frame; one speed for all holds for long waves only |
| 7 | whole turns | the quantum rule on every contact, with the same $\hbar$ at the grain as at long range | local rule, medium constant (§6) |
| 8 | sphere angle | the spread state and the in-step state are properties of the whole medium; the hop is worked for one unit in an otherwise empty medium | a medium-wide phase and a local hop, mixed |
| 9 | sphere angle; spin | inertia and moment are read from levels and packets | collective: valid only for packets many grains wide and for slow, weak fields |
| 10 | spin, first place | the pole is held fixed while the charge moves in its field; blocks of finite size stand for the unbounded medium | a local calculation extended |
| 11 | spin, second place | "half unit" is read off the net's symmetry at one wave vector | a property of the wave, not of a seat; nothing turns in space |
| 12 | scale note | Axiom 2's dictionary is used on a pattern one grain wide | it was ratified for long waves only (§10) |

## 10. Where the corpus has discussed this before

At main `73e324b5ab`. Quotes checked against their lines.

- `manuscript/ave-kb/common/boundary-observables-m-q-j.md`:37: "Only $\mathcal{M}, \mathcal{Q}, \mathcal{J}$ are externally measurable."
- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/substrate-perspective-electron.md`:108: "medium's yield-ENVELOPE" / "near-field"
- same file:111: "They do NOT store the electron's identity"
- same file:112: "topological boundary data"
- `manuscript/ave-kb/common/electron-plumbing-primer.md`:82: "the conserved far-field quantity the electron projects/broadcasts"
- `manuscript/ave-kb/common/vocabulary-register.md`:652: "a far-field radiated shear-stress phenomenon vs a near-field reactive self-energy rate"
- same file:441: "co-equality of the mechanical and electrical descriptions BELOW the band edge"
- `manuscript/ave-kb/vol1/operators-and-regimes/ch7-regime-map/four-regimes.md`:26: "Linear | $r < \sqrt{2\alpha}$" / "Small-Signal"
- `manuscript/ave-kb/vol1/operators-and-regimes/ch7-regime-map/domain-catalog.md`:22: "$V_{yield} = \sqrt{\alpha} \cdot V_{snap}"
- same file:39: "corresponds to $r = E_S/E_{yield} = V_{snap}/V_{yield} = 1/\sqrt{\alpha} \approx 11.7$"
- `manuscript/ave-kb/common/temporal-saturation-regime-classifier.md`:15: "classifies WHERE in saturation space the system instantaneously sits"
- same file:19: "how a system EVOLVES through saturation space over its observation window"
- `manuscript/ave-kb/common/the-abandoned-interior.md`:180: "the beat between the soliton's internal oscillation and its translation"
- `manuscript/ave-kb/common/physics-lineage-map.md`:114: "AVE self-classifies as a nonlocal deterministic hidden-variable theory"
- same file:115: "kill the LOCAL branch permanently"
- `src/ave/core/constants.py`:114: "HBAR: float = 1.054571817e-34"
- `research/2026-06-06_biquaternion-node-algebra-result.md`:13: "the biquaternion is a CONSISTENCY-CLASS re-expression, NOT the substrate's newly-discovered number system"
- `manuscript/ave-kb/common/historical-precedents.md`:24: "quaternionic structure forced, not chosen"
- same file:51: "confined on the null cone"
- `manuscript/ave-kb/common/physics-lineage-map.md`:262: "biquaternion used where it earns its keep"

In plain words, the corpus already holds: that only three totals are measurable from outside; that the region of about $\ell_{node}$ round the electron is where the medium gives way, and is not where the electron's identity is stored; that its charge and winding numbers are whole numbers given at a boundary; that charge is what the electron sends to the far field; that near-field and far-field effects must be kept apart (it split one of its own terms on that line); that Axiom 2's dictionary holds for long waves only; a small-signal limit and a yield, by field strength; a separate sorting by how a system moves through those in time; the matter wave as a beat against an internal vibration; that it is a theory that is not local; $\hbar$ as a given number; and biquaternions as a way of writing what is already held, with the electron pictured on that algebra's null cone as a framing.

The centre-of-energy note §2 adds the 2026-07-03 work: the wide body is not seen by a hard probe, and how the whole-number charge makes its outside field is not derived.

What I did not find in the corpus: the three sizes kept apart by name; a width stated for each total; or the question of what the quantum rule is laid on.

## 11. What this implies for the derivations, the simulations and the plan

### 11.1 A tag for each result on the branch

| result | what it is about | size | how fast | how strong | rule |
|---|---|---|---|---|---|
| derivation 1 and its follow-up (waves of the gear medium) | medium constants | long waves | below the band top | small | classical |
| derivation 2 (the bend) | the medium's knee | long waves | slow | large | classical |
| derivation 3 (far field of a winding) | a count's field in the surround | outside | static | small | classical |
| derivation 4, paper and the one run (ring vibrations, turning sphere) | a pattern | one grain | at and above the grain's frequency | large | classical |
| contact-pattern medium (two waves, count in the cells) | medium constants; a kept count | waves of any length; seat one cell | waves below the band top; count static | small | classical |
| lock and its mass | a kept count and a total | seat one cell; energy within a few grains | static | full strength at the seat | classical |
| whole turns and h | kept counts; the medium's rest state | seat one sphere; rest state medium-wide | static | small for the rest state | quantum, put in |
| one angle on each sphere | medium-wide phases; a local hop; collective levels | packets many grains wide | slow against the hop | small, with the bend at full scale | quantum, put in |
| spin, first place | a total (the half unit in the joint field) | blocks of a few grains | pole held still | — | quantum, put in |
| spin, second place | a collective property of a wave | packets many grains wide, near one wave vector | slow | small | quantum, put in |
| scale note | a dictionary | long waves only | below the band edge | small | either |

Read down the columns. Every pattern is one grain wide. Every pattern is static, or moves at the grain's frequency. Every pattern is at full strength. None is $\ell_{node}$ wide and none has the electron's frequency.

### 11.2 For the derivations

- The results stand. They are statements about the medium, or about objects in region A of §8.3. None is a statement about a wide pattern.
- Item 5 (inertia and contraction) and item 8 (the muon) are questions about collective properties and about a second state of a pattern with a width. A lock one grain wide cannot answer them. They wait for regions C or D.
- I propose that every frozen note from here on carries the four tags of §3.1 in its claim line, and says which of the three sizes it is about.
- Order. The two forks of §8.3 decide the route. If the half unit is not a flow (region D): the sign that gives exclusion, then two-part waves as lowest states, then the mass. If it is a flow (region C): what law gives the ratio of $10^{15}$, then a wide pattern, then inertia, then the muon. The first option of the choice now with Grant is the first step of the D route, and I still recommend it.

### 11.3 For the simulations

- What exists. On this branch: static sums and small matrices, which are paper work, and one classical run stepped in time (derivation 4), whose approval is used up. Elsewhere in the project: classical toys stepped in time.
- **The answer he was given says the classical runs are valid only for the bulk at small signal. That is not right.** A classical run is valid for whatever the classical medium does, at any strength; derivation 4's run was of a full-strength object one grain wide. What a classical run cannot show is anything the quantum rule gives: whole counts on spheres, the hop, the levels, either half unit.
- **The corpus's engine, read under Grant's ruling on $\ell_{node}$**, has a grid whose cell is the electron's own length. It is then already a coarse model at the electron's scale, classical, and it does not make a Coulomb field from its whole-number charge (centre-of-energy note §2). This branch works at the grain, with the rule put in. Neither reaches the other.
- **No simulation can span the two.** One $\ell_{node}$ cubed holds at least $4.6\times10^{44}$ grains. The gap needs a law on paper, not a larger run.
- Ways to extend, none approved, each needing Grant's word before anything is run:
  1. exact levels of one small cluster of spheres and contacts under the rule. It answers local questions only (the hop, the sign that gives exclusion). The smallest cases are matrices small enough to count as paper work; larger ones are runs.
  2. published results for media of this kind (lattice electrodynamics with charges), as already used for the change-over. No run.
  3. *from memory, standard:* the usual tool for such a medium's rest state and for the weights of its units is a run by statistical sampling. It becomes very hard once exclusion is in.
  4. a coarse model at the electron's scale once a second length is fixed. That is the engine's ground, and the engine is held.
- The half-spacing rerun stays held.

**Grant's word on the first two (15:52Z, §1).** I take it as his approval of ways 1 and 2 above, which are the two he was shown: the levels of one small cluster, and published results. They come after this page, one at a time, each with its frozen note first. It does not cover a run stepped in time, the engine, edits to existing files or a pull request.

## 12. Asked of Grant

1. Do the words of §2 say what you mean, and in particular the four words that replace "bulk"?
2. The fork of C3: is the electron's half unit carried by moving energy (region C, the corpus's picture) or not (region D)? The branch can test D on paper next; C needs a second length first.
3. The fork of C9: on this branch, is the quantum rule an input of the hardware, or must it come out, as the corpus holds? If it must come out, this branch's medium lacks what that needs.
4. §6.3: with the rule on the contact angle, the charge is whole by the rule and not by geometry. Is that acceptable, or is it a reason to lay the rule elsewhere?

5. Should every frozen note from here on carry the four tags of §3.1 (§11.2)?

The next-step choice already with him is unaffected by this page. No run is approved by anything here.

## 13. Checks and sources

- The twenty corpus quotes of §10 against their lines.
- The arithmetic of §4 and §6.4 redone with CODATA constants. The Thomson figure is $(8\pi/3)r_e^2$.
- Retrieved 2026-12-22, read in part through a summarising tool: R. Fazio and H. van der Zant, "Quantum phase transitions and vortex dynamics in superconducting networks", arXiv:cond-mat/0011152 (the two energies and the two states). The sources of the centre-of-energy note §8. For the scale note earlier today: $\alpha^{-1}(M_Z) = 127.955 \pm 0.010$. For the spin step: the exclusion limit.
- From memory, not retrieved today: the standard facts on quaternions and on the rest state as a jitter (§6.7); sampling runs (§11.3); the count of states of a sphere-shaped phase space (§6.6), checked here only for one unit against the spin step's own levels; the scattering of light by electrons below and above $\omega_C$; the 200 GeV reach of electron scattering; the loophole-free Bell tests of 2015; the dark-energy density; the $Z$ mass used in §4.1.
- This page proposes words and sortings. It derives no new result.

## 14. Dated addition, 2026-12-22 (17:31Z): free and captured

**Grant's words.** *Grant* (typed, 17:31Z): "Transverse means free, not capture right". At
17:30Z, of the impedance of free space: "Which by definition is only seen by transverse em
waves?" Questions, not rulings.

**The answer he was given**, in short: free implies transverse at 377 Ω; captured shows as
lengthwise or reactive; a still magnet's field is transverse and not free. It proposed as a
working definition: the free part is what is transverse at 377 Ω, the captured part is
everything else.

**My check (mine).** The direction is right and the caveat is right. The definition needs
one more condition to be safe, and with it the 377 Ω becomes a consequence and not the test.

*Standard.* Any electric field splits into a lengthwise part (it has sources, no curl) and
a transverse part (no sources). The lengthwise part is fixed at once by where the charges
are: it is never free. The transverse part holds the field's own freedoms, but only some of
it is free:

| field | transverse? | at its own frequency ($\omega = ck$)? | $E/H$ | free or captured |
|---|---|---|---|---|
| a free wave | yes | yes | 377 Ω, in phase | free |
| the still field of a charge | no | no | no $H$ at all | captured |
| a still magnet's field | yes | no | no $E$ at all | captured |
| the field moving with a charge at speed $v$ | part of it | no | $377\ \Omega\times c/v$ or more | captured |
| the near field of a vibrating charge | part of it | no | far from 377 Ω, a quarter turn out of phase | captured |
| a wave in a guide or a cavity | yes | no (it has a cut-off) | above or below 377 Ω | held by the walls |
| a wave in an in-step region | yes, with a third lengthwise one | no (it has a rest frequency) | above 377 Ω, or reactive below the rest frequency | captured by the medium |

So free implies transverse, and transverse does not imply free.

**Proposed wording (mine, to add to §2's words):**

- **Free:** a transverse wave vibrating at its own natural frequency, $c$ times its wave
  number. It then carries energy away for good, falls off as one over distance, and reads
  377 Ω.
- **Captured:** everything else. That is the still field, which is lengthwise and set at
  once by the count, and also every transverse wave that a charge drives off its natural
  frequency, which stays with the charge.

Taken wave by wave this is exact on the medium of this branch: a free wave is one of the
medium's two waves at its own frequency.

**A number for the captured transverse part.** The back-reaction result of the same day
measures it. A unit at rest drives no wave at all. A moving unit drives transverse waves off
their natural frequencies; they return to it, and they add an inertia of 1.3 to 1.4 $\alpha$
in the grain's units. In circuit terms that is the magnetic energy of the moving charge.
It is transverse and it is captured.

**Where this sits in §3.** Free and captured is the split of the SURROUND by how fast: the
captured part follows the source, the free part has left it. It is not the split by where.
Near a source both are present; far from it the free part wins only because it falls off
more slowly.

From memory, not retrieved today: the field ratios in the table (a moving charge, the near
field of a short vibrating dipole, guides, a medium with a rest frequency).

**Added 2026-12-23, names for a nonlinear store.** This page did not define the word
saturation, and the notes of this branch have used it in four senses, two of them opposite.
The senses, a table of every nonlinear element, and a proposed naming rule (a store that
fills, a store that gives way, a bend that levels off, and the corpus's kernel named as
such) are in §9 of
`research/2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md`. The rule
is proposed and not ruled.
