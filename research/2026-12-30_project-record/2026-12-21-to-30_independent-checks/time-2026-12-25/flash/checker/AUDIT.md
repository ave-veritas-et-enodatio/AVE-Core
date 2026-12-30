# Audit of the flash test: Q2029 to Q2034, Q2036, and what the result note `time.md` draws from them

Order kept: test note -> own work -> own_verdict.md -> saved scripts and outputs -> result note -> section 9PC. Own code in WORK/own. Nothing outside WORK written, engine not touched, nothing stepped in time.

## Short answer
The numbers are right. I got them again with own code, own strewing and own cells, in 2, 3 and 4 directions. What they mean is not what the note says.
- A foam strewn alike everywhere, averaged first and then asked BY PLACE, has chances under nought close to the cut. That is a theorem for anything whose noise at a point is finite. It does not single out flashes.
- The control that is missing: look at the net with eight equal ties, whose books close at every beat, in the same way (field constant over each cell, all shifts and directions). Least chance minus 10.0 in 100. A perfect vacuum without any grain, seen as a mean over a ball of one flash's size: minus 9.5; averaged over the very same Voronoi cells: minus 7.5. The foam: minus 9.7. So the size of the effect comes from the looking.
- "No strewing and no weighing can mend it" is not proven as worded, and the source the note cites for "Generally lost" (arXiv 2512.22072) is a paper that claims the opposite for its own construction in the same table: "Provable".
- Long waves: unharmed from one to two beats after the cut on. Not "for anything slower" as such: a slow wave asked AT the cut fails too.

## What I ran and got
### Foams (4D: 16 foams of 625; 3D: 12 of 1,728; 2D: 8 of 1,600)
| | half of R at (per spacing) | R near 10 | looks 0 and 1/2 beat, wave 2 | 1/4 and 3/4 | 1/2 and 1 |
|---|---|---|---|---|---|
| note, 4D, strewn anyhow | about 3.3 | 0.012 to 0.016 | -9.5 to -9.8 % | -2.6 % | +0.8 % |
| own 4D | 3.27 | 0.011 to 0.018 | -9.7 % | -2.6 % | +0.8 % |
| CONTROL eight equal ties in cells, all shifts and directions | 3.90 | 0.039 | **-10.0 %** | +0.5 % | -1.0 % |
| CONTROL the same net at rest, shifts in time only, wave along an edge | - | - | **-8.6 %** | +6.9 % | -8.6 % |
| CONTROL perfect vacuum, mean over a ball of one flash | 2.97 | 0.003 (K = 10 per flash) | **-9.5 %** | -3.5 % | -0.3 % |
| CONTROL perfect vacuum averaged over the same Voronoi cells | 1.72 | 0.006 | **-7.5 %** | -1.8 % | -0.7 % |
| the net at rest asked on its own voxels | - | - | 0 | - | 0 |

- Weights: linear functions exact, volumes add up. The kernel does not make the effect; the cell-wise constant look does.
- Point look (field read at the flashes, 3D): R RISES (1.07, 1.69, 4.0, 23 at 0.66, 2, 4, 10) because of the contact term. With that term taken off, the rest falls and the least chance is -7.4 %. So this foam, averaged and asked by place, does fail also without cells. The regular net asked that way fails by -100 % though its books close.
- A foam that is its own mirror image (3D, 4 foams of 512, 256 flashes on each side): only ties i to mirror image of i cross the cut, all with weight above nought; least over greatest -1e-13. Books closed exactly, for everything beyond the cut.
- Weighing (2D, 64 flashes, reweighted by det^(-1/2)): half at 3.86 -> 3.97 per flash, +3 %. Note: 2.9 -> 3.1 per spacing (x 4/pi = 3.7 -> 3.95). Same.

### The author's own stored 2D curves, asked at other looks (times.py)
Wave 2.0: looks 1/2 and 1: -1.04 % in 6 of 6; 1/2 and 3/4: -0.73 % in 6 of 6; 3/4 and 1: -0.14 % in 5 of 6. Wave 0.31: at once -1.6 % in 6 of 6; 1/2 and 3/4: -0.026 % in 6 of 6. From one beat on: none seen.
### Energy "by the books" after a kick
Foam 0.35, 0.86, 1.08, 0.99 at 1/4, 3/4, 5/4, 7/4 beats (note). PERFECT vacuum, mean over a ball: 0.26, 0.72, 0.97, 1.00. Eight equal ties in cells: 0.42, 1.00, 0.96, 1.05.

