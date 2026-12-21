# Derivation 1, attempt 2 — does the two-wave result survive on a net that is not handed? — RESULT: FAIL on all three arrangements

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Linear algebra on small matrices only. No
engine code, no time-stepped simulation, no KB or manuscript edit, no claim minted, no matrix
row, no status changed.

Prereg-file: research/2026-12-21_derivation-01-attempt-2-non-handed-nets_prereg.md
Prereg-commit: 18c9e3a50044010628a449768dad939314e7376b

**What this is.** The result of the follow-up to derivation 1 that was frozen in commit
`18c9e3a` before anything was computed. Nothing in the frozen part was changed afterwards.
Some things were computed that the frozen part did not list: the checks of §5 and a few
read-outs. Each is marked "extra" where it appears and none of them enters the frozen verdict.

**Status of the choice.** As the frozen note says, which assumption to change after attempt 1
is Grant's choice. This attempt is the option that was recommended to him, done while the
choice was with him. He has not ruled on it.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch. Everything computed here is mine and has not been checked by anyone else.

---

## 0. One screen

1. **Outcome: FAIL by the frozen rule.** None of the three arrangements passes all five tests.
2. **(a) The net that is not handed (ths) loses the result.** It has three contacts per sphere
   at 120°, like srs, and it is not handed. It gives four travelling waves in almost every
   direction, they are not sideways, and their speeds depend on direction. As expected it
   shows no handedness.
3. **(b) The mirror image of srs gives the same two waves** at the same speed in every
   direction, with the handedness exactly reversed.
4. **(c) Both hands in one cell give four waves, not two.** Nothing joins the two nets, so each
   carries its own pair. Taken as a whole the arrangement is not handed, but a wave lives on
   one net and still turns.
5. **Extra: the sign of the handedness of one srs net depends on direction.** It is opposite
   along a cube edge and along a body diagonal, and it is zero on a cone of directions. The
   magnitudes reported in attempt 1 stand. They were magnitudes, which attempt 1 did not say.
6. **Extra: why srs gave light's form of energy.** Cubic symmetry, together with the motions
   that cost nothing on four planes of wave vectors, forces it. The balance of three rolling
   conditions against three rotational freedoms per sphere does not: ths has the same balance
   and fails. This refutes expectation E1.
7. **What this says (mine).** Within what has been tested, the two-wave result and handedness
   come together. A single-handed net gives two waves that turn. Both hands together stop the
   turning as a whole and double the count. One net without a hand loses the count and the
   sameness in all directions. This is three cases, not a proof.
8. **A corpus point found on the way (Rule 10).** A second corpus leaf says its own
   first-order handed term for light sits eleven orders *below* the measured bounds. By its
   own figures it sits about ten orders *above* the bound it quotes (§8).

---

## 1. What was run

Linear algebra only, with the model, method and units of the frozen note: rotations only,
centres held, twist and roll free, $k_t = 1$, $d = 1$, $I = \beta m d^2$ with $\beta$ = 1/10
and 1/6. Matrices are at most 24 by 24. The scripts are in the appendix exactly as run; they
import the model of attempt 1 (`d1.py`, in the appendix of
`research/2026-12-21_derivation-01-small-signal-wave-equation_result.md`).

Speeds below are given as $v^2$ in units of $k_t d^4 / I$. In those units the srs result of
attempt 1 is $1/16$. Every speed quoted came out the same for both values of $\beta$ once put
in these units.

Geometry checks made before freezing, rerun unchanged: ths has three contacts per sphere at
120° in one plane, next distance $\sqrt3$, and equals its own mirror image; srs does not equal
its mirror image; the nearest distance between srs and its mirror image is 1.2247 contact
lengths. Extra check after computing: of the 24 directed contacts in the cell of (c), none
joins one net to the other.

## 2. The frozen tests, one by one

- Frozen (T1): "T1 count: in every sampled direction, exactly two branches have frequency going to zero in proportion to |k| as k goes to zero" **(a) ths: fails.** Four travelling branches in 202 of 204 directions, two in the other two (§3.1). **(b) mirror srs: holds**, two. **(c) pair: fails**, four in every direction (§3.3).
- Frozen (T2): "T2 sideways: each of those two branches has its displacement (variant R: its rotation axis) perpendicular to k, with the squared along-k fraction below 1e-6" **(a): fails.** Travelling branches have along-$k$ fractions up to 0.998. **(b): holds**, below $10^{-29}$. **(c): holds** for all four, below $10^{-29}$.
- Frozen (T3): "T3 no push-pull: no third branch travels at a finite speed as k goes to zero; a third branch at any finite speed is a fail" **(a): fails**, a third and a fourth branch travel. **(b): holds by this wording**, with the caveat of attempt 1: a third branch exists whose frequency grows as $k^2$. **(c): fails by this wording**, since a third and a fourth branch travel, though none of the four is a push-pull wave.
- Frozen (T4): "T4 isotropy: the two speeds are equal to each other and the same in all sampled directions to a relative 1e-9 at leading order in k" **(a): fails.** Speeds run from 0 to $1/8$ with direction. **(b): holds**, $v^2 = 1/16$ in all 203 directions with no spread at the printed precision. **(c): holds** at leading order for all four.
- Frozen (T5): "T5 handedness: along [100] and [111] the two circular waves have the same speed, with |g| below 1e-6 where (w_plus - w_minus)/w_mean = g k d" **(a): no handedness.** Along [111], [110] and [001] the travelling branches come in pairs of equal speed with $|g| < 2\times10^{-7}$ (numerical noise). Along [100] the two travelling waves have different speeds at leading order, $1/16$ and $3/32$; that is ordinary double refraction of a net that is not cubic, with plane-polarized waves, and it fails the first clause of T5 for a reason other than handedness. **(b): fails**, $|g|$ = 0.1768 along [100] and 0.2946 along [111], the values of srs. **(c): holds for the arrangement as a whole** in the sense that each speed occurs once for each sense of circular wave; fails for each net on its own.
- Frozen (overall): "PASS if T1 to T5 all hold for one of the arrangements (a), (b), (c) with centres held and twist and roll free; FAIL otherwise" **FAIL.** (a) fails T1 to T4. (b) fails T5. (c) fails T1 and T3.

