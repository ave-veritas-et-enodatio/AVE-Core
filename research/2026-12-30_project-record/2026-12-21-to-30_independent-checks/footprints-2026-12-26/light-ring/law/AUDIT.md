# Q3: is the law right for a voxel? (by hand, blind, 26 December 2026)

Units: beat = hbar c/d = 903.3 J at d = 3.5e-29 m, hop = half a beat, rim r = d/2, so hbar c/r = 2 beats = 4 hop. "Weight" m = rest energy in beats.
Files: hand_checks.py/.out, hand2.py/.out (all closed forms checked by number), code/factor.py with factor_alike.out, factor_area.out, conv.out (rough Q1 estimate), test_old.out (old-law test).

## Short answer
1. The law is exact for beads (matter that does not resist being pulled apart along the hoop), or for one spinless particle, kept at radius r by something OUTSIDE that does no work. It is not a general law for a ring, and it is a lower edge, not a middle value, for a solid body of the same weight.
2. Light's speed gives a MOST cost, not a least one: rim speed = r dE/dJ <= c, so turning something already there costs at most J hbar c/r = 4J hop (law at m=0: 5.66 hop for one unit, because of J(J+1)). Held from outside, no case gives a least cost or a least inertia at a freely chosen rest weight.
3. A floor does return in two cases, see the table: the stiffest ring (sound along the hoop at c) and a voxel that has to hold itself together.

## The cases
E and J of a ring with proper energy rho and push p per length, rim speed b: E = 2 pi r g^2 (rho + b^2 p), J = 2 pi r^2 g^2 (rho+p) b/c, hoop stress S = g^2 (p + b^2 rho); g^2 = 1/(1-b^2). Something must take up the inward pull 2 pi S.

| what holds it | radius | cost | floor or largest J |
|---|---|---|---|
| neighbors push back, beads | fixed | the law exactly | none; any m, also 0 |
| neighbors push back, stiffest ring (dp/drho = c^2) | fixed | the OLD law exactly, F = J^2/2I with I = M r^2, up to J = I c/r; then 4 hop for every further unit | uniform turning only to J = m/2, so I >= J/2 (hbar d/c) and rest energy >= J x 903 J. F lies 1 to 1.25 times above the beads (1.25 at m = 2.1, one unit) |
| its own hoop pull, stiffest hoop | free | E = sqrt(M^2c^4 + J^2c^2/r0^2) exactly: the law again, r0 = radius at rest, r = r0 sqrt(1+(J/Mcr0)^2) | largest J = M c r0 = m/2, there r = 1.414 r0. In every self-held hoop pull = b^2 x energy, E >= 2 J c/r |
| spokes (stiffest, rest energy Ms), light ring | free | sqrt(Ms^2 + 2 Ms J c/r0) - Ms, less than J c/r0 | no largest J, the ring grows. Light ring at fixed r: the spokes hold at least as much energy as the ring, total 2 J c/r |
| stretched skin across a light ring | fixed | total 1.5 J c/r | |
| bag (constant energy density) | free | total 4/3 J c/r, r grows as J^(1/4) | no largest J; for a flat ring the bag's pull along the axis also needs a holder |

General theorem (dominant energy condition only): any body inside radius r has total energy E >= J c/r. If it is alone in space, so that its stresses add up to nothing (von Laue), I find E >= 1.492 J c/r, rest energy included. (Dual problem solved as a small differential equation; a direct linear programme comes down to it: 1.526, 1.509, 1.501 with 20, 40, 80 rings.) So a voxel that must hold itself has E_total >= 2.98 J beats, and the law can hold for it only if m >= 2.2 J (holder included). m = 0 is then impossible at the law's price: a light ring with its holder made on the spot costs 1.5 (skin) to 2 (spokes, hoop) times as much, in plain J.

For a voxel in the foam "held from outside" is the natural case: the push of one voxel is met by the equal push of the next, and at fixed d no work is done. The bill goes to whatever keeps the whole foam at d. That push is large: 3 P V a voxel = 8.9 hop at m=0, 8.2 at m=2, 6.7 at m=4 with <L(L+1)> = 5. The two vacua push differently, so "same d" is an assumption that Q1 takes for free. If d gives way the cost falls a little.

## What the old floor was
I >= sqrt(L(L+1))/2, that is 1.04 to 1.07 for the rings vacuum, is just "rim not over c" put into the slow law. It is a real limit only for the stiffest ring, and there it is the end of the slow law, not a bar: further units cost 4 hop each. For one unit it asks I >= 0.5 (J = 1) or 0.71 (J(J+1)); voxels with two units would need 1.0 or 1.22, so the old I = 1.035 ran past its own limit on them.

## Ball and shell against a ring
* Slow: shell 1.5 times the ring, ball 2.5 times, same weight and radius. Light: all go to J c/r, factor 1.
* One unit, beads, rest weight m = 1, 2, 4, 8: shell x 1.17, 1.28, 1.40, 1.47; ball x 1.29, 1.59, 2.04, 2.33.
* A rigid ball of beads can turn rigidly only up to J = 0.75 M r c (3m/8), a shell has no such limit. More units go to the rim at 4 hop each.
* No solid body without inner push has the ring's I = M r^2 about all three axes: the three add up to at most 2 M r^2, so an evenly turning body has at most 2/3 of it. With m read as weight, x 1.5 is the least correction in the slow limit.
* The rim of Kelvin's voxel is not one number: wall middles 0.47 and 0.54 d, corners 0.605 d, ball of the same volume 0.533 d. At m=0 that is F x 1.07 to 0.83.

