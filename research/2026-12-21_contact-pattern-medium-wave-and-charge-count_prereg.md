# A changed medium, one number per contact: the wave count and the charge count again — PREREG

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Counting, and linear algebra on small
matrices and on blocks of at most a few thousand contacts. No engine code, no time-stepped
simulation, no KB or manuscript edit, no claim minted, no matrix row, no status changed.

**What this is.** The frozen part of a new attempt at derivations 1 (wave count) and 3
(charge count) of the program in
`research/2026-12-21_spherical-voxel-derivation-program_note.md`, on a changed medium. It is
committed before anything is computed. The result goes in a separate note in a later commit.
A changed assumption makes a new attempt, so the earlier results stand as they are.

**Grant's choice.** *Grant* (2026-12-21), on the choice put to him after the stock-take
(`research/2026-12-21_what-derivations-1-to-4-require-of-the-medium_note.md`, §6): he chose
"Pattern at each contact". The text of that option: "On paper I redo the wave count and the
charge count with one number per contact, starting from the corpus's own operators for this
net. Frozen note first, no runs." His earlier ruling, which this is the nearest reading of:

- `research/2026-12-21_surface-pattern-ruling-and-twist-question_note.md`:46: "Pattern, which can only exists on surfaces of voxels"

His choice names the variable. It does not say what the number is, nor which rule it obeys.
Those are choices of mine below, each marked, each his to overrule.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 1. Claim

A medium in which the variable is one number at each contact between spheres, and in which no
sphere has a preferred zero for its pattern, carries exactly two waves, both sideways, at one
speed in every direction, with no rest frequency and no handedness along the net's axes; and
it holds a count that is kept exactly, whose field falls as the inverse square, with
Coulomb's energy, that keeps its sign under time reversal and is a whole number.

## 2. Model (frozen)

**M0. The net.** The srs net of the hand used throughout this branch. Spheres of diameter
$d$ at its nodes, three contacts per sphere, four spheres per repeating cell (eight per cube
of side $2\sqrt2\,d$). The shortest closed loops are rings of ten spheres.

**M1. The variable.** One real number $a$ at each contact, with a direction: read from
sphere $i$ to sphere $j$ it is $a_{ij}$, read the other way it is $-a_{ij}$. *Mine, the
choice and why:* it is the simplest thing that is a pattern at a contact, is not a rigid
turn of a sphere, and can be added up round a ring. One reading: the offset between the
surface patterns of two spheres where they touch. What it is physically is left open. The
rigid turn of a sphere, the variable of derivations 1 to 4, is not in this model.

**M2. No zero mark.** The pattern on a sphere has no preferred zero. Moving the zero of
sphere $i$ by $\chi_i$ changes the numbers at its three contacts, $a_{ij} \to a_{ij} +
\chi_j - \chi_i$, and changes nothing physical. *Mine:* this is the one new assumption. It
takes the place that "twist and roll cost exactly nothing" had in derivation 1. Its
consequence is that the energy can depend on the numbers only through their sums round
closed loops.

**M3. The energy.** Small signal, lowest order, nearest terms only:

$$L = \tfrac12\rho\sum_{\text{contacts}}\dot a^2 \;-\; \tfrac12\kappa\sum_{\text{ten-rings}}\Big(\sum_{\text{round the ring}} a\Big)^2 .$$

One $\rho$ and one $\kappa$, on the expectation that all contacts are alike and all ten-rings
are alike in this net (tested, K1). All ten-rings are used, as the corpus's operators use
them. Left out, and said: terms that couple two different rings or two different contacts,
and all higher powers.

**M4. Two readings of the count.** Which field stands for the electric field is not fixed by
M1 to M3, so both are examined.

| | Field | Count |
|---|---|---|
| R, the rate | on each contact, $\rho\,\dot a$ | on a sphere: the sum of the field outward over its three contacts |
| S, the ring sum | through each ten-ring, $\kappa$ times the sum of $a$ round it | in a cell bounded by rings: the sum of the field outward over those rings |

**M5. The angle (an optional assumption, kept apart).** P: the number is an angle, so that
$a$ and $a + 2\pi$ are the same state, and the energy of a ring is
$\tfrac12\kappa\,(\text{ring sum} - 2\pi m)^2$ with $m$ the whole number that makes it
least. Results that need P are labelled as needing it.

