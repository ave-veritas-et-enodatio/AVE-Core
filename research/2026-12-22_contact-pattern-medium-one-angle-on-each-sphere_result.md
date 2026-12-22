# One angle on each sphere, on the one-number-per-contact medium: can the count move, and is it the electron — RESULT: MOVES WITH LIGHT FREE; NOT YET THE ELECTRON'S CHARGE

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Algebra, eigenvalues of four-by-four and
ten-by-ten matrices at sampled wave vectors, and sums over wave vectors. No engine code, no
time-stepped simulation, no relaxation by repeated steps, no KB or manuscript edit, no claim
minted, no matrix row, no status changed.

Prereg-file: research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_prereg.md
Prereg-commit: 0d648e1f87fd9d4174887eb96251044699e90312

**What this is.** The result of the step that follows
`research/2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md`. The claim, the new
assumption, the method and the pass tests were committed before anything was computed
(commit `0d648e1`). Nothing in the frozen part was changed afterwards. Read-outs that the
frozen part did not list are marked "extra".

**Grant's choice.** *Grant* (2026-12-22): "One angle on each sphere", on the choice put to him
after the result on whole turns.

**What this is not.** The angle, its inertia $I$ and its coupling $J$ were put in. Nothing
here says what the angle is, and the two constants are not derived.

**Read with.** `research/2026-12-22_grain-sized-locks-and-the-missing-second-length_note.md`,
written between the frozen part and this result. It argues that every lock on this branch is
one grain wide and that the blockers follow from that. This result is the case of a moving
charge one grain wide.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch. Everything computed here is mine and has not been checked by anyone else.

---

## 0. One screen

1. **MOVES WITH LIGHT FREE.** With one angle on each sphere the charge is the sphere's own
   whole count, it passes from sphere to sphere, and the line of flux follows it. Light
   stays free in one of the two states of the angles, and only there.
2. **The two states.**
   - *Angles in step.* Light gets a rest frequency $\sqrt{J/\rho}$, at every wave vector, for
     every $J$ above zero. This state is a superconductor, and it is the first thing on
     this branch that turns a wave back with its sign reversed. No free light.
   - *Angles spread* (the count zero on every sphere). Light keeps zero rest frequency. It
     is slowed a little, and slowed more in a strong field: a bend, with the sign *Grant*
     ruled. This state lasts up to about $J = \hbar^2/6I$.
3. **NOT YET THE ELECTRON'S CHARGE.** Where light is free, the moving unit fails three tests.
   - **Weight.** Its rest energy is above the $0.869\,\alpha\hbar c/d$ of its field for every
     $J$ and $I$. That is the electron's only at $d = 2.448$ fm or more, $4.9\times10^{12}$
     times the bound.
   - **Inertia.** Its inertia at low speed is $\hbar^2/t d^2$, with $t$ the hop. It does not
     know the rest energy. The two can be made to agree by choosing $J$ and $I$, and then
     the rest energy is at least $1.74\,\hbar c/d$.
   - **High energy.** All the energies one unit can have lie within six hops, less than
     twice its rest energy. The fastest electrons of the LEP ring carried 204,500 times
     theirs. Its top speed is 1.63 hops times $d/\hbar$: set by $J$, unrelated to $c$,
     and above $c$ for some allowed values.
4. **What it adds.** A charge that moves, which nothing on this branch had. A bend with the
   right sign. A second length, $c\sqrt{\rho/J}$, but only in the state where light is not
   free. And places in the unit's own spectrum where it moves as a two-part or three-part
   wave with one speed in every direction (extra, §7).
5. **Every frozen expectation was right but one detail:** the largest group speed is 1.63,
   outside the range I wrote down (§8).

The next step is *Grant's* to choose.

## 1. The frozen tests and how each came out

- Frozen (S1): "S1 moves: with assumption A the count on a sphere is a whole number, the total is kept, and one unit can pass from a sphere to a neighbouring sphere under the medium's own rule of motion with M2 kept exactly" **Holds**, for every $J$ and $I$ (§2).
- Frozen (S2): "S2 light with the angles in step: about the state in which every sphere's angle is at rest in step with its neighbours, the two waves of light keep zero rest frequency" **Fails**, for every $J > 0$ and every $I$: rest frequency $\sqrt{J/\rho}$ (§3).
- Frozen (S3): "S3 light with the angles spread: with the count zero on every sphere, the two waves of light keep zero rest frequency to second order in J, for J below a stated edge" **Holds**, for $J$ below about $\hbar^2/6I$ (§4).
- Frozen (S4): "S4 mass: the rest energy of one moving unit equals the electron's rest energy for a contact length d below the bound that light sets on this medium, about 5e-28 m, for some J and I inside the range where light is free" **Fails**: the rest energy is above $0.869\,\alpha\hbar c/d$ for every $J$ and $I$ (§5.1).
- Frozen (S5): "S5 inertia: the inertia of the moving unit at low speed, times c squared, equals its rest energy with no condition added on J and I" **Fails**: the inertia is $\hbar^2/t d^2$ and does not know the rest energy; they agree only by choice (§5.2).
- Frozen (S6): "S6 high energy: the moving unit can carry a kinetic energy of 204,500 times its rest energy, as the fastest electrons of the LEP ring did, with its speed below that of light" **Fails**: every energy of one unit lies within $6t$, less than twice its rest energy; its top speed is set by the hop (§5.3).

Overall:

- Frozen (Moves): "MOVES WITH LIGHT FREE if S1 holds and at least one of S2 and S3 holds; otherwise NOT SHOWN" **MOVES WITH LIGHT FREE**, by S1 and S3.
- Frozen (Electron): "ELECTRON'S CHARGE FOUND if S1, S4, S5 and S6 all hold where light is free; otherwise NOT YET, with what is missing" **NOT YET.** Missing: an allowed weight (S4), an inertia tied to the rest energy (S5), and energies that do not end, with light's speed as the top speed (S6).

