# The contact-pattern medium in one place: its equations of motion, every input, and the map to known physics — NOTE

**Date:** 2026-12-23 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** consolidation, hypothesis level. It gathers equations already used in the
notes of this branch and writes them in one notation. No new assumption. Two cross-checks
of fixed tables and one of constants. No engine code, nothing stepped in time, no KB or
manuscript edit, no claim minted, no matrix row, no status changed.

**What this is.** Grant asked (2026-12-23, 00:23Z) "Are we at the point where we can map to
existing physics? And start deriving equations of motion?" and (00:24Z) "Should it just
come first?". He was advised yes. This note is that page: the medium of this branch as its
assumptions stand today, layer by layer, with the equation each layer obeys, who chose each
assumption, every input, what each layer is in known physics, and the exact list of what
separates the last layer from the electron's own equation. While it was being written he
asked aloud whether the naming and the way the documentation attacks the problem are right;
§9 answers that for the word saturation. The note rules on nothing. Where an assumption is
his to rule on, it says so.

**Labels.** *Grant*, *Mine*, *Standard*, *Exact* (follows from the stated equations by
algebra or by counting; the cross-checks come from one short script kept with the program's
working files, outside this repository).

**Tags (the four I put on every note, proposed, not ruled).** Kind: equations of motion and
their conserved counts. Where: stated for each layer below. How fast: stated for each
layer. How strong: small signal for layer 1, any strength from layer 2 on.

---

## 0. One screen

1. **The medium is four layers.** (1) One number on every contact, with an inertia and a
   ring stiffness: the bulk. (2) The number is an angle and obeys the quantum rule: whole
   counts. (3) One angle on every sphere: a count that moves. (4) Options for exclusion and
   spin, tested and not adopted.
2. **Layer 1 is Maxwell's equations, exactly, at long wavelength.** Node law, loop law, two
   rate equations. Every contact is a capacitor of $\sqrt{32}\,\varepsilon_0d$ and every
   ring threads an inductor of $\sqrt{32}\,\mu_0d$. The fine-structure constant is not in
   this layer at all.
3. **Layer 2 is compact electrodynamics on a lattice.** It adds whole charges, whole poles,
   and the relation between them. $\alpha$ enters here, as the size of one charge against
   the medium's impedance. It is put in.
4. **Layer 3 is an array of superconducting islands joined through weak places, with its
   own light.** It adds a charge that moves and two more constants with no origin.
5. **The inputs are six:** the grain $d$, the speed $c$, the impedance $Z_0$, $\hbar$, and
   the two constants of layer 3. Quantum electrodynamics has $c$, $Z_0$ (or $\alpha$),
   $\hbar$ and the electron's weight. So the grain stands where the weight stands, and the
   weight must come out as a pure number times $\hbar/cd$. That number is $1.3\times10^{-15}$
   or less.
6. **Eight things separate layer 3 from the electron's equation.** A rest energy that
   small, a state of no weight for a law to act on, two-part lowest states, their speed
   equal to light's, exclusion, spin and moment, inertia tied to the rest energy, and
   gravity. The branch has a result on the first seven. None is met.
7. **The word saturation has stood for four things in these notes,** two of them opposite.
   A store that fills (the stored amount has a ceiling) makes waves faster. A store that
   gives way (the drive has a ceiling) makes them slower. They are one curve read along its
   two axes. Every nonlinear element on this branch is of the second kind, the one he
   ruled, and so is every measured law in the table of §9. A naming rule is proposed there.
8. **Where today's ideas sit in these equations.** The ring step is one named term: the
   whole number $j$ on a ring, and what lets it change on one ring alone. The place where a
   ring gives way is half a turn. The flywheel is a state in which the push circulates
   round a ring.

---

## 1. Problem space and solution space

*Mine, following his rule of 12-22 that each be defined.*

**Problem space.** The srs net of one hand. Spheres of diameter $d$ at its nodes. In each
repeat of the net: 4 spheres, 6 contacts, 6 ten-rings, 4 cells. Every sphere has 3
contacts. Every ring has 10 contacts and every contact lies in 10 rings. Every cell is
bounded by 3 rings and every ring bounds 2 cells. Two tables carry all of this:

- $D$, spheres against contacts: $+1$ where a contact leaves a sphere, $-1$ where it
  arrives.
