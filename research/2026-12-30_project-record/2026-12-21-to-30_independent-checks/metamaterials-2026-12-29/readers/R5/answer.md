# R5 answers (own work)

**1. Plain cubes with depth.** SURE. A corner k (each k_a = 0 or pi) binds a half if |m + sum cos k_a| < 1 (sum over space). Share kept per stage: w = |m + sum cos k_a|. Hand = product of the cos k_a. Pace 1.

| m | copies on one wall |
|---|---|
| below -4, above 4 | 0 |
| -4 to -2 | 1 (call it right) |
| -2 to 0 | 3 left |
| 0 to 2 | 3 right |
| 2 to 4 | 1 left |

The far wall has opposite hands. No count at m = 0, +-2, +-4 (no gap inside). A written-out slab and a separate integral over the net agree. The two walls mix by (1-w^2) w^N.

**2. "Never two" is false in general.** It holds for that rule only. SURE: every whole number, of either hand, is possible with three directions alike under turns (mirrors swap hands, so they're excluded).

- Two, clean, four swings per place: d_x = sin kx (cos ky + cos kz)/2 and so on, m + sum of cos ka cos kb, m = -3. Copies at (0,0,0) and (pi,pi,pi). (Two face-centered subnets; still two when a small hop joins them.)
- Four, clean: d = sin k, M = 1.45 - 1.05 cos kx cos ky cos kz.
- Net two as 3 minus 1: M = 1.45 + 0.525 (sum cos) - 0.525 (product cos).
- Any n: n sets of swings per place, or n-stage hops in the stack. Six = the three-rule doubled.

Cubes do force this: copies away from center and far corner come in equal families of 3, 6, 8, 12, 24. Face-centered and diamond nets: families 1, 3, 4, 6 and up; my nearest-hop face-centered rule binds 1, then 4 of the other hand. A foam (not computed; from published work) can keep a whole-number net count, but nothing makes three equal.

**3. Time a row too.** SURE by corner sums: 1, 4, 6, 4, 1, hands alternating, for m in (-5,-3), (-3,-1), (-1,1), (1,3), (3,5). That's a calculating grid with imaginary time. For a real medium with even time, 1, 3, 3, 1 matters. A clocked medium needs question 5's count.

**4. Weights.** With exact turn symmetry they're equal, SURE; the k's differ, so an even net can't mix them.
Uneven cos-hops t_a: w_a = |m + sum t - 2 t_a|, weight = (1-w^2) w^N x 1.97e24 eV. N = 60 needs w = 0.4923, 0.5386, 0.5650. So hops differ by 0.0232 (e to mu) and 0.0132 (mu to tau), 3.6% in all, m near -0.47 or -1.53. PUT IN, not trimmed.

Paces without light: exactly no effect at long waves if the sin-hops stay even. If the same ties carry both, up to 3.6% at once.

First order in 1/137 (two gauges agree; light alike on all stages): **even the even net fails.** Each copy sits on a face point, so its own axis differs from the two across by 0.17 to 0.19 x (1/137) = 1.3e-3 to 1.4e-3. The 3.6% adds only 6e-5 to 9e-5. Tests by direction reach about 1e-17 (from memory), so some 14 digits must be TRIMMED BY HAND. A copy at the center escapes this. Three sets of swings at the center, each with its own m, give three weights with even directions.

**5. Pumped net.** True as a NET count for two levels, false as a list.

- This rule, -3 < m < -1: one half at beat 0; seven points at half beat, 4 same hand, 3 opposite. Lists swap for 1 < m < 3; net -2 at both for |m| < 1.
- General (SURE; checked with 2, 3, 4 levels): n levels have n gaps round the ring, each with net hand W, the winding. Beats 0 and 1/2 aren't forced without a symmetry.
- FALSE PREMISE: a whole net of finitely many levels, pumped smoothly, has W = 0 (shrink the time to zero). So has any step rule of strictly finite reach. W = 1 is only the slow, low part of a bigger net; the rest carries -1. 1806.09296 agrees: right minus left = 2W in the low part, equal overall.
- Beat is a place on a ring, modulo the pump. No lowest state; what's filled must be stated.

**6. Forces.** W stays while the low part stays cut off. But E.B lifts e^2 E.B/(4 pi^2 hbar^2) particles per volume and time through each half; the half-beat ones close the loop, one pump quantum per loop. So particles per hand aren't kept.

Heating: with levels filled below beat 0, light is given off at first order, taking one pump quantum each time. My golden rule (simple coupling, an estimate): 1.0/137 events per place per beat at m = -2. With beat s/c = 3.3e-40 s, one per 5e-38 s per place. Not exponentially slow.

Published (abstracts only read): 1507.01474 bounds linear-response absorption as exponentially small in pump frequency, for spins or fermions with local interactions, so needs a pump quantum far above local energies. Here levels fill the ring and light is long-ranged and unbounded: no protection. 1402.5141 argues, not proves, that large driven systems end at infinite temperature, where the half's effects average out.