**M6. No added law.** Nothing else is assumed. In particular no cost for the number itself.
The effect of such a cost is reported, as the debt this medium carries.

## 3. Method (frozen)

Units $d = \kappa = \rho = 1$.

1. **The net and its rings.** The corpus's operators for this net are loaded for blocks of
   $3^3$ and $4^3$ cubes (`build_srs_dec` in `src/ave/topological/srs_dec.py`; they are
   whole-number tables of which contact meets which sphere and which ring holds which
   contact, with no time step and no physical constant). If that module cannot be loaded on
   this machine, its published counts are reproduced with an independent builder, and that
   is said. Cells are searched for as the smallest sets of rings whose edges cancel in
   pairs.
2. **Waves.** For a wave vector $k$ the model reduces to three small matrices: zero-mark
   shifts to contacts (6 by 4), contacts to rings (6 by 6), rings to cells (4 by 6, if K2
   holds). The squared frequencies are the eigenvalues of the 6 by 6 matrix
   (contacts to rings)$^\dagger$(contacts to rings). Sampled: a 16 by 16 by 16 grid over the
   repeating cell of wave vectors, shifted off zero, and 1,000 random wave vectors; for long
   waves the directions [100], [110], [111], [210], [321] and 20 random ones at
   $kd = 10^{-3}$ and $2\times10^{-3}$, with the leading order taken by extrapolating the
   two.
