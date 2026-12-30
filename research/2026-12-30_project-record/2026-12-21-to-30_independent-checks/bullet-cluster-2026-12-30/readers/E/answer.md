# Reader E: the review's numbers against the papers

**Verdict.** The review's main result on place stands, and a published lens map makes it stronger. Its strength column rests on the lightest of several published lenses, so the strength verdicts do not stand as written.

I read 18 pages through a text tool that summarizes, and saw no figure, so heights drawn only as contours are missing.

## 1. How high the lens stands, galaxies against gas

**The best answer is Table 3 of Bradač 2006 (astro-ph/0608408).** It was not on the list. It is a map on a grid, from strong and weak lensing, not a fit of halos. Unit: 10¹³ suns.

| | At the galaxies | At the gas | Ratio |
|---|---|---|---|
| Small cluster, circle of 80 kpc | 4.3 ± 0.2 | 2.1 ± 0.2 | **2.05 ± 0.22** |
| Big cluster, ellipse of 125 by 250 kpc | 16.3 ± 0.9 | 10.8 ± 0.6 | **1.51 ± 0.12** |

The ratios are my arithmetic. The two gas rows show no region size in the text tool. I took the sizes of the galaxy rows, because the gas weights then match: the review's gas model gives 0.42 and 0.16 in the small circles, the table 0.42 and 0.18.

I put the review's maps through the same circles (`check_E.py`):

| | Small | Big |
|---|---|---|
| Bradač's map | 2.05 | 1.51 |
| The review's fitted lens | 1.53 | 1.43 |
| A halo per galaxy, none for the gas | 0.85 to 0.94 | 1.13 to 1.18 |

- The 1.64 is not a measurement. It is a ratio of two humps, after a 60 kpc blur, from halos the review fitted itself. Like for like it is 1.53, below the published map.
- The nearest miss lies about 5 errors below the map at the small cluster. "Level, not on the galaxies" stands.
- An unknown even sheet of mass, the usual freedom in lens maps, cannot swap the order of the heights.

**Clowe's figure 1 (astro-ph/0608407)** has its outer contour at κ = 0.16 and steps of 0.07. The text prints no peak height. Later users of the map give 0.37 and 0.38 for the big cluster (astro-ph/0609125, astro-ph/0702146). I could not see which contour crosses the small cluster's gas.

**A trap in Clowe's Table 2.** The 0.05 and 0.02 at the gas are what is left after two round humps are taken off. They are not the lens's height there. With the review's halo shapes the humps give 0.11 at the small gas. Adding 0.02 ± 0.06 gives a ratio near 1.7, anywhere from 1.2 to 3.3. The review's code handles this right.

**The Webb papers** print contour levels only (0.15 to 1.35 in 2503.21870) and no height at the gas.

## 2. The strength column needs a correction

The page judges every reading by 0.36 and 0.20. They come from weak lensing alone, through a fit of two round humps, and Clowe's team calls its peak values lower bounds. Other lenses are far heavier:

| Small cluster | 10¹³ suns | The review's fitted lens |
|---|---|---|
| Within 80 kpc, Bradač | 4.3 | 1.4 |
| Within 150 kpc, Randall (0704.0261) | 10.6 ± 0.4 | 3.5 |
| Within 250 kpc, Bradač | 23 ± 2 | 7.4 |
| Within 250 kpc, Webb, 2503.21870 | 8.7 ± 1.3 | 7.4 |
| Within 300 kpc, Webb, 2601.22245, read off its figure 8 by 2605.10022 | about 23 | 9.6 |

2503.21870 itself says its masses are 50 to 60% lower than earlier studies. 2601.22245 calls it lighter than its own model at all radii. The page mentions neither. So:

- **"60 to 80% of the James Webb masses"** holds for one Webb paper. Against the other the rule gives about 40% at 300 kpc.
- **"About a fifth of them visible"** has the same limit. The other paper has 10% gas, so with stars about a ninth.
- **"With the 72 measured galaxies the strength is right, with the faint ones twice too strong"** can turn around. Within 80 kpc of the small cluster's galaxy these readings give 1.2 and 2.8, both weaker than Bradač's 4.3. Within 300 kpc the middle count gives 36 and 22, close to the heavier Webb lens (35 and 23).
- The ceiling argument gets stronger.

Fair wording: "The strength cannot decide, because published lenses differ by a factor of two to three. The place decides."

## 3. The faint galaxies (astro-ph/0202323)

The completeness (65% to I = 19, 45% to I = 20) and the slope (−1.23) are right. But the paper says of the small cluster: "given the lack of faint galaxies, there is no need for extrapolation of the luminosity function to faint magnitudes." The header of `real_galaxies.py` says none are added there. The code still multiplies the small cluster's listed galaxies by up to 4.8, and its stars go from 1.2 to 2.1 × 10¹² suns. Without that, 0.43 becomes 0.37. The place does not change.

The paper's own total for the small cluster is 2 × 10¹¹ suns of red light. The review's seven galaxies already have 5.8 × 10¹¹ in the I band, and color explains only part of that. So half the star weight deserves equal standing.

## 4. The other numbers

- **Clowe:** Table 2 is copied correctly, and 8 sigma is right for both clusters. "About 200 kpc" is not printed as the offset, but follows from the table's positions (194 and 209 kpc). 2503.21870 gives about 150 for the small cluster, and 200 and 400 for the big one's two bright galaxies.
- **Stars:** an assumed 2 suns per unit of light, possibly 0.5 to 3. The authors call the weights upper limits. The page should say so. It makes the miss of "stars only" firmer.
- **0702146:** gas shape, Σc = 3.1 × 10⁹ and "3 to 5 times the stars" (3.3 and 5.3) stand.
- **4 and 18 kpc:** right (4 +3 −2, and 17.78 ± 0.66). The 4 is the center of a fitted halo. In the big cluster its halos sit 49 and 66 kpc from the galaxies.
- **Cross-section 0.2 to 2:** right, though 2601.22245 only reports others' limits.
- **0110468 and 0703232:** 0.1 to 0.2 billion years, the X-ray power and 2,600 km/s stand.
- **2512.03150:** 15.1 and 1.49 × 10¹⁴ suns stand. With the usual link of mass to concentration imposed, the paper gets 7.4 and 3.8, and the energy of motion rises 1.8 times.

## What this rests on

The distortion of background galaxies is measured. Turning it into weight goes through Einstein's light bending. That AVE's halo bends light the same way is borrowed.
