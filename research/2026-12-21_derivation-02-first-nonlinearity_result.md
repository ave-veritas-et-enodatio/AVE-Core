# Derivation 2 — the first bend of the curve: sign, size and the 7 to 4 ratio from contact geometry — RESULT: not passed (two readings fail, one is left open)

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Algebra and linear algebra on small
matrices only. No engine code, no time-stepped simulation, no KB or manuscript edit, no claim
minted, no matrix row, no status changed.

Prereg-file: research/2026-12-21_derivation-02-first-nonlinearity_prereg.md
Prereg-commit: 8d179eda2e9135740c6050e3462cbf7d8dcf1dff

**What this is.** The result of derivation 2 of the program in
`research/2026-12-21_spherical-voxel-derivation-program_note.md`. The claim, model, method and
pass tests were committed before anything was computed (commit `8d179ed`). Nothing in the
frozen part was changed afterwards. Read-outs that the frozen part did not list are marked
"extra".

**Status of the choice.** As the frozen note says: this derivation was started on the option
recommended to Grant (go on with the single-handed srs gear model as a provisional medium)
while the choice after derivation 1 was with him. He has not ruled on it.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch. Everything computed here is mine and has not been checked by anyone else.

---

## 0. One screen

1. **Outcome: not passed.** Of the three readings of the contact, two fail and one is left
   open by the frozen rule. No reading passes.
2. **Rolling contact (G0): no bend at all.** With the centres held, the equations of the gear
   medium are exactly linear at every amplitude, not only for small turns. One wave cannot
   slow another and no background strain changes the speed of light. This is exact, not
   numerical.
3. **Marked points, full spring (G1b): a bend of the wrong kind.** Turning the whole pattern
   costs energy at fourth order, between $3/32$ and $5/48$ of $k_t d^2\varphi^4$ per sphere.
   So the medium has a preferred orientation, and light on a turned pattern gets a rest
   frequency of 2.3 to 4.5 times $\varphi_0\,c/d$. That depends on the angle itself, which is
   not a strain.
4. **Marked points, slide only (G1a): no fourth-order cost for a uniform turn.** Once the
   spheres re-adjust, the fourth-order energy is zero on every axis tried; the cost starts at
   sixth order. Whether this form slows light, and in what ratio, is **not decided here**.
   The frozen note said that case would need its own frozen step.
5. **Where the 7 and the 4 come from (paper, checked numerically).** The 4 comes from a
   fourth-order term in one field alone. The 7 comes from a term that mixes the turning rate
   with the strain. Springs that soften, with inertia left constant, give 6 and 2 (a ratio of
   3 to 1) in a background strain, and nothing at all in a background of the turning-rate
   type.
6. **The corpus's law gives exactly that 3 to 1**, with both indices below 1. So against the
   target it differs in the ratio and in the sign of each index (§8).
7. **A correction to my own frozen expectation E5.** "Constant inertia means no mixed term"
   holds for rolling and for a medium with one field. It is not established for marked
   points, where the spheres' second-order adjustments move with the wave and carry kinetic
   energy (§6).
8. **What it suggests (mine, a hypothesis).** In quantum electrodynamics the bend of the
   vacuum is produced by electron pairs and its size contains the electron's mass. A bare
   contact with held centres has no bend of its own. A sphere model may have to get the bend
   from the electron's lock, not from the contact (§7).

---

## 1. What was run

Paper algebra for steps (a), (e) and (f) of the frozen method. Two small scripts, in the
appendix exactly as run: `d2.py` (the kinematic identity for G0; the fourth-order energy of a
uniform turn for G1 on the eight-sphere cell, by least squares and by Gauss–Newton on the
exact energy) and `d2f.py` (a numerical check of the algebra of step (f)). Units: $d = 1$,
$k_t = 1$. With the wave speed of derivation 1, $c^2 = k_t d^4/16I$, the unit of frequency
squared $k_t d^2/I$ equals $16c^2/d^2$.

