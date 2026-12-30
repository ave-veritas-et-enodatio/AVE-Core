# Blind part, D (written before any project file was opened)
Units G = c = M = 1, l = 2, no spin. Programs: blind_modes.py, blind_scan.py, blind_more.py, blind_move.py, blind_fine.py (outputs out_*.txt).
Check on the open hole: 0.373672 - 0.088962 i, 0.346711 - 0.273915 i, 0.301053 - 0.478277 i. The even master function is built from the odd by Chandrasekhar's transformation; it solves Zerilli's equation to 5e-10. Doubling the steps moves no tone by more than 2e-9.

## 1. Mirror at r = 7 (real 0.012 to 1.3, minus imaginary 0.002 to 0.85, zeros counted by a contour; then real down to 0.0001, and minus imaginary 0.8 to 1.6: nothing more)
| condition | tones | pitch / open pitch | Q |
|---|---|---|---|
| odd, psi = 0 | 0.14192 - 0.16531 i (the only one) | 0.380 | 0.43 |
| odd, slope = 0 | 0.22013 - 0.07030 i; 0.05692 - 0.21368 i | 0.589; 0.152 | 1.57; 0.13 |
| even, psi = 0 | 0.13424 - 0.15960 i (the only one) | 0.359 | 0.42 |
| even, slope = 0 | 0.21121 - 0.06829 i; 0.05146 - 0.20429 i | 0.565; 0.138 | 1.55; 0.13 |
| extra: odd, wall's own metric held fixed, d(r psi)/dr* = 0 | 0.18486 - 0.03428 i; 0.05031 - 0.19430 i | 0.495; 0.135 | 2.70; 0.13 |
| extra: even, wall's own metric held fixed, f H0 + K/r = 0 | 0.12766 - 0.13467 i | 0.342 | 0.47 |
Slowest tones over the four conditions: 0.36 to 0.59 of the open pitch, Q 0.4 to 1.6.

## 2. Which is "a reflection of -1"
No single one. -1 in the master function is psi = 0 in both kinds. For the odd kind the strain (gauge with no time part) goes with the slope of psi, so -1 of the odd strain is slope = 0 (nearly; exactly d(r psi)/dr* = 0), while for the even kind -1 of the strain is nearly psi = 0. A stress-free wall is the other pair: odd psi = 0, even slope = 0, as the literature takes for a perfectly reflecting body (viscosity 0; arXiv 2406.10070), and the roles swap for infinite viscosity. Same as a metal wall: -1 for E, +1 for B. So a sentence must name the quantity.
Odd or even matters: the main tone of a merger (l = 2, m = 2) is of the even kind (mass quadrupole). In the open hole both kinds ring alike, with a mirror they don't.

## 3. How well the pitch is known
GW250114 (arXiv 2509.08099): pitch of the 220 tone against Einstein's for a hole of the weight and spin inferred from the inspiral: deviation 0.02 +0.02 -0.02; damping time -0.01 +0.10 -0.09, both 90 % credible. f = 251.7 Hz, tau = 4.09 ms, so Q = pi f tau = 3.2. Seventeen earlier events together: 0.00 +- 0.06. The analysis assumes Einstein's law up to merger. Spin about 0.68 lifts the pitch from 0.374 to about 0.53 and Q from 2.1 to about 3.2 (from memory for Kerr; the measured f and tau give the same Q).

## 4. Moving the mirror (slowest tone, pitch / open and Q)
| r | odd psi=0 | odd slope=0 | even psi=0 | even slope=0 |
|---|---|---|---|---|
| 10 | 0.257, 0.38 | 0.434, 1.46 | 0.246, 0.38 | 0.419, 1.45 |
| 8 | 0.328, 0.41 | 0.527, 1.52 | 0.311, 0.40 | 0.507, 1.50 |
| 6 | 0.451, 0.46 | 0.667, 1.64 | 0.424, 0.45 | 0.639, 1.61 |
| 5 | 0.553, 0.51 | 0.765, 1.76 | 0.517, 0.49 | 0.733, 1.71 |
| 4 | 0.708, 0.60 | 0.889, 2.01 | 0.661, 0.57 | 0.855, 1.92 |
| 3.5 | 0.819, 0.68 | 0.959, 2.27 | 0.767, 0.64 | 0.928, 2.13 |
| 2.1 | 1.169, 3.8 | 0.871, 40 | 1.186, 3.1 | 0.907, 27 |
| 2.01 | 0.908, 44 | 0.547, 3500 | 0.937, 32 | 0.576, 2200 |
Yes, there is such a place. With slope = 0 the slowest tone lies within 4 % of the open pitch for r about 2.85 to 3.5 (odd) and 2.75 to 3.3 (even), with Q 2.3 to 3.1. At r = 3.3: odd 0.987 Q 2.43 (damping time 17 % too long), even 0.959 Q 2.26 (12 % too long). So the slowest tone alone doesn't strike out every mirror outside the edge. With psi = 0 the pitch passes 1 near r = 2.5 to 3 but Q is about 1.

## 5. The echo, 63 suns, no spin
x = p^2/(8 M). p = 1e-31 m: 674 M = 0.209 s. p = 1.6e-35 m: 744 M = 0.231 s. The hump lets through 0.47 of the power at 0.3737 (0.055 at 0.30, 0.0009 at 0.20, 0.92 at 0.45), so amplitude 0.68 for one pass outward, 0.47 for in and out. An echo with a mirror of -1 can't be small by itself: tens of percent in amplitude at the pitch, later echoes lower and duller.
