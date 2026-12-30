# Step 5 of the hardware map: which sign is closest to being measured, and which reading would settle it? The answer on paper

By the thread "Document the key vacuum framings", 2026-12-28, 05:26 to 05:38 UTC (evening of December 27, Pacific). Questions, rules of the pick and expectations were fixed at 05:26 UTC in `questions.md`. Paper only: reading and small sums (`settle.py`, `settle_out.txt`, with dice). CHECKED at 07:17 UTC by another Claude (`/mnt/project-files/independent-audit/flashes-and-closest-sign-2026-12-28/CHECK.md`, points S1 to S6, on the copy of 05:51 UTC), by no person. All six points are taken over since 07:27 UTC, and this file is corrected in place. No simulation, no lane, no try spent.
Rests on Grant's pick of 04:00 UTC ("Yes, with the suggestions"). Doesn't use Grant's working assumption. Planck's constant is put in.

## What the check changed
The pick stands, and so does "DESI's map will lean one way and probably not settle it".
1. **S1, the big one. The two outcomes lie closer together than I wrote.** `settle.py` lets the whole 3.2 sigma grow with DESI's galaxies. But part of it rests on supernovae and on the oldest light, and DESI doesn't sharpen those. The check: 3.3 to 3.8 sigma if the drift is real, 2.8 to 3.1 if the level is steady, each give or take 0.3 to 0.5. TRIED TO BREAK IT with a sum of my own (`check-taken/s1_own.py`, `s1_future.py`, `s1_full.py`; DESI's printed distances, a short form of the oldest light from memory, a made-up set of supernovae with the right spread): it gives 2.4 sigma for galaxies and oldest light, as print does for that short form. From 3.2 today: **3.4 +- 0.3 if real, 3.1 +- 0.3 if steady,** never 5. The number goes the right way 74 times in 100 if real, and 69 if steady. Without supernovae the two part better, by the root of the data on one side (2.9 against 2.0, from 2.4). So it holds, and mine are even closer together than the check's.
2. **S2. BICEP3's sky maps are sharp enough, its zero isn't.** The 0.055 degrees are noise of the maps alone. The zero is known to about 0.3 degrees, as large as the turn (2410.12089, 2510.13032, both opened here again). The aim is 0.03, with no date. So the turn is "nearer" at face value only. With one zero for both telescopes it stands at 2.7 sigma, level with the drift without supernovae.
3. **S3. "Flashes get squeezed" was off:** the one version that foretold a wobble is in deep trouble already. The best of 100,000 random histories fits the oldest light 157 units of chi-squared worse than a steady level, and some 20 worse with a patch by hand (2307.13743, opened here again). DESI hardly changes that.
4. **S4. Not every drift is alike.** By today's best fit the level first rose and then fell. One plain rolling field can't do that. My own sum (`check-taken/s4_own.py`): without supernovae such a field takes none of the 8 units that speak for a drift, with them 7.5 of 13. The check finds that some 11 of 13 need the odd shape in two of its three fits, so how much hangs on the supernovae.
5. **S5. The forecast for a year of Rubin's supernovae starts from the set with the strongest lean,** 3.8 sigma (w0 = -0.667, wa = -1.09), and says 5.9 with an extra set of nearby supernovae and 5.3 without. From 3.2 that would be near 5 and near 4.5 (rough). DESI would only have to change the order of its pointings.
6. **S6.** Small numbers, corrected below.

## In short
1. **The pick is dark energy's level: does it drift?** It's the only sign near 3 sigma whose next reading has a date. Today 2.7 sigma with the oldest light, 3.2 with supernovae (2607.27410, July 2026). It takes 5.
2. **The reading: DESI's whole map, first results due in 2027.** By hand it leans the answer one way and probably doesn't settle it: from 3.2 today, with today's supernovae, a real drift comes out at about 3.5 sigma and a steady level at about 3, each give or take 0.3 to 0.4. (Before the check: 4.0 and 2.6.) What could settle it is a year of Rubin's supernovae measured by DESI: 5.3 to 5.9 sigma in a forecast that starts from the set with the strongest lean, so near 4.5 to 5 from today's 3.2 (2604.18859). It has been asked for, and I found no decision (Rubin community post, 15 December 2026).
3. **A nearer sign has no date, so it can't win by the rules: does space turn light's polarization?** 0.28 degrees at 4.8 sigma at face value, 3.5 with the dust handled more carefully (2608.06480, August 2026), 0.20 at 2.7 sigma with one zero for both telescopes (2612.13768, December 2026). What's missing is a better zero, not more sky: with no noise of its own the second reading would still stand at 3.1. It bears on our own voxels more than any other sign. I had left it out of my expectations, although it stands "in doubt" on our own datasheet.
4. **Both ask the same thing:** has the vacuum's resting state changed since the oldest light? On our voxels the answer is no, because new ones come in like the old ones. A third reading of that is 1/137, and it stands still to 2 parts in 10^19 a year.
5. **No near sign can prove parts.** A smooth line copies each with one or two more numbers. A reading can only strike versions out. Proof would take two signs that give the same size, as it did for atoms.

## What each kind shows
| Kind | Sign | Every version? | Size foretold | Best reading today |
|---|---|---|---|---|
| Smooth, 26 numbers | none | yes | 0 | a drift or a turn at 5 sigma ends the 26 numbers, not the smooth line: it takes one or two more numbers |
| Our voxels | hardest light and rays fall behind or lose energy | only if voxels stand still | the full effect at 316,000 J a quantum for 1e-31 m | hardest ray 51 J |
| | a proton that ends | only if a voxel ties quarks to an electron | 3e33 years at full strength, 1e-31 m | more than 2.4e34 years |
| | a lone magnetic pole | yes (by hand) | 17 to 26 MJ | none found |
| | drift or turn | no: they foretell NONE, if new voxels come in like the old ones and minus voxels are mirror images of plus ones | 0 | in doubt, both |
| Neat rows | directions of the hardest rays | if a wave a few steps long can be reached | as above | nothing seen |
| Flashes | jolts on whatever is left alone | yes, as long as single flashes are real | nobody can say | 4.0e-9 eV a second at most for an electron alone in a trap, 2.6e-26 for each electron in silicon, if flashes jolt each by itself and suddenly (`../electron-on-flashes/result.md`, F1) |
| | dark energy's level wobbles | as far as anybody has worked it out | about as large as whatever weighs most at the time (2307.13743) | that version fits the oldest light far worse than a steady level, 157 units of chi-squared, or some 20 with a patch by hand |
| Only readings | marks at the widest angles of the oldest light | one version (2612.10143) | free, its number is chosen to fit | nothing decided. The same version says that the oldest light was scattered some 10 percent more on its way than the standard model has it. That's known to 13 percent, and planned missions aim at 1 |
| Links first | noise in space | one version | set by that version | an instrument is being built (GQuEST) |
| Strings | gravity changes at short distance | one conjecture (2610.04909) | 0.1 to 10 thousandths of a millimeter | nothing odd down to about 30 |
| | no level can stay put for good | one conjecture | not fixed | in doubt |

ADDED 06:09 UTC, because the check of the map found two choices missing (points T2). They go with several kinds, so they are no kinds of their own here:
| Choice | Sign | Every version? | Size foretold | Best reading today |
|---|---|---|---|---|
| A leak beneath the quantum rule: now and then a state picks one outcome by itself | faint x-rays from still matter, a little heat from nowhere | yes for noise alike at every frequency, no for noise that dies out below x-rays | 1e-16 a second for each proton or neutron at 0.1 thousandths of a millimeter (proposed 1986) | under 3.0e-17 there, 135 times better than before (2506.05507). So the version of 1986 is OUT. One version with gravity as the cause is out, too (2601.00651) |
| Gravity isn't quantum | it jitters, or it is too weak at short distance | yes | windows of 9 and 11 powers of ten | one version OUT (2403.08912, 2024) |

## The race, by the rules fixed beforehand
(a) = a next reading has a date. (b) = an outcome strikes out a kind or a stated version. Missing = how much sharper the reading has to get.
| Sign | (a) | (b) | Missing | Place |
|---|---|---|---|---|
| Dark energy's level drifts | yes: DESI 2027 (ESA names mid-2027 for Euclid's data, not for a result on dark energy) | yes | 1.6 to 1.9 (2.4 to 3.4 times ALL the data, supernovae and oldest light included) | **first** |
| A proton that ends | yes: a detector from 2028, ten years to 6.3e34 years | yes: ties above 0.22 of full strength at 1e-31 m | 2.6 in time, for that and no more | second |
| Space turns light's polarization | **no.** BICEP3's maps are good to 0.055 degrees, but its zero only to 0.3, and a better one has no date. The Simons Observatory is taking data and aims at 0.1 for its zero | yes: exact mirror images as the whole story | 1.03 at face value, 1.85 with one zero for both telescopes | out by (a), nearest in sharpness at face value only |
| Makeup of the hardest rays | no. Detector upgraded, ten years' run | only a limit on size | | out |
| Noise in space | no | one version | | out |
| Gravity at short distance | no | one version | 3 to 300 | out |
| Jolts (loose electrons deep underground, or one electron in a trap) | not looked for | no, nobody can say how large | | out |
| A lone magnetic pole | no | finding one only | | out |
| A leak beneath the quantum rule (added 06:09 UTC) | **no.** More data are there already (the paper says so), no date on any page I read (three searches, five pages) | yes: a stated version, as this year | hangs on taste: how fast must a speck that one can just see settle? By one yardstick nothing is left at 0.1 thousandths of a millimeter (1601.03672), by the check's 2.5 times. Its authors say that a different yardstick moves it by powers of ten | out by (a) |
| Gravity isn't quantum (added 06:09 UTC) | **no.** The next step on paper is Newton's pull at 20 thousandths of a millimeter (2611.38148) | yes: memoryless versions that link two masses by smearing them out | 2.5 times shorter than today's 50 | out by (a) |
| Marks at the widest angles of the oldest light | no | no | | out |

