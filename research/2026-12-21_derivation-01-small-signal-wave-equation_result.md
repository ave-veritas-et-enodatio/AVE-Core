# Derivation 1 — small-signal wave equation of the two-layer sphere medium — RESULT: FAIL, with one near miss

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Linear algebra on small matrices only. No
engine code, no time-stepped simulation, no KB or manuscript edit, no claim minted, no matrix
row, no status changed.

Prereg-file: research/2026-12-21_derivation-01-small-signal-wave-equation_prereg.md
Prereg-commit: 9740d9a27dbae5f26ff6242fe5ec122de60c12d7

**What this is.** The result of derivation 1 of the program in
`research/2026-12-21_spherical-voxel-derivation-program_note.md`. The claim, model, method and
pass tests were committed before anything was computed (commit `9740d9a`). Nothing in the
frozen part was changed afterwards. Two things were computed that the frozen part did not
list; each is marked "extra" where it appears.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch. Everything computed here is mine and has not been checked by anyone else.

---

## 0. One screen

1. **Outcome: FAIL by the frozen rule.** No contact law of the four-stiffness family, on any
   of the five nets, passes all five tests.
2. **If the sphere centres can move, there are always three long waves, not two.** One of them
   is a push-pull wave. No positive stiffness removes it. The one negative-stiffness way out
   makes every net unstable.
3. **A clean by-product.** When a contact is equally stiff against push and slide
   ($k_t = k_n = k$), four of the five nets are exactly the same in every direction, with
   $c^2 = z\,k\,d^2/12m$ for the sideways waves ($z$ contacts per sphere) and exactly twice that
   for the push-pull wave.
4. **The near miss.** Hold the centres, let the spheres only turn, and let them mesh like gears
   with twist and roll free. Then on the **srs net, and only on srs**, there are exactly two
   long waves, both sideways, with the same speed in every direction, and no push-pull wave.
   Nothing was tuned. The speed is $c^2 = k_t d^4/16I$. This is the form of energy that
   MacCullagh found in 1839 to give light's equations.
5. **The near miss then fails three ways.**
   - srs is handed, so left- and right-circular waves travel at different speeds. Polarized
     gamma-ray bursts allow this only if the contact length is below about $10^{-50}$ m.
   - Any grip at all on twist or roll gives the wave a rest frequency, which for light is a
     mass. The measured limit on the photon mass needs that grip to be below $10^{-49}$ of the
     grip against sliding, or smaller.
   - It needs the centres held. With three point contacts per sphere and the centres free, the
     same motions cost nothing and no wave is left.
6. **What this says about the two layers.** In this family the elastic layer cannot be light.
   If light is anywhere in it, it is in the rotation layer, on the srs net, as a slow change
   in a pattern of neighbours turning opposite ways.

---

## 1. What was run

Linear algebra only: the Bloch dynamical matrix of §3 of the frozen note, at most 24 by 24,
and exact second-order perturbation theory about its zero-frequency space. Units throughout:
$d = 1$, $m = 1$, and $k_n = 1$ with centres free or $k_t = 1$ with centres held;
$I = \beta m d^2$. The scripts are in the appendix exactly as run.

Checks of the code (mine). With push stiffness only, the face-centred net gives
$C_{11} = 2C_{12} = 2C_{44}$ and an anisotropy ratio of 2, the textbook result. The rotation
branches at $k = 0$ sit at $\omega^2 = z k_t d^2/3I$ on the three one-sphere nets, which
follows by hand from the contact law. The first-order term of the perturbation series is zero
to $10^{-14}$ in every case, as it must be for a positive energy.

## 2. The frozen tests, one by one

- Frozen (T1): "T1 count: in every sampled direction, exactly two branches have frequency going to zero in proportion to |k| as k goes to zero" **Centres free: fails.** Three branches on every net wherever a sideways wave exists at all (§3.1). **Rotation only: holds on srs with twist and roll free**, two branches (§4.3); fails everywhere else (none, or three).
- Frozen (T2): "T2 sideways: each of those two branches has its displacement (variant R: its rotation axis) perpendicular to k, with the squared along-k fraction below 1e-6" **Holds** for the sideways pair wherever the medium is the same in all directions: along-$k$ fraction below $10^{-29}$ (§3.2, §4.3).
- Frozen (T3): "T3 no push-pull: no third branch travels at a finite speed as k goes to zero; a third branch at any finite speed is a fail" **Centres free: fails**, a push-pull wave is always there. **Rotation only on srs: holds by this wording**, with a caveat: a third branch exists whose frequency grows as $k^2$, so its speed goes to zero with $k$ (§4.3).
- Frozen (T4): "T4 isotropy: the two speeds are equal to each other and the same in all sampled directions to a relative 1e-9 at leading order in k" **Holds at exactly $k_t = k_n$** on the face-centred, body-centred, simple cubic and diamond nets with centres free (spread below $10^{-14}$), and **holds with nothing tuned** for rotation only on srs (spread $4\times10^{-15}$). Fails otherwise.
- Frozen (T5): "T5 handedness: along [100] and [111] the two circular waves have the same speed, with |g| below 1e-6 where (w_plus - w_minus)/w_mean = g k d" **Holds on the four nets that are not handed** ($|g| < 4\times10^{-7}$, numerical noise). **Fails on srs in every case**: $g$ = 0.007 to 0.13 with centres free, and 0.18 and 0.29 for rotation only (§4.4).
- Frozen (overall): "PASS if T1 to T5 all hold for at least one net at stiffnesses k_n > 0, k_t >= 0, k_w >= 0, k_r >= 0 with centres free; WAY-OUT ONLY if they hold only with a negative stiffness or with a set of coordinates held fixed; FAIL otherwise" **FAIL.** With centres free T1 and T3 fail everywhere. The one case where T1 to T4 hold has the centres held, which is a way out by the frozen rule, and it fails T5.

## 3. Centres free

### 3.1 Three waves, always

Number of branches that travel as $k \to 0$, over 203 directions and the whole frozen sweep:

| Net | Twist and roll free ($\kappa = 0$) | Gripped ($\kappa$ = 0.01 or 1) |
|---|---|---|
| face-centred | 3 | 3 |
| body-centred | 3 (2 in some directions at $k_t = 0$) | 3 |
| simple cubic | 3 (1 to 3 at $k_t = 0$) | 3 |
| diamond | 3 to 6, with motions that cost nothing | 3 |
| srs | **1, and it is the push-pull wave** | 3 |

One of the three is always a push-pull wave. For $k_t \le k_n$ it is the fastest of the three
in every direction (13,195 net-stiffness-direction cases checked; the smallest ratio of its
$v^2$ to the next is 1.25). Closed forms on the face-centred net, read off the numbers and exact to
all digits printed: along [100], $v_L^2 = (k_n + k_t)d^2/m$ and $v_T^2 = (k_n + k_t)d^2/2m$;
along [110], $v_L^2 = (5k_n + 3k_t)d^2/4m$ and $v_T^2 = (k_n + 3k_t)d^2/4m$ and
$(k_n + k_t)d^2/2m$. A sum of positive stiffnesses cannot vanish.

