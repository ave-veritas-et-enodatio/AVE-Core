# V1 blind (begun 17:50 UTC, before sky/, result.md or fits.json were opened)
## What I expect before any sum
- Steady level = the yardstick. Resistor (rho as H): known as self-accelerating DGP, no extra setting, badly out. Motor at full back-EMF (rho as H^2): only rescales matter, no speeding up at all, out by hundreds to thousands.
- Coil (rho as dH/dt): linear equation, answer = matter rescaled + a free piece growing or falling as a power of size. With the back-EMF sign, never speeds up. With the other sign: phantom, and rescales early radiation, so the early sky decides.
- Mutual inductance with a horizon, energy as 1/length^2: past horizon never speeds up; future horizon (Li 2004) can fit nearly as well as steady, one extra; own age: free amplitude goes to infinity = steady level in disguise (a fit that "stops at a wall").
- A textbook mutual inductance has energy M*I1*I2, so with energies rho_i = L_i I_i^2/2 the cross term is 2 k sqrt(rho1 rho2), |k|<=1. With matter it goes as size^-1.5. The same shape for dark and ordinary matter: distances can't tell them apart.
- Transformer dark matter to dark energy: the early sky's "matter" number must be matter at recombination, not today's.
- A coil WITH a resistor, driven by the pace H, long memory: level grows as the number of e-folds, then leaks. That is phantom first, then thawing: the shape the data are said to like, one extra setting. Expect it to do well.
- Saturating core, tanh(H/Hs): steady in the past, falling now: thawing, one extra. Capacitor: same family. LC ring = scalar field in a square bowl: thawing.
- Two-number yardstick w0-wa: expect 7 to 11 better depending on supernovae.
## Sums done (own program core.py, forms.py, fit.py; recombination set on CAMB to 1.4e-5), 18:01 UTC, still before opening sky/ or result.md
Chi squared next to a steady level (steady = 0; DESI 13 + early sky 3; then with Pantheon+ (mass fix), Union3.1, DES-Dovekie):
two-number yardstick -8.1 / -10.2 / -10.1 / -10.8 (Pantheon+ as published -7.6, Union3.0 -13.9)
resistor +211 / +256 / +236 / +282 (0 extra); motor +8700 to 9600 (0 extra); H^p -1.2 / -0.3 / 0.0 / -0.3, p = 0.05 +- 0.09
coil alone: k>0 +274 to +458 (h at the wall 0.3); k<0 never speeds up. level+coil -5.0/-3.9/-4.4/-3.8 but by 10% more light-like energy early
future horizon +23/+49/+43/+49 (1 extra); past horizon, own age, started honestly at nought: +6300 to +7400 (0 extra); with free amplitude past runs to the wall (1000), age runs to the steady level
level + past horizon, level + age: -5.0/-3.8/-4.4/-3.8 : again changed early sky
transformer Q as dark matter: 0.0029, 0.0024, 0.0027, 0.0023, each +-0.0013: 1.8 to 2.2 errors, -4.8/-3.3/-4.0/-3.2. Q as dark energy: 0.6 to 1.3 errors.
friction without level +84 to +183; with level 0
textbook mutual inductance, 2k sqrt(rho_m rho_L): k = -0.036+-0.022, 0.000+-0.021, -0.016+-0.021, 0.000+-0.020: gain 0 to 2.3. With ordinary matter only: same curve, k 2.5 times larger.
## Forms nobody listed, one extra setting each
capacitor that discharges -0.1/-3.0/-1.0/-2.7. saturating core tanh^2 -0.1/-4.6/-2.2/-4.1. ring (coil+capacitor, square bowl) 0/-4.3/-2.0/-4.0. lumps (collapsed share) -0.1/-5.3/-3.0/-4.8 with NEGATIVE sign.
coil WITH resistor, driven by the pace: remembered pace -0.5/-3.7/-1.6/-3.4; its square -0.9/-4.4/-2.2/-4.1 ; started at z=1100: -2.1/-6.6/-4.3/-6.3
SECONDARY COIL WITH ITS OWN RESISTOR, driven by CHANGES of the pace, flux nought at the start (density = remembered pace minus present pace):
 -6.4/-11.7/-9.5/-11.3 with ONE extra setting (own time 35 Gyr). Start 10 or 40 e-folds earlier: -5.6/-10.3/-8.2/-10.1, -4.5/-7.9/-6.0/-7.7. Start at z=150: gone (-3 to +4), z=20: +25 to +76. Taken as energy (square): +64 to +178.
 It is negative before z=4, passes w=-1 near z=0.55, and is -0.91 now. Same shape as the yardstick.
## Early sky
For level+coil, level+horizon the three numbers are the wrong tool: they were made for a plain early sky. With horizons taken from the plain early sky the sign of the coil flips (+0.008 instead of -0.045).
Without the early sky and with a free ruler: resistor is only +2.6 to +6.6 off. So the early sky is what puts it out.
## Added AFTER opening sky/ (not blind)
- My blind "friction, no level" did not tie matter at recombination to the early sky's amount. With that tie and dark matter only: +428 (DES-Dovekie), theirs 426.
- My blind "own age" was proper time from nought. With the age as light counts it: +98.7/+121/+111/+138, theirs 98 to 137.
- My blind motor sat on my own wall for ordinary matter. Freed: +8,335/+9,001/+8,677/+9,258, the same for every h from 0.2 to 3.
