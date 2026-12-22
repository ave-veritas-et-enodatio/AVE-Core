# The back reaction of the medium's light on the moving unit: weight, inertia and width — RESULT: V1 TO V3, B1 TO B3, B5 AND B6 HOLD; B4 (NO WIDE PART) FAILS

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Eigenvalues and sums for fixed matrices
on blocks of the net, and arithmetic. No engine code, nothing stepped in time, no relaxation
by repeated steps, no KB or manuscript edit, no claim minted, no matrix row, no status
changed.

Prereg-file: research/2026-12-22_contact-pattern-medium-back-reaction-of-light-on-the-moving-unit_prereg.md
Prereg-commit: ce9c7ec309f0520ec3a6ec5ae082def392a13c45

**What this is.** The result of the test that followed two questions of Grant's. The claim,
the model, the method and nine pass tests were committed before anything was computed
(commit `ce9c7ec`). Nothing in the frozen part was changed afterwards. Read-outs that the
frozen part did not list are marked "extra".

**Grant's words.** *Grant* (2026-12-22, 17:01Z): "Both magnetic moment and mass, could those
be back reactions" and "A carrier wave".

**What this is not.** No assumption of the medium was changed. No sign on the ring term, no
cage, no second net. The unit here has no spin.

**Labels and tags.** *Grant*, *Mine*, *Standard*: as in the other notes on this branch.
Kind: a total (the unit's rest energy and inertia) and a density (which waves the added
inertia comes from). Where: one unit in an otherwise empty medium, on blocks up to 4,000
spheres, whose longest wave is 20 $d$. How fast: at rest and slowly moving. How strong:
small signal for the light (second order in the charge), full strength for the unit.

Units throughout: $\hbar c/d$ for energy, $d$ for length. $\alpha$ is the fine-structure
constant.

---

## 0. One screen

- **Eight tests hold and one fails.** By the frozen rule no summary line is given; the
  failed test is B4.
- **Rest energy.** The still part of the unit's field adds $0.869\,\alpha$, found here by a
  second route and equal to the earlier figure. The waves add $0.61\,\alpha\,t$ more, where
  $t$ is the hop. A unit at rest sends out no wave at all at this order (extra, §2.2).
- **Inertia.** It rises by 0.15 to 0.23 per cent. Two parts make this up.
  1. The contact's angle jitters, and that weakens the hop by 0.150 per cent, the same at
     every hop. This is the factor $F = 0.9985$ of the one-angle step found again by
     another route. Every earlier hop on this branch already contains it, so it is not new
     weight.
  2. One wave sent out and taken back adds an inertia of $1.44\,\alpha$ at the smallest hop,
     falling to $1.28\,\alpha$ at the largest. In circuit terms this is the energy stored
     in the magnetic field of the moving charge, the inductance of its motion. This part is
     new on this branch.
- **The field's own inertia is not its own rest energy.** The added inertia is 1.65 to 1.47
  times the still field's energy. The textbook figure for a charged shell is four thirds
  (from memory, not retrieved today). The net gives a little more.
- **Inertia and rest energy stay unrelated.** With the back reaction in, the unit's inertia
  times $c^2$ is between 47 and 1,721 times its rest energy.
- **The scale has not moved.** The unit's inertia is $9\times10^{15}$ to
  $1.5\times10^{17}$ electron weights at the largest grain allowed.
- **The failed test.** I froze that waves longer than 10 $d$ would supply under a tenth of
  the added inertia. They supply 11 to 14 per cent. The share from waves longer than a
  length $w$ follows a plain power, close to $10.2\,(d/w)^2$ (extra, §2.7), and that curve
  passes through a tenth at 10 $d$. I set the threshold on the curve without doing that sum
  first. Between 86 and 89 per cent of the added inertia still comes from waves shorter
  than 10 $d$.
- **For Grant's two questions (mine).** The light's back reaction does add weight, and the
  moment would follow the weight. But the weight it adds is on the grain's scale times
  $\alpha$, and the electron's is $1.3\times10^{-15}$ of the grain's scale. On a carrier
  wave: what travels with the unit has no envelope with a size of its own. Its share by
  wavelength is a pure power, and a pure power has no length in it. The only part that
  reaches the electron's own length is the ordinary far field of a charge.