## m
m = 0: nothing with rest energy turns. At J = 0 there is no ring at all; the whole ring IS the turning, light-like stuff at the rim. It is the dearest law, and only possible if neighbors hold it.
m is the rest energy of what really turns, in units of 903 J. Nothing in the table sets it. One measured or derived number would: m = (8 - f^2)/(2f), f = F(1)/2 hop. The earlier flywheel, one unit = 903 J, gives m = 3.5 (rest energy 3162 J), not 4. I = 1.035 gives 3.66, I = 1.065 gives 3.79. F(1) for m = 0, 1, 2, 3.5, 4, 8: 2555, 1807, 1323, 903, 812, 438 J.

## J(J+1)
* Exact for one particle on a sphere: whole J, 2J+1 states, three for one unit, no others. That is what the law describes; it is not a ring.
* A ring about its own axis has J^2 with two states (+J, -J). If the axis is free to point, the slow cost is (L_axis^2 + 2 L_across^2)/2Mr^2: for one unit x 1.5 (two of three states) and x 2 (the third), for a half x 1.67; mean x 5/3. Fast ring, same form under the root (a guess): x 1.22 and 1.41 at m=0, 1.37 and 1.69 at m=2.
* A real body has 9 states for one unit, not 3 (three for the direction in space, three for the axis in the body). The halves on the walls may use up the body side; then a threefold label stays on every voxel with one unit. It costs nothing at rest but must be fixed or explained.
* A perfectly smooth ring cannot take one unit about its own axis as a slow flywheel at all; the unit has to run round as a ripple, about 4 hop x (sound speed/c) whatever m. The 14 marked walls save the voxel from this.
* Bound at m = 0 for one unit: 4 hop. Law 5.66. Light particle shut in a ball, from l=0 to l=1: 5.41 (to l=2: 10.49, law 9.80). So the law is within 5 to 7 percent of a real ball of light-like matter. A photon newly made in a mirror ball: 10.98, so things made from nothing can cost more than the cap.

## How Q1 moves (ROUGH, a linear estimate, not a settled number)
Way: old code with the straight line that touches F at <L(L+1)>, the constant left over, then F itself averaged over the spread of L found; dark side with F itself. Old-law test: price 12.302 / 12.270, rings -27.57 / -32.97, <L(L+1)> 4.28 / 4.56 as in the sheet; dark -24.7 / -29.3 (sheet -24.8 / -29.4).

Lead of the rings (p a voxel), alike / by area:

| F times | m=0 | m=2 |
|---|---|---|
| 0.5 | +4.6 / +5.6 | +5.2 / +5.8 |
| 1 | +0.9 / +2.7 | +2.8 / +3.8 |
| 1.5 | -2.8 / -0.4 | +0.4 / +1.9 |
| 2 | -5.5 / -3.2 | -1.8 / +0.3 |

Slope: about -7 (alike) and -6 (area) p for +100 percent of F at m=0, -4.7 and -3.7 at m=2. Level at F x 1.1 / 1.4 (m=0), x 1.6 / 2.1 (m=2).
Error: the two ways of adding up differ by about 2 at the old inertia and that gap grows as the square of the cost: about 2 at x 1, 5 at x 1.5, 10 at x 2 and more, 1 at x 0.5. So signs at x 1.5 and x 2 are not safe, nor is +0.9 at m=0.

Reading: factor 1 is right for beads held by neighbors. Stiff ring up to x 1.25, shell x 1.3 at m=2: rings still ahead there but inside the error. Shut to itself at m=0 (x 1.5 to 2): the dark vacuum would win or tie.

## Sources
* E >= J c/R for a body with the energy condition: S. Dain, arXiv 1305.6645, eq. 33. Size of a spinning body: D. Giulini, arXiv 1502.03930.
* von Laue's theorem: arXiv 1206.5618. I use the stationary form, from d_i T^ij = 0 alone.
* Stiffest matter, rho = rho0(n^2+1)/2, p = rho0(n^2-1)/2: Natario and others, arXiv 1406.0634. It does not treat rings; the ring results here are mine.
* Self-held ring, pull = v^2 x energy, M = 2 pi r (U+T), J = 2 pi r^2 sqrt(UT): "Mechanics of cosmic rings", hep-th/0703023. Agrees with mine.
* Turning elastic hoops, another material: G. Egan, gregegan.net/SCIENCE/Rings/Rings.html. There J and E have a largest value too.

## Not checked
Quantum matter can break the energy condition locally; the bounds are classical. Nothing here says which stuff turns in a voxel. The relaxation of d, slipping of neighbors, and the bound state of halves with a real 9-state body were not worked. The 1.492 is my own result, checked two ways, not found in print.
