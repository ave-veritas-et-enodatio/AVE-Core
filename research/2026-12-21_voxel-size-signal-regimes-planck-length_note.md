# Voxel size, small and large signal, and the Planck length — HYPOTHESIS NOTE

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper analysis, hypothesis level. No driver, no engine run, no KB or manuscript
edit, no claim minted, no status changed. Nothing here is frozen.

**What this is.** Three questions Grant typed on 2026-12-21, each with the answer he was given
the same day and a check of that answer. **Nothing in this note is a ruling.** The answers are
suggestions put to him. They are recorded as hypotheses, each number rechecked here, with
additions marked.

**Labels.** *Grant*: his typed words. *Answer given*: the suggestion put to him, in summary.
*Checked*: my recomputation, with the verdict. *Added*: something this note adds. *Corpus*: a
quote with path and line, read at `73e324b5ab`. *Standard*, *Measured*, *Mine*: as in the other
notes on this branch.

---

## 0. One screen

1. **Voxel size.** The idea "the electron is the smallest lock of spheres" does not fix a voxel
   size by itself. If the lock's span is made equal to the electron's length, the sphere
   diameter is $1.7\times10^{-13}$ m, and that fails the fast-electron test by four orders of
   magnitude. Every size that passes the tests makes the lock at least 64,000 times smaller
   than $\ell_{node}$. Then $\ell_{node}$ is a length that belongs to the electron's energy, not
   to its lock, and a second problem appears (added here): a charge held in so small a lock
   carries a Coulomb field energy hundreds of times the electron's whole rest energy, unless
   the hardware softens it the way quantum electrodynamics does.
2. **Small and large signal.** The answer checks out and sharpens the charter. The three
   calibration constants cover the vacuum's small-signal slopes ($\alpha$), the response of its
   operating point ($G$), and the position of its knee ($m_e$). None of them says anything
   about the SHAPE of the response curve beyond the knee. A mass ratio is a statement about
   that shape. So the muon ratio is derivable only if the shape is fixed by the cell's
   geometry with no free parameter. A sphere contact has that property, which is the real case
   for treating voxels as spheres.
3. **Planck length.** It is a combination of the three constants and nothing more. Taking it
   as the grain costs no new input and passes every bound, and it is a hypothesis. Reading the
   grain count as primitive and $G$ as the output trades one number for another. The corpus
   already holds a third reading of the same number, as a property of the cosmic horizon, and
   states that the Planck scale is not fundamental.

## 1. "What is the size of the voxel if an electron is the strain pattern of the smallest number of spheres required to lock their boundary phase spaces together?"

**Answer given (summary).** If the four-sphere cluster's span equals $\ell_{node}$, the sphere
diameter is about $1.7\times10^{-13}$ m, which fails the fast-electron bound. With
$\alpha\ell_{node}$ in place of $\ell_{node}$ it is about $10^{-15}$ m, which also fails.
Otherwise $\ell_{node}$ is the turning wavelength and not the size, and the size is not fixed by
$m_e$. With only $\{m_e,\alpha,G\}$, the available lengths are
$\ell_{node}\,\alpha^a\alpha_G^b$. $\alpha^3\ell_{node} = 1.5\times10^{-19}$ m fails the
$1.6\times10^{-20}$ m bound. $\ell_{node}\sqrt{\alpha_G}$ is the Planck length and passes
everything.

**Checked: every number is right.** Four touching spheres of diameter $d$ in a tetrahedron fit
inside a ball of diameter $(1+\sqrt{3/2})\,d = 2.2247\,d$ (*standard* geometry). The bounds are
those banked on this branch: $6\times10^{-18}$ m from LEP electrons, $1.6\times10^{-20}$ m from
40 TeV electron candidates, about $10^{-27}$ m if light or the fastest protons also ride the
grain.

