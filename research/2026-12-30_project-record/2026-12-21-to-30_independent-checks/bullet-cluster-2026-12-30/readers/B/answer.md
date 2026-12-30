# Reader B: readings R4 and R5, galaxy by galaxy

**Result.** With the listed galaxies alone, R4 gives about the measured strength, but the small cluster's lens is about as strong on its gas as on its brightest galaxy (ratio galaxies over gas 0.94). Adding faint galaxies makes the lens stronger and lowers the ratio, to 0.88 in the filling I find most honest. R5 gives 0.80 and 0.79. In R4 neither the gas's plain weight nor the galaxies between decides alone. With faint galaxies added, the main cluster's galaxies together outweigh the gas.

## Numbers
Kappa is averaged within 100 kpc. Brackets hold 68 of 100 draws over star weight (1 to 3, fixed at 1.06 in the scaled row), K-correction, magnitudes, rounded positions, gas errors, bullet shape and faint draw.

| case | main brightest | small brightest | bullet gas | ratio | small peak nearer galaxy / nearer gas / none |
|---|---|---|---|---|---|
| R4 listed | 0.35 (0.30-0.41) | 0.20 (0.17-0.24) | 0.21 | 0.94 (0.90-0.98) | 70/25/5 |
| R4 faint tail (my choice) | 0.53 (0.45-0.64) | 0.27 (0.23-0.32) | 0.30 | 0.88 (0.85-0.91) | 33/9/58 |
| same, all stars scaled to Table 2 | 0.43 (0.41-0.45) | 0.21 (0.20-0.22) | 0.25 | 0.85 (0.82-0.88) | 10/6/84 |
| R4 full 65/45 percent filling | 0.89 (0.78-1.12) | 0.43 (0.36-0.52) | 0.50 | 0.85 (0.81-0.88) | 13/10/77 |
| R5 listed | 0.48 (0.43-0.55) | 0.30 (0.26-0.34) | 0.37 | 0.80 (0.77-0.85) | 2/38/60 |
| R5 faint tail | 0.66 (0.58-0.77) | 0.37 (0.33-0.42) | 0.46 | 0.79 (0.75-0.83) | 0/8/92 |

"None" means the map only climbs toward the main cluster. The faint draw alone moves the ratio by 0.01.

**Peaks, R4 listed, 2 suns per unit of light.** The small cluster's peak (0.235) lies 82 kpc from its brightest galaxy and 112 kpc from the bullet gas. The main cluster is a ridge: 0.40 about 75 kpc from its brightest galaxy, and 0.35 about 40 kpc from the main gas, near the bright members 25 and 70.

**Against Table 2.** Here I took two round humps off my maps, roughly as Clowe et al. did.

| case | main brightest | small brightest | left at main gas | left at bullet |
|---|---|---|---|---|
| measured | 0.36 +- 0.06 | 0.20 +- 0.05 | 0.05 +- 0.06 | 0.02 +- 0.06 |
| R4 listed | 0.36 | 0.14 | 0.03 | 0.02 |
| R4 faint tail | 0.56 | 0.14 | 0.03 | 0.03 |
| R4 faint tail, scaled to Table 2 | 0.41 | 0.11 | 0.02 | 0.03 |
| R5 listed | 0.46 | 0.23 | 0.06 | 0.06 |

So the small leftover at the gas does not speak against R4 or R5: both pass it. My ratio is not the same quantity as 0.20 over 0.02. Where the unsubtracted map peaks is the better test. Strength speaks against the full filling (main 1.01 here).

## Steps
- **Star weight.** I = B minus (B-I). Distance modulus 40.92, dust 0.15, K-correction 0.2 (my pick), Sun 4.10 in I, 2 suns per unit of light. The brightest galaxies get 6.5e11 (small) and 7.3e11 suns (main).
- **Check on it.** Within 100 kpc my listed stars weigh 1.09e12 (small) and 1.47e12 (main) against 0.58e12 and 0.54e12 in Table 2, also at 2 suns per unit. The list's R-I of 1.15 is redder than I expect (0.75, from memory), so its I light may be too bright. Scaling the small cluster to Table 2 takes a factor 0.53.
- **Small cluster.** Members 8, 9, 10, 12, 13, 16 and 17: close on the sky, speeds 89,215 to 89,865 km/s. The paper also finds seven, but I did not see which. In R4 membership only matters for filling, moving and scaling.
- **Gas.** The given main shape plus a lump, fitted to the four gas weights (chi-squared about 0.5).
- **Halo.** It starts where gN = a0 (28 kpc for 6e11 suns) and has no outer end. A 3D grid check agreed within 1 percent.

## Faint galaxies
Read as missing members, 65 and 45 percent mean 80 main galaxies to I = 19 and 142 to I = 20. That implies 5.7e12 suns of red light, while the paper's own photometry gives 1.0e12 for the main cluster in 5.4 square arcmin. The listed galaxies in an equal area already carry 2.1e12 on my scale, or 1.3e12 on the paper's (scaled by the small cluster, 0.33 against 0.20). The percentages probably count all galaxies in the field, not only members (my reading).

So I add only the tail beyond I = 20, down to M_R = -14, normalized to the paper's light and spread like the listed main members. I add nothing to the small cluster: the paper notes its lack of faint galaxies. The full filling is my upper case.

A weakness of R4: a halo grows as the square root of weight, so the same stars split into more galaxies give more lens. Its strength depends on galaxies nobody has listed. Cutting halos at 1 Mpc lowers the small cluster from 0.29 to 0.20 (faint tail, 2 suns), and the ratio stays below 1 (0.83).

## What decides in R4
Kappa at the brightest galaxy minus kappa at the bullet gas, 2 suns per unit of light:

| part | listed | faint tail | full |
|---|---|---|---|
| small cluster's galaxies | +0.053 | +0.053 | +0.062 |
| gas's plain weight | -0.032 | -0.032 | -0.032 |
| main galaxies between (about RA 21 to 30) | -0.017 | -0.031 | -0.061 |
| other main galaxies | -0.016 | -0.027 | -0.047 |

Listed, without gas weight the ratio is 1.13, without the galaxies between 1.03, without both 1.29. With the faint tail, removing either gives only 0.98, and removing all main galaxies gives 1.20. So "the gas's plain weight does it" is half true for the list, and wrong as the only cause once faint galaxies count.

## Closer together, or scaled to Table 2
- **Drawn to half the distance:** ratio 1.11 (listed) and 0.99 (faint tail), with the peak nearer the galaxy in 99 of 100 draws. All in one point: 1.20 (listed). This is a what-if: rounding shifts places by only 18 kpc.
- **Small cluster's stars scaled to Table 2:** ratio 0.87 (listed) and 0.83 (faint tail), and its own peak vanishes in 96 of 100 draws.
- **Both, listed:** 0.99.

The two changes pull in opposite directions, so the side the lens takes is not firm in R4.

## What it rests on
Places, speeds and magnitudes are measured. Star weights are measured light read through a picked 1 to 3. Gas is measured, read through a shape. All halos rest on the rule and on adding halos, which R4 and R5 assume. I read both papers through a web summarizer, not in full.
