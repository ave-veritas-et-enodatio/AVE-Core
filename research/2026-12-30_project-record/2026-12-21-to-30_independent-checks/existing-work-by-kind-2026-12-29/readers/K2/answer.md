# K2. A foam whose walls carry n kinds of waves: does it flow or set?

Units: hbar = c = 1, one voxel per unit volume, so s = (volume per voxel)^(1/3) = 1. Energies in hbar c/s, springs in hbar c/s^3, inertia in hbar/(c s), pace in c/s. "Share" = rms distance from the voxel's place (all 3 directions) / distance to nearest neighbor.
Marks: [S] = my own sum, [H] = by head, [M] = memory, [R] = read through a web summarizer, not the paper itself.

## 0. Short answer
- With n like kinds that all hang on the walls the same way, spring and wave-made inertia both grow as n. The trembling's square falls as 1/n and the share as 1/sqrt(n). More kinds then means more classical, so the foam SETS, unless its energy landscape is flat.
- For plain light with C = area/gap my number is **n_c about 3, good to a factor 2-3**. Over the wall laws tried it runs from 0.6 to 21. Twelve light-like kinds alone would set in nearly every variant. Two laws reach 12 in the slow-voxel sum only.
- This does not rule out "parts that last and flow, all forces on the contacts". It rules out (or nearly) one design: same-sign noise as the only spring, energy that hangs on wall shape down to waves as short as a voxel, and no own inertia.
- The sign is not even settled for the known list of kinds. If the filled seas hang on the walls the way light does, 24 seas outweigh 12 lights about 5.6 to 1. The spring is then NEGATIVE: the foam does not set, it loses its hold. If the seas sit on the voxels and hop through walls, they change the spring by only 16 % but add a lot of inertia, and the foam sets harder.

## 1. How things go with n
1. Noise energy at rest E(R) = n (hbar/2) sum of w(R). So the spring k = n k1, with k1 a pure number times hbar c/s^3.
2. Inertia from slowly moved oscillators: m = 2 hbar^2 sum |<pair|dH/dR|0>|^2/(E_pair)^3. The kinds add up: m = n m1, with m1 a number times hbar/(c s).
3. Trembling pace sqrt(k/m) = sqrt(k1/m1) c/s, with no n in it. <u^2> per direction = hbar/(2 sqrt(k m)) = s^2/(2 n sqrt(k1 m1)). **Share goes as n^(-1/2).** It has no s in it either, so squeezing or stretching the foam cannot melt or freeze it.
4. With own inertia m0:
   - m0 much larger than n m1: share goes as n^(-1/4).
   - m0 small but NOT zero: the waves cannot follow the voxel's quickest jitter. A term hbar/(2 sqrt(n k_inf m0)) adds to <u^2>, where k_inf is the spring with frozen waves. At large n this term wins, the share again goes as n^(-1/4), and it GROWS as m0 shrinks. "m0 exactly 0" and "m0 tiny" are different theories (table in 2e).
5. The helium number.
   - [S] from Debye temperatures [M] of 26 K and 19.5 K: He-4 hcp 0.279, He-3 bcc 0.363.
   - [R] (arXiv 1612.08006): bcc He-4 0.291 at melting, bcc He-3 0.344 (older theory 0.370), hydrogen 0.208 at its melting.
   - [S] electron crystal at r_s = 106: 0.276.
   - So 0.29 is right for He-4, but the honest range is 0.27-0.37. That alone moves n_c by a factor 1.6.

## 2. The sum
**Set-up.** Voronoi cells in a periodic box. Unknown on each wall: the light "flux" a. C = A/d (wall area over distance of middles). 1/L = seam length / area of the triangle of the three middles round the seam. With this law uniform fields come out exactly right on EVERY pattern (checked to 1e-15). First and second changes of the sum were done exactly. The spring agrees with directly shifted energies (41.80 against 41.81). Energy is unchanged when all middles move together (1e-10).

**2a. Noise energy per voxel, one kind of light [S]**