## 2. Motion (S1)

The cost at a contact is $J(1 - \cos b_{ij})$ with $b_{ij} = a_{ij} - \theta_j + \theta_i$.
Write $j_{ij} = J\sin b_{ij}$. The equations of motion are

$$\dot\pi_i = -\sum_{\text{out}} j_{ij} + \sum_{\text{in}} j_{ki},\qquad \dot p_{ij} = -j_{ij} - (\text{ring terms}).$$

So $j_{ij}$ is a flow along the contact: what leaves sphere $i$'s count arrives in sphere
$j$'s, and the total is kept. The ring terms sum to nothing around a sphere, so
$\pi_i - (\text{outward sum of } p \text{ at } i)$ is kept at every sphere. With the strong
reading of M2 it is zero: the outward sum of the partners at a sphere equals the partner of
that sphere's own angle. That is Gauss's law with the sphere's count as the charge.

Under A3 the count $n = \pi/\hbar$ is a whole number. The term in $J$ is
$-\tfrac12J\,(e^{ib} + e^{-ib})$, and $e^{ib_{ij}}$ raises $n_i$ by one, lowers $n_j$ by one,
and raises $p_{ij}$ by $\hbar$. One unit passes from $j$ to $i$ and the partner on the
contact between them changes by one unit: the line of flux follows the charge. M2 is kept
exactly, for every $J$ and $I$. **S1 holds.**

A unit and its opposite weigh the same (reported): reversing every angle and every contact
number reverses every count and leaves the energy as it was.

## 3. Light with the angles in step (S2)

For small motions about $b = 0$, with $C$ the ring-sum matrix and $D$ the difference matrix
($CD = 0$):

$$\ddot b = -\Bigl[\frac{\kappa}{\rho}\,C^{\!\top}C + \frac{J}{\rho} + \frac{J}{I}\,DD^{\!\top}\Bigr]\,b .$$

$C^{\!\top}C$ and $DD^{\!\top}$ act on separate parts of the six contact numbers at each wave
vector: two that carry ring sums and four that are differences. So the ten motions are

| motions | $\omega^2$ |
|---|---|
| four re-zeroings | 0 (they are not motions of anything) |
| the two waves of light | $(\kappa\lambda + J)/\rho$ |
| four new branches | $J/\rho + (J/I)\,\mu$, with $\mu = 3 - \varepsilon$ |

| check | value |
|---|---|
| ten-by-ten problem against this table, 200 random wave vectors, three pairs of $J/\kappa$ and $I/\rho$ | agree to $1.3\times10^{-15}$ |
| the four free motions | below $2\times10^{-14}$ |
| lowest other $\omega^2$, times $\rho/J$ | 1.006 to 1.10, never below 1 |

Light has the rest frequency $\sqrt{J/\rho}$ at every wave vector, for every $J > 0$ and
every $I$. **S2 fails.**

**In standard terms** (reported). This state is a superconductor, and $\sqrt{J/\rho}$ is its
plasma frequency (*Standard:* Anderson 1963). A wave below that frequency does not travel in
it. It dies away over the length

$$\ell_J = c\,\sqrt{\rho/J} = d\,\sqrt{32\,\kappa/J},$$

and a wave that meets a deep region of this state from outside is turned back whole with
its sign reversed. *Grant* (2026-12-21, said aloud) pictured a charged voxel's boundary as "a
short circuit causing a -1 coefficient of reflection". A region with its angles in step is
that boundary, and this is the first place on the branch where one appears. $\ell_J$ is also
the first length on this branch that is not $d$: it is $10^{15}\,d$ for $J/\kappa =
3\times10^{-29}$. Both come only in the state where light is not free.

## 4. Light with the angles spread (S3)

Take the count zero on every sphere and the term in $J$ as small. A contact carrying a
partner $p$ can, for a moment, pass one unit across itself. The two ways cost
$W \mp \hbar p/\rho$, with $W = U +{}$ the energy of the field between the pair, where
$U = \hbar^2/I$. At second order the contact gains

$$-\frac{J^2}{4}\Bigl[\frac{1}{W + \hbar p/\rho} + \frac{1}{W - \hbar p/\rho}\Bigr] = -\frac{J^2}{2W}\Bigl[1 + \Bigl(\frac{\hbar p}{\rho W}\Bigr)^{2} + \Bigl(\frac{\hbar p}{\rho W}\Bigr)^{4} + \dots\Bigr].$$

- **No term in the contact number itself.** Only $p$ appears. Light keeps zero rest
  frequency. Beyond second order the same holds for as long as this state lasts, because
  every term that can arise obeys M2 and a term in the contact number alone does not.
- **Light is slowed.** The term in $p^2$ raises $\rho$ by the fraction
  $\delta = J^2\hbar^2/\rho W^3$, so $c$ falls by $\delta/2$.
- **A bend, with the ruled sign.** The term in $p^4$ is negative: where the field is
  strong, $\rho$ is higher still and light slower still. *Grant* ruled on 2026-12-21 that
  waves slow under strain.
- **Where the bend sets in.** At $\hbar p/\rho \sim W$. Since $W$ is at least
  $\hbar^2/3\rho$, that is $p$ of at least a third of a unit on one contact, which is the
  field right beside a unit of charge. The knee is still at the grain's full scale.
- **The edge of this state.** By the frozen estimate, $J = U/6$ (the number check gives
  0.1666667). Putting the field's energy into the same estimate would move it to $W/6$
  (extra).