- **What has to be true for the electron is unchanged.**

## 1. The frozen tests and their outcomes

- Frozen (V1): "V1 jitter: the root-mean-square ring sum from the block's waves is 0.0457 of a turn to within one per cent at L = 10"
  - Outcome: HOLDS. 0.045702 of a turn at $L=10$ (0.045690 and 0.045700 on the two smaller blocks).
- Frozen (V2): "V2 still field: the still field's energy of one unit, extrapolated in 1/L, is 0.87 alpha in units of hbar c/d to within two per cent"
  - Outcome: HOLDS. The three blocks give 0.685584, 0.709758 and 0.724256 for the lattice sum; on a straight line in $1/L$ they meet at 0.78227, which is $0.8689\,\alpha$. A curved fit gives 0.8688.
- Frozen (V3): "V3 light's speed: the lowest wave frequency of each block equals c times its wave number to within five per cent"
  - Outcome: HOLDS. The ratio is 0.9549, 0.9745 and 0.9836 for $L$ = 6, 8 and 10. The shortfall is the net's own bending of the light's curve at short waves; it falls as the square of the wave number.
- Frozen (B1): "B1 rest energy: the waves change the resting unit's energy by less than 3 alpha times 3t in size at every hop, and the still field adds 0.87 alpha hbar c/d"
  - Outcome: HOLDS. The waves raise the resting unit's energy by $0.004452\,t$, which is $0.61\,\alpha\,t$ and 6.8 per cent of the bound, the same at every hop. The still field adds $0.8689\,\alpha$.
- Frozen (B2): "B2 inertia: the waves change the unit's inertia by less than one per cent at every hop, and the change agrees between L = 8 and L = 10 to within a fifth of itself"
  - Outcome: HOLDS. The inertia rises by 0.154, 0.174 and 0.227 per cent at $t$ = 0.005, 0.025 and 1/12. Between $L=8$ and $L=10$ the rise moves by 0.6, 0.8 and 1.2 per cent of itself.
- Frozen (B3): "B3 not tied: with the back reaction included the unit's inertia times c squared differs from its rest energy by more than a factor of two at every hop and both values of U"
  - Outcome: HOLDS on every pair the frozen range admits. The inertia times $c^2$ is 408, 93 and 47 times the rest energy at $U=1$, and 1,721 times at $U=0.25$, where only $t=0.005$ keeps $J=2t$ at or below $U/6$.
- Frozen (B4): "B4 no wide part: waves longer than 10 d supply less than a tenth of the added inertia at L = 10"
  - Outcome: FAILS. Waves longer than 10 $d$ supply 11.2, 12.3 and 14.2 per cent of the added inertia at the three hops, not under a tenth. Section 2.7 gives the share shell by shell and what it follows.
- Frozen (B5): "B5 the scale: with the back reaction included the unit's inertia is more than 1e12 electron weights at the largest allowed grain at every hop"
  - Outcome: HOLDS. $1.5\times10^{17}$, $3.1\times10^{16}$ and $9.3\times10^{15}$ electron weights at the three hops, with the grain at $5\times10^{-28}$ m.
- Frozen (B6): "B6 the classical part: the rise of the fractional change of inertia between t = 0.005 and t = 1/12, divided by the rise in t, is an added inertia between one half and twice four thirds of the still field's energy, at L = 10"
  - Outcome: HOLDS. The rise is 0.009289, which is $1.27\,\alpha$, against four thirds of the still field's energy, $1.16\,\alpha$: a ratio of 1.10.

By the frozen rule, the summary line of the frozen note is not given, because B4 failed.

## 2. The numbers

### 2.1 The blocks and the checks of the method