| pattern | walls per voxel | E |
|---|---|---|
| simple cubic (four-fold seams kept closed) | 3 | 2.38 |
| fcc / hcp | 6 | 9.37 / 9.36 |
| A15 | 6.75 | 10.83 |
| bcc | 7 | 11.82 |
| random nets, least distance 0.8 s | 7.5 | 21.1 |
| fully random | 7.7 | 23-28 |

The noise pays for walls: fewer walls, less energy. Only about 2 of the 6 modes per bcc voxel are "light as we know it". The rest are quick net waves, and they make most of the spring.

**2b. Spring and inertia, one light kind [S]**
- bcc: moving one voxel alone, k1 = 41.8 and m1 = 0.906. Spring with frozen waves k_inf = 109.7. Softest shear stiffness about 7 n hbar c/s^4, so it is a true solid.
- A15: 32.2 and 0.639.
- All voxels moving together, share x sqrt(n):

| case | slow-voxel formula | n_c (0.29) | n_c (0.37) | full formula* | n_c (0.29) | n_c (0.37) |
|---|---|---|---|---|---|---|
| bcc, 54 | 0.504 | 3.0 | 1.9 | 0.327 | 1.3 | 0.8 |
| bcc, 128 | 0.515 | 3.2 | 1.9 | 0.335 | 1.3 | 0.8 |
| bcc, endless (extrapolated) | 0.547 | 3.5 | 2.2 | 0.358 | 1.5 | 0.9 |
| bcc 54, room free by itself | 0.554 | 3.7 | 2.2 | 0.377 | 1.7 | 1.0 |
| A15, 64 | 0.582 | 4.0 | 2.5 | 0.390 | 1.8 | 1.1 |

*Full formula: spring and inertia replaced by the waves' exact answer at every pace, G(v) = k_inf - (1/4) sum f^2 (wa+wb)/((wa+wb)^2+v^2), and <u^2> = (1/n) integral dv/2pi [1/G - 1/k_inf]. For m0 = 0 this is right to leading order in 1/n and needs no "slow voxel".

**2c. Beyond small shaking [S, rough].** Energies averaged over shaken nets rise faster than a spring. At share 0.24 the rise is 4.7 against 1.4 for a pure spring, because every newly opened wall carries a mode with w ~ 1/sqrt(wall size). Without a cutoff that is an endless ridge: I checked the u^(-1/2) law in fcc (115, 63, 37 at u = 0.003, 0.01, 0.03). A self-consistent shaken crystal gives n_c about 2 (slow) or 1 (full).
- If charge comes in grains, a tiny wall's mode dies out. With 1/137 as measured input this happens for walls smaller than about 2 % of s, or w above about 7.5. The ridge becomes finite, disorder costs 2.3 instead of 9-16 per voxel and kind, and n_c is about 6 (slow) or 2-3 (full).

**2d. What the answer leans on [S], bcc 54, threshold 0.29**

| wall law (C ; 1/L) | k1 | m1 | n_c slow | n_c full |
|---|---|---|---|---|
| A/d ; l/At | 41.8 | 0.91 | 3.0 | 1.3 |
| A, fixed gap ; constant | 47.3 | 0.22 | 12.3 | 2.4 |
| A ; l/At | 32.1 | 0.76 | 4.0 | 1.5 |
| A/d ; constant | 67.2 | 0.30 | 5.6 | 1.0 |
| A/d ; 1/sqrt(At) | 73.9 | 0.31 | 4.8 | 1.2 |
| sqrt(A) ; 1/sqrt(At) | 14.5 | 0.09 | 20.6 | 3.3 |
| sqrt(A) ; l/At | 12.9 | 0.56 | 6.5 | 2.6 |
| A^2/d ; l/At | 234 | 1.06 | 1.5 | 0.6 |
| constant ; l/At | 7.1 | 0.34 | bcc unstable | - |
| constant ; constant | 0 | 0 | no spring | - |
| plain wave (voxel to voxel) | 1.53 | 0.012 | 133 | 5 |

