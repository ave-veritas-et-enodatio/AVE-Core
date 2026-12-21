# Is the voxel pitch $\ell_{node}$? Kill tests for node-locked matter — INVESTIGATION NOTE

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper investigation, walk-level. No driver, no engine run, no KB or manuscript
edit, no claim minted, no status changed. Not a lane result: nothing here is frozen or
pre-registered, and promoting any of it needs its own frozen prereg with the outside numbers
re-retrieved from source.

**Commissioned by:** Grant, 2026-12-21, on the voxel-pitch question: *"we need to determine how to
calculate this or calibrate, either path needs justification and a search for a binary kill
test"*.

**Three tasks.** (a) Work the fast-electron (LEP) test on paper and look for a corpus rebuttal.
(b) Check whether the justification of $\ell_{node}$ has the hard-sphere loop-geometry
inconsistency. (c) Look for other binary kill tests.

**Provenance of every statement below is one of three kinds, and each is labelled.** *Corpus*: a
quote or paraphrase with a path and line, read at `73e324b5ab`. *Measured*: an outside
measurement, with the source in §7. *Mine*: arithmetic or an argument made in this note. Mine is
un-audited.

---

## 0. Verdict, one screen

1. **The fast-electron test kills "pitch $=\ell_{node}$ with matter locked to nodes", and the
   corpus has no rebuttal.** The corpus does not merely lack a defence. It states the effect as
   its own prediction for matter (§1, claims C3 and C4), measured the band edge where the effect
   becomes total (C5), and has never set that prediction against electron data. The numbers: the
   prediction says an electron's speed falls to zero at a momentum of about 3 to 4.4 $m_ec$,
   which is a kinetic energy of about 1.2 to 1.8 MeV. Electrons were timed at 15 MeV in 1964, and
   LEP ran at 104.5 GeV, about 50,000 times past that edge (§2).
2. **This is the same argument the corpus already accepted for light.** In June the lattice
   photon at this pitch was declared falsified by GeV to TeV photons, and the photon was moved to
   the continuum (C2). The matter half of that split was kept without running the same test on
   it.
3. **The loop-geometry inconsistency is real, and the corpus already carries it as an open fork
   routed to Grant** (§3). It moves the implied pitch by a factor of $\pi$ and the loop size by
   up to $2\pi$. It does not rescue the pitch: on every arm the electron loop is shorter than the
   lattice's own shortest closed ring.
4. **Three more kill tests need no accelerator** (§4): the proton is 459 times smaller than one
   pitch; a node-locked electron would shift the hydrogen 2S–2P interval by about ten times the
   whole observed Lamb shift, with the wrong sign; and a node-locked electron's speed at half an
   MeV comes out a quarter to a half below the measured one.
5. **What survives** (§5). $\ell_{node}=\hbar/(m_ec)$ is safe as the electron's own length. As
   the grain size of matter it is excluded. If there is a grain, matter alone puts it below about
   $10^{-20}$ m.

---

## 1. The claim under test, in the corpus's own words

