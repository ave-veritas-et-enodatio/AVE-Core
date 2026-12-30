# Own verdicts, written before opening the script, the outputs or the reported results

Written by the auditor after reading only `toy5_expectations.txt` (sha256 4e4e84b149a31c35..., begins 4e4e84b1: confirmed).
At this point I have NOT opened `toy5_wave.py`, `toy5_followup.py`, any `toy5_*_output.txt`, any `*_results.json`,
or `/home/user/audit/reported/wave-toy.md`.

All numbers below come from my own files in `/home/user/audit/run2/wave-toy/own/`:
`a_algebra.py` (sympy + quadrature), `b_reflection.py` (exact lattice plane-wave scattering),
`c_stepper.py` (my own real-space 4th-order Runge-Kutta stepper; `c_validate.py` checks it against exact
diagonalisation: error 4e-9 at dt = 0.25, 4th-order convergence), `d_push_rest.py` / `d_push_fit.py` (push from rest),
`e_free.py` (free packets), `f_long_push.py` / `f_T5_read.py` (long pushes), `g_kink.py` (kink).

Things the frozen file leaves open, which I had to choose (and will re-do at the script's values once I open it):
packet widths for T1, T3, T6; the push F for T4 and T5; how "acceleration", "rate" and "width" are read; whether
"width w" means the standard deviation of |psi|^2 (I assumed this; it is what makes 1 + L^2/(4 w^2) come out).

## Algebra (not a test) - checked
- w^2 = mu^2 + sin^2 q: correct (sympy, two-site cell).
- w'' = (mu^2 cos 2q - sin^4 q)/w^3. With gamma = w/mu this gives exactly
  (F/a)/(gamma^3 mu) = 1/(1 - mu^2 (gamma^4 - 1)). The inertia leaves gamma^3 near gamma = mu^(-1/2) = sqrt(L): correct.
- Speed falls below c by about q^2/2: correct in the limit mu -> 0.

## Expectation by expectation (my prediction of what an honest run gives)

T1 (frequency and group speed to 0.1 per cent). My stepper, mu = 0.01, width 800: energy per norm and group speed equal
the packet-averaged algebra to 1e-7. Against the algebra at the CENTRE wave number they differ by +0.19 % (rest
frequency), +0.04 % and -0.12 % (frequency, speed at gamma 1.5), smaller at higher gamma. So: PASS if compared with the
packet average or if packets are wide; can MISS at 0.1 % for slow or narrow packets if compared with the centre value.
Either way it tests the arithmetic of the stepper, nothing else.

T2 (3D). My 8x8 Bloch matrix: |eigenvalue| = sqrt(mu^2 + sum sin^2 q_i) to 2e-15, always 4 up 4 down, single zero-gap
point in the reduced zone. PASS expected. Speeds at |q| = 0.05 along (100), (110), (111): group-speed spread is
0.083 % (mu = 0), 0.084 % (0.01), 0.087 % (0.02), 0.097 % (0.05), 0.106 % (0.1). So PASS but only just, and it would
FAIL for mu >= about 0.07. (Phase speeds at mu = 0 differ by 0.028 %.) The value of mu is not frozen for this item.

T3 (wall). Plane waves on the lattice, exact: below the wall frequency the reflected share is 1 and the amplitude depth
is exactly 1/asinh(sqrt(mu2^2 - w^2)) = 10.50, 12.51, 22.95 grains. Above: 0.2268, 0.0506, 0.0124 at w = 0.12, 0.2, 0.4
(continuum formula 0.2248, 0.0488, 0.0105; frozen 0.225, 0.049, 0.010). PASS expected for packets wide enough: at
w = 0.09 a packet of |psi|^2 width 100 already loses 0.65 % above the wall (would miss 99.9 %), width >= 200 is fine;
at w = 0.12 width 50 gives 0.266 (miss), width >= 100 is inside 0.02. Packet width is not frozen.

T4 (push from rest). Algebra over the packet's own wave numbers, ratio = 1/(<w''><w>):
L = 20: 1.3117, 1.1501, 1.0525 (w = L/2, L, 2L) and 1.0149, 1.0039, 1.0010 (4L, 8L, 16L); L = 80 the same to 5e-4.
The frozen 1.0156, 1.0039, 1.0010 are right to 0.0007. My stepper at F = mu^2/20 (F is not frozen for T4): the whole
path of the centre agrees with the exact two-component evolution to 4e-4 grains and with the single-branch path
x = <w(q+Ft) - w(q)>/F up to a standing wobble of size F/(4 mu^3) (a switch-on effect: the acceleration starts at
ZERO and oscillates as (F/mu)(1 - cos 2 mu t)). Reading the acceleration by scaling the whole path against the
single-branch path gives 1.0146, 1.0035, 1.0006 (PASS inside 0.003); reading it by a plain parabola fit gives
anything from 1.04 to 4.5 depending on the window. So: PASS expected if F is small and the readout averages the
wobble; the result is sensitive to the readout. If "width" in the script is the amplitude-envelope sigma rather than
the |psi|^2 sigma, the ratio is 1 + L^2/(2 w^2) (1.028 at 4L) and T4 would MISS.

T5 (push at speed, mu = 0.01). Single wave number: 1.0004 (gamma 1.5), 1.0081 (gamma 3), 1.1488 (gamma 6), 1e4 at
gamma 10 exactly (w'' changes sign at gamma = 10.00025; 12.9 at 9.8, -12.2 at 10.2). My own run (width 1600,
F = 2.5e-6, continuous push from rest): 0.98-1.00 at gamma 1.5 (wobble not yet dephased), 1.007-1.008 at gamma 3,
1.152-1.153 at gamma 6, about +65 at gamma 10. Verdict: gamma 1.5 and 3 PASS; gamma 10 PASS (any reading within
gamma 10 +- 0.25 gives |ratio| > 10, so this is a loose test); gamma 6 I expect to MISS the frozen 1.21 +- 0.04:
the right value is 1.15. The frozen number 1.21 is not what the toy's own algebra gives.

T6 (long push, mu = 0.05, F = mu^2/20). Peak speed sqrt(1+mu^2) - mu = 0.95125 for one wave number; my run (width 160):
0.95094 at t = 1766, zero at t = 12567 (pi/2F = 12566), then negative; lower-branch share at most 5e-4; never above c.
PASS expected on all four counts. All four follow from the frequency relation (speed = slope of w(q), q = Ft).

T7 (rhythm and ripple, mu = 0.01, width 800). Algebra at one wave number: rate along the path = w - q v, which is
mu sqrt(1 - v^2) times (1 - q^4/(6 mu^2)): -0.003 %, -0.015 %, -0.106 % at gamma 1.5, 2, 3; ripple = q, which is
+0.016 %, +0.065 %, +0.37 % above mu v/sqrt(1 - v^2). My run: rate +0.17 %, +0.08 %, -0.06 %; ripple +0.21 %, +0.18 %,
+0.43 %. PASS expected (1 per cent). AT REST my run gives a rate 0.36-0.38 % above mu read from the phase at the centre
(0.19 % from the energy per norm): the packet's own spread of wave numbers raises it. So I expect "at rest the rate is
mu within 0.1 per cent" to MISS for a width-800 packet, unless the rate is read in a way that picks out q = 0.

T8 (kink). My run: with the kink placed on the ground already displaced by the torque, inertia within 0.2 % of 0.4 at
v = 0.2, 0.4, 0.6, 0.8 and width/rest width = sqrt(1 - v^2) within 0.1 % (moment) or 0.5 % (slope) up to 0.9. PASS
expected. If the torque is switched on suddenly on the undisplaced ground, the ground rings and the readouts suffer:
inertia at v = 0.2 reads +1 to +3.6 % depending on smoothing and the moment width at v = 0.9 reads 15 % high, so a
miss at v = 0.2 or at 0.9 is possible for readout reasons only.

T9 (free packet pushed to gamma 3). Exact single-branch result: spread ratio 1.5485 (sigma_q = 1/800); my run 1.5418
(my packet's start spread is 403, not 400). PASS expected (1.4 to 1.7). The spread never falls below its start value.

Arithmetic checks. Norm to 1e-9: my own RK4 at dt = 0.25 drifted 1.4e-8 in the 14000-unit T6 run, so this depends on
the method and step. Energy to 1e-4: easy.

## Is each item a real test or a consequence of what was put in? (my view before seeing the reported claims)

- Push test (T4, T5, T6): NOT an independent test of inertia emerging. On this line the push is exactly a steady
  drift of every wave number, q -> q + Ft (a change of gauge, exact, no approximation), and the centre moves at
  the slope of w(q). So a = F w''(q) follows directly from the frequency relation w^2 = mu^2 + sin^2 q, and
  (F/a) = gamma^3 mu = E/c^2 at rest is the second derivative of the hyperbola that was put in by hand through the
  alternating term. The run confirms that the stepper reproduces that algebra and that the lower branch stays
  nearly empty (adiabatic following); it cannot fail unless the code is wrong or F is too large. The only content
  beyond the relation is the switch-on wobble, which is itself the algebra of the two-branch cell.
- Rhythm and ripple (T7): same. Rate along the path = w - q v and ripple = q are identities for any wave packet;
  with w^2 = mu^2 + q^2 they equal mu/gamma and gamma mu v identically. Nothing emerges; the departures (q^4/6mu^2)
  are the grain showing, again from the relation.
- Contraction (T8): the kink equation is Lorentz-invariant in its smooth limit with c fixed by hand (stiffness and
  inertia both 1), so the moving kink IS the squeezed static kink exactly, and its momentum is M gamma v exactly.
  The run tests only that 20 grains is smooth enough and that the push is gentle enough. It is also a DIFFERENT
  model from T1-T7 (second order in time, real field, a sine restoring term added to hold the pattern together).
- T9: the absence of contraction for a free packet is right and for the reason given (parts not bound; the same
  push on every part keeps lab separations, as in the two-rockets problem); the factor 1.55 is ordinary spreading
  from the spread of wave numbers, again from the relation.