## 2. The frozen tests, one by one

- Frozen (N1): "N1 bend: for at least one reading the energy of long waves has a term of fourth order in the field, with no added law" **G0: fails**, the energy is exactly quadratic (§3). **G1b: holds**, though the term is not of the strain kind (§4). **G1a: not decided**: the term for a uniform turn is zero and the terms with gradients were not computed.
- Frozen (N2): "N2 strain only: that term depends on the strain alone; a uniform static turn of the pattern costs no energy at fourth order, with e_4 below 1e-10 on every axis tried" **G1a: holds**, $e_4 < 10^{-30}$ on all 23 axes. **G1b: fails**, $e_4$ = 0.094 to 0.104. G0 has no such term.
- Frozen (N3): "N3 sign: on a uniform static background of the strain type both sideways waves travel slower than without it" **G0: fails**, no change of speed on any background. **G1b: not reached** (N2 fails). **G1a: open**, by step (d) of the frozen method.
- Frozen (N4): "N4 ratio: the two slowings are in the ratio 7 to 4 to a relative 1e-6" **G0: fails**, there is no slowing. **G1b: not reached. G1a: open.**
- Frozen (N5): "N5 both fields: a uniform background of the velocity type slows both sideways waves as well, in the ratio 7 to 4" **G0: fails**: a steady turn of the whole pattern is an exact solution and changes nothing a wave can feel. **G1b: fails**: a steady turn is not a solution; the pattern swings in a fourth-order well. **G1a: not passed**: a steady turn is not a solution beyond fourth order; what happens at fourth order is open.
- Frozen (overall): "PASS if N1, N3, N4 and N5 hold for one reading with centres held and no added law; FAIL otherwise. N2 is a precondition for N3 and N4: where N2 fails, N3 and N4 are recorded as not reached, which counts as not passed" **Not passed.** G0 and G1b fail. G1a is recorded as open under step (d) of the frozen method: nothing in it has passed, and N3 and N4 have not been tested for it.

## 3. Rolling contact (G0): exactly linear

Hold the centres. The point of contact between spheres $i$ and $j$ then stays at the midpoint,
and the plane of contact does not move. The velocity of sphere $i$'s surface there is
$\omega_i\times\tfrac{d}{2}n$ and of sphere $j$'s surface $-\omega_j\times\tfrac{d}{2}n$, so the
rate of slip is

$$\dot s_{ij} = \tfrac{d}{2}\,(\omega_i + \omega_j)\times n_{ij},$$

for turns of any size. (Checked numerically on 200 random finite rotation histories: agreement
to $2\times10^{-8}$, the finite-difference error.)

Let $W_i(t) = \int\omega_i\,dt$. Then $s_{ij} = \tfrac{d}{2}(W_i + W_j)\times n_{ij}$. The
spring pulls sphere $i$'s surface with force $-k_t s_{ij}$ at the contact, a torque
$-\tfrac{k_t d^2}{4}\,P_{ij}(W_i + W_j)$ with $P_{ij} = \mathbb 1 - n_{ij}n_{ij}^T$. A sphere's
moment of inertia is the same about every axis, so

$$I\,\ddot W_i = -\frac{k_t d^2}{4}\sum_j P_{ij}\,(W_i + W_j).$$

These are the small-signal equations of derivation 1, and here they hold at any amplitude.
The energy $\tfrac12 I\sum|\dot W_i|^2 + \tfrac12 k_t\sum|s_{ij}|^2$ is conserved. $W_i$ is not
the orientation of the sphere, since finite rotations do not add, but the orientation of a
featureless sphere enters nowhere.

Consequences, all exact:

- Waves pass through each other unchanged. No background strain alters the speed of a wave.
- A steady turn of the whole alternating pattern, $W_i = \pm\Omega t$, stretches no spring and
  can be added to any solution. A background of the velocity type does nothing.
