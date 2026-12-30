# Does light's noise "weaken gravity" for voxels finer than 2.4 to 4.7 Planck lengths?

Independent check, own calculation first, the note read afterwards. Hypothesis level. No engine, nothing stepped in time, nothing outside this folder written.
Own scripts in `own/`, outputs in `out/`, copies of the note's scripts in `rerun/`.
"Noise" is the zero-point energy of the waves. s is the spacing, one voxel per s^3. lP is Planck's length, 1.616e-35 m.

## Short answer

1. The number C is right. My own code (Bloch sums on the body-centered foam, sizes from the Delaunay tetrahedra) gives 0.1196 slantwise and 0.4441 along the cube. The note has 0.119 and 0.443.
2. The sentence drawn from it does not hold. The noise adds to the term for sliding only. That term is nought around a body at rest, so the pull of a body at rest does not change at any spacing.
3. What changes is dragging (weaker), gravity's waves (slower) and what a moving body feels (a preferred frame).
4. A noise larger than the measured term excludes nothing by itself. Only the sum is measured. It excludes the spacing only if one also demands that gravity's own law has a positive term of its own.
5. The sharp test is the speed of gravity's waves, and it bites at far *larger* spacings. If the noise adds nothing to the term for bent space, GW170817 asks for s above 5e-28 to 1e-27 m for light alone. That lies above the 3.5e-29 m that cosmic rays leave. Nothing would be left.
6. The way out is that the noise, or gravity's own law, makes up for it in the bent-space term, to 1 part in 200 to 800 at 3.5e-29 m, 1 in 3e7 to 1e8 at 1e-31 m, 1 in 1e15 at a Planck length. Nothing I know of on a net with a state of rest does that by itself. On the ordered foam I find the bent-space share with the *opposite* sign.

## 1. Which term, and the normalization (standard)

L per volume = c^2/(16 pi G) (E_ij E_ij - E^2) + c^4/(16 pi G) R3 (lapse 1; E_ij is the rate at which the drift and the change of the spatial metric slide space).
At "shear rate 1, each of two axes by a half", E_ij E_ij = 1/2, so L = (1/2) c^2/(16 pi G).
The note's C is an *inertia*: cost = (1/2) C (hbar/(c s^2)) e^2. So both sides carry the same half, and C hbar/(c s^2) stands against c^2/(16 pi G). **The comparison is right**, and s = sqrt(16 pi C) lP = 2.45 and 4.72 lP. (Written without the half, as "cost C e^2 hbar/(c s^2)", the words are off by 2 on both sides alike.)
Share: d = 16 pi C lP^2/s^2.