## 3. The three arrangements

### 3.1 (a) ths, the net that is not handed

Zero frequency occurs at 120 of the 512 grid points. The only point with three or more
zero-frequency motions is the zone centre, which for ths is the state where neighbours turn
opposite ways (the cell holds two spheres of each kind). It has **four** zero-frequency
motions there, one more than srs has at its own such point.

Expanding about it:

| Direction | $v^2$ of the four branches, units $k_t d^4/I$ | Travelling | Remarks |
|---|---|---|---|
| [100] | 0, 0, 1/16, 3/32 | 2 | both sideways, unequal speeds |
| [110] | 1/32, 1/32, 3/64, 3/64 | 4 | upper pair half along $k$ |
| [111] | 0.00755, 0.00755, 0.0862, 0.0862 | 4 | all four partly along $k$ |
| [001] | 0, 0, 1/8, 1/8 | 2 | both sideways, equal speeds |

Over the 204 directions (the frozen 203 and [001]; the count is an extra read-out): two
travelling branches in 2 directions, four in 202. The lower pair's $v^2$ runs from zero, which
it approaches as the direction nears the $xz$ or $yz$ plane, up to 0.033. The upper pair's
runs from 0.044 to $1/8$.

So ths has neither the count, nor the sideways character, nor the sameness in all directions.
The one expectation that held for it is E3: no handedness.

### 3.2 (b) the mirror image of srs

Zero frequency at 211 of 512 grid points, three zero-frequency motions at the point where
neighbours turn opposite ways, two travelling branches in every direction, both sideways,
$v^2 = 1/16$ in all 203 directions. A third branch does not travel. These are the numbers of
srs in attempt 1.

Handedness by direct diagonalization at $kd$ = 0.02, 0.01, 0.005:

| Direction | $|g|$ | Sense of the faster circular wave, srs | Same, mirror srs |
|---|---|---|---|
| [100] | 0.1768 | $-$ | $+$ |
| [111] | 0.2946 | $+$ | $-$ |

The sense is $h = i\,\hat k\cdot(\varphi\times\varphi^*)/|\varphi|^2$ for the common rotation
axis $\varphi$ of the wave; which sense is called $+$ is a convention, the reversal between
the two nets is not. E4 holds: the mirror net reverses the handedness exactly.

### 3.3 (c) srs and its mirror image in one cell

Six zero-frequency motions at the point where neighbours turn opposite ways, three from each
net. **Four travelling branches in every direction**, all sideways, all at $v^2 = 1/16$ at
leading order. At the next order they form two pairs of exactly equal speed, for example
along [100] at $kd = 0.01$: $\omega/k$ = 0.789867 twice and 0.791265 twice (units with
$\beta = 0.1$). From §3.2, each pair holds one circular wave of each sense, one from each net.
Two further branches do not travel (frequency growing as $k^2$), one from each net.

E5 holds: with nothing joining the nets, the count doubles.

## 4. What was expected, against what was found

| | Expected (frozen) | Found |
|---|---|---|
| E1 | ths: two travelling branches and one that does not travel in every direction | **Wrong.** Four zero motions at the point of expansion; four travelling branches in 202 of 204 directions |
| E2 | ths: speeds depend on direction, T4 fails | Right |
| E3 | ths: $g = 0$ | Right, where circular waves exist |
| E4 | mirror srs: same two waves, $g$ reversed | Right |
| E5 | pair: four travelling branches, T1 fails | Right |

The frozen note said in advance what E1 to E5 all holding would mean. E1 did not hold, so that
reading is not available as written. §6 says what the result supports instead.

## 5. Extra checks (not part of the frozen tests)

### 5.1 The sign of the handedness of srs depends on direction

Attempt 1 gave $g$ along [100] and [111] as magnitudes. The senses in §3.2 show the sign is
opposite in those two directions. Standard symmetry reasoning allows this: for a cubic net
without mirror symmetry, the handed part of the long-wave equation is third order in the wave
vector $q$ and has two independent terms, an axial vector
$A = g_1\,q^2\,q + g_2\,(q_x^3, q_y^3, q_z^3)$. Then along a unit direction $n$