### 24 ties
- Pace: 0, 1/240, 2/405 = 1/202.5; electron 0, 1/40, 4/135; light 0, 1/640, 1/540 (own series and own 32 triangles, 50 digits). Holds, in the posture where the slices are the closest packing.
- In that posture NO voxel is tied to its own past: the 24 steps are (+-1,+-1,0,0) and its like, so a voxel's own next appearance is two beats on and untied. In the posture with a tie to the own past (the one the test note describes with "a second net in the middles of the cubes, half a beat later") all signs turn round: -1/240, -1/202.5, electron -1/40, -4/135.
- Mirror test: phase standard (site mirror, no tie crosses the cut). Light: own test with all 32 kinds of triangle, in the layer and between layers, 60 waves: -1.5e-15.
- Electron: the script's "simplest electron" carries a doubling (Wilson) term r = 1 on each tie. Neither note says so. Redone: every wave fails; complex pairs in 74 to 76 % of waves; lowest 1.956 at (pi/2,pi/2,pi/2). Confirmed. In the posture with a tie to the own past: 2.41, inside the 2 to 4 of the line. With r = 0: down to 0 (level p/3); root of two: 1.79; two: 1.15. So 1.96 belongs to that hop and that posture, not to "24 grips". None of these r mends it.
- Eight ties: electron with r = 1 passes (0 of 816 waves fail). Without the doubling term it passes only on a mirror half-way between beats.

## Derived
**The rule.** S(s)=sum of rho/(s+m^2), rho >= 0, so d(sS)/ds = sum rho m^2/(s+m^2)^2 >= 0: R never falls. Then the noise at a point is at least R(s0) times int d^DK/K^2 = infinity for D >= 2. A massive spectrum of finite weight is no way out: each mass diverges by itself. True, could not have failed. **It needs:** one local field given at every place; a mean over strewings that is exactly rotation invariant; mirror positivity of that MEAN, asked by place and not by which voxel; a product of two fields that stays finite as they close in. Interacting or free does not matter.
**Ways round:**
 1. Ask by voxel and not by place, positions summed in the sum (annealed). Published: Gantumur, arXiv 2512.22072, hypercubic net with movable voxels: claims exact rotation and shift symmetry at any spacing AND mirror positivity (theorem 4.3, reflection on lattice labels). A preprint; I read its claims through a summary and did not check the proof.
 2. Fields that are not local: Lorentz invariant, cutting rules shown to all orders. Published: Briscese and Modesto, arXiv 1803.08827; Pius and Sen, 1604.01783 (title only).
 3. Causal sets, real time: positivity is required of the real-time noise, Lorentz invariance exact, a continuum of masses with weights above nought (Saravani and Aslanbeigi, 1502.01655). A strewing in the sum says nothing on these.
 4. Strewings that cluster. Own example: strew open random paths in 4D (death rate m^2) with flashes at rate kappa along each and one sign for each path. Flashes per volume finite (n), what is read off bounded (+-1), no direction marked, and S = n[1 + 2 kappa/(K^2+m^2)]: weights above nought, R rises. This is for the two-point noise only, which is all the rule uses. It has no smallest distance, so it does not refute the rule; it refutes "no other strewing", and the test note's sentence that a bounded sign on a flash is finite "from the start".
**An average of positive foams is positive.** The even average over strewings is not such an average, since a typical foam is not its own mirror image. That is where the minus comes from, for the net as for the foam. In real time, a random background in time gives chances >= 0 that add to one in each case and on the mean, though its mirror-tested mean can fail.

## Faults
See the returned list: F1 (no control, high), F2 (rule overclaimed, source quoted one-sidedly, high), F3 (what the mirror test is asked of, medium), F4 (books of a kick, medium), F5 (row "none under nought" and "anything slower", medium), F6 (posture of the 24 ties, medium), F7 (which electron, low), F8 (lines that could not fail, low).

## What may be said
"A foam of flashes, averaged over even strewings and asked by place, can not be read as a film within about one beat. Nor can any other vacuum with a grain that is looked at that way. For the net with eight equal ties another way of asking is known that closes the books at every beat; for a Voronoi foam none is known." That is weaker than a verdict against flashes.

## Verified directly / only inferred
Directly: all numbers above except the author's 4D strewings of 4,096 (stored outputs read; own 4D foams of 625 agree). Inferred: that the 4D foam read at its flashes fails like the 3D one; that a weighed 4D foam fails (theorem, not measured by anyone: under weighing only the half point was measured, in 2D). Not checked: Q2035, Q2037, Q2038, the cosmic-ray limits, the proofs of the cited papers.