- $K$, rings against contacts: $\pm1$ where a ring runs along a contact, with or against
  its direction.

*Exact (cross-check).* On closed blocks of 256 and 500 spheres: $DK^T = 0$ to the last
digit; the rank of $D$ is the number of spheres less one; the rank of $K$ is 126 and 248;
and contacts less both ranks leaves 3, the three ways round the whole block. So of the 6
numbers in a repeat, 4 are fixed by the node law and 2 are free: the two waves of light.

**The variables.** On each contact an angle $a$ and its push $p$. On each sphere (layer 3)
an angle $\theta$ and its push $\pi$. On each ring the sum $\Phi = Ka$ and a whole number
$j$. On each sphere a whole count $Q$; in each cell a whole count $M$.

**Solution space.** Three kinds of solution are asked for, and they differ in where and how
fast.

| Kind | Where | How fast | How strong |
|---|---|---|---|
| Light | the bulk, wavelengths far above $d$ | any frequency far below $c/d$ | small signal |
| A unit of count and its field | one sphere or one cell, with a field that falls as $1/r^2$ | at rest, or moving | whole numbers: never small |
| The electron | not yet a solution | $m_ec^2/\hbar$ | to be found |

---

## 2. Layer 1: the bulk

**Assumptions** (the wave-and-count note of 12-21). M0 the net. M1 one number on each
contact. M2 no zero mark on a sphere: $a_{ij} \to a_{ij} + \chi_j - \chi_i$ changes
nothing. M3 the energy below. *Grant* chose this medium by card on 12-21 ("Pattern at each
contact"); M1 to M3 are my choices within it and his to overrule.

**Energy.**

$$L_1 = \tfrac12\rho\sum_{\text{contacts}}\dot a^2 - \tfrac12\kappa\sum_{\text{rings}}\Phi^2, \qquad \Phi = Ka .$$

**Equations of motion.**

$$p = \rho\,\dot a, \qquad \dot\Phi = \frac1\rho\,Kp, \qquad \dot p = -\kappa\,K^T\Phi .$$

**What is kept.** *Exact.* Because $DK^T = 0$, the outward sum of the pushes at every
sphere never changes: $D\dot p = 0$. And the three ring sums of a cell add to zero, so the
ring sums carry no source of their own.

**Waves.** *Exact (the wave result of 12-21).* $\ddot p = -(\kappa/\rho)K^TKp$. Two waves at
every wave vector, both sideways, one speed in every direction, no handedness at any
wavelength:

$$c^2 = 32\,\frac{\kappa\,d^2}{\rho} .$$

**In known physics.** *Exact.* These are Maxwell's equations on a net.

| Here | Electromagnetism |
|---|---|
| $a$ on a contact | the line sum of the vector potential along it, in units of $\hbar/e$ |
| $p$ on a contact | the electric flux along it, in units of $e/\hbar$ |
| $\Phi$ of a ring | the magnetic flux through it; one turn is $h/e$ |
| $\dot\Phi = Kp/\rho$ | Faraday's law |
| $\dot p = -\kappa K^T\Phi$ | Ampère's law with Maxwell's term |
| $Dp$ at a sphere | Gauss's law: the charge on it |
| a cell's ring sums add to zero | no magnetic charge |
| $\rho$ | a capacitor on each contact, $C = \rho e^2/\hbar^2 = \sqrt{32}\,\varepsilon_0d$ |
| $\kappa$ | an inductor threaded by each ring, $L = \hbar^2/e^2\kappa = \sqrt{32}\,\mu_0d$ |

So $\sqrt{L/C} = Z_0$ and $c = \sqrt{32}\,d/\sqrt{LC}$. *Exact (cross-check):* with the
values of §3, $C/\varepsilon_0d$ and $L/\mu_0d$ both come to 5.656854, which is
$\sqrt{32}$, and $\alpha$ has dropped out of both. The medium is free space cut into pieces
of size $d$ (the electrical review of 12-22).

**Inputs of this layer:** $d$, $\rho$ and $\kappa$, which is to say $d$, $c$ and $Z_0$.
Nothing here is whole, nothing here has a size above $d$, and there is no charge yet.

**Limits found.** No bend: the layer is exactly linear. Light alone bounds the grain below
about $5\times10^{-28}$ m.

---

## 3. Layer 2: whole turns and the quantum rule

**Assumptions.** P: the number is an angle, so the energy of a ring depends on its sum
taken to the nearest whole turn. Q: the angle and its push obey the standard quantum rule,
with $\hbar$ put in. *Grant* chose the steps that use them by card (12-21 and 12-22); P and
Q are mine to state and his to overrule. He has asked whether $\hbar$ must emerge; that is
open.

**Energy.**

$$H_2 = \sum_{\text{contacts}}\frac{p^2}{2\rho} + \frac\kappa2\sum_{\text{rings}}(\Phi - 2\pi j)^2, \qquad [a, p] = i\hbar,$$

with $j$ the whole number that makes each ring's term least, and a state unchanged when
any contact's angle gains a whole turn.

**Equations of motion.** As in layer 1 with $\Phi \to \Phi - 2\pi j$:

$$\dot\Phi = \frac1\rho\,Kp, \qquad \dot p = -\kappa\,K^T(\Phi - 2\pi j), \qquad Dp = \hbar\,Q .$$

*Exact.* Between changes of $j$ the layer is as linear as layer 1. A ring's term is a
straight-line spring up to half a turn. There it meets the next whole number, and $j$
steps. That step is the only thing in the bulk that is not linear, and it happens at the
grain's own full scale.

**The two whole counts.** *Exact (the whole-turns result).*

- $Q$ on a sphere: the outward sum of the pushes over $\hbar$. Whole because the angle is
  compact. This is electric charge in the reading the branch admitted.
- $M$ in a cell: the sum of its three rings' whole numbers. This is a magnetic pole.
- Their units multiply to $h$, which is Dirac's relation.

**One number.**

$$g^2 = \frac{\hbar}{\sqrt{\kappa\rho}} = 4\pi\alpha, \qquad \kappa = \frac{\hbar c}{16\sqrt2\,\pi\alpha\,d}, \qquad \rho = \frac{\sqrt2\,\hbar\,d}{\pi\alpha\,c} .$$

In units of $\hbar c/d$: $\kappa = 1.927746$, $\hbar^2/\rho = 0.016210642$, and their
product is $1/32$ exactly. *Exact (cross-check):* $4\pi\alpha\hbar/e^2 = 376.7303$ ohms.

*Mine.* This is the precise sense in which $\alpha$ is an input. Layer 1 has an impedance.
The quantum rule has a unit of charge for any impedance, $\sqrt{\hbar/Z}$ up to a pure
number. $\alpha$ is the statement that the medium's impedance and the electron's charge
stand in the measured ratio. Nothing on the branch gives it.

**In known physics.** *Standard.* Compact electrodynamics on a lattice, in the form where
each ring's energy is a parabola about the nearest whole turn. The unit of $M$ is that
theory's lattice pole.

**The two units, as found.**

| Unit | Energy | Moves? | Reading |
|---|---|---|---|
| one charge on a sphere | its field alone holds $0.869\,\alpha\hbar c/d$ | no, in this layer | admitted as charge, if the angle reverses with time |
| one pole in a cell | $15.44\,\kappa = 29.8\,\hbar c/d$ | stuck in its cell | ruled out as the electron's charge: it leaves no free light |

**Inputs added:** $\hbar$, and through it $\alpha$. **Assumption still owed:** that the
contact's angle reverses when time is reversed. Reading the whole number on a contact as a
slip (the note on Axiom 2) would supply it; that reading is mine and his to rule on.

---

## 4. Layer 3: one angle on each sphere

**Assumptions.** A1 each sphere carries an angle $\theta$, and only $b_{ij} = a_{ij} -
(\theta_j - \theta_i)$ has meaning at a contact. A2 the angle has an inertia $I$ and each
contact a cost $J(1 - \cos b)$. A3 the quantum rule on $\theta$. *Grant* chose the step by
card on 12-22 ("One angle on each sphere"); A1 to A3 are mine and his to overrule. M2 is
read strongly here: the zero marks mean nothing.

**Energy.**

$$H_3 = H_2 + \sum_{\text{spheres}}\frac{\pi^2}{2I} + J\sum_{\text{contacts}}(1 - \cos b), \qquad [\theta, \pi] = i\hbar .$$

**Equations of motion.**

$$\dot p_{ij} = -\kappa\,\bigl[K^T(\Phi - 2\pi j)\bigr]_{ij} - J\sin b_{ij}, \qquad \dot\pi_i = -J\sum_{j}\sin b_{ij}, \qquad (Dp)_i = \pi_i = \hbar\,Q_i .$$

*Exact.* Summing the first over the three contacts of a sphere and using $DK^T = 0$ gives
the second. So the node law is kept by the motion, and the sphere's own count is the
charge. $J\sin b$ is the current through a contact.

**In known physics.** *Standard.* An array of superconducting islands joined through weak
places, coupled to its own electromagnetic field. $J$ is the coupling energy of a weak
place and $U = \hbar^2/I$ the cost of charging an island. In field language it is the
lattice form of a charged field with a fixed size and a free phase, coupled to compact
electrodynamics.

**The two states** (the one-angle result).

| State | Light | What it is |
|---|---|---|
| angles in step | gains a rest frequency $\sqrt{J/\rho}$ at every wave vector | a superconductor; a wave is turned back with its sign reversed |
| angles spread, $J$ below about $U/6$ | free, slowed a little, and slowed more in a strong field | an insulator with free light; the unit hops with $t = \tfrac12JF$ |

**The moving unit, as found.** Rest energy above $0.869\,\alpha\hbar c/d$ for every $J$ and
$I$. Inertia $\hbar^2/td^2$, which does not know the rest energy. All its energies lie
within six hops. Its top speed is set by $J$ and is unrelated to $c$.

**Inputs added:** $I$ and $J$. They have no origin on the branch. On a bench they come from
the metal and the oxide.

---

## 5. Layer 4: options tested for exclusion and spin, none adopted

Each was chosen by *Grant* by card as a paper test and each is a further changed
assumption. None is carried into the layers above.

| Option | The rule | Result |
|---|---|---|
| The sign that gives exclusion | each hop is multiplied by the signs $(-1)^{\text{push}}$ of marked neighbours, so that two hops anticommute exactly when their contacts share a sphere | can be laid on the net, costs nothing in light, gives exclusion; put in by hand; the lowest state of one unit is still single |
| Ring signs other than rest | fixed half turns on the hops round chosen rings | a filled sea ends on surfaces or lines for every pattern up to the cube |
| A spin on each sphere | the three contacts of a sphere carry the three axes of its spin | gives the sign rule exactly and adds only idle states |
| A unit with two states that turns at each contact | one turn about the contact's line at each hop | no angle leaves only points at the top of a filled sea; the nearest miss has two unequal speeds |

---

## 6. Every input

| Input | Enters at | Status |
|---|---|---|
| the net and its hand | layer 1 | chosen; the hand has no effect on light in this medium |
| $d$, the grain | layer 1 | not measured; at most about $5\times10^{-28}$ m from light alone; whether a grain exists is open by his ruling of 12-21 |
| $c$ | layer 1, as $\sqrt{32\kappa/\rho}\,d$ | measured |
| $Z_0$ | layer 1, as $\sqrt{L/C}$ | measured; with $\hbar$ and $e$ it is $\alpha$ |
| $\hbar$ | layer 2 | put in; whether it must emerge is open with him |
| $I$ and $J$ | layer 3 | free; no origin |
| the sign, or a spin | layer 4 | by hand, if adopted |
| a background count on every sphere | any filled sea | not in the medium; his to rule on (the note of 12-22) |

*Mine, the count.* Layers 1 and 2 need four numbers: $d$, $c$, $Z_0$, $\hbar$. Quantum
electrodynamics needs four as well: $c$, $Z_0$, $\hbar$ and the electron's weight. Three
are shared. The fourth differs: this medium has a grain where that theory has a weight. So
on this branch the electron's weight is not a calibration. It has to come out as a pure
number times $\hbar/cd$, and by the bound on $d$ that number is $1.3\times10^{-15}$ or
less. That is the big ratio, and it is why the big-ratio step asked what kind of law gives
such a number. If instead a level is put in at the electron's scale, as the corpus's
saturation voltage is (the check note of today), the weight becomes the fourth input again
and the grain a fifth.

---

## 7. The map to known physics

| On the branch | Known physics | How good |
|---|---|---|
| layer 1 | Maxwell's equations in empty space | exact at long wavelength; departs near the grain |
| a whole count on a sphere and its field | a point charge and Coulomb's law | exact, given P |
| a whole count in a cell | a magnetic pole of Dirac's size | exact; unwanted |
| layer 2 | compact electrodynamics on a lattice | the same theory |
| layer 3 | an array of superconducting islands with its own light | the same theory, with charge $e$ in place of $2e$ |
| the unit of layer 3 | a heavy charged particle with no spin | not the electron |
| the electron | Dirac's equation with the electron's weight, coupled to Maxwell's | not reached |
| gravity | general relativity | not attempted |

---

## 8. What separates layer 3 from the electron's equation

*Standard.* The electron's equation is Dirac's: a wave with two hands, each of two parts,
that moves at light's speed and is joined to its other hand by one term, the rest energy
$m_ec^2$. Coupled to Maxwell's equations it is quantum electrodynamics. On a net it would
read: a two-part hop between spheres at the same speed as the medium's light, a rest term,
the exclusion sign, and the node law of §4.

| Needed | The branch's result | Note |
|---|---|---|
| a rest energy of $1.3\times10^{-15}\,\hbar c/d$ or less | the unit's field alone is $5\times10^{12}$ times too heavy; no kind of law on the list can act in the medium as it stands | the big-ratio result |
| a state of no weight for that law to act on | absent | the same |
| lowest moving states that are two-part waves at points | three steps on the filled sea: surfaces or lines | the sign, ring-sign and spin results |
| their speed equal to light's | the unit's speed is set by $J$ | the one-angle result |
| exclusion | can be laid by hand; not derived | the sign result |
| spin one half and the moment | a half unit found in two places; the electron's in neither | the spin result |
| inertia equal to rest energy over $c^2$, and contraction | the unit's inertia does not know its rest energy | the one-angle result |
| gravity | nothing yet | item 9 of the program |

*Mine.* So the honest answer to his question is in two halves. The bulk can be mapped now,
and is, exactly. Equations of motion can be written now for every layer, and are above.
What cannot be done yet is to derive the electron's equation from them, and the table says
what stands in the way, in order of size. The first two rows are the same obstacle.

---

## 9. Names: four things the word saturation has stood for

*Grant*, spoken, 2026-12-23 00:34Z (machine-transcribed; words may be misheard): "Okay, do
we have this framed correctly in our nomenclature and how we're attacking this problem in
our documentation?" Recorded just before it, also spoken, and used here as background
only: "Saturation seems to be a issue with the sign direction. Are we thinking about it
wrong? How could there be a reversal of the sign in a material?"

*He was told:* not quite. The notes use one word for two opposite behaviours. Split it into
two names: a store that flattens at its limit, so waves speed up and a pattern spreads; and
a store that holds more near its limit, so waves slow and a pattern can be held. Give each
its element and its corpus line. And a real material can pass from one to the other as the
level rises.

*Checked (mine).* Right, and the count is four. Before today the notes of this branch used
the word in about forty lines of ten notes, many of them quotations of the corpus, and in
four senses.

| # | Sense | What has the ceiling | The store, for a small added signal | Waves | On the bench |
|---|---|---|---|---|---|
| 1 | the store **fills** | the stored amount: flux or charge | falls | faster; a pattern spreads | an iron core |
| 2 | the store **gives way** | the drive: current, voltage or force | rises | slower; a pattern can be held | a weak link at its critical current; a pendulum swung wide; a solid at yield |
| 3 | a bend **levels off** | the size of the bend itself | either | either; it says nothing of the sign | a saturable optical medium |
| 4 | the corpus's kernel $S = \sqrt{1-A^2}$, named as an object | none stated | $\propto S$ in one sector, $\propto 1/S$ in another | faster or slower, by sector | |

*Standard.* Senses 1 and 2 are one curve read along its two axes. Plot what is stored
against the drive. If the curve flattens along the stored amount, the store has filled. If
it flattens along the drive, the store has given way. For a small signal riding on a level
the wave speed is $1/\sqrt{LC}$ with the slopes of the two curves at that level, so a store
that fills speeds waves up and a store that gives way slows them.

*Mine.* That is the plain answer to how a sign can reverse in a material: it is a matter of
which of the two partners reaches its ceiling. There are two other standard ways, both
*from memory*. With level: a medium can bend one way when the signal is weak and the other
when it is strong, and a turnover of that kind is what lets a trapped wave survive in three
dimensions. With frequency: an element answers in step with the drive below its own
resonance and against it above, so a static response and a fast one can differ in sign.
His rule of 12-22 already asks for all three to be stated: where, how strong, how fast.

**Where the branch has used each sense.**

- Sense 4, bare, as "the saturation law": the back-reaction note of 12-21, the calibration
  audit, the voxel-size note, the second-length note. The phrase "saturation caps the
  core" in the first of these is a claim of sense 2 (a ceiling on a field) made of a law
  written in sense 1.
- Sense 3: the back-reaction note ("a response that saturates is what stops the run-away")
  and §2.3 of today's check note.
- Sense 2 under the name of sense 1: the hardware note says "a saturating inductor" for the
  corpus's relativistic inductor, whose inductance rises.
- Sense 1 proper: the voxel-size note, of a magnetic material.
- Today's check note tells senses 1 and 2 apart as the speeding sign and the slowing sign,
  under the one word.
- The hardware note's table of 12-21 already recorded that the corpus has three different
  surfaces under the name of the saturated wall: one where the speed rises, one that is
  rigid with the speed at zero, and one that is infinitely soft.

*Corpus.* The corpus does tell 1 from 2 in its own words, as a store that "rolls off" and
one that diverges, since its sector split of 2026-06-15. It also carries an open flag of
2026-08-03, routed to Grant, on which of the two forms belongs at 43.65 kV (Sources). So
the question he raised aloud is already open in the corpus under another name.

**Every nonlinear element, in one table.**

| Element | Kind | Ceiling | Waves |
|---|---|---|---|
| branch, layer 2: a ring's term | gives way, with a corner: a straight line to half a turn, then a slip | half a turn, the grain's full scale | unchanged up to the corner |
| branch, layer 3: the weak place $J(1-\cos b)$ on a contact | gives way | a current of $eJ/\hbar$ | slower (the one-angle result) |
| branch: the contact's own store $p^2/2\rho$ | neither; an exact parabola | none | unchanged |
| corpus: transverse permittivity, $\varepsilon_0S$, the one in its wave equation | fills | 43.65 kV | faster |
| corpus: longitudinal compliance, $C_0/S$ | gives way | 511 kV | slower |
| corpus: the inductor, $L_0/S$ | gives way | 124.4 A | slower |
| corpus: symmetric loading, and its gravity line | index rises, impedance kept | none stated | slower |
| standard: the vacuum in a strong field (the hardware note, A1) | index above 1 | none | slower |
| standard: the speed limit | gives way: momentum grows without limit, speed has a ceiling | $c$ | |
| measured: light near mass | index above 1 | | slower |

*Mine.* Two things stand out. Every measured or standard law in the table is of the second
kind, the one he ruled on 12-21. And every nonlinear element on this branch's medium is of
the second kind too, so nothing on the branch needs its sign reversed. The one element of
the first kind is the corpus's transverse permittivity, in its wave equation; the hardware
note listed why that sign fails (the vacuum's predicted index, a signal faster than $c$,
and self-trapping).

**The rule I propose for these notes** (mine, and his to rule on). The bare word is not
used from here on. Each statement about a nonlinear element names five things: the
element; which variable has the ceiling, as "fills" or "gives way"; the level of the knee;
whether the statement is for a static field or at a stated frequency; and the sign of the
change in wave speed. "Levels off" is kept for sense 3. The corpus's kernel is named as the
kernel, "as $S$" or "as $1/S$". Notes already on the branch are not rewritten; a dated line
in today's check note and in the definitions page points here.

**On how the documentation attacks it.** The word was met three times on this branch as
three separate questions: on 12-21 as a cap on a static field, on 12-21 as the sign of the
first bend, and today as the holder of a wide pattern. It was never given one table of
elements. The table above is that, and from here a step that touches a nonlinear element
should point to its row.

---

## 10. Where today's ideas sit in these equations

*Mine.*

- **The ring step** (his card choice, 00:08Z): the term $-2\pi j$ in $\dot p =
  -\kappa K^T(\Phi - 2\pi j)$. A slip is $j \to j \pm 1$ on one ring. In the medium as it
  stands a slip on one ring alone leaves a debt, because the three rings of a cell must
  add to a whole count $M$ and a lone slip changes $M$ in two cells. The step asks what
  has to be cut or added so that one ring's $j$ can change with no debt, and whether that
  change joins two different states of equal energy.
- **Where a store gives way:** the point $\Phi - 2\pi j = \pm\pi$ in layer 2, where the
  straight line ends, and the $\cos b$ in layer 3. Both sit at the grain's own scale.
  Nothing in these equations bends at a part in $10^{31}$ of that.
- **The flywheel:** a state in which the push $p$ runs round a ring. In layer 1 such a
  state is not held: it is light, and it leaves. In layer 3 with the angles in step it is
  held, as a lasting current round a ring, and that is the state in which light is not
  free.
- **Gravity:** would be a slow change of $\rho$ and $\kappa$ together from place to place,
  both stores rising near mass, with $\sqrt{\kappa\rho}$ unchanged. Nothing in the
  equations above makes them change.

---

## 11. Open with Grant

Nothing here is carried into the other notes, and no assumption is changed. Each of these
is his to rule on:

- M2 (no zero mark), and whether it is read weakly or strongly.
- P (the number is an angle) and Q (the quantum rule, with $\hbar$ put in or emerging).
- A (an angle on each sphere, with $I$ and $J$).
- That the contact's angle reverses with time, and the slip reading that would give it.
- Whether the sphere count is the charge.
- A background of one unit on every sphere.
- The sign or a spin, if either is to be adopted.
- Whether the electron's weight is to be derived or put in.
- The naming rule of §9.

## Sources

- The frozen notes and results of this branch, by layer.
  Layer 1: `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_prereg.md` and
  `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`.
  Layer 2: `research/2026-12-21_contact-pattern-medium-lock-and-mass_result.md`,
  `research/2026-12-22_contact-pattern-medium-whole-turns-and-h_prereg.md` and
  `research/2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md`.
  Layer 3: `research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_prereg.md`,
  `research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md` and
  `research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md`.
  Layer 4: `research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md`,
  `research/2026-12-22_contact-pattern-medium-ring-signs-other-than-rest_result.md`,
  `research/2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_result.md` and
  `research/2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md`.
- The big ratio: `research/2026-12-22_what-law-gives-the-big-ratio_result.md`.
- Axiom 2 and the slip reading: `research/2026-12-22_topo-kinematic-isomorphism-and-scale_note.md`.
- The background: `research/2026-12-22_fixed-background-and-a-machian-boundary_note.md`.
- Today's check of the answers he was given:
  `research/2026-12-23_flywheel-saturation-network-equations-and-mapping-to-known-physics_note.md`.
- The earlier uses of the word counted in §9:
  `research/2026-12-21_boundary-backreaction-and-whole-turns_note.md`,
  `research/2026-12-21_calibration-inputs-minimality-audit_note.md`,
  `research/2026-12-21_voxel-size-signal-regimes-planck-length_note.md`,
  `research/2026-12-21_vacuum-voxel-hardware-requirements_note.md`,
  `research/2026-12-22_grain-sized-locks-and-the-missing-second-length_note.md` and
  `research/2026-12-22_electron-bulk-and-local-definitions-problem-and-solution-space_note.md`.
- Constants: $\alpha^{-1}$ = 137.035999177 (CODATA 2022, retrieved 2026-12-22). Standard
  results are from memory and labelled so.

Corpus lines for §9 (none edited):

- `manuscript/ave-kb/vol1/dynamics/ch4-continuum-electrodynamics/master-equation.md`:90: "rolls off, it does **not** diverge"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/biquaternion-complex-coupled-network-equations.md`:107: "Same-form keying question, routed to Grant; nothing above is edited."
- same file :107: "whose own constitutive law is the *rolling-off* $C_{diel} \propto S$, not $C_0/S$"
- same file :99: "C_{eff}(V)=\frac{C_0}{S(A_V)}"
- same file :101: "L_{eff}(I)=\frac{L_0}{S(A_I)}"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/relativistic-inductor.md`:15: "I_{max} = \xi_{topo}\, c \approx 124.4 \text{ A}"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/nonlinear-vacuum-capacitance.md`:18: "bond compliance below diverges at the higher $V_{snap}$"