- So with centres held and a stiffness that does not depend on the stretch, a rolling contact
  has no bend of any order. A bend can then come only from a law for the contact, or from the
  centres moving.

*Standard, from memory:* this spring, which adds up slip at the contact, is the usual
tangential spring of contact mechanics (Cundall and Strack).

## 4. Marked points (G1)

The uniform alternating turn by $\varphi$ about $\hat\varphi$ stretches every spring by exactly

$$s = d\,(1 - \cos\varphi)\,\big[\,n - (\hat\varphi\cdot n)\,\hat\varphi\,\big],$$

which is second order in $\varphi$. The other rotations of the eight spheres can take up part
of it at second order. Energy per sphere, $E = e_4\,k_t d^2\varphi^4$:

| Axis | G1a before relaxing | **G1a relaxed** | G1b before relaxing | **G1b relaxed** |
|---|---|---|---|---|
| [100] | 1/32 | **0** | 1/8 | **3/32** |
| [110] | 3/128 | **0** | 1/8 | **13/128** |
| [111] | 1/48 | **0** | 1/8 | **5/48** |
| 20 random | | **0** (below $10^{-30}$) | | 0.0975 to 0.1033 |

**G1b.** All 23 axes fit $e_4 = \tfrac{7}{64} - \tfrac{1}{64}\sum_i\hat\varphi_i^4$ to $10^{-16}$.
The exact energy relaxed by Gauss–Newton gives $E/\varphi^4$ = 0.0938, 0.1016, 0.1042 at
$\varphi = 0.05$ on the three axes, as it should. The part of the stretch along the normal
cannot be taken up by any rotation, which is why this form keeps a cost (expectation E2).

*Step (c) for G1b.* A uniform turn $\varphi_0$ is not an equilibrium: the pattern is pulled
back toward $\varphi = 0$. The local stiffness of the uniform pattern on a turn $\varphi_0$
gives $\omega^2 = (k_t d^2/I)\,\varphi_0^2\times$ {7/16, 7/16, 9/8} for $\varphi_0$ along
[100], {11/32, 7/16, 39/32} along [110] and {3/8, 3/8, 5/4} along [111]. A finite-difference
Hessian of the exact relaxed energy at $\varphi_0 = 0.05$ agrees to 2%. In terms of the wave
speed, $\omega$ = 2.3 to 4.5 times $\varphi_0\,c/d$. *Extra:* released from $\varphi_0$ along
[100], the whole pattern swings at $0.519\,\varphi_0\sqrt{k_t d^2/I} = 2.1\,\varphi_0\,c/d$.

*Against measurement (mine).* With $d = \ell_{node}$, $\hbar c/d$ is the electron's rest
energy, so the rest energy of light on a turned pattern would be at least
$2.3\,\varphi_0\times 511$ keV. The measured limit on the photon's rest energy, $10^{-18}$ eV
(retrieved for derivation 1), would then need $\varphi_0 < 10^{-24}$ radians everywhere.

**G1a.** The fourth-order cost vanishes on every axis once the spheres re-adjust. Expectation
E3 was wrong. *Extra:* the exact relaxed energy is not zero; it scales as $\varphi^6$, with
$E/(k_t d^2\varphi^6)$ = 0.0039, 0.0022 and 0.0069 along [100], [110] and [111] (steady to 4%
over $\varphi$ = 0.05 to 0.2). So this form too has a preferred orientation, two orders
further out.

## 5. Step (f): where the 7 and the 4 come from

Take one potential with a velocity-type field $V$ and a strain-type field $S$, and

$$L = \tfrac12(V^2 - S^2) + a\,(V^2 - S^2)^2 + b\,(V\cdot S)^2 .$$

On a static background $S_0$, with a small wave $(v, s)$, the part of $L$ of second order in
the wave is

$$L_2 = \tfrac12(1 - 4aS_0^2)(v^2 - s^2) + 4a\,(S_0\cdot s)^2 + b\,(S_0\cdot v)^2 .$$

