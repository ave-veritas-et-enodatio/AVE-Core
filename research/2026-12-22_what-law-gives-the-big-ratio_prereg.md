# What kind of law can give the big ratio from the medium's own numbers — PREREG

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Arithmetic on pure numbers, exact static
sums and counts on blocks of the net, and one textbook formula checked against its exact
solution. No engine code, nothing stepped in time, no relaxation by repeated steps, no KB or
manuscript edit, no claim minted, no matrix row, no status changed.

**What this is.** The frozen part of the step Grant chose. The list of kinds of law, what
each needs from the medium, the method and the pass tests are committed before anything new
is computed. The result goes in a separate note in a later commit.

**Grant's choice.** *Grant* (decision card, 2026-12-22 23:04Z): "What law gives the big
ratio", on the card "Choose the next paper step now that a spin on each sphere is worked".
The card described the step as: list on paper the kinds of law that can give one part in
$10^{15}$ from the medium's own numbers without tuning, each with a test set before
computing. The card covered this step on paper. It is not a ruling on any kind of law, and
it changes no assumption of the medium.

**This step changes nothing in the medium.** It tests the medium as it stands on this
branch: M1, M2, M3, P, Q and A, with no sign rule, no spin and no background. Where a kind
of law would need something the medium does not hold, the note says what, and stops there.
Each such addition is a further changed assumption that needs its own frozen note and
Grant's word.

**Labels and tags.** *Grant*, *Mine*, *Standard*, *Corpus*: as in the other notes on this
branch. Kind: pure numbers and their arithmetic; static energies and counts on the net; the
exponent and size of one tunnelling rate. Where: the bulk medium at rest, and one ring taken
alone. How fast: static; rates are named only by their size, nothing moves. How strong:
slips of a whole turn (large signal) over the medium at rest.

---

## 0. One screen

- The electron's rest energy is at most $1.3\times10^{-15}$ of the grain's own level
  $\hbar c/d$. Every lock found on this branch sits at the grain's level. This step asks
  what kind of law could bridge that, using only the fine-structure constant and the net's
  own whole numbers.
- I list six kinds. For each I state what the medium would have to hold, and a test.
- A match of numbers counts for nothing here. Reach is reported as arithmetic. A kind
  stands only if the medium as it stands holds what the kind needs.
- Most of the tests have outcomes I already know or expect (§6, §7). The step's worth is the
  reasons, the few open figures, and a plain list of what would have to be added.

## 1. Where this comes from

*Grant* (typed, 2026-12-22 13:45Z): "Critically think through the blockers from engineering
first principles. What's something blatantly obvious you're overlooking". The answer
recorded that day (`research/2026-12-22_grain-sized-locks-and-the-missing-second-length_note.md`)
was that every lock on the branch is one grain wide, while the electron is at least
$7.7\times10^{14}$ grains wide and that many times lighter than the grain's level. *Grant*
(typed, 13:54Z): "That was my intuition as well, let's keep pushing forward".

Since then three paper steps looked for a state of zero weight at the top of a filled sea
(the sign that gives exclusion; ring signs other than rest; a spin on each sphere). None
found one. The ten-spheres note
(`research/2026-12-22_ten-spheres-trapped-sphere-tetrahedron-and-23_note.md`, §7.3) recorded
that a leak between two equal states is the standard form of a rest energy and that a lone
ring of ten has a leak with an exponent of 34.03.

*Grant* (spoken, 2026-12-22 17:39Z, machine transcript): "I don't want us to venture into
numerology, but I also don't want us to not look at ratios that could geometrically justify
different things." This note is built to that rule: the arithmetic of reach is reported
and never counted as a pass.

## 2. The number to be explained (problem space)

**The big ratio.** $R = m_ec^2\big/(\hbar c/d) = d/\ell_{node}$, the electron's rest energy
over the grain's level. It is a pure number.

**It is a ceiling, not a value.** The grain $d$ is only bounded from above. *Mine, from the
branch* (`research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`, §3.5):
light from the burst GRB 221009A shows no change of speed with energy, which on this
medium gives

$$d \le d_{max} = \frac{\hbar c}{E_{QG,2}\sqrt{2\beta_{min}}},\qquad E_{QG,2} = 7.3\times10^{11}\ \text{GeV},\qquad \beta_{min} = \tfrac{3}{16}-\tfrac{1}{24} = \tfrac{7}{48}.$$

Frozen formulas (the digits come from the script):