**srs with twist and roll free** has 4.5 contact conditions per sphere against 6 freedoms. It
has no sideways wave at all. Its one travelling wave is push-pull, with
$v_L^2 = \tfrac{17}{92}\,k_n d^2/m$ for every $k_t > 0$ and the same in all directions. With a
grip the sideways waves appear, and their speed is set by the grip: at $k_t = k_n$,
$v_T^2$ = 0.024 to 0.061 for $\kappa = 0.01$ and 0.229 to 0.242 for $\kappa = 1$ (units
$k_n d^2/m$), against $v_L^2$ near 0.2 and 0.48.

### 3.2 Equal stiffness makes four nets the same in every direction

At $k_t = k_n = k$, over 203 directions:

| Net | $z$ | $v_T^2$ ($k d^2/m$) | $v_L^2$ | Spread of $v_T^2$ | Along-$k$ fraction of the sideways pair |
|---|---|---|---|---|---|
| face-centred | 12 | 1 | 2 | $3\times10^{-15}$ | $6\times10^{-31}$ |
| body-centred | 8 | 2/3 | 4/3 | $4\times10^{-15}$ | $8\times10^{-31}$ |
| simple cubic | 6 | 1/2 | 1 | $2\times10^{-15}$ | $3\times10^{-31}$ |
| diamond ($\kappa > 0$) | 4 | 1/3 | 2/3 | $9\times10^{-15}$ | $1\times10^{-29}$ |
| srs ($\kappa = 1$) | 3 | 0.229 to 0.242 | 0.471 to 0.490 | $6\times10^{-2}$ | $1\times10^{-3}$ |

So $c^2 = z\,k\,d^2/12m$ and $v_L^2 = 2c^2$ on the first four.

*Why (mine).* When $k_t = k_n$ the contact energy is $\tfrac12 k|\Delta|^2$, with no reference
to the contact's direction except through $\Delta$. Summed over contacts it contains only the
second moment of the contact directions, $\sum n_a n_b$, which is the same in all directions
for any net of cubic symmetry. The medium is then of the kind whose sameness in every
direction comes free (hardware note §2, A4). The energy density is
$\mu\,[\,\varepsilon_{ab}\varepsilon_{ab} + |\text{lattice rotation} - \theta|^2\,]$ with
$\mu = n z k d^2/12$ ($n$ spheres per volume): ordinary elasticity with zero Poisson ratio,
plus the coupling between the layers with the same modulus. srs does not follow because each
srs sphere has only three contacts in one plane, and the spheres of a cell shift against each
other.

*Extra (not in the frozen note).* With the rotations held and the centres free, at
$k_t = k_n$ all three waves have the same speed, $v^2 = z k d^2/6m$, on all five nets and in
every direction. Holding the rotations does not remove the push-pull wave. It makes it equal
to the other two.

*Standard (from memory).* A pressed elastic contact has $k_t/k_n = 2(1-\nu)/(2-\nu)$, which
equals 1 only for a material with Poisson ratio $\nu = 0$.

Away from $k_t = k_n$ the nets are not the same in every direction. Anisotropy ratio (1 means
the same in all directions):

| $k_t/k_n$ | 0.25 | 0.5 | 2/3 | 0.8235 | 1 | 2 | 5 |
|---|---|---|---|---|---|---|---|
| face-centred | 1.429 | 1.200 | 1.111 | 1.051 | 1 | 0.857 | 0.750 |
| body-centred | 3.000 | 1.667 | 1.333 | 1.143 | 1 | 0.667 | 0.467 |
| simple cubic | 0.250 | 0.500 | 0.667 | 0.824 | 1 | 2.000 | 5.000 |
| diamond ($\kappa > 0$) | 2.000 | 1.500 | 1.286 | 1.133 | 1 | 0.600 | 0.273 |
| srs ($\kappa = 1$) | 1.381 | 1.240 | 1.169 | 1.113 | 1.061 | 0.878 | 0.691 |

The measurement allows a departure from 1 of about $10^{-18}$.

*Extra (not in the frozen note): the grain at the next order.* Even at $k_t = k_n$ the
sameness in direction holds only at leading order. With $v(k) = v_0[1 - \eta\,(kd)^2]$, the
sideways waves on the face-centred net have $\eta$ = 0.0152 along [100], 0.0126 and 0.0048
along [110] and 0.0065 along [111]. A spread of about 0.01 in $\eta$ against a measured
sameness of $10^{-18}$ at optical wavelengths asks for $d$ below about $10^{-15}$ m, weaker
than the bounds already on this branch.

### 3.3 The negative-stiffness way out fails

At $k_n = -\tfrac23 k_t$ the long-wave $v^2$ is negative, which means the packing is unstable,
in 154 of 609 branch-directions on the face-centred net, 301 on body-centred, 209 on simple
cubic, 400 on diamond and 407 on srs. On a regular net no single value of $k_n$ stops the
push-pull wave in every direction. On the face-centred net the closed forms of §3.1 show it
directly: [100] needs $k_n = -k_t$, which also kills the sideways wave, and [110] needs
$k_n = -\tfrac35 k_t$.

### 3.4 Handedness with centres free

$g$ on srs, stable to four digits over $kd$ = 0.02, 0.01, 0.005 (the same for both $\beta$):

| $\kappa$ | $k_t/k_n$ | $g$ along [100] | $g$ along [111] |
|---|---|---|---|
| 0.01 | 0.5 | 0.0114 | 0.132 |
| 0.01 | 1 | 0 at this order | 0.119 |
| 0.01 | 2 | 0.0191 | 0.097 |
| 1 | 0.5 | 0.0566 | 0.048 |
| 1 | 1 | 0 at this order | 0.0070 |
| 1 | 2 | 0.0577 | 0.033 |

On the four other nets $|g|$ is below $3\times10^{-9}$ at $kd = 0.02$.

## 4. The rotation layer alone (centres held)

### 4.1 Any grip on twist or roll: no long wave at all

With $\kappa$ = 0.01 or 1, every rotation branch on every net has a rest frequency. Lowest
$\omega^2$ anywhere in the zone at $\kappa = 0.01$, $\beta = 0.1$ (units $k_t/m$): 11.0
face-centred, 1.6 body-centred, 0.8 simple cubic, 0.6 diamond, 0.45 srs. No branch has
frequency going to zero. T1 fails with zero.

### 4.2 Twist and roll free

| Net | Where the frequency reaches zero | Long waves about that point |
|---|---|---|
| face-centred | nowhere (lowest $\omega^2$ = 9.4) | none. This net cannot be two-coloured, so neighbours cannot all turn opposite ways |
| body-centred | one point: neighbours turning opposite ways | three, speeds depending on direction ($v^2$ from 0.74 to 3.33) |
| simple cubic | whole lines | not a wave medium |
| diamond | one point plus whole lines | three, with $v^2$ from 0 to 1.67 depending on direction |
| srs | one point (three motions) plus four whole planes (one motion each) | **two, the same in every direction; the third does not travel** |

### 4.3 srs: the near miss

About the state in which every sphere turns opposite to its three neighbours, over 203
directions:

| Quantity | $\beta = 1/10$ | $\beta = 1/6$ |
|---|---|---|
| $v^2$ of the two travelling branches (units $k_t d^2/m$) | 0.625000000000 | 0.375000000000 |
| $v^2 \times \beta$ | 0.0625 = 1/16 | 0.0625 = 1/16 |
| Relative spread over directions and between the two | $3.9\times10^{-15}$ | $5.0\times10^{-15}$ |
| Along-$k$ fraction of their rotation axis | $2\times10^{-30}$ | $3\times10^{-30}$ |
| $v^2$ of the third branch | 0 ($\pm 8\times10^{-16}$) | 0 ($\pm 8\times10^{-16}$) |
| Along-$k$ fraction of the third branch | 1.000000 | 1.000000 |

So, with $\varphi$ the slowly varying rotation of the alternating pattern, the long-wave
energy is proportional to $|\nabla\times\varphi|^2$ and nothing else. Two sideways waves at

$$c^2 = \frac{k_t\,d^4}{16\,I},$$

the same in every direction, and no restoring force at this order for the part of $\varphi$
that points along the direction of travel. That is MacCullagh's energy, the one mechanical
energy known to give the free-space equations of light (hardware note §2, A5). It came out of
the contact law and the net. No stiffness ratio was chosen: $k_n$ does not enter, and $k_t$
and $I$ only set the scale.

*Mine, not proven.* It appears tied to an exact balance: on srs with twist and roll free there
are 3 rolling conditions per sphere (2 per contact, 3/2 contacts per sphere) against 3
freedoms of rotation. The body-centred and diamond nets have more conditions than freedoms and
give three direction-dependent waves instead.

**The third branch (caveat on T3).** By direct diagonalization its frequency goes as $k^2$:
$\omega^2 = \eta\,k^4$ with $\eta$ = 0.078 along [100] and 0.0087 along [111] ($\beta = 0.1$),
and exactly zero on the four planes of §4.2. Along [100] that is
$\omega_3 = (kd/2\sqrt2)\,\omega_{light}$. It does not travel at a finite speed as
$k \to 0$, which is what T3 asks. But it is a real, soft motion of the medium. Where it costs exactly nothing (the four
planes), it can be confined to single lines of spheres along the four body diagonals. A model
that kept this case would have to show that these motions cannot be excited, or say what they
are.

### 4.4 Three ways the near miss fails

**(a) Handedness, T5.** By direct diagonalization near the alternating state, stable to four
digits over $kd$ = 0.08 to 0.01:

| Direction | $g$ |
|---|---|
| [100] | 0.17678 = $1/(4\sqrt2)$ |
| [111] | 0.29463 = $5/(12\sqrt2)$ |
| two random directions | 0.0267, 0.2732 |

There is nothing to tune: $g$ is a number of the net.

*Added 2026-12-21, after attempt 2.* The values of $g$ in this table are magnitudes. The sign
depends on direction: it is opposite along [100] and [111], and $g$ is zero on a cone of
directions. See §5.1 of
`research/2026-12-21_derivation-01-attempt-2-non-handed-nets_result.md`.

**(b) Any grip gives a rest frequency.** At the alternating state, to four digits for small
grips:

$$\omega_{gap}^2 = \frac{2k_w + 4k_r}{I}.$$

**(c) The centres must be held.** With centres free and twist and roll free, the dynamical
matrix has 6 zero-frequency motions per cell of 4 spheres at every wave vector tried, and no
branch travels about the alternating state for any $k_t/k_n$ or $\beta$ in the sweep. Zero
modes do not depend on the masses, so a heavy sphere does not help: the centres have to be
held by something, and three point contacts in a plane do not hold them.

## 5. Kill tests, with numbers

**Handedness.** *Measured (retrieved today).* Polarized gamma-ray bursts bound a dependence of
the form $E_\pm^2 = p^2 \pm (2\xi/M_{Pl})\,p^3$ to $\xi < 1.0\times10^{-16}$ (GRB 140206A) and
$\xi < 5.2\times10^{-17}$ (GRB 061122). An earlier bound was $2.4\times10^{-15}$
(GRB 041219A).

*Arithmetic (mine).* That form gives $(\omega_+ - \omega_-)/\omega = 2\xi\,k\,\ell_P$ with
$\ell_P = 1.616\times10^{-35}$ m, so $g\,d < 2\xi\ell_P = 3.2\times10^{-51}$ m at
$\xi = 10^{-16}$.

| Case | $g$ | Largest contact length $d$ allowed |
|---|---|---|
| rotation only on srs, [100] | 0.177 | $1.8\times10^{-50}$ m |
| rotation only on srs, [111] | 0.295 | $1.1\times10^{-50}$ m |
| centres free on srs, largest $g$ found | 0.13 | $2.5\times10^{-50}$ m |
| centres free on srs, smallest nonzero $g$ found | 0.007 | $4.6\times10^{-49}$ m |

That is thirteen to fifteen powers of ten below the Planck length. For scale, with
$d = \ell_{node}$ the plane of polarization of red light (633 nm) would turn by
$\tfrac12 g k^2 d$ = 3.4 radians per metre, and $g\,d$ is over the bound by a factor
$2\times10^{37}$.

**Rest frequency.** *Measured (retrieved today).* The photon mass is below $10^{-18}$ eV
(Particle Data Group, from Ryutov 2007), a rest frequency below $1.5\times10^{-3}$ s$^{-1}$.

*Arithmetic (mine).* With §4.3 and §4.4(b),
$(2k_w + 4k_r)/(k_t d^2) = (\omega_{gap} d/4c)^2$, which must be below $2.4\times10^{-49}$ for
$d = \ell_{node}$, $5.8\times10^{-59}$ for $d = 6\times10^{-18}$ m, and $4\times10^{-94}$ at
the Planck length. Twist and roll have to be free to that accuracy.

**Sameness in every direction and number of waves.** Sources in the hardware note §2, A4 and
A5.

## 6. What was expected, against what was found

| | Expected (frozen note §6) | Found |
|---|---|---|
| E1 | three waves with centres free, push-pull faster | Yes wherever a sideways wave exists. Push-pull is fastest for $k_t \le k_n$; on the simple cubic net with $k_t > 2k_n$ it is the slowest along the axes |
| E2 | sameness in direction only at special ratios, differing by net | Partly wrong: the special ratio is the **same**, $k_t = k_n$, on four nets, for a reason (§3.2). srs differs |
| E3 | $k_n = -\tfrac23 k_t$ might stop the push-pull wave | It makes all five nets unstable |
| E4 | rotation only: face-centred gapped; srs three waves in the ratio 2 to 3 | Face-centred gapped: yes. **srs: wrong.** Two waves, the same in all directions, and a third that does not travel. The hand estimate used one smooth field and missed that the four spheres of a cell adjust against each other |
| E5 | $g \ne 0$ on srs, zero elsewhere | Yes |
| E6 | srs with twist and roll free may have no sideways wave | Yes: none |

## 7. Speed and impedance (T6)

No case passes, so these are for the record.

