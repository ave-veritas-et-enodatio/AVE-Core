# Challenge to the answer on "light's noise would make voxels finer than 2.4 to 4.7 Planck lengths weaken gravity"

Paper checks only. Own scripts in own/, copies of saved scripts in rerun/ (compared byte for byte with the note's), outputs in out/. s = spacing, lP = Planck length, d = share of light's noise in gravity's sliding term, d' = its share in the bent-space term.

## What I redid
- **C, third route** (own/vorC.py: Voronoi cells of the strained lattice, waves with a wave number, 14^3 grid): 0.1196 slant, 0.4441 cube, swelling 0. Equal to gravity's term at 2.45 and 4.72 lP. Confirmed.
- **Formula.** One oscillator by hand: (k-g)^2/(32 w), as the code has it. Normalization against c^2/(16 pi G): both sides carry the same half. Confirmed.
- **Closing wall.** By hand: contact store ~ 1/x^2, ring around ~ x, so w ~ x^(-1/2), F ~ w/x, cost ~ F^2/w^3 ~ x^(-3/2). Confirms the worker's 31.5 per decade; no mean exists.
- **Smooth vacuum.** Per wave 1/10 (light); K^2/(40 pi^2) for sliding, K^2/(24 pi^2) for bent space (counted on the three-sphere): d'/d = +5/3 (fixed K), -5/3 (fixed number). Confirmed.
- **Ordered net, d'** (copy of ttwave3.py): -0.545/-0.806 slant, -0.169/-0.690 cube, reproduced. Estimate only: one direction of the wave.
- **Uneven pace** (own/pace.py, the note's rule): the size of its share is about 0.002, up to 0.01 for short waves, in the same units. So it does not matter beside d'.
- **Published figures opened:** arXiv 1710.05834 (-3e-15 to +7e-16; the authors allow a 100 times wider range for exotic lags), 1209.4503, 1307.2552, 1910.09908, 1311.7144 and 1811.07786 (formulas for alpha_1, alpha_2, growth against pull, limit 1/8; lambda must be positive), gr-qc/0403053, 1007.1246 (abstract), 1206.5831 (gauge field (D-2)/6 - 1 = -2/3 at D = 4 against +1/6 for a scalar, so the -4 is now seen in print).

## Where the answer is too wide
1. **"The pull at rest does not change at any spacing."** True for the sliding term alone. Static field equations with N = 1+phi and spatial metric (1-2 psi) (own/limits.py): phi = psi and G_N = G_own/(1 + d' - alpha/2). So the pull at rest is set by d', and the worker's own estimate has d' of the size of d (-0.4 to -6.7 d on the ordered net, +-5/3 d smooth). With his numbers the pull at rest, for a given own law, is 1.1 to 1.7 times *stronger* at 10 lP and the bent-space term is used up at 2.9 to 6.4 lP. "Light's noise adds only to the term for sliding" contradicts his own section 3.
2. **"If all terms grew alike it would only redefine G."** They can not all grow alike here: the noise gives a swelling nought (an identity of the note). Growth of space then follows G_own (3(1+d) - 9(1+d/3) = -6, unchanged) and the pull at rest G_own/(1+d'). With d' = d, which GW170817 asks for, the pull is weaker than the growth of space says by 1/(1+d). The published limit of 1/8 then gives s > 6.9 to 13.4 lP. *That is a reading under which the judged sentence is nearly right.* It needs an own law tied as in the standard theory, and a noise that gives nothing to swelling also when new voxels come in, which the note calls unworked.
3. In that same case lambda = -2d/(3+3d) < 0, the side with a ghost. So one match (d' = d) is not enough; the swelling has to be set too.
4. **"Own law and noise together must match to 1 part in 210 to 790."** The two sums must match to 6e-15 at every spacing. 1 in 210 to 790 is the part of the noise's sliding share that may stay unmatched at 3.5e-29 m.
5. "Only if one also demands a sliding term of nought or more" is one of two ways. If the own law is tied as in the standard theory and d' = 0, the drag of the Earth (0.991 +- 0.02) already gives d < 0.05, s > 11 to 21 lP.
6. 3.5e-29 m comes from light near 1 PeV on the four-port net (section 9Z), not from cosmic rays and not from a foam.

## What survived every attempt
- The judged sentence does not follow as drawn, and a few lP is no measured lower limit.
- If d' = 0 and the own law runs at light's pace: s > 5.1e-28 to 9.9e-28 m. Even with the 100 times wider window for exotic lags s > 5.1e-29 to 9.9e-29 m, still above 3.5e-29 m.
- The note names neither the bent-space share nor this test (searched).

## Faults nobody named
- NEW-1: point 2 and 3 above.
- NEW-2: the note says no verdict changes at 1.9e-32 m. The share there is 4.3e-6 to 1.6e-5, not a millionth of a millionth. If unmatched, alpha_1 = -8d = -3.5e-5 to -1.3e-4 against the note's own limit L3, -3.5e-5 to +3.3e-5; alpha_2 is over by 1e4 to 4e4 and the wave speed by 7e8 to 3e9.
- NEW-3: C is worked on an ordered foam, which also resists a standing shear (own/shear.py: 4.32 and 8.48 hbar c/s per voxel). Gravity's waves would then have a lowest rate of 8e31 to 1.2e32 per second at 3.5e-29 m. So a foam that stays frozen, as the note finds for ties up to 0.6, can carry no measured wave of gravity. The worker has this in his text (section 7) but not among his faults; the note does not draw it.

## Ties
Rerun, 128 and 250 bubbles: tie 1: 17.1/9.9; 0.6: 18.6/12.5; 0.5: 19.5/14.1; 0.3: 24.2/21.3; 0.1: 40.7/59.6 on 128 and 45.9/57.0 on 250, not settled.

## Test note, line 100
Read as written ("how fast the lowest state turns" = the derivative) the words are off by the square of the energy. They would be right only if the turn meant the amount mixed in at a given rate. The code is right.