- Wave whose strain is along the background: index $1 + 4aS_0^2$. It comes from the
  $a\,S^4$ part alone, strain to the fourth power.
- Wave whose velocity is along the background: index $1 + bS_0^2$. It comes from the mixed
  term alone.

A background $V_0$ of the velocity type gives the same two numbers with the roles exchanged.
With $b = 7a$ and $a > 0$ this is the target: both waves slow, 7 to 4, in both kinds of
background. (For the vacuum, in the usual description with the electric field as the
velocity-type field, this is the statement of §5 of the frozen note: electric vector along a
magnetic field, 7; across it, 4.)

Numerical check (`d2f.py`), index shifts in units of $a\,F_0^2$ for a background $F_0$:

| Fourth-order part | Strain-type background | Velocity-type background |
|---|---|---|
| $a(V^2 - S^2)^2 + 7a(V\cdot S)^2$ (target) | 4.00 and 7.00 | 7.00 and 4.00 |
| $a\,S^4$ only (springs soften, inertia constant) | 6.01 and 2.00, ratio 3.00 | no shift |
| $a(V^2 - S^2)^2 + 4a(V\cdot S)^2$ (both under one square root) | 4.00 and 4.00 | 4.00 and 4.00 |

In mechanical words, the target needs four things at once, with fixed weights: the spring
softens with strain ($+aS^4$); the inertia grows with turning rate ($+aV^4$); and each of
stiffness and inertia depends on the other field ($-2aV^2S^2 + 7a(V\cdot S)^2$). The two fields
must enter only through $V^2 - S^2$ and $V\cdot S$, the two combinations on which observers in
relative motion agree. *Standard, from memory:* that is why quantum electrodynamics has only
two numbers here, and its two numbers are in the ratio 7 to 4.

## 6. What was expected, against what was found

| | Expected (frozen) | Found |
|---|---|---|
| E1 | G0 exactly linear | Right |
| E2 | G1b: $e_4 > 0$ on every axis | Right: 3/32 to 5/48 |
| E3 | G1a: $e_4 \neq 0$ on a general axis | **Wrong.** Zero on every axis; the cost starts at sixth order |
| E4 | N5 fails for every reading | Right for G0 and G1b. For G1a a steady turn fails to be a solution only from sixth order, so the fourth-order question is open |
| E5 | Constant inertia means no mixed term | **Right for G0 and for a medium of one field; not established for G1** |

On E5. In G1 the spheres re-adjust at second order in the field, and those adjustments move
when the wave moves. Their kinetic energy is of fourth order and contains the turning rate
squared. So a lattice with constant inertia per sphere can still have an effective mixed term
for its long waves. Its size and sign in G1a are part of what is open. The frozen sentence
"whatever its springs do" was too strong.

## 7. What this says, and what it suggests (mine)

1. **With centres held, contact geometry does not supply the bend.** Rolling gives none.
   Marked points with a full spring give a preferred orientation, which is a different thing.
   Marked points with a slide-only spring are undecided at fourth order.
2. **The 7 to 4 target is narrow.** It is not met by "a spring that softens". That gives 3 to
   1 and no response to the other field. It needs the bend to be the same law for strain and
   turning rate together.
3. **A hypothesis about where the bend belongs.** *Standard, from memory:* in quantum
   electrodynamics the bend of the vacuum is the effect of electron pairs on light; its size
   goes as the fine-structure constant squared over the fourth power of the electron's mass,
   and it would vanish if there were no charged particles. *Reading (mine):* a sphere model in
   which the electron is a lock on the medium might then get the bend from the lock, as a
   result of derivations 4 to 6, and should not expect it from the bare contact. If so,
   derivation 2 as worded asks the contact for something that belongs to the electron, and
   its natural place in the order is after the lock. This is a suggestion for Grant, not a
   finding.