- **Wall law:** factor about 14 (slow) or 5 (full). Which KIND of wave counts far more: plain waves hold a voxel about 27 times more weakly than light.
- **Room:** if free, n_c rises 20-30 %. With net positive noise a bcc voxel does not shrink by itself (size spring +50, positive). With a net negative sum it does.
- **Order:** if walls strictly follow the middles, fcc and cubic open small walls when shaken, so bcc, A15 and fcc lie close (12.4, 11.5, 11.8 at sigma = 0.1 with charge grain). If rooms are free, few-walled orders (cubic) win by 9.4 n and the foam sets at smaller n.
- **Cutoff - this turns the SIGN.** Weighting each mode by exp(-w/w_c), the bcc spring is:

| w_c | none | 30 | 10 | 5 | 3 | 2 | 1 | 0.5 |
|---|---|---|---|---|---|---|---|---|
| spring | +41.8 | +29.5 | +12.8 | +0.3 | -5.0 | -5.0 | -1.3 | -0.04 |

  For w_c of 5 or less a random net is CHEAPER than bcc (by 0.13 at 5 and 0.59 at 3). Waves longer than a few s do not hold the foam.

**2e. Own inertia m0, share with full formula [S] (small shaking only)**

| n | m0=0 | 0.01 | 0.1 | 0.3 | 1 | 3 | 10 | 100 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.33 | 1.20 | 0.71 | 0.56 | 0.43 | 0.33 | 0.25 | 0.14 |
| 4 | 0.16 | 0.83 | 0.49 | 0.38 | 0.29 | 0.23 | 0.17 | 0.10 |
| 12 | 0.09 | 0.63 | 0.36 | 0.28 | 0.21 | 0.17 | 0.13 | 0.08 |
| 24 | 0.07 | 0.53 | 0.30 | 0.23 | 0.18 | 0.14 | 0.11 | 0.06 |

So n_c is about 4 at m0 = 1, about 11 at 0.3, about 27 at 0.1, about 260 at 0.01. (For fixed m0 the share depends on m0 c s/hbar, so here squeezing DOES help the foam to flow.)

**Best estimate:** same-sign light only, no own inertia, no cutoff but the net's own: n_c = 3 (1 to 7). Over wall laws: 0.6 to 21. How sure: 1/sqrt(n) rule 95 %; "12 lights alone, no own inertia, sets" 85 %; the number 3 itself to a factor 2-3, 65 %.

## 3. Slow voxels, quick waves?
**Not allowed.** [S] bcc voxels tremble at 5.4-9.0 c/s. Single light modes lie at 1.2-5.5, and the pairs a moving voxel really stirs lie at 2.5-11 (mean 7.9). In the other wall laws the voxel is alike or even quicker (means 5-15). More kinds do not help, because n drops out of the pace. A trembling voxel lies inside the band of wave pairs, so it can hand its shaking to two waves and is no sharp note.

What is left:
- **n much larger than n_c:** the verdict stands without the slow-voxel step. Integrating the waves out gives n times one fixed functional of the voxel paths, so 1/n plays the part of Planck's constant. Needs: same-sign sum, a landscape with a real minimum, and m0 zero or not small.
- **n about 1-6:** no verdict. The two formulas differ by 2.3 in n_c for the main law (up to 6 for the other light laws), and 1/n is no small number there. One light alone could be liquid or solid.
- **Small own inertia** turns the order round: voxel quick, waves slow. Then melting at n = 12 is possible, but at m0 = 0.3 and n = 12 the voxel's rms speed is about 12 c in each direction. Keeping its jitter below c needs m0 of about 7 or more, and there the share is about 0.14: set. So this exit needs parts quicker than the light they carry. Nothing forbids that on a sub-net, but "each wall is a still capacitor" is then doubtful.

## 4. The filled seas
Second-order inertia is positive for BOTH signs. So seas SUBTRACT from the spring and ADD to the inertia. Two samples on the same foam:

