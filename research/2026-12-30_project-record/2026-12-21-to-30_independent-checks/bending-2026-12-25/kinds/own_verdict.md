# Own verdict, written before any saved script, output or result note was opened
Written after own code (foam.py, electron.py, light.py, flatlight.py, bend_run.py, slide_e.py, slide_l.py, plain.py, tie2.py, smooth.py). Only the test note and the definitions were read.

## The question: do the other kinds change the ratio of bending to sliding?  YES, and not the same for every kind.
### (a) Smooth space. unit u = K^2/(480 pi^2) for a sharp cut at rate K (soft cut f: K^2/2 -> integral of w f dw)
| kind | -kappa, cut by rate | -kappa, count of waves held | C (sliding) | ratio by rate / by count |
|---|---|---|---|---|
| light (2 polarisations) | +20 | -20 | 12 | +5/3 / -5/3 |
| Weyl half | -5 | +5 | 3 | -5/3 / +5/3 |
| plain, xi=0 | -5 | +5 | 1 | -5 / +5 |
| plain, xi=1/6 | 0 by rate, -10 by wave number | 0 | +6 by rate, -4 by wave number | 0 / 0 (2.5 by wave number) |
- Matter has the opposite sign to light under every cut that weighs waves positively. Soft cuts give the same ratios if one weight f is used in both sums (checked: gauss, exp, quartic).
- A cut that treats time as it treats space (proper time) gives ratio 1 for every kind by itself, with amounts in the proportion (1-6xi) : 1 : -4. So 5/3 is a fact about the cut, not about light.
- Known kinds (12 light, 45 or 48 halves, 4 plain), -kappa summed by rate: 45, xi=0: -5; 45, xi=1/6: +15; 48, xi=0: -20; 48, xi=1/6: 0. By count: opposite signs. C: 283, 303 (263), 292, 312 (272).
  So ratio between -0.07 and +0.06 (by wave number down to -0.15): the bending sum almost cancels, its sign is NOT settled; it hangs on the neutrino halves, on xi and on the cut. The sliding sum is always positive and large.
### (b) Voxels, random corners, least distance 0.8, own rooms (mean room gives the same)
- transport checked: levels 3/2, 5/2, 7/2 over the radius with 4, 12, 24 fold.
- tied electron r=1: filled levels -6.006 beats a voxel; kappa = +0.061 +- 0.001 (+-0.003 with a curved fit): WRONG sign, softens. r=0.5: +0.017 +- 0.001. no tie (with its false copies): -0.008.
  The tie with 1/gap: +0.061 too. Reason: with a tie the level heights follow wall area over room, and in bent space a cell of given room has less wall (measured: 2.797 -> 2.712 a voxel at R s^2 = 2.03).
- sliding: r=1: 0.0160 +- 0.0001 ; r=0.5: 0.065 ; one place of a row (mass 0.9, mean over the long way): kappa +0.061, C 0.0207. Same at 150 and 350 voxels.
- light on the same kind of foam, my own circuit: kappa = -2.17 +- 0.07 ; C = 3.46 +- 0.06 with whole lines (harmonic circuit alone diverges: 17 to 1000s), ratio 0.63 +- 0.02; 88% of C from walls narrower than 0.2.
- plain wave xi=0: kappa = -0.0116 +- 0.0002, C = 0.0024. xi=1/6 shifts both by 0.019: kappa +0.008, C -0.017.
- Ratio -kappa/C: light +0.63, electron r=1 -3.8, r=0.5 -0.26, row place -2.9, plain +4.8. Every kind its own.
### (c) Rows, 24 kinds, 14 or 28 places (each place counted like a bulk place)
bending: light-like 12 x 2.17 = +26; electrons -20.5 (14) or -41 (28). Sum +5 or -15; nought near 18 places.
sliding: light-like 41.5; electrons 7 or 14. Light still outweighs in sliding. Ratio 0.63 -> 0.11 (14) or -0.28 (28).
### (d) Match of a set of kinds
Smooth, one sharp cut by rate: 8 N_light = 8 N_half + 6 N_plain (any xi, treated alike); known kinds 96 against 384. By count: 4 N_plain + 2 N_half = 32 N_light; 106 against 384. Neither holds. (With xi=1/6 put in the static operator only: 8N_l - 8N_h + 4N_p = 0, i.e. as many bosons as fermions.)
Foam at 0.8: sum of (-kappa - C) = 0: light -1.29, row place -0.082, only plain waves +0.009. No mix of known kinds does it at this evenness; with light alone it needs a setting of the evenness, and each kind shifts that setting.
Theorems: nothing forces it but a cut that respects Lorentz symmetry (then each kind matches alone, no sum rule needed). Supersymmetry forbids the low Lorentz-breaking terms only if the voxels themselves respect it. Sakharov/Pauli sum rules (str 1 = str m^2 = str m^4 = 0) make sums finite; they do not by themselves make a match for a cut with a state of rest.
### (e) For gravity's waves: worse. Matter does not repair the mismatch at this evenness; it pulls the ratio down, and makes the needed setting depend on the list of kinds, r, row length. Not proved for other evenness, for a row's ends, or with the voxels' own trembling.

## Lines (only what bears on my scope)
- Q1442 smooth 5/3 and -5/3: holds. Standard mathematics, could hardly fail; condition: the same weight in both sums and no shell effects (on a perfect ball with levels filled in order the count version shifts by +0.8 per 5).
- Q1443 count of waves falls 0.30..0.55: holds, mine 0.46 +- 0.01 (6.527 -> 6.002 at 1.10; -> 5.570 at 2.03). Could have failed.
- Q1444 noise falls 0.8..3.0: holds, 2.17 +- 0.07.  Could have failed.
- Q1446 sliding 2 to 6, over half on walls under a fifth: holds, 3.46, 88%. Could have failed.
- Q1447 ratio 0.15..0.9 for LIGHT ALONE at 0.8: holds, 0.63. Not for all kinds together: 0.11 or below.
- Q1445, Q1448, Q1449, Q1450, Q1451: not worked by me (Q1451 follows for the ratio 0.63).
