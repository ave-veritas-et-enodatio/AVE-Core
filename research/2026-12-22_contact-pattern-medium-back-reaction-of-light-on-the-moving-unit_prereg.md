# The back reaction of the medium's light on the moving unit: weight, inertia and width — PREREG

**Date:** 2026-12-22 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** paper derivation, hypothesis level. Eigenvalues and sums for fixed matrices
on blocks of the net, and arithmetic. No engine code, nothing stepped in time, no relaxation
by repeated steps, no KB or manuscript edit, no claim minted, no matrix row, no status
changed.

**What this is.** The frozen part of a test that follows two questions of Grant's. The
claim, the model, the method and the pass tests are committed before anything is computed.
The result goes in a separate note in a later commit.

**Grant's words.** *Grant* (2026-12-22, 17:01Z): "Both magnetic moment and mass, could those
be back reactions" and "A carrier wave".

**Labels and tags.** *Grant*, *Mine*, *Standard*: as in the other notes on this branch.
Kind: a total (the unit's rest energy and inertia) and a density (where the added energy
sits). Where: one unit in an otherwise empty medium. How fast: at rest and slowly moving.
How strong: small signal for the light (second order in the charge), full strength for the
unit.

---

## 1. Claim (frozen)

On the medium of this branch, with no assumption changed, the back reaction of the medium's
own two light waves on one moving unit:

1. adds rest energy of the order of the fine-structure constant in the grain's units, and
   changes the inertia by a fraction of that order, and no more;
2. leaves the unit's inertia unrelated to its rest energy;
3. sits within a few grains of the unit, with no wide part.

If all three hold, the light's back reaction supplies neither the electron's weight nor a
second length, and a carrier-and-envelope reading has no slow envelope to offer on this
medium as it stands. If any fails, that is a finding and is reported as such.

## 2. Model (unchanged)

M2, P, Q and A as in the sphere-angle note. In units of $\hbar c/d$: $\kappa = 1.927746$,
$\hbar^2/\rho = 0.016210642$, $g^2 = 4\pi\alpha$.

- **The unit** is one whole number on one sphere. It hops along a contact with amplitude
  $t$ and picks up the contact's angle as a phase: $-t\,(e^{ia_c}\,T_c + \text{h.c.})$, with
  $T_c$ the move along contact $c$. With no light its lowest energy is $-3t$ at rest and its
  inertia is $m_0c^2 = 1/t$ in these units.
- **The light** is the two waves of the contact angles, taken to second order in the ring
  sums (the parabola of P). A contact's angle is a sum over these waves with zero-point
  amplitude $\sqrt{(\hbar^2/\rho)/2\hbar\omega}$.
- **The still part of the unit's field** (the part that follows the unit at once) gives a
  fixed energy, the same on every sphere. It adds to the rest energy and not to the inertia.
- **The waves' part** enters twice at second order in the charge: once through the square
  of a contact's angle, which narrows the hop, and once through one wave sent out and taken
  back, which lowers the energy.

## 3. Method (frozen)

Blocks of the net with $L^3$ body-centred repeats, $L$ = 6, 8 and 10 (864, 2,048 and 4,000
spheres), closed on themselves. For each block:

1. the light's waves from the eigenvalues of the ring-sum matrix (waves of zero frequency
   left out);
2. the still field's energy from the inverse of the sphere-to-contact matrix, with the
   block's mean taken out, extrapolated in $1/L$;
3. the second-order energy of the unit in its lowest band at rest and at the block's three
   smallest wave vectors, summing over every wave and every state of the unit in between;
4. the change of inertia from the ratio $r$ of the added energy's rise with wave vector to
   the bare band's rise: $\delta m/m_0 = -r/(1+r)$;
5. the share of the added inertia that comes from waves longer than 10 $d$ ($L$ = 10 only).

Hops: $t$ = 0.005, 0.025 and 1/12. The largest is the hop at the bulk's edge for $U = 1$.
For the comparison of inertia with rest energy, $U$ = 1 and 0.25 with $J = 2t$ kept at or
below $U/6$.

## 4. Pass tests (frozen)

Checks of the method:

- V1: "V1 jitter: the root-mean-square ring sum from the block's waves is 0.0457 of a turn to within one per cent at L = 10"
- V2: "V2 still field: the still field's energy of one unit, extrapolated in 1/L, is 0.87 alpha in units of hbar c/d to within two per cent"
- V3: "V3 light's speed: the lowest wave frequency of each block equals c times its wave number to within five per cent"

The claim:

- B1: "B1 rest energy: the waves change the resting unit's energy by less than 3 alpha times 3t in size at every hop, and the still field adds 0.87 alpha hbar c/d"
- B2: "B2 inertia: the waves change the unit's inertia by less than one per cent at every hop, and the change agrees between L = 8 and L = 10 to within a fifth of itself"
- B3: "B3 not tied: with the back reaction included the unit's inertia times c squared differs from its rest energy by more than a factor of two at every hop and both values of U"
- B4: "B4 no wide part: waves longer than 10 d supply less than a tenth of the added inertia at L = 10"
- B5: "B5 the scale: with the back reaction included the unit's inertia is more than 1e12 electron weights at the largest allowed grain at every hop"
- B6: "B6 the classical part: the rise of the fractional change of inertia between t = 0.005 and t = 1/12, divided by the rise in t, is an added inertia between one half and twice four thirds of the still field's energy, at L = 10"

Verdict lines:

- "THE LIGHT'S BACK REACTION ADDS WEIGHT OF ORDER ALPHA, DOES NOT TIE INERTIA TO REST ENERGY, AND HAS NO WIDE PART" if V1 to V3 and B1 to B6 all hold.
- Otherwise each failed test is named, and no summary line is given that the tests do not support.

## 5. What I expect, written before computing (mine)

- The square-of-the-angle term narrows the hop by about a fifth of a per cent at every hop.
  This is a fixed fraction of the bare inertia, so in absolute terms it is larger for a
  smaller hop.
- The sent-and-taken-back term is smaller and grows with the hop. In absolute terms it
  should be near the classical four thirds of the still field's energy, about
  $1.2\alpha$. B6 tests this; I am least sure of it, because the unit between sending and
  taking back can sit in any of its four bands.
- Nearly all of both comes from the shortest waves.

## 6. What this does not attempt

- The moment. With spin one half and $g = 2$ it follows from the weight; the unit here has
  no spin.
- Any change of assumption: no sign on the ring term, no cage, no second net.
- A beat between two states. The resting unit's lowest state is single on this medium, so
  there is no pair. That is recorded, not tested.
- Orders beyond the second in the charge.