| Case | $c^2$ | Wave impedance |
|---|---|---|
| centres free, $k_t = k_n = k$, four nets | $z k d^2/12m$ | force per velocity per area: $n\,m\,c$, with $n d^3$ = 1.414, 1.299, 1, 0.650 (face-centred, body-centred, simple cubic, diamond) |
| rotation only, srs, twist and roll free | $k_t d^4/16I$ | torque per angular velocity per sphere: of order $I c/d = \tfrac14 d\sqrt{k_t I}$, which has the units of action |

For a ball, $I = \beta m d^2$ and the second speed is $d\sqrt{k_t/m}/(4\sqrt\beta)$: 0.79 for a
solid ball and 0.61 for a thin shell, in units $d\sqrt{k_t/m}$.

## 8. What stands in the way (mine)

1. **Springs between neighbours always carry a third wave when the centres can move.** The
   stiffness against a push-pull wave is a sum of positive contact stiffnesses. This is the
   old result for elastic media, and it holds contact by contact.
2. **Two waves need an energy that depends only on the curl of a field.** In this family that
   happens in one place: rotations on the srs net with ideal rolling contacts. It needs the
   net to be two-colourable, so neighbours can turn opposite ways, and it appears to need
   rolling conditions and rotational freedoms to balance exactly.
3. **That one place is handed.** The handedness shows at the first order in $kd$ and
   measurement closes it by 37 powers of ten at $d = \ell_{node}$.
4. **Massless needs exactly free.** A contact patch of any size grips twist and roll a
   little. Earlier the same day a patch was found to be needed for a (2,3) pattern on a ring
   of spheres (`research/2026-12-21_surface-pattern-ruling-and-twist-question_note.md` §3).
   The two needs pull opposite ways.
5. **Something must hold the centres.** Spheres on srs touching at three points are not a
   stable packing by themselves.

**What would have to be true for a second attempt to pass** (a list of conditions, not a
proposal): a net or pair of nets with no net handedness that keeps the curl-only energy;
twist and roll free by an exact rule and not by smallness; and centres held by the structure.
A spinning voxel (frozen note, M5) addresses none of the three directly, though it may bear on
the second.

## 9. Against the corpus

- **Which layer carries light.** The corpus puts light in the displacement layer. In this
  family that layer always has three waves, and the two-wave case is in the rotation layer.
  - `manuscript/ave-kb/vol1/dynamics/ch4-continuum-electrodynamics/photon-identification.md`:43: "The photon lives in the translational-$u$ sector; the node $\omega$ is the gapped mechanical Cosserat sector."
- **The corpus keeps a push-pull wave** at $v_L^2/v_T^2 = 10/3$, from $K = 2G$. Pair contacts
  with positive stiffness give a ratio between 4/3 and 3 in the standard estimate (frozen note
  E1), and exactly 2 at the point where the nets are the same in all directions. So the
  corpus's moduli are not those of touching spheres with any positive contact stiffness.
  - `manuscript/ave-kb/common/translation-tables/translation-circuit.md`:326: "translational $v^2 = G/\rho$ (×4, the photon) and $10G/(3\rho)$ (×2, P-wave)"
  - `manuscript/ave-kb/vol9/ch9-mechanical-characteristics/index.md`:26: "derivation from $K_{vac} = 2 G_{vac}$ + standard isotropic identity"
- **Handedness.** The corpus already records that its handed net turns polarization far above
  the measured bound and that the long-wave value is open. This derivation supplies a
  long-wave value for one contact law: the turning goes as $\tfrac12 g k^2 d$, not as a fixed
  angle per cell, and it is still excluded.
  - `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/field-free-optical-activity.md`:24: "roughly 40 orders of magnitude OVER the cosmic bound"
  - same file:25: "continuum extraction is OPEN"

## 10. Limits of this attempt

- Pair contacts of the four-stiffness family only. No handed contacts, no forces beyond
  nearest neighbours, no rule of the conservation kind (what goes in through a sphere's
  contacts equals what goes out).
- Five nets. A net outside the five could behave differently.
- No direct pre-load term and no spin, as frozen.
- Small signal only.
- "Centres held" was imposed, not derived.
- The two-wave case is a slow change of an alternating pattern, so the wave sits at the edge
  of the zone, not at its centre. Nothing here says how such a wave would couple to matter.
- The curl-only energy on srs is a numerical finding to fifteen digits in 203 directions. No
  proof is given.

## 11. For Grant

Derivation 1 has failed as frozen. A second attempt changes an assumption, which is a physics
choice and yours to make. The three candidates:

1. **Look for a net without handedness that keeps the two-wave result.** Same gear model,
   other three-contact nets and the mirror-image pair of srs nets. Paper only.
2. **Add a spin to each voxel** (your lean toward the spin reading). Paper only.
3. **Go on to derivations 2 and 3** with the srs gear model as the provisional medium,
   carrying its three failures as open debts.

## 12. Sources

*Retrieved today.* Wei, "New constraints on Lorentz invariance violation with polarized
gamma-ray bursts", arXiv:1905.03413 (2019): the form of the dependence and the bounds for
GRB 061122 and GRB 140206A. Stecker, "A New Limit on Planck Scale Lorentz Violation from
Gamma-ray Burst Polarization", arXiv:1102.2784 (2011): $2.4\times10^{-15}$. Particle Data
Group, photon mass listing: below $1\times10^{-18}$ eV, from Ryutov 2007.

*From memory, not retrieved today.* MacCullagh 1839 and Kelvin's "labile" medium; Mindlin's
ratio of slide to push stiffness; the Digby and Walton estimates for random packings.

*Corpus lines.* Quoted where used, at `main` @ `73e324b5ab`.

---

## Appendix. The scripts, exactly as run

Python 3 with numpy 2.5.3. Each runs in under two minutes. `d1.py` is the model; the others
import it and print the numbers quoted above.

**`d1.py`**

