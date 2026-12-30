# Audit of the "trapped" set (rerun and compare)

## Reruns
tj_contact, tj_wall, tj_chain, tj_row, tj_pair, tj_spread: all ran on copies (exit 0; 3, 60, 28, 128, 73, 46 s on one thread). No script asked for a missing file. tj_picture was left out.
All six saved JSON outputs agree field by field (cmp.py) except rounding noise: wall.hands.worst_hand 7.3e-15 -> 1.06e-14; wall.hands.speed_worst 1.39e-13 -> 1.56e-13; row.ends leaks for 27 and 29 waves 9e-20 -> 7e-19 and 1.4e-18 -> 1.1e-17 (both are zero); row.struck.kept_worst_gap 1.116e-12 -> 1.115e-12. No printed figure changes (the "7e-15 at most" reads 1.1e-14 on this run).

## Test note and commits
a012d630 (25th 23:49) and a6a68d62 (26th 00:03) are ancestors of af739792 (00:24), which is where the scripts and outputs first appear. a6a68d62 only appends section 7; no earlier line changed. The src copies of note, result, scripts and outputs equal the committed ones. Git shows the order of commits, not the order of running: "written before any script ran" cannot be checked from it.

## Faults and notes
| # | Severity | Where | What is written | What is true |
|---|---|---|---|---|
| 1 | medium | s.6 Q2248 | "on a net of 800 places 0.228, 0.139 and 0.111 against 0.228, 0.138 and 0.109" | Only after all places are shifted by a level picked as best of eleven (tj_chain.middle). Unshifted: 0.027, 0.051, 0.084. Not said. |
| 2 | medium | s.6 Q2249 (and s.8) | "One row's own leak is there at 27.0 already"; "27 do" | 27.0 is an interpolation between rows of 26 and 28 waves. A row of 27 waves has no leak at all (output: 9e-20, dB null). Shortest even row past 110.6 dB is 28 (26 gives 106.7). 27.0 also lies outside the line's "28 or 29". |
| 3 | medium | s.6 Q2247 | Line says "...and has no weight"; row says holds | The row does not judge that clause. (Nearest saved evidence: net without bumps, 0.0006 to 0.0028 of the coat.) |
| 4 | medium | s.3, s.6 Q2250 | ends hold waves that "have no hand" | No script measures the hand with the spin not turned. Saved: "spin commutes with level" 0.0 and levels on the surface. Clause not judged in the row. |
| 5 | medium | s.6 Q2255 | Line: "...and nothing more when an electron comes or goes"; holds | Scripts compute only the open-minus-closed filled levels (0.0524). The second clause is not tested or judged. |
| 6 | medium | s.2 table | "Always two flips: 300 closed rows, no odd count" | Saved counts are 0, 2, 4, 6, 8. True statement: an even number, sometimes none. |
| 7 | medium | s.5 | "Our half can not be detuned... A disturbance only moves the wave number" | Only for disturbances that keep charge. The set's own Q2252: ones that make and take pairs give it a weight (all 100; over 1/1000 of reach in 90). |
| 8 | medium | s.10 Fu and Kane | "a line between two coats whose waves have an electron's law" | Source: coats on the surface of a topological insulator; the formula E=+-[v^2q^2+D0^2 cos^2(phi/2)]^1/2 is given "For W = mu = 0". Neither condition is in the result (the test note has the surface). |
| 9 | medium | test note s.2 | "best contact shown there 0.994" (1105.5039) | 0.994 is the main text's contact. The supplement (Fig. 10 caption) lists "AC2: {0.998,0.59,0.13}". |
| 10 | low | s.5 | strong-ended ladder "has nothing under 0.383 beats" | For 28 tanks. 60 tanks: 0.3766; 600: 0.3744 (the limit a-b). |
| 11 | low | s.6 Q2248 | "r Delta coth x to 2 parts in 100,000" | Tested at r = 0.001 and 0.01 only. Same function at x=1: off 0.1% at r=0.1, 1.07% at r=0.3, 5% at r=0.6. |
| 12 | low | s.6 Q2252 | "moved by up to 0.054" | A wave number (per voxel), not a part of the reach; no unit given. |
| 13 | low | s.4 | "to 0.6 or 0.8 of its strength..., 100 to 145 GeV, never above it" | Not printed by any script. Follows as 0.59 (of the reach) and 0.83 (of the strong step) x 174.1 GeV, for a weak joint (0.3 or less); at joint 1 the output ratio is 0.43. |
| 14 | low | s.6 Q2248 | "on a net of 800 places ... in turn under 0.0003" | The in-turn case is the net of 802 places. |
| 15 | low | s.6 Q2251 | way from half a turn to none; "to 2e-13" | The saved way stops at a tenth of a half turn (0.988), not at none. Worst value is 2.4e-13. |
| 16 | low | s.5 | "That ladder has been built on a bench" | Same kind of ladder, not the same: bench coils 1 and 0.1 mH (also 0.47 and 0.1), against a step ratio of 2.45. |
| 17 | low | s.2, s.10 | "an electron is measured to be under 2.8e-19 m" | Source gives a 95% upper limit from a form-factor fit, F = 1 + Q^2 r^2/6, to LEP2 scattering. |

