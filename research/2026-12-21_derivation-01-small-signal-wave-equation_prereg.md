# Derivation 1 — small-signal wave equation of the two-layer sphere medium — PREREG

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Linear algebra on small matrices only. No
engine code, no time-stepped simulation, no KB or manuscript edit, no claim minted, no matrix
row, no status changed.

**What this is.** The frozen part of derivation 1 of the program in
`research/2026-12-21_spherical-voxel-derivation-program_note.md`: the claim, the model, the
method and the pass tests, committed **before** any of it is computed. The result goes in a
separate note in a later commit. If an assumption has to change after the result is seen, that
is a new attempt with a new frozen note.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 1. Claim (as approved by Grant, 2026-12-21, 18:17 UTC)

"Wave equation of the two-layer sphere medium. Get c and the impedance from contact stiffness
and voxel inertia. Pass means exactly two sideways polarizations, no push-pull light wave, and
the same speed in every direction."

## 2. Model (frozen)

**M1. The spheres.** Identical spheres of diameter $d$, mass $m$, moment of inertia
$I = \beta m d^2$. Centres on a periodic net in which every contact has length $d$. Five nets
are computed, so that the result does not rest on choosing one:

| Net | Contacts per sphere | Spheres per cell | Why included |
|---|---|---|---|
| srs | 3 | 4 | the corpus's net; handed |
| diamond | 4 | 2 | the four-contact net |
| simple cubic | 6 | 1 | control |
| body-centred cubic | 8 | 1 | control |
| face-centred cubic | 12 | 1 | close packing; the net of the toy runs |

**M2. Two layers.** Each sphere has a small displacement $u$ (3 numbers) and a small rotation
$\theta$ (3 numbers). The displacement set is the elastic layer. The rotation set is the
rotation layer.

**M3. The contact law.** For touching spheres $i$, $j$ with unit vector $n$ from $i$ to $j$:

$$\Delta = u_j - u_i - \tfrac{d}{2}\,(\theta_i + \theta_j)\times n, \qquad \psi = \theta_j - \theta_i .$$

$\Delta$ is the relative movement of the two surfaces at the contact point. Its part along $n$
is push or pull. Its part across $n$ is slide. $\psi$ along $n$ is twist; $\psi$ across $n$ is
roll. The energy of one contact is

$$E = \tfrac12 k_n (\Delta\cdot n)^2 + \tfrac12 k_t\,|\Delta_\perp|^2 + \tfrac12 k_w (\psi\cdot n)^2 + \tfrac12 k_r\,|\psi_\perp|^2 .$$

Four stiffnesses: push ($k_n$), slide ($k_t$), twist ($k_w$), roll ($k_r$). This is the most
general quadratic energy of a contact that is symmetric about $n$, has no handedness of its
own, and costs nothing when the whole packing moves or turns as one body. Not included:
contacts with a built-in handedness (a push that makes a twist).

**M4. Open structure is swept, not chosen.**
- $k_t/k_n$: 0, 0.25, 0.5, 2/3, 0.8235, 1, 2, 5, 10. A pressed elastic contact lies between 2/3
  and 1 (Mindlin; 0.8235 is the value for Poisson ratio 0.3; from memory).
- Twist and roll: $k_w = k_r = \kappa\,k_t d^2$ with $\kappa$ = 0 (ideal point contact, twist
  and roll free), 0.01 (weakly gripped) and 1 (fully gripped).
- $\beta$ = 1/10 (solid ball) and 1/6 (thin shell).
- Pre-load enters only through the values of the stiffnesses. The direct effect of a standing
  contact force on the linear equations, of relative size (pre-compression)/$d$, is not
  included. This is a stated limit of this attempt.

**M5. No spin.** The spheres are at rest in the reference state. There is no gyroscopic term.
A spinning-voxel version is a separate attempt, to be frozen separately if this result calls
for it.

**M6. Variant R, the rotation layer alone.** Centres held fixed ($u = 0$), rotations free.
This tests the reading in which light is a rotation wave.

**M7. Way-out check, stated in advance.** The one negative-stiffness value
$k_n = -\tfrac23 k_t$ is also computed. The standard isotropic estimate (below) says the
push-pull wave stops there. It is Kelvin's "labile" medium in contact form.

## 3. Method (frozen)

Bloch waves $u_i, \theta_i \propto e^{i(k\cdot r_i - \omega t)}$. With $C(k)$ the matrix that
turns sphere coordinates into the six contact movements of every contact in the cell, $K$ the
diagonal matrix of contact stiffnesses and $M$ the diagonal matrix of masses and moments of
inertia, the dynamical matrix is $D(k) = M^{-1/2} C(k)^\dagger K\, C(k) M^{-1/2}$ and its
eigenvalues are $\omega^2$.