**RUN AGAIN at 06:09 UTC with the two new signs: the pick stays.** Both have struck a stated version already, and neither has a date for its next reading.

Counted in years the drift wins, too: 2027 to about 2029, against 2038 for the proton. And a proton that lasts settles nothing, because the strength of the tie is free.

## The outcomes, written down before the reading is in
The rule is test 13's (December 26, Pacific): out at 5 sigma, safe if every set is under 3.
| Outcome | Falls | Gets squeezed | Doesn't move |
|---|---|---|---|
| **A drift at 5 sigma** | Known physics with its 26 numbers: it needs one or two more. Our voxels, if new ones all come in alike: dark energy's level turns from one of the 27 into a curve | | Smooth space as such. Rows, readings, links: none of them says anything on it that I found (an older idea near links, "holographic dark energy", has a level that moves). Flashes: a slow drift is no wobble, so it doesn't speak for them. Strings gain: their conjecture asks for a level that moves. But if today's best fit is right, the level first rose and then fell. One plain field can't do that, so strings and a smooth line both need a second ingredient. The string paper takes dark matter whose weight changes along with the level (2610.04909) |
| **Steady, every set under 3 sigma** (a truly steady level gets there only one to four times in ten, a real drift in two or three cases in a hundred, so missing it says little and passing it a lot) | | Strings, if the conjecture holds | Smooth space and our voxels as they are. Flashes hardly move: the one version that foretold a wobble fits the oldest light far worse than a steady level already |
| **In between** (the likeliest, whatever is true) | nothing | | Wait for the supernovae |

