# Exact levels of three small clusters of the one-number-per-contact medium, with the locking of a lone ring — RESULT: THE EARLIER NUMBERS STAND; A LONE RING DOES NOT LOCK AT THE BULK'S EDGE; ONE TEST FAILED AND ONE FROZEN FIGURE WAS MISWRITTEN

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Eigenvalues of fixed matrices for clusters
of four, ten and fourteen spheres, and arithmetic. No engine code, nothing stepped in time, no
relaxation by repeated steps, no KB or manuscript edit, no claim minted, no matrix row, no
status changed.

Prereg-file: research/2026-12-22_contact-pattern-medium-small-cluster-exact-levels_prereg.md
Prereg-commit: 56bf681c404650c18262facadf9f97be3d8a02d1

**What this is.** The result of the first of two ways of extending the work on paper that
Grant agreed to, with his question on locking added. The claim, the model, the method and
thirteen pass tests were committed before anything was computed (commit `56bf681`). Nothing
in the frozen part was changed afterwards. Read-outs that the frozen part did not list are
marked "extra".

**Grant's words.** *Grant* (2026-12-22, 15:52Z): "Yes I agree, 1 and 2 first". At 16:11Z he
asked what happens when the spheres of a ring lock, and at 16:13Z typed: "Let's do what we can
on paper, but give it an EE review first."

**What this is not.** Nothing was added to the medium and no assumption was changed. The sign
that would give exclusion was not tried.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

---

## 0. One screen

- **The earlier numbers stand.** Worked exactly on a ring of ten, a star of four and one
  cell, the rest state of a ring, the hop of a unit, the count's lack of exclusion and the
  twofold level of a unit near a pole all come out as the earlier steps had them.
- **Treating the field as fixed was good to a part in a thousand.** Letting the contact
  angles jitter as the quantum rule requires changes a hop by the factor 0.99928 on a ring,
  and lowers the spacing above the twofold level by 0.08 to 0.11 per cent. In circuit terms
  this is because the medium's 377 Ω is small against $\hbar/e^2$.
- **The first-order hop is a good number only well below the edge.** The correction is
  between 0.22 and 0.42 times $J^2/U$. On the ring it is a quarter of a per cent of the
  lowest spacing at $J/U = 0.01$, five per cent at 0.05, and 18 to 35 per cent at the bulk's
  mean-field edge, $J/U = 1/6$.
- **Grant's question: does a lone ring of ten lock?** Not at the coupling where the bulk's
  edge lies. There the ring is locked to 3 parts in 100,000, and the angles of opposite
  spheres are uncorrelated (0.002). It is a tenth locked at $J/U = 1/2$, about half at 1 and
  about seven tenths at 2. So a ring alone needs six to twelve times the coupling at which
  the bulk locks. In the medium as it stands, with one coupling everywhere, the bulk has
  locked long before a single ring would.
- **One test failed, and it is the interesting one.** I had expected that a winding of the
  ring (a current that goes round) would not be a sharp level anywhere on the range worked,
  and would need $J/U$ of ten or more. It is close to sharp already at $J/U = 2$: the two
  windings that meet at half a unit of threaded flux are split by 3 per cent of the step
  between them. At $J/U = 1$ they are not sharp (40 per cent). So a ring of ten that is in
  step also holds its windings, at a coupling five times lower than I expected.
- **One figure in the frozen note was miswritten.** The first test printed its formula value
  to seven digits and asked for nine. Against the formula the exact value agrees to
  $10^{-14}$. Recorded in §1 and §5.
- **A picture for the twofold level.** On one cell it is two states, one centred on each of
  the two spheres on the cell's threefold line. They cannot mix because the three chains of
  contacts between those spheres carry the pole's phases, a third of a turn apart, and three
  such phases add to zero.
- **Nothing here is the electron.** These are checks of numbers. Every object is still one
  grain wide.

## 1. The frozen tests and how each came out