| read-out | value |
|---|---|
| energy of the field between a neighbouring pair, relaxed: $\hbar^2/\rho$ times $G(0) - G(1)$ | 0.333333 against $\tfrac13$ exactly |
| the same with all of it on the one contact | $\tfrac12$ |
| $\delta$ at $U = 1$, $J$ at half the edge | $1.1\times10^{-4}$ |
| $\delta$ at $U = 0.01$, $J$ at the edge | 0.008 to 0.012 |

(Energies in $\hbar c/d$ here and below.) **S3 holds**, for $J$ below about $U/6$.

*Standard, retrieved 2026-12-22:* Fradkin and Shenker (1979) describe this state for such a
medium as one with massless light and free charges of finite energy, "generally present".

## 5. The moving unit (S4, S5, S6)

To first order in $J$ one unit hops between neighbouring spheres with amplitude
$t = \tfrac12JF$. $F$ is the overlap of the field's state before and after:
$F = \exp(-g^2T/4) = 0.99850$ (reported). The field hardly hinders the hop. The unit's
energies are

$$E_n(\mathbf k) = \tfrac12U + f - t\,\varepsilon_n(\mathbf k),\qquad f = 0.0063400 = 0.8688\,\alpha ,$$

with $\varepsilon_n$ the four levels of the net's neighbour matrix.

| read-out ($96^3$ wave vectors, and a second grid shifted by half a step) | value |
|---|---|
| ranges of the four levels | $[-3,-1]$, $[-\sqrt3, 1]$, $[-1, \sqrt3]$, $[1, 3]$ |
| levels at $\mathbf k + \mathrm H$ against minus the levels at $\mathbf k$ | equal to $3\times10^{-15}$ |
| the level that holds the lowest state, near zero wave vector | $3 - c_2(kd)^2 - c_4(kd)^4$ |
| $c_2$ along [100], [110], [111] and 20 random directions | 0.49998 to 0.49999 (exact value $\tfrac12$) |
| $c_4$ along [100], [110], [111] | $-0.0208$, $-0.0417$, $-0.0486$ |
| largest group speed, all levels | 1.6330 (the grid), 1.6325 (shifted); $\sqrt{8/3}$ |
| largest group speed, the level that holds the lowest state | 1.4135, 1.4140; $\sqrt2$ |

### 5.1 Mass (S4)

The rest energy is the lowest level, $\tfrac12U + f - 3t$. Below the edge $t < UF/12$, so it
is above $f + U(\tfrac12 - \tfrac14F) > f$ for every $J$ and $I$. It equals the electron's
only for $d \ge 2.448$ fm, which is $4.9\times10^{12}$ times the bound. **S4 fails.**

### 5.2 Inertia (S5)

Near its lowest level $E = E_{\text{rest}} + \tfrac12 t\,(kd)^2$, the same in every direction
to this order. So the inertia is $m^* = \hbar^2/t d^2$ and

$$m^*c^2 = \frac{(\hbar c/d)^2}{t} .$$

The rest energy does not appear in it. **S5 fails.**

By choice (reported): the two agree on the line $t\,(\tfrac12U + f - 3t) = 1$. Below the
edge that needs $t \le 0.5754$, so the rest energy is at least 1.738. An electron built that
way needs $d \ge 671$ fm.

| $U$ | $J$ over the edge | $t$ | rest energy | $m^*c^2$ over rest energy | all energies span, over rest energy | top speed over $c$ |
|---|---|---|---|---|---|---|
| 0.01 | 1 | 0.00083 | 0.0088 | 136,000 | 0.56 | 0.0014 |
| 1 | 0.5 | 0.0416 | 0.382 | 63 | 0.65 | 0.068 |
| 6.92 | 1 | 0.5754 | 1.738 | 1 (by choice) | 1.99 | 0.94 |
| 10 | 0.5 | 0.416 | 3.76 | 0.64 | 0.66 | 0.68 |
| 100 | 0.1 | 0.832 | 47.5 | 0.025 | 0.105 | 1.36 |

### 5.3 High energy (S6)

All four levels lie between $-3$ and $3$, so every energy one unit can have lies within
$6t$. Below the edge that is less than 1.994 times its rest energy; within the level that
holds the lowest state, less than 0.665 times. LEP's electrons carried 204,500 times theirs.

The top speed is $1.633\,t\,d/\hbar$. It is set by the hop. Against $c$ it is anything
from far below to above: for $t$ over $0.612\,\hbar c/d$ the unit would outrun light, which
the measurements rule out (the bound of $5\times10^{-15}$ on any difference). **S6 fails.**

## 6. What has to be true (no mechanism named)

1. **One law of motion.** For the inertia to equal the rest energy over $c^2$ with nothing
   chosen, and for the energy to go on rising as the speed nears $c$, the unit's energy
   has to depend on its momentum as light's does plus a rest term:
   $E^2 = E_{\text{rest}}^2 + (c\,\hbar k)^2$, with the same $c$. A whole count that hops
   between spheres gives a band, which ends.
2. **The weight.** As before: all but one part in $5\times10^{12}$ of the field's energy
   must be cancelled or absent.
3. **Free light and a moving charge together** need the angles spread, which is a state that
   exists only by the quantum rule. With the angles in step the medium is a conductor.

These are the marks of a moving charge one grain wide, as the note named under "Read with"
argues.

## 7. The unit's own spectrum (extra)

