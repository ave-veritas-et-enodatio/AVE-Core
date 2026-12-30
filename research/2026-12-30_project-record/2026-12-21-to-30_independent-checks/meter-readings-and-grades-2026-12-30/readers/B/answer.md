# B. How much of the oldest light can be gone

**Short answer.** "1 to 3 parts in 10,000" STANDS as a safe ceiling, but the explanation behind it falls. A proper fit gives 1.1 in 10,000 at 95 percent, and about 2 with the calibrator's worst case. But if the vacuum gives the light back at the light's own temperature, the limit is about 6 percent.

**Data.** I couldn't get the published table, so its 43 rows and the channel correlations are from my memory. They pass three checks: spectrum minus residual follows a black body; the weighted rms is 49 ppm (published 50); mu comes back as -1.3 ± 3.7 in 100,000 (published [-1 ± 4](https://arxiv.org/pdf/astro-ph/9605054)). One fails: my error on y is 0.39, published 0.6. If all my errors are that much too small, 1.1 becomes 1.6. Rerun it on the real file.

## The fit (R)
Share s in parts per 100,000, 1 sigma, then the 95 percent limit:

| | no dust term | dust free |
|---|---|---|
| T held | -0.1 ± 1.3, 2.7 | -0.1 ± 1.3, 2.8 |
| T free | -1.1 ± 4.7, 10 | -1.2 ± 5.0, 11 |

With the y distortion free too, the limit is 27. The calibrator's emissivity is above 0.99997 (same paper), a floor of at most 3. All its errors together stay below 10 (memory).

## Points, most important first

**1. "At most 1 to 3 parts in 10,000 of the oldest light can be gone". STANDS ONLY IF nothing is given back.** Light swallowed and returned at its own temperature stays perfectly black at any share (T, premise: balance at each color). The spots wash out instead. Large-scale polarization gives electrons a depth of 0.054 ± 0.007; fits without it give about 0.09 ± 0.012 (memory, R through the whole standard model). That leaves up to about 6 percent for a vacuum that adds no polarization. The returned light must match T within 2.5 percent at a 5 percent share, so the vacuum has to cool with the light. I'm sure of the mechanism, less of the 6.

**2. "Less than half". FALLS as a reading.** I found only ln 2 in `by_hand.py` behind it (P). It did cover give-back, which the new line drops, so put the 6 percent there. DATASHEET1 still carries it: "It loses less than 5 × 10⁻⁵⁸ a voxel" and "Light loses less than 5 parts in 10⁵⁸ a voxel".

**3. `old_light_lost`, "1e-4 with the temperature held; 3e-4 by hand if the temperature may shift along". FALLS as an explanation.** Held gives 0.3e-4, free gives 1.1e-4. So 1 is a fair lower end, but with T free. Holding T is no real test: s and T are 96 percent correlated, and an outside thermometer good to 1 mK fixes s only to 1.4e-3. I couldn't open the cited paper.

**4. `by_hand.py`, "so 5e-5 allows 2.8e-04". FALLS as a method, safe as a number.** It takes the scatter of 43 channels for the limit. That loss would show at 5.6 sigma. `dust=False` does nothing; a real dust term widens the error by 6 percent.

**5. "at most 2 parts in 10⁶¹". STANDS ONLY IF** the loss is even along the way, gray, not returned, and adds up part by part. The sum is right: 1.1, 2 and 3e-4 give 0.8, 1.5 and 2.3 in 10⁶¹. With give-back it's about 5 in 10⁵⁹.

**6. "if a loss takes all colors alike". STANDS, and it matters.** The satellite says nothing about visible light. Supernovae allow about 5 to 10 percent over 4 to 8 billion light years, gamma rays tens of percent (memory). A loss in step with frequency hides behind T and dust, with an error five times worse.

**7. `lone_electron`. BY LABEL.** It reads (M) whether the vacuum hands energy out, at one step of 6e-4 eV. An electron at the bottom has nothing to lose, so it says nothing about loss.

**8. `old_light_curve`, 5e-5. STANDS ONLY IF** it says "weighted by the errors". Unweighted it's 187 ppm, mostly noise.

**9. "would hold it as heat". STANDS ONLY IF** corrected: the light was hotter when taken. If heat thins with volume, it's 3.3 times the missing share, about 4 × 10⁻¹⁷ J at 3 in 10,000.

## Other ways out
- **Drain, equal share of each quantum:** it is covered. The light stays black but too bright, so the drain is below 4 in 100,000 over the whole way (T, premise: number kept).
- **Before release:** mu = 0.47 s, so s is below 1.9e-4 between redshifts 2 million and 50,000.
- **Place:** patches would show as wrongly colored spots, below 1e-5 (rough). **Age:** only the sum counts.

## Who passes or fails by mistake
By behavior, since I didn't have the 91 boxes. Passing: media in balance with the light, uneven foams or glasses that scatter without loss, and circuits or crystals with a gap, clear at 1 mm and lossy at short waves. Failing: a give-back medium between 2 in 10⁶¹ and 5 in 10⁵⁹ a part.

## Words that should stand
"At most 1 to 2 parts in 10,000 of the oldest light can be gone after 13.8 billion years (95 percent), if a loss takes whole quanta of all colors alike and gives none back. If they come back at the light's own temperature, the spots allow some 6 percent [look up first]. And the vacuum hands nothing out: an electron alone in a trap didn't jump up once in 7.4 days."
