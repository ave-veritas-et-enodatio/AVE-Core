# Whole turns and h on the one-number-per-contact medium: the quantum rule on the angle, and which count can be the electron's charge — PREREG

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Algebra, and sums over wave vectors of
closed-form expressions, with one cross-check on a block of 768 contacts. No engine code, no
time-stepped simulation, no relaxation by repeated steps, no KB or manuscript edit, no claim
minted, no matrix row, no status changed.

**What this is.** The frozen part of a step that brings item 10 of the program ("whole turns
and $h$") forward, on the medium of
`research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md` and after
`research/2026-12-21_contact-pattern-medium-lock-and-mass_result.md`. It is committed before
anything is computed. The result goes in a separate note in a later commit.

**Grant's choice.** *Grant* (2026-12-22), on the choice put to him after the lock result: he
chose "Whole turns and h, brought forward". The text of that option: "On paper I put the
standard quantum rule on the angle and test which count can be the electron's charge and
whether it can move. Item 10 comes before items 5 to 9. Frozen note first, no runs."

**What this is not.** It is not a derivation of $\hbar$. Item 10 as approved reads "Why only
whole turns detach. This is the origin of h". Here the quantum rule is put in as an
assumption, with $\hbar$ as an input, and the question is what then follows for charge. The
origin of $h$ stays open.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 1. Claim

With the standard quantum rule on the contact number, the medium has a count that can be the
electron's charge: it is a whole number with no added law, it is tied to the other count by
one fixed relation, light survives when its unit has the strength 1/137, it can pass from
place to place, and it weighs what an electron weighs at a grain the measurements allow.

Each clause is one of the tests H1 to H6.

## 2. Model (frozen)

**The medium.** M0 to M3 and P of
`research/2026-12-21_contact-pattern-medium-wave-and-charge-count_prereg.md`, unchanged: the
srs net; one number $a$ per contact; no preferred zero on a sphere (M2); energy
$\tfrac12\rho\sum\dot a^2$ over contacts and $\tfrac12\kappa\,(\text{ring sum} - 2\pi m)^2$ for
each ten-ring, with $m$ the whole number that makes it least (P).

**One new assumption, Q (mine to freeze, *Grant's* to overrule).** The contact number and its
partner $p = \rho\dot a$ obey the standard rule of quantum mechanics, $[a, p] = i\hbar$ on
each contact, with $\hbar$ put in. Because the number is an angle, a state is unchanged when
any one contact number gains a whole turn. No other rule is added.

**The two counts,** as in the earlier result. Cell count (reading S): the whole turns leaving
a cell through its three rings. Sphere count (reading R): the sum of the partners $p$ over a
sphere's three contacts, outward.

**M2 under Q, two readings.** Weak: the energy is blind to the zero marks, so a sphere's
count is kept, and it may have any allowed value. Strong: the marks have no meaning at all,
so every sphere's count is zero and reading R has nothing to count. The tests below use the
weak reading. The strong one is reported.

**One number.** $g^2 = \hbar/\sqrt{\kappa\rho}$.

## 3. Method (frozen)

1. **Whole (H1).** On paper. The sum of the partners at a sphere is what shifts that
   sphere's zero mark; M2 then says whether it is kept; the angle says what values each
   partner can take.
2. **The tie (H2).** The Coulomb energy of two cell units is in the earlier result. The
   Coulomb energy of two sphere units is $Q_1Q_2\,G_s(R)/\rho$, with $G_s$ summed on the net
   of spheres over grids of $48^3$ and $96^3$ wave vectors and read at $R \ge 8\,d$ along
   [100], [110] and [111]. Each strength is that energy times $R/\hbar c$ for unit counts,
   with $c^2 = 32\,\kappa d^2/\rho$ from the earlier result.
3. **Light (H3, H4).** The zero-point swing of a ring sum in the wave theory,

   $$\sigma^2 = \frac{g^2}{2}\,S,\qquad S = \frac16\Bigl\langle\sum_{\text{two waves}}\sqrt{\lambda(\mathbf k)}\Bigr\rangle,$$

   with $\lambda = \rho\,\omega^2/\kappa$ in the closed form of the earlier result, averaged
   over the same two grids, and cross-checked on the corpus's $4^3$ block. Then $g^2$ is set
   by giving one unit the strength 1/137.036, each count in turn. For a case that fails,
   the opposite limit is worked on paper: the energy $\sum p^2/2\rho$ taken first and the
   ring energy as a small addition, with the size of that addition against the lowest
   excitation as the measure of whether the limit applies.
4. **Motion (H5).** On paper for the sphere count (is it kept at each sphere, or only in
   total). For the cell unit, the exponent of its passage through the step of the lock
   result under Q, from the overlap of the two resting states' wave functions,
   $\pi^2T/g^2$ with $T = \tfrac16\langle\sum\lambda^{-1/2}\rangle$ on the same grids.
5. **Mass (H6).** The energy that one unit of an admitted count adds, in units of its own
   strength times $\hbar c/d$, against the electron's rest energy for the contact lengths
   the measurements allow.

## 4. Pass tests (frozen)

- H1: "H1 whole: under Q the count on every sphere takes only whole multiples of hbar, and is kept in time, with no added law"
- H2: "H2 tie: the strengths of the two units, each read from its own Coulomb energy, multiply to one quarter within 2 per cent, whatever kappa, rho and d are"
- H3: "H3 light with the cell unit as the charge: with the cell unit's strength set to 1/137.036, the root-mean-square zero-point swing of a ring sum is below one tenth of a turn"
- H4: "H4 light with the sphere unit as the charge: with the sphere unit's strength set to 1/137.036, the root-mean-square zero-point swing of a ring sum is below one tenth of a turn"
- H5: "H5 moves: a unit of an admitted count can pass from the place where it sits to a neighbouring place under the medium's own rule of motion"
- H6: "H6 mass: the energy that one unit of an admitted count adds to the medium equals the electron's rest energy for a contact length d below the bound that light sets on this medium, about 5e-28 m"

Overall:

- Whole: "WHOLE AND TIED if H1 and H2 hold; otherwise NOT SHOWN"
- Which: "a count is ADMITTED as the electron's charge if light survives with it (H3 for the cell count, H4 for the sphere count) and RULED OUT if not"
- Charge: "ELECTRON'S CHARGE FOUND if an admitted count also passes H5 and H6; otherwise NOT YET, with what is missing"

**Why one tenth of a turn.** Whole turns come into play when a ring sum swings through half
a turn. At a root-mean-square of one tenth of a turn that is five standard deviations away.
For scale (mine, by equal sharing of the energy among the freedoms): on the cubic grids of
the literature cited in the lock result, the change-over from free light to no free light,
at $1/g^2 = 0.643$, falls where the swing of a smallest loop is about 0.14 of a turn.

Reported whatever the outcome: the lowest excitation energy in a case where light does not
survive; the exponent for a cell unit's passage; the sign of each count under time reversal
for each of the two signs the number itself may have; what the strong reading of M2 leaves;
which of the acceptance facts W1 to W6 of
`research/2026-12-21_boundary-backreaction-and-whole-turns_note.md` follow from Q alone.

## 5. What the result is held against

*Measured, from memory, not retrieved today.* Charge comes in whole multiples of one unit;
the electron's and the proton's agree in size to about one part in $10^{21}$. The strength of
that unit is $\alpha = 1/137.036$. Light is free: it has no rest energy, to bounds near
$10^{-18}$ eV. Electrons move freely. The electron's rest energy is 0.511 MeV. Charge keeps
its sign when time is reversed. No magnetic charge has been observed.

*This branch.* The bound on this medium's contact length from the arrival times of light,
about $5\times10^{-28}$ m. The lock result: one cell unit is stable, cannot move, and weighs
$0.869\,\alpha\hbar c/d$.

## 6. What is expected, written before computing (mine)

What I already have, so that it is not mistaken for a result: the algebra of §10.2 of the
lock result (the two strengths, their product, the values of $g^2$), and rough estimates of
$S$ and $T$ made in my head. Nothing has been computed for this note.

- **X1.** H1 holds.
- **X2.** H2 holds, exactly: $\alpha_{\text{cell}} = \pi\sqrt{\kappa\rho}/\hbar$,
  $\alpha_{\text{sphere}} = \hbar/(4\pi\sqrt{\kappa\rho})$, product $8\kappa d^2/\rho c^2 =
  \tfrac14$. The two units themselves multiply to one full turn times $\hbar$, which is $h$.
- **X3.** H3 fails. $g^2 = \pi/\alpha = 430$; $S$ is near 1.8, so the swing is about 3 turns.
  In the opposite limit the lowest excitation is one unit of $p$ round one ten-ring, at
  $5\hbar^2/\rho$, about $380\,\hbar c/d$: light with a rest energy.
- **X4.** H4 holds. $g^2 = 4\pi\alpha = 0.092$; swing about 0.045 of a turn.
- **X5.** H5 fails for the sphere count, which is kept at every sphere separately. The cell
  unit does pass under Q, with an exponent near 7 at $g^2 = 0.092$.
- **X6.** H6 fails. The energy of a sphere unit is $0.869\,\alpha\hbar c/d$, the same number
  as for the cell unit, because the net of cells is the mirror image of the net of spheres.
- **X7.** Overall: WHOLE AND TIED; cell count RULED OUT, sphere count ADMITTED; NOT YET the
  electron's charge, for want of motion and by its weight.

## 7. What this does not attempt

The origin of $\hbar$. The exact place of the change-over on the srs net. The inertia of a
cell unit that tunnels. Spin. The bend. What the number is.