| $L$ | spheres | contacts | waves | r.m.s. ring sum (turn) | lowest frequency over $c\times$ wave number | mean square of a contact's angle | lattice sum of the still field |
|---|---|---|---|---|---|---|---|
| 6 | 864 | 1,296 | 430 | 0.045690 | 0.9549 | 0.002918 | 0.685584 |
| 8 | 2,048 | 3,072 | 1,022 | 0.045700 | 0.9745 | 0.002952 | 0.709758 |
| 10 | 4,000 | 6,000 | 1,998 | 0.045702 | 0.9836 | 0.002968 | 0.724256 |

The number of waves is $2L^3-2$ on every block: two waves for each wave vector except zero,
as the waves step found. The still field's energy is $\hbar^2/2\rho$ times the lattice sum;
the sum's limit, 0.78227, gives 0.006341, which is $0.8689\,\alpha$.

### 2.2 Rest energy

At rest the unit's wave is the same on every sphere. The sent-and-taken-back term is then
zero to the last digit (below $10^{-33}$ on every block and at every hop).

*Extra, mine.* The reason is exact. The first-order coupling of a resting unit to a wave is
the sum of that wave's contact angles into each sphere, and the medium's light has none: its
waves are the patterns with no net angle into any sphere. So a unit at rest sends out
nothing. Only motion couples it to the light at first order.

What remains at rest is the jitter term. It raises the energy from $-3t$ by the fraction
$\langle a^2\rangle/2$, which is $0.004452\,t$ at $L=10$.

| $t$ | rise from the waves | the bound of B1, $3\alpha\times3t$ |
|---|---|---|
| 0.005 | 0.0000223 | 0.000328 |
| 0.025 | 0.0001113 | 0.001642 |
| 1/12 | 0.0003710 | 0.005473 |

### 2.3 Inertia

$r$ is the rise of the added energy with wave vector over the rise of the bare band, and
the change of inertia is $-r/(1+r)$. The three smallest wave vectors of each block give the
same $r$ to one part in $10^{13}$. At $L=10$:

| $t$ | $r$, jitter term | $r$, sent and taken back | $r$, both | change of inertia | the same at $L=8$ |
|---|---|---|---|---|---|
| 0.005 | $-0.0014839$ | $-0.0000524$ | $-0.0015363$ | $+0.15387$ % | $+0.15294$ % |
| 0.025 | $-0.0014839$ | $-0.0002531$ | $-0.0017370$ | $+0.17400$ % | $+0.17258$ % |
| 1/12 | $-0.0014839$ | $-0.0007773$ | $-0.0022612$ | $+0.22663$ % | $+0.22400$ % |

*The jitter term.* It is the same fraction at every hop, half the mean square of a
contact's angle. On the three blocks that half is 0.001459, 0.001476 and 0.001484, and on a
straight line in $1/L^2$ it meets 0.0014979 (extra). The one-angle step reported the factor
by which the field's jitter weakens a hop as $F = 0.9985033$; one minus that is 0.0014967.
So this term is that factor, reached here by summing over the block's waves. The hop of the
earlier notes, $t = JF/2$, already contains it. Read against those notes, the frozen $t$ of
this test is the hop before the factor, and the only new change of inertia is the next term.

*The sent-and-taken-back term.* As an inertia it is $-r/t$ in these units:

| $t$ | added inertia $\times c^2$ | in units of $\alpha$ | over the still field's energy | over four thirds of it |
|---|---|---|---|---|
| 0.005 | 0.010483 | 1.437 | 1.65 | 1.24 |
| 0.025 | 0.010123 | 1.387 | 1.60 | 1.20 |
| 1/12 | 0.009328 | 1.278 | 1.47 | 1.10 |

It falls as the hop grows because a lighter unit recoils more when it sends a wave. On a
straight line in $1/L^2$ the three figures in units of $\alpha$ become 1.49, 1.44 and 1.32
(extra).

*In circuit terms (mine).* The still field is the energy of a capacitor: charge held, no
current. The sent-and-taken-back term is the energy of an inductor: it is there only when
the charge moves and grows as the square of its speed, which is what an added inertia is.
The jitter term is a hop weakened by phase noise on the contact it crosses.

### 2.4 Inertia against rest energy

Rest energy: $U/2 - 3t$, plus the still field, plus the waves' rise. Inertia times $c^2$:
$1/t$, times one plus the change.

