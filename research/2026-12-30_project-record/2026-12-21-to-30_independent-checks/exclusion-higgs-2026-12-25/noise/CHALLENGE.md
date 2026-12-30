# Challenge of six faults in "the electron in the vacuum's noise"

Own code in own/: cuts_own.py (ways to end light's waves), gam_own.py (light's own shift), mism_own.py (light and electron at different speeds, on a copy of the note's nz_core.py), grain.py (coarse net, note's code). Rerun: nz_closed.py, same output as stored. Nothing stepped in time, no engine.
The Les Houches paper was read through WebFetch only (direct download refused by the network settings), from a garbled scan.

## F1: partly upheld, medium
- Numbers confirmed: at the own wave number 0.8541 (sharp four-momentum), 0.7908 (regulator mass), 0.7501 (proper time), against 1.2190 (sharp |k|). The four-momentum kernel was checked against the textbook heavy-photon form at three masses to 13 digits.
- For the note: it sorts WAVES by length, so |k| in the electron's (and the medium's) rest frame is the literal reading. The result says so in "In standard words" and in section 13. Kinetic mass is the right yardstick: a trap compares the spin's turning with the cyclotron turning. So the 5/3 with the rest mass is no objection. Dupont-Roc and Cohen-Tannoudji cut and compare in the same way and find the same negative share.
- A coarse net also leaves the excess too LARGE with the note's own code: 1.49 at one hop to the own length, 1.26 at two, 1.20 at 2.5, 1.08 at five.
- Against the note: title, In short, 9HG and rows 126 and 838 give no condition. Even in |k| the 22 per cent needs a sharp end: Gaussian end at the own wave number 1.069, 1/(1+k^2) 1.058, exponential 0.902. With covariant cuts nothing is taken back.
- The dropping of picture P3 stands under every cut.

## F2: partly upheld, medium
- Paper exists: Dupont-Roc and Cohen-Tannoudji, seminar 1, Les Houches 1982 (North-Holland 1984). Read there: three functions of x = hbar omega/mc^2; integral of f2-h "convergent and equal to 1/2"; "the contribution of the domain x>1 to the integral is negative"; large-x limit 3/(2x) for all three.
- Match by formula: the note's moment density is x[5/3 (1 - x/sqrt(1+x^2)) + 2/3 x/(1+x^2)^(3/2)], the shape of the garbled eq. 48. Its rest-energy density begins 1 + x - 3x^2/2, the shape of eq. 52. Its large-x limit is 3/(2x). Half the slope of the note's share equals f2-h exactly.
- The 1978 paper, quoted by the note, says in 5.3 that the main contribution comes from frequencies below mc^2 and announces the extension.
- For the note: "mine, as far as I know" and "I have not seen it in print, but I have looked only briefly" are tied to the running sum in v, which neither the checker nor I found there. The turn-round is never claimed as new; the note says only that it knows no simple reason.

## F3: upheld, medium
- Stored net_keeps.json (m = 1e-5) carried on by 3 alpha/2pi per e-fold to 5e-28 m: weight +13.468, inertia +15.333, moment -15.217, difference 0.116 per cent.
- magnet.json labels 12.05 and 11.93 "by the smooth sum". The result, 9HG and row 126 do not. The smooth sum's own weight is 12.19, not 13.47.
- 13.47 with 12.05 gives light speed +0.71 per cent at first order (+0.63 with the root), against the note's -0.94.
- Defence tried: the test note defines bands "for voxels so close that their spacing does not matter". That covers Q867's bands, but not "down to a voxel" beside "on my net". On the net both would lie outside Q867's 11 to 14.
- The 0.116 is the same either way.

## F4: partly upheld, low
- Confirmed with the note's code and light's rate set to c k: 1.02359 at c = 0.99, 0.97692 at 1.01, slope -2.334, so 1e-9 of the excess asks for 4.3e-10.
- 9HG's "Put in" list lacks equal speeds and its bullet says "only". But two bullets earlier 9HG says equal speeds have to be set after the pull, and the result names them as input and in "In short".

## F5: partly upheld, low
- Own static responses, extrapolated to long waves: light's shift by the same sea -0.306 per cent (halves kept apart) and +0.043 (links that turn) at m = 0.1. Cosine rings: mean square flux 0.0730 at 1/137, speed -1.82 per cent. So the net sign can turn round (about -0.93 + 0.31 + 1.82 = +1.2 per cent on the first net).
- For the note: the sentence is about what the own field does to the electron, and that is right. The condition stands in the fixed line and in result section 6. It is missing in 9HG, in the remark in 9AS and in 9FC. "Set the speeds after the pull" is untouched.
- That the branch's rings have a cosine energy is my reading of whole-numbered lines; I did not trace it to a stated formula.

## F6: partly upheld, low
- Sharp |k|: tail 0.9167/K^2, 15.47 GeV, as the note says. Regulator mass: 0.667/L^2, 13.2 GeV. Sharp four-momentum: the tail is 1.0/Q^4 (0.99996 at Q = 300), not 1.2, so 0.091 GeV and not 0.095.
- Section 7 speaks of waves up to a wave number, so the condition is in the context. Smooth ends in |k| ask for more than 15 GeV. Most ways give the same order; the sharp Euclidean cut is the exception. "At least" is still too strong.