| sea | energy | spring | inertia |
|---|---|---|---|
| (a) on voxels, walls, seams and corners, same law as light; one sea = 2 Dirac kinds | -57.4 | -235.5 | +0.89 |
| (b) on voxels only, hopping through walls (two-component, with the usual unwanted doubles) | -0.70 | -1.7 | about +2.5 |

- **Sample (a), 12 light + 4 plain:** the spring turns negative in its weakest direction at about 1.97 seas (4 Dirac kinds), and for one voxel alone at 2.16. With 24 Dirac kinds (12 seas) the net spring is -2319 (the waves alone give +508), and the energy per voxel is -543. No setting, no hold.
- **Sample (b), 48 two-component seas:** spring 508 - 82 = 426, inertia 11 + 120 = 131, share 0.07. Sets harder than without seas.
- So the sign depends on how the seas hang on the walls. Counting kinds alone does not decide it. By plain count of wave states the known list is about 28 against 90-96 [M], so I lean to net negative if every state counts alike. 60 % sure of that lean.

**Holding together.** Net positive energy +e hbar c/s per voxel pushes outward, pressure e hbar c/(3 s^4); something else must hold the foam and pays for that. Net negative pulls, with energy going as -1/s, so there is no lowest state: voxels shrink to nothing unless a hard core or their own kinetic energy stops them.

**Near balance.** Exact partners (each sea matched by 2 light + 2 plain + 2 corner waves) give energy ZERO on every pattern, not just at bcc, while the inertia stays (19.9 for 6 seas). Such a foam cannot set by noise. How exact must it be? With the seas at 50, 90, 99 % of balance the share is 0.12, 0.17, 0.30 (slow) and 0.09, 0.16, 0.30 (full). So the balance must be good to about 1 % for 12-fold kinds. Balance in spring is what counts, not balance in number.

## 5. Real stuff and print
**No general rule that inner kinds make a stuff set.** What counts is how the waves' energy hangs on the places of the parts.
- **Inner settings that do not feel places:** liquid stays liquid. Helium-3 with two spin states stays liquid to about 34 bar, He-4 with none to about 25 bar [M]; light mass and weak pull decide, not spin. Spinor gases stay superfluid [M]. Ytterbium-173 with 1 to 6 spin states in tubes: the liquid moves toward that of spinless bosons as N grows, nothing sets [R, arXiv 1408.0928].
- **Flavors hardly shift setting:** two-dimensional electron crystal at r_s = 30.5 for one valley, 29.5 for two [R abstract, arXiv 1611.03713].
- **More kinds make a better LIQUID:** many-valley electron gas, density of the self-bound state grows as (valleys)^(8/5) [R, arXiv 0810.5642; I re-derived the power]. That is a denser, more strongly bound electron-hole liquid.
- **More kinds stiffen what couples to all of them:** SU(N) magnets at large N lose spin order, but the shared bond pattern becomes classical and picks a still pattern for 2-4 atoms' worth per group; a chiral spin LIQUID is proposed from 5 up [R, arXiv 0906.3718]. Both outcomes occur at large N. Large N makes the shared pattern classical, and the pattern itself may be ordered or liquid.
- **Nearest kin to "sets":** the attraction between atoms comes from noise of their inner charge waves. From helium to neon, argon, krypton it grows, and all but helium freeze under their own vapor [M]; part of that is plain mass.
- **Noise that hangs only on density:** dysprosium droplets are held open by wave noise and are liquid [M].
- **A classical foam that flows at zero temperature with energy on its cell shapes:** 3D Voronoi cell model, shear stiffness zero when the preferred shape number is above about 5.413 [R, arXiv 1706.02656]. This shows that even n without end does not force setting if the landscape has flat valleys.

## 6. Does the PROPERTY rule itself out?
**No. One design sets.** Needed for "it sets", all together:

| | assumption | can be changed while keeping "last and flow" and "all forces on walls"? |
|---|---|---|
| A1 | noise energy hangs on wall SHAPE, not only on volume or count | yes |
| A2 | n kinds are independent, each with its own full noise | partly |
| A3 | net sign of the spring is plus | yes; may already be false |
| A4 | waves as short as a voxel count fully | yes |
| A5 | own inertia zero or large | yes, at a price |
| A6 | noise is the only position energy | yes |
| A7 | landscape has separate minima, no flat valleys | yes |
| A8 | n well above n_c (about 3) | given by the known forces |

**Ways out**
1. **Balanced kinds (A3).** Partners at the scale s make the landscape flat. Works on paper on every pattern. Price: about 1 % balance of springs, and partners nobody has seen (they could be heavy and still light compared with hbar/(c s)). Something else must fix the voxel size. *Good in principle, unproven in fact.*
2. **A wall law blind to shape (A1).** With C and L constant per contact, shape changes that keep the same neighbors cost nothing at all [S]. What stays is 1.012-1.019 per wall. Random nets have 7.74 walls against 7, costing 0.80 n; a fixed credit per contact cancels all but 0.05 n, some 15 times less, so n_c rises about tenfold or more [the 0.05 is S, the n_c is H]. Price: a second tuned number, and light's pace on such a net is not even in all directions automatically. *Fair; my first choice to work out.*
3. **Quick waves do not feel the walls (A4).** If only waves longer than a few s hang on the walls, the spring falls from 42 to between -5 and 0, and disorder is cheaper. Price: say what happens to quick waves (voxels with an inside that swallows them). A negative spring alone is not flow: at large n a small rough landscape (0.003 to 0.6 n) still picks some still pattern. *Fair: removes "sets as bcc", does not prove flow.*
4. **Quick, light voxels (A5).** m0 below about 0.3 melts 12 kinds in my table. Price: voxels faster than light, and capacitors that are never still. *Possible, weakly supported.*
5. **Flat valleys (A6, A7).** Give the walls an own energy like the 5.413 foam. Flows classically at any n. But the noise still lies on top as 40 n, so it helps only with 1, 2 or 3. *Good proof that the property is sound, not a full cure alone.*
6. **Net negative noise plus own kinetic energy (A3 + A5).** Energy -N/s + t/(m0 s^2) has its own best size, like electrons in a metal, which are liquid and not crystal at their own density [H]. Price: with N of hundreds the parts again move faster than light; if they may not, the pull wins and all falls in. Works only for N of a few, so near balance. *Interesting, narrow.*
7. **Fewer real kinds (A2).** Many forces as patterns of one or two wall waves. Then n is 1-3 and the verdict is open. Price: nobody has shown all known forces that way. *Open.*

**What does not help:** squeezing or stretching (share has no s in it when m0 = 0); adding more same-sign kinds; hopping of whole voxels at large n (falls as exp(-number x n)) [H].

Judgment: property rules itself out: 5 %. This design with 12 same-sign lights, no own inertia, sets: 85 %. This design with all known kinds sets: about 35-40 %. It loses its hold: about 45 %. It flows without tuning: about 10-15 %.

## 7. Would a set or a collapsed foam be a space like ours?
**Set crystal: not killed outright.** Waves cross a perfect crystal without friction, so light and matter may still run. What tests it:
- **Direction dependence.** Best cavity test: relative change with direction (9.2 +- 10.7) x 10^-19 [R abstract, arXiv 1412.6954]. A non-cubic crystal, or a wall law uneven in direction, gives a change of order 1 to 0.01: dead by 16 powers of ten. A CUBIC crystal is even to first order; what is left goes as (s/wavelength)^2, so at centimeter waves it only demands s below roughly 10^-11 m.
- **Color dependence.** Gamma flash GRB 221009A: quadratic scale above 6 x 10^-8 Planck energies [R abstract, arXiv 2402.06009], about 7 x 10^11 GeV, so s below about 3 x 10^-28 m, up to some ten times looser for a small net factor [H]. This hits a flowing foam as well, so it does not tell set from flowing.
- **Several kinds, one pace.** All kinds must share one c in all directions. In a crystal each kind has its own law, so this must be arranged. Same for a liquid.

