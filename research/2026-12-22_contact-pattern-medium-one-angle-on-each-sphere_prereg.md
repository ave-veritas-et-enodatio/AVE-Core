# One angle on each sphere, on the one-number-per-contact medium: can the count move, and is it the electron — PREREG

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Algebra, eigenvalues of four-by-four and
ten-by-ten matrices at sampled wave vectors, and sums over wave vectors. No engine code, no
time-stepped simulation, no relaxation by repeated steps, no KB or manuscript edit, no claim
minted, no matrix row, no status changed.

**What this is.** The frozen part of the step that follows
`research/2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md`. That result left a
whole charge on the spheres that cannot move. Here each sphere is given one angle of its own,
and the question is whether its count moves, whether light stays free, and whether the
moving unit can be the electron. It is committed before anything is computed. The result
goes in a separate note in a later commit.

**Grant's choice.** *Grant* (2026-12-22), on the choice put to him after that result: he chose
"One angle on each sphere". The text of that option: "On paper I give each sphere one angle
of its own that can hand its count to a neighbour, then test motion, mass, top speed and
free light. A new assumption of mine. Frozen note first, no runs."

**What this is not.** The angle, its inertia and its coupling are put in. Nothing here says
what the angle is, and the two new constants are not derived. Spin and the muon are not
attempted.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 1. Claim

With one angle on each sphere, coupled to the contact numbers so that no sphere has a
preferred zero, the medium has a whole charge that moves from sphere to sphere, leaves light
free, weighs what an electron weighs at a grain the measurements allow, has an inertia equal
to its rest energy over $c^2$, and can be driven to the energies of fast electrons with its
speed nearing that of light.

Each clause is one of the tests S1 to S6.

## 2. Model (frozen)

**The medium.** M0 to M3, P and Q of the earlier frozen notes, unchanged: the srs net; one
number $a$ per contact, an angle, counted from sphere $i$ to sphere $j$; no preferred zero
on a sphere (M2); energy $\tfrac12\rho\sum\dot a^2$ and
$\tfrac12\kappa\,(\text{ring sum} - 2\pi m)^2$ for each ten-ring; the quantum rule on $a$ and
its partner $p = \rho\dot a$. The sphere count is taken as the charge, the reading admitted
by the last result, so $g^2 = \hbar/\sqrt{\kappa\rho} = 4\pi\alpha$,
$\kappa = \hbar c/(16\sqrt2\,\pi\alpha d)$ and $\rho = \sqrt2\,\hbar d/(\pi\alpha c)$.

