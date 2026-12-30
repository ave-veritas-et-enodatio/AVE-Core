# Sheet N (programs and printouts alongside)

**N1.** Share = |P out minus P in| / (|P1|+|P2|). Equal turns k, random directions, every allowed outcome weighted by its room. Mean / worst:

| k | reach 1 (sin k) | reach 2 | reach 4 |
|---|---|---|---|
| 0.05 | 2.3e-4 / 1.2e-3 | 3.1e-7 / 3.0e-6 | 5.8e-13 / 1.5e-11 |
| 0.2 | 3.5e-3 / 2.0e-2 | 7.5e-5 / 7.8e-4 | 3.5e-8 / 9.8e-7 |
| 0.6 | 0.032 / 0.19 | 5.8e-3 / 0.060 | 2.1e-4 / 5.4e-3 |
| 1.2 | 0.16 / 0.93 | 0.094 / 0.83 | 0.040 / 0.68 |
| 2.0 | 0.56 / about 2 | 0.53 / 1.8 | 0.50 / 1.7 |

Law: reach n gives k - c_n k^(2n+1), c_n = (n!)^2/(2n+1)!, so the share goes as k^(2n). Mean about 0.09 k^2, 0.05 k^4, 0.015 k^8; worst about 0.5 k^2, 0.5 k^4, 0.4 k^8. Good to k about 0.6. For equal waves whole turns open at k = 2 asin(0.618) = 1.33 (both along a row); at 2.0 they are 28% of outcomes, and no reach helps.

Turn per part, E s/(hbar c), with hbar c/s = 1.97e24 eV: light 1.9e-9, cosmic ray 1.5e-4, oldest light 3.0e-28.

Missing with sin k: a hard wave splitting into x and 1-x loses the share k^2 x(1-x)/2, if the beat allows it. Head on this needs x(1-x) k^3/8 <= 2 k_soft.
- Light: even split just allowed. At most k^2/8 = 4.4e-19 (1.6 meV). Reach 2: 4e-37. Reach 4: 2e-73.
- Cosmic ray: the plain k^2/8 = 2.9e-9 is NOT reachable. The beat forbids it: at most 8 k_soft/k = 1.6e-23 (5 meV).

No measurement sees such shares. Nothing real is lost: without whole turns the total turn is kept exactly, so "missing" only says sin k is the wrong count. The bent BEAT can be measured. Light at 3.7e15 eV lags 0.4 microseconds over 30000 light years (unseen). But if every particle had this beat, neutral pions above about 3e16 eV could not decay to two light waves, which should upset air showers: likely a real conflict at s = 1e-31 (my estimate).

**N2.** h/s = 6.63e-3 kg m/s. Cost = sqrt(p^2c^2+M^2c^4) - Mc^2.
- Single part: weight not given. At most pc = 1.99e6 J = 1.24e25 eV. If it weighs hbar/(cs) = 3.5e-12 kg: 1.70e6 J.
- Solid: p^2/2M = 2.2e-5 J/(M in kg): 1.4e14 eV for 1 kg, 1e-18 eV for 68 suns, to zero as M grows.
Free only if the rows take it as one body, M far above p^2/(2 x wave energy), and no jiggle is set off (chance exp[-(2 pi/s)^2 <u^2>], u = a part's jitter). Rows nailed down: zero, but momentum isn't kept.

**N3.** kappa = c dv/dr at r1. The sheet's hole: v = 5r/R, r1 = 0.2R, kappa = 5 c/R = 7.5e3 per s. Others at r1 = 0.2R: Bardeen 2.6, Hayward 3.5, charged 10. Fair range 1 to 10; zero if the edges merge, about R/r1 for a tiny core.
Growth M/m_p = 8.1e58, ln = 135.6. Time 135.6/kappa = 27 R/c = 0.018 s (0.009 to 0.09 s for 10 to 1).
"Holds" is wrong. The beat the hole counts, w = ck(1-v), stays fixed: own energy grows, lean energy -v p grows equally negative. The hole's weight doesn't change. What grows is what a local meter reads, and the pull p on the lean.
Print (read through a summarizer): 2101.05006: exponential for charged and Bardeen holes; for Hayward exponential first, then power law, probably after the linear model has failed. Comment 2212.07458 says the same. Reply 2402.07416 (Bonanno's side) calls the exponential phase transient, the late state stable. So early exponential growth is agreed; the late law depends on the core and is disputed.

**N4.** On rows dk/dt = kappa sin k, so tan(k/2) grows as exp(kappa t). Start k = 4.8e-16. In the sheet's hole it stops at cos(k/2) = 1/1.5, k = 1.68, after 36.1/kappa = 7.2 R/c = 4.8 ms (24 ms if kappa = 1). The wave then runs outward and lengthens again.
Beat: parts don't move, so the full beat in the rows' frame is UNCHANGED, tiny. The own part without the lean is 2 sin(k/2) = 1.49 c/s = 4.5e39 rad/s = 2.9e24 eV = 0.47 MJ (ceiling along a row 2c/s = 6.0e39), cancelled by the lean part. Growth 3e15, not 8e58.

**N5.** Reading: each proton is one wave, all with the same leftover dm. Then the error is dm/m_p and the hole's weight drops out. Digits = log10[100 hbar/(c s m_p)]:
- 1e-31 m: 17.3
- 1.6e-35 m: 21.1
- 1.1e-22 m: 8.3

Three waves per proton: +0.5. Waves as long as the hole: 38.3 for 1e-31. Leftovers of random sign: divide by sqrt(8e58), then no trimming needed.
Pairs of holes: one percent is SHARPER than what's measured. A common inertia/weight offset hides in the fitted masses at leading order; I guess about 10% from finer terms. A difference between the two makes dipole waves: |dphi_-2| below 7.3e-4 (GWTC-3, quoted in 2511.15890) means roughly 0.16; GW230529 (19 times tighter) roughly 0.04. I found no direct limit. Far sharper elsewhere, if dm is per nucleon (from memory): triple pulsar (2.6e-6) needs dm/m_p below about 2e-5, 20 digits; MICROSCOPE (1e-15) about 27 digits at 1e-31.
