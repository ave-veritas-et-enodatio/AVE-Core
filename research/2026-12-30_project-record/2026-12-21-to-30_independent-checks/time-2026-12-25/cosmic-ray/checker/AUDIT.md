# Audit: the limit on orderly voxels from the hardest cosmic ray (Q2035, Q2037, Q2038, Q2044; time.md sections 5, 8, 9)

## Answer
**Half.** The sizes 3.5e-29 m and 1e-31 m are out for 8 ties, and 3.5e-29 m is out for 24 ties, as the note says.
**The figure for iron on 8 ties does not hold.** The script lets an iron nucleus radiate as if it were one point.
Its 6 to 8e-37 m is the mere floor of the kinematics and would need a momentum transfer of 60 GeV. Real iron asks for
- 3.6 to 4.5e-35 m if one nucleon in it radiates (needs nothing beyond the ray's energy and A = 56),
- about 1.0 to 1.3e-35 m if the nucleus radiates as one (needs iron's form factor carried on past where I know it to be measured).
A Planck length is 1.6e-35 m. So "8 grips are out at a Planck length even if it was iron" is a close call and not a factor 20.
With the ray's energy one error lower (2.3e20 eV) light alone no longer excludes it (2.0 to 2.4e-35 m).
For a proton (1.2 to 1.4e-38 m), helium (1.9 to 2.3e-37) and nitrogen (2.3 to 2.8e-36) the Planck length is out.

## What I ran (all own code, before the saved scripts were opened)
own_disp.py, own_light24.py (pace on both nets, 80 and 70 digits); own_bounds.py (GRV98 LO parton densities, typed from memory,
checked by their sum rules: 2.000 u, 1.001 d, momentum 1.000; moments evolved at leading order to the net's scale);
own_table.py, own_db.py, own_coh.py (bounds, dB, whole nucleus); own_orient.py (24 ties with time along a tie, written after step 4).
Copies of fl_level.py and be_bundle.py rerun: output identical to the saved one.

## Pace, E/k - 1 (own)
| net | phase | light | simplest electron (naive = Wilson) |
|---|---|---|---|
| 8 ties, k^2, edge/face/body | -1/12, -1/16, -1/18 | the same | 4 times |
| 24 ties, k^4 per layer, time on an axis | 0, +1/240, +1/202.5 | 0, +1/640, +1/540 | 6 times the phase, 16 times light |
| 24 ties, time along a tie | the same with the OTHER SIGN | the same with the other sign | the same with the other sign |
The third row is not in the note. The computed net (second row) has no tie from a voxel to its own past. The words of the test note
("a second such net sits in the middles of the cubes, half a beat later") describe the third row; "twelve-sided cells" the second.
In the third row matter is slower than light. Sizes of all bounds stay alike within a factor 2. A quick mirror test there: the
phase loses nothing, the simplest electron still does (216 of 300 waves, down to -1 in 100). Preliminary.

## Largest tie distance allowed by the ray of 3.2e20 eV (m), nucleon as emitter
| | proton | helium | nitrogen | iron |
|---|---|---|---|---|
| 8 ties, edge to body | 1.2 to 1.4e-38 | 1.9 to 2.3e-37 | 2.3 to 2.8e-36 | 3.6 to 4.5e-35 |
| 8 ties, whole nucleus as one | - | 0.7 to 0.9e-37 | 0.7 to 0.9e-36 | 1.0 to 1.3e-35 |
| 24 ties, simplest hop, body to face | 1.4e-32 | 1.1e-31 | 0.7e-30 | 5.4 to 5.7e-30 |
| the note, 8 ties | 1.2 to 1.8e-38 | 4.6 to 5.7e-38 | - | 6.4 to 7.9e-37 |
| the note, 24 ties | 6.6e-33 | 5.3e-32 | - | 2.8e-30 |
Kinematics, 8 ties: c P^4 >= 3.375 m^2 with P and m of the emitter; the quantum takes 2/3 of the emitter's push. With P = E/A the
size grows as A^2 (3136 for iron), with a point-like nucleus as A (56). Published superposition of nucleons (Saveliev, Maccione,
Sigl, arXiv 1101.2903) has the same A^4 in the coefficient: their upper limits for helium and iron part by 4e4 = 14^4.
Quarks as partons shift the proton threshold little: <x^3> = 0.05 at 2 GeV, 0.004 to 0.006 at the net's scale (threshold 6.75 -> 7.2).
On 24 ties they set it (soft light, 1/(5 kappa)); hence the factor 2 against the note, which uses shares of a low scale.
Rate: about a meter or less near threshold (order of magnitude; Gagnon and Moore say the same), against > 1e19 m of way.
Whole nucleus at the threshold of one nucleon: 7 quanta a meter for iron. So soft-ish light by the whole nucleus does give a bound of its own,
the sharper one, as 1e19 m of way forgive a form factor squared of 1e-20 or less.

## The ray itself (opened)
Fly's Eye, astro-ph/9410067: 320 +35/-40 (stat) +-85 (syst) EeV; "does not identify the primary particle type". Amaterasu, 2311.14231:
244 +-29 +51/-76 EeV, proton and heavier nuclei not told apart. Pierre Auger 2406.06315: heavier and purer up to 1e20 eV.
So only the iron column may be used as a limit. At 1e20 eV it is ten times weaker.

## Published limits (opened)
Gagnon and Moore: E = p + K p^3, K_gamma > -1/(4e22 GeV)^2. That is 1.7 to 2.1e-38 m on 8 ties: agrees with the note for a proton.
They also write that the lower bounds on K_1 and K_gamma "apply even if the cosmic rays are nuclei", with no derivation. At full
strength this can not be: energy and push alone forbid iron to radiate above 6.4e-37 m / below that K. Not resolved further.
Auger 2112.06773: delta_gamma,2 > -1e-58 eV^-2, E^2 = p^2 + m^2 + sum delta E^(n+2), so half of it in the pace: quoted rightly. It needs a proton part
(31 in 100 above 10^18.75 eV in their scenario) and an electron left alone. With the simplest electron on 8 ties pair making is not
hindered but eased, so this limit does not carry over there. It does for matter with light's own rate (5 to 7e-36 m).

## Which size is out
| | Crab electrons alone | light of 3.7 PeV alone | ray alone, iron | ray alone, proton |
|---|---|---|---|---|
| 8 ties 3.5e-29 | out (1.35e-32) | out (4.2 to 5.1e-32) | out | out |
| 8 ties 1e-31 | out | out | out | out |
| 8 ties Planck | not | not | close call | out |
| 24 ties 3.5e-29 | not (2.45e-27) | not | out by 6, unless within 0.8 degrees of an edge (2.5e-4 of the sky) | out |
| 24 ties 1e-31 | not | not | not (helium: at the edge) | out |
| 24 ties Planck | not | not | not | not |

## Q2044
First clause: the note itself marks it failed, rightly. Own-rate electrons are slower than the slow light they give off: 2.7e-32 m by the mark of
9PC; from the highest quantum (40 MeV at 112 microgauss) 1.0e-32. Only emission is used, not acceleration. What the note leaves out: light of 3.7 PeV with
own-rate matter can not split, but it must make a pair in the air, and that costs extra push: cross-section 1/2 at 7e-32, 1/10 at 4e-31, 1/100 at 4e-30 m.
Second clause ("under 1e-36 m, even iron"): wrong, see above.
## dB: all redone and equal: 199.1, 203.2; 164.9/190.4/228.3; 223.7/257.6/308.2; 661/763/914 (three times hc/a, a choice); 367 (proton on one nucleon; iron on a nucleon 332 per nucleon).
"Hidden only below 1.4e-32 against 199 and 203": belongs to 199; 203 on an electron's scale would be 5.2e-33.
## "Without order nothing marks a rest"
Right for points strewn alike in room AND time and averaged over: the noise depends on K^2 alone. Wrong for a foam without order in room whose voxels last
(the foams of Q2041): it has a rest frame, as section 9PC itself says of "a liquid of voxels that last". And "never" is said of a sum whose books do not close at the grain.

## Faults: F1 to F8, as in the structured report.
## Verified directly: dispersions, thresholds, dB, published numbers through a page reader. Inferred: rates (order of magnitude), iron's form factor at 0.8 to 1.5 GeV (Helm shape carried on), leading-order evolution, tree-level net (loops not counted).
