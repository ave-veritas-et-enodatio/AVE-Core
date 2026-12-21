# Two layers per voxel, coupled; and α read as the ratio between them — HYPOTHESIS NOTE

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper analysis, hypothesis level. No driver, no engine run, no KB or manuscript
edit, no claim minted, no status changed. Nothing here is frozen.

**What this is.** Grant's words of 2026-12-21 (18:14 UTC) on the two readings of a voxel's
surface, the suggestion he was given in reply, and a check of that suggestion against the
corpus's own Cosserat equations and constants. **Nothing in this note is a ruling.** It follows
`research/2026-12-21_what-lives-on-a-voxel-surface_note.md` §6.

**Labels.** *Grant*, *Answer given*, *Checked*, *Added*, *Corpus*, *Standard*, *Measured*,
*Mine*: as in the other notes on this branch.

---

## 0. One screen

1. **Grant's view, in his words:** "Both feels right, different analysis needed for each? But
   coupled?" Recorded as his view. Not a ruling.
2. **The two layers are already in the corpus.** Its medium has a displacement at every node
   and a rotation at every node, with one spring that ties them together. That part of the
   suggestion matches.
3. **One modulus couples them: $G_c$.** In sphere terms it is the grip of a contact against
   sliding.
4. **No ratio of those moduli is α.** The engine sets every one of them to 1. The only ratios
   that are not 1 are plain geometry (√6, 8/3, 32). The corpus brings α in elsewhere.
5. **"α is the impedance ratio of the two layers" is a relabelling as it stands.** It is the
   definition of α written in other units. It becomes more than that only if a sphere model
   fixes each layer's impedance by itself, and their ratio then comes out as α. Plain sphere
   geometry gives ratios near 1, so the small number would have to come from somewhere
   specific. That attempt is item 7 of the derivation program
   (`research/2026-12-21_spherical-voxel-derivation-program_note.md`).
6. **Two corrections to the suggestion.** The corpus puts light in the displacement layer, not
   in the rotation layer. And the coupling in the corpus is a spring between two angles, which
   is not the coupling of the Einstein–de Haas and Barnett effects. Those need a voxel that
   really spins, and a spinning voxel adds a term the corpus equations do not have.

---

## 1. Grant's words

- *Grant, typed, 18:10 UTC*, on whether the surface is a real surface carrying a field or the
  phase space of the voxel's own spin: "I think the latter, but what do you think?"
- *Grant, typed, 18:14 UTC*, after the answer: "Both feels right, different analysis needed
  for each? But coupled?"

Reading (mine): both readings stay in play, each is to be analysed in its own way, and he asks
whether they are coupled. It is a view and a question. He has not ruled.

## 2. The suggestion he was given

*Answer given.* Each voxel has two layers.

- Layer 1 is the spin state, a point on the phase-space sphere. It carries the spin dynamics,
  rotation waves, $h$, spin one-half, and a headed-arrow count as the candidate for charge.
- Layer 2 is the real surface strain passed through the contacts. It carries elasticity, energy
  and mass, $Z_0$ and the far field.
- They are coupled at the rolling contact, in the way spin and rotation are coupled in the
  Einstein–de Haas and Barnett effects.
- This matches the engine's Cosserat structure: displacement, micro-rotation and a coupling
  modulus.
- Speculative: $\alpha = Z_0/(2h/e^2)$ read as the impedance ratio of the two layers.

## 3. Check against the corpus's Cosserat equations

### 3.1 The corpus has two layers

*Corpus.* Each node carries a displacement $u$ and a rotation $\omega$, each with its own
inertia, and one energy that depends on both:

- `manuscript/ave-kb/vol1/axioms-and-lattice/ch1-fundamental-axioms/cosserat-mass-gap.md`:30: "L = \tfrac{1}{2} \rho |\dot u|^2 + \tfrac{1}{2} I_\omega |\dot \omega|^2 - W(u, \omega)"
- `manuscript/ave-kb/CLAUDE.md`:70: "3 translational → E, 3 microrotational → B; Cosserat rotational DOF IS the substrate-native origin of intrinsic spin"

So "two layers per voxel" is the corpus's own structure. *Checked: matches.*

### 3.2 Which modulus couples them

*Corpus.* One term of the energy contains both $u$ and $\omega$:

- `manuscript/ave-kb/vol1/axioms-and-lattice/ch1-fundamental-axioms/cosserat-mass-gap.md`:49: "W_{\text{micropolar}} = G_c \sum_{ij} (\varepsilon_{\text{antisym}, ij})^2"
- same file:51: "is the Cosserat antisymmetric strain capturing the kinematic decoupling between macro-rotation and micropolar rotation."