- $R_{max} = d_{max}/\ell_{node}$, with $\hbar c = 1.973269804\times10^{-16}$ GeV m and
  $\ell_{node} = 3.8615926744\times10^{-13}$ m (CODATA 2022).
- $S_{min} = \ln(1/R_{max})$. A law of the form $R = e^{-S}$ needs $S \ge S_{min}$.
- The Planck-grain reading, for comparison only: $d = \ell_P = 1.616255\times10^{-35}$ m.

So the target is one-sided. A law that gives $R$ fixes the grain, $d = R\,\ell_{node}$, and
with it the energy at which light should show the net. A law that lands just under
$R_{max}$ says the burst measurement is about to see the grain. A law that lands far under
says it never will. That is a prediction of each law, not a test of it.

**Two sharp numbers any law must then also give.** $m_\mu/m_e = 206.7682827(46)$ and
$m_\tau/m_e$ from $m_\tau = 1776.93\pm0.09$ MeV and $m_ec^2 = 0.51099895069$ MeV. The
program's criterion is the first of these. The window used below is the charter's "not met"
line, 1 per cent (`research/2026-12-21_spherical-voxel-program_CHARTER.md`, T5), fixed on
2026-12-21 before any figure in this note.

**What is not asked here.** This step does not ask for the charge, the spin, the moment or
the speed. Those have their own notes.

## 3. The medium's own numbers (solution space)

A law "from the medium's own numbers" may use only these.

1. **The fine-structure constant**, $\alpha^{-1} = 137.035999177$, which on this branch is the
   medium's one coupling: $g^2 = \hbar/\sqrt{\kappa\rho} = 4\pi\alpha$ (assumption Q). In the
   units $\hbar c/d$: $\kappa\hbar^2/\rho = 1/32$.
2. **The net's whole numbers.** 3 contacts at a sphere; rings of 10; 10 rings through a
   contact; 15 rings through a sphere; a cell of 3 rings, 14 spheres and 15 contacts; per
   repeat 4 spheres, 6 contacts, 6 rings and 4 cells. Lengths of longer closed loops are
   counted in this step, not assumed.
3. **Pure numbers of the net's geometry**, such as $\arccos(-1/3)$ and $\sqrt2$.
4. **Not its own:** the two free numbers of assumption A ($U$ and $J$, in units of
   $\hbar c/d$). They are inputs that nothing on the branch fixes. A law that needs one of
   them set to a particular value is tuned, in the sense of §4.

## 4. What "without tuning" means in this note (*Mine*)

- A law is **tuned** if a real number that the medium leaves free must be set to a chosen
  value for the law to reach $R_{max}$, and the result changes by more than a factor $e$
  when that number changes by 10 per cent.
- The fine-structure constant is measured to ten figures and is not free. A law may depend
  on it as steeply as it likes.
- A whole number is not tuned, but choosing one from a list after seeing the answer is
  numerology. So no test below is passed by a whole number landing on a list. For every
  search over a list I report how many members were tried.
- A steep law must be exact. For $R = e^{-S}$ an error of 1 per cent in $S$ changes $R$ by
  40 per cent and the muon ratio by 5 per cent. Only a law whose coefficient and prefactor
  are both derived can be tested against 206.768.

## 5. The kinds of law, what each needs, and the pass tests (frozen)

Why six (*Mine*). $\ln(1/R)$ must be at least about 34. From inputs no larger than 137 and
whole numbers no larger than 15, I know of these ways to build it, and no others in measured
physics. Either a count times the logarithm of an ordinary number (kinds 1 and 2), or a
pure number divided by the coupling (kind 3), or a free number set close to a special value
(kind 4), or a number brought in from outside the medium (kind 5), or it is not derived at
all (kind 6). Mixtures are covered by the tests of their parts.

Before the kinds, one test that every kind needs first.

**The zero.** A small law has to act on a state whose rest energy is zero before it acts.
In standard theory the electron's rest energy is protected in this way: without the small
term its two hands are separate waves of zero weight, and the field's own energy cannot
give it weight from none. A unit that already carries the grain's energy in its field
cannot be made light by adding a small term.

- Z1: "Z1 a rule for zero: in the medium as it stands one unit has a state whose rest energy is zero by a stated rule before any small term acts; fails if the branch's first-order figure, 0.869 alpha hbar c/d, stands and no rule on the branch removes it"

### Kind 1. Many steps in a row, each costing the coupling: $R = x^n$