**Ring of ten.**

- Frozen (R1): "R1 rest state: the exact lowest energy of the empty ring is 0.2795085 to within 1e-9, and the root-mean-square ring sum is 0.060603 of a turn to within 1e-6 of a turn, at both cuts of the whole number" **Holds against the formula; misses by the letter of the printed figure**: the exact energy is 0.27950849718747 at both cuts, equal to the formula value $\tfrac12\sqrt{10/32}$ to $10^{-14}$. The frozen line printed that value rounded to seven digits and then asked for $10^{-9}$; against the printed 0.2795085 the difference is $2.8\times10^{-9}$, which is the rounding. A fault of drafting in the frozen note, recorded here and not corrected there. The ring sum is 0.0606028 of a turn at both cuts, within $2\times10^{-7}$ of the printed figure.
- Frozen (R2): "R2 no slip: offsetting every contact number by one half changes the empty ring's lowest energy by less than 1e-9" **Holds**: the change is $1\times10^{-14}$ to $2\times10^{-14}$, which is the rounding of the arithmetic. The slip is too small to see, as the exponent 34.03 says it should be.
- Frozen (R3): "R3 the excluded reading on one ring: with g squared equal to pi over alpha the empty ring's lowest state has at least 0.999 of its weight on zero push, and the first level above lies 380.522 higher to within 0.1 per cent" **Holds**: 0.999999999998 of the weight on zero push; the first level lies 380.5217 above, within $3\times10^{-7}$ of 380.5218.
- Frozen (R4): "R4 hop with the field quantum, no pairs: at each of the eight pairs of U and J, the four spacings between the lowest five levels of the exact one-unit problem at P = 0 agree with those of the ten-by-ten first-order model to within one thousandth of J" **Holds**: the largest difference is $2.4\times10^{-4}J$ (at $U=1$, $J/U=1/6$); at $J/U=0.01$ it is below $10^{-5}J$ (§2.2).
- Frozen (R5): "R5 hop with pairs: at J/U = 0.01 and 0.05, for both U, the spacing between the two lowest levels at P = 2 differs from the first-order model's by no more than 2 J squared over U, and the change in that spacing from P = 1 to P = 2 is less than a fifth of the change from P = 0 to P = 1" **Holds**: the differences are 0.224 and 0.289 times $J^2/U$ for $U=1$, and 0.248 and 0.219 for $U=0.25$; the change from one pair to two is 0.0007 and 0.020 of the change from none to one for $U=1$, and 0.0006 and 0.018 for $U=0.25$ (§2.2).
- Frozen (R6): "R6 not in step at the bulk's edge: at J/U = 1/6 the locked fraction R is below 0.01, at both cuts" **Holds**: $R = 2.8\times10^{-5}$ with counts cut at 1 and $3.1\times10^{-5}$ cut at 2 (§2.3).
- Frozen (R7): "R7 in step at large coupling: R rises along the grid of J/U and is above one half at J/U = 2 (cut of 2)" **Holds**: $R = 3.1\times10^{-5}$, 0.099, 0.532, 0.720 at $J/U = 1/6$, $1/2$, 1, 2 (§2.3).
- Frozen (R8): "R8 a winding is not a sharp level on the grid: the slip ratio at J/U = 2 is above 0.1 (cut of 2)" **Fails**: the slip ratio at $J/U=2$ is 0.030, below 0.1. At $J/U=2$ a winding is close to a sharp level. It is not at $J/U=1$, where the ratio is 0.40 (§2.3, §4).

**Star of four.**

- Frozen (Y1): "Y1 exchange sign: on the state with one unit on j and one on l, the two orders of the three hops give the same non-zero state, the norm of their difference being below 1e-12 of the norm of either; the sign is plus 1" **Holds**: the two orders give the same state exactly (difference 0), one unit on $i$ and one on $k$ with the three contact numbers at $1,-1,1$ (§2.4).
- Frozen (Y2): "Y2 sharing: with two units on the four spheres and no sphere below zero there are ten states, not six, and the four with both units on one sphere lie U above the six with the units apart, before hopping" **Holds**: ten states; six at $U$ and four at $2U$ (§2.4).