| Sphere diameter set by | $d$ | Verdict |
|---|---|---|
| lock span $= \ell_{node}$ | $1.74\times10^{-13}$ m | fails LEP by a factor 29,000 |
| lock span $= \alpha\ell_{node}$ (the classical electron radius) | $1.27\times10^{-15}$ m | fails |
| $d = \alpha^2\ell_{node}$ | $2.1\times10^{-17}$ m | fails LEP by 3.4 |
| $d = \alpha^3\ell_{node}$ | $1.5\times10^{-19}$ m | passes LEP, fails the 40 TeV bound |
| $d = \alpha^4\ell_{node}$ | $1.1\times10^{-21}$ m | passes the electron bounds, fails the $10^{-27}$ m bound |
| $d = \alpha^7\ell_{node}$ | $4.3\times10^{-28}$ m | the first power of $\alpha$ to pass everything |
| $d = \ell_{node}\sqrt{\alpha_G}$ (the Planck length) | $1.6\times10^{-35}$ m | passes everything |

The corpus's own core radius is the second row, and it fails:

- `manuscript/vol_1_foundations/chapters/01_fundamental_axioms.tex`:179: "($\alpha \equiv r_{core}/\ell_{node}$)"

**So the hypothesis, as stated, does not give a size.** $m_e$ fixes $\ell_{node}$. Nothing in
"smallest lock" connects $\ell_{node}$ to the sphere diameter except the assumption that the
lock is as big as the electron's length, and that assumption is the one the fast-electron test
removed.

**Added: two consequences of a small lock (mine).**

1. **$\ell_{node}$ is then an energy's length, not a size.** For any pattern of rest energy
   $E$, $\hbar c/E$ is a length. For the electron it is $\ell_{node}$. It is the length over
   which the pattern's phase turns, and it says nothing about how big the lock is. *Measured:*
   scattering finds no structure down to $2\times10^{-20}$ m, which agrees with a lock far
   smaller than $\ell_{node}$.
2. **The Coulomb energy problem.** *Standard, classical.* A charge $e$ confined within a
   diameter $d$ has electric field energy outside it of $\alpha\hbar c/2d$. That exceeds
   $m_ec^2$ for any $d$ below the classical electron radius, $2.8\times10^{-15}$ m.

   | $d$ | Field energy outside, in units of $m_ec^2$ |
   |---|---|
   | $6\times10^{-18}$ m | 235 |
   | $1.6\times10^{-20}$ m | 88,000 |
   | Planck length | $8.7\times10^{19}$ |

   So a four-sphere lock small enough to pass the tests carries, classically, a field energy
   far larger than the electron's whole mass. *Standard, from memory:* quantum electrodynamics
   removes this. With electron-positron pairs in the vacuum the self-energy grows only as the
   logarithm of the cutoff, $\delta m/m = (3\alpha/2\pi)\ln(\ell_{node}/d)$ (Weisskopf 1939),
   which is 18% even at the Planck length. A classical hardware model has no such softening
   unless it supplies one. This is the same open item as "core or no core" already put to
   Grant, now with numbers, and it is requirement D3 of the hardware note seen from another
   side.

**Kill test (paper).** For any proposed lock of diameter $d$, compute the energy of its field
outside $d$. If it exceeds $m_ec^2$, the proposal must show what cancels it.

## 2. "What does absolute vs relative and small vs large signal analysis imply here"

**Answer given (summary).** $\varepsilon_0$, $\mu_0$ and $Z_0$ are small-signal slopes at an
operating point. A particle is a large-signal object, so its mass needs the full nonlinear law.
The knee is the Schwinger field, $1.3\times10^{18}$ V/m, set by $m_e$ and $e$, and the first
curvature is the 7 to 4 ratio. The muon, at 207 times the electron's stored energy, cannot be a
small-signal mode of the lock; it must be a second large-signal, metastable solution. For
absolute against relative: only ratios are observable, so the grain is $N$, the number of voxels
per $\ell_{node}$. $N$ is above about $6\times10^4$, and about $2.4\times10^{22}$, or
$1/\sqrt{\alpha_G}$, if the grain is the Planck length.