$$g(n) = \pm\left[g_1 + g_2\,(n_x^4 + n_y^4 + n_z^4)\right],$$

with the upper sign for one hand of the net and the lower for the other. Fitting the two
numbers to [100] and [111] alone gives $g_1 = 3/(4\sqrt2)$ and $g_2 = -1/\sqrt2$ up to the
overall sign convention. The form then predicts every other direction, and direct
diagonalization agrees to five digits in all eight further directions tried, on both hands:

| Direction | $\sum n_i^4$ | $g$ computed (srs, signed) | Two-term form |
|---|---|---|---|
| [100] | 1 | $-0.17678$ | $-0.17678$ |
| [111] | 1/3 | $+0.29463$ | $+0.29463$ |
| [110] | 1/2 | $+0.17678$ | $+0.17678$ |
| [123] | 1/2 | $+0.17678$ | $+0.17678$ |
| [012] | 0.68 | $+0.04950$ | $+0.04950$ |
| five random | 0.39 to 0.97 | $-0.158$ to $+0.253$ | same to five digits |

Consequences (mine):

- $g = 0$ on the cone of directions with $\sum n_i^4 = 3/4$ (checked: $|g| = 10^{-6}$ at one
  such direction). On that cone a wave does not turn at first order.
- Averaged over all directions, $\sum n_i^4 = 3/5$ and $g = 0.106$ in magnitude. The
  handedness does not average away.
- The two "random directions" of attempt 1, 0.0267 and 0.2732, lie within the range this
  form allows, from $-0.177$ to $+0.295$.
- The bound of attempt 1 ($g\,d < 3.2\times10^{-51}$ m, so $d$ below about $10^{-50}$ m) is
  unchanged in order of magnitude for every direction off that cone. The two bursts it rests
  on lie in different directions and the cone has no width.

This differs from the textbook statement that a cubic crystal without mirror symmetry turns
light equally in every direction (from memory, not retrieved today). That statement is for
light passing through a crystal, where only the crystal's response is expanded in the wave
vector. Here the net is the medium of the wave itself, so the second term is of the same
order as the first. (Mine.)

### 5.2 Why srs gave the curl-only energy

For a cubic net, the long-wave energy of a rotation pattern $\varphi$ about the alternating
state has the general form $\varphi^\dagger M(q)\varphi$ with
$M(q) = A\,q^2\,\mathbb 1 + B\,q q^{T} + C\,\mathrm{diag}(q_x^2, q_y^2, q_z^2)$. MacCullagh's
curl-only energy is $B = -A$, $C = 0$.

On srs there are motions that cost nothing at all, at any wavelength, whenever the wave
vector measured from the alternating state lies in a plane perpendicular to a body diagonal.
Checked at $q$ = 0.1, 0.3 and 0.6 (units $1/d$): the lowest $\omega^2$ is below $10^{-14}$ for
five such wave vectors, and between $4\times10^{-7}$ and $10^{-2}$ for three wave vectors in
no such plane. As $q$ goes to zero these motions lie in the three-fold zero space, so $M(q)$
must have a zero eigenvalue for every $q$ in those planes.

With $A > 0$, solving that condition gives three solutions and no others: $B = -A$, $C = 0$; $B = 2A$,
$C = -6A$; and $B = 2A/3$, $C = -2A$. The last two make the energy negative along a cube edge
(lowest eigenvalue $-3A$ and $-A/3$ there). Only the curl-only form is left.

So on srs the form follows from three things: cubic symmetry, energy never negative, and the
zero-cost motions on those four planes. It does not follow from the count of conditions
against freedoms. ths has the same count and gives neither two waves nor sameness in all
directions. (Mine.)

### 5.3 A dated line added to the attempt-1 result

One dated line was added to §4.4 of
`research/2026-12-21_derivation-01-small-signal-wave-equation_result.md` saying that its
values of $g$ are magnitudes and pointing here. Nothing else in that note was changed.

## 6. What the result supports (mine)

1. In the rotation-only gear model, of the arrangements tried so far (fcc, bcc, sc, diamond,
   srs, ths, mirror srs, the pair), exactly two sideways waves at one speed in every direction
   appear on a single srs net of either hand and nowhere else.
2. Sameness in all directions at this order needs cubic symmetry, or a coincidence of
   numbers. On srs it also needed the zero-cost motions of §5.2.
3. The regular net with three contacts is srs, and it is handed (Standard; see §10 for what
   was retrieved and what is from memory). I have not searched the many other three-contact
   nets with cubic symmetry and more than one kind of sphere or contact. So "no arrangement
   of this family passes" is **not shown**. What is shown is that the two simplest ways of
   removing the hand both fail.
4. The pair would pass if something tied the turning of the two nets together so that only
   their common motion stayed soft. Pair contacts between spheres of one size do not do this:
   the nets are 1.2247 contact lengths apart. Naming such a tie would be a new assumption. I
   have not made one.
5. The other two failures of the near miss (a rest frequency from any grip on twist or roll;
   the centres must be held) are untouched by this attempt.

## 7. For Grant

The choice put to him after attempt 1 is updated, since its recommended option is now done
and failed. The candidates, none acted on:

