# Own verdict, written before any saved script, output or result note was opened

Own code: own_net.py (periodic Delaunay net, Hodge weights, exact derivatives by complex step), rotor.py, t1.py, minlib.py + t2.py (least motion),
s3.py/s3b.py (bent foams), pairs.py, ticks.py + ticks_run.py, cubic.py, shares.py. Checks passed: V-E+F-T=0, sum C e e^T = V, zeros = N+2, crank formula against
the quadratic form, derivative against finite differences, tick formulas against smooth time.

Numbers, a = 0.8, N = 64..125, five ways to slide, hbar/(c s^2) per voxel:
- plain springs: no mean. Cost of one wall of width w: about 0.05-0.07 / w^1.5, walls lie evenly in w (5 per voxel per unit width) -> tail index 2/3 (Hill 0.65-0.69), mean over foams runs
  off (44, 32000, 8200, 4100 over 1, 5, 20, 40 foams). It runs like 0.6/sqrt(narrowest wall).
- whole lines on the wall alone: cost of a wall goes to nought as w -> 0 (as w^4 x rate^2...), cap where lam = (sum K) C/e^4 is some 0.1 to 0.5. Mean exists: 3.52 +- 0.09 (every wall corrected),
  3.49 (cut 0.2), 3.10 (0.1), 1.99 (cut 0.05: too small a cut undercounts, not converged). 1/137 doubled 2.48, halved 5.11: goes as the root of 1/alpha.
- 86 per cent sits on walls under 0.2 wide. Pairs of small walls on one triangle: joint 1.074 against 1.067 one by one: fine.
- EASIEST motion with the same mean slide: 0.288 +- 0.002 (N 125), 0.29 (N 64); plain springs give the same 0.29. Twelve times less. Small walls then carry 0.02.
  The extra speeds are only 0.5 s x rate rms. A third of the way (0.35) from even to easiest the cost equals the bending number.
- Motion that keeps the foam as it fell (pair by pair, approximate): 5.2 +- 0.3 against 3.8 on the same foams: about 1.4 times MORE.
- own bending number, whole lines: -1.85+-.08 (a .6), -1.53+-.05 (.8), -1.50+-.07 (.95) at R s^2 = 1.09; about -1.65 +- .2 at R .69.

Lines
- Q1446 holds for EVEN motion (3.5; 86 per cent). Fails for the least motion (0.29).
- Q1447 holds for even motion (0.44); 0.3 for as-fell motion; 5.3-5.9 for the easiest. So the ratio is not settled: 0.3 to 6.
- Q1448 fails for even motion: 0.41 / 0.44 / 0.60 at a = 0.6 / 0.8 / 0.95. Does not double, does not reach one.
- Q1449 holds along an axis (identity, both shares 0.028; smooth time 1.55). Along a face diagonal with equal ticks the ratio is about 0.84 (zz-nn) and 0.90 (zn): not one.
- Q1450 holds: at a tick of one voxel 4.0 (C 0.21, kappa -0.83); but the ratio passes ONE at a tick of about a quarter voxel. Depends on the measure put in for the ticks.
- Q1451 arithmetic holds for even motion: v/c-1 = -1.0e-11, 3300 times the allowed 3e-15, 11 hours. With the easiest motion +7e-12: gravity's waves come EARLY, 8 hours, 10000 times the allowed.
  No spacing up to 3.5e-29 passes: follows by scaling 1/s^2 from the one number at the top end; first passing spacing some 2e-27 m.
- What would force it: sufficient, not the only way (a net at rest matches along its axis; own terms may carry the difference; sum over kinds). Pure noise gravity: pace 0.67 c (even), 2.4 c (easiest).