**Checked: right, with one caution.**

- *Standard.* Small-signal parameters are the slopes of a device's law at its operating point.
  Large-signal behaviour is the whole curve. $\varepsilon_0$, $\mu_0$, $Z_0$ and $c$ are
  slopes. All light at ordinary strength probes only them.
- *Checked.* The Schwinger field is $m_e^2c^3/e\hbar = 1.3233\times10^{18}$ V/m. The corpus has
  the same number under another name: $V_{snap}/\ell_{node}$ is identically the Schwinger
  field, and its yield field is $\sqrt\alpha$ times that, $1.13\times10^{17}$ V/m.
  - `manuscript/common_equations/eq_calibration_constants.tex`:66: "V_{snap} = \frac{m_e c^2}{e} \approx 511.0\;\text{kV}"
- *Checked.* $N > 6.4\times10^4$ from LEP; $N = 1/\sqrt{\alpha_G} = 2.39\times10^{22}$ at the
  Planck length. With the stronger bounds, $N > 2.4\times10^7$ (40 TeV electrons) and
  $N > 4\times10^{14}$ (light on the grain).
- *The muon.* The argument holds: a small-signal mode is a small change to the state it rides
  on. An addition that stores 206 times the energy of the electron pattern is not a small
  change to it, so the linear description is not self-consistent. Caution: this shows the muon
  is not a small-signal mode of the ELECTRON's pattern. It does not show what the muon is.

**Added: where the three constants sit, and what that leaves uncovered (mine).**

| | Small signal (slopes at the operating point) | Large signal (the whole curve) |
|---|---|---|
| **Relative** (ratios, differences) | $\alpha$: the wave impedance against the resistance quantum | **every mass ratio, including the muon's** |
| **Absolute** (the operating point itself) | $G$: how the operating point shifts near mass; the common level is invisible locally | $m_e$: where the knee is |

The corpus already speaks this language for the lower-left box:

- `manuscript/ave-kb/CLAUDE.md`:366: "Source law: Substrate DC Bias — the substrate's DC operating point"

Three boxes hold the three characterizations. The fourth box holds no characterization at all,
and it is the one the charter's criterion lives in. In engineering terms: the small-signal
permeability of a magnetic material and its saturation field do not determine its
magnetization curve; the curve's shape has to be measured or derived (*standard*). So:

1. **The muon ratio is a statement about the shape of the vacuum's large-signal law.** The
   three constants do not contain that shape.
2. **Therefore the ratio is derivable only if the shape is fixed by geometry.** If the shape
   needs a parameter, the muon mass is effectively that parameter, and the criterion cannot be
   met. This is charter T3.4 stated as physics.
3. **This is the case for spheres.** A contact between two elastic spheres has a law of fixed
   shape, force proportional to compression to the power 3/2, with no adjustable exponent
   (*standard*, Hertz). A model built from sphere contacts is of the kind whose large-signal
   shape is fixed by geometry. Whether that shape gives 206.77 is the open calculation.
4. **The knee is a candidate for what $m_e$ measures.** The audit note asked which property of
   the material $m_e$ characterizes now that $\ell_{node}$ is not a grain. A response curve
   with a knee at field $E_k$ has an intrinsic length with no grain in it:
   $\sqrt{\hbar c/eE_k}$, which at the Schwinger field is exactly $\ell_{node}$ (*standard*
   identity). Caution: in quantum electrodynamics the knee exists because electrons exist. A
   hardware model would reverse that and say electrons have their mass because the knee is
   where it is. The identity cannot tell the two apart.