```python
"""Derivation 1: small-signal waves of a sphere packing with a four-stiffness contact law.
Linear algebra only (Bloch dynamical matrix and exact long-wave perturbation theory).
Units: d = 1 (contact length), m = 1, k_n = 1 unless stated."""
import numpy as np, itertools, sys
from math import sqrt, pi

def net(name):
    """returns lattice vectors A (rows), basis positions (cartesian), with contact length 1"""
    if name == 'fcc':
        A = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) / sqrt(2); B = [[0, 0, 0]]
    elif name == 'bcc':
        A = np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]) / sqrt(3); B = [[0, 0, 0]]
    elif name == 'sc':
        A = np.eye(3); B = [[0, 0, 0]]
    elif name == 'diamond':
        a = 4 / sqrt(3)
        A = a / 2 * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]); B = [[0, 0, 0], [a / 4] * 3]
    elif name == 'srs':
        a = 2 * sqrt(2)
        A = a / 2 * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]])
        B = a * np.array([[1, 1, 1], [3, 7, 5], [7, 5, 3], [5, 3, 7]]) / 8
    elif name == 'srs8':   # simple-cubic cell of srs, 8 spheres
        a = 2 * sqrt(2)
        A = a * np.eye(3)
        B = a * np.array([[1, 1, 1], [3, 7, 5], [7, 5, 3], [5, 3, 7], [5, 5, 5], [7, 3, 1], [3, 1, 7], [1, 7, 3]]) / 8
    else:
        raise ValueError(name)
    return np.array(A, float), np.array(B, float)

def bonds(A, B, tol=1e-7):
    """all directed contacts (s, s2, b) with |b| = 1"""
    out = []
    for s, rs in enumerate(B):
        for s2, r2 in enumerate(B):
            for c in itertools.product(range(-2, 3), repeat=3):
                b = r2 + np.array(c) @ A - rs
                if abs(np.linalg.norm(b) - 1) < tol:
                    out.append((s, s2, b))
    return out

def perp(n):
    a = np.array([1.0, 0, 0]) if abs(n[0]) < 0.9 else np.array([0, 1.0, 0])
    t1 = np.cross(n, a); t1 /= np.linalg.norm(t1); t2 = np.cross(n, t1)
    return t1, t2

def rows(bl, N):
    """constant parts: list of (row vector on site-s columns, row vector on site-s2 columns, s, s2, b) for 6 rows per bond"""
    R = []
    for s, s2, b in bl:
        n = b / np.linalg.norm(b); t1, t2 = perp(n)
        rs = np.zeros((6, 6)); r2 = np.zeros((6, 6))        # columns: u(3), theta(3)
        rs[0, :3] = -n; r2[0, :3] = n                        # push
        for a, t in enumerate((t1, t2)):                     # slide
            rs[1 + a, :3] = -t; r2[1 + a, :3] = t
            rs[1 + a, 3:] = -0.5 * np.cross(n, t); r2[1 + a, 3:] = -0.5 * np.cross(n, t)
        rs[3, 3:] = -n; r2[3, 3:] = n                        # twist
        for a, t in enumerate((t1, t2)):                     # roll
            rs[4 + a, 3:] = -t; r2[4 + a, 3:] = t
        R.append((rs, r2, s, s2, b))
    return R

def Cmats(R, N, k0, khat):
    """C(k0 + q khat) = C0 + q C1 + q^2 C2"""
    nb = len(R); C0 = np.zeros((6 * nb, 6 * N), complex); C1 = C0.copy(); C2 = C0.copy()
    for i, (rs, r2, s, s2, b) in enumerate(R):
        ph = np.exp(1j * (k0 @ b)); x = khat @ b
        C0[6 * i:6 * i + 6, 6 * s:6 * s + 6] += rs
        C0[6 * i:6 * i + 6, 6 * s2:6 * s2 + 6] += r2 * ph
        C1[6 * i:6 * i + 6, 6 * s2:6 * s2 + 6] += r2 * ph * (1j * x)
        C2[6 * i:6 * i + 6, 6 * s2:6 * s2 + 6] += r2 * ph * (-x * x / 2)
    return C0, C1, C2

def Kdiag(nb, kn, kt, kw, kr):
    return np.tile(np.array([kn, kt, kt, kw, kr, kr]) * 0.5, nb)   # 0.5: each contact listed twice

def Minv_sqrt(N, beta, cols):
    v = np.tile(np.array([1, 1, 1] + [1 / sqrt(beta)] * 3), N)
    return v[cols]

def Dk(R, N, k, par, cols):
    kn, kt, kw, kr, beta = par
    C0, _, _ = Cmats(R, N, k, np.zeros(3)); C0 = C0[:, cols]
    K = Kdiag(len(R), kn, kt, kw, kr); mi = Minv_sqrt(N, beta, cols)
    D = (C0.conj().T * K) @ C0
    return (mi[:, None] * D) * mi[None, :]

def longwave(R, N, k0, khat, par, cols, tol=1e-9):
    """exact leading-order v^2 for all branches that start at zero frequency at k0.
    returns (v2 list, eigvecs in full mass-weighted coords, dim of null space, max |P D1 P|)"""
    kn, kt, kw, kr, beta = par
    C0, C1, C2 = [c[:, cols] for c in Cmats(R, N, k0, khat)]
    K = Kdiag(len(R), kn, kt, kw, kr); mi = Minv_sqrt(N, beta, cols)
    W = lambda X, Y: (mi[:, None] * ((X.conj().T * K) @ Y)) * mi[None, :]
    D0 = W(C0, C0); D1 = W(C1, C0) + W(C0, C1); D2 = W(C2, C0) + W(C1, C1) + W(C0, C2)
    w, V = np.linalg.eigh(D0); scale = max(abs(w).max(), 1.0)
    z = abs(w) < tol * scale
    Pv = V[:, z]; Qv = V[:, ~z]
    G = Qv @ np.diag(1 / w[~z]) @ Qv.conj().T
    Deff = Pv.conj().T @ (D2 - D1 @ G @ D1) @ Pv
    first = abs(Pv.conj().T @ D1 @ Pv).max() if Pv.shape[1] else 0.0
    Deff = (Deff + Deff.conj().T) / 2
    e, U = np.linalg.eigh(Deff)
    return e, Pv @ U, Pv.shape[1], first, w

def describe(vec, N, khat, cols_full):
    """fractions: translational weight, along-k fraction of the cell-mean displacement, along-k fraction of mean rotation"""
    full = np.zeros(6 * N, complex); full[cols_full] = vec
    u = full.reshape(N, 6)[:, :3]; th = full.reshape(N, 6)[:, 3:]
    wu = (abs(u) ** 2).sum(); wt = (abs(th) ** 2).sum()
    um = u.mean(0); tm = th.mean(0)
    lu = abs(um @ khat) ** 2 / max((abs(um) ** 2).sum(), 1e-300)
    lt = abs(tm @ khat) ** 2 / max((abs(tm) ** 2).sum(), 1e-300)
    return wu / (wu + wt), lu, lt

def dirs(nrand=200, seed=7):
    rng = np.random.default_rng(seed)
    D = [np.array([1.0, 0, 0]), np.array([1, 1, 0]) / sqrt(2), np.array([1, 1, 1]) / sqrt(3)]
    X = rng.normal(size=(nrand, 3)); X /= np.linalg.norm(X, axis=1)[:, None]
    return D + list(X)

ALL = lambda N: np.arange(6 * N)
ROT = lambda N: np.array([6 * s + c for s in range(N) for c in (3, 4, 5)])
```

**`d1_free.py`**