*Standard example (from memory).* The levels of hydrogen: fine structure at $\alpha^2$ of the
binding energy, the Lamb shift three powers further on. Each power is one more exchange.

*What the medium would need.* A rule that forbids every contribution to the unit's rest
energy below order $n$.

*Reach, reported only.* The least whole $n$ with $x^n \le R_{max}$ for
$x = \alpha,\ \alpha/\pi,\ \alpha/2\pi,\ 4\pi\alpha$.

- K1a: "K1a many steps, mechanism: a rule of the medium as it stands forbids every contribution to one unit's rest energy below order n in the coupling, for the least n that reaches R_max; fails if the first order is present"
- K1b: "K1b many steps, second number: for some base x among alpha, alpha/pi, alpha/(2 pi), 4 pi alpha and some whole k from 1 to 15, x^(-k) lies within 1 per cent of 206.7682827"

### Kind 2. Many parts that must all change together: $R = q^{-N}$

*Standard example (from memory).* A magnetic molecule with a spin of ten reverses by
tunnelling through twenty steps; its tunnelling rate is smaller than its other energies by
many powers of ten.

*What the medium would need.* An object belonging to one unit, made of $N$ parts with $q$
states each, whose two states of equal energy differ in every part.

*Reach, reported only.* The least whole $N$ with $q^{-N}\le R_{max}$ for $q = 2, 3, 4$, and
the exact counts of contacts and of spheres on one ring, on one cell, and on all the rings
through one sphere.

- K2a: "K2a many parts, mechanism: the medium as it stands gives one unit N parts with q states each, q a whole number from 2 to 4, that must all change together between two states of equal energy, with q^N at or above 1/R_max; the parts that count are the contacts or spheres of one ring, of one cell, or of all the rings through one sphere"
- K2b: "K2b many parts, second number: q^k lies within 1 per cent of 206.7682827 for some whole q from 2 to 4 and whole k"

### Kind 3. A leak through a barrier: $R \sim e^{-c/\alpha}$

*Standard examples (from memory).* The half-lives of alpha emitters run from a fraction of
a microsecond to longer than the age of the universe on one formula, whose exponent is a
pure number over the particle's speed times $\alpha$ (Gamow, 1928). The energy gap of a
superconductor is the lattice's energy times $e^{-1/\lambda}$ with $\lambda$ the pairing
strength (Bardeen, Cooper and Schrieffer, 1957). The proton's weight against the Planck
weight is of this kind, through a coupling that grows slowly with distance.

*What the medium would need.* Two distinct states of one unit, of equal energy, that
nothing joins except a slip whose exponent holds no free number.

*Reach, reported only.* The least coefficient, $c_{min} = \alpha\,S_{min}$, and the same at
the Planck grain.

*The formula to be used.* For one angle $\Phi$ of inertia $m$ in the wells
$\tfrac12\kappa(\Phi-2\pi j)^2$ (the form of this medium's ring energy, with a whole number
$j$), the hop between neighbouring wells is, to leading order (*Standard*, textbook, from
memory; checked here by test K3a),

$$\nu = \frac{1}{\sqrt\pi}\,\hbar\omega\,\sqrt S\,e^{-S},\qquad S = \frac{\pi^2\sqrt{m\kappa}}{\hbar},\qquad \omega = \sqrt{\kappa/m}.$$

For a lone ring of $n$ contacts, $m = \rho/n$, so $S(n) = \pi/(4\alpha\sqrt n)$ and
$\hbar\omega = \sqrt{n/32}\ \hbar c/d$. Nothing in it is chosen.

