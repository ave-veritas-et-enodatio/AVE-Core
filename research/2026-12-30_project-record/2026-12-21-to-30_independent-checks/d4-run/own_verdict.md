# Own verdicts, written BEFORE opening saved scripts, saved outputs or RESULT
Own code: own/st.c, own/own.py (own net, own ring-pattern search, own Verlet, own linearised tangent map). Outputs: own/all.txt, fl.txt, ex.txt, ex_m3.txt. 512 spheres, frozen parameters, all 27 frozen cases plus repeats.
Splitting choice of mine: wall damping as exact exponential half-kicks outside the Verlet kick.

## What the tests can and cannot show
- The T start is exactly three-fold symmetric about the turning axis (site symmetry of srs), so tipping is forbidden except through round-off. T3 (and hence T1) measure how long round-off (1e-16) takes to grow, not whether the motion is stable. A PASS of T3 is therefore not evidence of stability; it depends on machine arithmetic.
- Linear growth about the frozen turning states, all free: full 3/5/10: 0.19/0.13/0.087 per unit time (tips within the run). Slide-only 1.5/3/6: 0.071/0.034/0.012 per unit time, constant over windows, exponential, same at dt/2. So BOTH slide-only survivors are linearly unstable to tipping. With neighbours held the slide-only growth decays to zero (neutral), so the instability comes from the free neighbours.
- E=3 slide-only reaches tilt 0.002-0.003 at turn 300 and is still growing e-fold per 29 time units (11 turns): would exceed 0.1 rad some 40 turns after the frozen stop.
- T2 and Q1 are ratios of late to earlier energy; early loss (before turn 100 / period 50) is invisible to them. T4 is an end reading.
## Expected (from my stepper)
- V1 1.45681 at dt .01 (rel 1.35e-5), but the held sphere itself tips at turn ~29.5 from round-off, so V1 only holds if averaged earlier.
- V2: largest energy excursion 1.87e-5 at dt .01 (above 1e-5); end-to-end 1.3e-6; scales as dt^2. Pass depends on which reading.
- Full: 1.7, 2 stop at 0.50, 1.28 turns; 3, 5, 10 tip and stop at about 60, 121, 270 turns. T1 fail, T3 fail for 3-10.
- Slide: .5,.8 stop at .49,.62; 1.5 tips at ~turn 100-107, T2 .937-.941 fail, T1 chaotic (3^3 block stops at 220); 3 and 6 pass T1-T3 (T2 1.0002, 1.0000).
- T4 pass: 2.9e-4 left. Q1 fails in all 16 (max 0.445), including 0.1 rad.
- Frozen rule as written: LOCK CANDIDATE STANDS (slide-only 3 and 6). My physical reading: not a stable lock; it stands only because the start is perfectly symmetric.