Long-wave speeds are taken exactly, by second-order degenerate perturbation theory on the
whole zero-frequency space of $D(0)$: with $D = D_0 + kD_1 + k^2D_2$, $P$ the projector on that
space and $Q = 1 - P$, the matrix $D_{\rm eff} = P D_2 P - P D_1 Q D_0^{+} Q D_1 P$ has
eigenvalues $v^2$. Directions: [100], [110], [111] and 200 random directions (fixed seed).
Handedness is read from the splitting of the two sideways branches along [100] and [111] at
$kd$ = 0.02, 0.01, 0.005 by direct diagonalization of $D(k)$.

## 4. Pass tests (frozen)

- T1: "T1 count: in every sampled direction, exactly two branches have frequency going to zero in proportion to |k| as k goes to zero"
- T2: "T2 sideways: each of those two branches has its displacement (variant R: its rotation axis) perpendicular to k, with the squared along-k fraction below 1e-6"
- T3: "T3 no push-pull: no third branch travels at a finite speed as k goes to zero; a third branch at any finite speed is a fail"
- T4: "T4 isotropy: the two speeds are equal to each other and the same in all sampled directions to a relative 1e-9 at leading order in k"
- T5: "T5 handedness: along [100] and [111] the two circular waves have the same speed, with |g| below 1e-6 where (w_plus - w_minus)/w_mean = g k d"
- Overall: "PASS if T1 to T5 all hold for at least one net at stiffnesses k_n > 0, k_t >= 0, k_w >= 0, k_r >= 0 with centres free; WAY-OUT ONLY if they hold only with a negative stiffness or with a set of coordinates held fixed; FAIL otherwise"

A branch that sits at zero frequency for all small $k$ does not travel. Such branches are
counted and reported separately and do not count toward T1 or T3.

If the tests pass anywhere, $c$ and the wave impedance are reported for that case in terms of
$k_n$, $k_t$, $m$, $d$. If they fail, the same formulas are still reported for the sideways
pair, with the size of each failure.

## 5. Measured facts the result is held against

*Measured (sources in `research/2026-12-21_vacuum-voxel-hardware-requirements_note.md` §2, A3
to A5).* Light has two polarizations and no longitudinal wave. Its speed is the same in all
directions to about $10^{-18}$.

*Corpus.* The corpus's own medium keeps a push-pull wave, and its own handed net gives a
rotation of polarization far above the measured bound, which it records as open:

- `manuscript/ave-kb/common/translation-tables/translation-circuit.md`:326: "translational $v^2 = G/\rho$ (×4, the photon) and $10G/(3\rho)$ (×2, P-wave)"
- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/field-free-optical-activity.md`:24: "roughly 40 orders of magnitude OVER the cosmic bound"

## 6. What is expected, written before computing (mine)

These are expectations from standard theory and one hand estimate. They are here so that the
result can be compared with what was expected, not to steer it.

- **E1.** Centres free: three travelling branches on every net, one push-pull and two
  sideways, with the push-pull wave faster. The standard estimate for a random packing gives
  $v_L^2/v_T^2 = \tfrac43 + \tfrac53\,k_n/(k_n + \tfrac32 k_t)$, never below 4/3 for positive
  stiffnesses (from memory: Digby 1981, Walton 1987). So T3 is expected to FAIL for every
  $k_n > 0$.
- **E2.** T4 is expected to fail except at special values of $k_t/k_n$ that differ from net to
  net. For the face-centred net with push only, the anisotropy ratio is 2 (standard).
- **E3.** At $k_n = -\tfrac23 k_t$ the same estimate gives $v_L = 0$. Whether a regular net
  agrees in every direction is not known to me in advance.
- **E4.** Variant R: on the face-centred net every rotation branch is gapped (a toy run of the
  same day found this). The srs net can be two-coloured, so its spheres can turn alternately
  like meshed gears at no cost; around that state three travelling branches are expected, not
  two (hand estimate with one smooth field: speeds squared in the ratio 2 to 3 along [100],
  and direction-dependent).
- **E5.** srs is handed, so a nonzero $g$ is expected there, and zero on the other four nets.
- **E6.** On srs with twist and roll free ($\kappa = 0$) there are 4.5 contact conditions per
  sphere against 6 freedoms, so some motions cost nothing and a sideways wave may not exist
  until $\kappa > 0$.

A toy run of the same day, with the contact rules it tried on one net, found three long-wave
branches and never two. This derivation asks the wider question: whether **any** contact law
of the four-stiffness family, on **any** of five nets, gives two, and if not, exactly what
stands in the way.
