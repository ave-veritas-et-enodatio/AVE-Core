# An electrical-engineering review of the contact-pattern medium: what it is in circuit terms, which tools apply, where the mapping stops, and what locking does

Status: hypothesis note. Everything in it is my reading and my arithmetic, not a ruling of Grant's.
Branch `analysis/voxel-pitch-kill-tests`, written 2026-12-22. New note only; no file on main is edited.
Nothing was computed beyond arithmetic on figures already on this branch and on the constants, and one static geometric sum (the area of a ten-ring). Nothing was stepped in time and no engine code was used.

Read with: `research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md` (the spread state and the in-step state),
`research/2026-12-22_topo-kinematic-isomorphism-and-scale_note.md` (the corpus's own electrical dictionary, laid on this medium) and
`research/2026-12-22_electron-bulk-and-local-definitions-problem-and-solution-space_note.md` (the words, the three sizes, the two forks).

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this branch.

## 0. One screen

- **The medium is a circuit, exactly.** With no angle on the spheres it is a network of free space: a capacitor of $\sqrt{32}\,\varepsilon_0 d$ on every contact and an inductor of $\sqrt{32}\,\mu_0 d$ threaded by every ten-ring, whose area is $\sqrt{32}\,d^2$. Its impedance is 376.73 Ω and its speed is $c$. Neither $e$ nor $\hbar$ appears in these values (§2.1).
- **With an angle on each sphere it is a Josephson array with loop inductance.** $J$ is the Josephson energy of a contact, $U$ is the charging energy of a sphere, and the minimal coupling of the spheres' angles to the contact angles is the London relation. The corpus's own fluxoid reading of the electron was closed for want of exactly that relation; here it is present, as an assumption (§2.2, §6).
- **The fine-structure constant is an impedance ratio and nothing more.** $Z_0/(\hbar/e^2) = 4\pi\alpha = 0.0917$. The medium is a low-impedance circuit: phase is sharp and charge on a contact is fuzzy. The reading this branch excluded ($\pi/\alpha = 430.5$) is its exact electrical dual (§2.3).
- **Locking is a phase transition of the whole medium, and it is the Meissner state.** In it light has a rest frequency, flux is pushed out, and a charge's far field is cut off as well. Light is free in our vacuum, so the vacuum is on the unlocked side. With one $J$ and one $U$ everywhere, a single ring cannot be locked while the bulk is not; that would need something to raise $J/U$ on that ring, and nothing on the branch does (§4).
- **If a ring of ten were locked,** it would hold a current that does not decay, in whole numbers of windings (one or two at most), and that current is a magnetic moment. It would not trap a whole unit of flux: the winding is whole, the flux through one ring is about $J/(10\kappa)$ of a unit. Its moment is smaller than the electron's by the ratio of the grain to $\ell_{node}$, at least $10^{15}$ (§4.3).
- **The tools all apply and all return standard electrodynamics,** because the medium was chosen to be electrodynamics. None of them can supply $e$, $\hbar$, $\alpha$, exclusion or the large ratio (§3, §5).
- **One thing the review adds.** In a medium of this kind a length far above the grain appears in one place only: close to the locking edge, if that edge is a continuous one, where the cost of a unit falls toward zero. That closeness would have to be one part in about $10^{30}$, unexplained. It is a standard result, from memory, and belongs to the survey of published results that comes next (§4.6).
- **The answer Grant was given at the time** holds in most of its parts; five corrections are in §4.7.

## 1. What was asked

*Grant* (2026-12-22, 16:11Z):

> What actually happens when the waves on each sphere in the ring get braced/locked? Do you think a phase transition or something similar to the meissner effect happens? Projecting fields out of the spheres?

*Grant* (2026-12-22, 16:13Z):

> Let's do what we can on paper, but give it an EE review first. How would this map to electrodynamics as we know it, and what tools could be applied here

Read as: an instruction to write this review before any paper work on the locked ring, and approval for that paper work. It is not read as covering a run stepped in time, the engine, edits to existing files or a pull request.

The answer he was given at the time, in substance. Locking the spheres' angles in step is the superconducting state, with a threshold near $J = U/6$. The penetration depth $d\sqrt{32\kappa/J}$ is a second length. A locked ring would trap flux in whole units with a lossless current. A locked island would hold a whole charge shared across it, with field energy as one over its size. Reaching the electron's width needs $J/\kappa$ of about $10^{-29}$; scattering still needs a point-like charge; whether a ring locks alone inside an unlocked bulk is not worked out. The mapping offered: the bulk as a three-dimensional LC network; a Josephson array; the locked ring as a superconducting loop; the locked island as a single-charge box; the $-1$ reflection as a short-circuit wall and a cavity with a Q; the two counts as charge and flux. Tools named: lumped models, transmission lines and S-parameters, London and Ginzburg–Landau, circuit quantisation and Coulomb blockade, antenna theory, Poynting's theorem.

## 2. The mapping, element by element

The medium, as it stands on this branch: one angle $a$ on every contact of the srs net; no sphere has a preferred zero (M2); the ring energy $\tfrac{\kappa}{2}(\text{ring sum} - 2\pi m)^2$ on every ten-ring (P); inertia $\rho$ on every contact angle; the standard quantum rule on the contact angle (Q, with $\hbar$ put in); and one angle on each sphere with inertia $I$ and a contact cost $J(1-\cos b)$ (A). With the sphere count as the electron's charge, $\hbar/\sqrt{\kappa\rho} = 4\pi\alpha$. In units of $\hbar c/d$: $\kappa = 1.9277$, $\hbar^2/\rho = 0.016211$, $U = \hbar^2/I$. Where a size is needed the grain is taken at its upper bound, $d = 5\times10^{-28}$ m, so that $\hbar c/d = 3.95\times10^{20}$ eV.

The dictionary used is the one the scale note found to hold on this medium (the whole number on a contact is the charge, the angle is its partner). That reading is mine and is Grant's to rule on.

### 2.1 With no angle on the spheres: a network of free space

| In the medium | In circuit terms | Value | Exact? |
|---|---|---|---|
| rate of a contact angle, $\dot a$ | voltage across the contact, $V = (\hbar/e)\,\dot a$ | | exact |
| whole number on a contact (its push over $\hbar$) | charge on the contact's capacitor, in units of $e$ | one unit: $6.4\times10^{18}$ V, $3.2\times10^{18}$ eV | exact |
| inertia $\rho$ of a contact angle | capacitance $C = \rho\,e^2/\hbar^2 = \sqrt{32}\,\varepsilon_0 d$ | $2.50\times10^{-38}$ F | exact |
| ring sum | magnetic flux through the ring, $(\hbar/e)\times$ ring sum | unit of flux $h/e = 4.136\times10^{-15}$ Wb | exact |
| ring stiffness $\kappa$ | inductance threaded by a ring, $L = \hbar^2/(e^2\kappa) = \sqrt{32}\,\mu_0 d$ | $3.55\times10^{-33}$ H | exact |
| area of a ten-ring | $\sqrt{32}\,d^2 = 5.657\,d^2$ (all six rings of the repeating unit) | | exact |
| $\sqrt{L/C}$ | impedance of free space | 376.73 Ω | exact |
| $1/\sqrt{LC}$ | $c/(\sqrt{32}\,d)$ | $1.06\times10^{35}$ rad/s | exact |
| no sphere has a preferred zero (M2) | the network floats: only voltage differences count; Kirchhoff's current law at each sphere | | exact |
| count on a sphere | charge on a node: the sum of the charges on its three contacts | $e$ | exact |
| count in a cell | magnetic charge inside a closed surface of three rings | $h/e$, that is $68.5\,e$ | exact |
| voltage round a ring $= -$ rate of flux through it | Faraday's law | | identity |

Three remarks.

- The capacitor is that of two plates of the ring's area a distance $d$ apart, and the inductor is that of one turn of the ring's area and length $d$. The medium is free space cut into pieces of size $d$.
- $e$ and $\hbar$ cancel out of $C$ and $L$. The network is classical. It is the network Kron drew for Maxwell's equations, and the grid that time-domain field solvers use, on the srs net: charge on nodes, electric field on edges, magnetic flux on faces, magnetic charge in volumes. The corpus says the same of its own lattice (§6).
- Every element scales with $d$. At the grain bound one unit of charge on one contact is at $6.4\times10^{18}$ V. The corpus's largest voltage for the electron is 511 kV. That gap of $10^{13}$ is the scale problem of the earlier notes in volts.

### 2.2 With an angle on each sphere: a Josephson array with loop inductance

| In the medium | In circuit terms | Value | Exact? |
|---|---|---|---|
| a sphere with its angle | an island with a phase | | exact |
| contact cost $J(1-\cos b)$ | Josephson element across the contact, in parallel with its capacitor | critical current $eJ/\hbar$: $9.6\times10^{16}$ A for $J = 1\,\hbar c/d$ | exact |
| $b$ = difference of the two sphere angles less the contact angle | gauge-invariant phase difference (the London relation) | | exact |
| $U = \hbar^2/I$ | the island's own cost of holding charge: a capacitance $e^2/U$ in series with the island, not a capacitor to ground | cost of one unit $U/2$ | exact |
| $\hbar^2/2\rho$ | charging energy of one contact's capacitor | $0.0081\,\hbar c/d$ | exact |
| $(\hbar/e)^2/J$ | kinetic inductance of a contact | $L\,\kappa/J$ | exact |
| $\sqrt{J/\rho}$ | plasma frequency: light's rest frequency in the in-step state | $\hbar\omega_p = 0.127\sqrt{J}$ (units $\hbar c/d$) | long waves |
| $d\sqrt{32\kappa/J}$ | penetration depth $c/\omega_p$ | $7.85\,d/\sqrt{J}$ | long waves |
| sum of $b$ round a ring plus the ring sum $= 2\pi\times$ whole number | fluxoid: whole | | exact |
| spread state / in-step state | insulating / superconducting state of the array | edge near $J = U/6$ (mean field) | published |
| hop of a unit, $t = JF/2$, $F = e^{-g^2T/4} = 0.9985$ | tunnelling reduced by the circuit around the junction (the environment factor of Coulomb-blockade theory) | near 1 because $Z_0 \ll \hbar/e^2$ | same form |

Four differences from an array on a bench. The carriers have charge $e$, so the flux unit is $h/e$ and not $h/2e$. There is no resistance anywhere, so nothing is ever lost except by radiation. $J$ and $U$ have no origin here: on a bench they come from the metal and the barrier. And on a bench the charging energy is electrostatic, with field lines ending on a ground plane, which screens a charge even in the insulating state. Here nothing is grounded: all of a sphere's field lines leave through its three contacts (that part of the cost is the contact capacitors, $0.0081\,\hbar c/d$ each), so Coulomb's law holds in the spread state, and $U$ is a cost on top that no field line carries.

### 2.3 What $\alpha$ is in this language

$Z_0/(\hbar/e^2) = 376.73/4{,}108.24 = 0.0917 = 4\pi\alpha$, or in the metrology form $\alpha = Z_0/2R_K$ with $R_K = h/e^2 = 25{,}812.807$ Ω.

A mode of impedance $Z$ has a zero-point spread of $\sqrt{Z/2R}$ radians in phase and $\sqrt{R/2Z}$ units in charge, with $R = \hbar/e^2$. At 377 Ω these are 0.21 rad and 2.3 units. So the medium is a low-impedance circuit: flux and phase are nearly classical and the charge on any one contact is not. The lattice sum of the whole-turns step (ring sums jittering by 0.0457 of a turn) is this statement summed over the modes.

Interchanging capacitors with inductors, charge with flux and nodes with cells gives the dual circuit, with $4\pi\alpha$ replaced by $(2\pi)^2/4\pi\alpha = \pi/\alpha = 430.5$. That is the reading the whole-turns step ruled out (the count in the cells as the electron's charge, no free light). The two readings are one circuit and its dual, and the electron's charge is on the low-impedance side.

### 2.4 The corpus's electron tank against these elements

The corpus's dictionary (Axiom 2) gives the electron an inductance $m_e\ell_{node}^2/e^2 = 5.29\times10^{-18}$ H and a capacitance $e^2/m_ec^2 = 3.14\times10^{-25}$ F: impedance 4,108 Ω, frequency $\omega_C$. Against free space of one length $\ell_{node}$ ($\mu_0\ell_{node} = 4.85\times10^{-19}$ H, $\varepsilon_0\ell_{node} = 3.42\times10^{-24}$ F) these are larger by 10.905 and smaller by 0.0917. The tank's impedance is $\hbar/e^2$ at any size, as the scale note found. The corpus's $Q = 1/\alpha$ is this reactance over a resistance of $Z_0/4\pi = 29.98$ Ω: $4{,}108.24/29.98 = 137.04$. It is an identity, which is what the corpus says of it (§6).

## 3. Which tools apply, and what each gives here

| Tool | Applies to | What it gives on this medium | What it cannot give |
|---|---|---|---|
| Network analysis (Kirchhoff, node and mesh equations, Kron's equivalent circuit) | the small-signal medium, exactly | the two waves, their speed, Coulomb's law; already on the branch | anything about a unit of charge |
| Grid methods of field computation (the staggered grid; discrete exterior calculus) | the same, exactly | a ready way to solve any small-signal problem on the net | used in time it is a run, which needs Grant's word |
| Transmission line, impedance, reflection coefficient, S-parameters | a wall between spread and in-step regions; shells; cavities | reflection is total below $\omega_p$, with phase $180° - 2\arcsin(\omega/\omega_p)$: $-1$ only well below $\omega_p$ (179°, 169°, 120°, 52° at 0.01, 0.1, 0.5, 0.9 of $\omega_p$); the leak through a wall of thickness $t$ goes as $e^{-2t/\lambda}$ | a reason for the wall |
| Foster's reactance theorem | any lossless linear one-port | seen at small signal, any pattern is a pure reactance whose resonances and anti-resonances alternate; with no resistance in the medium the only Q is from radiation | a value of Q without the pattern |
| Antenna theory (radiation resistance, near and far field, Chu's limit, the non-radiating condition) | any pattern that oscillates | a source of size $a$ at wavenumber $k$ has $Q \ge 1/(ka)^3 + 1/(ka)$: a pattern one $\ell_{node}$ across oscillating at $\omega_C$ has $Q$ of about 2 and radiates away in a cycle, unless its source has no part on the light cone | nothing for a static pattern, and every pattern on the branch is static |
| London theory (fluxoid, kinetic inductance, penetration depth) | in-step regions, long waves | §4.2 and §4.3 | whether a region is in step |
| Ginzburg–Landau (two lengths, the energy of a wall) | the boundary of an in-step region | whether a wall between in-step and spread costs or gains energy, so whether an island could hold itself | it needs the second length $\xi$ from the array's own theory, not yet on the branch |
| Josephson-array theory (insulator to superconductor; charge–flux duality) | the bulk with sphere angles | the locking edge and what lies each side; published | the values of $J$ and $U$ |
| Circuit quantisation | any small circuit, exactly | whole charge on an island as a consequence of a compact phase; zero-point spreads from $Z/R$; exact levels of a ring of ten (the calculation that follows this note) | $\hbar$ |
| Coulomb blockade and the environment factor | a hop across a contact | the branch's $F$ | |
| Poynting's theorem and field momentum | where energy sits and flows | the half unit of a charge and pole together ($\hbar/2$, in the field); the least width of a spinning pattern (the centre-of-energy note) | |
| Duality (dual circuits) | the two readings | §2.3 | which side nature is on: that came from free light |
| Noise theory (Nyquist; zero-point noise of an impedance) | the jitter of the medium | the electrical form of a random background as the origin of the quantum rule; taken up in a note of its own | |

## 4. What locking does

### 4.1 What "locked" is

*Mine, from the one-angle result.* The spheres' angles are locked when neighbouring angles agree, up to the contact angle between them, over many spheres. In circuit terms the gauge-invariant phase differences are near zero and the islands share one phase. In the spread state each sphere's angle is as uncertain as it can be and its charge is sharp. These are the two sides of one transition.

### 4.2 In the bulk: yes, a phase transition, and yes, the Meissner state

*Standard, on the branch's own Lagrangian.* Above the edge the medium is a superconductor. Light obeys $\omega^2 = \omega_p^2 + c^2k^2$ at long waves: it has a rest frequency. A steady magnetic flux is pushed out over the depth $\lambda = c/\omega_p = 7.85\,d/\sqrt{J}$. A charge's field is cut off too, over a depth of its own, $d\sqrt{U\rho/2\hbar^2} = 5.55\,d\sqrt{U}$ at long waves ($J$ and $U$ in $\hbar c/d$), so there is no Coulomb law either. A wall of this state reflects waves below $\omega_p$ totally.

So nothing is projected out of the spheres by locking. The reverse: flux is expelled from a locked region and the far field of a charge inside a locked bulk is removed.

*Measured.* Light is free and Coulomb's law holds. So the vacuum is not in step. Either $J$ is below the edge or the in-step rest frequency is below every bound on the photon's rest energy, which would put $J$ tens of orders below $U$ and contradict being above the edge.

*Not retrieved, and not stated from memory.* Whether the edge is continuous, or is one at which the two sides can sit side by side at one $J/U$, is a published question for media of this kind. It matters (§4.4, §4.6) and goes to the survey of published results.

### 4.3 A single ring of ten, if it were locked

*Mine, by the fluxoid condition and the classical energy; the exact quantum levels are the next calculation.* Let the ring's ten gauge-invariant phase differences be equal. With winding number $w$ each is $(2\pi w - B)/10$, where $B$ is the flux through the ring in units of $\hbar/e$.

| Winding | Phase per contact | Energy | Current | Stable? |
|---|---|---|---|---|
| 1 | 36° | $1.910\,J$ | $0.588\,eJ/\hbar$ | yes |
| 2 | 72° | $6.910\,J$ | $0.951\,eJ/\hbar$ | yes, just |
| 3 | 108° | | | no: past the junction's maximum |

- **The winding is whole; the flux is not.** The ring's own flux is $B/2\pi \approx J/(10\kappa + J)$ of a unit: 0.05% at $J = 0.01$, 0.9% at $J = 0.17$, 4.9% at $J = 1$, 34% at $J = 10$ (in $\hbar c/d$). A ring of ten is thinner than its own penetration depth unless $J$ is above about $34\,\hbar c/d$, so its current is held by the junctions' kinetic inductance, not by trapped flux.
- **The current is a magnetic moment.** Current times area is $0.588\,(eJ/\hbar)\sqrt{32}\,d^2$, which is $6.65\,(J\,d/\hbar c)(d/\ell_{node})$ Bohr magnetons. At the grain bound with $J = 0.17$ that is $1.5\times10^{-15}$ of a Bohr magneton. A charge $e$ circulating at no more than $c$ needs a loop of radius at least $\ell_{node}$ to make one Bohr magneton. This is the bound of the centre-of-energy note again.
- **The ring is neutral.** Far away it is a magnetic dipole and nothing else.
- **With the quantum rule the winding can slip.** Whether a winding is a sharp level of ten spheres, and at what $J/U$, is what the exact calculation is for.

### 4.4 Can one ring lock while the bulk does not?

*Mine.* Not in the medium as it stands. $J$ and $U$ are the same on every contact and sphere. A ring taken alone has two neighbours per sphere where the bulk has three, so it holds step less easily than the bulk does. As $J/U$ rises the bulk locks first. A ring locked in an unlocked bulk would need $J/U$ raised on that ring by something, and nothing on the branch does that. I name no mechanism for it.

*From memory, not retrieved today.* Field theory does know an object of this kind: a lump of the in-step state held together by the charge it carries (a non-topological soliton; Coleman 1985). It needs an edge at which the two sides can sit side by side, and it is stable only above some least charge, which is usually many units and not one. Whether this medium allows one is a question for the survey of published results.

### 4.5 A locked island holding a unit

*Standard.* The unit is whole with or without the island: wholeness comes from the quantum rule on a compact angle. What an island changes is where the charge sits (on its surface) and its field energy, $e^2/8\pi\varepsilon_0R$ for a round island of radius $R$.

| Radius | Field energy |
|---|---|
| $1.41\times10^{-15}$ m | 0.511 MeV (the electron's rest energy) |
| $\ell_{node}$ | 1,864 eV |
| $10^{-19}$ m | 7.2 GeV |

*Measured.* Scattering puts the seat of the charge below about $10^{-19}$ m. An island of that size or smaller weighs 14,000 electrons or more in field energy alone. An island large enough to weigh one electron is ten thousand times too wide. This is the old result for a charged shell, and locking does not change it.

### 4.6 Where a long length could come from

*Standard for media of this kind, from memory, not retrieved today; mine in its application.* The medium has these lengths on offer: the grain $d$; the two depths of §4.2, which exist only in step; and the distance over which the spheres' angles keep step on the spread side. If the edge is continuous, that distance grows without limit as the edge is approached, the cost of adding a unit falls to zero there, and the distance is the unit's own $\hbar/mc$. If the edge is not continuous, none of this paragraph applies.

So, for a continuous edge, a unit $10^{15}$ times lighter than the grain's scale, and a length $10^{15}$ grains long, come together in this medium in one place only: within about $(d/\ell_{node})^2 = 1.7\times10^{-30}$ of the locking edge (taking the standard exponent of one half), with no reason on the branch for the medium to sit there. That is the same unexplained smallness as before, now in one known place. For a unit that is a plain whole-number count nothing protects a small rest energy. For a two-part wave the hand can. That is a second reason, besides exclusion, why the sign that is the first option of the choice now with Grant matters.

Two arithmetic remarks, with no weight claimed. If $U/2$ were the electron's rest energy and $J$ were at $U/6$, the penetration depth would be $13.6\sqrt{d\,\ell_{node}}$, which is $1.9\times10^{-19}$ m at the grain bound. And a penetration depth equal to $\ell_{node}$ needs $J = 1.03\times10^{-28}\,\hbar c/d$ ($J/\kappa = 5.4\times10^{-29}$), which is the same statement as a plasma frequency equal to $\omega_C$; locking at that $J$ would need $U$ below about $2.4\times10^{-7}$ eV, thirteen orders below the rest energy.

### 4.7 Check of the answer given

1. "A locked ring would trap flux in whole units." The winding is whole; the flux through a ring of ten is about $J/(10\kappa)$ of a unit (§4.3).
2. "The penetration depth is a second length." It exists only inside an in-step region, and the vacuum is not one. As a length of the bulk it is not available (§4.2, §4.6).
3. "An isolated locked island would hold a whole charge." It would, and so does an unlocked sphere. The island sets where the charge sits and what its field weighs, and both conflict with scattering (§4.5).
4. "$-1$ reflection as a short-circuit wall and a cavity with a Q." The reflection is total below $\omega_p$ but its phase is $-1$ only well below; the medium has no resistance, so the only Q is from leak or radiation (§3).
5. "Whether a ring locks alone inside an unlocked bulk is not worked out." With one $J$ and one $U$ it cannot (§4.4). What can be worked out exactly is how well ten spheres alone hold step at a given $J/U$.

The rest holds: the network, the array, the fluxoid, the kinetic inductance, the plasma frequency, the charge box, the two counts as charge and flux ($h/e$, not $h/2e$), $J/\kappa$ of order $10^{-29}$ for the electron's width, and the tools. Added here: Foster's theorem, Chu's limit and the non-radiating condition, the grid methods, duality and noise theory.

## 5. Where the mapping stops

- **It is electrodynamics by choice.** The medium was picked to give two waves and Coulomb's law. The tools return what was put in.
- **$e$, $\hbar$ and $\alpha$ are inputs.** In circuit terms $\alpha$ is $Z_0$ over a resistance that contains $e$ and $\hbar$.
- **Whole charge is by the quantum rule.** On a bench the electron makes charge whole and the circuit inherits it. Here the circuit is asked to make the electron, so the rule on a compact angle has to be a fact of the hardware. That is the second fork of the definitions page.
- **No exclusion.** The units of a Josephson array are of the kind that can share a state. No tool in §3 changes that.
- **No loss.** There is no resistance, so no damping, no settling and no arrow of time. A Q exists only for something that radiates.
- **One grain wide.** Every element is of size $d$ and every lock so far is one element. A lumped model of the electron needs elements $\ell_{node}$ across, which the medium does not have.
- **A rest frame.** The network has one. At long waves this does not show.
- **$J$ and $U$ have no origin,** and nothing varies them from place to place.

## 6. What the corpus already says, and where the two differ

- `manuscript/ave-kb/vol4/future-geometries/ch13-future-geometries/cem-methods-survey.md`:66: "The Yee grid *is* an LC network."
- same file:105: "Historical ancestry: Kron → TLM → K4-TLM"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/z0-derivation.md`:73: "| Particle core ($\Delta\phi \to \alpha$) | $\to 0$ (Meissner) | $\to 0$ (dielectric collapse) | $\to 0\;\Omega$ | $-1$ |"
- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/electron-identification.md`:64: "The electron's persistent circulation is a **fluxoid**: a persistent supercurrent held **topologically**" / "The tank quality $Q = 1/\alpha$ is cited as an **identity**, not a derivation."
- `manuscript/ave-kb/vol2/particle-physics/ch01-topological-matter/substrate-perspective-electron.md`:145: "the fluxoid-collimation reading of the $\sqrt{2\alpha}$ contour was KILLED"
- `research/2026-07-03_lanez-fluxoid-step0_note.md`:100: "London/minimal coupling" / "the missing leg"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/theorem-3-1-q-factor.md`:79: "The effective radiation resistance per observable Compton cycle is $Z_0 / (4\pi)$:"
- `manuscript/ave-kb/common/translation-tables/translation-instrumentation.md`:53: "Substrate-impedance discontinuity at the boundary between two phase-locked-substrate regions"
- `manuscript/ave-kb/common/translation-tables/translation-condensed-matter.md`:21: "| London penetration $\lambda_L$ | Inertial decay length |"
- `manuscript/ave-kb/common/divergence-test-substrate-map.md`:407: "Meissner exclusion derives from Cosserat phase-locked-gear-train rigidity"

Four points, recorded and not edited.

1. **The corpus already holds the electron as a fluxoid and a short-circuit core, and already found the link missing.** Its fluxoid reading was closed on 2026-07-14 because nothing tied the phase to the flux. On this branch's medium assumption A is that tie, and the flux per winding is $h/e$. It is assumed, not derived, and it is on the spheres' angles, which the corpus's lattice does not have in this form.
2. **The corpus's Meissner is mechanical; this one is the electrical one.** The corpus draws flux expulsion from locked gears and their inertia. Here it follows from the contact cost $J$ and nothing else. The two are not shown to be the same thing.
3. **The core's row reaches $-1$ by a route that standard circuit theory does not take.** For a superconducting half-space the permeability stays $\mu_0$ and the effective permittivity goes large and negative, $\varepsilon_0(1 - \omega_p^2/\omega^2)$; the surface impedance $i\omega\mu_0\lambda$ goes to zero and the reflection to $-1$. The corpus's row sends both to zero. With both going to zero the ratio is not settled without saying how fast each goes; permittivity alone going to zero is an open circuit, reflection $+1$. A point to check, not a ruling.
4. **Q.** The corpus cites $1/\alpha$ as an identity. In the lossless medium here no Q exists except by radiation, and every pattern on the branch is static.

## 7. What can be done on paper next

1. **A ring of ten, exactly** (the calculation Grant agreed to as the first way): how far ten spheres hold step as $J/U$ rises, whether a winding is a sharp level and at what cost, and how often it slips. To be written as a claim with pass tests and committed before anything is computed, together with the other small clusters.
2. **A flat wall**: done in closed form in §3.
3. **The energy of a wall between in-step and spread**: needs the second length of the array's own theory; it belongs with the published results (the second way).
4. **A unit on a small in-step cluster**: the capacitance of a few spheres by exact static sums. Small; not started.

## 8. Asked of Grant, and sources

Asked, not assumed:

1. Is the locked region you have in mind the whole vacuum, or an island in an unlocked vacuum? The first removes free light. The second needs something to raise $J/U$ there.
2. Is the working dictionary acceptable: the whole number on a contact is charge, the angle is flux and phase? (Asked before, in the scale note.)
3. Should "close to the locking edge" be carried as the one known place a long length can come from in this medium, to be checked against the published results?

Sources. Retrieved 2026-12-22 (titles and authors only, through a summarising tool): U. Vool and M. H. Devoret, "Introduction to Quantum Electromagnetic Circuits", arXiv:1610.03438; G.-L. Ingold and Yu. V. Nazarov, "Charge Tunneling Rates in Ultrasmall Junctions", arXiv:cond-mat/0508728; R. Fazio and H. van der Zant, arXiv:cond-mat/0011152 (retrieved earlier the same day for the definitions page). From memory, not retrieved today: the fluxoid and London relations and Ginzburg–Landau theory (Tinkham's textbook); Foster's reactance theorem (1924); Chu's limit (1948); the non-radiating condition (Schott 1933; Goedecke 1964); the lump held by its own charge (Coleman 1985); the exponent one half at a continuous edge in four dimensions; the screening length of an array, $\sqrt{C/C_0}$ in steps; the photon's rest-energy bound (about $10^{-18}$ eV); the scattering limit (the corpus's own figure, quoted in the centre-of-energy note). Kron's paper is cited through the corpus line of §6.

Checks: the ten corpus quotes of §6 against their lines; the element values recomputed from CODATA constants ($C = \rho e^2/\hbar^2$ and $L = \hbar^2/e^2\kappa$ against $\sqrt{32}\,\varepsilon_0 d$ and $\sqrt{32}\,\mu_0 d$ to rounding); the ring's area from the net's coordinates.

## 9. Dated addition, 2026-12-22 (17:30Z): is the 377 Ω between the voxels, and is it the calibration?

**Grant's words.** *Grant* (typed, 17:29Z): "Would 376.73ohms be the impedance BETWEEN voxels?"
At 17:30Z: "It’s a calibration right? So our input characteristic isn’t alpha, it’s the impedance
of free space, the space between voxels? Which by definition is only seen by transverse em
waves?" At 17:31Z: "Transverse means free, not capture right". Questions, not rulings.

What follows is mine, as a check of the answer he was given. The third question is taken up
on the definitions page, in its own dated addition.

### 9.1 Between the voxels: yes, in this medium

The two elements of §2.1 both sit on what joins the spheres. The capacitor
$\sqrt{32}\,\varepsilon_0 d$ is on a contact, the point where two spheres touch. The inductor
$\sqrt{32}\,\mu_0 d$ is through a ring of ten contacts, the hole that ten spheres enclose. Their
ratio gives $\sqrt{L/C} = 376.73$ Ω and nothing inside a sphere enters it. So in the medium
of this branch the impedance of free space is a property of the contacts and of the rings of
contacts. The answer he was given said this and it is right. Its own caveat is also right:
the two constants of the medium were set by matching $c$ and the 377 Ω, so this places the
number and does not derive it.

### 9.2 One correction: 4,108 Ω is not the voxel's own impedance

He was told that $\hbar/e^2 = 4{,}108$ Ω is "the voxel's own number" and that $\alpha$ is the
mismatch between a voxel and the line. That is not right as worded.

- $\hbar/e^2$ is the yardstick the quantum rule supplies: one unit of flux, $\hbar/e$, over
  one unit of charge, $e$. It is the same for every object and belongs to none.
- On that yardstick the medium's contact-and-ring pair reads $4\pi\alpha = 0.0917$. That is
  §2.3.
- A sphere's own element exists only with an angle on each sphere (assumption A). The
  contact with its coupling $J$ then reads $\sqrt{(\hbar^2/\rho)/J}$ on the yardstick:
  $0.31$ (1,280 Ω) at $J = 1/6$ and $1.27$ (5,230 Ω) at $J = 0.01$, in units of $\hbar c/d$.
  It equals the yardstick only at $J = 0.0162$. $J$ is open, so the sphere's figure is open.
- The 4,108 Ω that is on record is the corpus's electron tank (§2.4), where it holds by
  identity for any mass.
- "Mismatch" should not be leaned on. A 377 Ω line meeting a 4,108 Ω line reflects 83 per
  cent of the amplitude; nothing measured corresponds to that figure. What the ratio does
  control is how strongly one unit of charge couples to the line.

### 9.3 The calibration: the impedance and $\alpha$ are one measured number

*Standard.* $\alpha = Z_0/2R_K$, with $R_K = h/e^2$ the quantum Hall resistance. Since the
2019 revision of the units, $h$ and $e$ are fixed by definition, so $R_K = 25{,}812.807\ldots$
Ω is exact and $Z_0$ is measured: $376.730\,313\,412(59)$ Ω, with the same relative
uncertainty as $\alpha$, $1.6\times10^{-10}$ (CODATA 2022; retrieved, see below). Measuring
one is measuring the other.

*Mine.* So his restatement is fair. With the charge quantum and $\hbar$ given by the quantum
rule, the medium of §2.1 has two constants, and they can be named two ways:

| named as | first constant | second constant |
|---|---|---|
| the branch so far | $\alpha$ | $c$ |
| circuit terms | the impedance of a link, 377 Ω | the delay of a link, $\sqrt{LC} = \sqrt{32}\,d/c$ |

The count of inputs is the same either way. It would drop by one only if geometry fixed the
link's impedance on the rule's yardstick, which nothing here does. The grain size $d$ is in
neither list as a known: a long wave reads the impedance and the speed, and cannot read $d$
or the delay of one link separately.

### 9.4 "Only seen by transverse waves": the bare ratio, yes; the number, no

*Standard.* $Z_0$ is defined as the ratio of the electric to the magnetic field in a free
plane wave. A free transverse wave is the one thing that reads it bare, as a pure ratio
with no length or time attached. But the same number is in every electromagnetic effect
once $c$ is known: a still charge reads the capacitance alone (Coulomb's constant is
$Z_0c/4\pi$), a steady current reads the inductance alone ($Z_0/4\pi c$), and every atom
reads it through $\alpha$. In the medium this is exact: the still field of a unit uses $C$
only, the field of a steady current uses $L$ only, a wave uses both. The answer he was
given said the same and is right.

Retrieved 2026-12-22, through a summarising tool, from an encyclopedia table of the CODATA
2022 values (a stored copy dated 2026-09-14): $Z_0$, $R_K$, $\alpha^{-1} = 137.035\,999\,177(21)$
and the relations $Z_0 = 4\pi\alpha\hbar/e^2$, $R_K = h/e^2$. The figures for $J$ in §9.2 are
arithmetic on this branch's constants.