If the turn of polarization ever gets to 5 sigma with an angle set in the lab: the 26 numbers fall in the same way, and our winding (each minus voxel an exact mirror image of a plus one) isn't the whole story. If it goes away: nothing falls, and our winding keeps its pass.

## The turn, a little closer
- **It isn't sugar water.** If all voxels had the same hand, the turn would grow with the square of the color (2.8 times from 90 to 150 GHz), and at 1e-31 m a full hand would turn the oldest light by some 15,000 radians at 150 GHz, and 5,300 at 90. So the hand that voxels have in common is under 4 parts in 10 million (by hand). (Added 2026-12-29: gamma-ray bursts are far stricter. By the table of 1301.5367 light's two hands run alike to 2 to 9 parts in 10^34 per GeV, and that leaves less than 1 part in 10^18 of a full hand, found by the check of metamaterials, worked again in `../hardware-map/metamaterials/meta_check_paper.py`.) What's seen doesn't hang on color (2608.06480 cites that).
- **What turns all colors alike is a change.** In EE words the line has a small gyrator in it, and only a change of its angle since the light set out turns it. A gyrator is lossless.
- **A lead: whole steps.** Where the vacuum's own angle goes round once, light turns by 1/137 of a radian, 0.42 degrees, times a number that the model sets (1 in the simplest case). That is half of 377 ohm against 25.8 kilohm, h/e^2. Films in the lab do it, to half a percent (1603.04317). If such walls divide the sky, half of it is turned and half isn't, and the mean is 0.21 degrees (2012.11576, 2211.06849). The reading is 0.20 to 0.28. The same idea foretells a patchy sky, and the limit on patches is just barely met. So exact mirror images may allow whole steps after all (by hand, not worked).