| # | Corpus statement | Where |
|---|---|---|
| C1 | The lattice has a rest frame, identified with the CMB frame. | `manuscript/ave-kb/vol1/dynamics/ch4-continuum-electrodynamics/preferred-frame-and-emergent-lorentz.md`:10, :32 |
| C2 | *"The discrete K4 lattice is the **matter** substrate: **matter = saturation locked to nodes** (the standing entrained structure, smallest = electron)."* The lattice photon was *"FALSIFIED by its own derivation … excluded by 10.6–13.3 OOM"*. | `research/2026-06-15_weak-c-photon-continuum_prereg.md`:25-27, :37-43 |
| C3 | *"The zone-edge group-velocity bending $v_g = c \cdot \cos(k\ell/2)$ is a genuine **lattice-mode** property — but it governs **matter carriers** (which ARE lattice-locked …). That prediction **survives for matter**, not for free light."* | `preferred-frame-and-emergent-lorentz.md`:104 |
| C4 | *"A **matter** carrier IS lattice-locked, so it keeps the zone-edge $(q\ell_{node})^2$ term."* | `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/k4-bloch-dispersion-quartic.md`:139 |
| C5 | On the chiral srs net the band *"tops out ($\omega$ maximal, group velocity $d\omega/dk \to 0$) at $k = 4.4429$ rad/$\ell_{node}$ $= \sqrt2\cdot\pi/\ell_{node}$"*. | `research/2026-06-16_k4-zone-edge-nyquist-settle_result.md`:16, :45, :53 |
| C6 | The electron's matter wave has $\omega^2 = c^2k^2 + \omega_C^2$ and $k = m_ev/\hbar$, *"derived from a massive soliton (Axiom 4) propagating through the lattice (Axiom 1)"*; and $\ell_{node}$ *"is the lattice spatial cutoff"*. | `manuscript/ave-kb/vol2/quantum-orbitals/ch07-quantum-mechanics/de-broglie-standing-wave.md`:183-195, :155 |
| C7 | A node has six degrees of freedom. The genuine srs band problem is 24 by 24. | `manuscript/ave-kb/CLAUDE.md`:70; `k4-bloch-dispersion-quartic.md`:114 |
| C8 | $\ell_{node} \equiv \hbar/(m_ec)$, definitional. | `src/ave/core/constants.py`:291-293; `manuscript/ave-kb/common/form-deriving-value-importing.md`:89 |

Call the conjunction of C1, C2 and C8 **the hypothesis H**: there is a lattice at rest in one
frame, its pitch is $\ell_{node}$, and matter is a pattern carried by the node variables.

---

## 2. Task (a): the fast-electron test

### 2.1 One line of kinematics (mine)

Because $\ell_{node}$ *is* the electron's reduced Compton wavelength (C8), an electron of
momentum $p$ has, in the lattice frame,

$$k\,\ell_{node} \;=\; \frac{p}{\hbar}\cdot\frac{\hbar}{m_ec} \;=\; \frac{p}{m_ec} \;=\; \gamma\beta .$$

The lattice variable the corpus expands in, $q\,\ell_{node}$, is the electron's $\gamma\beta$. No
model enters. For light, $q\,\ell_{node}$ is tiny at optical wavelengths, which is why the photon
tests looked safe for so long. For an electron it reaches 1 at 212 keV of kinetic energy.

### 2.2 What H then predicts (four strands; mine unless marked)

**Strand 1, sampling.** A pattern defined by values on nodes cannot hold a wave shorter than two
node spacings. Wavenumbers $k$ and $k+G$ are the same node pattern. So H allows $k\,\ell_{node}$
only up to an edge of order $\pi$. The corpus measured the edge on its own lattice at
$\sqrt2\,\pi = 4.44$ along one axis (C5) and quotes $\pi$ elsewhere (C3). Counting nodes on the
srs net (bond $\ell_{node}$, eight nodes per cubic cell of side $2\sqrt2\,\ell_{node}$) gives an
equal-volume sphere of radius $2.76/\ell_{node}$. Putting $\gamma\beta$ equal to each:

| Edge used | $\gamma\beta$ | $\gamma$ | Total energy | Kinetic energy |
|---|---|---|---|---|
| srs node-count sphere | 2.76 | 2.93 | 1.50 MeV | 0.99 MeV |
| $\pi$ (C3) | 3.14 | 3.30 | 1.69 MeV | 1.17 MeV |
| $\sqrt2\,\pi$ (C5, measured) | 4.44 | 4.55 | 2.33 MeV | 1.82 MeV |

Under H no electron state exists beyond the edge. That is "$\gamma$ of a few", as posed.

**Strand 2, speed.** At the edge the group velocity is zero (C3, C5). Relativity says the
electron's speed there is $0.95c$ to $0.98c$. Well before the edge the two already disagree. For
the simplest massive lattice band, $\omega^2 = \omega_C^2 + (2c/\ell)^2\sin^2(k\ell/2)$, the group
velocity is $c\,\sin(k\ell)/\sqrt{1+4\sin^2(k\ell/2)}$. At $k\ell = 1$ that is $0.607c$ against the
relativistic $0.707c$, a 14% shortfall at 212 keV. At 0.5 MeV of kinetic energy it gives $0.45c$
against $0.863c$, and that single band ends at 0.63 MeV. The exact band shape is
lattice-specific. The zero at the edge is not.