- Go on to derivations 2 and 3 with the single-handed srs gear model as the provisional
  medium, carrying its three failures as named open debts. (My suggestion.)
- A wider paper scan of three-contact nets, frozen first, to settle whether any net without a
  hand gives two waves.
- A second attempt with a spin on every voxel.
- Pause until it is talked through.

A question that sits under the first two: the corpus uses the vacuum's single hand elsewhere
(§8, first quote). A vacuum with both hands would remove that use; a vacuum with one hand has
to answer the polarization bound.

## 8. Against the corpus (at `main` @ `73e324b5ab`)

- `manuscript/ave-kb/vol2/nuclear-field/ch10-open-problems/baryon-asymmetry.md`:32: "The AVE lattice (SRS/K4 crystal) has definite chirality --- it is not superimposable on its mirror image."
- `manuscript/ave-kb/common/trampoline-framework.md`:25: "two interpenetrating sublattices (A, B) carry opposite chirality"
- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/chiral-mechanical-gyrotropy.md`:67: "`δ_chiral(optical) ≈ 1.7×10⁻⁹` is `~11 OOM` below the `~10⁻¹⁹`–`10⁻²⁰` SME cavity bounds."
- `research/2026-07-04_lorentz-on-srs_result.md`:127: "the two transverse branches DEGENERATE — NO cold birefringence"

Reading of these (mine):

1. **The corpus's vacuum has one hand** (first quote), and it uses that hand for the excess
   of matter over antimatter. Arrangement (c) is therefore not the corpus's vacuum.
2. **The second quote is about the two halves of one net**, the spheres that turn opposite
   ways in the gear model's alternating state, not about two nets. I have not tested that
   sentence. I note only that every sphere of one srs net is carried to every other by a
   rotation or screw motion of the net, with no mirror involved.
3. **A direction error in the third quote (Rule 10: measurement and arithmetic outrank the
   corpus).** The leaf says its first-order handed term, $\delta \approx 1.7\times10^{-9}$ at
   633 nm, is about eleven orders below bounds of $10^{-19}$ to $10^{-20}$. But
   $1.7\times10^{-9}$ is larger than $10^{-19}$ by a factor of about $10^{10}$. As written,
   the comparison runs the wrong way. If $\delta$ is the fractional difference in speed of
   the two circular waves, which is how the leaf presents it, it would turn the plane of
   polarization by $\pi\delta/\lambda \approx 8\times10^{-3}$ radians per metre at 633 nm
   (my arithmetic). Against the gamma-ray-burst bound used in attempt 1, the leaf's
   coefficient $4.30\times10^{-4}$ times $\ell_{node}$ is $1.7\times10^{-16}$ m, where the
   bound is $3.2\times10^{-51}$ m: over by about 35 orders, the same class of excess that
   `field-free-optical-activity.md`:24 to :25 already records for the other handed channel.
   The same wording is at lines 16, 80, 83 and 92 of that leaf and at lines 41, 172 to 173
   and 237 to 238 of `research/2026-07-04_lorentz-on-srs_result.md`.
4. **The fourth quote is from the same corpus result** and says its two sideways branches
   show no splitting at all (to $1.7\times10^{-14}$ at $k\ell = 0.05$). A first-order handed
   term of $4.30\times10^{-4}$ would split them by about $2\times10^{-5}$ there. So within
   that result the handed term is not a measured splitting of the light branches. The two
   statements need reconciling by whoever owns the leaf. I have not rerun the corpus driver
   (no runs), and I have not checked which quantity the quoted cavity bounds limit.
5. Nothing here was edited. These are findings for Grant, listed under the hold.

## 9. Limits of this attempt

- Three arrangements, not all nets. One net without a hand was tried.
- Rotation only, centres held, twist and roll free: the class that attempt 1's rule calls a
  way out.
- Numerical linear algebra with numpy; no symbolic check; nobody else has checked it.
- The checks of §5 and the read-outs marked extra are outside the frozen tests.
- §8 item 3 rests on reading $\delta$ as a fractional speed difference. If the leaf means
  something else by it, item 3 changes and item 4 stands.

## 10. Sources

*Retrieved today.* Delgado-Friedrichs, O'Keeffe and Yaghi, "Three-periodic nets and tilings:
regular and quasiregular nets", Acta Crystallographica A (2003), abstract page: regular nets
are those whose symmetry requires the coordination figure to be a regular polygon or
polyhedron, and there are five of them. The polarization bounds are those retrieved for
attempt 1 (Wei, arXiv:1905.03413).

*From memory, not retrieved today.* That srs is the one of those five with three contacts.
That the frozen note's stronger sentence (srs as the only three-contact net with cubic
symmetry in which all spheres and all contacts are alike) is the same statement in other
words. The textbook result on cubic crystals turning light equally in all directions. That
srs with its mirror image is the pair of channel networks of the gyroid surface.

*Corpus lines.* Quoted where used, at `main` @ `73e324b5ab`.

---

## Appendix. The scripts, exactly as run

Each imports `d1.py` from the appendix of the attempt-1 result. Python 3 with numpy.

**`d1b.py`** — the frozen computation for the three arrangements.

```python
"""Derivation 1, attempt 2: rotation-only gear model (centres held, twist and roll free) on ths, mirror srs, srs + mirror."""
import numpy as np, itertools
from math import sqrt, pi
from d1 import *
np.set_printoptions(precision=6, suppress=True, linewidth=220)
s3 = sqrt(3)
def net2(name):
    if name == 'ths':
        A = np.array([[s3, 0, 0], [0, s3, 0], [s3/2, s3/2, 3.0]])
        B = np.array([[0, 0, 0], [s3/2, 0, -0.5], [0, 0, 1.0], [0, s3/2, 1.5]])
    elif name == 'srs':
        A, B = net('srs')
    elif name == 'srs_mirror':
        A, B = net('srs'); B = -B
    elif name == 'srs_pair':
        A, B = net('srs'); B = np.vstack([B, -B])
    return A, B
