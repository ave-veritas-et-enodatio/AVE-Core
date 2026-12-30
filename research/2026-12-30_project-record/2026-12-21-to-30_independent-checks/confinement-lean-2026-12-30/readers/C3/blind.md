# C3 blind notes (written before opening page, README or commented source; bare Lean and papers only)
Definition read from bare/OneBox.lean: boxDefect L = 1 - Z(2L,2L,2L,2L)/Z(L,2L,2L,2L)^2, all four directions periodic, L even and >0. Threshold 1/50 (one_box), 1/100 (SU3_explicit). wilson n beta summed over ordered pairs = beta(1-ReTr/n) per plaquette, so beta = 6/g^2.
(a) D = 1-exp(ln Z(2L) - 2 ln Z(L)); vacuum energy cancels. Bulk: ln Z(L)=8 p/T^4 at T=1/L in a (2L)^3 box, ln Z(2L)=1*p/T^4 at T/2. So D ~ 16 p/T^4.
 2 percent needs p/T^4 = 1.26e-3, 1 percent 6.3e-4.
 Table of 1204.6184: p/T^4=0.0015(1) at 0.70 Tc, 0.0023 at 0.74. Extrapolated: 2 percent at 0.684 Tc, 1 percent at 0.62 Tc: L=1.02 fm and 1.13 fm (Tc=282 MeV).
 1801.03110 starts at 0.7Tc with 0.00086 (glueball gas, not measured). My gas with masses of 2106.00364 (stable ones): 0.00115.
 Winding flux: 6 kinds (3 directions, 2 orientations) with transverse momentum, energy sqrt((sigma 2L)^2 - 2pi sigma/3): at L=1 fm 0.65-0.85 percent on top of 1.85 percent.
 Totals (sqrt sigma 440 MeV): L=0.8: 26 pct; 0.9: 8.3; 0.95: 4.6; 1.0: 2.7; 1.05: 1.6; 1.1: 1.0; 1.2: 0.46.
 2 percent: L=1.03 fm, box 2.06 fm. 1 percent: L=1.10 fm, box 2.2 fm. Scale (r0 0.472 to 0.5, sigma 420 to 485): 2 percent box 1.86-2.15, 1 percent box 2.0-2.3 fm.
 Below L about 0.9 fm winding strings beat the glueballs. Periodic-image shift of glueballs negligible.
(b) log12/(64 L)^2 at L=1.10 fm: 5.0e-4 fm^-2 = 15.9 N; at 1.0 fm 19.2 N. Measured (440 MeV)^2 = 0.98 GeV/fm = 1.57e5 N. Ratio 1e4. Holds from 64 L = 70 fm upward, side directions 16 times that.
(c) beta: 0.1 fm 5.93-5.96; 0.05 fm 6.38-6.42; 3.5e-29 m 30.0-30.4; 1e-31 m 35.0-35.3 (r0=0.472-0.5; two-loop).
(d) L=2: 256 sites x 4 x 8 = 8192 (half box 4096). L=10 at 0.1 fm: 20^4 x 32 = 5.12 million.
(e) 5.7e13; 2e16.
(f) MC running. First formula for L=2 (384 u^4) was wrong (a bond counts once, so first closed graph is a loop of 4 bonds): 960 u^8 leading.
(a) again, with the measured table plus strings instead of the glueball sum: 2 percent at L=1.01-1.10 fm, 1 percent at 1.09-1.19 fm (Tc 294 to 270 MeV).
(f) one-plaquette transfer matrix (sc.py): L=2 passes 1 percent up to beta about 3.45, 2 percent up to about 3.74; leading term 960 u^8. MC so far at beta 4.0: P(2x4^3)-P(4^4) = 1.3(0.75)e-4 against 0.5e-4 predicted. MC goes on; results are added below with a time stamp.
 The proved bound beta <= 1/250000 is about 9e5 times smaller than 3.7. At 1/250000 the true leak is 384*2.5*(2.2e-7)^8, about 6e-51.
 beta 3.7 is not a fine grid: Necco-Sommer begins at 5.7 (0.17 fm). In fm: L=1.03 fm is 6 steps at beta 5.7, 9 at 5.9, 11 at 6.0, 20 at 6.4.
Wed Dec 30 17:15:40 UTC 2026
--- added 17:38 UTC, AFTER opening the page: MC result (runs begun before)
P(2x4^3)-P(4^4): beta 4.0 0.86(32)e-4, 4.25 1.56(37)e-4, 4.5 3.85(49)e-4, 4.75 9.0(8)e-4, 5.0 77(2)e-4. One-plaquette estimate at 4.5: 1.0e-4, so it is low by 2 to 4 near the Nt=2 melting point.
Crossings with the leading term 960 u^8 and fits up to 4.5/4.75: 1 percent at beta 3.2-3.6, 2 percent at 3.5-3.9.
beta 3.75: 0.1(4)e-4 (last run, consistent with the predicted 0.3e-4)