| $U$ | $t$ | rest energy | inertia $\times c^2$ | ratio |
|---|---|---|---|---|
| 1 | 0.005 | 0.49136 | 200.31 | 408 |
| 1 | 0.025 | 0.43145 | 40.07 | 93 |
| 1 | 1/12 | 0.25671 | 12.027 | 47 |
| 0.25 | 0.005 | 0.11636 | 200.31 | 1,721 |

At $U=0.25$ only the smallest hop is inside the frozen range. For information (extra), the
next hop there, $t=0.025$, would give 710; it has $J/U=0.2$, past the bulk's edge.

*Extra, mine.* Even the field's own share fails the relation. The still field holds
$0.869\,\alpha$ of energy and the moving field adds 1.47 to 1.65 times that as inertia. A
medium with a rest frame of its own, cut off at the grain, has no reason to give the ratio
one, and it does not.

### 2.5 The scale

With the grain at its largest allowed size, $5\times10^{-28}$ m, one unit of $\hbar c/d$ is
$7.72\times10^{14}$ electron rest energies. The unit's inertia is then $1.55\times10^{17}$,
$3.10\times10^{16}$ and $9.29\times10^{15}$ electron weights at the three hops. The back
reaction changes the fourth digit.

### 2.6 The classical part

The frozen read-out is the rise of the fractional change of inertia between the smallest
and the largest hop over the rise in hop: 0.009289, or $1.27\,\alpha$. Four thirds of the
still field's energy is 0.008454, or $1.16\,\alpha$. The ratio is 1.10, inside the frozen
band of one half to two.

### 2.7 The failed test: which waves the added inertia comes from

A wave's length is taken from its frequency, $2\pi c/\omega$. On the $L=10$ block the waves
run from 5.13 $d$ to 20.3 $d$ on that measure.

| longer than | number of waves | share at $t=0.005$ | share at $t=0.025$ | share at $t=1/12$ |
|---|---|---|---|---|
| 7 $d$ | 496 | 33.84 % | 35.14 % | 37.32 % |
| 10 $d$ | 108 | 11.23 % | 12.33 % | 14.15 % |
| 14 $d$ | 36 | 5.04 % | 5.78 % | 7.00 % |
| 20 $d$ | 24 | 3.74 % | 4.35 % | 5.37 % |

The 10 $d$ row is the frozen read-out, and it fails at every hop.

*Extra: the same by wave number.* Measured by wave number, one shell of the block sits at
exactly 10 $d$ (24 waves). Leaving it out, as "longer than" strictly asks, the 84 longer
waves supply 9.4, 10.4 and 12.0 per cent. So on that reading the test passes at the
smallest hop only. It fails on either reading.

*Extra, mine: the curve the shares follow.* For the jitter term the share from waves
longer than $w$ can be summed in one line. Each wave adds in proportion to one over its
frequency, and the number of waves up to a wave number $k$ grows as $k^3$, so the share
grows as $k^2$:

$$\text{share} = \frac{V\,(\hbar^2/\rho)}{24\pi^2\,\langle a^2\rangle}\,k^2 = 0.258\,k^2 = 10.2\,(d/w)^2,$$

with $V = 8\sqrt2\,d^3$ the volume of the net's repeating unit and $w=2\pi/k$. At the 84
waves this gives 9.4 per cent, as found. At 10 $d$ it gives 10.2 per cent. The frozen
threshold sat on this curve; I had not done the sum when I froze it.

The sent-and-taken-back term falls more slowly, roughly as $d/w$: its own share from waves
longer than 10 $d$ is 20 to 21 per cent and from waves longer than 20 $d$ is 9 per cent.

*What the failure does and does not show (mine).* The frozen claim said the added inertia
"sits within a few grains of the unit, with no wide part". That is too strong as worded.
Between 86 and 89 per cent comes from waves shorter than 10 $d$, and the rest falls off as
a plain power of the wavelength. What the numbers do show is that the fall-off is a power with no bend in it
anywhere on the block. A pure power has no length of its own, so the cloud that travels
with the unit has no size other than the grain. The blocks reach only 20 $d$, so nothing
longer than that was seen directly; beyond it the statement rests on the one-line sum above
for the jitter term and on the ordinary far field for the other.