4. **Open, with its own frozen step if wanted:** the slide-only marked-point form (G1a).
   Two questions, in order: does a uniform turn of the pattern, which strains nothing at first
   order, change the speed of light at second order in the turn? If it does, the form is not
   of the strain kind and fails. If it does not, the speeds on a background strain decide N3
   and N4.

## 8. Against the corpus (at `main` @ `73e324b5ab`)

- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:91: "Both predict an $E^2$-leading index shift; the discriminator is the COEFFICIENT."
- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:95: "the exact differential of the scalar Axiom-4 kernel"
- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:97: "n_\perp = (1-A^2)^{1/4} \approx 1-\tfrac14 A^2"
- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:100: "This is negative, $E^2$-leading"

Reading (mine):

1. The corpus gives the bend as a law, a scalar kernel on the electric response. It does not
   derive it from contact geometry. That agrees with §3: a law is needed.
2. Its two indices in an electric background are $1 - \tfrac34A^2$ (probe along the
   background) and $1 - \tfrac14A^2$ (probe across it). Both are below 1, so both waves speed
   up. The sign conflict with Grant's ruling is already recorded
   (`research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md` §1.3).
3. **New for the record: the ratio.** The corpus's shifts are 3 to 1, with the larger for the
   probe along the background. That is the row "$aS^4$ only" of §5: a law that acts on the
   size of one field alone gives 3 to 1 whatever its strength. The target for an electric
   background is 4 for the probe along it and 7 for the probe across it: the other way round
   and a different ratio. So the first quoted line is incomplete. The corpus and quantum
   electrodynamics differ in the sign of each index and in the ratio of the two, as well as
   in the coefficient. The difference of the two indices has the same sign in both
   (negative), which is the one quantity that leaf compares.
4. I have not checked what the corpus predicts for a magnetic background, and I have not
   looked for a corpus law acting on the inertia-like response. Nothing here was edited.

## 9. Limits

- The medium is provisional and carries the three open failures of derivation 1.
- Centres held; stiffness independent of stretch; two readings of the spring. Other readings
  may exist.
- G1a is open. E5 is not established for G1.
- The statement that the vacuum's bend in quantum electrodynamics comes from electron pairs
  is from memory. The indices 7 and 4, the PVLAS value and the ATLAS observation were
  retrieved for the frozen note.
- Numerical work with numpy only; nobody else has checked it.

## 10. Sources

*Retrieved today (for the frozen note).* Ejlli et al., "The PVLAS experiment: a 25 year effort
to measure vacuum magnetic birefringence", arXiv:2005.12913. ATLAS Collaboration, "Observation
of light-by-light scattering in ultraperipheral Pb+Pb collisions with the ATLAS detector",
Phys. Rev. Lett. 123, 052001 (2019).

*From memory, not retrieved today.* The form of the fourth-order Lagrangian of quantum
electrodynamics (Euler and Heisenberg) and its origin in electron pairs; the square-root form
(Born and Infeld) having no double refraction; the 3 to 1 ratio of an instantaneous isotropic
Kerr response; Cundall and Strack's tangential spring.

*Corpus lines.* Quoted where used, at `main` @ `73e324b5ab`.

---

## Appendix. The scripts, exactly as run

`d2.py` imports the nets of `d1.py`, which is in the appendix of
`research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`. Python 3 with numpy.

**`d2.py`** — steps (a), (b) and (c) of the frozen method; the sixth-order read-out and the swing frequency are extra.

