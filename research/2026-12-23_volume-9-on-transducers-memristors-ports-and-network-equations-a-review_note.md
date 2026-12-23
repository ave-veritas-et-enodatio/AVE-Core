# Volume 9 on transducers, memristors, the element at a contact, stored energy, and ports with their network equations: a read-only review, checked against standard device physics and the cage results — NOTE

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. A reading of the corpus with
checks. Nothing in the corpus is edited. Hypothesis level; nothing here is a ruling. The
only arithmetic is in §2 and is given in full.

**Tags.** Kind: a review of what is printed, with checks against textbook device physics
and against this branch's results. Where: the corpus's single cell and its model of the
electron. How fast, how strong: as each quoted line says. Depends on our net: the corpus
lines are about the corpus's own lattice; my checks are standard and do not depend on it.

**Labels.** *Grant*: his words. *Corpus*: printed in the repository, quoted in Sources.
*Standard*: textbook. *Mine*: my argument, unaudited.

## 0. What was asked

*Grant* (spoken, machine-transcribed, may be misheard; 2026-12-23 13:15Z): "I think this is
where we're missing the transduction. Portion. Can you review volume 9 and whatever it says
about transducers or memristors? Before we proceed?"

*Grant* (spoken, machine-transcribed, may be misheard; 13:18Z): "Okay, let's go ahead and
kick that off in parallel then. But for those same contentions that you just brought up, go
ahead and search volume 9 for those as well, because I believe a lot of the answers might
already be in there. Especially around ports and um, how many ports we have and what the
network equations or the coupled network equations would look like for them."

"Those same contentions" are three gaps he had just been given: what a contact does (roll,
agree or both), where a lock stores energy, and the port between a locked region and the
rest. "Kick that off" is read as the paper step "what a locked cage can store"; it is
worked in its own notes. Spoken just before, recorded as said and not as requests: "We're
also missing the stability criterion, right?"; "it's only the boundary conditions we should
be focusing on, right?"; "determine the memristor type action of how an electron forms. Or
rather, a before and an after some transitory step."; and whether a locked region "would be
excluding anything from penetrating that same area".

Read for this note: Volume 9 chapters 3 and 3a, the passages of chapters 1, 5, 7, 13 and
15 that bear on these words, and the leaves they point to. Every chapter of Volume 9 was
searched for "memristor" (found in chapter 5 only) and for "transduc" (twelve chapters,
each hit read; all say what §2 says). The other chapters were not read through.

## 1. One screen

1. **The transducer in Volume 9 is a dictionary, and Volume 9 says so.** One constant,
   $\xi = e/\ell_{node}$, turns lengths into charges. It is ratified as exact at long
   wavelength and, in the same sentence, as not a mechanism (Sources 1, 2, 3, 4). So his
   sense that the transduction part is missing agrees with the print.
2. **Read as a mechanism it has a test, and the test looks already answered** (*mine*,
   §2). Volume 9 predicts that moving one uncharged plate a micron from another makes
   0.415 pC (Sources 6, 7, 8). The corpus's own computed check of that reading came back
   null (Sources 9). A Kelvin probe is the same apparatus and does not show it.
3. **The memristor in Volume 9 is a lag, and it forgets.** Its state relaxes toward a
   value fixed by the present drive in $1.3\times10^{-21}$ s (Sources 12, 13). A textbook
   memristor remembers but burns energy. Neither can hold an electron. The corpus has his
   "before and after" already, ratified by him in July: what persists is lossless, what
   crosses carries the arrow (Sources 16, 17). It also records that no run has yet kept a
   state without the keeping being put in by hand (Sources 18).
4. **Ports.** A node has four in Volume 9's text and three on the srs net
   (Sources 23, 24). The electron is drawn as one port open to light and two closed ones,
   charge and mass (Sources 32), with a fourth channel at the boundary, printed as not walled
   on one side of an open fork (Sources 34, 35, 36).
5. **The network equations are there as forms and do not yet make an electron.** Volume 9
   prints the reflection law, the line matrix of a bond, the node's scattering matrix and a
   two-part network joined by a transformer (§5). It also prints that the lock is not
   established (Sources 30), that the joint mode tested negative (Sources 42), that the
   coupled-network target is not achieved (Sources 45), and that the three-channel formula
   was withdrawn in August pending re-derivation (Sources 46).
6. **A lock and a short are opposite ends** (*standard*, §6). In the dictionary Volume 9
   uses, a place where nothing can move is an open circuit, and a short is a place where
   the store has given way. Both reflect everything. Volume 9 itself now says only the size
   of the reflection is forced and its sign has to be computed (Sources 38, 37).
