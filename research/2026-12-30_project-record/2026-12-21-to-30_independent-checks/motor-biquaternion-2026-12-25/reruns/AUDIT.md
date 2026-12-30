# Rerun audit of the "unrolled" set (port.md, framings 52/60/66)

One table. "Could fail?" means: could the computation as written have come out against the line. Severity only where there is a fault (high / medium / low).

| Item | Result of check | Could fail? | Severity | Note |
|---|---|---|---|---|
| Rerun ur_equation, ur_rows, ur_port, ur_more, ur_machine, ur_line, ur_power | all exit 0; all 7 JSON byte-identical to saved (outputs deleted in the copy first) | - | - | ur_mknote.py and picture left out. Logs in WORK/*.log |
| Rerun motor_biquaternion.py, power_triangle.py (extra) | stdout identical to the saved txt | - | - | motor script item 5 (0.98 0.88 0.68) is a printed literal, not computed |
| Frozen quotes, Q2200-Q2217 (18) | all word for word as preregs/port.md | - | - | section 11 has no "Frozen" quotes |
| Headline figures of sections 1,2,4,5,6,8,11 | no printed figure found that differs from its saved output | - | - | exceptions below are untraced or wording |
| Q2200 | holds | no: scalar slot of a pure vector is zero by construction | low | "up to 3.0 for currents of size one": currents are rng.normal (typical size one, not size one). Unit-size phase currents cannot give 3.0. Kirchhoff clause not computed |
| Q2201 | holds | no (linear algebra) | low | "to 1e-15": there_and_back 9e-16, but power_kept is 1.8e-14 (absolute) |
| Q2202 | 3e-15, -1/+1, 0.53, 40/109 deg trace | no (standard) | - | |
| Q2203 | 7 tried, 4 let through trace | no (standard; a miscount could show) | - | |
| Q2204 | 4e-15 traces | no (standard boost) | - | |
| Q2205 | 5e-7, 0.0055, 0.4 trace | no (algebra) | - | |
| Q2206 | holds | no | - | "tie of nought" is the overlap of [1,0] and [0,1] |
| Q2207 | 2e-15, 50 cycles, 4e-11 trace (more.json) | barely: coupled-mode result, only a set-up slip could show | - | |
| Q2208 | holds | no | - | |
| Q2209 | first two clauses computed | no | medium | "A lone half has no weight" has no computation: rows.json lone_half_at_no_momentum is the typed constant 0.0 in ur_rows.py |
| Q2210 | 2, 1/2, 1.25 trace | no | low | "Both halves share one wavelength" is not computed. "Twice as strong / half as strong" (sections 1, 4) is true of field strength E+-pc (energy per half), not of the shares of one electron (0.5 to 0.8 and 0.2, i.e. 1.6 and 0.4); section 2 item 3 says so, sections 1 and 4 do not |
| Q2211 | 7e-15 traces | no | - | |
| Q2212 | 0.8509, 1e-7, M/sinh M trace | yes (numeric, 1 per cent), though the factor was known by hand | - | |
| Q2213 | 1e-15, 60-120 per cent trace | no (standard Dirac/Lanczos; a sign slip could) | - | |
| Q2214 | 0.72/0.21, 1.4/0.43, 46,656, 0.092, 0.6/2.2/18 trace; verdict fails | yes, and did | medium | Long-wave clause says "to 1 per cent": one level is 1.44 per cent off at miss 0.01 (port.json worst). Counted as passed on the half-distance (0.72). On a strict reading two clauses fail at that miss, not one (holds at 0.003). Numbers are disclosed |
| Q2215 | 7e-5, 41 places, 2.34 trace | weakly (hand formula could be wrong) | medium | Clause "real part on one kind of voxel, imaginary part on the other" is not tested: ur_port.py only shows which two slots hold the levels -w0 and +w0 at rest; no real or imaginary part is taken. Marked Holds whole |
| Q2216 | 0.8006, 0.1994, 0.799, 0.451, chances, 0.003 per cent trace | a little (numeric check of Landau-Zener) | low | "5e-15" is the 20,000-step gap; the 80,000-step gap is 2.2e-14 (both inside the 1e-9 asked). 0.003 per cent is for the K=120 run (K=60: 0.023 at 0.3) |
| Q2217 | 4 and 8 | no | low | "of them that keep the strength" is a copy of the first count, color_needs is a typed 8; the weak-force and gravity clauses are statements, not computed |
| Q2218 | 1e-14 traces | no (identity) | - | |
| Q2219 | 3e-14, 53.1 deg, 3:1 trace | no (identity) | - | |
| Q2220 | 2e-11 traces; verdict "Holds" | flow formula: no in substance; "other axis" is the same array shifted a quarter beat | medium | Fixed line says the reactive part "goes round between the axes". The result note itself says nothing passes from one axis to the other. That clause is false, yet marked Holds (Q2214 was marked Fails for one clause). "All eight hold" (section 1) rests on this |
| Q2221 | angles, 1e-4, 0.7 per cent, lone-half shares trace | yes for the load angle (numeric); "nought at steady speed" no (real eigenvectors) | medium | "In my first run ... up to 10 per cent low": no saved output or script of that run |
| Q2222 | 199 dB, 2.5e-20 trace | no | - | |
| Q2223 | holds | no | - | |
| Q2224 | keV table traces | no | - | |
| Q2225 | 2e-15 traces | no | - | |
| Section 2 / title / framing 60: "speed is an ideal transformer" | numbers right | - | medium | True only if the forward wave is renamed volts and the backward wave amps. With volts and amps as on a line (V=f+b, ZI=f-b) the 0.6c map is V' = 1.061 V + 0.354 ZI (and likewise for ZI): a mixing, not a turns ratio. And the sum of the two strengths goes 2 to 2.5, so it is not a lossless part between the two waves. Neither text says a real transformer cannot do this (framing 60 says "in EE words" and that a transformer only passes energy on). "Turns ratios multiply" is shown only for boosts along one line, which is not said |
| Framing 66: "power factor is speed over light's" | numbers right | - | medium | Omits port.md section 11 item 2: a meter reading V=f+b, I=f-b sees volts and amps in step (power factor 1, SWR 3 at 0.6c). The v/c angle needs V=(f+jb)/sqrt2, ZI=(f-jb)/sqrt2 |
| Framing 66: plus/minus voxels as lagging and leading loads | - | - | low | Stated as fact; port.md says "by head, not worked", for long waves, at the price of a slower line |
| Framing 52: single-phase motor | 2.47e20, 1.24e20, 1e-16 trace | - | low | Does not say that the electron's halves do not counter-rotate (port.md Q2206 says "spinning" must read "running") |
| Framing 60: "the scalar part is the charge itself" | - | - | low | Not in any listed output; sits beside "three phases always give a scalar of zero" without saying which scalar |
| Section 8: 50 milliohm, "about nine tenths" heat by 9.5 ms | 9.5 ms traces (more.json bench) | - | medium | 50 milliohm and nine tenths are in no script or output. By hand 1-exp(-Rt/L) = 0.89 to 0.91, so the arithmetic is right |
| Section 6: "Section 9YA has 7e-32 m" | not checked | - | - | section 9YA not found in the trees I could read |