```python
"""Derivation 2: first nonlinearity of the provisional gear medium (srs, centres held, twist and roll free) from contact geometry.
Algebra and small least-squares problems only. Units: d = 1, k_t = 1. Imports the nets of derivation 1 (d1.py)."""
import numpy as np, itertools
from math import sqrt, pi, gamma
from d1 import net, bonds
np.set_printoptions(precision=8, suppress=True, linewidth=200)
rng = np.random.default_rng(11)

def skew(v): return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0.0]])
def rot(v):
    t = np.linalg.norm(v)
    if t < 1e-300: return np.eye(3)
    K = skew(v/t); return np.eye(3) + np.sin(t)*K + (1 - np.cos(t))*(K @ K)

# ---------------------------------------------------------------- (a) G0: the kinematic identity
def check_identity(trials=200, h=1e-5):
    n = np.array([0.3, -0.5, 0.81]); n /= np.linalg.norm(n); worst = 0.0
    for _ in range(trials):
        # smooth random finite rotation histories R_i(t) = rot(a_i t) rot(b_i sin t) and likewise for j, evaluated at a random time
        ai, bi, aj, bj = (rng.normal(size=3)*2 for _ in range(4)); t = rng.uniform(0.5, 3.0)
        Ri = lambda t: rot(ai*t) @ rot(bi*np.sin(t)); Rj = lambda t: rot(aj*t) @ rot(bj*np.sin(t))
        def omega(R):   # angular velocity in the space frame from dR/dt R^T
            W = (R(t + h) - R(t - h))/(2*h) @ R(t).T; return np.array([W[2, 1], W[0, 2], W[1, 0]])
        # body points that sit at the contact at time t, and their space velocities
        Xi = Ri(t).T @ (0.5*n); Xj = Rj(t).T @ (-0.5*n)
        vi = (Ri(t + h) @ Xi - Ri(t - h) @ Xi)/(2*h); vj = (Rj(t + h) @ Xj - Rj(t - h) @ Xj)/(2*h)
        rel = vi - vj; pred = 0.5*np.cross(omega(Ri) + omega(Rj), n)
        worst = max(worst, np.linalg.norm(rel - pred)/max(np.linalg.norm(pred), 1e-12))
    return worst

# ---------------------------------------------------------------- (b) G1 on the eight-sphere cubic cell
A8, B8 = net('srs8'); bl = bonds(A8, B8); N = len(B8)
con = [(a, b, v) for (a, b, v) in bl if a < b]          # each contact once
assert len(con) == 12 and len({(a, b) for a, b, v in con}) == 12
eps = {0: 1}; stack = [0]
while stack:
    s = stack.pop()
    for (a, b, v) in bl:
        if a == s and b not in eps: eps[b] = -eps[s]; stack.append(b)
eps = np.array([eps[i] for i in range(N)], float)
# rotations other than the uniform alternating turn: orthonormal basis Q of the complement of the three uniform alternating patterns
U = np.zeros((3*N, 3))
for i in range(N): U[3*i:3*i + 3, :] = eps[i]*np.eye(3)/sqrt(N)
Q = np.linalg.svd(np.eye(3*N) - U @ U.T)[0][:, :3*N - 3]

def e4_second_order(phi_hat, form):
    """fourth-order energy per sphere / phi^4 for a uniform alternating turn about phi_hat, relaxed at second order (least squares)"""
    p = np.array(phi_hat, float); p /= np.linalg.norm(p)
    rows_, rhs = [], []
    for (i, j, n) in con:
        s2 = 0.5*(n - (p @ n)*p)                         # second-order stretch of the marked-point spring, in units d phi^2
        P = np.eye(3) - np.outer(n, n) if form == 'a' else np.eye(3)
        Mi = np.zeros((3, 3*N)); Mi[:, 3*i:3*i + 3] = 0.5*skew(n); Mi[:, 3*j:3*j + 3] = 0.5*skew(n)   # -(1/2)(delta_i+delta_j) x n = +(1/2) n x (...)
        rows_.append(P @ Mi); rhs.append(-(P @ s2))
    M = np.vstack(rows_); r0 = np.concatenate(rhs)
    y = np.linalg.lstsq(M, r0, rcond=None)[0]; res = M @ y - r0
    return 0.5*(res @ res)/N, 0.5*(r0 @ r0)/N            # relaxed, unrelaxed

def stretch_exact(phi, y, form):
    th = (eps[:, None]*phi[None, :]).reshape(-1) + Q @ y
    R = [rot(th[3*i:3*i + 3]) for i in range(N)]; out = []
    for (i, j, n) in con:
        s = n - 0.5*(R[i] + R[j]) @ n
        if form == 'a': s = s - (s @ n)*n
        out.append(s)
    return np.concatenate(out)

def relax_exact(phi, form, iters=60):
    y = np.zeros(3*N - 3)
    for _ in range(iters):
        r = stretch_exact(phi, y, form); J = np.zeros((len(r), len(y))); h = 1e-6
        for k in range(len(y)):
            e = np.zeros(len(y)); e[k] = h; J[:, k] = (stretch_exact(phi, y + e, form) - stretch_exact(phi, y - e, form))/(2*h)
        dy = np.linalg.lstsq(J, -r, rcond=None)[0]; y = y + dy
        if np.linalg.norm(dy) < 1e-13: break
    r = stretch_exact(phi, y, form); return 0.5*(r @ r)/N

axes = [('100', [1, 0, 0]), ('110', [1, 1, 0]), ('111', [1, 1, 1])] + [('r%02d' % k, rng.normal(size=3)) for k in range(20)]

if __name__ == '__main__':
    print("(a) G0 kinematic identity: worst relative difference between the slip velocity of the two surfaces at the contact and (d/2)(w_i + w_j) x n over 200 random finite rotation histories:", f"{check_identity():.2e}")
    print()
    for form in ('a', 'b'):
        print(f"(b) G1{form}: fourth-order energy per sphere, e4 = E/(k_t d^2 phi^4), uniform alternating turn about the axis")
        vals = {}
        for lab, ax in axes:
            rel, unrel = e4_second_order(ax, form); vals[lab] = rel
            p = np.array(ax, float); p /= np.linalg.norm(p)
            if lab in ('100', '110', '111'): print(f"    axis {lab}: e4 relaxed = {rel:.10f}   (before relaxing: {unrel:.10f})")
        r = [vals[l] for l, _ in axes[3:]]; print(f"    20 random axes: e4 from {min(r):.6f} to {max(r):.6f}")
        # cubic form e4 = a + b * sum p_i^4, from [100] and [111]; check on the rest
        b_ = (vals['100'] - vals['111'])/(1 - 1/3); a_ = vals['100'] - b_
        worst = 0
        for lab, ax in axes:
            p = np.array(ax, float); p /= np.linalg.norm(p); worst = max(worst, abs(a_ + b_*(p**4).sum() - vals[lab]))
        print(f"    two-term cubic form e4 = a + b sum p_i^4 with a = {a_:.10f}, b = {b_:.10f}; worst misfit over all 23 axes {worst:.2e}")
        print("    exact energy, relaxed by Gauss-Newton, E/phi^4:")
        for lab, ax in axes[:3]:
            p = np.array(ax, float); p /= np.linalg.norm(p)
            print(f"      axis {lab}:", [f"phi={f}: {relax_exact(f*p, form)/f**4:.8f}" for f in (0.05, 0.1, 0.2)])
        # (c) curvature of the fourth-order energy on a uniform turn phi0 (not an equilibrium): eigenvalues of d^2 f / d phi d phi, f = a (phi.phi)^2 + b sum phi_i^4
        print("    (c) local rest frequency of the uniform pattern on a static turn phi0: w^2 I/(k_t d^2 phi0^2) = eigenvalues of 4a(1 + 2 pp^T) + 12 b diag(p_i^2):")
        for lab, ax in axes[:3]:
            p = np.array(ax, float); p /= np.linalg.norm(p)
            H = 4*a_*(np.eye(3) + 2*np.outer(p, p)) + 12*b_*np.diag(p*p)
            # finite-difference Hessian of the exact relaxed energy at phi0 = 0.05 p
            f0 = 0.05; h = 0.005; Hn = np.zeros((3, 3)); E = lambda v: relax_exact(v, form)
            for u in range(3):
                for w in range(3):
                    eu = np.zeros(3); eu[u] = h; ew = np.zeros(3); ew[w] = h
                    Hn[u, w] = (E(f0*p + eu + ew) - E(f0*p + eu - ew) - E(f0*p - eu + ew) + E(f0*p - eu - ew))/(4*h*h)
            print(f"      axis {lab}: from the form {np.round(np.linalg.eigvalsh(H), 6)};  finite-difference Hessian of the exact energy at phi0 = 0.05, divided by phi0^2: {np.round(np.linalg.eigvalsh(Hn)/f0**2, 4)}")
        # swing of the whole pattern in the quartic well along [100]: V = c phi^4 with c = e4 k_t d^2, inertia I: frequency = phi0 sqrt(2c/I) * pi/(2 K), K = integral_0^1 du/sqrt(1-u^4)
        K = gamma(0.25)**2/(4*sqrt(2*pi)); c = vals['100']
        print(f"    extra: free swing of the whole pattern released at phi0 along [100]: angular frequency = {sqrt(2*c)*pi/(2*K):.6f} * phi0 * sqrt(k_t d^2/I)")
        print()
```