7. **Stored energy.** Volume 9 has stores and no lock. This branch's rolling contact gave
   a lock and no store. It is the same hole seen from two sides (§4).

## 2. The transducer

**What is printed.** Axiom 2's constant $\xi_{topo} = e/\ell_{node} = 4.149\times10^{-7}$
C/m is "the substrate-native bridge between electrical and mechanical observables"
(Sources 1). Between the electron's one electrical port and its mechanical ports Volume 9
puts an ideal transformer (Sources 2), with the six-row table charge = $\xi$ × length,
current = $\xi$ × speed, voltage = force / $\xi$, and so on (Sources 5). Status, in its
words: ratified, and "SOLID means the node is canonical, not that it derives anything"
(Sources 3); "it transduces units losslessly but does not supply a derived coupling
mechanism" (Sources 4).

**Checked** (*standard*; arithmetic). The table is the force-as-voltage analogy with a
turns ratio $\xi$. With it 511 kV becomes $511\,\text{kV}\times\xi = 0.2120$ N, which is
$m_ec^2/\ell_{node}$; the charge $e$ becomes the length $\ell_{node}$; and
$\hbar/e^2 = 4108\ \Omega$ becomes $\xi^2\hbar/e^2 = m_ec/\ell_{node} = 7.07\times10^{-10}$
kg/s. So it renames the electron's own scales and adds no number. A transformer of this
kind stores nothing and loses nothing; it cannot hold or choose a state.

**The one mechanism reading** (*corpus*). "Mechanically separating two uncharged plates by
displacement $x$ generates topological charge $Q = \xi_{topo}\cdot x$" (Sources 6): 0.415 pC
a micron, the same at any gap and for any material, and a zero reading "falsifies the
Axiom 2 topo-kinematic-isomorphism identity directly" (Sources 7). Measurement pending
(Sources 8). The corpus's computed search for a derived instance of this pumping returned
zero: "No derived-mechanism instance emerged" (Sources 9).

**Against what is measured** (*mine*; documented under Rule 10; his to rule). A Kelvin
probe is two plates, one vibrating, with a current meter: the apparatus of this test, run
continuously. *Standard* (retrieved today, Pina-Galan 2019, arXiv 1907.07465): its current
is $(V_{CPD} + V_b)\,dC/dt$, so it vanishes when the backing voltage cancels the contact
potential, whatever the gap or the stroke. A charge $\xi x$ would add a current $\xi\,dx/dt$
that no backing voltage multiplies. The null would then sit at a voltage shifted by
$\xi g^2/(\varepsilon_0 A)$: for plates of 1 cm² that is 4.7 V at a gap of 0.1 mm and 117 V
at 0.5 mm, growing as the gap squared. Kelvin probes read contact potentials repeatably to
millivolts with no such dependence on gap (*from memory, not retrieved today*). The corpus
lists the Kelvin-probe effect only as a background of about a fifth of the signal
(Sources 10), and does not use the instrument's own null as existing data. If this is right,
the reading of $Q = \xi x$ as a mechanism between plates is excluded by three orders or
more, and the dictionary reading is untouched.

## 3. The memristor, and his "before and after"

**What is printed.** Volume 9 has two paragraphs, both on one open fork
(Sources 14, 15). The home is Volume 4. There the name is defined as "a circuit element
whose resistance is a function of the cumulative charge that has passed through it"
(Sources 11), and the equation given is a first-order lag of the kernel $S$ toward its
equilibrium (Sources 12), with time $\ell_{node}/c = 1.288\times10^{-21}$ s. The equilibrium
depends on the present drive only (Sources 13).

**Checked** (*standard*, from memory: Chua 1971; Chua and Kang 1976).
- A memristor's state is the charge that has passed. It holds that state with the drive
  off. But it is a resistor: it stores no energy and turns into heat whatever passes.
- The corpus's equation is a different thing: a lag. Its state returns to the rest value
  within $10^{-21}$ s of the drive stopping. It does not record cumulative charge, so it
  does not meet the corpus's own definition two lines above it (*mine*).
- So neither is a candidate for what keeps an electron: one forgets, the other leaks.

