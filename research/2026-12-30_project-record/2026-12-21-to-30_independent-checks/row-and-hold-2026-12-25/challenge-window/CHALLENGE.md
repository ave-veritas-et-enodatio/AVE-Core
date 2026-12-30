# Challenge of the window check (own code: ch_*.py, outputs *.out; copies of the saved scripts in rerun/ give the saved outputs exactly)

## What I could not break
- Ramp numbers. An ODE solver (not products of exponentials) gives the same losses to 2 or 3 digits: 1.95e-8 (0 to 0.09), 4.0e-5 (-0.4 to 0.4), 5.9e-2 (0 to 0.8), 0.28 (-0.8 to 0.8) at 100 beats with the saved glide; straight 0 to 0.8 needs just under 4000 beats.
- Caps, shares, matches, sizes: all come out again (ch_arith.out).
- A swap leaves the even wave alone: identity (areas add to nought, the tie sees differences); also Q1430 (52 nets) and 9WB (355 contacts gone, 383 new).
- One voxel moved by d is felt as an even shift of d over the number of voxels (0.8 on one of 64 acts as 0.0127, d/V = 0.0125).
- 0.0015 and 0.08 to 0.21 of a voxel's share pushed out of the light wave.
- Published: 0.06 to 3.7 PeV is light of Cygnus X-3 (arXiv 2512.16638); 2.3 PeV electrons in the Crab (IHEP page); -3e-15 to 7e-16 (arXiv 1710.05834); 6.6e28 yr is for a decay into a neutrino and a photon (arXiv 1509.01223).

## Where the check goes too far or is wrong
1. "370 beats end to end (Gaussian-smooth)". Sigma 31 is right, but 370 is a cut at 6 sigma. The cut itself loses 1.9e-21, 50 powers of ten over the allowed 2e-71. A cut Gaussian needs about 800 beats end to end.
2. "Each zero (slow swaps) within 0.89". That is the one-site toy. On a net with zeros strewn at +1.2 and -1.2 and held still the light level stays (0.006 to 0.021, next level 0.11 to 0.22; 12 draws of 64 voxels, 6 places; with 10 places 0.003 to 0.004). What counts is the mean, plus no large patch far out of reach. Limits: cubic, small, a few draws.
3. "Fast swaps are the harmless ones". In the toy the weight was asked against the light wave of the average zero. Asked against the best single wave it is over 0.99 at every pace for 0 and 0.8. So for zeros in reach the pace does not matter at all; only out of reach fast is better.
4. Events. The check lets each voxel swap once in N beats for real. The author's own script has another figure: the slide round the turning Earth asks one swap a voxel in 8.5e49 beats. If only those are real, one swap may lose 4.8e-24, not 5.6e-74 N. For a shift of 0.09 the saved glide then has to take 4.6e4 beats, a Gaussian about 45 beats for its middle 80 per cent. Kicks in the light band ask for 1e5 to 5e7 beats. 100 beats is still too few, but the lower end is not 1e16.
5. A thrown electron is not a decayed one. 6.6e28 years does not apply to kicks; heating does. Under 1e-18 eV/s an electron (about the best cold experiments, by head) gives N of 5e13 to 2e15. Still over the caps, so the verdict "no window" for this reading stays.
6. "Under one is a wish". It is a true ceiling if bending is matched and if no other part of gravity's inertia is negative: shares then add up to one. It is no measured limit and says nothing without the match.
7. "The proviso stands only in the author's note". No: check.py prints "if bending is matched" over the table, and the test note has it too. It is the passed-on sentence that drops it.
8. "Without a size". The update names 3.5e-29 and 1e-31 m, the script lists seven sizes. What is missing is that an electron with a row asks for under 1.9 to 2.3e-32 m, 1500 to 1800 times finer than the widest voxel (where the foam has a state of rest).
9. "A foam that yields has swap waves without a least cost": argued, not shown. In this model long sliding waves would be gravity's own waves, and those hardly touch an electron. Lone swap: H = -t sigma_x splits by 2t, so the cap is 3.0e6 and not 1.5e6 if N = hbar/t.
10. Light's own noise alone, with no swaps, already needs bending matched to 1 part in 210 to 790 at 3.5e-29 m. The swaps tighten a need that is there anyway.

## Zigzag line
Steps 1 to 4 hold (own ABCD slices: speed M/sinh M to 6 digits, cut-off with a lean a0 times that). Step 5 is too wide: Z = (1+x)^2 climbs without bound and has no cut-off (lowest resonance 0.41, 0.11, 0.028 at lengths 10, 40, 160), while exp(0.4x) stays at 0.20. Only a climb at a steady rate has the cut-off a c. "No cut-off" means none from below; Bragg stop bands higher up are not excluded. Q2212 is not in the texts I was given, so that link is unchecked.

## Not checked
The spin cap 2.3e32 a second, 9WC's 508 and 0.119/0.443, the rest of the framings document (only a quoted piece is on file), the coupling of swap waves to an electron, any foam that really tunnels.