**Set glass (frozen disorder): the clearest kill.** Still disorder scatters light. Free path = 4 pi/(k^4 s^3 x contrast^2) [H]. For 1 TeV light from 2.2 x 10^25 m away to arrive straight and on time with contrast near 1, s must be below about 10^-33 m; at 13 TeV about 3 x 10^-35 m. If the wall law is even for long waves (as C = A/d is), contrast falls as (k s)^2 and the bound loosens to about 10^-25 m. A liquid in its lowest state has no still disorder and escapes this one.

**What a set foam loses by its nature.** It has a shear stiffness (about 7 n hbar c/s^4) and side-to-side sound of its own. It cannot rearrange, so a growing universe would stretch or crack it instead of adding or shuffling voxels. If gravity is meant to be FLOW of the voxels, a set foam has none. That is a loss of the design's purpose, not a measurement. A set crystal with cubic order and s below 10^-28 m is not excluded by any measurement I know.

**Lost hold (voxels to nothing).** Not a space like ours: energy per voxel goes as -543/s without end in sample (a), distances shrink with it, and there is no lasting size, no steady light pace, no still ground state. No fine measurement is needed; lasting atoms and lasting distances are enough. If hard cores stop the fall, the cores are pressed together and the foam is jammed, so it is set after all.

## 8. Energies: in, stored, out, who pays
- **Stored at rest:** 11.8 per voxel per light kind in bcc, 142 for 12. For s = 10^-19 m that is 4.5 x 10^-5 J per voxel; for 10^-28 m, 4.5 x 10^4 J (sample sizes only). It cannot be drawn off. Its outward push is 47 hbar c/s^4 for 12 lights; the unnamed holder of the foam pays. It would weigh enormously if it weighs, the usual vacuum puzzle, not solved here.
- **In, to shift one voxel by 0.1 s:** 0.21 per kind, paid by whoever pushes, given back in full when it returns slowly.
- **In, to open a new wall:** without charge grain without limit; with it at most about 3.75 per new wall and kind at the crest. Paid by the pusher; given back as waves if fast, as push if slow.
- **Trembling of the voxels:** about 10.6 per voxel in the slow-voxel picture, whatever n is. Part of the lowest state, nothing flows out.
- **Out in steady rest:** zero in every version.

## 9. Weak points
- Boxes of 54-128 cells. Size effect on n_c is about +15 % from 54 to endless, included above.
- The melting share is borrowed from helium and electron crystals; it need not hold for this many-body noise energy. Liquid and solid energies were compared only roughly (2c).
- Which quantity stays fixed while a voxel moves is a choice. I took flux through contacts and charge on walls. Another choice changes inertia, not spring.
- Sea sample (b) has doubled states and needs averaging over box twists (spring -1.69 to -1.73, inertia 2.5-2.9).
- Cutoff by exp(-w/w_c) is a stand-in, not a mechanism.
- Collapse, glass and self-bound foam were judged by head.

## 10. Work log
Programs in /home/user/audit57/run/K2: foam.py, resp.py, full.py, t1-t14.py (energies, springs, wall laws, shaken and random nets, cutoffs, seas, own inertia, twists). No time stepping. No measured number of known physics was calculated and no voxel size was taken from gravity; 1/137 was used only as an input in 2c. A foam that moves with an electron in it was not touched. A first error, not used: the voxel-only sea without twists gave wild values (-29 at 128 cells) from half-filled levels; twist averaging fixed it.
Read after my own sums, 8 fetches, all through a summarizer: arXiv 1612.08006, 1706.02656, 1408.0928, 0906.3718, 0810.5642 (page text) and 2402.06009, 1611.03713, 1412.6954 (abstract only). Seven web searches were used to find them; only titles were taken from those.