def pol(vec, N, kh):
    th = vec.reshape(N, 3); wt = (abs(th)**2).sum()
    along = (abs(th @ kh)**2).sum()/max(wt, 1e-300)
    return along
D = dirs()
if __name__ == '__main__':
    for name in ('ths', 'srs_mirror', 'srs_pair'):
        A_, B_ = net2(name); N = len(B_); bl = bonds(A_, B_); R = rows(bl, N); G = 2*pi*np.linalg.inv(A_).T
        print("=====", name, "spheres per cell", N, "contacts per sphere", len(bl)/N)
        for beta in (0.1, 1/6):
            par = (1.0, 1.0, 0.0, 0.0, beta)
            zs = []
            for c in itertools.product(range(8), repeat=3):
                k = (np.array(c)/8) @ G
                w = np.linalg.eigvalsh(Dk(R, N, k, par, ROT(N)))
                nz = int((w < 1e-9*max(1, w.max())).sum())
                if nz: zs.append((np.array(c)/8, nz))
            multi = [z for z in zs if z[1] >= 3]
            print(f" beta={beta:.4f}: grid points with zero frequency: {len(zs)} of 512; points with three or more: {[(tuple(z[0]), z[1]) for z in multi]}")
            for z0, nz0 in multi:
                k0 = z0 @ G
                extra = [np.array([0, 0, 1.0])] if name == 'ths' else []
                V = []; worstT = 0; flatmin = 1; cnt = set()
                lab = ['100', '110', '111'] + ['r']*200 + ['001']*len(extra)
                for i, kh in enumerate(D + extra):
                    e, U, nz, first, w0 = longwave(R, N, k0, kh, par, ROT(N))
                    o = np.argsort(e); e = e[o]; U = U[:, o]
                    trav = [j for j in range(len(e)) if e[j] > 1e-9]; cnt.add(len(trav))
                    V.append(e)
                    for j in trav: worstT = max(worstT, pol(U[:, j], N, kh))
                    if lab[i] != 'r': print(f"   about {tuple(z0)} dir {lab[i]}: v2 = {np.round(e, 9)}  along-k fractions {[round(pol(U[:, j], N, kh), 6) for j in range(len(e))]}")
                V = np.array(V)
                print(f"   travelling branches per direction: {sorted(cnt)}; v2 ranges per branch: {[(round(V[:, j].min(), 9), round(V[:, j].max(), 9)) for j in range(V.shape[1])]}; worst along-k fraction of travelling branches {worstT:.2e}; v2*beta ranges {[(round(V[:, j].min()*beta, 6), round(V[:, j].max()*beta, 6)) for j in range(V.shape[1])]}")
        # handedness by direct diagonalization near the alternating point(s)
        par = (1.0, 1.0, 0.0, 0.0, 0.1)
        for z0, nz0 in multi:
            k0 = z0 @ G
            for lab, kh in (('100', D[0]), ('111', D[2])) + ((('001', np.array([0, 0, 1.0])),) if name == 'ths' else ()):
                out = []
                for q in (0.02, 0.01, 0.005):
                    w2 = np.linalg.eigvalsh(Dk(R, N, k0 + q*np.array(kh), par, ROT(N)))
                    w = np.sqrt(np.clip(w2, 0, None)); lin = [x for x in w if x > 0.2*q][:4]
                    out.append((q, [round(x/q, 6) for x in lin]))
                print(f"   near {tuple(z0)} dir {lab}: lowest w/q with w > 0.2 q: {out}")
```

**`d1b_geom.py`** — the geometry checks made before freezing.

```python
import numpy as np, itertools
from math import sqrt
from d1 import bonds, net
s3 = sqrt(3)
# ths, the (10,3)-b net: zigzag chains in the xz-plane joined by vertical bonds to zigzag chains in the yz-plane
A = np.array([[s3, 0, 0], [0, s3, 0], [s3/2, s3/2, 3.0]])
B = np.array([[0, 0, 0], [s3/2, 0, -0.5], [0, 0, 1.0], [0, s3/2, 1.5]])
bl = bonds(A, B)
print("ths: contacts per sphere:", [sum(1 for b in bl if b[0] == s) for s in range(4)])
for s in range(4):
    ns = [b[2] for b in bl if b[0] == s]
    ang = [np.degrees(np.arccos(np.clip(ns[i] @ ns[j], -1, 1))) for i in range(3) for j in range(i+1, 3)]
    print("  site", s, "angles", np.round(ang, 3), "triple product", round(float(np.dot(ns[0], np.cross(ns[1], ns[2]))), 9))