## Could each line have failed?
- Q2244: the levels, hardly (known formula on a fine net). "Two states" could not (spin is written in twice); counted at T=0.9 only. Charge at T=1 is left out of the script's worst figure (it is 4.6e-6, so no matter).
- Q2245: known results; a slip in code could show. 8 angles, one wave direction.
- Q2246: algebra; could not. Q2247: identity; could not.
- Q2248: known small-r result; the net check is tuned (fault 1).
- Q2249: textbook and the step ratio; could not, beyond arithmetic.
- Q2250: the 0.374 is the difference of the two steps; "one of eight points" follows from the net's algebra. Little room to fail.
- Q2251: could not. The junction coat has one strength by construction; the 300 ways were filtered to start at count 1 and end at 0, so each must cross nought.
- Q2252: first half, little room (charge kept, bulk untouched). Second half could fail and did. The "weight" is the lowest found by a search capped at 45 steps.
- Q2253: the 150 plainly closed rows could not: their matrix gives levels in +- pairs whatever the rows are (checked on a random one, 4e-15). The mirror half is not forced by the matrix form.
- Q2254: arithmetic on inputs; could not. Q2255: a number on a grid; the 0.05 floor could have failed. Q2256: could have failed.

The tally "twelve hold, one fails in its second half" matches the table's verdicts; see faults 3, 4, 5 for clauses that the table passes without judging.

## Published sources (quotes as returned by WebFetch)
- 1105.5039: "with energies +-EA(delta, tau) = +-Delta sqrt(1 - tau sin2(delta/2))"; "the lifetime of trapped quasiparticles is found to exceed 100 us"; "({tau_i} ={0.994,0.10,0.10})". Carried, except "best" (fault 9).
- 0707.1692: "For W = mu = 0 we find" the formula above; "For phi = pi the spectrum is gapless." (fault 8).
- 2602.02612: "a lattice of 10 capacitors of capacitance C = 1.0 nF"; "L2 = 0.1 mH"; "a strong response is observed at f = 511 kHz in the end node"; "a weak response at the second neighbor". Carried (theory there is 554 kHz; 511 is the measured one).
- hep-ph/0002172: "r_e < 2.8 . 10^-19 m" at 95% confidence (fault 17).
- 2312.01494: "chiral modes of opposite chirality bound to the two surfaces"; "an exponentially small but nonzero mass term from the overlap of their wave functions". Carried.
- Also opened: 1903.00515 "consistent with the observation of dispersing Majorana states"; 2101.06701 "a spin-flip time T_S = 17 us and a spin coherence time T_2E = 52 ns". Carried.

## Not checked
tj_picture and the picture; section 8 and 9 figures (the "20 waves / 30" history has no saved output); the branch's own section references (9DP, 9DT, 9HE, 9XB to 9XD etc.); Q2257 to Q2260 (not worked in this set); the other cited papers.
