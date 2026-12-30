# Own verdict, written from QUESTION.md alone (before the test note, scripts, results)  — 26 Dec, 09:2x UTC

Units: 1 hop = hbar^2/2I = 452 J (one whole unit costs 2 hops = 903 J). c = that price, K = hold.

## Main question
YES, half a unit is left, for each end, and with the ring current that hands the pairs on it cannot come out otherwise.
What puts it there is counting: two halves on every lit wall + "a voxel holds whole units only" = one more half where the
number of lit walls is odd. That is parity arithmetic put in by hand. It is not made by the ring current.
Change of names: call "dark" 0 and "lit with the tied pair" 1. X is then the plain switch of a bare line, X^2=1 on these two
states; the end's own half is never touched by X. Ring, step and pair are word for word those of a bare odd/even line whose
ends carry a half of their own. All levels are the same. So with rings only, "the half is free and exact" could not have failed.
What could have failed: (1) that the switches fit together with the minus inside a voxel (they do, see a); (2) the voxel's cost,
which does see the tied pairs (b,c); (3) a ring current of another kind (d,e); (4) the size of K against 1.5 c (c).

## (a) What commutes with what (own/a_algebra.py: Kelvin 54, foams of 32 and 40 voxels)
- Halves of one voxel anticommute. X_w holds one half on each side -> X on walls that share a voxel ANTICOMMUTE; others commute.
- Then (XaXbXc)^dagger = -XaXbXc: the bare product is not a permitted energy. One needs W = i XaXbXc and an order of the three
  walls (number the voxels). With that all W commute, W^2=1, and all can be +1 at once (every closed set of seams gives +1:
  326, 212, 265 independent sets, none -1). So the vacuum is free of quarrel. A text that writes "-K XXX" leaves this out.
- [W, step]=[W, pair]=0. Hence no leash as long as only rings, steps, pairs act.
- Step d_j^+ d_i X with a REAL plain number: the trip round a seam gives +-i, a quarter turn of phase in every seam, that is not
  time-reversal fair. The step needs the factor i (with order) too; then the trip gives +1 or -1.
- Trade of two ends by three steps at one voxel: X03X02X01 = -X01X02X03 -> minus: ends are fermions with half a unit.
- [L_v^2, X_w] is not 0. The cost breaks the tie to second order.
- With halves in their turned frames there is no common rotation: round a seam the three half-turns make a half-turn about an axis
  across the seam. So no rotation symmetry is left as soon as c is on; only time reversal.

## (b) Exactness with the voxel's cost
- Time reversal Theta (all halves flipped, tied pair -> itself with factor i): keeps cost, W, and steps with trip +-1. On all halves
  belonging to one end Theta^2=-1 -> every level twofold, on any foam, for a standing AND a moving end, PROVIDED the other end's half is
  out of reach. Numbers (own/b_tetra.py, uneven four-voxel piece, all 4 states of every lit wall): standing: equal to 1e-9 at K=0.5,1,2;
  moving, trip +1 or -1: equal; moving with trip +-i: SPLIT (0.0032 hop at K=1,t=.43). So the kind of phase matters.
- Two ends in one box: number of halves is even, Theta^2=+1, NO exact statement. Side by side the four levels lie spread over
  0.45 hop (K=1), 0.49 c^2/K at large K (own formula: 2c^2/(K n_w), times 1/2 lit; favours the half-turned pair). It fades by a
  factor ~c/(K n_w) for each wall between them: alike only in the limit of large distance.
- Kinds: step stays plain to second order (only its size shrinks); a turn of the half shows up in third order (trip round a seam:
  8 deg (c/K)^3 on the uneven piece; zero where the wall's middle is a center of symmetry, i.e. on Kelvin). Pair stays half-turned
  (other forms < 1e-3 at K=1, fall faster than third order). So table and g=2 keep their form to second order, but not exactly.
- Light point: the end's own half costs 0.75 c = 339 J = 1.75 steps to first order, less (3/8)c^2/K sum_walls 1/n_w = 1.06 c^2/K
  (Kelvin). "14 steps" must be the number AFTER this. From place to place: spread +-0.14 c^2/K on foams without order (12 percent
  of the second order), none to first order. It is a random mass, harmless in the mean only after retuning.

## (c) 14 walls (own/c_cluster14.py, one voxel, 14 walls, all states, seams spread evenly over the pairs of walls)
 K/hop:                0.39   0.5   1     2     3     5     8
 lit walls untied %    5.5    4.3   1.9   0.70  0.37  0.15  0.07
 ring value            .876   .914  .969  .989  .995  .998  .999
 cost end (hop)        .20    .23   .33   .45   .52   .59   .64   (bare 0.75)
Firm even at K = 1 hop. The cost of 1.5 hops a lit wall is right to first order (2 halves x 3/4): 3.5 lit walls x 1.5 = 5.25 hops a voxel.
It works as a pull on the lines. Estimate by comparing both series: rings win while K > about 0.39 hop (1.5c/3.9), i.e. ~170 J.
Kelvin has 12 seams for 7 walls. So the half needs K well above ~0.4 hop; above it the pull only lowers the ring value.

## (d) Blind ring current
K>>J: lines and units come apart, H=(J/2) sum over all walls of L.T L. Own small piece (4 units, 6 walls): levels with two ends and
with none agree to 2e-3 J at K=10 J, no extra near-equal states at an end: the half is LOST. Right for K>>J; for K<<J not so clear.
The units then order: NOT a plain ferromagnet. T turns the contact to -(L.L - 2(L.n)(L.n)): Kelvin: uniform -2.333, best wave
-3.667 (k=(0,1/2,1/2) 2pi/a, arrows along k, layers up/down), reached by relaxation. On foams without order the arrows freeze in a
pattern without order (mean arrow 0.01..0.16, many almost equal lowest states): a frozen magnet of the spin-glass kind. The vacuum
would have standing local moments and preferred directions, broken time reversal, and 903 J a voxel to pay. (Quantum order inferred.)

## (e) In between
"Whole units only" lets a seam switch three paired or three bare lines, never a mix (a mix leaves single halves). So paired lines and
bare lines are each closed for themselves: two separate kinds of line with two separate ends (with half / without half).
K_p > K_b: paired lines free, ends with a half free, bare ends on a leash. K_b > K_p: the reverse. By the exchange of names the
border is at K_p = K_b, and it is a jump. A small bare share (loops of second order, ~0.4 percent of the walls even at K_b=K_p) does no
harm: the half is all or nothing, not diluted. If the rule for a voxel is dropped, halves run free by themselves.

## (f) Two ends on one voxel
Halves cancel: saved 2 x (cost of an end's half) = 1.5 hops = 677 J bare, 0.66 hop (300 J) at K=1, 1.18 hop (530 J) at K=5; alike units
lie 0.9..1.9 hops above. Same number for two electrons and electron+positron. Threshold for binding on the 14-step table: 27 to 30
steps (5.2 to 5.8 kJ); saving 1.5 to 3.5 steps. No bound pair from this, factor 8 or more in hand. It does shift the light point by
~saving x 0.03 virtual ends = ~0.1 step: retune. If ends exclude each other on a voxel altogether, the number never enters.