- K3a: "K3a the formula: for one angle in periodic parabolic wells, hop = (1/sqrt(pi)) hbar omega sqrt(S) exp(-S) with S = pi^2 sqrt(m kappa)/hbar; it lies within 10 per cent of a quarter of the exact width of the lowest band at S = 12 and at S = 16, and closer at 16 than at 8"
- K3b: "K3b a lone ring of ten: with m = rho/10 the hop in units of hbar c/d is CLEAR (at or below R_max/10), AT THE BOUND (between R_max/10 and 10 R_max) or OVER (at or above 10 R_max); the word is reported, and OVER counts as a failure of reach"
- K3c: "K3c a slip inside the medium: with every contact free to settle, a change of one ring's whole number by one from rest leaves the medium's energy below 1e-9 kappa, on blocks of 256 and 500 spheres"
- K3d: "K3d a closed slip: a change by one, each in its own sense, of the whole numbers of all ten rings through one contact leaves the medium's energy below 1e-9 kappa on the same blocks, and is the same as adding one whole turn to that contact's angle"
- K3e: "K3e slips of the light inside the medium are frozen out: the exponent for one contact's angle to pass through a whole turn inside the medium, S_c = (pi/(4 alpha)) tr sqrt(B^T B)/C, is at or above S_min on blocks of 6 and of 8 repeats a side, the two agreeing within 1 per cent"
- K3f: "K3f windings of the sphere angles: for the angles of assumption A on one ring of ten, the published exponent sqrt(8 E_J/E_C) with E_J = J and E_C = U/4 reaches S_min at a J/U that is at or below the edge for free light on the branch, J = U/6, and the exponent holds no free number"
- K3g: "K3g second numbers: with the electron on the shortest closed loop of the net, the muon on the next loop length and the tau on the one after, the lone-ring hops give hop(n_2)/hop(n_1) within 1 per cent of 206.7682827 and hop(n_3)/hop(n_1) within 1 per cent of the measured tau ratio"

Notes on these tests (*Mine*).

- K3b's factor of ten. The hop is not yet a rest energy: the overlap of a unit's two states
  with the slip is unknown, and the bound's own convention is from memory. An order of
  magnitude is the allowance I give a law whose last factor is not derived.
- K3c and K3d ask whether a ring's slip, which is free for a ring taken alone, is still a
  passage between equal states once the ring sits in the medium.
- K3e. $B$ is the matrix that takes the contact angles to the ring sums, $C$ the number of
  contacts in the block. $S_c$ is the exponent of the overlap between the medium at rest
  and the same medium with one contact's angle advanced a whole turn, for wells that are
  exactly parabolic. For a lone ring of $n$ the same expression gives $\pi/(4\alpha\sqrt n)$.
  I take it as the leading exponent of that passage. Mine; un-audited.
- K3g's rule for which loop is which particle is the simplest I can state in advance. It
  is not a claim that leptons are loops.

*Members of this kind that the medium as it stands does not hold, named and not tested
(from memory).* A filled sea ending on a surface, with any attraction between its units,
which gives a pair gap. A coupling that grows with distance. A closed line carrying a
winding of its own, which slips as a thin superconducting ring does. Each is a further
change to the medium.

### Kind 4. Closeness to an edge: $R = |x-x_c|^{\nu}$

*Standard example (from memory).* Near a continuous change of state, lengths grow without
limit as a knob nears its critical setting. Someone has to hold the knob there.

*What the medium would need.* A rule that pins a free number at a continuous edge.

*Reach, reported only.* The closeness needed, $R_{max}^{1/\nu}$, for $\nu = 1/2,\ 0.67,\ 1$.

- K4a: "K4a an edge, no tuning: a rule of the medium as it stands pins one of its free numbers at a continuous edge to within R_max^(1/nu) for some nu among 1/2, 0.67 and 1"
- K4b: "K4b the light's own edge: alpha lies within 10 per cent of the edge of the textbook medium of this kind on a cubic net, alpha_c = 1/(4 pi beta_c) with beta_c = 1.0111331, and that edge is continuous"

### Kind 5. The size of the whole: $R = (d/R_H)^p$

*Standard example (from memory).* Dirac's large numbers (1937): the big pure numbers of
physics as powers of the age of the universe. It predicts that they drift.

*Corpus.* The corpus sets $G$ this way, with a horizon that does not grow.
`manuscript/ave-kb/claim-quality.md:232`: "the Machian coupling $\xi = 4\pi(R_H/\ell_{node})\alpha^{-2}$ embeds $R_H \equiv c/H_\infty$ in the definition of $G$. Substituting CODATA $G$ recovers $H_\infty$ numerically; rearranging is structurally an identity."

*What the medium would need.* A way for one unit's rest energy to depend on the size of
the whole. The number is then not the medium's own.

*Reach, reported only.* The least $p$ over the grains the bound allows,
$p_{min} = S_{min}/\ln(R_H/d_{max})$, with $R_H = c/H_0$.

- K5a: "K5a the size of the whole, drift: with R = (d/R_H)^p at the least p that reaches R_max and R_H growing at 0.4 H_0 or faster, the drift 2 p (0.4 H_0) of the pure number G m_e^2/(hbar c) lies inside the measured range for the drift of G, (-5.0 +- 2 x 9.6) x 1e-15 per year, for H_0 = 67.4 and for 73.0 km/s/Mpc"