**One new assumption, A, in three parts (mine to freeze, *Grant's* to overrule).**

- **A1, the angle.** Each sphere carries one angle $\theta$. Moving a sphere's zero mark by
  $\chi$ moves its own angle by $\chi$ together with its contact numbers,
  $a_{ij} \to a_{ij} + \chi_j - \chi_i$, and nothing changes. So only the combination
  $b_{ij} = a_{ij} - (\theta_j - \theta_i)$ has a meaning at a contact.
- **A2, its energy.** The angle has an inertia, $\tfrac12 I\,\dot\theta^2$ on each sphere,
  and each contact has a cost $J\,(1 - \cos b_{ij})$. This is the simplest form that is
  unchanged by a whole turn of the angle, obeys M2 exactly, and joins nearest neighbours
  only.
- **A3, the quantum rule.** The angle and its partner $\pi = I\dot\theta$ obey
  $[\theta, \pi] = i\hbar$, and a state is unchanged when an angle gains a whole turn, as
  for the contact number.

**Two new constants,** $I$ and $J$. They are not derived. Each test says whether it holds for
all their values, for a range, or only for one chosen value. A test that holds only for a
chosen value is recorded as "by choice", and that does not count as holding.

**M2, the strong reading.** With an angle on the sphere the strong reading of M2 is taken:
the zero marks have no meaning, so every state is unchanged by a re-zeroing. Then the
outward sum of the partners $p$ at a sphere equals the partner $\pi$ of that sphere's own
angle, and the sphere's count $n = \pi/\hbar$ is the charge.

**Time reversal.** Carried from the last result, not tested: the count is an electric charge
only if the contact number, and now the sphere's angle with it, reverse when time is
reversed.

**Units.** Energies in $\hbar c/d$. With the values above, $\hbar^2/\rho = 0.016211$ and
$\kappa = 1.9277$ in that unit; the field of one unit holds $f = 0.0063400$
($0.8688\,\alpha$); the top of light's band is at 1.2247. Write $U = \hbar^2/I$.

## 3. Method (frozen)

1. **Motion (S1).** On paper. The equation of motion of $\pi$ on a sphere, the flow on a
   contact, what is kept; under A3 the values $n$ can take and what the term in $J$ does to
   the counts on two neighbouring spheres and to the partner $p$ on the contact between
   them.
2. **Light with the angles in step (S2).** Small motions about $b = 0$ on every contact.
   With $C$ the ring-sum matrix and $D$ the difference matrix of the net at a wave vector
   ($D\theta$ is $\theta_j - \theta_i$ on each contact; $CD = 0$), the equations are
   $\rho\ddot a = -\kappa C^{\!\top}C\,a - J\,b$ and $I\ddot\theta = J\,D^{\!\top}b$. The ten
   frequencies at each wave vector are found on paper and confirmed by diagonalising the
   ten-by-ten problem at 200 random wave vectors for three pairs of values of $J/\kappa$ and
   $I/\rho$.
3. **Light with the angles spread (S3).** The state with $n = 0$ on every sphere, the term in
   $J$ as a small addition. At second order a contact that carries a partner $p$ gains the
   energy $-\tfrac14J^2\,[\,1/(W + \hbar p/\rho) + 1/(W - \hbar p/\rho)\,]$, where $W$ is the
   energy of a unit and its opposite on neighbouring spheres: $U$ plus the energy of the
   field between them, which lies between $\hbar^2/3\rho$ (field relaxed) and
   $\hbar^2/2\rho$ (all on the one contact). Read off: any term in the contact number
   itself, which would be a rest frequency; the change in $\rho$; the sign of the term in
   $p^4$. The edge of the spread state is estimated by the standard self-consistent field
   argument for one sphere among $z = 3$ neighbours.
4. **The moving unit (S4 to S6).** First order in $J$. One unit on sphere $i$ passes to a
   neighbour with amplitude $t = \tfrac12 J F$, where $F = \exp(-g^2T/4)$ is the overlap of
   the field's state before and after, with $T = 0.065335$ from the last result. Its
   energies are $E_n(\mathbf k) = E_0 - t\,\varepsilon_n(\mathbf k)$, with
   $E_0 = \tfrac12 U + f$ and $\varepsilon_n$ the four eigenvalues of the net's neighbour
   matrix $3 - D^{\!\top}D$. From $\varepsilon$ on a grid of $96^3$ wave vectors: the lowest
   level and its curvature along [100], [110], [111] and 20 random directions; the whole
   range; the largest group speed $s = \max|\partial\varepsilon/\partial(kd)|$; the levels at
   the special wave vectors $\Gamma$, H, P, N and how many-fold each is.
   - **Mass (S4):** the rest energy $E_0 - t\,\varepsilon_{\max}$.
   - **Inertia (S5):** $m^* = \hbar^2/(\text{curvature of } E)$ at the lowest level, and
     $m^*c^2$ against the rest energy, with $c = 1$ in these units.
   - **High energy (S6):** the range of $E$ over all levels against the rest energy; the
     largest group speed $s\,t\,d/\hbar$ against $c$.

## 4. Pass tests (frozen)

- S1: "S1 moves: with assumption A the count on a sphere is a whole number, the total is kept, and one unit can pass from a sphere to a neighbouring sphere under the medium's own rule of motion with M2 kept exactly"
- S2: "S2 light with the angles in step: about the state in which every sphere's angle is at rest in step with its neighbours, the two waves of light keep zero rest frequency"
- S3: "S3 light with the angles spread: with the count zero on every sphere, the two waves of light keep zero rest frequency to second order in J, for J below a stated edge"
- S4: "S4 mass: the rest energy of one moving unit equals the electron's rest energy for a contact length d below the bound that light sets on this medium, about 5e-28 m, for some J and I inside the range where light is free"
- S5: "S5 inertia: the inertia of the moving unit at low speed, times c squared, equals its rest energy with no condition added on J and I"
- S6: "S6 high energy: the moving unit can carry a kinetic energy of 204,500 times its rest energy, as the fastest electrons of the LEP ring did, with its speed below that of light"

Overall:

- Moves: "MOVES WITH LIGHT FREE if S1 holds and at least one of S2 and S3 holds; otherwise NOT SHOWN"
- Electron: "ELECTRON'S CHARGE FOUND if S1, S4, S5 and S6 all hold where light is free; otherwise NOT YET, with what is missing"

Reported whatever the outcome: the factor $F$; whether a unit and its opposite weigh the
same; the levels of the moving unit at the special wave vectors, against the published
levels for this net; the change in light's speed from the spread angles and the sign of the
term in $p^4$, against *Grant's* ruling that waves slow under strain; what the in-step state
is in standard terms, against his spoken picture of "a short circuit causing a -1 coefficient
of reflection"; which values of $J$ and $I$, if any, pass S5 by choice, and what rest energy
that forces.

## 5. What the result is held against

*Measured.* Light is free (no rest energy, to bounds near $10^{-18}$ eV; from memory, not
retrieved today). The electron's rest energy is 0.511 MeV. The LEP ring held electrons at
104.5 GeV, 204,500 times their rest energy (first note of this branch). The top speed of
matter equals that of light to about $5\times10^{-15}$ (Altschul 2009, in §14.2 of the
discussion record). Inertia equals rest energy over $c^2$ (direct tests near one part in
$10^{6}$ to $10^{7}$; from memory, not retrieved today).

*This branch.* The bound on the contact length from the arrival times of light, about
$5\times10^{-28}$ m. The last result: a whole count on each sphere, tied to the cell count,
light free at 1/137, the count unable to move, $0.869\,\alpha\hbar c/d$ in its field.

*Standard, retrieved 2026-12-22* (title pages and abstracts; stored copies).

- E. Fradkin and S. H. Shenker, "Phase diagrams of lattice gauge theories with Higgs
  fields", Phys. Rev. D 19, 3682 (1979). A field of light on a grid with a charged field on
  its nodes has a state with free charges and massless light, described there as "generally
  present", and a second region in which light is not free.
- M. Tsuchiizu, "Three-dimensional higher-spin Dirac and Weyl dispersions in the strongly
  isotropic K4 crystal", Phys. Rev. B 94, 195426 (2016), arXiv:1609.09762. One particle
  hopping between nearest neighbours of this net: a single and a threefold level at
  $\Gamma$, two twofold levels at P at $\pm\sqrt3$ hops, with straight-line dispersions
  about the threefold and twofold levels.
- M. P. A. Fisher, P. B. Weichman, G. Grinstein and D. S. Fisher, "Boson localization and
  the superfluid-insulator transition", Phys. Rev. B 40, 546 (1989); S. Chadha and
  H. B. Nielsen, "Lorentz invariance as a low energy phenomenon", Nucl. Phys. B 217, 125
  (1983); P. W. Anderson, "Plasmons, Gauge Invariance, and Mass", Phys. Rev. 130, 439
  (1963). Bibliographic details only were retrieved for these three; what they contain is
  from memory.

## 6. What is expected, written before computing (mine)

What I already have, so that it is not mistaken for a result: the algebra sketched while
choosing the tests (that $C$ and $D$ split the motions, the second-order formula of method
3, the first-order hop of method 4, the self-consistent estimate of the edge), and the
published levels just cited. Nothing has been computed for this note.

- **Z1.** S1 holds.
- **Z2.** S2 fails, for every $J > 0$ and every $I$. Both waves of light get
  $\omega^2 = (\kappa\lambda + J)/\rho$, a rest frequency $\sqrt{J/\rho}$. Four further
  branches appear at $\omega^2 = J/\rho + (J/I)\,\mu$, with $\mu = 3 - \varepsilon$. Four
  motions cost nothing: the re-zeroings.
- **Z3.** S3 holds. No term in the contact number itself. $\rho$ rises by the fraction
  $J^2\hbar^2/\rho W^3$, so light is slowed. The term in $p^4$ is negative, so light is
  slower still in a strong field. The edge by the self-consistent estimate is $J = U/6$.
- **Z4.** S4 fails. Below the edge the rest energy is above $f = 0.869\,\alpha\hbar c/d$ for
  every $J$ and $I$.
- **Z5.** S5 fails. $\varepsilon \approx 3 - \tfrac12(kd)^2$ at the lowest level, the same in
  every direction, so $m^* = \hbar^2/t d^2$ and $m^*c^2 = (\hbar c/d)^2/t$, which does not
  know the rest energy. They can be made equal by choice; below the edge that forces a rest
  energy above about $1.7\,\hbar c/d$.
- **Z6.** S6 fails. $\varepsilon$ runs from $-3$ to $3$, so all the energies of one unit lie
  within $6t$, less than twice its rest energy below the edge. $s$ is between 0.5 and 1.5.
- **Z7.** $F = 0.9985$. A unit and its opposite weigh the same.
- **Z8.** Levels: at $\Gamma$, 3 once and $-1$ three times; at H, $-3$ once and 1 three
  times; at P, $\pm\sqrt3$ twice each; at N, four single levels.
- **Z9.** Overall: MOVES WITH LIGHT FREE, by S1 and S3; NOT YET the electron's charge, for
  its weight, for an inertia that does not know its rest energy, and for a band of energies
  that ends.

## 7. What this does not attempt

What the angle is. The two constants. Orders in $J$ beyond those named. The exact edge of
the spread state. Spin. The muon. A pair made from nothing. How the bend differs for the two
polarisations and with direction in the net. The lines of flux of the in-step state.