**`d2f.py`** — numerical check of step (f).

```python
"""Derivation 2, step (f): where the 7 and the 4 come from. Numerical check of the paper algebra.
A field theory with a 'velocity-type' field V and a 'strain-type' field S of one potential, Lagrangian L(V, S).
Probe plane wave on a uniform static background; wave vector across the background. n^2 = -(d2L/dV_e^2)/(d2L/dS_b^2)."""
import numpy as np
def second(L, V0, S0, which, u, h=1e-4):
    u = np.array(u, float)
    if which == 'V': f = lambda t: L(V0 + t*u, S0)
    else: f = lambda t: L(V0, S0 + t*u)
    return (f(h) - 2*f(0) + f(-h))/h**2
def shifts(L, kind, F0=1e-2):
    """index shifts (n - 1)/F0^2 for the two polarizations; background along z, wave vector along x"""
    z = np.array([0, 0, 1.0]); y = np.array([0, 1.0, 0]); O = np.zeros(3)
    V0, S0 = (F0*z, O) if kind == 'velocity' else (O, F0*z)
    out = {}
    # polarization 1: probe V along y, probe S along z (= x cross y);  polarization 2: probe V along z, probe S along -y
    for lab, ev, es in (('probe strain along the background', y, z), ('probe velocity along the background', z, y)):
        n2 = -second(L, V0, S0, 'V', ev)/second(L, V0, S0, 'S', es); out[lab] = (np.sqrt(n2) - 1)/F0**2
    return out
a = 1.0
models = [
 ("target form  (1/2)(V^2 - S^2) + a (V^2 - S^2)^2 + 7a (V.S)^2", lambda V, S: 0.5*(V@V - S@S) + a*(V@V - S@S)**2 + 7*a*(V@S)**2),
 ("strain^4 only  (1/2)(V^2 - S^2) + a S^4   (springs soften, inertia constant)", lambda V, S: 0.5*(V@V - S@S) + a*(S@S)**2),
 ("square-root form (both combinations under one root): quartic part (1/8)[(V^2-S^2)^2 + 4 (V.S)^2] * 8a", lambda V, S: 0.5*(V@V - S@S) + a*((V@V - S@S)**2 + 4*(V@S)**2)),
]
for name, L in models:
    print(name)
    for kind in ('strain', 'velocity'):
        r = shifts(L, kind)
        vals = list(r.values())
        tail = f"   ratio larger/smaller = {max(vals)/min(vals):.4f}" if min(abs(v) for v in vals) > 1e-2 else "   no shift (values below 1e-2 are finite-difference noise)"
        print(f"   background of the {kind} type: " + "; ".join(f"{k}: (n-1)/(a F0^2) = {v/a:.4f}" for k, v in r.items()) + tail)
```
