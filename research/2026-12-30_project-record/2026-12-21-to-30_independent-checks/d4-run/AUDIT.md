# Audit, derivation 4 run part (key d4-run)

## Outcome
The frozen verdict (LOCK CANDIDATE STANDS, by the letter) and the RESULT's own reservation (the two passing states are linearly unstable, slowly tipping) are both reproduced by an independent stepper. Ring loss, full-spring tipping and the leaking control likewise. Weak points are supporting statements (D1 to D7).

## Verified directly (own code: own/st.c, own/own.py; own_verdict.md written before saved code/outputs/RESULT were opened)
- Own srs net (512 spheres), own ring search and sign-pattern search: unique patterns at w^2=1/4 and 1/2; band top^2 1.1428 on this block.
- All frozen cases at frozen parameters (own/all.txt), 10 turning cases also at half step, 3^3 block for five of them (own/ex_m3.txt).
- T1-T3 pass only for slide-only 3 and 6: E300/E100 1.00024, 0.99999; tilt 0.0027 (saved run 0.0006; same growth, different round-off seed), 3e-12.
- Linearised tangent map about the frozen turning states (own/fl.txt, own/ex.txt), a method the RESULT did not use: growth 0.186/0.13/0.086 (full 3/5/10), 0.071/0.034/0.012 (slide 1.5/3/6) per unit time; saved fits 0.190/0.131/0.087, 0.071/0.034/0.012. Full-spring growth is the same with neighbours held (0.181/0.128/0.087); slide-only growth with neighbours held is only algebraic (tends to zero), so there the free neighbours cause it. Without the wall, slide 6 grows faster (0.018-0.020).
- Q1 fails in all 16 (0.0047 to 0.445), each ratio agreeing with the saved one to 3 digits or better. T4: 2.9e-4 left.
- Wall-removal leak rates of RESULT section 3 reproduced (own/leak.txt).
- V2 excursion 1.873e-5, second order in the step.
## Inferred only (rerun or reading)
- Unmodified reruns: see rerun/cmp.txt; all completed samples are bit-identical apart from run time.
- Reading of d4r.py: velocity Verlet, exact rotation, wall damping applied as an exact exponential after each step; energy check sampled every 20 steps including energy removed; no case dropped, no non-empty .err file. Saved helper outputs reproduce d4r_out.txt (only path repointed from /tmp/calc in h_*.py; file order differs).
- All 16 ring rows (7 numbers each) match runs/*.json by script (rerun/chk.py); turning, tip and repeat tables read against d4r_out.txt. Appendix scripts equal the saved files.
- The added 0.001 rad ring cases were NOT rerun (not frozen); only read.
- Extra reruns of saved code, resolution/block only: slide-only 1.5 at half step and in 3^3 (rerun/extra_1.5_*.json).
## Discrepancies
- D1 (medium) "The exact confined vibration is a property of the rolling reading alone" goes beyond the run: only one starting shape (the linear pattern, at rest) at finite amplitude was tried. An amplitude-dressed solution was not excluded. Also 0.001 rad did hold for 200 periods.
- D2 (medium) Slide-only 1.5: ratio 0.866, and "T1 holds", are not converged. Same frozen parameters give 0.937 (own), 0.941 (own, half step), 0.879 (saved code, half step), 0.733 (saved code, 3^3), and in own 3^3 the sphere reverses at turn 220. T2 and T3 fail every time, so the overall result is unaffected. RESULT gives no caveat, and section 6 says verdicts do not change with step or block though this case was not repeated.
- D3 (low) "between one and two times the top of the band did leak, at about 0.1 per cent per turn": true of slide 1.5 (1.3); full 3, at 1.9, loses 0.015 per cent. The section 3 table shows it.
- D4 (low) The turn at which a state tips (59/124/278; lines to 357, 1330) is set by round-off seed: own code gives 60/120/270. Quoted without that caveat, though the text says growth starts from rounding.
- D5 (low) V1 passes only because it was stopped at 20 turns, a choice section 2 does not state (section 4 does). Own V1 tips at turn 29.5 and reverses at 32, so a longer V1 would fail.
- D6 (low) "In every turning case" the tip grows steadily: four of ten cases (1.7, 2, 0.5, 0.8) reversed within 1.3 turns and show no such thing.
- D7 (low) batch4.txt holds 13 lines; the 14th case (slide-only 3, 3^3) is in runs/ and in d4r_out.txt only.
## Beyond the frozen read-outs
Tip growth (A4), A1-A3, A5 are marked "added"; the two-wave reading, 3/8 remark and drift explanation are marked as own readings.
