# Sheet D: how well do we know "three", and how flat?

28 December 2026. Scripts and outputs lie beside this file.

## NOT FULLY BLIND: please read first
My shell started in `/home/user/audit54/rerun/s`. A version check with Python there ran a file of that folder called `numbers.py` (it has the name of a standard Python module, so Python picked it up by itself). It printed results of somebody else before I had begun. I saw: 5.1043 corners round a wall, 13.397 neighbors, 5.699 corners a voxel; Omega_K at most 0.0034 with a radius of 2.34e27 m; "118 digits" at 1e-31 m; a radius under 4.7e-20 m; and some numbers this sheet does not ask for. I did not open the file, and did not look whether running it left anything behind in that folder (Python may have put a `__pycache__` there).

What that touches: **the first numbers of question 3, the 4.7e-20 m of question 1 and the radius of question 2 are not blind confirmations.** I derived them again from the start (formulas below, checked on the 600-cell), and my curvature limit rests on other numbers (0.0045, not 0.0034). Questions 4, 5 and 6 were not in what I saw, except the number for Kelvin's foam "3.5632131", which I did not use.

## Answers in brief
1. **Three directions are measured** for gravity from 52 micrometers up (one extra round direction: radius under 30 micrometers, 95%); for light and matter from about 5e-20 m up (95%, depends on the model); for waves of gravity over 40 Mpc: D = 4.02 +0.07 -0.10 spacetime dimensions (68%). Below about 5e-20 m I found no direct measurement for anything (one indirect limit reaches 3.2e-20 m).
2. **Flat to about half a percent.** Newest: Omega_K = +0.0023 +- 0.0011 (CMB + DESI DR2), slightly open, 2.1 sigma. It is DESI that drives the plus sign; CMB with supernovae and without DESI gives minus (-0.0099 +- 0.0042, 2.4 sigma). No robust sign of curvature. Radius of curvature at least 2.0e27 m (about 210 billion light years); at least 1.0e27 m if DESI is left out.
3. **Equal blocks: 5.1042993 corners round a wall, 13.3973326 neighbors.** At 1e-31 m, today's flatness fixes the average to about 6e-118: 117 places after the point, 118 digits. That holds only if "average curvature of the blocks" is the same thing as "curvature of space at large", and in general it isn't (4).
4. **No, it is no demand on every net.** Kelvin's foam is exactly flat with 36/7 = 5.142857 and 14. Flat foams with flat-walled convex voxels reach every average between 4.5 and 6 (neighbors: from 8 up without limit), the ends not included. So flatness fixes no such number for voxels of unequal size. Even with equal blocks a repeating net is flat at large whatever its average.
5. **"Directions by count = 3" doesn't know flat from round.** In my nets flat and round space give the same count (3.37 and 3.30 from 4000 to 8000 voxels, both too high by the same small-size effect). What knows it: how the number of voxels grows with the number of steps, the shape of the distance table, and how the net closes on itself.
6. **The law of gravity allows any curvature and doesn't choose**; flat is a starting condition. Inflation gives a reason why it is small, not why it is zero. For a net it is one large number (radius / voxel size at least 2e58), not 118 separate digits; for a net wired like a 3-torus and even throughout, flat comes for free.

## 1. From which size to which size is "three" measured?