**The corpus already has his before and after.** *Corpus*, ratified by Grant 2026-07-17:
PRODUCT, "Does a state survive with the drive off?", is lossless and needs nothing to
maintain it; TRANSITION, the crossing, may carry an arrow, "licensed only from counting"
(Sources 16, 17). It adds that a loop in a plot does not by itself mean loss (Sources 19).
And it records the gap plainly: for retention, "every attempt so far is an IMPOSED-LATCH"
(Sources 18); freeze-in of a bare loop was ruled refuted as stated, lasting about three
periods (Sources 20).

**Against this branch** (*mine*). The two cage results are the two halves of that split
with nothing joining them. The rule "neighbours agree" is a spring: it gives a pattern an
energy and lets it relax, so it is a store with no product. Rolling contact is a
constraint: the pattern put on a locked cage stays for ever and costs nothing, so it is a
product with no store and no transition. The lossless device that has both is a closed
loop holding a whole number of turns, which changes only by one whole step at one place
(*standard*: the trapped flux of a superconducting ring). In the corpus's dictionary a
slip is a length and a length is a charge (Sources 5), so the count of whole-step slips at
a contact is exactly the state a memristor is defined to carry, without the loss. That is
how the paper step now starting is posed: the transition is one contact re-seating by one
step, the product is the wound-in strain the lock then keeps.

## 4. The element at a contact, and where energy is stored

**What is printed.** Volume 9 has no law for two spheres in contact. Its element is the
bond, a length of matched line with delay $\ell_{node}/c$ (Sources 27), and its cell has
"seven kinematic modes in total" (Sources 21): three shifts read as a capacitor, three turns
read as a flywheel, one breathing. Shift and turn are joined by a conservative coupling
(Sources 28); turn and breathing are not joined at all (Sources 29). The electron's rest
mass is "the DC energy stored" at its operating point (Sources 33).

**Checked against this branch** (*mine*). The first medium's contact law,
$\Delta = u_j - u_i - \tfrac d2(\theta_i+\theta_j)\times n$, is the same joining of shift
and turn, written for one contact. So on "roll, agree or both" Volume 9 is nearer to
both: a bond that stores in shift and in turn, with rolling as the link between them. It
does not choose, and it has no statement that a contact re-seats.

**The lock.** Volume 9's own verdict on a held (2,3) is negative so far: "No (2,3) knot
self-assembles", and "Energize-without-lock ⇒ no conserved (2,3)" (Sources 31, 30). The
persistence it claims for the electron is by its own label a consistency check: with the
port to light closed nothing can leave (Sources 41). That is the same kind of statement as
"a locked cage keeps any pattern": true, and it selects nothing.

## 5. Ports and network equations

**How many ports.**
- A node: "every cell has exactly four, always" (Sources 23), each carrying one travelling
  wave (Sources 22). The corpus's own leaf on node scattering works the srs net with three
  (Sources 24). This branch's net has three. Two counts are in print; his to rule which
  the data sheet means.
- The electron: "one external EM carrier port plus two confined mechanical ports"
  (Sources 32): light (matched, nothing reflected), charge (shear, closed) and mass (bulk,
  closed). Since August the boundary is printed with four channels (Sources 34), the fourth
  being the turning channel, which "is unwalled" there (Sources 35) on one side of an open
  fork (Sources 36).

**The equations printed** (forms, all standard network theory):
- reflection at any step in impedance, $\Gamma = (Z_2 - Z_1)/(Z_2 + Z_1)$ (Sources 26), and
  power through, $T^2 = 1 - \Gamma^2$;
- a bond as a line, with the usual two-by-two matrix (Sources 27), and a chain of them with
  $\omega(q) = (2c/\ell_{node})\,|\sin(q\ell_{node}/2)|$;
- a node of $n$ ports, $S_n = (2/n)J - I$: one common motion returned unchanged and
  $n-1$ differential ones returned reversed (Sources 25);
- the electron as a one-port (light) and a two-port (mass, charge), the two-port's
  off-diagonal terms being the coupling of mass to charge, joined to the one-port by the
  transformer of §2.

**What Volume 9 says of their standing.** The coupling of mass to charge exists as a
lossless exchange but is the reciprocal kind, "not a one-way router", and its size is put
in by hand (Sources 43). "The joint dynamical locus ... tested NEGATIVE" (Sources 42). The
target, the electron's sharpness from the channel impedances, "is NOT achieved"
(Sources 45, 44). And the three-channel formula itself carries a dated note: "it is no
longer live canon", needing re-derivation (Sources 46). So the coupled equations he
expects are in Volume 9 as a drawn network with its matrices; they are not yet a set that
closes on an electron.

## 6. What a locked region does to waves that reach it