**Strand 3, band count.** Six degrees of freedom on four nodes per primitive cell is 24 bands
(C7). Each band is a continuous function on a closed zone, so each is bounded. H therefore has a
highest frequency, of order a few $\omega_C$. The corpus's own matter wave (C6) needs
$\omega = \gamma\,\omega_C$. The same clash appears in time: `constants.py`:297-300 calls
$\omega_C$ *"the TEMPORAL cutoff"*, and by C6 every moving electron has $\omega > \omega_C$.

**Strand 4, the amplitude cap.** Axiom 4 caps field amplitude in the lattice frame. A boosted
pattern's transverse fields grow by $\gamma$ in that frame. A pattern at the cap at rest cannot
be boosted without exceeding it. In energy terms: one cell at $V_{snap}$ holds
$\tfrac12 C_{cell}V_{snap}^2 = m_ec^2/(8\pi\alpha) = 5.45\,m_ec^2$ (`constants.py`:496 with the
cell capacitance at :309), so a 104.5 GeV node-locked object needs at least 37,000 cells,
a block 33 cells wide that grows with energy. Relativity says it shrinks with energy, and LEP
resolved $\hbar c/\sqrt s = 9\times10^{-19}$ m. The frame-dependence of the saturation kernel is
already a recognised open question (`research/2026-07-08_p6-frame-boost-dependence_prereg_FROZEN.md`).
This strand rests on reading Axiom 4 as a per-cell cap and is the least secure of the four.

### 2.3 The Lorentz-contraction form of the same statement (mine)

The corpus endorses the constructive route to relativity: a moving body is physically contracted
(`manuscript/ave-kb/common/the-abandoned-interior.md`:142, :157). The electron's rest size is
between $0.64\,\ell_{node}$ and $3\,\ell_{node}$ across, depending on the geometry arm (§3). Moving at
$\gamma$ it must be $1/\gamma$ of that along its motion. Node values cannot hold a feature
narrower than about two pitches. On the smallest arm the pattern is already under that limit at
rest. On the largest arm contraction fails by $\gamma \approx 1.5$. At LEP the contracted length
is $\ell_{node}/\gamma = 1.9\times10^{-18}$ m, about 1/200,000 of one pitch.

### 2.4 What is observed (measured; sources in §7)

| Measurement | $\gamma\beta = k\,\ell_{node}$ | Against the edge ($\pi$ to $\sqrt2\pi$) | Result |
|---|---|---|---|
| Rogers et al. 1940, $\beta$ up to 0.75 | up to 1.1 | below | relativistic momentum to 1% |
| Bertozzi 1964, kinetic energy 0.5 to 15 MeV, time of flight over 8.4 m | 1.7 to 30 | spans it; the 15 MeV point is 6.8 to 9.7 times past | speeds follow relativity (errors about 10%) and approach $c$ |
| Meyer et al. 1963, $\beta$ = 0.987 to 0.990 | 6.1 to 7.0 | 1.4 to 2.2 times past | relativity to $3.7\times10^{-4}$ |
| SLAC 1973–74, 11 to 20.5 GeV, timed against light | 22,000 to 40,000 | about $10^4$ times past | no difference from light |
| LEP 2000, 104.5 GeV | 204,500 | 46,000 to 65,000 times past | no vacuum Cherenkov loss; synchrotron loss as relativity predicts; limits $10^{-11}$ and $5\times10^{-15}$ on any electron–light speed difference |
| H.E.S.S. 2024, electron candidates to 40 TeV | $7.8\times10^{7}$ | $1.8$ to $2.5\times10^{7}$ times past | they arrive |

H predicts no electron above about 1.2 to 1.8 MeV of kinetic energy and a speed falling to zero
on the way there. Every row from Bertozzi down contradicts that. **H is excluded.** By Rule 10
the measurement stands and the corpus statements C3 and C4 are the ones in conflict with it.

### 2.5 The ways out, and what each one costs

Each of these gives up one leg of H. None is a mechanism I am proposing.