```python
import numpy as np, sys
from math import sqrt
from d1 import *
np.set_printoptions(precision=6, suppress=True, linewidth=200)
D = dirs()
def run(name, r, kappa, beta=0.1, kn=1.0, verbose=True):
    A, B = net(name); N = len(B); bl = bonds(A, B); R = rows(bl, N)
    kt = r * abs(kn) if kn > 0 else r
    par = (kn, kt, kappa * kt, kappa * kt, beta)
    vol = abs(np.linalg.det(A)); rho = N / vol
    res = []
    for kh in D:
        e, U, nz, first, w0 = longwave(R, N, np.zeros(3), kh, par, ALL(N))
        info = [(e[i],) + describe(U[:, i], N, kh, ALL(N)) for i in range(len(e))]
        res.append((kh, e, info, nz, first))
    return res, rho, len(bl) // N, N
def summarize(name, r, kappa, beta=0.1, kn=1.0):
    res, rho, z, N = run(name, r, kappa, beta, kn)
    nz = res[0][3]; first = max(x[4] for x in res)
    # travelling branches: v2 > 1e-9
    counts = set(); negs = 0; Ls = []; Ts = []
    for kh, e, info, _, _ in res:
        trav = [x for x in info if x[0] > 1e-9]
        negs += sum(1 for x in info if x[0] < -1e-9)
        counts.add(len(trav))
        for x in trav:
            (Ls if x[2] > 0.5 else Ts).append(x[0])
    # cubic constants from [100] and [110]
    e100 = sorted(x[0] for x in res[0][2] if abs(x[0]) > 1e-9 or True)
    i100 = res[0][2]; i110 = res[1][2]
    L100 = [x[0] for x in i100 if x[2] > 0.5 and x[1] > 0.5]; T100 = [x[0] for x in i100 if x[2] < 0.5 and x[1] > 0.5]
    L110 = [x[0] for x in i110 if x[2] > 0.5 and x[1] > 0.5]; T110 = sorted(x[0] for x in i110 if x[2] < 0.5 and x[1] > 0.5)
    return dict(name=name, z=z, r=r, kappa=kappa, null=nz, first=first, counts=counts, negs=negs,
                Lmin=min(Ls) if Ls else None, Lmax=max(Ls) if Ls else None, Tmin=min(Ts) if Ts else None, Tmax=max(Ts) if Ts else None,
                L100=L100, T100=T100, L110=L110, T110=T110, rho=rho, info100=i100, info111=res[2][2])
if __name__ == '__main__':
    for name in ('fcc', 'bcc', 'sc', 'diamond', 'srs'):
        for kappa in (0.0, 0.01, 1.0):
            for r in (0.0, 0.25, 0.5, 2/3, 0.8235, 1.0, 2.0, 5.0, 10.0):
                s = summarize(name, r, kappa)
                f = lambda x: 'None' if x is None else f'{x:.6f}'
                print(f"{name:8s} z={s['z']:2d} kap={kappa:<5} r={r:<7.4f} null(G)={s['null']:2d} trav={sorted(s['counts'])} neg={s['negs']} "
                      f"vL2[{f(s['Lmin'])},{f(s['Lmax'])}] vT2[{f(s['Tmin'])},{f(s['Tmax'])}] | 100: L{np.round(s['L100'],6)} T{np.round(s['T100'],6)} | 110: L{np.round(s['L110'],6)} T{np.round(s['T110'],6)} PD1P={s['first']:.1e}")
        print()
```

**`d1_more.py`**

```python
import numpy as np, sys
from math import sqrt, pi
from d1 import *
from d1_free import run, summarize, D
np.set_printoptions(precision=6, suppress=True, linewidth=200)
print("== (a) isotropy at k_t = k_n: relative spread of v_T^2 and v_L^2 over 203 directions, and worst along-k fraction of sideways pair")
for name in ('fcc','bcc','sc','diamond','srs'):
    for kappa in (0.0, 0.01, 1.0):
        if name in ('diamond','srs') and kappa == 0.0: continue
        res, rho, z, N = run(name, 1.0, kappa)
        T = []; L = []; worstT = 0; cnt=set()
        for kh, e, info, nz, first in res:
            trav = sorted([x for x in info if x[0] > 1e-9], key=lambda x: x[0]); cnt.add(len(trav))
            T += [trav[0][0], trav[1][0]]; L.append(trav[2][0]); worstT = max(worstT, trav[0][2], trav[1][2])
        T = np.array(T); L = np.array(L)
        print(f"{name:8s} kap={kappa:<5} branches={sorted(cnt)} vT2 mean {T.mean():.9f} spread {(T.max()-T.min())/T.mean():.2e}  vL2 mean {L.mean():.9f} spread {(L.max()-L.min())/L.mean():.2e}  vL2/vT2 {L.mean()/T.mean():.6f}  worst along-k frac of T {worstT:.1e}  z/12={z/12:.6f}")
print()
print("== (a2) Zener anisotropy ratio A = vT2[100]/vT2[110, slow or fast] vs r (kappa=1 for diamond/srs)")
for name in ('fcc','bcc','sc','diamond','srs'):
    row=[]
    for r in (0.25,0.5,2/3,0.8235,1.0,2.0,5.0):
        s = summarize(name, r, 1.0)
        t100 = s['T100'][0]; t110 = [x for x in s['T110'] if abs(x-t100) > 1e-9*max(1,t100)]
        t110 = t110[0] if t110 else t100
        row.append(f"{t100/t110:.4f}")
    print(name, row)
print()
print("== (b) labile way-out k_n = -2/3 k_t (k_t = 1): v^2 of the three acoustic branches along 100, 110, 111 and count of negative v^2 over all directions")
for name in ('fcc','bcc','sc','diamond','srs'):
    A_, B_ = net(name); N = len(B_); R = rows(bonds(A_, B_), N)
    par = (-2/3, 1.0, 1.0, 1.0, 0.1)
    out=[]; neg=0; tot=0; minv=1e9
    for i, kh in enumerate(D):
        e, U, nz, first, w0 = longwave(R, N, np.zeros(3), kh, par, ALL(N), tol=1e-9)
        neg += (e < -1e-9).sum(); tot += len(e); minv=min(minv, e.min())
        if i < 3: out.append(np.round(e, 5))
    A0 = Dk(R, N, np.zeros(3), par, ALL(N)); w0 = np.linalg.eigvalsh(A0)
    print(name, "null(G)", nz, "v2 at 100/110/111:", out, "| negative v2 count", int(neg), "of", tot, "min v2", round(float(minv),5), "| min eig of D(0)", round(float(w0.min()),5))
print()
print("== (b2) fcc closed forms check: vL2[100]=kn+kt, vT2[100]=(kn+kt)/2, vL2[110]=(5kn+3kt)/4, vT2[110]=(kn+3kt)/4 ; kn giving vL=0 in each direction")
print()
print("== (c) handedness: g = (w+ - w-)/(w_mean k d) along 100 and 111, direct diagonalization")
def split(name, r, kappa, beta, kh, ks=(0.02, 0.01, 0.005)):
    A_, B_ = net(name); N = len(B_); R = rows(bonds(A_, B_), N); par = (1.0, r, kappa*r, kappa*r, beta)
    out = []
    for k in ks:
        w2 = np.linalg.eigvalsh(Dk(R, N, k*np.array(kh), par, ALL(N)))
        w = np.sqrt(np.clip(w2[:3], 0, None))
        out.append(((w[1]-w[0])/(0.5*(w[0]+w[1])*k), w[:3]/k))
    return out
for name in ('fcc','bcc','sc','diamond','srs'):
    for kappa in ((1.0,) if name!='srs' else (0.01, 0.1, 1.0)):
        for r in ((1.0,) if name!='srs' else (0.5, 1.0, 2.0)):
            for beta in ((0.1,) if name!='srs' else (0.1, 1/6)):
                for lab, kh in (('100', [1,0,0]), ('111', np.array([1,1,1])/sqrt(3))):
                    o = split(name, r, kappa, beta, kh)
                    print(f"{name:8s} kap={kappa:<5} r={r:<4} beta={beta:.4f} dir {lab}: g at kd=.02,.01,.005: " + " ".join(f"{x[0]:+.6e}" for x in o) + f"   speeds {np.round(o[-1][1],5)}")
```

