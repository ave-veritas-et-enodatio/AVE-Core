# Sheet B, own work

Beat and growth in c/R. Growth means the wave's size; energy grows twice as fast. I didn't know the checked answers.

**The given thing.** Tested by a shell-model linear solve at one beat (`radial3.py`): it holds. C comes out 5.3 to 7.0, near 6.0 at W = 1e5, and fits C = (R/r1)^3/(2 pi^2) = 6.33 (r1 = 0.2R, inner slope 1/r1). For l = 1, 2, 3, N = 0.29, 0.05, 0.01; l^2 N stays below about 0.5. For steady beats it holds up to 0.3; for growing waves only below about 0.003, since one round lasts several R/c.

**B1. Throw.** First order: throw = d/d(angle) of W times the integral of k0(r, direction) dr. Rms 0.56W in the plane, 0.83W in space. For the real hole, 1e36 turning numbers. The reachable range is only 0.3W to 0.4W each way, so one or a few rounds spread it broadly. Spreading down to single lanes takes some ln W rounds, below 100 (guess). Growth takes over 1e23 rounds.
- Unthrown directions: the 26 grid axes. Each returns about 1/W^2 directly, like any lane. Power unchanged.
- Islands: a nearly straight-in ray turns by +2.87 or -2.87 radians on its long leg, whichever side it passes. That jump should prevent an island around the axis (argument, not proof); one there would add only powers of ln W, barring a rare lucky level. Islands elsewhere shrink the reachable space: a factor.
- Symmetry: a round hole centered exactly on the grid has 48-fold symmetry. Density drops by 48, growth rises 3.6 times.
- Test: the weight of long-wave lanes on true grid levels gives an unevenness of 0.7 to 1.15 (errors 0.1 to 0.3; 1 = perfectly random), W up to 300 in the plane, 40 in space. Even, as far as seen. No rays traced (that is stepping in time).

**B2. Levels of one sign per unit beat (c/R).** rho = D W^(d-1): plane 0.54 W, space 0.0993 W^2. Per unit c/s: one more power. Exact grid levels agree within 6% at W = 400 in the plane. In space the symmetric class has 1.8 times the volume count at W = 40, falling with W as edge terms should.

**B3. Growth.** A lane returns with mean square size 1/(4 pi rho g). N(g) times that must be near one:

g = z [C/(4 pi rho)]^(1/3) c/R, with z = 0.55 median (5 to 95%: 0.22 to 1.7).

Space: g = 0.94 W^(-2/3) c/R. Plane: W^(-1/3).

Time for a factor 2.7, in years:

| hole | parts 1e-31 m | 1.6e-35 m | 3.5e-29 m |
|---|---|---|---|
| 68 suns | 3.6e13 | 1.2e16 | 7.2e11 |
| 10 suns | 1.5e12 | 5.0e14 | 3.0e10 |
| 3 suns | 2.0e11 | 6.7e13 | 4.0e9 |
| 1 sun | 3.2e10 | 1.1e13 | 6.4e8 |

Time goes as mass^(5/3) / width^(2/3). Main case: g = 5.9e-25 c/R, 1.1e21 s, 2600 ages of the universe. With 3.5e-29 m parts, 1 and 3 suns run away within the age.

**B4. Dice.** Random unitary, one lane, squeezer N = C/w^2, n = 30, 100, 300, 1000. Median g/[C/(4 pi rho)]^(1/3) = 0.60, 0.54, 0.64, 0.60. Fitted power of n: -0.32 (expected -1/3). Limit law, 1500 draws, percentiles 5, 16, 50, 84, 95: 0.22, 0.31, 0.55, 1.22, 1.69. In 4 of 10 cases the fastest wave has no beat at all.

**B5. Exact grids (symmetric class).** Median fastest growth. Plane, W = 25, 50, 100, 200, 400: 0.185, 0.164, 0.142, 0.137, 0.081. Space, W = 10, 14, 20, 28, 40: 0.36, 0.27, 0.26, 0.23, 0.195. Dice with the true amplifier fall as slowly, 1.1 to 2.0 times lower. The clean -2/3 needs W above roughly 6000. These grids support the ingredients (levels, evenness, that growth exists), not the power at 1e36.

**B6.**
- (a) C = (R/r1)^3/(2 pi^2), checked to r1 = 0.03R within about 15%, rougher below. D stays near 0.11. Time = 5.5 (r1/R) W^(2/3) R/c. For 68 suns it drops below the universe's age once r1 is under about 15 m. Near r1 of order W^(1/3) parts it levels off at 0.1 to 0.2 c/R: milliseconds.
- (b) D = 0.74 (v-1) = 7.4e-4, C about 1.9 (formula; my solve gave 2.0 to 2.8, not settled). 3.4 times faster: 1e13 years. Same power.
- (c) Without l = 0 the 1/w^2 is gone. Summed (2l+1)N is about 3 up to l = 60, rising slowly. Growth is about one level spacing, W^(-2): 1e60 years, give or take two powers.

**B7. Sureness.** Inside the model: power likely, number within a factor of about 4 (half a power of ten), mostly luck of the case. For a real hole: unknown by many powers of ten, because r1 alone moves it from 1e13 years to milliseconds.

Least trusted: N = C/w^2 rising down to w = 1e-24 c/R, in one lane, for a hole that stays unchanged for 1e13 years. I tested to 1e-5. A tiny weight, loss, or change of the hole above that rate may break it; a cut of N at w_c gives growth near C/(4 pi rho w_c^2). Second: evenness at W = 1e36.

**Badly put.** The sheet asks for a real hole's number while its inside (r1) is only assumed. "Factor 2.7" doesn't say size or energy; I used size.