3. **Polarization.** A wave's contact numbers are fitted by a single vector $A$, as
   $a = A\cdot(\text{the contact's own vector})$ times the wave's phase at the middle of the
   contact.
4. **Static field of a count.** Least energy at fixed counts, from the 4 by 4 matrix
   (zero-mark shifts to contacts)$^\dagger$(the same) summed over a grid of at least
   $64^3$ wave vectors. Energies of a pair along [100], [110] and [111] out to at least
   $12\,d$.
5. **With P.** On the corpus's $4^3$ block: a row of rings each holding one whole turn
   between two cells, the numbers relaxed to least energy by one linear solve, for two
   different rows joining the same two cells.

## 4. Pass tests (frozen)

Structure:

- K1: "K1 alike: every contact lies on the same number of ten-rings and every ten-ring has the same set of distances between its spheres"
- K2: "K2 cells: the ten-rings close into cells, as many cells as spheres, each bounded by exactly three rings, every ring shared by exactly two cells"
- K3: "K3 mirror: the cells, joined wherever two share a ring, form the srs net of the opposite hand"

Wave count (the tests of derivation 1, reworded only where the variable differs):

- T1: "T1 count: at every sampled wave vector exactly two branches have a nonzero frequency, and in every sampled direction both go to zero in proportion to |k|"
- T2: "T2 sideways: the vector fitted to each of those two waves is perpendicular to k, with the squared along-k fraction below 1e-6 at kd = 1e-3"
- T3: "T3 nothing else: no third branch has a nonzero frequency at any sampled wave vector"
- T4: "T4 isotropy: the two speeds are equal to each other and the same in all sampled directions to a relative 1e-9 at leading order in k"
- T5: "T5 handedness: along [100] and [111] the two waves have the same speed, with |g| below 1e-6 where (w_plus - w_minus)/w_mean = g k d"

Charge count (the tests of derivation 3, for each reading):

- F1: "F1 inverse square: the count is kept exactly in time, and the field of the object has the same flux through every closed surface around it"
- F2: "F2 Coulomb energy: two such objects at distance R have a least energy proportional to the product of their counts over R, with R times that energy within 2 per cent of one constant along [100], [110] and [111] at every sampled R of 8 d and beyond"
- F3: "F3 whole number: the count cannot change continuously, with no added law and no tuning"
- F4: "F4 time reversal: the count and its field keep their sign when every velocity is reversed"
- F5: "F5 nothing else: apart from its far field the object leaves no line or sheet that stores energy"

Overall:

- Waves: "WAVES PASS if K1 and T1 to T5 all hold under M0 to M3 with no added law; FAIL otherwise"
- Charge: "CHARGE PASS if F1 to F5 all hold for reading R or for reading S under M0 to M3 alone; PASS ONLY WITH THE ANGLE if they hold only with assumption P; FAIL otherwise"

Reported whatever the outcome: the speed in terms of $\kappa$, $\rho$, $d$; the first
correction to the speed and the first difference between the two waves in each sampled
direction, with the bound each puts on $d$; and what a cost for the number itself does.

## 5. What the result is held against

*Measured (sources in `research/2026-12-21_vacuum-voxel-hardware-requirements_note.md` §2
and in the result note of derivation 1).* Light has two polarizations and no lengthwise
wave; one speed in all directions to about $10^{-18}$; no rotation of polarization over
cosmic distances, which for the gear medium of derivation 1 required $d$ below about
$10^{-50}$ m. *Standard, from memory, not retrieved today:* Coulomb's exponent is 2 to about
$10^{-16}$; charge comes in whole units; charge keeps its sign under time reversal and spin
does not.

*This branch.* Derivation 1: the gear medium gives two waves only with twist and roll
exactly free and centres held, and it is handed. Derivation 3: the gear medium cancels the
field of any count, because its lengthwise turn costs a little at short wavelengths. The
stock-take: those two are one property needed twice over.

*Corpus.* The operators and their counts, used as the starting point:

- `src/ave/topological/srs_dec.py`:33: "1-cochains  scalars on oriented edges (n_edges)"
- `research/2026-07-03_srs-dec-operators_result.md`:74: "| 3 | 216 | 324 | 324 | 10 (every edge) | 10 |"
- `research/2026-07-03_srs-dec-operators_result.md`:198: "`b₁ = E − rank(∂₁) − rank(∂₂) = 324 − 215 − 106 = 3`"

The corpus treats the rings as faces with no cells, and records a surplus among them that it
does not resolve:

- `src/ave/topological/srs_dec_punctured.py`:34: "complex is a 2-COMPLEX (0-,1-,2-cells; NO 3-cells). On a 2-complex:"
- `research/2026-07-03_srs-dec-operators_result.md`:195: "OVER-COMPLETE on the full 10-ring face set"

## 6. What is expected, written before computing (mine)

What I already know, so that it is not mistaken for a result: the corpus's published counts
above, and general arguments. Nothing has been computed for this note.

- **E1.** Exactly two branches at every wave vector and no others: six numbers per repeating
  cell, less four zero marks. The corpus's own ranks already say so for its two blocks,
  since $106 = 324 - 216 - 2$. So T1 and T3 are expected to hold, and with them the ring
  vibration of derivation 4 does not exist in this medium.
- **E2.** T2 and T4 hold. $c^2$ is a pure number times $\kappa d^2/\rho$. The number is not
  known to me.
- **E3.** K2 and K3 hold. The corpus's surplus is 218 at 216 spheres and 514 at 512, which
  is the number of spheres plus two each time: one closed cell per sphere, less one, plus
  the three closed sheets of a periodic block. *From memory, not retrieved today:* the
  crystal-net literature describes srs as its own dual, with cells bounded by three
  ten-rings and the net of cells being the mirror image.
- **E4.** T5 holds exactly, $g = 0$, on this argument: by K3 the same waves can be described
  on the net of cells, with the two fields changing places, and that net is the mirror
  image; a wave along an axis that kept its sense of rotation in one description and
  reversed it in the other must have the same speed for both senses. If T5 fails, this
  argument is wrong.
- **E5.** Away from the axes the two waves differ at relative order $(kd)^2$. Size not known.
- **E6.** Reading R: F1 and F2 hold; F3 fails, the count is any real number; F4 fails as
  worded, the count is built from rates. Reading S: every count is exactly zero without P.
  With P: F1 to F5 hold, the count is the number of whole turns held by the three rings
  round a cell, and the row of rings stores nothing. So the expected outcome for the charge
  count is PASS ONLY WITH THE ANGLE.
- **E7.** A cost for the number itself gives both waves a rest frequency and makes the four
  still patterns move. That is this medium's form of the debt found in derivation 1.

## 7. What this does not attempt

A lock, inertia, the bend, the ratio 7 to 4, the size of the unit of charge, why there is
one unit, or what it costs to make a pair. No statement is made about which physical
quantity the number is.