| Way out | Gives up | Cost |
|---|---|---|
| **W1. Matter is not locked to nodes.** The field is continuous below $\ell_{node}$; the lattice only samples it. | C2's matter clause, C3, C4 | This is Grant's 2026-05-15 reading (*"the springs are continuous"*; `continuous-springs-reframing.md`:10, :52; `cosserat_field_3d.py`:38-40). But that leaf still says $\ell_{node}$ *"sets the Nyquist cutoff for the continuous-stress field's spatial bandwidth"*. A field band-limited at $\pi/\ell_{node}$ is, by the sampling theorem, the same object as the lattice, and fails §2.2 identically. To pass, the bandwidth limit has to go too. Then nothing at $\ell_{node}$ is a grain, and every argument that leans on a grain needs a new footing: the tube-thickness floor (`electron-unknot.md`:57-59), the Derrick bypass (`03_neutrino_sector.tex`:37), the eddy cutoff (`kolmogorov_cutoff.py`:15), and the lattice-not-continuum framing (`docs/framing_and_presentation.md`:144). |
| **W2. The grain is far smaller than $\ell_{node}$**, and $\ell_{node}$ is the size of the electron pattern, which then spans very many voxels. | C8 as a statement about pitch | A new length that nothing measures yet. Only upper bounds exist (§5). |
| **W3. The lattice has no rest frame.** | C1 | A regular crystal cannot look the same to all moving observers. Contradicts canon as written. |

W1 and W2 both end at the same place for the electron: $\ell_{node}$ is the electron's length,
not the vacuum's grain. They differ on whether a finer grain exists at all.

### 2.6 Search for a rebuttal in the corpus

Searched all tracked `.md`, `.tex`, `.py` and `.yaml` outside `research/_archive` for Lorentz
contraction, LEP, boosts, moving cages and solitons, ultra-relativistic, Nyquist, pinning, and
sub-pitch language. What exists:

- **The corpus's own coverage audit says there is no derivation.** *"Lorentz length contraction …
  zero AVE-specific derivation … GAP — rides imported $\gamma$"*
  (`research/2026-06-17_electron-coverage-matrix.md`:60), and for the moving electron's
  dispersion, *"ZERO boost/moving-cage tests exist"* (same file, :48, :96).
- **The saturation-backlog sketch** (`research/2026-05-18_cosserat-lagrangian-engine-full-picture.md`:59-62)
  sets an amplitude equal to $v/c$ and reads $1/\gamma$ off the kernel $\sqrt{1-A^2}$. It gives
  the shape of $\gamma$. It does not say how a one-cell pattern is rendered at 1/200,000 of a
  cell. The later coverage audit above did not credit it as a derivation. Its parent, Q-G24,
  lives in the AVE-QED repository, which this session cannot read. If a sub-pitch argument exists
  anywhere, that is the one place I could not check.
- **The compositeness defence** (`research/2026-07-03_compositeness-defense-gate0_prereg.md`;
  `_orchestration/open-items/2026-07-03-collider-compositeness-gap.md`) is about what a hard
  probe sees of a static extended electron. It does not address how the lattice carries the
  electron itself at $\gamma = 2\times10^5$. Its charge channel is still open.
- **The Lorentz-compliance arc** (`_orchestration/2026-08-04_lorentz-compliance-arc-brief.md`)
  lists five kill tests. LC-3 is dispersion of light. LC-5 is the static form factor. None is
  the matter-carrier band-edge test. This note's test would be a sixth.
- **Engine evidence points the same way.** The one moving-cage run found the cage *"does NOT
  cleanly transport the interior energy"*, carry fraction about 2.37 against 1 for clean
  transport (`research/2026-07-20_constituent-cage-ensemble_result.md`:81).

No rebuttal found. The nearest thing to one is W1, and as written it does not escape.