5. **One anchor for the curve is already known.** The first curvature of the vacuum's law is
   predicted by quantum electrodynamics: index shifts of 4 and 7 units of
   $(\alpha/90\pi)(E/E_S)^2$. Any candidate law must start with that curvature, in size as well
   as ratio. The corpus's present kernel does not. In magnitude its first curvature is larger
   by a factor of about $1.9\times10^5$ ($90\pi/28\alpha^2$; mine), apart from the sign that
   the 2026-12-21 ruling reversed. The corpus says the coefficient is of order one itself:
   - `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:100: "The AVE coefficient is O(1) against an un-suppressed yield field"

   That leaf's own comparison with laboratory limits was not reviewed for this note.

**A tension the two answers create together (added, mine).** If the grain is far smaller than
$\ell_{node}$, the knee at $1.3\times10^{18}$ V/m is not a property of a single cell. Take
$\hbar c/d$ as the natural energy of a cell of size $d$. A cell carrying the electron's energy is
then strained by only about $\sqrt{d/\ell_{node}}$ of its own natural scale, which is
$6\times10^{-12}$ at the Planck length. That is deep in the cell's
linear range, where nothing locks or saturates. So with a very small grain, either the knee is
a collective property of many cells, or the lock involves far more than four of them, or the
electron's energy is far below the lock's natural energy for a reason not yet given. "Four
spheres" and "Planck-size spheres" do not sit together without one of these.

## 3. "Plank length is dimensionally fit no? Are you saying we could derive it?"

**Answer given (summary).** It is a dimensional fit only. The flipped reading takes $N$ as
primitive and $G$ as output, $G = \hbar c/(m_e^2N^2)$ times a geometry factor of order one.
That is a trade and not a derivation. The count drops only if $N$ follows from $\alpha$. Flag
the numerology risk.

**Checked: right.** The Planck length is $\ell_{node}\sqrt{\alpha_G}$, so it is built from
$m_e$ and $G$ with $\hbar$ and $c$, and contains no information beyond them. Saying "the grain
is the Planck length" adds a hypothesis (that a grain exists, at that size) and no number.
Nothing here derives it.

**The same one number, read three ways (added).**

| Reading | Input | Output | Status |
|---|---|---|---|
| Standard | $G$ measured | Planck length, by dimensional analysis | no physical content beyond $G$ |
| Grain first | $N$ = cells per $\ell_{node}$ | $G = \hbar c/m_e^2N^2$ | a trade; count unchanged |
| Corpus (horizon first) | $\xi$, read as a property of the cosmic horizon | $G = \hbar c/7\xi m_e^2$ | circular by the corpus's own statement; forward route open |

$N^2 = 7\xi = 1/\alpha_G$ in all three. The corpus's position, quoted:

- `manuscript/ave-kb/vol3/gravity/ch01-gravity-yield/planck-mass.md`:18: "The Planck Mass is not a fundamental microscopic particle scale." / "the true discrete quantisation limit is the electron mass-gap, not the Planck length."
- `src/ave/core/constants.py`:638: "Class E circularity (intentional): G is CODATA-input (Bounding Limit 3);"
- `src/ave/core/constants.py`:643: "not N independent" / "numerical predictions."
- `src/ave/core/constants.py`:752: "H_INFINITY: float = (28.0 * pi * M_E**3 * C_0 * G) / (HBAR**2 * ALPHA**2)"

Two remarks on the corpus position (mine).

1. The second half of the first quote, that the discrete limit is at the electron scale, is the
   statement the fast-electron test and the 2026-12-21 ruling removed. The first half, that the
   Planck scale is not fundamental, is untouched by them and is in direct conflict with "the
   grain is the Planck length". If that hypothesis is taken up, this leaf is a Rule 10 site.
2. The corpus ties the same number to a second measurable. Its formula gives an expansion rate
   of 69.3 km/s/Mpc from $m_e$, $\alpha$ and $G$. That is a real, checkable relation between
   $G$ and cosmology, at the few-percent precision to which the expansion rate is measured. By
   the code's own comment it is one constraint, not an independent prediction. It is the only
   route in the corpus by which the count could drop, and it is open.

**When would the count drop?** Only if $N$ comes out of something already in hand. Two
conceivable routes, neither attempted here:

1. **From $\alpha$ and geometry.** $\ln N = 51.53$, so $N$ would have to be an exponential of
   something like $0.376/\alpha$. Exponentially large ratios from modest couplings do occur in
   real hardware (the superconducting energy gap is the standard example), so the form is not
   absurd. But the numerology risk is high: $3/8 = 0.375$ sits next to $0.376$, and the
   exponential of $3/8\alpha$ still misses $N$ by 13% and $G$ by about 30%. A match in an exponent is
   cheap. Charter T4 applies in full.
2. **From cosmology.** The corpus's route, above.

**Answer to "could we derive it".** Not from what is on this branch. The Planck length can be
ADOPTED as the grain at no cost in inputs, and that is all. Deriving it would mean deriving
$G$, which the 2026-08-14 docket says this program does not attempt, and which the corpus's
ledger lists as open.

## 4. What this adds to the other notes on this branch

- **Charter.** §2 above gives T3.4 its physical meaning: a free parameter in the large-signal
  law is the muon mass in disguise.
- **Audit note.** Its open item "what does $m_e$ measure now" has a candidate answer, the knee
  field (§2, item 4), with the stated caution.
- **Hardware note.** Two additions for its lists: the Coulomb energy of a small lock (§1), and
  the size of the first curvature, not only its ratio (§2, item 5).

*Added 2026-12-21, later the same day.* Two corpus items this note should have cited. The
corpus has its own leaf on small and large signal
(`manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/node-up-small-large-signal.md`).
And the corpus has already excluded its saturation law for static fields at atomic scales
(`manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:167–177).
The second bears on §2 item 4: the knee cannot be a ceiling on a static field. Both are quoted
and used in `research/2026-12-21_boundary-backreaction-and-whole-turns_note.md` §1. Question 1
below was answered by Grant the same day: "Pattern, which can only exists on surfaces of
voxels" (`research/2026-12-21_surface-pattern-ruling-and-twist-question_note.md`).