In words: the term measures how far the rotation of a node differs from the rotation of the
lattice around it (half the curl of $u$), and $G_c$ is the stiffness of that difference.

| Modulus | Belongs to | What it is, for spheres in contact (mine) |
|---|---|---|
| $G$, $K$, $\rho$ | displacement layer | contact stiffness along and across the line of centres; mass |
| $\gamma$, $I_\omega$ | rotation layer | contact stiffness against rolling and twisting; moment of inertia |
| $G_c$ | **the coupling** | the contact's grip against sliding: a sphere that turns relative to its neighbours' frame must slide at its contacts or drag them |

*Standard (granular mechanics, from memory, not retrieved today).* For spheres with a contact
stiffness $k_t$ against sliding, the long-wavelength medium is a Cosserat medium whose coupling
modulus is proportional to $k_t$. With frictionless contacts ($k_t = 0$) the coupling vanishes
and each sphere's rotation is free.

*Checked.* "Coupled at the rolling contact" is right as far as it goes: the coupling is a
contact property, and it is the no-slip part of the contact, not the normal push.

### 3.3 Does any ratio of the moduli equal α?

*Corpus.* No. The engine fixes every modulus to 1 in its own units:

- `src/ave/topological/cosserat_field_3d.py`:12: "Moduli pinning (natural units, ell_node = 1): G = G_c = gamma = rho_vac = 1."

The only ratios in this sector that are not 1 are geometric. The Cosserat length is √6 node
spacings, from two lattice numbers 8/3 and 32:

- `src/ave/core/constants.py`:338: "ELL_C: float = np.sqrt(6.0) * L_NODE"

*Checked (search of `manuscript/ave-kb` and `src/ave` for α next to $G_c$, $I_\omega$, $\gamma$;
mine).* No corpus line ties a ratio of Cosserat moduli to α. The corpus brings α in through
other doors: a packing fraction $8\pi\alpha$, the yield ladder in $\sqrt\alpha$, a core radius
$\alpha\,\ell_{node}$, and the golden-torus chapter. With every modulus equal to 1, the two
layers' impedances in corpus units are in a ratio of order 1.

### 3.4 Where the corpus differs from the suggestion

*Corpus.* Light is in the displacement layer, and the rotation layer is the gapped one:

- `manuscript/ave-kb/vol1/dynamics/ch4-continuum-electrodynamics/photon-identification.md`:43: "The photon lives in the translational-$u$ sector; the node $\omega$ is the gapped mechanical Cosserat sector."

The suggestion put "rotation waves" in layer 1 and the far field in layer 2. Under the
spin-phase-space reading given earlier the same day, light was a rotation wave. These cannot
both be the working choice. *Mine:* which layer carries light is the first thing the
small-signal derivation has to settle (item 1 of the derivation program).

*Corpus.* Its own two-layer result is in tension with a single limiting speed:

- `manuscript/ave-kb/common/translation-tables/translation-circuit.md`:326: "coupled at $O(k)$ by the micropolar term." / "the carrier does not have one limiting velocity"
- `manuscript/ave-kb/common/claim-quality.md`:1628: "No positive moduli give a massive carrier one limiting speed"

The second line sits in an entry the corpus has itself marked for re-derivation. Read here
as an open conflict, not a settled result.

## 4. Check of the coupling analogy

*Standard (from memory, not retrieved today).* Einstein and de Haas (1915): reverse the
magnetization of a hanging iron rod and the rod turns. Barnett (1915): spin an unmagnetized rod
and it becomes magnetized. Both show that the angular momentum of the spins and the angular
momentum of the body are the same kind of thing and are exchanged. The coupling is between the
spin and the body's **rate** of turning.

*Checked.* Two differences from the corpus term.

1. The corpus term is a spring between two **angles** (§3.2). It stores energy. The
   Einstein–de Haas coupling is between a spin and an angular **velocity**. It stores nothing
   and only passes angular momentum across.
2. The Einstein–de Haas coupling needs a voxel that carries a real spin. The corpus Lagrangian
   (§3.1) has rotation with ordinary inertia and no spin. A voxel with a spin $S$ adds a
   gyroscopic term, first order in time, which the corpus equations do not have.

*Added (mine; standard physics of gyroscopic media).* A medium whose spins all point one way
is not the same run forwards and backwards in time. Waves in it turn their plane of
polarization as they travel, as light does in a magnetized glass. Starlight shows no such
turning in empty space. So if voxels spin, the spins must cancel within every small group.
That is the same rule the earlier note found for locked spheres, total spin zero
(`research/2026-12-21_what-lives-on-a-voxel-surface_note.md` §1.2). Kelvin met the same
problem and paired his gyrostats (from memory).

