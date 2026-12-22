# Exact levels of three small clusters of the one-number-per-contact medium, with the locking of a lone ring — PREREG

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Eigenvalues of fixed matrices for clusters
of four, ten and fourteen spheres, and arithmetic. No engine code, nothing stepped in time, no
relaxation by repeated steps, no KB or manuscript edit, no claim minted, no matrix row, no
status changed.

**What this is.** The frozen part of the first of two ways of extending the work on paper
that Grant agreed to, with one question of his added. It is committed before anything is
computed. The result goes in a separate note in a later commit.

**Grant's words.** *Grant* (2026-12-22, 15:52Z): "Yes I agree, 1 and 2 first". The first of
the ways put to him read: "An exact quantum calculation of one small cluster, such as a single
ring of ten. This is small matrix work and would check the hopping and spin numbers." At
16:11Z he asked what happens when the spheres of a ring lock, and at 16:13Z typed: "Let's do
what we can on paper, but give it an EE review first." The review is
`research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md`; its §7 item 1
is the locking part here.

**What this is not.** Nothing is added to the medium and no assumption is changed. The sign
that would give exclusion (the first option of the choice now with Grant) is not tried. The
electron's mass, width and spin are not attempted.

**Labels.** *Grant*, *Mine*, *Measured*, *Standard*, *Corpus*: as in the other notes on this
branch.

**The four tags** (proposed on the definitions page; not yet ruled on). Kind: levels of the
medium under the quantum rule, which is put in. Where and how large: clusters one to three
grains across, cut out of the medium, so the surround is absent. How fast: static levels, at
energies up to the grain's own scale. How strong: whole units, full strength.

---

## 1. Claim

On small clusters, where the levels can be found exactly, the numbers of the earlier steps
stand:

1. the rest state of the medium's rings is the one the earlier formula gives, and a ring does
   not slip;
2. a unit of the count on a sphere hops with the amplitude $t = JF/2$, where $F$ is the
   overlap of the surround's rest states before and after the hop, and the corrections are
   of second order in $J/U$;
3. two units can be exchanged with no change of sign and can share a sphere (the count does
   not obey exclusion);
4. one unit moving in the field of one cell unit has a twofold lowest level, on a single
   cell, and that level stays twofold when the cell unit's field is itself made quantum.

And, for Grant's question:

5. a lone ring of ten does not hold its spheres' angles in step at the coupling where the
   bulk's mean-field edge lies; it does at large coupling; and on the range that can be
   worked exactly a winding of the ring is not a sharp level.

## 2. Model (frozen)

The medium as it stands after the one-angle step. No change.

- **M2.** No sphere has a preferred zero.
- **P.** Every ten-ring costs $\tfrac{\kappa}{2}(\text{ring sum}-2\pi m)^2$, least over the
  whole number $m$: a parabola in the ring sum repeated every whole turn.
- **Q.** The standard quantum rule on each contact angle, with $\hbar$ put in. The push on a
  contact is $\hbar$ times a whole number, its *contact number*. $g^2=\hbar/\sqrt{\kappa\rho}
  = 4\pi\alpha$ with $\alpha = 7.2973525693\times10^{-3}$.
- **A.** One angle on each sphere, inertia $I$, $U=\hbar^2/I$, and a cost $J(1-\cos b)$ on
  each contact, $b$ being the difference of the two sphere angles less the contact angle.

Units: $d=\hbar=c=1$; energies in $\hbar c/d$. Then $\kappa = 1/(\sqrt{32}\,g^2) = 1.927746$,
$\hbar^2/\rho = g^2/\sqrt{32} = 0.016210642$, and $\kappa\,\hbar^2/\rho = 1/32$ exactly.

**The energy used on every cluster.** States are labelled by the contact numbers $e_c$. The
count on sphere $i$ is $n_i$, the sum of the contact numbers leaving it (plus any fixed
number on a cut contact).

$$H = \frac{\hbar^2}{2\rho}\sum_c e_c^2 + \frac{U}{2}\sum_i n_i^2 + \sum_{\text{rings}} V(\Phi_r) - \frac{J}{2}\sum_c\left(E_c^+ + E_c^-\right)$$