Notes (*Mine*). $G$ is taken as fixed in the grain's units, so that a drift of every weight
in those units shows as a drift of $G$ measured against atomic clocks and rods. The factor
0.4 is the slowest growth I can give the Hubble length today ($1+q_0$ with $q_0$ about
$-0.55$, from memory). With a horizon that does not grow, as in the corpus, there is no
drift and the number is an input, which is kind 6.

### Kind 6. An input, not a law

*Standard example.* The standard theory does not derive this ratio. The electron's weight
is its coupling to a background field, a measured number near $3\times10^{-6}$, times that
field's strength, whose smallness against the Planck weight is also unexplained (from
memory). *Corpus:* $m_e$, $\alpha$ and $G$ are calibration inputs.

*What the medium would need.* Nothing new as a law. It would still need the zero (Z1) and a
small term put in by hand.

- K6a: "K6a an input, not a law: taking the ratio as characterised adds no input to the corpus's present list (alpha, m_e, G) when the grain is tied to G, and the ratio is then l_Planck/l_node, which lies under R_max"

## 6. What I already know or have noticed (declared before freezing)

None of this is a pass. It is listed so that no later figure can be presented as a surprise.

1. $R_{max}$ is about $1.3\times10^{-15}$ and $S_{min}$ about 34.28 (on the branch since the
   ten-spheres note). At the Planck grain $R$ is about $4.2\times10^{-23}$, $S$ about 51.5.
2. Kind 1 arithmetic done in my head: $\alpha^7 \approx 1.1\times10^{-15}$, so the least $n$
   for $\alpha$ is 7; for $4\pi\alpha$ it is 15; for $\alpha/\pi$ and $\alpha/2\pi$ it is 6.
   Three of the four land on one of the net's whole numbers. Six of the thirteen whole
   numbers from 3 to 15 are on that list, so this is what chance gives, and it is why
   reach is not a test.
3. $e^{-1/4\alpha} = 1.3\times10^{-15}$: the needed exponent is close to a quarter of
   $1/\alpha$. Also $2^{-50}\approx 9\times10^{-16}$ and $10^{-15}$, where 10 and 15 are both
   numbers of the net.
4. The first-order field energy of one unit, $0.869\,\alpha\hbar c/d$, is on the branch
   (whole-turns result, H6). So I know Z1 and K1a fail unless I have missed a rule.
5. K1b and K2b: $1/\alpha = 137.04$; $(4\pi\alpha)^{-2}\approx 119$; $\pi/\alpha\approx 430$;
   $2^8 = 4^4 = 256$; $3^5 = 243$. None is within 1 per cent of 206.768.
6. The lone ring of ten: exponent 34.03, $e^{-34.03} = 1.7\times10^{-15}$ (ten-spheres note).
   With the prefactor of §5 my rough figure is $3\times10^{-15}$, over $R_{max}$ by a factor
   between two and three. I expect the formula itself to be a few per cent high at $S = 12$
   (the next term is of relative size $1/2S$).
7. If the exponent goes as $1/\sqrt n$, loops of 14 against 10 give a ratio near 194. I do
   not know that a closed loop of 14 exists; 14 is the number of spheres in a cell. I have
   not counted the net's loops longer than ten.
8. The tau's step in any exponent is about 1.529 times the muon's
   ($\ln 3477/\ln 206.77$). A ratio of 3/2 would miss the tau by about 15 per cent.
9. K3c: the lock result already gives the answer for an unbounded net. One ring's slip
   from rest costs $(2\pi)^2\kappa/3$
   (`research/2026-12-21_contact-pattern-medium-lock-and-mass_result.md`, §3). So I know K3c
   fails. K3d holds by construction if my reading of the ring matrix is right.
10. K3e: the diagonal of $B^{\top}B$ is 10 and there are two waves, so the two frequencies
    average near $\sqrt{30}$ each and $S_c$ should be near 190.
11. K3f: the needed $J/U$ is near 37, against an edge of 1/6.
12. K4: the closeness needed at $\nu = 1/2$ is $1.7\times10^{-30}$ (on the branch).
    $\alpha_c$ of the textbook medium is near 0.079, about eleven times $\alpha$.
13. K5a: $p_{min}$ is near 0.28 and the drift near $10^{-11}$ per year, about a thousand
    times the measured range.

## 7. What I expect, written before computing (*Mine*)

