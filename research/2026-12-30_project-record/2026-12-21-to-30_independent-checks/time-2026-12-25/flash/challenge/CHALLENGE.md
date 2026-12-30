# Challenge of the check of the flash test

Aim: to refute the answer, FL1 to FL8, FF-C1, FF-C2 and NEXT. Scripts beside this file; copies of saved scripts in rerun/. The engine was not touched and nothing was written outside this folder. Paper 2512.22072 was read only through WebFetch conversions (v1, v2, v3; three readings agree on the formulas).

## Main findings
1. **The missing control holds up, and is stronger than the check said** (ctrl.py, lines.py, same.py). Count the spacing of the eight-tie net as the note counts it for foams (cells met by a cut: 1.697 per unit, spacing 0.838):

| | R at .67 | half at | R(10) | looks 0,1/2 | 1/4,3/4 | 1/2,1 | energy by the books |
|---|---|---|---|---|---|---|---|
| author's foams | .978 | 3.3 | .012-.016 | -9.7 % | -2.6 % | +0.8 % | .35 .86 1.08 .99 |
| eight-tie net in cells, all shifts and directions | .974 | 3.27 | .012 | -10.3 % | -2.1 % | +1.8 % | .34 .88 1.07 .89 |
| the same, spacing 1 | .981 | 3.90 | .039 | -10.1 % | +0.5 % | -1.0 % | .42 1.00 .96 1.05 |
| net at rest, shifts in time only (edge) | | | | -8.65 % | +6.9 % | -8.65 % | .50 1.03 .50 1.03 |
| smooth vacuum, ball mean | .955 | 2.54 | .0004 | -9.6 % | -3.6 % | -0.3 % | .26 .72 .97 1.00 |
| smooth vacuum in even 4D cells | | | | -7.5 % | -1.8 % | -0.4 % | .29 .64 .75 .78 |

   The net's books close at every beat (-2e-16), yet it meets Q2029 and Q2030 word for word. By head: at rest C(t) is linear between beats, so C(0)C(1)-C(1/2)^2 = -(C0-C1)^2/4.
2. **The paper is no way out as it stands** (gant.py). Theorem 4.3 flips label time AND the first coordinate, and claims <Theta F F> >= 0 for every bounded F on the later labels. Take F = first coordinate of an edge inside the first later slice. By rotation symmetry <Theta F F> = -<e(0).e(1)>/2, under nought because neighboring edges are nearly parallel. On its own minimal action (hard walls, exact sampling of 2x2 and 2x3 patches): -0.362 +- 0.002 and -0.379 +- 0.002; with the orientation held fixed -0.25 and -0.31. The gap in the proof: it writes |Psi(w0)|^2 where conj(Psi(Theta w0)) Psi(w0) stands. The same step would prove positivity for two spins that want to be opposite (-0.76). A cure (rotation-invariant F only, or no flip of the coordinate) is not excluded. Even then the rotation acts on the coordinates as an inner symmetry that commutes with the step in label time; it is not shown to give boosts, and nothing is claimed by place.
3. **The rule itself is right in its own setting.** Field held over the cells, any even strewing, any even weighing: the noise at a point is finite, so Kallen-Lehmann with weights above nought is impossible. Clustered strewings do not help there. The check's path example escapes only by reading point marks, whose noise at a point is not finite: no grain in the note's sense.
4. **A new fault: the weighed foams of Q2032 were drawn from the wrong chances** (weigh.py). In fl_two.py the small move is `p[rng.integers(N)] = p[rng.integers(N)] + step`: two draws, so point i is put beside a random OTHER point j, with no correction factor. With the weight switched off this chain does not give an even strewing: nearest neighbor .427 instead of .500, half of R at 2.79 instead of 2.96. Right answer two ways: 6,292 independent foams reweighted 2.96 -> 3.13 (worth 1,684 foams), a fair chain 3.10. So weighing moves the half point UP by some 5 to 6 in 100; the note prints it going down, 3.1 -> 2.9. The line (within 30 in 100) still holds. The check wrote "Same" and overlooked the direction.
5. **Row 3 fails in the author's own 4D foams too** (looks.py, rerun/four_more.py): looks 1/2, 3/4, 1 at wave 2.02: -0.22 % (8 of 8); wave 3.01: -1.2 % (8 of 8). Evened foams, wave 2.04, looks 3/4 and 5/4: -0.55 % (12 of 12). Wave 0.67 AT the cut: -4.1 % (8 of 8).

## The rest
- **FL3.** Mirrored foams pass exactly (mirr.py: -2e-15 to -4e-14, and by place too, +0.002 to +0.010). But positivity is always asked of the whole sum and never of one sample, and the living page (9PC) says the strewing is summed over. So testing the mean is right; reading a failure BY PLACE as a loss is what is wrong. A mirrored foam marks its own cut, so such foams cannot make up an even vacuum.
- **FL6.** Signs confirmed (post24.py): +1/240, +2/405, +1/40, +4/135 in the script's posture, all reversed with a tie to the own past. Lowest bad level 1.956 against 2.412, both per tied distance over root two, which is the note's definition of a layer. Per REAL layer of the second posture it is 1.706, again under 2. flash.md section 3 mixes both postures in one definition.
- **FL7.** The two texts do not define the electron; the living page says "On six ports with Wilson's tie" for question 252. A fuller search gives 1.700 for r = root 2 and 1.099 for r = 2, not 1.79 and 1.15 (those were grid values).
- **FL8.** flash.md section 4 does say "A grain has to make R fall" and "A rule that no foam can get round". The result note does not repeat it. The figures themselves were open.
- **FF-C1.** Wrong in two points: the rule holds for interacting fields, and for weighed as well as frozen averages. Right: it needs exact symmetry at the grain and asking by place. That causal sets "lose nothing" is not shown; no full quantum rule for them was found in what I read.
- **FF-C2.** True. The note says "in the sum" and 9PC says "A flash is no film. These are counts in the sum"; title and section 1 do not.
- **"As low as minus 10 in 100"** belongs to one wave and one pair of looks. Wave 3, looks 0, 1/2, 1: -12.5 % (strewn), -13.6 % (evened).

## Not settled
The foam read at its flashes, without cells (point.py: my noise is larger than the effect; the check's -7.4 % in 3D was not redone). The proofs on non-local fields (1803.08827, 1803.08843: abstracts and summaries only). Whether a repaired version of theorem 4.3 holds. Q2035, Q2037 and the cosmic-ray limits.