$E_c^\pm$ raises or lowers $e_c$ by one (a unit hops across contact $c$ and its line of push
follows). $V$ is the repeated parabola; acting on the contact numbers it shifts every contact
of the ring by $k$ with amplitude $v_k = \kappa(-1)^k/k^2$ for $k\neq0$, and $v_0 =
\kappa\pi^2/6$. This is the standard form of the same energy with each sphere's angle taken as
the zero for its contacts.

**Three clusters, and why three.** Grant's example was a single ring of ten. Three are taken:

- **A ring of ten** (ten spheres, ten contacts, one ring; the third contact of each sphere is
  cut). It tests parts 1, 2 and 5 of the claim. Worked out while designing, by hand: a closed
  cluster cannot hold a net unit, because the unit's line of push has nowhere to go. So for
  one unit, one cut contact (on sphere 0) carries a fixed number 1: the place where the line
  leaves. On a ring the line then costs $\tfrac{\hbar^2}{2\rho}\,s(10-s)/10$ when the unit is
  $s$ steps from that sphere. In the full medium the line spreads in three dimensions and the
  cost is the Coulomb energy; on a ring it is a well tied to the exit. This is an effect of
  the cut and is stated as such.
- **A star of four spheres** (one sphere and its three neighbours, three contacts). Part 3.
- **One cell** (fourteen spheres, fifteen contacts, three rings; two spheres lie on the
  cell's threefold line and three chains of five contacts join them). Part 4.

## 3. Method (frozen)

Everything is the eigenvalues of fixed matrices.

**Ring of ten, empty.** All contact numbers equal one whole number $\ell$:
$H = (5\hbar^2/\rho)(\ell+\theta)^2 + V$, with $\theta = 0$, and $\theta=\tfrac12$ for test R2.
$|\ell|\le 12$ and $\le 16$. Formula values: lowest energy $\tfrac12\sqrt{10/32} = 0.2795085$;
root-mean-square ring sum $0.380779$ rad $= 0.060603$ turn. For R3, $g^2 = \pi/\alpha$:
$5\hbar^2/\rho = 380.522$.

**Ring of ten, one unit.** States: the counts $n_i$ (sum 1) and $\ell$ (the number on contact
9), $|\ell|\le10$. Cut $P$: at most $P$ pairs beyond the one unit, that is $\sum|n_i| \le
1+2P$, for $P = 0, 1, 2$. $U = 1$ and $0.25$; $J/U = 0.01$, $0.05$, $0.1$, $1/6$.
The first-order model it is held against is a ten-by-ten matrix on the unit's position $s$:
diagonal $\tfrac{\hbar^2}{2\rho}s(10-s)/10$, and $-JF/2$ between neighbours all round, with
$F = \exp(-1/(800\,\sigma^2)) = 0.999275$, $\sigma^2 = 1.724228$ being the mean square of
$\ell$ in the empty ring's rest state. Compared: the four spacings between the lowest five
levels.

**Ring of ten, locking.** No net unit; the ring sum held fixed at an applied value $A$ (the
field at rest), and the contacts' own capacitor energy left out. This is the limit of $U$
large against $0.0081\,\hbar c/d$; what is left depends on $J/U$ alone:
$H = \tfrac{U}{2}\sum n_i^2 - J\sum\cos(\text{neighbouring angles' difference} - A/10)$.
States: $n_i$ with sum zero and $|n_i|\le 2$ (857 thousand states), and $|n_i|\le1$ as a check
of the cut. $J/U = 1/6$, $1/2$, $1$, $2$. Computed at $A=0$ and at $A=\pi$ (half a unit of
flux threaded): the two lowest levels. Read off:

- the *locked fraction* $R = [E_0(\pi)-E_0(0)]\,/\,[10J(1-\cos 18°)]$, which is 1 for ten
  angles rigidly in step and 0 for angles fully spread ($10(1-\cos18°) = 0.489435$);
- the *slip ratio* $[E_1(\pi)-E_0(\pi)]\,/\,[E_0(\pi)-E_0(0)]$: small if a winding is a sharp
  level, of order one if it is not;
- the correlation of the angles of opposite spheres, $\langle\cos(\theta_0-\theta_5)\rangle$
  at $A=0$ (reported).

**Star of four.** The middle sphere $i$ and neighbours $j$, $k$, $l$. Each sphere's count
runs over $-1,\dots,3$ and each contact number over $-2,\dots,2$. The hop from $j$ to $i$ is
the matrix $t_{ij}$ that raises $n_i$, lowers $n_j$ and shifts the contact number between
them by one. The test is the hopping identity of Levin and Wen: with $t_{il}t_{ki}t_{ij} =
e^{i\vartheta}\,t_{ij}t_{ki}t_{il}$ on a state with one unit on $j$ and one on $l$,
$e^{i\vartheta}=+1$ is the kind that can share a state and $-1$ is the kind that obeys
exclusion.

**One cell.** Geometry from the net's coordinates, checked by counting (14 spheres, 15
contacts, 3 rings, each pair of rings sharing five contacts in opposite senses).

- *Empty.* The cell has two ring freedoms. Exact levels on whole numbers $(j_1,j_2)$,
  $|j|\le 10$ and $\le 14$: kinetic $\tfrac{5\hbar^2}{2\rho}[j_1^2+j_2^2+(j_1-j_2)^2]$; the
  three rings shift $(j_1,j_2)$ by $(k,0)$, $(0,k)$ and $(-k,-k)$ with amplitude $v_k$.
  Formula value of the lowest energy: $\sqrt{15/32} = 0.684653$ (two vibrations of
  $\hbar\omega = \sqrt{15/32}$).
- *Pole, static.* One cell unit in the cell: a third of a turn of phase round each of its
  three rings (the least-energy field). One unit hopping with amplitude $t$ on the fourteen
  spheres: a fourteen-by-fourteen matrix.
- *Pole, with its field quantum.* The cell's two ring freedoms as two vibrations about the
  pole's field, each cut at $N = 8$, $12$, $16$ levels; the hop across contact $c$ carries the
  static phase and the factor $\exp(i\,a_c)$, where $a_c$ is the part of the contact angle
  that the two ring freedoms move (one fifteenth of the difference of the two ring sums that
  share the contact). $t = 0.005$, $0.025$, $1/12$. Left out: the unit's own line of push,
  which cannot leave a lone cell evenly, and pairs.

## 4. Pass tests (frozen)

Each is decided as written. A test that fails is reported as failed.

**Ring of ten.**

- R1: "R1 rest state: the exact lowest energy of the empty ring is 0.2795085 to within 1e-9, and the root-mean-square ring sum is 0.060603 of a turn to within 1e-6 of a turn, at both cuts of the whole number"
- R2: "R2 no slip: offsetting every contact number by one half changes the empty ring's lowest energy by less than 1e-9"
- R3: "R3 the excluded reading on one ring: with g squared equal to pi over alpha the empty ring's lowest state has at least 0.999 of its weight on zero push, and the first level above lies 380.522 higher to within 0.1 per cent"
- R4: "R4 hop with the field quantum, no pairs: at each of the eight pairs of U and J, the four spacings between the lowest five levels of the exact one-unit problem at P = 0 agree with those of the ten-by-ten first-order model to within one thousandth of J"
- R5: "R5 hop with pairs: at J/U = 0.01 and 0.05, for both U, the spacing between the two lowest levels at P = 2 differs from the first-order model's by no more than 2 J squared over U, and the change in that spacing from P = 1 to P = 2 is less than a fifth of the change from P = 0 to P = 1"
- R6: "R6 not in step at the bulk's edge: at J/U = 1/6 the locked fraction R is below 0.01, at both cuts"
- R7: "R7 in step at large coupling: R rises along the grid of J/U and is above one half at J/U = 2 (cut of 2)"
- R8: "R8 a winding is not a sharp level on the grid: the slip ratio at J/U = 2 is above 0.1 (cut of 2)"

**Star of four.**

- Y1: "Y1 exchange sign: on the state with one unit on j and one on l, the two orders of the three hops give the same non-zero state, the norm of their difference being below 1e-12 of the norm of either; the sign is plus 1"
- Y2: "Y2 sharing: with two units on the four spheres and no sphere below zero there are ten states, not six, and the four with both units on one sphere lie U above the six with the units apart, before hopping"

**One cell.**

- M1: "M1 rest state of a lone cell: the exact lowest energy of the empty cell's two ring freedoms is 0.684653 to within 1e-6, at both cuts"
- M2: "M2 twofold on one cell: with the pole's static field the two lowest levels of the fourteen-by-fourteen matrix are equal to within 1e-10 of t and the third lies at least 1e-3 t above; with no pole the lowest level is single, the second lying at least 1e-3 t above"
- M3: "M3 twofold with the pole's field quantum: at each t and each cut the two lowest levels are equal to within 1e-8 of t, and the spacing from them to the third level is within 1 per cent of the static spacing of M2"

**Verdicts.**

- Numbers: "THE EARLIER NUMBERS STAND ON SMALL CLUSTERS if R1 to R5, Y1, Y2 and M1 to M3 all hold; otherwise NOT ALL STAND, with each failed test and what it changes"
- Locking: "A LONE RING OF TEN DOES NOT LOCK AT THE BULK'S EDGE if R6 holds; IT HOLDS STEP AT LARGE COUPLING if R7 holds; ITS WINDINGS ARE NOT SHARP LEVELS ON THE GRID if R8 holds"

## 5. What the result is held against

- The whole-turns step: ring sums jitter by 0.0457 of a turn in the full medium (0.0606 for a
  lone ring by the same formula; a lone ring is not the medium); at $g^2=\pi/\alpha$ there is
  no free light.
- The one-angle step: $t=JF/2$ with $F=0.9985$ in the full medium ($0.999275$ on a lone
  ring); the edge near $J=U/6$ by mean field.
- The spin step: twofold lowest level of a unit near a pole on blocks of 99 to 757 cells; the
  count taken to be of the kind that can share a state.
- The electrical review, §4.3 and §4.4: the classical winding energies, and the statement
  that a lone ring holds step less easily than the bulk.

## 6. What is expected, written before computing (mine)

- R1 and R2 hold. The slip is suppressed by $\exp(-\pi^2/(g^2\sqrt{10})) = e^{-34}$, so the
  change in R2 is of order $10^{-14}$, at the edge of the arithmetic. R3 holds.
- R4 holds, with differences of about $10^{-4}J$ or less.
- R5 holds, with a difference of between 0.1 and 1 times $J^2/U$. At $J/U=0.1$ and $1/6$
  (reported, no test) the first-order spacing is off by several per cent to tens of per cent:
  the first-order hop is not a good number near the edge.
- R6 holds by a wide margin ($R$ between $10^{-6}$ and $10^{-3}$). R7 holds, with $R$ near
  0.7 to 0.8 at $J/U=2$. R8 holds, with a slip ratio of a few tenths. By the standard formula
  (from memory) slips fall as $\exp(-\sqrt{8J/U})$, so a winding becomes a sharp level only at
  $J/U$ of about ten or more, which is beyond what can be worked exactly here.
- Y1 and Y2 hold. All the hop matrices commute, so the sign is $+1$ for any order.
- M1 holds. M2 holds: the two states sit one about each of the two spheres on the threefold
  line, and they do not mix because the three chains between them carry phases that cancel
  ($1+\omega+\omega^2=0$). M3 holds, with the spacing lowered by about a part in a thousand.
- Verdicts: the earlier numbers stand; a lone ring does not lock at the bulk's edge, holds
  step at large coupling, and its windings are not sharp on the grid.

If any of these comes out the other way the result will say so, and what it changes.

## 7. What this does not attempt

- The sign that gives exclusion. Y1 is computed on the medium as it stands.
- The lifetime of a pole in a lone cell. Worked out while designing, by hand: in a lone cell
  the pole is only a local minimum (barrier $\pi^2\kappa/12 = 1.586$ against a rest energy of
  vibration of 0.685), whereas in the full medium the count is kept. M3 therefore holds the
  pole by expanding about its field. No number for the lifetime is computed.
- The flux carried by a winding with the field free (the electrical review gives the
  classical value, about $J/(10\kappa+J)$ of a unit).
- A ring locked inside an unlocked bulk. With one $J$ and one $U$ everywhere there is no such
  state to compute; R6 and R7 say how a ring alone behaves.
- The sign of minus one found at the zone corner P in the spin step: it needs a cluster with
  no edge, and the smallest such clusters have no ring sums.
- Anything stepped in time, larger clusters, and the engine.

## 8. Sources

- M. Levin and X.-G. Wen, "Fermions, strings, and gauge fields in lattice spin models",
  Phys. Rev. B 67, 245316 (2003), arXiv:cond-mat/0302460, equations 2 to 4 (the hopping
  identity), retrieved 2026-12-22 through a summarising tool.
- From memory, not retrieved today: the fall of phase slips as $\exp(-\sqrt{8E_J/E_C})$ for a
  junction; the critical coupling of a chain of junctions (Bradley and Doniach 1984).