# second-neighbour distance (no extra contacts)
dmin = 9
for s, rs in enumerate(B):
    for s2, r2 in enumerate(B):
        for c in itertools.product(range(-2, 3), repeat=3):
            dd = np.linalg.norm(r2 + np.array(c) @ A - rs)
            if dd > 1 + 1e-6: dmin = min(dmin, dd)
print("  next distance beyond contact:", dmin, " volume per sphere:", abs(np.linalg.det(A))/4)
# handedness check: is the net equal to its mirror image (x -> -x) up to a translation?
def canon(P, A):
    f = np.linalg.solve(A.T, P.T).T; f = f - np.floor(f + 1e-9); return sorted(tuple(np.round(x, 6) % 1) for x in f)
P = B.copy(); M = P * np.array([-1, 1, 1])
ok = False
for s in range(4):
    for t in range(4):
        sh = B[s] - M[t]
        if canon(M + sh, A) == canon(P, A): ok = True
print("  ths equals its own mirror image (up to a shift):", ok)
# srs and its mirror image: nearest distance between the two nets
A2, B2 = net('srs'); a = 2*sqrt(2)
Bm = -B2
dm = 9
for r1 in B2:
    for r2 in Bm:
        for c in itertools.product(range(-3, 4), repeat=3):
            dm = min(dm, np.linalg.norm(r2 + np.array(c) @ A2 - r1))
print("srs and its mirror image (inverted through the origin): nearest distance between the two nets:", dm, "(contact length = 1)")
# is srs equal to its own mirror image?
ok = False
for s in range(4):
    for t in range(4):
        sh = B2[s] - Bm[t]
        if canon(Bm + sh, A2) == canon(B2, A2): ok = True
print("  srs equals its own mirror image (up to a shift):", ok)
```

**`d1b_t5.py`** — the frozen handedness read-out to more digits; [110] and the contact count are extra.

```python
"""Frozen T5 read-out for ths and the pair, to more digits: relative splitting of the lowest travelling pairs by direct diagonalization."""
import numpy as np
from math import sqrt, pi
from d1 import *
from d1b import net2
np.set_printoptions(precision=10, suppress=True, linewidth=200)
def lows(name, z0, kh, q, beta=0.1, n=6):
    A_, B_ = net2(name); N = len(B_); R = rows(bonds(A_, B_), N); G = 2*pi*np.linalg.inv(A_).T; k0 = np.array(z0) @ G
    kh = np.array(kh, float); kh /= np.linalg.norm(kh)
    w2 = np.linalg.eigvalsh(Dk(R, N, k0 + q*kh, (1.0, 1.0, 0.0, 0.0, beta), ROT(N)))
    return np.sqrt(np.clip(w2[:n], 0, None))/q
for lab, kh in (('100', [1, 0, 0]), ('111', [1, 1, 1]), ('001', [0, 0, 1]), ('110', [1, 1, 0])):
    for q in (0.02, 0.01, 0.005):
        w = lows('ths', [0, 0, 0], kh, q, n=4)
        pairs = [(w[0], w[1]), (w[2], w[3])]
        print(f"ths dir {lab} kd={q}: lowest four w/q = {np.round(w, 8)}; splitting/(mean kd) of lower pair {(w[1]-w[0])/max(0.5*(w[0]+w[1]),1e-300)/q:.3e}, of upper pair {(w[3]-w[2])/(0.5*(w[2]+w[3]))/q:.3e}")
for lab, kh in (('100', [1, 0, 0]), ('111', [1, 1, 1])):
    for q in (0.02, 0.01, 0.005):
        w = lows('srs_pair', [.5, .5, .5], kh, q, n=6)
        print(f"pair dir {lab} kd={q}: lowest six w/q = {np.round(w, 8)}")
# the pair has no contact between the two nets: check the contact list
A_, B_ = net2('srs_pair'); bl = bonds(A_, B_)
print("pair: contacts joining net 1 (sites 0-3) to net 2 (sites 4-7):", sum(1 for b in bl if (b[0] < 4) != (b[1] < 4)), "of", len(bl))
```

**`d1b_hel.py`** — sense of the circular waves on srs and its mirror image; the first form of the algebra check (extra).

```python
import numpy as np
from math import sqrt, pi
from d1 import *
from d1b import net2
def helicity(name, kh, q=0.01, beta=0.1):
    A_, B_ = net2(name); N = len(B_); R = rows(bonds(A_, B_), N); G = 2*pi*np.linalg.inv(A_).T; H = np.array([.5,.5,.5]) @ G
    w2, V = np.linalg.eigh(Dk(R, N, H + q*np.array(kh), (1.0, 1.0, 0.0, 0.0, beta), ROT(N)))
    out = []
    for j in (1, 2):
        th = V[:, j].reshape(N, 3)
        # common axis vector: dominant right singular vector
        M = th.conj().T @ th; ev, evec = np.linalg.eigh(M); phi = evec[:, -1].conj()
        h = (1j * np.dot(kh, np.cross(phi, phi.conj()))).real / np.vdot(phi, phi).real
        out.append((round(float(np.sqrt(w2[j])/q), 6), round(float(h), 4)))
    return out