**One cell.**

- Frozen (M1): "M1 rest state of a lone cell: the exact lowest energy of the empty cell's two ring freedoms is 0.684653 to within 1e-6, at both cuts" **Holds**: 0.684653202 with $|j|\le10$ and 0.684653197 with $|j|\le14$, against 0.684653197.
- Frozen (M2): "M2 twofold on one cell: with the pole's static field the two lowest levels of the fourteen-by-fourteen matrix are equal to within 1e-10 of t and the third lies at least 1e-3 t above; with no pole the lowest level is single, the second lying at least 1e-3 t above" **Holds**: with the pole the two lowest levels are equal to the last digit, at $-2.101003\,t$, and the third lies $0.482969\,t$ above; with no pole the lowest is single at $-2.198691\,t$ and the second lies $0.286462\,t$ above (§2.5).
- Frozen (M3): "M3 twofold with the pole's field quantum: at each t and each cut the two lowest levels are equal to within 1e-8 of t, and the spacing from them to the third level is within 1 per cent of the static spacing of M2" **Holds**: the two lowest levels differ by less than $2\times10^{-12}\,t$ at every $t$ and cut; the spacing to the third level is lower than the static one by 0.080, 0.087 and 0.106 per cent at $t=0.005$, 0.025 and $1/12$, the same at all three cuts (§2.5).

**Verdicts.**

- Frozen (Numbers): "THE EARLIER NUMBERS STAND ON SMALL CLUSTERS if R1 to R5, Y1, Y2 and M1 to M3 all hold; otherwise NOT ALL STAND, with each failed test and what it changes" By the letter R1 misses, on a rounded figure, and it changes nothing: against the formula it holds to $10^{-14}$. R2 to R5, Y1, Y2 and M1 to M3 hold as written. In substance: **THE EARLIER NUMBERS STAND ON SMALL CLUSTERS**.
- Frozen (Locking): "A LONE RING OF TEN DOES NOT LOCK AT THE BULK'S EDGE if R6 holds; IT HOLDS STEP AT LARGE COUPLING if R7 holds; ITS WINDINGS ARE NOT SHARP LEVELS ON THE GRID if R8 holds" R6 holds and R7 holds: **A LONE RING OF TEN DOES NOT LOCK AT THE BULK'S EDGE; IT HOLDS STEP AT LARGE COUPLING**. R8 fails, so the third statement is not made: by $J/U=2$ its windings are close to sharp levels.

## 2. The numbers

Units: $d=\hbar=c=1$, energies in $\hbar c/d$; $\kappa = 1.927746$, $\hbar^2/\rho = 0.016210642$.

### 2.1 The empty ring

| | exact, $|\ell|\le12$ | exact, $|\ell|\le16$ | formula |
|---|---|---|---|
| lowest energy | 0.27950849718747 | 0.27950849718746 | 0.27950849718747 |
| first level above it | 0.5590170 | 0.5590170 | $\sqrt{10/32} = 0.5590170$ |
| root-mean-square ring sum (turns) | 0.06060281 | 0.06060281 | 0.06060281 |
| mean square of $\ell$ | 1.7242285 | 1.7242285 | |
| change when every contact number is offset by one half | $1.1\times10^{-14}$ | $1.7\times10^{-14}$ | |

With $g^2=\pi/\alpha$ (the reading ruled out earlier): weight on zero push 0.999999999998;
first two levels 380.52171 and 380.52192 above the lowest, about $5\hbar^2/\rho = 380.52181$.

### 2.2 One unit on the ring

The spacing between the two lowest levels of the unit's motion, for the first-order model
and for the exact problem with no pairs and with up to two pairs.