> **Addendum, 2026-12-21 (after the site sweep; the text above is left as written).** The search
> above missed one corpus line that belongs here. The corpus exempts the *interior* of a bounded
> soliton from the Nyquist edge: *"Interior eigenmodes are not lattice-Nyquist-constrained"*
> (`manuscript/ave-kb/common/boundary-observables-m-q-j.md`:100; claim `clm-sjjvhf`, Grant
> 2026-05-14, confidence 0.60). Its example is the electron's interior at
> $k \approx 6.36/\ell_{node}$, past the measured edge. Its scope line keeps the edge for anything
> that moves through the lattice: *"modes that do propagate through the K4 lattice remain
> Nyquist-constrained"* (`manuscript/ave-kb/common/claim-quality.md`:714). An electron in flight
> is carried from cell to cell, so by that scope line the exemption does not reach it, and C3 and
> C4 say so directly. **The verdict stands.** What changes is the sentence "No rebuttal found": the
> accurate statement is that the nearest corpus defence covers the electron at rest and, by its
> own wording, not the electron in motion. Whether the exemption could be extended to a moving
> wall is not argued anywhere in the corpus that I found, and I am not proposing it. The list of
> canon lines the 2026-12-21 ruling touches is in
> `research/2026-12-21_voxel-pitch-ruling-site-map_note.md`.

---

## 3. Task (b): the loop geometry behind $\ell_{node}$

**The line.** `manuscript/ave-kb/vol2/claim-quality.md`:12 gives the electron loop four numbers
at once: ropelength $2\pi$, tube diameter $d \equiv \ell_{node}$, circumference $\ell_{node}$,
tube radius $\ell_{node}/(2\pi)$. Line :17 calls the result *"**forced**, not chosen"* by
*"Axiom 1's hard-sphere exclusion"*.

**The arithmetic (mine).** A diameter of $\ell_{node}$ is a radius of $\ell_{node}/2$, not
$\ell_{node}/(2\pi)$. A tube of radius $r$ cannot close into a loop of centreline radius less
than $r$, so its shortest loop is $2\pi r$. The four numbers split into self-consistent sets:

| Arm | Tube diameter | Loop circumference | Shape | Implied hard-sphere size |
|---|---|---|---|---|
| A, `electron-unknot.md`:13 | $\ell_{node}/\pi$ | $\ell_{node}$ | tightest loop, no hole | $\ell_{node}/\pi = 1.2\times10^{-13}$ m |
| B, `electron-unknot.md`:59 under the standard (radius) ropelength convention | $\ell_{node}$ | $\pi\,\ell_{node}$ | tightest loop, no hole | $\ell_{node}$ |
| C, `electron-unknot.md`:59 as its own parenthetical reads (diameter convention) | $\ell_{node}$ | $2\pi\,\ell_{node}$ | open hole | $\ell_{node}$ |

Arm A is the one the mass formula uses. Arm C is the one the compositeness work uses
(*"loop $2\pi\cdot\ell_{node} \approx 2.4$e-12 m"*, `research/2026-07-03_compositeness-defense-gate0_prereg.md`:23).

**Already flagged in the corpus.** This is not new. `common-mode-twist-ledger.md`:85, :228-237 and
:334 record it as *"ROUTED TO GRANT (OPEN): which tube geometry is the electron?"*, and
`research/2026-08-23_theta-route1-embedding-obstruction_result.md`:393-412, :496-506 adds that
the answer depends on which ropelength convention is meant. `vol2/claim-quality.md`:12 and :17
still state all four numbers together with no flag.

**What it does to the pitch justification (mine).**
1. *"Forced, not chosen"* does not hold while the fork is open. The implied hard-sphere size is
   $\ell_{node}$ or $\ell_{node}/\pi$ depending on the arm.
2. The mass formula cannot choose between arms. `claim-quality.md`:20 itself calls
   $T_{EM} = m_ec^2/\ell_{node}$ with $\ell_{node} = \hbar/(m_ec)$ *"a definitional couple, not a
   downstream prediction"*.
3. A second, separate problem. Line :17 says the loop is the shortest closed loop *"on a discrete
   lattice of pitch $\ell_{node}$"*. The shortest closed ring of the Axiom-1 lattice has ten bonds
   (`src/ave/topological/srs_dec.py`:132, `SRS_GIRTH = 10`), so it is $10\,\ell_{node}$ around
   (six bonds on the diamond stencil the engine uses, which only arm C reaches).
   On every arm the electron loop is shorter than the srs ring. It cannot run along lattice bonds. It is
   a curve drawn in the space between nodes, which assumes structure finer than the pitch and so
   contradicts "locked to nodes" before anything moves.