| wave vector | levels (how many-fold) | straight-line slope, in $t\,d/\hbar$ |
|---|---|---|
| $\Gamma$ | 3 (one), $-1$ (three) | $\pm\sqrt2$ and 0 about the threefold level |
| H | 1 (three), $-3$ (one) | $\pm\sqrt2$ and 0 |
| P | $\sqrt3$ (two), $-\sqrt3$ (two) | $\pm\sqrt{2/3}$ about each |
| N | $\pm\sqrt5$, $\pm1$ (one each) | none |

The slopes are the same along the four directions tried. They agree with the published
levels for this net (Tsuchiizu 2016: a single and a threefold level at $\Gamma$, twofold
levels at $\pm\sqrt3$ at P, with slopes of $\tfrac12$ and $1/2\sqrt3$). The published slopes
are in the ratio $\sqrt3$, as these are, and equal these if that paper's unit of length is
the cube side, $2\sqrt2\,d$.

*Mine.* About the twofold levels at P the unit moves as a two-part wave with one speed,
$\sqrt{2/3}\;t\,d/\hbar$, in every direction, and no rest energy of its own relative to that
level. That is the form asked for in §6, point 1, with a speed set by the hop and not by
light's. The two parts are amplitudes on the spheres of the repeating cell. Nothing turns,
and whether a full turn reverses the sign was not tested. These levels are in the middle of
the unit's spectrum, not at its lowest state. This is recorded as a place to look when
items 5 and 6 are taken up, and as nothing more.

## 8. The frozen expectations

| | Expectation | Outcome |
|---|---|---|
| Z1 | S1 holds | right |
| Z2 | S2 fails for every $J > 0$; rest frequency $\sqrt{J/\rho}$; four further branches; four free motions | right |
| Z3 | S3 holds; no term in the contact number; $\rho$ raised by $J^2\hbar^2/\rho W^3$; $p^4$ term negative; edge $U/6$ | right |
| Z4 | S4 fails; rest energy above $f$ | right |
| Z5 | S5 fails; $\varepsilon \approx 3 - \tfrac12(kd)^2$ in every direction; by choice a rest energy above about 1.7 | right: 1.738 |
| Z6 | S6 fails; levels from $-3$ to 3; $s$ between 0.5 and 1.5 | right on the test; **wrong on $s$**, which is 1.633 over all levels (1.414 in the level that holds the lowest state) |
| Z7 | $F = 0.9985$; a unit and its opposite weigh the same | right |
| Z8 | levels at $\Gamma$, H, P, N | right |
| Z9 | MOVES WITH LIGHT FREE by S1 and S3; NOT YET the electron's charge | right |

## 9. Checks, and departures from the frozen method

- The neighbour matrix was built directly and checked against $3 - D^{\!\top}D$ at 50 random
  wave vectors ($2\times10^{-15}$).
- A second grid, shifted by half a step, was added for the ranges and the group speed
  (extra). The largest group speed sits at a straight-line crossing, so each grid
  approaches it from below; the values quoted are the two grids' and the exact forms.
- The straight-line slopes at the special wave vectors, the check of $G(0) - G(1)$ and the
  number check of the edge are extras.
- The curvature was read at two radii to remove the next term.
- First order in $J$ for the moving unit and second order for light, as frozen. Nothing
  beyond.
- No frozen test was changed.
- No engine code was run and nothing was stepped in time.

## 10. Sources

On this branch: the frozen note; the results on whole turns, on the lock and on waves and
the charge count; the note named under "Read with"; the first note of the branch for LEP's
energy; §14.2 of the discussion record for the bound on any difference between the top
speeds of matter and light; §9 of that record for *Grant's* words on the reflecting boundary.

*Retrieved 2026-12-22* (title pages and abstracts; stored copies): E. Fradkin and
S. H. Shenker, Phys. Rev. D 19, 3682 (1979); M. Tsuchiizu, Phys. Rev. B 94, 195426 (2016),
arXiv:1609.09762. Bibliographic details only: P. W. Anderson, Phys. Rev. 130, 439 (1963);
M. P. A. Fisher, P. B. Weichman, G. Grinstein and D. S. Fisher, Phys. Rev. B 40, 546 (1989);
S. Chadha and H. B. Nielsen, Nucl. Phys. B 217, 125 (1983).

*From memory, not retrieved today:* that a plasma turns back waves below its plasma
frequency with the sign reversed; the self-consistent estimate of the edge; the constants
used.

Scripts and outputs: appendix below; copies are kept with the project's working files.

---

## Appendix: script and output

Run with the corpus's source folder unchanged. Python 3.13, numpy 2.5. The script uses the
loader and the repeating-cell builder printed in the appendix of the first result on this
medium (corpus_loader.py, cp_bloch.py).

### Script: sa_sums.py