A body at rest has E_ij = 0 everywhere. The added term is quadratic in E_ij and drops out of all field equations there. Mass, pull, light bending, clocks: unchanged.
What does change, for a share d > 0 of the sliding term and nothing else:
- frame dragging goes as 1/(1+d): weaker;
- gravity's waves: speed^2 = c^2 (1+d')/(1+d): slower, d' being the share of the bent-space term;
- bodies that move through the net's state of rest feel it: alpha_1, alpha_2 of order d.
Only if *all* terms grew alike (d' = d, and the lapse term with them) would the pull go down by 1/(1+d). But then that is just what we call G. No measurement could show it.

## 2. Own numbers for C, signs, and whether kinds can cancel

| what | C (inertia) |
|---|---|
| own net code, body-centered foam, slant / cube | 0.1196 / 0.4441 |
| swelling | 0 |
| smooth vacuum, ball of wave numbers, 2 waves a voxel | 0.0385 |
| the same with the net's own 6 waves a voxel | 0.080 |
| foams without order, plain formula (note's own 20 foams, their code) | median 33 to 39, mean 240 to 520, largest 5,100 |

**Always positive?** Yes, as long as the energy of the net depends on its shape and not on the rate itself: the cost is a sum of squares over positive energies. Checked in the smooth case, per wave vector (units e_ij e_ij/k): scalar 1/120, two-component spinor 1/40, light 1/10, and never under nought in 20,000 directions. So kinds *add*, as 1 : 3 : 12.
**The heat-kernel counting has other signs:** plain scalar +1, two-component spinor +1, vector -4. All known kinds: 4 + 45 - 48 = +1, close to a cancellation. Light alone would *lower* 1/G. (Coefficients worked by me from the standard formulas; I could not open a page that prints them.)
**Why the two differ:** the sum runs up to the cut-off as the square, so its value *is* the cut-off. A Lorentz-invariant cut-off takes away heavy states with negative weight, and a sum of squares minus something can have either sign. A net only has honest states, so its sum is positive. The price is that a net has a state of rest, and then nothing ties the sliding term to the bent-space term. A term that depends on the rate itself (a scalar with a curvature coupling) could also change the sign; no such term is on this net.

**Foams without order have no mean C.** When a three-sided wall closes at width x, its cost by the plain formula goes as x^(-3/2). I sheared foams toward such a closing: 1,657 to 52,273 as the shear left goes from 1e-4 to 1e-5, a factor 31.5 = 10^1.5 (`out/tail_path.txt`). The chance of width x is even near nought, so the mean runs off. The author knew it: the script replaces small walls by single walls with whole lines and with 1/137 put in. The figure "some 13" is the median with that rule. The note does not say so.

## 3. Gravity's waves

GW170817: -3e-15 <= (v_gw - c)/c <= +7e-16. With (v_gw - c)/c = (d' - d)/2: **-1.4e-15 <= d - d' <= 6e-15.**

| noise | equal to gravity's term at | smallest s if d' = 0 | needed match of d' to d at 3.5e-29 m | at 1e-31 m | at lP |
|---|---|---|---|---|---|
| light, slant | 2.45 lP | 5.1e-28 m | 1 part in 210 | 1 in 2.6e7 | 1 in 1e15 |
| light, cube | 4.72 lP | 9.9e-28 m | 1 in 790 | 1 in 1e8 | 1 in 3.7e15 |
| all known kinds, tie 1 | 9.9 to 17 lP | 2.1e-27 to 3.6e-27 m | 1 in 3,500 to 10,000 | 1 in 4e8 to 1.3e9 | 1 in 1.6e16 to 5e16 |
| all known kinds, tie 0.3 | 21 to 24 lP | 4.4e-27 to 5.1e-27 m | 1 in 16,000 to 21,000 | 1 in 2e9 to 2.6e9 | 1 in 7e16 to 1e17 |

All these smallest spacings lie *above* 3.5e-29 m, by 15 to 150 times. And the needed match gets *harder* the finer the voxels are, as 1/s^2.
Moore and Nelson (cosmic rays that would shed gravity's waves) allow c - v_gw < 2e-15 c for galactic and 2e-19 c for far sources. That is as sharp and up to 1e4 times sharper, but only if the particles themselves run at light's pace that closely, which on a net is not given.

**The bent-space share d'.**
(a) Smooth vacuum, light, cut-off K in the frame at rest. The number of light waves in bent space is k^2/pi^2 - R/(6 pi^2) per volume and wave number (checked by head on the three-sphere). Cut at a fixed K: d' = +(5/3) d. Cut at a fixed *number* of waves, as on a net: d' = -(5/3) d. So size like d, sign by the cut-off.
(b) On the body-centered foam (`own/ttwave3.py`): I gave the net the lengths of a space that is bent by a standing transverse wave, took the walls and seams from the tetrahedra with those lengths, and read the zero-point energy to the second power of the wave number. In the same units as C: slant -0.545 (-0.81 at fixed room), cube -0.17 (-0.69 at fixed room). So d' is about -0.4 to -7 times d: *wrong sign*, and d - d' is 1.4 to 7.7 times d.
*Limits of (b):* one direction of the wave, an ordered net, and "a voxel's size in a bent space" can be fixed in more than one way; the two columns show how much that matters. It is an estimate and not a prediction for a liquid foam. What it does show is that nothing on this net makes d' = d, to say nothing of a part in a thousand.
**If all of gravity were this noise** (own law nought), the speed squared of its waves would be d'/d times c^2: negative in (b), at best 5/3 in (a). So "voxels at 2.4 to 4.7 lP and gravity is light's noise" is out on the ordered foam.

**Naturalness.** Collins, Perez, Sudarsky, Urrutia and Vucetich (2004): a cut-off with a state of rest feeds down to low energies at the per cent level, unless bare numbers are tuned. Here the same argument holds in its purest form, for both terms are pure cut-off. Nesterov and Solodukhin (2010) find just this for noise-made gravity: without Lorentz symmetry the terms for sliding and for bent space are no longer tied.
Against it: Gambini, Rastgoo and Pullin (2011), answered by Polchinski (2011): equal steps in *Euclidean* time do protect the balance, but that is not a net with a state of rest. Exact supersymmetry above a low scale protects matter. Belenchia, Gambassi and Liberati (2016): it is suppressed if the theory is cut off far below the scale of the breaking. Here the net is both. The one project option that would help is voxels as flashes strewn alike in space *and* time: no state of rest, hence d' = d by symmetry; but then there is no drift either.

## 4. Preferred frame

With beta = d' - d and lambda = d/3 - d' (khronometric names), d' = 0 and no lapse term: alpha_1 = -8 d, alpha_2 = -4 d.
Pulsars: |alpha_1| < about 4e-5, so d < 5e-6, s > 1.8e-32 to 3.4e-32 m. |alpha_2| < 1.6e-9, so d < 4e-10, s > 2.0e-30 to 3.8e-30 m.
That says *less* than step 3 by 7e4 in d and by 260 in s. It is met at 3.5e-29 m and broken at 1e-31 m by 390 to 1,460 times.
Two cautions. The mapping takes the drift to have no whirl; for voxels with whirl it is the Einstein-aether theory with the same speed law and other alphas of like size. And with d' = 0 the noise alone gives lambda + beta = -2d/3 < 0, which is the unstable sign for the scalar mode; gravity's own law has to mend that. So the alphas are sizes only.

## 5. Excluded, or only a setting?

- **Strictly excluded by a noise larger than the whole:** nothing. Measured = own + noise. The remainder is then negative. A negative remainder is no contradiction, since no measurement sees it alone.
- **Excluded if one adds a demand:** if gravity's own law must have a sliding term of nought or more (a medium with honest inertia), then s >= 2.45 to 4.72 lP for light and 10 to 24 lP for all known kinds. The step is sound, because the noise is never negative on such a net. But it is a demand on the model, and it concerns the sliding term, not the pull.
- **Excluded if d' = 0 and the own law runs at light's pace:** every spacing under 5e-28 to 1e-27 m, so everything that cosmic rays leave.
- **Not excluded, but a setting to 1 part in 200 and finer:** all spacings, if own law and noise together are tuned to one speed.

## 6. The note itself

Rerun of `wh_light.py` on a copy: all figures come out the same (0.443, 0.119; 4.72, 2.44; 4.75e-12, 1.27e-12; long waves 0.4432, 0.1194; foams as they fell 13.6, 12.9). The code computes the textbook formula, and my own code, which shares nothing with it, agrees to 0.7 per cent slantwise (0.1196 against 0.1188 on 432 bubbles, 0.1194 by long waves) and 0.2 along the cube.

**Q1735** holds in its first half and fails in its size for the cube, as the note says. The noughts could not have failed. The sizes could, and one did.
**Q1736** fails in one figure, as the note says. The arithmetic is right.

### Faults

- **GV-1 (high).** The claim "light's noise would make voxels finer than some 2.4 to 4.7 Planck lengths weaken gravity, so they are excluded from below". Not the pull but the sliding term; and larger than the measured whole is no exclusion. The note does not say this sentence; it says "as large as".
- **GV-2 (high).** The window drawn from it, open from a few Planck lengths up to the cosmic-ray limit. The same number C, held against the speed of gravity's waves, bites at 5e-28 to 1e-27 m. Unless d' = d to 1 part in 200 to 800 or finer, there is no window; and its lower end is not at Planck's length.
- **GV-3 (medium).** The note gives "a millionth of a millionth of gravity's own" at 3.5e-29 m and leaves it at that. It is 210 to 790 times what GW170817 allows for an uncompensated share. The note names the missing swelling part, but not the missing bent-space part, and not the test.
- **GV-4 (medium).** "10 to 17 Planck lengths" with all known kinds holds for a second tie of 1 only. The note does not say so there, and its own section 5 finds that the good order runs away from 0.7 on. Where the order holds I get, with its code: tie 0.6: 12.5 to 18.5; 0.5: 14 to 19.5; 0.3: 21 to 24; 0.1: 41 to 60.
- **GV-5 (medium).** "Some 13 for light alone on foams as they fell" is a median after small walls were taken out and put back with whole lines and 1/137 put in; 80 to 87 per cent of it sits on those walls. The plain formula used elsewhere gives a median of 41 to 44 Planck lengths on the same 20 foams and has no mean. The script says so, the note does not.
- **GV-6 (low).** "The kind of inertia gravity's own law gives to space (Sakharov)": the noise lacks the swelling part (said), is not alike in all directions on this net, 0.12 against 0.44 (said), and in the usual counting light's share of 1/G has the other sign (not said).
- **GV-7 (low).** Test note, line 100: the formula is put in words as "times the energy to that state". It has to be "over". The code is right.

## 7. For the next steps

- Do not write a lower limit of a few Planck lengths into any table as measured. Write: "a demand on the model".
- The open sum is d'. Until it is worked for a foam that flows, the honest line is: *on a net with a state of rest, light's noise asks gravity's own law to be set to 1 part in 200 or finer, and to finer parts for finer voxels.*
- An ordered foam that keeps its pattern also resists a *standing* shear, by 4.3 and 8.5 hbar c/s^4 (at each of two axes by a half, times the square of the shear). At 3.5e-29 m that would give gravity's waves a lowest pace of about 1e32 a second. So the pattern has to give way freely, or there are no slow waves of gravity at all.
- C on a foam that flows is not a number yet: closing walls dominate it, and there the formula for slow changes ends.

## 8. Opened and not opened

Opened (by a reader tool, partly as text with garbled signs): arXiv 1710.05834, hep-ph/0106220, 1811.07786 (which prints the GW170817 range with signs, the speeds and the alphas), 1307.2552, 1209.4503, gr-qc/0403053, 1106.6346, 1601.06700, 1007.1246.
could_not_open in the part needed: hep-th/9506066 (signs for spinors and vectors), gr-qc/0204062 (regulator remarks). 1106.1417 was not opened; I rely on Polchinski's account of it.
Not checked: d' on a foam without order or in other directions; the noise of the lapse term; the electron's sea by own code (only by the note's code); 3.5e-29 m itself.