The inconsistency is real, it is $\pi$ in the pitch and up to $2\pi$ in the loop, and it does not
bear on §2: no factor of $\pi$ closes a gap of 50,000.

---

## 4. Task (c): other binary kill tests

### 4.1 The proton-size test (static; measured against corpus)

The proton's charge radius is 0.84075(64) fm. One pitch is 386.16 fm. The proton is
**1/459 of a pitch**. A pattern locked to nodes cannot have structure 459 times finer than the
node spacing. No motion is involved. The corpus already holds this as an open contradiction
routed to Grant: `02_baryon_sector.tex`:41 says the proton *"spans multiple fundamental nodes"*
while `semiconductor_binding_engine.py`:68 says *"the entire nucleus exists inside a single
saturated lattice node"* (`_orchestration/open-items/2026-06-08-proton-node-span.md`). Measurement
decides it against "spans multiple nodes" at this pitch. The other reading puts all of nuclear
physics inside one node, which means the node has interior structure, which is W1.

### 4.2 The hydrogen 2S–2P test (tabletop; mine, model-dependent in its coefficient)

If the electron's kinetic energy carries the lattice term C4 asserts, then
$E_{kin} = (p^2/2m)\,[1 - c_2\,(p\,\ell_{node}/\hbar)^2]$, which adds
$\delta H = -c_2\,p^4/(2m^3c^2)$. This has the same form as the ordinary relativistic kinetic
correction and is $4c_2$ times its size. The simplest lattice band gives $c_2 = 1/12$. The
corpus's own srs eigensolve gives a deviation of $10^{-3}$ at $k\ell = 0.08$
(`k4-bloch-dispersion-quartic.md`:133-134), which is $c_2 \approx 0.16$. With
$\langle p^4\rangle = (\alpha m c/n)^4\,[8n/(2l+1) - 3]$:

$$\delta E(2S) - \delta E(2P) \;=\; -\frac{c_2}{3}\,\alpha^4 m_ec^2 \;=\; -9.7\ \text{GHz at } c_2 = \tfrac1{12},\quad -18\ \text{GHz at } c_2 = 0.16 .$$

The measured interval is $+1057.8298(32)$ MHz. H adds a shift about ten times the whole Lamb
shift, of opposite sign, against a measurement good to 3 kHz. The coefficient depends on the
band; a soliton may differ from a linear wave. Nothing makes it zero, and it would have to be
about a millionth of its natural size.

### 4.3 The electron speed test (classroom; measured)

This is strand 2 of §2.2 read as its own test. At 0.5 MeV the simplest massive node-locked band
gives $0.45c$, and the corpus's own massless formula $c\cos(k\ell/2)$ at the same momentum gives
$0.66c$. Bertozzi measured a speed in agreement with the relativistic $0.863c$, with errors of
about 10%.

### 4.4 The grid-refinement test (simulation; **held**, needs Grant's GO)

Run one engine electron at grid spacing $\ell_{node}$, then one half, then one quarter. If the
results converge, the engine is solving a continuum problem and the lattice is not the physics.
If they do not, the engine electron depends on the grain and §2 applies to it directly. This is
the only test here that examines W1 from the inside. It is a simulation run and falls under the
G2 hold.

### 4.5 A test that cuts the other way

Any candidate value for a finer pitch has its own binary test: it must sit below every line of
the ladder in §5. A derived pitch $a^\ast$ also names where relativity would begin to fail for
electrons, at $\gamma \sim \ell_{node}/a^\ast$.

---

## 5. What this means for "calculate or calibrate"

**The ladder (mine).** Upper limits on a pitch $a$ that matter is locked to:

| Test | Requirement | $a$ must be below |
|---|---|---|
| Proton size | structure at 0.84 fm resolved | about $10^{-15}$ m |
| Hydrogen 2S–2P | added shift under about 10 kHz, $c_2 \approx 0.1$ | about $4\times10^{-16}$ m |
| LEP electrons exist | de Broglie wavelength at least two pitches | $6\times10^{-18}$ m |
| 40 TeV electron candidates exist | same | $1.6\times10^{-20}$ m |
| LEP speed limits, if the leading lattice term is quadratic | $\delta v/c$ below $6\times10^{-12}$, or $5\times10^{-15}$ | $10^{-23}$ m, or $4\times10^{-25}$ m |
| 13 TeV photons from GRB 221009A, only if light is also a lattice wave | LHAASO quadratic time-of-flight limit, $E_{QG,2} > 6\times10^{-8}\,E_{Pl}$ | about $10^{-27}$ m |

$\ell_{node}$ is $3.9\times10^{-13}$ m. It fails every line.

**Calibrate.** $\ell_{node} \equiv \hbar/(m_ec)$ is a calibration to the electron mass, and it
remains exactly that: the electron's length. What the data remove is the further statement that
this length is the vacuum's grain. No measurement sees a grain, so a pitch cannot be calibrated
today. It can only be bounded.

**Calculate.** With inputs $\{m_e, \alpha, G\}$ any length is $\ell_{node}$ times a pure number
built from $\alpha$ and $Gm_e^2/\hbar c$. To pass the matter lines of the ladder the number must
be below about $4\times10^{-8}$. The corpus has no derivation of such a number and I am not
proposing one.

**Or neither.** Under W1 there is no pitch to find. The test for that is §4.4.

---

## 6. For Grant's ruling

1. Is $\ell_{node}$ the electron's length only, with the "pitch" reading retired for matter?
   Rule 10 appears to force this. It would re-scope C3 and C4, which predict the excluded effect.
2. If so, which way: continuous field with no grain (W1), or a finer grain to be calculated (W2)?
3. The tube-geometry fork (§3) is still open and still Grant's.
4. GO or no-GO on the grid-refinement run (§4.4).

Nothing in this note edits canon. Each item above is a physics change to walk first.

---

## 7. Outside sources (re-retrieve before any of this is promoted)

- LEP top energy 104.5 GeV per beam, 209 GeV collision energy, Lorentz factor above 200,000:
  CERN LEP summary, <https://en.wikipedia.org/wiki/Large_Electron%E2%80%93Positron_Collider>.
- Hohensee, Lehnert, Phillips, Walsworth, *Phys. Rev. Lett.* **102**, 170402 (2009),
  <https://arxiv.org/abs/0904.2031>: no vacuum Cherenkov radiation from 104.5 GeV LEP electrons
  and stable 300 GeV Tevatron photons give
  $-5.8\times10^{-12} \le \tilde\kappa_{tr} - \tfrac43 c_e^{00} \le 1.2\times10^{-11}$.
- Altschul, *Phys. Rev. D* **80**, 091901 (2009), <https://arxiv.org/abs/0905.4346>: LEP
  synchrotron losses bound any isotropic speed-of-light deviation below $5\times10^{-15}$.
- Bertozzi, *Am. J. Phys.* **32**, 551 (1964); Rogers et al. (1940); Meyer et al. (1963); SLAC
  time-of-flight (1973, 1974): summarised at
  <https://en.wikipedia.org/wiki/Tests_of_relativistic_energy_and_momentum>.
- H.E.S.S. Collaboration, *Phys. Rev. Lett.* **133**, 221001 (2024),
  <https://arxiv.org/abs/2411.08189>: cosmic-ray electron candidates from 0.3 to 40 TeV.
- LHAASO Collaboration, *Phys. Rev. Lett.* **133**, 071501 (2024),
  <https://arxiv.org/abs/2402.06009>: quadratic Lorentz-violation scale above
  $6\times10^{-8}$ Planck energies from GRB 221009A.
- Bezginov et al., *Science* **365**, 1007 (2019): hydrogen $n=2$ Lamb shift 1057.8298(32) MHz.
- Proton charge radius 0.84075(64) fm, CODATA 2022 via <https://pdglive.lbl.gov/view/S016CR>.

**Cite discipline.** Every corpus path and line above was read in the working tree at
`73e324b5ab` on 2026-12-21. Numbers marked mine were computed by hand and re-checked with a
throwaway script that is not part of this branch; no engine code was imported or run.