| $U$ | $J/U$ | first order | exact, no pairs | exact, two pairs | largest difference of four spacings, no pairs, over $J$ | (exact $-$ first order)$/(J^2/U)$ | as a fraction | change one to two pairs over none to one |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.01 | 0.008506 | 0.008506 | 0.008528 | $8\times10^{-6}$ | 0.224 | 0.26% | 0.0007 |
| 1 | 0.05 | 0.013750 | 0.013748 | 0.014471 | $8\times10^{-5}$ | 0.289 | 5.2% | 0.020 |
| 1 | 0.1 | 0.021333 | 0.021326 | 0.024738 | $1.4\times10^{-4}$ | 0.340 | 16.0% | 0.081 |
| 1 | 1/6 | 0.032709 | 0.032686 | 0.044305 | $2.4\times10^{-4}$ | 0.417 | 35.5% | 0.210 |
| 0.25 | 0.01 | 0.007436 | 0.007436 | 0.007442 | $3\times10^{-6}$ | 0.248 | 0.08% | 0.0006 |
| 0.25 | 0.05 | 0.008843 | 0.008843 | 0.008980 | $7\times10^{-6}$ | 0.219 | 1.5% | 0.018 |
| 0.25 | 0.1 | 0.010369 | 0.010369 | 0.010988 | $4\times10^{-5}$ | 0.247 | 6.0% | 0.076 |
| 0.25 | 1/6 | 0.012548 | 0.012547 | 0.014836 | $7\times10^{-5}$ | 0.329 | 18.2% | 0.210 |

Sizes: 210, 9,660 and 157,710 states for none, one and two pairs. At $J/U = 1/6$ the last
column shows that two pairs are not enough: the figures in that row are not converged in the
number of pairs, and the true departure from first order is larger than shown.

The sign is the same everywhere: the exact spacing is wider than first order. My reading of the second-order
term: a unit has a second way to move two steps, by a pair made ahead of it whose opposite
member it cancels, and that adds to its hop.

### 2.3 Does a lone ring hold step?

Field at rest; the answer depends on $J/U$ alone. $R$ is the locked fraction (1 for ten
angles rigidly in step, 0 for angles fully spread). The slip ratio is the splitting of the
two lowest levels at half a unit of threaded flux over the energy that flux costs.

| $J/U$ | $R$, counts cut at 1 | $R$, cut at 2 | slip ratio, cut at 1 | slip ratio, cut at 2 | opposite spheres, $\langle\cos(\theta_0-\theta_5)\rangle$ (cut at 2) | neighbours (cut at 2) | mean square count per sphere (cut at 2) |
|---|---|---|---|---|---|---|---|
| 1/6 | $2.8\times10^{-5}$ | $3.1\times10^{-5}$ | $3\times10^{5}$ | $3\times10^{5}$ | 0.002 | 0.166 | 0.028 |
| 1/2 | 0.056 | 0.099 | 28 | 12.6 | 0.223 | 0.477 | 0.232 |
| 1 | 0.336 | 0.532 | 1.27 | 0.40 | 0.524 | 0.667 | 0.492 |
| 2 | 0.515 | 0.720 | 0.153 | 0.030 | 0.627 | 0.742 | 0.697 |

Sizes: 8,953 and 856,945 states. The last three columns are extra.

The cut is not converged at $J/U$ of 1 and 2: going from counts of at most 1 to at most 2
moved $R$ up by 40 to 60 per cent and the slip ratio down by three to five times. A larger cut was not
frozen and was not run. Both moved in the direction of more locking and sharper windings, so
the figures at $J/U\ge1$ are best read as a floor for $R$ and a ceiling for the slip ratio.
At $J/U = 1/6$ the two cuts agree to a tenth.

### 2.4 The star of four