*Standard.* In the dictionary of §2 force is voltage and speed is current. A place where
nothing can move passes no current: an open circuit. A short is a place that offers no
force: a store that has given way. Each reflects everything, with opposite sign for a
given quantity.

*Corpus.* Volume 9's wall is the second kind, impedance falling to zero where the kernel
collapses (Sources 39), though another leaf prints the impedance rising there (Sources 40).
Volume 9 now carries a declaration, under a ruling of Grant's of 2026-08-04, that says how
to read this: only total reflection is forced (Sources 38), and the sign depends on the
reference plane, on which branch the grading loads, and on an open fork (Sources 37). It
also prints that turning is not stopped at that wall (Sources 35).

*This branch* (*mine*). The rolling lock is the first kind: turning is blocked. A wave
carried by turning that meets it is sent back whole, reversed in the turn, as at any fixed
end. It has not been computed here, and the srs net as built cannot contain such a cage.
So his "excluding anything from penetrating" holds for whatever the wall blocks, in either
picture; and the two pictures block opposite things. The corpus's wall stops strain and
lets turning through; the rolling lock stops turning. His typed words of 02:39Z, "The
electron wave pattern should cause short circuit/ gamma of -1", name the corpus's kind. On
the reading where the density stays constant, that kind goes with his ruling that waves
slow under strain: speed falling to nothing takes the impedance with it.

## 7. For Grant

1. Whether $Q = \xi x$ is a dictionary only, or also a claim about plates. Volume 9
   prints both; §2 is the check on the second.
2. Whether the electron's boundary is a place where the store gives way (a short, his
   words of 02:39Z) or a place where motion is blocked (a lock). They are opposite ends.
3. Whether "before and after" for the cage step is to be read as §3 has it: one contact
   re-seating by one whole step, the lock keeping what it leaves.
4. Four ports a node or three.

## Sources

Volume 9 and the leaves it points to, as they stand on this branch's base.