## 5. For Grant

1. Does "the smallest lock" mean four cells in space, or is the count allowed to be much larger
   once the cell is much smaller than $\ell_{node}$ (§2, last paragraph)?
2. Is the knee of the vacuum's response the thing $m_e$ characterizes?
3. Is the Planck length to be taken as the working grain for the sphere model, as a hypothesis,
   knowing it contradicts the corpus's statement that the Planck scale is not fundamental?

## 6. Arithmetic and sources

My arithmetic (plain evaluation): $1+\sqrt{3/2} = 2.2247$;
$\alpha^k\ell_{node}$ for $k = 1$ to $7$: $2.82\times10^{-15}$, $2.06\times10^{-17}$,
$1.50\times10^{-19}$, $1.10\times10^{-21}$, $7.99\times10^{-24}$, $5.83\times10^{-26}$,
$4.26\times10^{-28}$ m; $N = 1/\sqrt{\alpha_G} = 2.389\times10^{22}$; $\xi = 1/7\alpha_G =
8.155\times10^{43}$; $\ln N = 51.528$, $\alpha\ln N = 0.37602$; $e^{3/8\alpha}/N = 0.870$;
Schwinger field $1.3233\times10^{18}$ V/m, times $\sqrt\alpha$ $= 1.1304\times10^{17}$ V/m;
field energy outside $d$ over $m_ec^2$ $= \alpha\ell_{node}/2d$; $(3\alpha/2\pi)\ln N = 0.180$;
$\sqrt{1/N} = 6.5\times10^{-12}$; corpus expansion rate $2.2466\times10^{-18}$ s⁻¹ $= 69.32$
km/s/Mpc; $90\pi/28\alpha^2 = 1.90\times10^5$.

Bounds: companion note
`research/2026-12-21_voxel-pitch-node-locked-matter-kill-tests_note.md` §7, and the hardware
note B2. From memory, not retrieved today: Weisskopf's logarithmic self-energy (1939); the
vacuum index coefficients 4 and 7; the scattering limit on electron size; the form of the
superconducting gap; the measured expansion rate.