| What | Sizes | Limit | Confidence | Source |
|---|---|---|---|---|
| Gravity, inverse square | 52 micrometers to 3.0 mm (lab) | extra force as strong as gravity: range under 38.6 micrometers; largest extra round direction: radius under 30 micrometers | 95% | [2002.11761](https://arxiv.org/abs/2002.11761) |
| Light and matter in an extra direction | down to 4.7e-20 m | 1/R > 4.16 TeV (ATLAS, lepton pairs, 7 TeV data), so R < hbar c / 4.16 TeV = 4.7e-20 m | 95% | [PDG listing](https://pdglive.lbl.gov/view/S071KK); conversion mine |
| the same, indirect | 3.2e-20 m | 1/R > 6.1 TeV (2004 fit to precision data, with assumptions on who may enter) | see listing | same page |
| Waves of gravity, one event with light (GW170817) | about 40 Mpc | D = 4.02 +0.07 -0.10 or 3.98 +0.07 -0.09, by the Hubble constant used | 68% | [1801.08160](https://arxiv.org/abs/1801.08160) |
| Waves of gravity, 141 events | to several Gpc | D = 4.38 +1.91 -1.01, if the leak only starts beyond some 500 Mpc | 68% | [2606.14549](https://arxiv.org/abs/2606.14549) |
| the same, older set | | D = 3.95 +0.09 -0.07 (leak from 1 Mpc on, Hubble constant fixed) | as quoted there | quoted in 2606.14549 |

Remarks
- D counts spacetime, so three directions is D = 4. The wave test assumes that the strength falls as 1/distance^((D-2)/2).
- The three rows are different claims. An extra direction that only gravity enters may be 30 micrometers large, 6e14 times larger than one that light and matter enter.
- If ALL known particles may enter the extra direction, the limit is weaker, roughly 1.4 TeV or 1.4e-19 m (memory).
- Above a few millimeters the inverse square law is tested too, out to the planets very sharply (memory, not looked up).
- A review of May 2026 ([2605.18212](https://arxiv.org/abs/2605.18212)) exists; I saw only its abstract, without numbers. So I can't exclude that somebody has gone below 38.6 micrometers since 2020. My one search for that showed none.

## 2. How flat?

Sign: Omega_K > 0 is open (saddle-like), < 0 is closed (sphere-like). All errors one sigma.

| Data | Omega_K | From zero | Source |
|---|---|---|---|
| CMB (Planck) | -0.0105 +- 0.0066 | 1.6 | [2512.19565](https://arxiv.org/abs/2512.19565) |
| CMB (Planck + ACT DR6 lensing) | -0.0078 +- 0.0055 | 1.4 | same |
| DESI DR2 alone | 0.025 +- 0.041 | 0.6 | same |
| **CMB + DESI DR2** | **+0.0023 +- 0.0011** | **2.1** | [2505.00659](https://arxiv.org/abs/2505.00659) |
| CMB + DESI DR2, other group | +0.0022 +- 0.0012 | 1.8 | 2512.19565 |
| CMB + DESI + Pantheon+ / Union3 / DESY5 | +0.0024 +- 0.0013 / 0.0024 +- 0.0013 / 0.0025 +- 0.0012 | 1.8 / 1.8 / 2.1 | same |
| CMB + supernovae, no DESI: Pantheon+ / Union3 / DESY5 | -0.0070 +0.0045 -0.0041 / -0.0094 +- 0.0048 / **-0.0099 +- 0.0042** | 1.6 / 2.0 / **2.4** | same |
| DESI + supernovae + CMB angle only | +0.0106 to 0.0127, +- 0.0031 to 0.0034 | **3.3 to 4.1** | same |
| the same + the baryon density from the first minutes | +0.0025 to 0.0048 +- 0.003 | 0.8 to 1.6 | same |
| SPT-3G lensing + CMB + DESI (September 2026) | number not seen; "reduced (~2 sigma) preferences for nonzero spatial curvature" | about 2 | [2608.31136](https://arxiv.org/abs/2608.31136), abstract |
| Supernovae + BAO, form of the expansion left free | +0.22 to +0.33, +- about 0.12 | about 2 (up to 3) | [2609.22470](https://arxiv.org/abs/2609.22470) |

"From zero" is value/error, my division. The table in 2512.19565 states "over 5 sigma" for one case where I get 4.1 (0.0126 +- 0.0031); I can't explain that.

- **More than two sigma?** Yes, a few, but with both signs. With DESI: open. With DESY5 supernovae and without DESI: closed. That is a disagreement between data sets on the amount of matter (DESI wants less than the CMB), not a measured curvature.
- It also goes away when dark energy may change with time: 2505.00659 reports DESI's own finding, flat within 1 sigma. A paper of April 2026 calls the open signal a "model artifact" ([2604.23492](https://arxiv.org/abs/2604.23492), abstract).
- **Radius at least (two sigma)**, R = c / (H0 sqrt|Omega_K|), with 67.4 km/s/Mpc:
  - open, |Omega_K| = 0.0045 to 0.0050: 2.05e27 to 1.94e27 m = 216 to 205 billion light years.
  - closed: the two-sigma range of CMB + DESI (+0.0001 to +0.0045) just leaves out closed space; the other group's (-0.0002 to +0.0046) just lets it in. I wouldn't lean on either. Without DESI, |Omega_K| up to 0.018 to 0.019: 1.0e27 m = 106 billion light years.
- From memory only: Planck 2018 + BAO 0.0007 +- 0.0019; ACT DR6 + Planck + DESI Y1 about 0.0019 +- 0.0015.

## 3. Equal regular tetrahedra (exact, `d3_equal_blocks.py`)

The angle between two faces is t = arccos(1/3) = 70.5288 degrees. Flat round a wall means the angles add up to a full turn:

    q0 = 2 pi / t = 5.10429931211954...      (corners round a wall)

For every closed net: V - E + F - T = 0 and F = 2T, so E = V + T. With n = T/V corners a voxel: q = 6n/(1+n), neighbors f = 2 + 2n, so

    f = 12/(6 - q):   f0 = 13.3973325714377...,   n0 = 5.69866628571883...

How curvature moves it: curvature sits at the walls (Regge). Sum over walls of 2a(2 pi - q t) = 6K x volume, with volume = T a^3/(6 sqrt 2), gives

    K a^2 = 12 sqrt2 (2 pi/q - t),   so   q - q0 = -0.24434 K a^2,   f - f0 = -3.6547 K a^2.

Check: the 600-cell (q = 5) gives K a^2 = 0.436, true value 0.395 (edge as an arc) or 0.382 (as a straight line): right in sign and size, the rest is because the blocks are coarse there.

At a = 1e-31 m:

| Limit used | radius | (a/R)^2 | q may be off by | f may be off by |
|---|---|---|---|---|
| Omega_K = +0.0045 | 2.05e27 m | 2.4e-117 | 5.8e-118 | 8.7e-117 |
| Omega_K = +0.0050 | 1.94e27 m | 2.7e-117 | 6.5e-118 | 9.7e-117 |
| 0.0183 (closed, no DESI) | 1.0e27 m | 9.7e-117 | 2.4e-117 | 3.6e-116 |

So q is fixed to **117 places after the point (118 digits)**, f to 116 places (also 118 digits). With the looser closed limit one digit less. The digits are printed in `d3.out`.

Three limits to that statement
- **Never exact.** q0 is not a fraction, and a finite net always has a fraction. Every single wall has 5 (gap 7.4 degrees) or 6 (63 degrees too much) or so, never 5.104. Only the average can be right. Steps are fine enough: one corner more changes q by 0.134/(number of voxels), about 3e-175 for the space we see.
- **The digits run out.** Real space has clumps, and these alone give an average curvature of about 1e-6 in Omega_K (my estimate, from the mean square pull of gravity). That is about 1e-121 in q. Beyond about the 120th place the number has no meaning.
- **Chance alone is much coarser.** If each wall threw its own dice (scatter about 0.3), the average over some 3e174 walls would jitter by about 2e-88, thirty powers of ten more than allowed. In this reading something would have to hold the total number of corners far more tightly than chance. This assumes independent walls (an estimate, not a run).

## 4. Is that a demand on every net? No.

**Kelvin's foam**: 6 corners, 14 neighbors, 36/7 = 5.142857 corners round a wall (three walls in seven have 4, four in seven have 6). Own count, L = 3 and 4: exactly that, volume adds up to 1. The tetrahedra are all alike but not regular (edges 1 and 0.866, angles 90 and 60 degrees): 4 x 90 = 6 x 60 = 360, no gap anywhere. Flat, exactly, and not 5.1043. Read as equal blocks the same net would have K a^2 = -0.157, strongly saddle-like.

**The range for flat space** (voxels convex, walls flat, sizes and shapes free):
- *Upper end:* q = 6 - 12/f is always under 6 (exact).
- *Lower end:* under 4.5 the net can only be a sphere, at 4.5 only a sphere or two relatives (Luo and Stong, theorem as quoted in [2406.14010](https://arxiv.org/abs/2406.14010)). Flat space wrapped round is a 3-torus, so more than 4.5, thus more than 8 neighbors.
- *Both ends can be approached* (own computation in the flat unit torus, `d4_range.py`, `d4b_high.py`; every net closed, volume 1.000000000, no double walls):

| Flat foam | corners round a wall | neighbors |
|---|---|---|
| Kelvin, a tiny voxel in every corner, done twice | 4.535 | 8.19 |
| the same, done once | 4.645 | 8.86 |
| Kelvin | 5.143 | 14 |
| random points (Poisson), 8000 voxels, 3 seeds | 5.2276 +- 0.0011 | 15.54 |
| Kelvin + two small crossed rows of 20 / 40 / 80 voxels | 5.392 / 5.646 / 5.825 | 19.7 / 33.9 / 68.7 |

  Filling only a part of the corners, or using longer rows, gives all values between: **4.5 < q < 6, 8 < f, no upper limit on f.**

**So for unequal voxels flatness fixes no such number.** The reverse holds too: the same number fits curved space. Random points on a round 3-sphere come to the same average as in flat space, with a gap that shrinks with size (3 seeds each):

| voxels | 500 | 1000 | 2000 | 4000 | 8000 |
|---|---|---|---|---|---|
| flat | 5.2277 | 5.2286 | 5.2260 | 5.2286 | 5.2276 |
| round | 5.1902 | 5.2066 | 5.2117 | 5.2181 | 5.2222 |

(scatter 0.009 at 500, about 0.001 at 8000). The gap is about 0.3 K x (voxel size)^2. So once somebody gives the RECIPE for the voxels, flat has one number and curvature shifts it by (size/radius)^2. The recipe gives the number, not flatness: 5.1043 for regular blocks, 5.1429 for Kelvin, 5.2276 for random points.

**Not even for equal blocks**, if "flat" means flat at large. I took repeating nets, all edges equal, and counted voxels within r steps:

| Net | average curvature K a^2 of the blocks | voxels within 0, 1, 2, ... steps | third differences |
|---|---|---|---|
| Kelvin | -0.157 | 1, 15, 65, 175, 369, 671, 1105 | 24, 24, 24, 24 |
| corners filled once | +2.06 | 1, 39, 257, 823, 1905, 3671 | 168, 168, 168 |
| corners filled twice | +2.62 | 1, 111, 929, 3199, 7665 | 744, 744 |

Constant third differences mean growth as r^3 with no sign of bending, though the block average says "saddle" or "small sphere". A net that repeats is flat at large, whatever its average (that is general; known theorem on repeating metrics, memory). The average of small-scale curvature is not the curvature at large. So the 118 digits of question 3 are a demand only on a net that is meant to be smooth down to the block.

**Soap foam is a case between.** With 120 degrees at seams, equal pressure and flat outer space, adding up the angles of every wall (Gauss-Bonnet, walls can't bulge) gives q at least 2 pi/arccos(1/3) = 5.1043, neighbors at least 13.397. My derivation; I recall it as a result of Kusner (1992), paper not opened. With pressure differences it can go below: the C15 foam has 5.100 and 13.33 (memory for its cells).

## 5. What else fixes how flat a net is at large?

"Directions by count = 3" doesn't. Average distance grows as (voxels)^(1/3) in every closed space of three directions, flat, round or saddle; curvature only changes the factor in front. Own nets, random points, 3 seeds, 200 starting voxels:

| voxels | mean steps, flat | mean steps, round | count, flat | count, round |
|---|---|---|---|---|
| 500 | 3.346 +- 0.020 | 3.848 +- 0.020 | | |
| 1000 | 4.098 +- 0.003 | 4.716 +- 0.007 | 3.42 | 3.41 |
| 2000 | 5.036 +- 0.012 | 5.817 +- 0.024 | 3.36 | 3.30 |
| 4000 | 6.170 +- 0.003 | 7.162 +- 0.018 | 3.41 | 3.33 |
| 8000 | 7.578 +- 0.009 | 8.835 +- 0.017 | 3.37 | 3.30 |

Both are over 3 because mean steps = c N^(1/3) + about 0.6; with that taken off, the last step gives 3.06 and 3.05. Kelvin (L = 4 to 16) gives 2.99.

One thing it does exclude: a saddle-like space whose radius stays the same in voxels while the net grows. There distance grows as a logarithm and the count runs off to infinity. Likewise a fixed round radius can't go on growing. So "3 at all sizes" says that the radius grows along with the net, not that it is infinite.

What does see curvature, by who touches whom alone:
- **Growth of balls:** voxels within r steps = c r^3 (1 - K r^2/5 ...). At 8000 voxels within 6 steps: flat 2209 +- 11, round 1773 +- 8. The local surroundings must be alike, or c differs.
- **Shape of the distance table:** mean square / square of the mean. Flat 1.0709 +- 0.0004, round 1.1056 +- 0.0003 at 8000 (smooth space: cube-shaped torus 1.0837, round sphere 1.1307). It depends on how the space closes, too.
- **How the net closes on itself.** Wired like a sphere it can't be flat; wired like a 3-torus it can't be round everywhere, and if it is equally curved everywhere it is flat (theorems, memory).
- Others, not computed here: the return of a random walk, the distance between two neighboring balls (Ollivier-type curvature).
- And the rule by which sizes are given to walls, if there is one. Without it only pure numbers count: curvature x (size of the whole)^2, or radius in voxels.

## 6. One more number by hand, or is there a reason?

Mostly general knowledge (memory), no papers opened for this part.
- **The law itself:** Einstein's equation lets space be round, flat or saddle. For an even universe the curvature is a constant of the motion: flat stays flat, but nothing says "start flat". So within the law it is a starting condition: the density equals exactly what fits the expansion rate.
- It is worse than an ordinary number, because without inflation the curvature share grows with time; half a percent today means a tiny share early on. Whether that is a real puzzle is disputed.
- **Inflation** stretches any starting curvature by e^(-2 x number of e-foldings). It explains "small", predicts no exact zero and leaves a floor of about 1e-5 from the ripples. Today's error (1e-3) is still a hundred times above that. It needs its own starting conditions.
- **Shape of the whole:** an even space wired like a 3-torus must be flat. That is a real reason, but it moves the question to "why this wiring", and it forbids average bending only if space is even.
- **For a net:** it is one number. Radius / voxel size is at least 2e58 at 1e-31 m. A round closed net would only need to be large: about 2e176 voxels for a radius of 2e27 m, or 3e175 for 1e27 m. "Flat" then just means "very many voxels". The 118 digits are this same number written in another way, (a/R)^2, not 118 facts.
- But in a net thrown with dice nobody guarantees that large size gives a smooth space at all. If the corners' price has to be tuned to get it, that price is the number put in by hand. I ran no dice for this sheet.

## What it rests on, and what I did not do
- **Papers:** 11 searches (all "standard"), 16 page fetches (aim was about 15). The shell can't reach arxiv.org here, so all papers were read through a fetch tool that answers questions on a stored copy. **I saw extracts, not the full text.** Numbers in the tables are as extracted.
- **Pages that gave nothing on curvature:** DESI DR2 Results IV (2607.27410; copy ends before section VI.D.3), SPT-3G D1 (2506.20707; not in the part I asked for), ACT DR6 extended models (2503.14454, abstract only), 2611.37391 (assumes flat). So **the official combined values of Planck + ACT + SPT + DESI are missing here.**
- **Own computation:** seeds 1 to 3 for random nets, 500 to 8000 voxels, 200 starting voxels each; one or two seeds for the range in 4. Scatter = standard deviation over seeds. Total computing time under 5 minutes.
- **Not done:** no dice runs; no saddle-like net built (that statement is general reasoning); no search on whether others have made the points of 4 and 5, so I claim nothing as new.

Files: `d3_equal_blocks.py`, `d3b_scatter.py`, `nets.py`, `d4_range.py`, `d4b_high.py`, `d5_flat_vs_round.py`, `d5b_periodic.py`, `d6_more.py`, outputs `*.out`. The last four lines of `d4.out` (skew lines through the whole torus) are failed nets, not closed; not used, replaced by `d4b.out`.