```python
"""One angle on each sphere, on the one-number-per-contact medium: the sums behind S2 to S6.
Units: contact length d = 1; for the checks of S2, kappa = rho = 1; energies of the moving unit in
units of the hop t, then in hbar c / d.  Eigenvalues of small matrices at sampled wave vectors and
sums over wave vectors.  No time step."""
import sys, json, math
import numpy as np
from cp_bloch import Cell, PRIM, PINV, A_CUBE
B = 2 * np.pi * PINV.T
ALPHA = 1 / 137.035999
T_LAST = 0.0653350050439322          # (1/6) < sum over the two waves of lambda^(-1/2) >, last result
G0 = 0.7821982576764865              # potential of one unit at its own place, last result
C = Cell(); out = {}
rng = np.random.default_rng(5)

# ---------- S2: the ten motions with the angles in step ----------
def ten(k, J, I):
    d0, d1 = C.d0(k), C.d1(k)
    assert np.abs(d1 @ d0).max() < 1e-10
    Bm = np.hstack([np.eye(6), -d0])                         # b = a - D theta
    K = J * Bm.conj().T @ Bm
    K[:6, :6] += d1.conj().T @ d1                            # kappa = 1
    Minv = np.diag([1.0] * 6 + [1.0 / math.sqrt(I)] * 4)     # rho = 1
    w2 = np.sort(np.linalg.eigvalsh(Minv @ K @ Minv))
    lam = np.sort(np.linalg.eigvalsh(d1.conj().T @ d1))[-2:]
    mu = np.sort(np.linalg.eigvalsh(d0.conj().T @ d0))
    pred = np.sort(np.concatenate([np.zeros(4), lam + J, J + (J / I) * mu]))
    return w2, pred, lam, mu
rec = []
for (J, I) in ((0.05, 0.3), (1.0, 1.0), (7.0, 12.0)):
    dev = 0.0; zero = 0.0; gap = 1e9
    for _ in range(200):
        k = rng.uniform(-3, 3, 3)
        w2, pred, lam, mu = ten(k, J, I)
        dev = max(dev, float(np.abs(w2 - pred).max() / max(1.0, pred.max())))
        zero = max(zero, float(np.abs(w2[:4]).max())); gap = min(gap, float(w2[4]))
    rec.append({"J_over_kappa": J, "I_over_rho": I, "max_relative_dev_from_paper": dev,
                "largest_of_the_four_free_motions": zero, "lowest_other_omega2_times_rho_over_J": gap / J})
out["S2_ten_motions"] = rec

# ---------- the neighbour matrix and its four levels ----------
def neighbour(k):
    """k: (M,3).  A[k,a,b] = sum over contacts of the phase; also its three derivatives"""
    M = len(k); A = np.zeros((M, 4, 4), complex); dA = np.zeros((3, M, 4, 4), complex)
    for (a, b, T) in C.edges:
        v = np.array(T) @ PRIM; ph = np.exp(1j * (k @ v))
        A[:, a, b] += ph; A[:, b, a] += ph.conj()
        for i in range(3):
            dA[i][:, a, b] += 1j * v[i] * ph; dA[i][:, b, a] += -1j * v[i] * ph.conj()
    return A, dA
k = rng.uniform(-3, 3, (50, 3)); A, _ = neighbour(k)
dev = max(float(np.abs(A[i] - (3 * np.eye(4) - C.d0(k[i]).conj().T @ C.d0(k[i]))).max()) for i in range(50))
out["neighbour_matrix_vs_3_minus_DtD_max_dev"] = dev

def grid(N, shift):
    idx = (np.arange(N) + shift) / N
    n1, n2, n3 = np.meshgrid(idx, idx, idx, indexing="ij")
    return np.stack([n1, n2, n3], axis=-1).reshape(-1, 3) @ B
def survey(N, shift):
    k = grid(N, shift); res = {"lo": [9] * 4, "hi": [-9] * 4, "s": 0.0, "s_band": [0.0] * 4, "s_at": None}
    for chunk in np.array_split(np.arange(len(k)), 40):
        A, dA = neighbour(k[chunk]); w, u = np.linalg.eigh(A)
        v = np.stack([np.einsum("man,mab,mbn->mn", u.conj(), dA[i], u).real for i in range(3)], axis=-1)
        sp = np.linalg.norm(v, axis=-1)                       # (M, 4)
        for n in range(4):
            res["lo"][n] = min(res["lo"][n], float(w[:, n].min())); res["hi"][n] = max(res["hi"][n], float(w[:, n].max()))
            res["s_band"][n] = max(res["s_band"][n], float(sp[:, n].max()))
        j = np.unravel_index(sp.argmax(), sp.shape)
        if sp[j] > res["s"]: res["s"] = float(sp[j]); res["s_at"] = [float(x) for x in k[chunk][j[0]]] + [int(j[1])]
    return res
N = int(sys.argv[1]) if len(sys.argv) > 1 else 96
g0, g1 = survey(N, 0.0), survey(N, 0.5)
out["levels_grid_%d" % N] = {"lowest_of_each": g0["lo"], "highest_of_each": g0["hi"]}
out["levels_shifted_grid_%d" % N] = {"lowest_of_each": g1["lo"], "highest_of_each": g1["hi"]}
out["largest_group_speed_in_t_d_over_hbar"] = {"grid": g0["s"], "shifted_grid": g1["s"], "by_level_grid": g0["s_band"],
                                              "by_level_shifted_grid": g1["s_band"], "where_grid": g0["s_at"], "where_shifted": g1["s_at"]}

# two-colouring: levels at k + H are minus the levels at k
H = (2 * np.pi / A_CUBE) * np.array([1.0, 0, 0])
k = rng.uniform(-3, 3, (200, 3))
w = np.linalg.eigvalsh(neighbour(k)[0]); wH = np.linalg.eigvalsh(neighbour(k + H)[0])
out["two_colouring_levels_at_k_plus_H_are_minus_those_at_k_max_dev"] = float(np.abs(np.sort(-wH, axis=1) - w).max())

# special wave vectors
def cluster(w, tol=1e-9):
    w = np.sort(w)[::-1]; groups = []
    for x in w:
        if groups and abs(groups[-1][0] - x) < tol: groups[-1][1] += 1
        else: groups.append([float(x), 1])
    return groups
pts = {"Gamma": np.zeros(3), "H": H, "P": (np.pi / A_CUBE) * np.array([1.0, 1, 1]), "N": (np.pi / A_CUBE) * np.array([1.0, 1, 0]),
       "minus_P": -(np.pi / A_CUBE) * np.array([1.0, 1, 1])}
sp_out = {}
for name, kp in pts.items():
    A, dA = neighbour(kp[None, :]); w, u = np.linalg.eigh(A[0]); groups = cluster(w)
    slopes = []
    for (val, mult) in groups:
        if mult == 1: continue
        P = u[:, np.abs(w - val) < 1e-9]
        sl = set()
        for nvec in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [0.3, -0.5, 0.81]):
            nv = np.array(nvec, float); nv /= np.linalg.norm(nv)
            Mx = sum(nv[i] * (P.conj().T @ dA[i][0] @ P) for i in range(3))
            sl.add(tuple(np.round(np.sort(np.linalg.eigvalsh(Mx)), 6)))
        slopes.append({"level": val, "fold": mult, "slopes_along_four_directions": [list(x) for x in sorted(sl)]})
    sp_out[name] = {"levels_and_fold": groups, "straight_line_slopes_in_t_d_over_hbar": slopes}
out["special_wave_vectors"] = sp_out

# the lowest level near k = 0: 3 - c2 k^2 - c4 k^4
def top(kv): return float(np.linalg.eigvalsh(neighbour(kv[None, :])[0])[0, -1])
dirs = {"[100]": [1, 0, 0], "[110]": [1, 1, 0], "[111]": [1, 1, 1]}
for i in range(20): dirs["random_%02d" % i] = list(rng.normal(size=3))
c2, c4 = {}, {}
for name, v in dirs.items():
    n = np.array(v, float); n /= np.linalg.norm(n)
    e1, e2 = 3 - top(0.02 * n), 3 - top(0.04 * n)
    a2 = (16 * e1 / 0.02 ** 2 - e2 / 0.04 ** 2) / 15 * 1.0       # removes the k^4 term
    a4 = (e2 / 0.04 ** 2 - e1 / 0.02 ** 2) / (0.04 ** 2 - 0.02 ** 2)
    c2[name] = a2; c4[name] = a4
out["curvature_c2_min_max"] = [min(c2.values()), max(c2.values())]
out["curvature_c2_three_directions"] = {n: c2[n] for n in ("[100]", "[110]", "[111]")}
out["next_term_c4_three_directions"] = {n: c4[n] for n in ("[100]", "[110]", "[111]")}
out["next_term_c4_min_max"] = [min(c4.values()), max(c4.values())]

# potential of one unit at a neighbouring sphere, against the identity 3 G(0) - 3 G(1) = 1
def g01(N):
    k = grid(N, 0.0); A, _ = neighbour(k); L = 3 * np.eye(4)[None] - A; L[0] = np.eye(4)
    Gk = np.linalg.inv(L); Gk[0] = 0.0
    Gr0 = Gk.mean(axis=0).real                               # G at zero shift, [a, b]
    vals = []
    for (a, b, T) in C.edges:
        ph = np.exp(-1j * (k @ (np.array(T) @ PRIM)))
        vals.append(float((Gk[:, a, b] * ph).mean().real))
    return float(Gr0[0, 0]), vals
ga, na = g01(48); gb, nb = g01(96)
out["G_same_place_grids"] = [ga, gb]
out["G_neighbour_grid_96_six_contacts"] = nb
out["G0_minus_G1_grid_96"] = gb - float(np.mean(nb)); out["G0_minus_G1_identity"] = 1 / 3

# the self-consistent edge of the spread state: one sphere, z = 3 neighbours, U = 1
nmax = 30; n = np.arange(-nmax, nmax + 1)
cosm = np.zeros((len(n), len(n))); 
for i in range(len(n) - 1): cosm[i, i + 1] = cosm[i + 1, i] = 0.5
def chi(Ugap):
    h = 1e-5; Hm = np.diag(0.5 * Ugap * n ** 2) - h * cosm
    w, u = np.linalg.eigh(Hm); return float(u[:, 0] @ cosm @ u[:, 0]) / h
out["self_consistent_edge_J_over_U"] = 1.0 / (3 * chi(1.0)); out["paper_value"] = 1 / 6

# ---------- numbers in hbar c / d, with the sphere unit as the charge ----------
g2 = 4 * math.pi * ALPHA
hb2_rho = g2 / (4 * math.sqrt(2)); kappa = 1 / (4 * math.sqrt(2) * g2); f = G0 * g2 / (8 * math.sqrt(2))
F = math.exp(-g2 * T_LAST / 4)
num = {"g2": g2, "hbar2_over_rho": hb2_rho, "kappa": kappa, "field_of_one_unit_f": f, "f_over_alpha": f / ALPHA,
       "hop_factor_F": F, "exponent_g2_T_over_4": g2 * T_LAST / 4, "top_of_light_band": math.sqrt(48 * kappa * hb2_rho) }
c2v = 0.5
# S5 by choice: 1/(2 c2 t) = U/2 + f - 3 t, and the edge t = U F / 12
a_ = 6 / F - 3
t_edge = (-f + math.sqrt(f * f + 4 * a_ / (2 * c2v))) / (2 * a_)
num["S5_by_choice_at_the_edge"] = {"t": t_edge, "rest_energy": 1 / (2 * c2v * t_edge), "U": 12 * t_edge / F,
                                   "contact_length_for_electron_fm": 386.159268 / (2 * c2v * t_edge)}
rows = []
for U in (0.01, 0.1, 1.0, 10.0, 100.0):
    for frac in (0.1, 0.5, 1.0):                           # J as a fraction of the edge U/6
        J = frac * U / 6; t = 0.5 * J * F
        rest = 0.5 * U + f - 3 * t
        Wlo, Whi = U + hb2_rho / 3, U + hb2_rho / 2
        rows.append({"U": U, "J_over_edge": frac, "t": t, "rest_energy": rest, "rest_over_f": rest / f,
                     "inertia_times_c2": 1 / (2 * c2v * t), "inertia_c2_over_rest": 1 / (2 * c2v * t) / rest,
                     "all_energies_span_6t_over_rest": 6 * t / rest,
                     "rise_of_rho_fraction_range": [J * J * hb2_rho / Whi ** 3, J * J * hb2_rho / Wlo ** 3],
                     "rest_frequency_if_in_step_sqrt_J_hb2rho": math.sqrt(J * hb2_rho)})
num["table"] = rows
num["span_over_rest_upper_bound_below_edge"] = 6 / (3 * (2 / F - 1))
num["electron_rest_energy_needs_d_at_least_fm"] = 386.159268 * f
num["LEP_ratio_needed"] = 204500
out["numbers_in_hbar_c_over_d"] = num
json.dump(out, open("sums.json", "w"), indent=1)
print(json.dumps(out, indent=1))
```