## What a smooth line does
It passes everything here. A drift takes one slowly moving field, a turn takes a link between a field and light. One paper looks at both with the same sort of field, finds that they ask for different settings, and leaves open whether one field can do both (2503.18417). So no outcome is evidence for parts.

## Energy
The books for the cubic meter close, but they can't do otherwise, because the level and the pull come from one law. So it's no test of a drift. What would make the pull change is open: with a plain field it's the field's own motion, and in the string paper dark matter pays a part.

| What | In | Stored | Out | Who pays |
|---|---|---|---|---|
| A cubic meter of today's room since redshift 0.5, steady level | 3.7e-10 J from the vacuum's own pull | 1.6e-10 J before, 5.25e-10 J now | nothing | the pull. No gap |
| The same with a drift (two fits of 2025) | 3.5 to 3.6e-10 J | 1.7 to 1.8e-10 J before, 5.25e-10 J now | nothing | the pull. No gap |
| Light that's turned | nothing | what it carries, unchanged | nothing | none needed, like a signal through a gyrator |
| Light's own noise in the new voxels | | 3.7 million J a voxel at 1e-31 m | | nobody, as before |

## Expectations against what came out
E1 right (the drift). E2 right in part: it strikes versions, not whole kinds. **E3 wrong:** second in sharpness is the turn of polarization, which I had forgotten, and by the rules it's a proton that ends. The hardest rays have no date. E4 half right (second, not third). E5 right. E6 right. E7 right so far as I read. E8 right. E9 right.

## Soft spots
1. The odds for 2027 take DESI's data to grow from 30 to 47 million galaxies and quasars (30 million collected, 14 million of them used for today's number), all of equal use, with no error of the instrument and no better supernovae. If better supernovae go into the papers of 2027, they're too gloomy. The only projection I found in print, 3.9 sigma, is for the extended survey (63 million) with the oldest light alone, and names no starting value (2604.18859). So it can't confirm any of these sums.
2. By a stricter statistic today's lean isn't clear, and it sits mostly in one distance bin (2607.28918). Without the galaxies at redshift 0.7 the 2.7 falls to about 1.7, and the 3.2 to about 2.7 (the check's sums).
3. "The nearest" hangs on rule (a). If BICEP3 or the Simons Observatory names a date for a better ZERO, the turn moves to first place. Then the pick should be made again. It takes a zero and maps that together are good to 0.04 degrees.
4. "Flashes wobble" is one model with a free number for how strongly. A small number would hide the wobble, but then the level itself has to be put in by hand as well, as on a smooth line.
5. The two conjectures on strings are only that.
6. For neat rows, readings and links I found nothing on drift or turn, and I looked for minutes, not days.
7. The independent check of the map came in at 05:55 UTC. It added two signs, and the race was run again (above). The check of this step came in at 07:17 UTC (top of this file). It didn't look at what was added at 06:09 UTC, but found no dated reading for those two signs, either.

## Pages read
Added 07:20 UTC: 2503.14738 (table of distances), 2410.12089, 2510.13032, 2307.13743, 2604.18859, 2609.05053 (3.3 sigma for two sets of supernovae joined, 3.1 by another count; abstract), 2612.10143, 2410.18716.
Added 06:09 UTC: 2506.05507, 2403.08912, 2611.38148, 2601.00651, 1601.03672, a news release on the x-ray search (eurekalert 1128605), a talk's abstract (indico.in2p3.fr, event 34939).
arXiv 2607.27410, 2607.28918, 2604.18859, 2503.14738 (30 million in the three-year set, 14 million of them used), 2608.06480, 2612.13768, 2509.13654, 2410.12089, 2512.19102, 2611.31235, 2603.06812, 2503.22322, 2503.18417, 2211.06849, 2012.11576, 1603.04317, 2307.13743, 2610.04909, 2605.18212, 2612.10143, 2508.08056 (summary page), 2010.16098. DESI and Berkeley Lab news of 15 April 2026, Euclid's timeline (ESA), physics.aps.org v19/18 (GQuEST), the Rubin community post of 15 December 2026.