*Standard.* The far field's energy outside a radius $r$ is $\alpha\hbar c/2r$ for a unit
charge. Outside the electron's own length that is $\alpha/2$ of the electron's rest energy,
0.36 per cent. That part is real, is the same for any charged object, and carries no new
length.

## 3. What I expected and what came out

| Expectation, written before computing | Outcome |
|---|---|
| The square-of-the-angle term narrows the hop by about a fifth of a per cent at every hop | 0.148 per cent at $L=10$, 0.150 in the limit, the same at every hop. Right in kind, a quarter too large. I had not seen that this is the factor $F$ already on the branch. |
| The sent-and-taken-back term is smaller and grows with the hop, near four thirds of the still field's energy, about $1.2\alpha$ | Smaller as a fraction and growing with the hop: right. As an inertia it is $1.44\alpha$ to $1.28\alpha$, so 1.10 to 1.24 times four thirds. |
| Nearly all of both comes from the shortest waves | Two thirds from waves shorter than 7 $d$, 86 to 89 per cent from waves shorter than 10 $d$. The frozen threshold was missed. |

## 4. What it means (mine)

- **"Could those be back reactions?"** The back reaction of the medium's own light on the
  unit is real and of the size standard electrodynamics gives: a rest energy and an inertia
  of order $\alpha$ times the grain's energy. It does not make the electron's weight, for
  three reasons that are now numbers. It is $10^{12}$ and more times too large at the
  largest grain allowed. It does not tie inertia to rest energy, even for the field's own
  share. And it brings no length other than the grain. The moment was not computed; for a
  charge with spin one half it follows from the weight, so it stands or falls with it.
- **"A carrier wave."** A carrier with an envelope needs two things with nearly equal
  frequencies, or one fast thing held inside one slow thing. The light's back reaction gives
  neither: the resting unit's lowest state is single, and the cloud that moves with it has
  no size of its own. The earlier note on Grant's seven questions said what a beat would
  need: two states of equal energy and opposite hand, joined only by a slip. Nothing here
  supplies that pair.
- **One thing learned about the medium.** A resting unit does not talk to the light at
  first order; only a moving one does. In the EE reading that is a charge and a current:
  the charge makes the still field, the current makes the magnetic one.
- **Nothing here is the electron.** The object is one grain wide, has no spin and weighs
  what the grain weighs.

## 5. Limits

- Second order in the charge only.
- Blocks up to 4,000 spheres; the longest wave is 20 $d$. The change of inertia moves by
  about one per cent of itself between the two larger blocks.
- The unit between sending and taking back may sit in any of its four bands, but no pairs
  are made on the way. The small-cluster result found that pairs change a hop by tens of
  per cent near the edge, so the row at $t=1/12$ carries that uncertainty.
- The mass is read from the block's smallest wave vectors, not from a limit of zero wave
  vector.
- The frozen test B3 names "both values of U"; at $U=0.25$ only one hop is in range.
- The length of a wave was taken from its frequency. The frozen wording did not say which
  measure; both are reported in §2.7.
- The four-thirds figure for a charged shell and the far-field energy are textbook results
  quoted from memory, not retrieved today.

## 6. Checks

- Every frozen line of §1 is copied from the frozen note by a script, not retyped.
- The two ways the light enters were checked against each other (extra). A pattern of
  contact angles that is the difference of a function on the spheres changes nothing
  physical, so at zero frequency its two terms must cancel. On blocks of 256 and 864
  spheres, for three patterns each, they cancel to $10^{-17}$.
- The number of waves equals $2L^3-2$ on every block.
- The r.m.s. ring sum and the still field's energy, both found earlier by sums over wave
  vectors, come out the same here from whole blocks (V1, V2).
- The half mean square of a contact's angle reproduces the earlier $F$ to five digits.
- The three directions of smallest wave vector agree to one part in $10^{13}$.
- Scripts and outputs are kept with the project's files (four scripts and four output
  files for this step); they are not part of the repository.