On the state with one unit on $j$ and one on $l$, the hops "$j$ to $i$, $i$ to $k$, $l$ to
$i$" and the same three in the reverse order give the same state: norm of the difference 0,
norm of the sum 2. The sign is $+1$. Each hop matrix commutes with "count less pushes" at all
four spheres (largest commutator 0). Two units on four spheres with none below zero: ten
states, six at energy $U$ and four at $2U$.

Extra, and a correction to §6 of the frozen note: I wrote there that all the hop matrices
commute. For the matrices as cut off (counts from $-1$ to 3) two hops that touch the same
sphere fail to commute at the two ends of the cut and nowhere else. Without a cut they
commute. The test itself does not reach the cut.

### 2.5 One cell

Counted from the net's coordinates: 14 spheres (two with three contacts inside the cell,
twelve with two), 15 contacts, 3 rings; each pair of rings shares five contacts in opposite
senses.

Empty cell, two ring freedoms: lowest energy 0.684653202 ($|j|\le10$), 0.684653197
($|j|\le14$); formula $\sqrt{15/32} = 0.684653197$. The first level above is twofold, at
0.684653 (extra).

One unit hopping on the fourteen spheres, levels in units of $t$:

| | levels |
|---|---|
| with the pole | $-2.101003$ (two), $-1.618034$, $-1.259280$ (two), $-0.618034$, $0$ (two), $0.618034$, $1.259280$ (two), $1.618034$, $2.101003$ (two) |
| no pole | $-2.198691$, $-1.912229$, $-1.618034$ (two), $-0.713538$, $-0.618034$ (two), $0.618034$ (two), $0.713538$, $1.618034$ (two), $1.912229$, $2.198691$ |

Which of the three rings carries the pole's whole turn makes no difference (largest change
$1\times10^{-15}$).

Extra: within the twofold lowest level the two spheres on the threefold line are exactly
orthogonal (overlap $10^{-16}$). The state centred on one of them has 29.0 per cent of its
weight on that sphere, 42.7 on its three neighbours, then 19.3, 7.3 and 1.7 per cent at two,
three and four steps, and none on the other.

With the pole's field quantum (two vibrations of $\hbar\omega = 0.684653$; the hop's phase
jitters by a root-mean-square of 0.040 rad at most):

| $t$ | splitting of the lowest pair over $t$ | spacing to the third level over $t$ | against the static 0.482969 | lowest level against static |
|---|---|---|---|---|
| 0.005 | below $2\times10^{-12}$ | 0.482580 | $-0.080$% | raised by 0.079% |
| 0.025 | below $3\times10^{-13}$ | 0.482550 | $-0.087$% | raised by 0.077% |
| 1/12 | below $3\times10^{-13}$ | 0.482458 | $-0.106$% | raised by 0.074% |

The same to nine digits at 8, 12 and 16 levels of each vibration.

## 3. What it means

**For the earlier steps.** Three things were being trusted: that the field can be held fixed
while a unit moves; that the hop is $JF/2$; and that the twofold level is a property of the
unit and the pole and not of the size of the block. All three hold. The first holds because
the jitter of the contact angles is small (the medium's impedance is small against
$\hbar/e^2$). The second holds only well below the edge: near the edge the unit moves more
easily than $JF/2$ says, by tens of per cent, so any number of the one-angle step that uses
$t=JF/2$ near the edge carries that uncertainty. The third holds on
the smallest cluster that can carry a pole.

**For Grant's question.** A ring of ten spheres, alone, does not lock at the coupling where
the bulk's edge lies; it is locked to 3 parts in 100,000 there. It needs $J/U$ of about 1
to be half in step and about 2 to be mostly in step with windings that hold. In the medium
as it stands $J$ and $U$ are the same everywhere, so by the time a single ring would lock,
the bulk is far inside its locked state, where light is not free. A ring locked in an
unlocked bulk therefore needs $J/U$ raised on that ring by a factor of six to twelve over
its surroundings. Nothing on the branch does that and I name no mechanism for it.