- **Z1 fails.** Three steps have looked for the zero and none found it.
- **Kind 1:** K1a fails, K1b fails.
- **Kind 2:** K2a fails for want of any part with a fixed small number of states; K2b fails.
- **Kind 3:** K3a holds. K3b: AT THE BOUND. K3c fails, K3d holds, K3e holds with an
  exponent far above $S_{min}$, K3f fails, K3g fails. I do not know the loop lengths K3g
  will use.
- **Kind 4:** both fail.
- **Kind 5:** K5a fails by a wide margin.
- **Kind 6:** K6a holds, and explains nothing.
- **Overall.** No kind stands in the medium as it stands. Kind 3 is the only one whose
  reach needs nothing beyond the fine-structure constant's own smallness, and the only one
  with examples in measured physics that are not tuned. If that is how it comes out, the
  result's use is the list of what would have to be added for a kind 3 law to act, and the
  grain each such law predicts.
- Confidence: high for kinds 1, 2, 4, 5 and for K3c, K3d, K3f; medium for K3a, K3b, K3e;
  none for the figures of K3g.

## 8. Method (frozen)

- **Arithmetic.** In double precision from the constants of §2 and §3.
- **K2a counts and K3g loops.** By exhaustive search on the net: every closed path through
  a chosen contact that visits no sphere twice and returns with no net displacement, up to
  length 18; and the sets of contacts and spheres on the rings through one sphere.
- **K3a.** The two edges of the lowest band are the lowest even states of the oscillator
  on half a well with the slope zero at the cusp (bottom) and with the value zero at the
  cusp (top). Both are found from the parabolic cylinder functions to 40 figures, at
  $S = 8, 12, 16, 20$ and at the lone ring's own $S$. A quarter of their difference is the
  exact hop. If the formula and the exact hop differ at the lone ring's $S$, the exact one
  is used in K3b and K3g.
- **K3c, K3d.** The medium's static energy $\tfrac12\kappa\sum_r(\Phi_r-2\pi j_r)^2$ is
  minimised exactly over the contact angles by one linear solve, on closed blocks of 256
  and 500 spheres, with the ring matrix $B$ already used for the sign and spin steps.
- **K3e.** Eigenvalues of $B^{\top}B$ on closed blocks of 6 and 8 repeats a side (1,296 and
  3,072 contacts).
- **K4b, K5a.** Arithmetic with the retrieved figures of the sources below.
- Every figure in the result note is read from stored output.

## 9. What this does not attempt

- The exponent or prefactor of any law inside a changed medium.
- A pair gap at the surface of a filled sea; a coupling that grows with distance; a closed
  line with its own winding. Each is named in §5 and each is a further change.
- The locking edge of the light on the srs net itself. Only the textbook figure for a cubic
  net is used in K4b.
- The overlap of a unit's states with a slip, without which a hop is not a rest energy.
- Whether leptons are loops. K3g's rule is an arithmetic test of one family of exponents.
- Any ruling. Whether the ratio is to be derived or characterised is Grant's to say.

Sources. Retrieved 2026-12-22 through a summarising tool: CODATA 2022 values
($\alpha^{-1}$, $m_\mu/m_e$, $\hbar/m_ec$, $m_ec^2$; NIST wall chart of the 2022 adjustment);
the tau's mass, $1776.93\pm0.09$ MeV (Particle Data Group, live listing); the drift of $G$
from lunar laser ranging, $\dot G/G_0 = (-5.0\pm9.6)\times10^{-15}$ per year (L. Biskupek,
J. Müller and J.-M. Torre, arXiv:2012.12032); $\beta_c = 1.0111331(21)$ with $\beta = 1/e^2$
and a weak first-order transition, as quoted in arXiv:hep-lat/0503024 from Arnold, Bunk,
Lippert and Schilling. From memory, not retrieved today: the Planck length; the two values
of $H_0$ and $q_0$; the cusp-well formula (Landau and Lifshitz, *Quantum Mechanics*, the
problem on level splitting in a double well; Merzbacher's double oscillator); the examples
named under each kind; that the weak-coupling state of the textbook medium in three
dimensions of space is proven to keep free light (Guth, 1980; Fröhlich and Spencer, 1982)
and that slips give light a rest frequency in one dimension less (Polyakov, 1977). On the
branch: the grain bound, the lock result, the whole-turns result, the one-angle result, the
survey result (slip formula with $E_C = U/4$) and the ten-spheres note, as cited above.
