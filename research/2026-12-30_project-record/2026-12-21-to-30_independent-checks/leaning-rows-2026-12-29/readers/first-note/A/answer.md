# Sheet A (own work, answers not seen)

Slopes k = c|dv/dr|: k_R = c/2R and k_1 = 5c/R. Each shell carries weight r^2. "Extra" N(l) = opposite-energy waves back per wave sent. When nothing leaks out, 1 + N come back of the sent kind and N of the other.

**Checks.** Long-wave equation (`cont.py`); exact link equations at one beat, W up to 32000 (`lattice.py`, `delay.py`); levels (`grow.py`). First two agree to about 0.1% at low l.

## A1 (sure)
- l = 0: the wave falls in long, passes R and r1 unchanged, goes through the center, comes out long. It piles up just inside r1 and gets short in the last ~W^(1/3) parts (1e-19 m). It crosses r1 outward as a short wave, count near 2 arccos(1/v) (1.68, or 3.7 parts per wave, at v = 1.5), and runs out at c(v - 1/v). Near R it gets long again and escapes.
- At R it also makes a partner: a long wave of less than no energy, carried inward. It gets short just outside r1, turns, runs out short, gets long just inside R, turns in again. That is the loop.
- l >= 1 at slow beat: a wave from far off is turned back near r = lc/w and never gets in. A wave already between r1 and R is turned back outside R and inside r1.
- Less than no energy: the mirror branch at w > 0, only where v > 1, count between 0 and -2 arccos(1/v). At v = 1.5 only beats below 0.306 c/s.

## A2 (sure)
At w << c/R:

**N_back = 2 (R/r1)^2 k_R k_1 / (pi w)^2**, half of each energy sign. Here 12.67/(wR/c)^2.

Why: R makes waves of size sqrt(k_R/2 pi w). The outside throws the wave back with sign -1 (escape chance 4w^2R^2/c^2), the center with sign +1, because a constant phi costs nothing. So at r1 the two add instead of cancelling.

| wR/c | formula | solved, plus sent | minus sent |
|---|---|---|---|
| 0.1 | 1267 | 1191 | 1215 |
| 0.01 | 126,650 | 126,600 | 126,600 |

Links agree (W = 4000). The best mix of both short waves gives twice this. At w = c/R: 0.0004 (plus), 20.6 (minus).

## A3 (sure, except the constant in the sum)
Only l = 0 grows without end. For l >= 1, N levels off (same at w = 0.1 and 0.01): l = 1: 0.301; 2: 0.0542; 5: 0.00377; 20: 0.00060; 100: 0.000032.

Large l: N = [0.316 + 0.253 cos(0.703 L)]/L^2, L^2 = l(l+1). This tail comes only from the two corners in v(r), at 0.444R and 0.3R. Each gives r v|jump in v'|/(4L sqrt(v^2-1)). Smooth v: much faster fall.

Sum over l >= 1 of (2l+1)N = 0.633 ln(l_max) + 0.27. Slow waves stop at l about 0.3W, so **about 52 (+-1) at W = 2e36**. l = 0 adds 595 (w = 0.1) or 63,300 (w = 0.01). Counting both signs doubles these. Counting the sent wave too gives order W^2, which means nothing.

## A4
Rule (sure): endless gain needs a still wave (w = 0), smooth at the center and at r1. Inside r1 every energy term is positive, so only constant phi works: l = 0, no weight.
- Light: no. l = 1, 2, 5 give the same N as above.
- Gravity's waves: no. With the usual static form (assumed), l = 2 gives 0.86, l = 3 gives 0.066.
- Electron and all fermions: no. Never more than one back per one sent.
- Higgs: no; extra about 1/(mR)^2, near 1e-47. A spinless wave of weight m grows only down to w about m^2 r1/3 (hbar = c = 1), so only if hbar/mc > r1 (below 5e-12 eV).
- Other corners: no. The beat there is near 2c/s. Only if a field had slow, spinless, weightless copies there.
- Bound to the edges: none exists in this model. Only if the edge has its own soft, shiftable motion (guess).
- Fragile: a spring energy e phi^2/2 at the center stops the growth at w = e c/r1^2.

## A5 (sure)
Angle = integral of L dr / (r^2 sqrt(w^2/c^2 + (v^2-1)L^2/r^2)).
Slow beat: integral of dr/(r sqrt(v^2-1)) = 3 arccos(2/3) + ln(1.4815)/sqrt(1.25) = **2.875 rad = 165 degrees, the same for every l**. It does NOT vanish as l/W goes to 0, only for l << wR/c, as 4lc/(wR). (At l = 1 this is phase per unit l, not a sharp ray.)

## A6 (likely)
Round time T = (2.2 ln W + 0.89) R/c = 185 R/c = 0.12 s (fitted on links up to W = 32000). Growth g solves gT e^(gT) = 5.03 (cT/R)|sin(phase)|. Best case gT = 5.2: **g = 0.028 c/R, about 40 per second** (25 to 42 for most phases), e-fold 25 ms, beat 0 to 0.015 c/R. The phase shifts with W part by part, so it can't be known. Direct levels at W = 1000 to 8000: 0.19 to 0.17 c/R, as the formula says. l = 1 grows at most about 4 per second, in narrow bands.

## Badly put
"Gain" is undefined. The model energy omits the r^2 weight; without it (a plain row) A2 is 100 times smaller, k_R k_1/(2 pi^2 w^2).
