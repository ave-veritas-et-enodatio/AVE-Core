# Program check, reader C

**Bottom line.** The programs compute what they say. The main result stands: with all visible matter as the source, the rule puts the lens on the gas at about half strength. Two page claims go too far: that no reading gives place and strength, and that hot gas "can mend the strength but not the place".

## 1. Hot gas: one form mends both
`counter_cases.py` weakens the halos' *pull*. By Gauss's law, such a cut in a compact cloud only moves unseen weight around inside it. Checked with a sharp cut above 0.02 electrons per cm3: kappa drops 0.0036 within 60 kpc of the bullet gas, 0.000 within 150. That test could hardly win.

Other forms, same machinery and lines, all three galaxy counts (3 depth draws, not 6):

| What is weakened | Settings | Pass place and strength | Small cluster, galaxies to gas |
|-|-|-|-|
| Pull, sharp density cut | 15 | 0 | 0.85 to 1.09 |
| Pull, power law | 72 | 2 | 0.85 to 1.12 |
| Unseen weight itself, both forms | 87 | 10 | 0.81 to 1.17 |
| Lens, by gas along the light's path, sharp | 24 | 0 | 0.47 to 5.27 |
| The same, divided by 1 + (N/N_c)^p | 84 | 19, seven at 1.3 or more | 0.47 to 4.48 |

- All galaxies counted, p = 1, N_c = 3 x 10^12 suns of gas per 100 kpc circle: strengths 0.33 and 0.25, small lens 3 kpc from the brightest galaxy, ratio 1.23.
- Completed to I = 20, p = 2, N_c = 5 x 10^12: 0.28 and 0.25, 3 kpc, ratio 1.40.
- Both also pass with bullet cores of 30 and 100 kpc.

This is a pick, not a success for AVE: the numbers are tuned, not derived, and gas would have to dim halos far in front of and behind it. The small cluster's weight within 250 kpc is 1.4 to 1.5 times the James Webb value. A fair next test is relaxed clusters, where the densest gas sits on the brightest galaxy.

## 2. Passes missing from the page
- In `out/galaxies_only.json`, 26 of 88 rows pass place and strength: a halo for every galaxy, none for the gas, equal galaxies of 3 to 10 x 10^10 suns, stars fitted to Clowe's circles. The README says so, the page doesn't. Their hump ratio is 1.04 to 1.19, so "level" fits them too.
- `per_galaxy_two_part.json` holds 5 passes in 7,800, stars pushed two errors in favor.
- So this reading's failure rests on the 2002 galaxy list. In the big gas circle the list has 0.98 x 10^12 suns of stars where Clowe has 0.23 +- 0.02, 4.3 times as much. The page mentions only 1.6 to 2.3 at the brightest galaxies.
- The place is a near tie. Without two faint galaxies near the bullet gas (ids 17 and 21) the ratio goes from 0.95 to 1.01 and the listed count passes. Positions are rounded to 37 kpc; shaken within that, 6 of 60 draws pass. "Level" is fair, "fails" is not firm.

## 3. "Level" and 1.64
- "Level" means 0.8 to 1.25 between the highest blurred values within 60 kpc of galaxies and gas. It came in round three.
- 1.64 is typed in a header and no output prints it. I reproduced it: it is the control, a dark halo with a picked 40 kpc core, so a model value, not a measurement. Cores of 5, 80, 120 and 160 kpc give 2.70, 1.22, 1.03 and 0.92. So a dark halo exactly on the galaxies is also "level" from about 80 kpc up.
- With a tenth of the gas, the listed galaxies reach only 1.17. The flatness comes mostly from how they are spread.

## 4. Line by line
- **Right:** units, signs, RA (x grows west, used consistently), the rule, the projection, end caps. The 12,000 kpc cut is harmless. The kernel covers the map and matches the hand formula to about 2%.
- **No double counting:** the kernel holds only the extra pull, and star weight enters once, from Clowe. But halo weights come from the 2002 list.
- **Missing galaxies:** the header's "none are added" to the small cluster holds only below I = 20. Above it one galaxy 45 kpc from the gas counts 4.77 times. Without additions the full count gives 0.37, not 0.43, still on the gas.
- **Left-over line:** it never fails, in 40 of 40 `per_galaxy.py` rows and all five first-round cases. The last galaxy programs drop it, so "same pass lines" means two of three.
- **Peak finder:** a near tie makes it jump about 190 kpc.
- **Dates:** all files carry one copy time. "Before the first run" is the headers' word only.

## 5. Broken on purpose
No program checks itself; every broken run ended with exit code 0.

| Program | Breaks | Effect | Noticed? |
|-|-|-|-|
| `bullet_check` | Sigma_c halved; bullet gas a tenth | strength passes; verdict same | No, the control refits itself; gas table, by eye |
| `sensitivity` | scaling x0.1; Sigma_c halved | place flips; strength flips | No |
| `per_galaxy` | no gas halo; kernel x0.3 | 0 to 3 passes; still 0 | No; `ceiling.py`, by eye |
| `per_galaxy_window` | no gas halo (one break only) | 0 to 8 passes | No |
| `per_galaxy_two_part` | no gas halo; halos halved | 5 to 3,318; still 5 | No |
| `galaxies_only` | star circles swapped; gas halo added | 26 to 0, both | No |
| `real_galaxies` | list's RA flipped; light x4 | strength fails, both | Star table, by eye |
| `ceiling` | kernel doubled; ball 25 kpc | off by two; wrong gap | Yes, by eye; no |
| `side_checks` | stars x10; lens / 10^4 | 80 km/s; ratio 1 to 2 | Only a comment (57.7) |
| `counter_cases` | gas x0.1; cut's sign turned | 0 to 12 passes; still 0 | No |

`draw_maps.py` could not run here (no matplotlib). No program writes its input `listed_map.npz`.

## 6. Page numbers
The rerun matches `out/`, and the program-made numbers I traced agree. Without saved output: 1.64, and D631-7's 19 to 27 km/s (right by hand). The ranges 0.35 to 0.80 and 0.19 to 0.43 hold only at 2 suns per unit of light; 1 to 3 gives 0.27 to 0.97 and 0.14 to 0.52. The 3 x 10^55 J is inside 250 kpc; inside 800 it is 1.9 x 10^56.