### Output

Output file: sums.json

```text
S2_ten_motions:
  {J_over_kappa: 0.05, I_over_rho: 0.3, max_relative_dev_from_paper: 1.0709856e-15, largest_of_the_four_free_motions: 2.0794244e-14, lowest_other_omega2_times_rho_over_J: 1.1025345}
  {J_over_kappa: 1, I_over_rho: 1, max_relative_dev_from_paper: 1.2794877e-15, largest_of_the_four_free_motions: 1.3899679e-14, lowest_other_omega2_times_rho_over_J: 1.0336424}
  {J_over_kappa: 7, I_over_rho: 12, max_relative_dev_from_paper: 1.194456e-15, largest_of_the_four_free_motions: 1.5605058e-14, lowest_other_omega2_times_rho_over_J: 1.0061423}
neighbour_matrix_vs_3_minus_DtD_max_dev: 1.8073121e-15
levels_grid_96:
  lowest_of_each: [-3, -1.7320508, -1, 1]
  highest_of_each: [-1, 1, 1.7320508, 3]
levels_shifted_grid_96:
  lowest_of_each: [-2.9997323, -1.7130563, -0.96727654, 1.0327235]
  highest_of_each: [-1.0327235, 0.96727654, 1.7130563, 2.9997323]
largest_group_speed_in_t_d_over_hbar:
  grid: 1.6329932
  shifted_grid: 1.6325134
  by_level_grid: [1.4134564, 1.6329932, 1.6329932, 1.4134564]
  by_level_shifted_grid: [1.4140243, 1.6325134, 1.6325134, 1.4140243]
  where_grid: [2.5916817, 2.5916817, 2.5916817, 1]
  where_shifted: [4.0726427, 2.5916817, 2.6148217, 2]
two_colouring_levels_at_k_plus_H_are_minus_those_at_k_max_dev: 2.6645353e-15
special_wave_vectors:
  Gamma:
    levels_and_fold: [[3, 1], [-1, 3]]
    straight_line_slopes_in_t_d_over_hbar:
      {level: -1, fold: 3, slopes_along_four_directions: [[-1.414214, -0, 1.414214]]}
  H:
    levels_and_fold: [[1, 3], [-3, 1]]
    straight_line_slopes_in_t_d_over_hbar:
      {level: 1, fold: 3, slopes_along_four_directions: [[-1.414214, -0, 1.414214]]}
  P:
    levels_and_fold: [[1.7320508, 2], [-1.7320508, 2]]
    straight_line_slopes_in_t_d_over_hbar:
      {level: 1.7320508, fold: 2, slopes_along_four_directions: [[-0.816497, 0.816497]]}
      {level: -1.7320508, fold: 2, slopes_along_four_directions: [[-0.816497, 0.816497]]}
  N:
    levels_and_fold: [[2.236068, 1], [1, 1], [-1, 1], [-2.236068, 1]]
    straight_line_slopes_in_t_d_over_hbar: []
  minus_P:
    levels_and_fold: [[1.7320508, 2], [-1.7320508, 2]]
    straight_line_slopes_in_t_d_over_hbar:
      {level: 1.7320508, fold: 2, slopes_along_four_directions: [[-0.816497, 0.816497]]}
      {level: -1.7320508, fold: 2, slopes_along_four_directions: [[-0.816497, 0.816497]]}
curvature_c2_min_max: [0.49998444, 0.49999333]
curvature_c2_three_directions:
  [100]: 0.49999333
  [110]: 0.49998667
  [111]: 0.49998444
next_term_c4_three_directions:
  [100]: -0.020832637
  [110]: -0.041679522
  [111]: -0.04860872
next_term_c4_min_max: [-0.04860872, -0.020832637]
G_same_place_grids: [0.77012822, 0.77616324]
G_neighbour_grid_96_six_contacts: [0.44283028, 0.44283028, 0.44283028, 0.44283028, 0.44283028, 0.44283028]
G0_minus_G1_grid_96: 0.33333296
G0_minus_G1_identity: 0.33333333
self_consistent_edge_J_over_U: 0.16666667
paper_value: 0.16666667
numbers_in_hbar_c_over_d:
  g2: 0.091701237
  hbar2_over_rho: 0.016210642
  kappa: 1.927746
  field_of_one_unit_f: 0.0063399678
  f_over_alpha: 0.86880382
  hop_factor_F: 0.9985033
  exponent_g2_T_over_4: 0.0014978252
  top_of_light_band: 1.2247449
  S5_by_choice_at_the_edge:
    t: 0.57543425
    rest_energy: 1.737818
    U: 6.9155616
    contact_length_for_electron_fm: 671.07453
  table:
    {U: 0.01, J_over_edge: 0.1, t: 8.3208608e-05, rest_energy: 0.011090342, rest_over_f: 1.7492742, inertia_times_c2: 12017.987, inertia_c2_over_rest: 1083644.4, all_energies_span_6t_over_rest: 0.045016795, rise_of_rho_fraction_range: [7.5871563e-05, 0.00012320703], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.0016437073}
    {U: 0.01, J_over_edge: 0.5, t: 0.00041604304, rest_energy: 0.010091839, rest_over_f: 1.5917807, inertia_times_c2: 2403.5975, inertia_c2_over_rest: 238172.4, all_energies_span_6t_over_rest: 0.24735416, rise_of_rho_fraction_range: [0.0018967891, 0.0030801756], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.0036754412}
    {U: 0.01, J_over_edge: 1, t: 0.00083208608, rest_energy: 0.0088437096, rest_over_f: 1.394914, inertia_times_c2: 1201.7987, inertia_c2_over_rest: 135893.06, all_energies_span_6t_over_rest: 0.56452741, rise_of_rho_fraction_range: [0.0075871563, 0.012320703], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.0051978588}
    {U: 0.1, J_over_edge: 0.1, t: 0.00083208608, rest_energy: 0.05384371, rest_over_f: 8.4927418, inertia_times_c2: 1201.7987, inertia_c2_over_rest: 22320.133, all_energies_span_6t_over_rest: 0.092722372, rise_of_rho_fraction_range: [3.5641543e-05, 3.8453159e-05], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.0051978588}
    {U: 0.1, J_over_edge: 0.5, t: 0.0041604304, rest_energy: 0.043858677, rest_over_f: 6.9178075, inertia_times_c2: 240.35975, inertia_c2_over_rest: 5480.3238, all_energies_span_6t_over_rest: 0.5691595, rise_of_rho_fraction_range: [0.00089103857, 0.00096132898], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.011622766}
    {U: 0.1, J_over_edge: 1, t: 0.0083208608, rest_energy: 0.031377385, rest_over_f: 4.9491395, inertia_times_c2: 120.17987, inertia_c2_over_rest: 3830.143, all_energies_span_6t_over_rest: 1.5911193, rise_of_rho_fraction_range: [0.0035641543, 0.0038453159], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.016437073}
    {U: 1, J_over_edge: 0.1, t: 0.0083208608, rest_energy: 0.48137739, rest_over_f: 75.927418, inertia_times_c2: 120.17987, inertia_c2_over_rest: 249.65833, all_energies_span_6t_over_rest: 0.10371315, rise_of_rho_fraction_range: [4.3952136e-06, 4.430742e-06], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.016437073}
    {U: 1, J_over_edge: 0.5, t: 0.041604304, rest_energy: 0.38152706, rest_over_f: 60.178075, inertia_times_c2: 24.035975, inertia_c2_over_rest: 62.999398, all_energies_span_6t_over_rest: 0.65428079, rise_of_rho_fraction_range: [0.00010988034, 0.00011076855], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.036754412}
    {U: 1, J_over_edge: 1, t: 0.083208608, rest_energy: 0.25671414, rest_over_f: 40.491395, inertia_times_c2: 12.017987, inertia_c2_over_rest: 46.814668, all_energies_span_6t_over_rest: 1.9447766, rise_of_rho_fraction_range: [0.00043952136, 0.0004430742], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.051978588}
    {U: 10, J_over_edge: 0.1, t: 0.083208608, rest_energy: 4.7567141, rest_over_f: 750.27418, inertia_times_c2: 12.017987, inertia_c2_over_rest: 2.5265313, all_energies_span_6t_over_rest: 0.10495725, rise_of_rho_fraction_range: [4.4920244e-07, 4.4956643e-07], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.051978588}
    {U: 10, J_over_edge: 0.5, t: 0.41604304, rest_energy: 3.7582108, rest_over_f: 592.78075, inertia_times_c2: 2.4035975, inertia_c2_over_rest: 0.63955897, all_energies_span_6t_over_rest: 0.66421453, rise_of_rho_fraction_range: [1.1230061e-05, 1.1239161e-05], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.11622766}
    {U: 10, J_over_edge: 1, t: 0.83208608, rest_energy: 2.5100817, rest_over_f: 395.91395, inertia_times_c2: 1.2017987, inertia_c2_over_rest: 0.47878869, all_energies_span_6t_over_rest: 1.9889856, rise_of_rho_fraction_range: [4.4920244e-05, 4.4956643e-05], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.16437073}
    {U: 100, J_over_edge: 0.1, t: 0.83208608, rest_energy: 47.510082, rest_over_f: 7493.7418, inertia_times_c2: 1.2017987, inertia_c2_over_rest: 0.025295657, all_energies_span_6t_over_rest: 0.10508331, rise_of_rho_fraction_range: [4.5018612e-08, 4.5022261e-08], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.16437073}
    {U: 100, J_over_edge: 0.5, t: 4.1604304, rest_energy: 37.525049, rest_over_f: 5918.8075, inertia_times_c2: 0.24035975, inertia_c2_over_rest: 0.0064053147, all_energies_span_6t_over_rest: 0.66522452, rise_of_rho_fraction_range: [1.1254653e-06, 1.1255565e-06], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.36754412}
    {U: 100, J_over_edge: 1, t: 8.3208608, rest_energy: 25.043758, rest_over_f: 3950.1395, inertia_times_c2: 0.12017987, inertia_c2_over_rest: 0.0047987956, all_energies_span_6t_over_rest: 1.9935173, rise_of_rho_fraction_range: [4.5018612e-06, 4.5022261e-06], rest_frequency_if_in_step_sqrt_J_hb2rho: 0.51978588}
  span_over_rest_upper_bound_below_edge: 1.9940221
  electron_rest_energy_needs_d_at_least_fm: 2.4482373
  LEP_ratio_needed: 204500
```