**`d1_rot.py`**

```python
import numpy as np, sys, itertools
from math import sqrt, pi
from d1 import *
np.set_printoptions(precision=6, suppress=True, linewidth=220)
D = dirs()
beta = 0.1
def minscan(name, par, n=8):
    """scan a k grid (reduced coords) for the lowest eigenvalue of the rotation-only matrix; return list of k with zero modes"""
    A_, B_ = net(name); N = len(B_); R = rows(bonds(A_, B_), N)
    G = 2 * pi * np.linalg.inv(A_).T          # rows: reciprocal vectors
    zs = []; lo = 1e9; flat = 0; tot = 0
    for c in itertools.product(range(n), repeat=3):
        k = (np.array(c) / n) @ G
        w = np.linalg.eigvalsh(Dk(R, N, k, par, ROT(N)))
        nz = int((w < 1e-9 * max(1, w.max())).sum()); tot += 1
        if nz: zs.append((np.array(c) / n, nz))
        lo = min(lo, w.min())
    return zs, lo, tot, N
print("== variant R (centres fixed). zero modes over an 8x8x8 k grid; par = (kn, kt, kw, kr)")
for name in ('fcc', 'bcc', 'sc', 'diamond', 'srs'):
    for kappa in (0.0, 0.01, 1.0):
        par = (1.0, 1.0, kappa, kappa, beta)
        zs, lo, tot, N = minscan(name, par)
        npts = len(zs); nmodes = sum(z[1] for z in zs)
        ex = [(tuple(np.round(z[0], 3)), z[1]) for z in zs[:6]]
        w0 = np.linalg.eigvalsh(Dk(rows(bonds(*net(name)), N), N, np.zeros(3), par, ROT(N)))
        print(f"{name:8s} kap={kappa:<5} bands={3*N:2d} k-points with zero modes: {npts}/{tot}, total zero modes {nmodes}, lowest eig {lo:.3e}; examples {ex}; gap at Gamma (w^2): {np.round(w0, 4)}")
```

**`d1_extra.py`**

```python
import numpy as np, sys, itertools
from math import sqrt, pi
from d1 import *
np.set_printoptions(precision=6, suppress=True, linewidth=220)
D = dirs(); beta = 0.1
def setup(name): 
    A_, B_ = net(name); N = len(B_); return A_, B_, N, rows(bonds(A_, B_), N)
print("== variant R, kappa=0: long-wave expansion about the alternating (two-colour) point")
for name, red in (('bcc', (0.5,0.5,0.5)), ('srs', (0.5,0.5,0.5)), ('diamond', (0,0,0))):
    A_, B_, N, R = setup(name); G = 2*pi*np.linalg.inv(A_).T; k0 = np.array(red) @ G
    par = (1.0, 1.0, 0.0, 0.0, beta)
    for lab, kh in (('100', D[0]), ('110', D[1]), ('111', D[2]), ('rand', D[5])):
        e, U, nz, first, w0 = longwave(R, N, k0, kh, par, ROT(N))
        des = [describe(U[:, i], N, kh, ROT(N)) for i in range(len(e))]
        print(f"{name:8s} about {red} dir {lab}: null {nz}, v2 = {np.round(e,6)}, |PD1P| {first:.1e}")
    allv = []
    zero_dirs = 0
    for kh in D:
        e, U, nz, first, w0 = longwave(R, N, k0, kh, par, ROT(N)); allv.append(e)
    allv = np.array(allv)
    print(f"   over 203 directions: v2 min {allv.min():.6f} max {allv.max():.6f}; per-branch ranges {[ (round(allv[:,i].min(),5), round(allv[:,i].max(),5)) for i in range(allv.shape[1])]}")
print()
print("== srs, kappa=0, variant R: frequency on and off a zero plane (k.t = pi with t=(a/2)(1,1,1))")
A_, B_, N, R = setup('srs'); par = (1.0, 1.0, 0.0, 0.0, beta); a = 2*sqrt(2)
t = a/2*np.array([1,1,1.0]); that = t/np.linalg.norm(t); kpl = pi/np.linalg.norm(t)
e1 = np.array([1,-1,0])/sqrt(2)
for q_par in (0.0, 0.01, 0.02, 0.04):
    for q_perp in (0.3, 0.9):
        k = (kpl + q_par)*that + q_perp*e1
        w = np.sqrt(np.clip(np.linalg.eigvalsh(Dk(R, N, k, par, ROT(N)))[:2], 0, None))
        print(f"  q_par {q_par:<5} q_perp {q_perp}: lowest two w = {np.round(w,6)}   w/q_par = {w[0]/q_par if q_par else float('nan'):.5f}")
print()
print("== extra (not in the prereg): rotations held fixed, centres free, k_t = k_n")
for name in ('fcc','bcc','sc','diamond','srs'):
    A_, B_, N, R = setup(name); par = (1.0, 1.0, 1.0, 1.0, beta)
    TR = np.array([6*s+c for s in range(N) for c in (0,1,2)])
    allv=[]
    for kh in D:
        e, U, nz, first, w0 = longwave(R, N, np.zeros(3), kh, par, TR); allv.append(e)
    allv=np.array(allv); print(f"{name:8s} null {nz} v2 range over directions and branches: {allv.min():.9f} .. {allv.max():.9f}")
print()
print("== grain at next order, centres free, k_t = k_n: sideways speed v(k) = v0 (1 - eta (kd)^2), by direction")
for name in ('fcc','bcc','sc','diamond'):
    A_, B_, N, R = setup(name); par = (1.0, 1.0, 0.01, 0.01, beta)
    out=[]
    for lab, kh in (('100', D[0]), ('110', D[1]), ('111', D[2])):
        e, U, nz, first, w0 = longwave(R, N, np.zeros(3), kh, par, ALL(N)); v0 = np.sqrt(sorted(e)[0])
        et=[]
        for k in (0.05, 0.025):
            w = np.sqrt(np.clip(np.linalg.eigvalsh(Dk(R, N, k*kh, par, ALL(N)))[:2],0,None))
            et.append([(1 - x/(k*v0))/k**2 for x in w])
        out.append((lab, np.round(et[1],5)))
    print(name, out)
print()
print("== srs kappa=0 centres free: the one travelling branch; 17/92 =", 17/92)
A_, B_, N, R = setup('srs')
for r in (0.25, 1.0, 5.0):
    par = (1.0, r, 0.0, 0.0, beta)
    vs=[]
    for kh in D[:8]:
        e, U, nz, first, w0 = longwave(R, N, np.zeros(3), kh, par, ALL(N))
        tr=[(e[i],)+describe(U[:,i],N,kh,ALL(N)) for i in range(len(e)) if e[i]>1e-9]
        vs.append(tr)
    print("r",r,"null",nz,"travelling:",[ [tuple(np.round(x,5)) for x in v] for v in vs[:3]])
print()
print("== gap of the rotation branches at k=0 with centres free: w^2 vs z k_t/(3 beta)")
for name in ('fcc','bcc','sc','diamond','srs'):
    A_, B_, N, R = setup(name); par=(1.0,1.0,0.0,0.0,beta); z=len(R)//N
    w=np.linalg.eigvalsh(Dk(R,N,np.zeros(3),par,ALL(N)))
    print(name, "z",z,"w^2 at k=0:",np.round(w,4)," z/(3 beta) =",round(z/(3*beta),4))
```