for lab, kh in (('100', np.array([1.0,0,0])), ('111', np.array([1,1,1])/sqrt(3))):
    print(lab, "srs        (speed, helicity) slow, fast:", helicity('srs', kh))
    print(lab, "srs_mirror (speed, helicity) slow, fast:", helicity('srs_mirror', kh))
# algebra check: cubic form M(q) = A q^2 1 + B q q^T + C diag(q_a^2); zero-cost motion required for every q on the planes perpendicular to <111>
A = 1.0
for C in (0.0, 0.3, -0.3):
    B = -A - C/2
    mins = []
    for q in (np.array([1.0,-1,0]), np.array([1.0,1,-2]), np.array([2.0,-1,-1]), np.array([1.0,-3,2])):
        M = A*(q@q)*np.eye(3) + B*np.outer(q,q) + C*np.diag(q*q); mins.append(round(float(np.linalg.eigvalsh(M).min()/(q@q)),6))
    print("C =", C, "B = -A - C/2 =", B, " lowest eigenvalue / q^2 for four q in the plane perpendicular to (111):", mins)
```

**`d1b_cnt.py`** — count of travelling branches per direction on ths (extra read-out).

```python
"""Read-out only: how many of the 203 frozen directions (plus [001]) give two and how many give four travelling branches on ths."""
import numpy as np
from math import pi
from d1 import *
from d1b import net2
A_, B_ = net2('ths'); N = len(B_); R = rows(bonds(A_, B_), N); G = 2*pi*np.linalg.inv(A_).T
par = (1.0, 1.0, 0.0, 0.0, 0.1); D = dirs() + [np.array([0, 0, 1.0])]
cnt = {}; vmin = 9; vmax = 0
for kh in D:
    e, U, nz, first, w0 = longwave(R, N, np.zeros(3), kh, par, ROT(N))
    t = [x for x in e if x > 1e-9]; cnt[len(t)] = cnt.get(len(t), 0) + 1
    vmin = min(vmin, min(t)); vmax = max(vmax, max(t))
print("directions:", len(D), "travelling-branch counts:", cnt, " smallest and largest travelling v2*beta:", round(vmin*0.1, 6), round(vmax*0.1, 6))
```

**`d1b_g.py`** — sign of the handedness against direction (extra, §5.1).

```python
"""Extra check, outside the frozen tests: direction dependence of the handedness of the srs gear model.
Symmetry allows two third-order terms for a cubic net with rotations only: A = g1 q^2 q + g2 (qx^3, qy^3, qz^3).
Then the signed g along a unit direction n is g(n) = g1 + g2 * sum(n_i^4)."""
import numpy as np
from math import sqrt, pi
from d1 import *
from d1b import net2
def signed_g(name, kh, q=0.005, beta=0.1):
    A_, B_ = net2(name); N = len(B_); R = rows(bonds(A_, B_), N); G = 2*pi*np.linalg.inv(A_).T; H = np.array([.5, .5, .5]) @ G
    kh = np.array(kh, float); kh /= np.linalg.norm(kh)
    w2, V = np.linalg.eigh(Dk(R, N, H + q*kh, (1.0, 1.0, 0.0, 0.0, beta), ROT(N)))
    res = []
    for j in (1, 2):
        th = V[:, j].reshape(N, 3); M = th.conj().T @ th; ev, evec = np.linalg.eigh(M); phi = evec[:, -1].conj()
        h = (1j*np.dot(kh, np.cross(phi, phi.conj()))).real/np.vdot(phi, phi).real
        res.append((sqrt(max(w2[j], 0)), h))
    (w_a, h_a), (w_b, h_b) = res
    wp = w_a if h_a > 0 else w_b; wm = w_b if h_a > 0 else w_a
    return (wp - wm)/(0.5*(wp + wm))/q, h_a, h_b
g1, g2 = 3/(4*sqrt(2)), -1/sqrt(2)   # fitted from [100] and [111] only; the other rows are predictions
rng = np.random.default_rng(7)
tests = [('100', [1, 0, 0]), ('111', [1, 1, 1]), ('110', [1, 1, 0]), ('123', [1, 2, 3]), ('012', [0, 1, 2])] + [('rand%d' % i, rng.normal(size=3)) for i in range(5)]
for name in ('srs', 'srs_mirror'):
    s = 1 if name == 'srs' else -1
    print(name)
    for lab, n in tests:
        n = np.array(n, float); n /= np.linalg.norm(n); S4 = float((n**4).sum())
        g, ha, hb = signed_g(name, n)
        print(f"  dir {lab:6s} sum n^4 = {S4:.4f}  signed g (w_plus - w_minus)/(w_mean q) = {g:+.5f}   two-term form {s*(g1 + g2*S4):+.5f}   helicities of the two branches {ha:+.3f} {hb:+.3f}")