If such a ring existed, the electrical review's figures apply: windings of one or two, a
current that does not decay, a magnetic moment $10^{15}$ too small at the grain bound, and
about $J/(10\kappa)$ of a unit of flux.

**For the count.** Y1 and Y2 are the earlier statement made explicit: two units exchange
with a plus sign and can share a sphere. This is the fourth of the failed tests of the spin
step (exclusion) and the first option of the choice now with Grant.

## 4. Expectations against outcomes

Written before computing (§6 of the frozen note), and how each came out:

- R1, R2, R3: as expected.
- R4: as expected (differences of $10^{-4}J$ or less: at most $2.4\times10^{-4}J$).
- R5: as expected (0.22 to 0.29 times $J^2/U$, inside the range 0.1 to 1). The first-order
  spacing is off by 6 to 16 per cent at $J/U=0.1$ and 18 to 35 per cent at $1/6$, as
  expected ("several per cent to tens of per cent").
- R6: as expected ($3\times10^{-5}$, inside $10^{-6}$ to $10^{-3}$).
- R7: holds, with $R = 0.72$ at $J/U=2$, inside the expected 0.7 to 0.8.
- R8: **not as expected.** I expected a slip ratio of a few tenths at $J/U=2$ and sharp
  windings only at $J/U$ of ten or more. The ratio is 0.030. The estimate I used (slips
  falling as $\exp(-\sqrt{8J/U})$ with a prefactor of order one, summed over ten contacts)
  overstated the slips by about ten times.
- Y1, Y2: as expected, with the correction of §2.4 on the cut.
- M1, M2, M3: as expected, including the picture of two states on the two spheres of the
  threefold line and a lowering of about a part in a thousand.

## 5. Departures and limits

- **A miswritten figure in the frozen note.** R1 printed its formula value to seven digits
  with a tolerance of nine. The exact value agrees with the formula to $10^{-14}$ and with
  the printed figure to $2.8\times10^{-9}$. The frozen note is left as committed.
- **The cut on the counts is not converged at $J/U\ge1$** in the locking part (§2.3), and
  two pairs are not enough at $J/U=1/6$ in the hopping part (§2.2). Both were the frozen
  cuts. The tests that depend on them were decided as written.
- **The locking part holds the field at rest** and leaves out the contacts' own capacitor
  energy, as frozen. The hopping part and the cell show what the field's jitter does
  elsewhere: a part in a thousand.
- **The ring's well.** One unit on a lone ring sits in a well tied to the place where its
  line of push leaves. That is an effect of cutting the ring out of the medium.
- **The pole in a lone cell** is held by expanding about its field. In a lone cell it is
  only a local minimum; no lifetime was computed.
- **A lone ring is not the medium.** Its ring sum jitters by 0.0606 of a turn against 0.0457
  in the full medium, and its $F$ is 0.999275 against 0.9985.
- Extras are marked where they occur: the last three columns of §2.3, the first level of the
  empty cell, the weights of §2.5, and the remark on commuting matrices in §2.4.

## 6. What follows

Nothing here changes what has to be true for the electron (the spin result's list, and the
definitions page's solution space). Two things are added to what is known of this medium:

1. Near the edge, first-order numbers for the moving unit are off by tens of per cent.
2. A ring of ten that is in step holds its windings from about $J/U=2$, not ten.

The second way Grant agreed to comes next: published results for media of this kind. The
questions already set aside for it are the order of the locking transition (whether the two
states can sit side by side), the lump held by its own charge, and the exponent that ties a
long length to closeness to the edge.

## 7. Checks

- Every frozen line of §1 is copied from the frozen note by a script, not retyped.
- The one-unit matrices were checked symmetric; the smallest (210 states) was solved in full
  and the larger ones for their lowest eight levels.
- The locking figures at the two cuts, and the cell's figures at three cuts, are in the
  tables.
- Scripts and outputs are kept with the project's files (four scripts and three output
  files for this step); they are not part of the repository.