- `manuscript/vol_9_vacuum_datasheet/chapters/01_general_description.tex`:47: "is the substrate-native bridge between electrical and mechanical observables (Axiom~2)"
- `manuscript/vol_9_vacuum_datasheet/chapters/13_application_examples.tex`:182: "realized as an ideal transformer (turns-ratio scaling), not a direct wire and not a gyrator"
- same file :182: "SOLID means the node is canonical, not that it derives anything"
- same file :189: "it transduces units losslessly but does not supply a derived coupling \emph{mechanism}"
- `manuscript/ave-kb/common/vocabulary-register.md`:438: "$Q=\xi x,\ I=\xi v,\ V=\xi^{-1}F,\ L=\xi^{-2}m,\ C=\xi^{2}\kappa,\ R=\xi^{-2}\eta$"
- `manuscript/vol_9_vacuum_datasheet/chapters/15_falsification_tests.tex`:100: "Mechanically separating two uncharged plates by displacement $x$ generates topological charge $Q = \xi_{topo} \cdot x$"
- same file :104: "falsifies the Axiom 2 topo-kinematic-isomorphism identity directly"
- same file :108: "KiCad design + bench specification in progress; measurement pending."
- `manuscript/ave-kb/common/vocabulary-register.md`:445: "No derived-mechanism instance emerged"
- `manuscript/ave-kb/vol4/falsification/ch11-experimental-bench-falsification/project-cleave-01.md`:84: "CPD / moving-Kelvin-probe (~21%-of-floor, itself polarity-odd)"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/nonlinear-vacuum-capacitance.md`:58: "a circuit element whose resistance is a function of the cumulative charge that has passed through it"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/tau-relax-derivation.md`:78: "$$\frac{dS}{dt} = \frac{S_{\text{eq}}(r(t)) - S(t)}{\tau_{\text{relax}}}$$"
- `manuscript/ave-kb/common/substrate-hysteresis-index.md`:24: "The smooth Axiom-4 kernel $S_{\text{eq}}(r) = \sqrt{1 - r^2}$ depends on $r^2 = (A/A_c)^2$ only"
- `manuscript/vol_9_vacuum_datasheet/chapters/05_ac_electrical_characteristics.tex`:602: "is \textbf{not banked as dissipative} in load-bearing prose either way"
- same file :605: "the datum is \textbf{THREE-WAY DEGENERATE}"
- `manuscript/ave-kb/common/retention-transition-split.md`:15: "Does a state survive with the **drive off**?"
- same file :16: "An arrow here is **licensed only from counting**"
- same file :75: "every attempt so far is an IMPOSED-LATCH"
- same file :67: "loop area ≠ dissipation"
- `manuscript/ave-kb/common/substrate-hysteresis-index.md`:64: "persistence RULED REFUTED-AS-STATED for BARE ω-loops"
- `manuscript/vol_9_vacuum_datasheet/chapters/03_pin_port_configuration.tex`:45: "seven kinematic modes in total"
- same file :98: "Each bond-port carries \textbf{exactly one independent traveling-wave amplitude}"
- same file :112: "every cell has exactly four, always"
- `manuscript/ave-kb/vol9/ch3-pin-port-configuration/node-scattering-multiplicity.md`:5: "srs deg-3 = 192 DOF vs diamond deg-4 = 64 DOF"
- same file :57: "-1\ (\times (n-1),\ \text{differential})"
- `manuscript/vol_9_vacuum_datasheet/chapters/03_pin_port_configuration.tex`:23: "\Gamma = \frac{Z_2 - Z_1}{Z_2 + Z_1}"
- `manuscript/vol_9_vacuum_datasheet/chapters/03a_device_circuit_models.tex`:218: "$\mathrm{ABCD}_{\mathrm{line}}(\theta)=\bigl[\begin{smallmatrix}\cos\theta & jZ_0\sin\theta\\ j\sin\theta/Z_0 & \cos\theta\end{smallmatrix}\bigr]$"
- `manuscript/vol_9_vacuum_datasheet/chapters/03_pin_port_configuration.tex`:130: "Faraday / Cosserat $\sigma^A$ (conservative)$^a$ & $\kappa_{chiral}"
- same file :144: "A pure microrotational ($\omega$) drive sources \emph{no} volumetric / port-voltage ($V_{inc}$) response"
- same file :148: "Energize-without-lock $\Rightarrow$ no conserved $(2,3)$"
- same file :147: "No $(2,3)$ knot self-assembles from a pure-handedness static template"
- `manuscript/vol_9_vacuum_datasheet/chapters/03a_device_circuit_models.tex`:35: "The electron is one external EM carrier port plus two confined mechanical ports"
- `manuscript/vol_9_vacuum_datasheet/chapters/07_saturation_characteristics.tex`:68: "rest-mass $=$ the DC energy stored there"
- `manuscript/vol_9_vacuum_datasheet/chapters/03a_device_circuit_models.tex`:72: "this port renders three channels, and the saturation boundary has four"
- same file :72: "at that boundary the fourth channel is \textbf{unwalled}"
- same file :72: "holds on the \textbf{separate-kernel} ($L^\infty$-across-grades) member of an \emph{open} fork"
- same file :81: "\paragraph{Sign-relativity declaration, worked for $\Gamma_{\mathrm{bulk}}$"
- same file :82: "\textbf{Axiom~3 forces only $|\Gamma| = 1$"
- `manuscript/vol_9_vacuum_datasheet/chapters/03_pin_port_configuration.tex`:213: "the transverse-$T_2$ self-trap route $Z_{eff} = \sqrt{S}\,Z_0 \to 0$"
- `manuscript/ave-kb/common/substrate-hysteresis-index.md`:54: "Op14 dynamic impedance $Z_{\text{eff}}(r) = Z_0/\sqrt{S(r)}$"
- `manuscript/vol_9_vacuum_datasheet/chapters/03a_device_circuit_models.tex`:136: "With the EM radiative port closed the operator is Hermitian"
- same file :148: "the joint dynamical locus (a coupled bound mode / a phase-space orbit carrying the charge) tested NEGATIVE"
- same file :155: "it \emph{is} the reciprocal optical-activity \textbf{gyrator}, not a one-way router"
- same file :138: "the open item is the coupled-network $Q$ targeting the \emph{observed} electron $Q$ (not $137$)"
- `manuscript/ave-kb/vol9/ch3-pin-port-configuration/device-circuit-models.md`:205: "That target is **NOT achieved**"
- `manuscript/vol_9_vacuum_datasheet/chapters/03a_device_circuit_models.tex`:237: "stamped in place; it is no longer live canon"

Published: L. Chua, "Memristor, the missing circuit element", IEEE Transactions on Circuit
Theory 18, 507 (1971), and L. Chua and S. M. Kang, Proceedings of the IEEE 64, 209 (1976),
both from memory, not retrieved today. E. A. Pina-Galan, "Mathematical analysis of the
operation of a scanning Kelvin probe", arXiv 1907.07465 (2019), retrieved today.