# a direction on the cone sum n^4 = 3/4 where the two-term form gives zero
t = np.linspace(0, 1, 200001); n = np.stack([np.sqrt(1 - t**2), t, 0*t], 1); S4 = (n**4).sum(1); i = np.argmin(abs(S4 - 0.75)); n0 = n[i]
print("direction with sum n^4 = 3/4:", np.round(n0, 5), " signed g there:", round(signed_g('srs', n0)[0], 6))
print("average of sum n^4 over all directions = 3/5; direction-averaged g of srs =", round(g1 + g2*0.6, 5))
```

**`d1b_planes.py`** — zero-cost motions on the four planes and the algebra of §5.2 (extra).

```python
"""Extra check: on srs (rotation only, twist and roll free) the lowest frequency is exactly zero for wave vectors,
measured from the alternating point H, that lie in a plane perpendicular to a body diagonal, and not otherwise."""
import numpy as np
from math import pi
from d1 import *
from d1b import net2
A_, B_ = net2('srs'); N = len(B_); R = rows(bonds(A_, B_), N); G = 2*pi*np.linalg.inv(A_).T; H = np.array([.5, .5, .5]) @ G
par = (1.0, 1.0, 0.0, 0.0, 0.1)
for lab, kh in (('[1,-1,0]  in plane perp [111]', [1, -1, 0]), ('[1,1,-2]  in plane perp [111]', [1, 1, -2]), ('[2,-1,-1] in plane perp [111]', [2, -1, -1]),
                ('[1,1,0]   in plane perp [1,-1,1]', [1, 1, 0]), ('[1,0,0]   in no such plane', [1, 0, 0]), ('[1,1,1]   in no such plane', [1, 1, 1]), ('[1,2,3]   in plane perp [1,1,-1]', [1, 2, 3]), ('[1,2,4]   in no such plane', [1, 2, 4])):
    kh = np.array(kh, float); kh /= np.linalg.norm(kh)
    out = []
    for q in (0.1, 0.3, 0.6):
        w2 = np.linalg.eigvalsh(Dk(R, N, H + q*kh, par, ROT(N))); out.append(f"{w2[0]:.2e}")
    print(lab, " lowest w^2 at q = 0.1, 0.3, 0.6:", out)
# Algebra check. Cubic form M(q) = A q^2 1 + B q q^T + C diag(q_a^2), A = 1. Which (B, C) make det M(q) = 0 for EVERY q in the plane perpendicular to (1,1,1)?
def M(q, B, C):
    q = np.array(q, float); return (q @ q)*np.eye(3) + B*np.outer(q, q) + C*np.diag(q*q)
qs = [np.array(v, float) for v in ([1, -1, 0], [1, 1, -2], [2, -1, -1], [1, -3, 2], [3, -4, 1], [5, -2, -3])]
# q = (1,-1,0) has eigenvalues 2+2B+C (along q), 2+C (along (1,1,0)), 2 (along z): so either B = -1 - C/2, or C = -2.
print("branch 1, B = -1 - C/2: values of C (scanned -6..6) at which det M = 0 for all six q:")
Cs = np.linspace(-6, 6, 120001)
worst = np.zeros_like(Cs)
for q in qs:
    d = np.array([abs(np.linalg.det(M(q, -1 - C/2, C)))/(q @ q)**3 for C in Cs]); worst = np.maximum(worst, d)
print("   ", [round(float(c), 4) for c, w in zip(Cs, worst) if w < 1e-9])
print("branch 2, C = -2: values of B (scanned -6..6) at which det M = 0 for all six q:")
Bs = np.linspace(-6, 6, 120001); worst = np.zeros_like(Bs)
for q in qs:
    d = np.array([abs(np.linalg.det(M(q, B, -2.0)))/(q @ q)**3 for B in Bs]); worst = np.maximum(worst, d)
sol = [round(float(b), 4) for b, w in zip(Bs, worst) if w < 1e-4]
print("   near", sol[:1], "to", sol[-1:], "(exact value 2/3); lowest eigenvalue of M there along [100]:", round(float(np.linalg.eigvalsh(M([1, 0, 0], 2/3, -2.0)).min()), 6), "(negative: excluded, the energy cannot be negative)")
print("check at B = 2/3, C = -2: max |det|/q^6 over the six q:", max(abs(np.linalg.det(M(q, 2/3, -2.0)))/(q @ q)**3 for q in qs))
print("branch 1 solution C = 0, B = -1 is the curl-only form: M = q^2 1 - q q^T")
# Branch 1 again, without a scan range: det M is a cubic in C for each q; list its roots for five q and keep the common ones.
for q in qs[1:]:
    xs = np.array([-3.0, -1.0, 1.0, 2.0]); ys = [np.linalg.det(M(q, -1 - x/2, x))/(q @ q)**3 for x in xs]
    print("   q =", q.astype(int), " roots in C of det M (branch 1):", np.round(np.sort(np.roots(np.polyfit(xs, ys, 3)).real), 6))
print("common roots: C = 0 (B = -1, curl-only) and C = -6 (B = 2); at C = -6, B = 2 the lowest eigenvalue of M along [100] is",
      round(float(np.linalg.eigvalsh(M([1, 0, 0], 2.0, -6.0)).min()), 6), "(negative: excluded)")
```