So the analogy holds for the exchange of angular momentum through a contact. It does not
describe the corpus's coupling term, and it brings a new term with a testable cost.

## 5. α as the impedance ratio of the two layers

### 5.1 The identity

*Standard; arithmetic mine.* $\alpha = e^2/(4\pi\varepsilon_0\hbar c) = Z_0 e^2/(2h)$, so
$Z_0/(2h/e^2) = \alpha$ exactly. With $Z_0 = 376.7303$ Ω and $h/e^2 = 25\,812.807$ Ω the ratio
is 0.007 297 353. Already on this branch as an identity
(`research/2026-12-21_calibration-inputs-minimality-audit_note.md` §5.4).

### 5.2 What the identity says in mechanical units

*Mine.* The corpus turns ohms into mechanical units with $\xi_{topo} = e/\ell_{node}$.

- $Z_0\,\xi_{topo}^2 = Z_0 e^2/\ell_{node}^2 = 4\pi\alpha\,\hbar/\ell_{node}^2 = 6.485\times10^{-11}$ kg/s.
  A force per velocity: the kind of impedance a displacement wave has.
- $(h/e^2)\,\xi_{topo}^2 = h/\ell_{node}^2 = 4.443\times10^{-9}$ kg/s.

A torque per angular velocity has the units of action, joule-seconds. So $h$ already has the
units of a **rotational** impedance, and a spinning body's impedance to being tilted is its
angular momentum. A displacement impedance becomes a rotational one when multiplied by a lever
arm squared. With lever arm $\ell_{node}$:

$$Z_0\,\xi_{topo}^2\,\ell_{node}^2 = Z_0 e^2 = 4\pi\alpha\,\hbar .$$

So the reading says: $4\pi\alpha$ is the displacement layer's impedance, taken at a lever arm
of $\ell_{node}$, divided by $\hbar$.

### 5.3 Verdict

*Checked.* As it stands this is a **relabelling**. The left side is defined through $e$, and
$Z_0 e^2 = 4\pi\alpha\hbar$ is the definition of α. No new number has been produced and none
has been removed. The corpus gives it no support either: its two layers have a ratio of order
1 (§3.3).

**What would make it a derivation.** A sphere model that gives, from its own parts and with no
use of $e$ or α:

1. the displacement layer's wave impedance per voxel, from contact stiffness and mass;
2. the rotation layer's impedance per voxel, from rolling and twisting stiffness and moment of
   inertia, or from the spin if the voxel spins;
3. the lever arm between them;

and whose ratio then equals $4\pi\alpha$ (or a stated multiple) within a stated error.

**Why that is hard (mine).** For spheres the lever arm is the radius and the moment of inertia
is a fixed fraction of mass times diameter squared: 1/10 for a solid ball, 1/6 for a thin
shell. Ratios built from those are near 1. A ratio near 1/137 needs a small number from the
hardware. The one small number a pressed contact has is the size of its contact patch against
the radius, which is set by the pre-load. That same number already decides how strongly twist
is gripped (`research/2026-12-21_surface-pattern-ruling-and-twist-question_note.md` §2.3).
This is a place to look, not a result. If the pre-load were chosen to give α, it would be a
characterization, which trades one input for another and removes none.

## 6. For Grant

1. Which layer carries light: the displacement layer, as the corpus rules, or the rotation
   layer, as in the spin reading? Item 1 of the derivation program will test both and report.
2. If voxels really spin, the spins must cancel in every small group, or empty space would turn
   the polarization of light. Is "spins cancel in every group" acceptable as a working rule?

## 7. Arithmetic and sources

*Arithmetic (mine, CODATA 2018 values).* $\ell_{node} = 3.8616\times10^{-13}$ m;
$\hbar/\ell_{node}^2 = m_e\omega_C = 7.072\times10^{-10}$ kg/s; times $4\pi\alpha$ gives
$6.485\times10^{-11}$ kg/s; $h/\ell_{node}^2 = 4.443\times10^{-9}$ kg/s;
$Z_0/(2R_K) = 0.007\,297\,353$.

*From memory, not retrieved today.* Einstein and de Haas, 1915; Barnett, 1915; Kelvin's
gyrostatic model of a rotationally elastic medium; the granular-mechanics result that the
Cosserat coupling modulus of a sphere packing comes from the contacts' tangential stiffness.

*Corpus lines.* Quoted where used, at `main` @ `73e324b5ab`.