**`d1_srsR.py`**

```python
import numpy as np, sys, itertools
from math import sqrt, pi
from d1 import *
np.set_printoptions(precision=6, suppress=True, linewidth=220)
D = dirs(); 
A_, B_ = net('srs'); N = len(B_); R = rows(bonds(A_, B_), N); G = 2*pi*np.linalg.inv(A_).T; H = np.array([.5,.5,.5]) @ G
print("H point (cartesian, units 1/d):", H, " |H| =", np.linalg.norm(H), " = 2*pi/a * sqrt(?) with a=2*sqrt(2):", np.linalg.norm(H)*2*sqrt(2)/(2*pi))
def pol(vec, N, kh, cols):
    full = np.zeros(6*N, complex); full[cols] = vec; th = full.reshape(N,6)[:,3:]; u = full.reshape(N,6)[:,:3]
    wt = (abs(th)**2).sum(); wu = (abs(u)**2).sum()
    along = (abs(th @ kh)**2).sum()/max(wt,1e-300)
    # are all site rotation vectors parallel (one common axis up to a phase)?
    M = th.conj().T @ th; ev = np.linalg.eigvalsh(M); par = ev[-1]/ev.sum() if ev.sum()>0 else 0
    return wt/(wt+wu), along, par
print("== variant R, kappa=0: T1..T4 about H; beta = 0.1 and 1/6; k_t = 1 (k_n irrelevant)")
for beta in (0.1, 1/6):
    par = (1.0, 1.0, 0.0, 0.0, beta)
    V = []; worst_along = 0; flat_along = 1; minpar = 1
    for kh in D:
        e, U, nz, first, w0 = longwave(R, N, H, kh, par, ROT(N))
        o = np.argsort(e); e = e[o]; U = U[:, o]
        V.append(e)
        p0 = pol(U[:,0], N, kh, ROT(N)); p1 = pol(U[:,1], N, kh, ROT(N)); p2 = pol(U[:,2], N, kh, ROT(N))
        worst_along = max(worst_along, p1[1], p2[1]); flat_along = min(flat_along, p0[1]); minpar = min(minpar, p0[2], p1[2], p2[2])
    V = np.array(V)
    print(f"beta={beta:.4f}: null {nz}; flat branch v2 in [{V[:,0].min():.2e},{V[:,0].max():.2e}]; pair v2 mean {V[:,1:].mean():.12f}, relative spread {(V[:,1:].max()-V[:,1:].min())/V[:,1:].mean():.2e}; "
          f"v2*beta = {V[:,1:].mean()*beta:.9f} (1/16 = {1/16}); worst along-k fraction of the pair {worst_along:.1e}; least along-k fraction of the flat branch {flat_along:.6f}; common-axis fraction >= {minpar:.6f}")
print()
print("== direct diagonalization near H: lowest three w^2 / q^2 for q -> 0, several directions (beta=0.1)")
par = (1.0, 1.0, 0.0, 0.0, 0.1)
for lab, kh in (('100', D[0]), ('110', D[1]), ('111', D[2]), ('rand1', D[5]), ('rand2', D[9])):
    out = []
    for q in (0.08, 0.04, 0.02, 0.01):
        w2 = np.linalg.eigvalsh(Dk(R, N, H + q*kh, par, ROT(N)))[:3]
        out.append((q, w2[0]/q**4, w2[1]/q**2, w2[2]/q**2, (np.sqrt(w2[2])-np.sqrt(w2[1]))/(0.5*(np.sqrt(w2[2])+np.sqrt(w2[1]))*q)))
    print(lab, " | ".join(f"q={o[0]}: w0^2/q^4={o[1]:.5f} w1^2/q^2={o[2]:.6f} w2^2/q^2={o[3]:.6f} g={o[4]:+.5f}" for o in out))
print()
print("== small twist/roll grip kappa: gap^2 at H (lowest three w^2), beta=0.1; and photon-mass-like gap")
for kappa in (1e-6, 1e-4, 1e-2):
    for (kw, kr) in ((kappa, 0.0), (0.0, kappa), (kappa, kappa)):
        w2 = np.linalg.eigvalsh(Dk(R, N, H, (1.0, 1.0, kw, kr, 0.1), ROT(N)))[:3]
        print(f"  k_w={kw:<7} k_r={kr:<7}: w^2 at H = {w2}   ratio to (kw+kr)/beta-like: {w2/(max(kw,kr)/0.1)}")
print()
print("== centres FREE at H, kappa=0: what travels (r = k_t/k_n; beta)")
for beta in (0.1, 1/6):
    for r in (0.5, 1.0, 2.0):
        par = (1.0, r, 0.0, 0.0, beta)
        for lab, kh in (('100', D[0]), ('111', D[2]), ('rand', D[5])):
            e, U, nz, first, w0 = longwave(R, N, H, kh, par, ALL(N))
            o = np.argsort(e); e = e[o]; U = U[:, o]
            desc = [tuple(np.round(pol(U[:,i], N, kh, ALL(N)),3)) for i in range(len(e)) if e[i] > 1e-9]
            print(f"  beta={beta:.3f} r={r}: dir {lab}: null {nz}, v2 = {np.round(e,6)}, travelling (rot-weight, along-k, common-axis): {desc}")
print()
print("== centres FREE, kappa=0: number of zero modes of D(k) at generic k and at H, Gamma")
par = (1.0, 1.0, 0.0, 0.0, 0.1); rng = np.random.default_rng(3)
for lab, k in (('Gamma', np.zeros(3)), ('H', H), ('generic1', rng.normal(size=3)), ('generic2', rng.normal(size=3))):
    w2 = np.linalg.eigvalsh(Dk(R, N, k, par, ALL(N))); print(" ", lab, "zero modes:", int((w2 < 1e-10).sum()), "of", len(w2), " lowest nonzero:", np.round(w2[w2>1e-10][:4],5))
```

**`d1_chk.py`**

```python
import numpy as np
from d1 import *
from d1_free import run
bad = 0; tot = 0; worst = 9
for name in ('fcc','bcc','sc','diamond','srs'):
    for kappa in ((0.0, 0.01, 1.0) if name in ('fcc','bcc','sc') else (0.01, 1.0)):
        for r in (0.25, 0.5, 2/3, 0.8235, 1.0):
            res, rho, z, N = run(name, r, kappa)
            for kh, e, info, nz, first in res:
                trav = sorted([x for x in info if x[0] > 1e-9], key=lambda x: x[0])
                if len(trav) != 3: bad += 1; continue
                tot += 1
                # fastest branch should be the mostly-along-k one
                if trav[2][2] < 0.5: bad += 1
                worst = min(worst, trav[2][0]/trav[1][0])
print("cases", tot, "violations (not 3 branches, or fastest not push-pull)", bad, "smallest v_fast^2 / v_next^2", worst)
```
